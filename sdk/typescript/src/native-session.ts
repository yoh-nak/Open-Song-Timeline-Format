import { ByteSequence, SdkError, type ArtifactIdentity } from "./index.js";
import { appendValidatedRootArrayMember, equalJson, parseJson, replaceValidatedNestedString } from "./json.js";
import { bpmFraction, inspectNativeOstfpDraft, sourceTempos } from "./package.js";
import { finiteVisit, orderedFiniteVisits, uniqueVisitRecord, validateCoreSongReferences, visitSourceRanges, visitTickRange } from "./validation.js";
import { writeStoredOstfp, type OstfpLimits } from "./zip.js";
import { zipPathKey } from "./zip-path.js";

export interface DraftSessionInput {
  readonly sessionId: string;
  readonly authorityParticipantId: string;
  readonly performancePlanId: string;
  readonly visitId: string;
  readonly participants?: readonly BaselineSessionParticipant[];
}

function identifier(value: unknown): value is string {
  return typeof value === "string" && /^[A-Za-z0-9][A-Za-z0-9._:-]{0,127}$(?![\s\S])/u.test(value);
}

function validAssignedTracks(value: unknown, tracks: ReadonlySet<string>): value is string[] {
  return Array.isArray(value) && new Set(value).size === value.length &&
    value.every(id => typeof id === "string" && tracks.has(id));
}

function scoreTrackIds(score: Record<string, unknown>) {
  return new Set((score.tracks as { id: string }[]).map(track => track.id));
}

function validateRoster(participants: readonly BaselineSessionParticipant[], tracks: ReadonlySet<string>, authority: string) {
  if (!Array.isArray(participants) || !participants.length) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected explicit session participants.");
  }
  const ids = new Set<string>();
  const roster = participants.map(participant => {
    if (!participant || !identifier(participant.participantId) || ids.has(participant.participantId) ||
        !["human", "softwareAgent", "physicalRobot"].includes(participant.kind) ||
        !validAssignedTracks(participant.assignedTrackIds, tracks)) {
      throw new SdkError("SDK.INVALID_ARGUMENT", "Invalid participant, kind or assigned Score Track.");
    }
    ids.add(participant.participantId);
    return Object.freeze({ participantId: participant.participantId, kind: participant.kind,
      assignedTrackIds: Object.freeze([...participant.assignedTrackIds]) });
  });
  if (!ids.has(authority)) throw new SdkError("SDK.INVALID_ARGUMENT", "Session authority must appear in the participant roster.");
  return Object.freeze(roster);
}

export async function authorDraftSessionSnapshot(source: Uint8Array, limits: OstfpLimits, input: DraftSessionInput, maxDocumentBytes: number) {
  return (await buildSnapshot(source, limits, input, maxDocumentBytes)).binding;
}

async function buildSnapshot(source: Uint8Array, limits: OstfpLimits, input: DraftSessionInput, maxDocumentBytes: number) {
  const project = await inspectNativeOstfpDraft(source, limits);
  const result = await buildSnapshotForScore(project.score.original, input);
  ByteSequence.capture(new TextEncoder().encode(JSON.stringify(result.binding)), maxDocumentBytes);
  return result;
}

async function buildSnapshotForScore(scoreBytes: ByteSequence, input: DraftSessionInput) {
  const { sessionId, authorityParticipantId, performancePlanId, visitId } = input;
  if (![sessionId, authorityParticipantId, performancePlanId, visitId].every(identifier)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected valid draft session, authority, plan and Visit IDs.");
  }
  const score = parseJson(scoreBytes.copyBytes(), "round-trip") as Record<string, unknown>;
  const document = score.document as { id?: unknown; revisionId?: unknown } | undefined;
  if (!identifier(document?.id) || !identifier(document.revisionId)) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Draft session requires Score document and revision IDs.");
  }
  let checks = 0;
  const spend = () => { if (++checks > 100000) throw new SdkError("SDK.RESOURCE_LIMIT", "Draft session traversal limit exceeded."); };
  const { plan } = finiteVisit(score, performancePlanId, visitId, spend);
  const { visits, visitSegments, planSettings } = projectFiniteVisitRoute(score, plan, spend, true);
  const binding = Object.freeze({
    profile: "OSTF-Draft-Distributed-Session", profileVersion: "0.1.0-draft.1", recordType: "snapshot",
    sessionId, authorityParticipantId, performancePlanId, visitId, documentId: document.id, revisionId: document.revisionId,
    score: await scoreBytes.identify(), sessionStatus: "prepared", stateRevision: 0,
    ...(input.participants === undefined ? {} :
      { participants: validateRoster(input.participants, scoreTrackIds(score), authorityParticipantId) }),
  });
  return { binding, visits, visitSegments, planSettings };
}

function projectFiniteVisitRoute(score: Record<string, unknown>, plan: Record<string, unknown>, spend: () => void, sessionIds = false) {
  const ids = new Set<string>();
  let performanceTick = 0;
  const visits = [];
  const visitSegments = [];
  const parts = [];
  for (const visit of orderedFiniteVisits(plan, spend)) {
    spend();
    if (typeof visit.id !== "string" || !visit.id || (sessionIds && !identifier(visit.id)) || ids.has(visit.id)) throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid or ambiguous Visit ID.");
    ids.add(visit.id);
    const ranges = visitSourceRanges(score, visit, spend);
    visits.push(Object.freeze({ visitId: visit.id, sourceTick: ranges[0]![0], performanceTick }));
    const segments = [];
    for (const [start, end] of ranges) {
      segments.push(Object.freeze({ sourceStartTick: start, performanceStartTick: performanceTick, durationTicks: end - start }));
      performanceTick += end - start;
      if (!Number.isSafeInteger(performanceTick)) throw new SdkError("SDK.INVALID_STRUCTURE", "Performance Tick overflow.");
    }
    visitSegments.push(Object.freeze({ visitId: visit.id, segments: Object.freeze(segments) }));
    parts.push(visit.parts);
  }
  return { visits: Object.freeze(visits), visitSegments: Object.freeze(visitSegments),
    planSettings: { defaultRealization: plan.defaultRealization, parts } };
}

/** Inspect finite Visit timing without a prepared session. */
export function inspectScorePerformancePlanRoute(source: Uint8Array, maxBytes: number, planId: string) {
  return inspectBoundScorePerformancePlanRoute(ByteSequence.capture(source, maxBytes), planId);
}

export function inspectBoundScorePerformancePlanRoute(source: ByteSequence, planId: string) {
  const score = parseJson(source.copyBytes(), "round-trip") as Record<string, unknown> | null;
  if (score?.format !== "OSTF" || (score.version !== "5.4.0" && score.version !== "6.0.0")) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Expected a baseline or candidate Score.");
  }
  if (typeof planId !== "string" || !planId) throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a plan ID.");
  let checks = 0;
  const spend = () => { if (++checks > 100000) throw new SdkError("SDK.RESOURCE_LIMIT", "Finite plan traversal limit exceeded."); };
  const plan = uniqueVisitRecord(score.performancePlans, planId, spend);
  const { defaultRealization } = plan;
  if (plan.mode !== "orderedFinite" || (defaultRealization !== "fixed" &&
      defaultRealization !== "silent" && defaultRealization !== "unspecified")) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Expected an ordered finite plan and valid default realization.");
  }
  const { visits, visitSegments } = projectFiniteVisitRoute(score, plan, spend);
  if (!visits.length) throw new SdkError("SDK.INVALID_STRUCTURE", "Expected at least one Visit.");
  const tracks = indexPlanTracks(score.tracks, spend);
  const visitParts = orderedFiniteVisits(plan, spend).map((visit, ordinal) =>
    inspectPlanParts(visit, visitSegments[ordinal]!.segments, tracks, spend));
  return Object.freeze({ planId, defaultRealization, visits, visitSegments, visitParts: Object.freeze(visitParts) });
}

export function indexPlanTracks(value: unknown, spend: () => void) {
  const tracks = new Map<string, Record<string, unknown>>();
  for (const track of planRows(value)) {
    spend();
    const id = planIdString(track.id);
    if (tracks.has(id)) throw invalidPlanParts();
    tracks.set(id, track);
  }
  return tracks;
}

function invalidPlanParts() {
  return new SdkError("SDK.INVALID_STRUCTURE", "Invalid finite Visit Part or playingRole replacement.");
}

function planRows(value: unknown): Record<string, unknown>[] {
  if (!Array.isArray(value)) throw invalidPlanParts();
  return value.map(entry => {
    if (!entry || typeof entry !== "object" || Array.isArray(entry)) throw invalidPlanParts();
    return entry as Record<string, unknown>;
  });
}

function planIdString(value: unknown): string {
  if (typeof value !== "string" || !value) throw invalidPlanParts();
  return value;
}

export function inspectTimedPlayingRoles(track: Record<string, unknown>, spend: () => void) {
  const ids = new Set<string>();
  const roles: { id: string; start: number; end: number; role: string }[] = [];
  for (const direction of planRows(track.directions === undefined ? [] : track.directions)) {
    spend();
    if (direction.type !== "playingRole") continue;
    const id = planIdString(direction.id);
    if (ids.has(id)) throw invalidPlanParts();
    ids.add(id);
    const [start, end] = visitTickRange(direction.start, direction.duration);
    const params = direction.parameters as { role?: unknown } | undefined | null;
    roles.push({ id, start, end, role: planIdString(params?.role) });
  }
  roles.sort((a, b) => a.start - b.start);
  if (roles.some(({ start }, index) => index > 0 && start < roles[index - 1]!.end)) throw invalidPlanParts();
  return roles;
}

export function inspectPlanParts(visit: Record<string, unknown>,
  segments: readonly { sourceStartTick: number; durationTicks: number }[],
  tracks: Map<string, Record<string, unknown>>, spend: () => void) {
  const owners = new Set<string>();
  return Object.freeze(planRows(visit.parts).map(part => {
    spend();
    const trackId = planIdString(part.trackId);
    const track = tracks.get(trackId);
    if (!track) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Visit Part Track does not exist.");
    const { realization } = part;
    if (owners.has(trackId) || (realization !== "fixed" && realization !== "open" && realization !== "silent")) throw invalidPlanParts();
    owners.add(trackId);
    const role = part.role === undefined ? undefined : planIdString(part.role);
    if (part.replacesDirectionIds !== undefined && !Array.isArray(part.replacesDirectionIds)) throw invalidPlanParts();
    const replacementIds = part.replacesDirectionIds?.map(value => {
      spend();
      return planIdString(value);
    });
    const replacements = new Set<string>(replacementIds);
    if (replacements.size !== (replacementIds?.length ?? 0)) throw invalidPlanParts();
    if (role !== undefined) {
      for (const { id, start, end, role: authoredRole } of inspectTimedPlayingRoles(track, spend)) {
        if (segments.some(segment => {
          spend();
          return start < segment.sourceStartTick + segment.durationTicks && segment.sourceStartTick < end;
        }) && !replacements.delete(id) && authoredRole !== role) throw invalidPlanParts();
      }
    }
    if (replacements.size) throw invalidPlanParts();
    return Object.freeze({ trackId, realization, ...(role === undefined ? {} : { role }),
      ...(replacementIds === undefined ? {} : { replacesDirectionIds: Object.freeze(replacementIds) }) });
  }));
}

export async function inspectBoundDraftSessionSnapshot(score: ByteSequence, snapshot: ByteSequence) {
  const value = parseJson(snapshot.copyBytes(), "round-trip") as Record<string, unknown> | null;
  if (!value || value.profile !== "OSTF-Draft-Distributed-Session" || value.profileVersion !== "0.1.0-draft.1" || value.recordType !== "snapshot") {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Expected a draft session snapshot.");
  }
  const { binding, visits, visitSegments, planSettings } = await buildSnapshotForScore(score, value as unknown as DraftSessionInput);
  if (!equalJson(value, binding)) throw new SdkError("SDK.STALE_ARTIFACT", "Draft snapshot does not match the supplied Score and prepared state.");
  return { binding, visits, visitSegments, planSettings };
}

export const preparedSessionCandidateFamily = "OSTF-Prepared-Distributed-Session";
export const preparedSessionCandidateVersion = "0.1.0";

export async function inspectBoundCandidateSessionSnapshot(score: ByteSequence, snapshot: ByteSequence) {
  const value = parseJson(snapshot.copyBytes(), "round-trip") as Record<string, unknown> | null;
  if (!value || value.profile !== preparedSessionCandidateFamily || value.profileVersion !== preparedSessionCandidateVersion) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Expected a candidate prepared session snapshot.");
  }
  const { binding, visits, visitSegments } = await buildSnapshotForScore(score, value as unknown as DraftSessionInput);
  const expected = { ...binding, profile: preparedSessionCandidateFamily, profileVersion: preparedSessionCandidateVersion };
  if (!equalJson(value, expected)) throw new SdkError("SDK.STALE_ARTIFACT", "Candidate snapshot does not match the supplied Score and prepared state.");
  return { binding: expected, visits, visitSegments };
}

export async function migratePreparedSessionSnapshot(originalScore: ByteSequence, score: ByteSequence,
  snapshot: ByteSequence, limit: number) {
  const rebased = await rebindPreparedCandidateSession(originalScore, score, snapshot, limit);
  const family = replaceValidatedNestedString(rebased.copyBytes(), null, "profile", preparedSessionCandidateFamily, limit);
  return replaceValidatedNestedString(family.copyBytes(), null, "profileVersion", preparedSessionCandidateVersion, limit);
}

export async function rebindPreparedCandidateSession(originalScore: ByteSequence, candidateScore: ByteSequence,
  snapshot: ByteSequence, limit: number): Promise<ByteSequence> {
  const original = await inspectBoundDraftSessionSnapshot(originalScore, snapshot);
  const candidate = await buildSnapshotForScore(candidateScore, original.binding);
  if (!equalJson(original.visitSegments, candidate.visitSegments) || !equalJson(original.planSettings, candidate.planSettings) ||
      original.binding.documentId !== candidate.binding.documentId || original.binding.revisionId !== candidate.binding.revisionId) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Candidate changes the prepared session plan or Score identity fields.");
  }
  if (equalJson(original.binding.score, candidate.binding.score)) return snapshot;
  return ByteSequence.capture(new TextEncoder().encode(JSON.stringify(candidate.binding)), limit);
}

export async function verifyDraftSessionSnapshot(source: Uint8Array, limits: OstfpLimits, snapshot: Uint8Array, maxDocumentBytes: number) {
  const original = ByteSequence.capture(snapshot, maxDocumentBytes);
  const project = await inspectNativeOstfpDraft(source, limits);
  const { binding, visits, visitSegments } = await inspectBoundDraftSessionSnapshot(project.score.original, original);
  return Object.freeze({ original, binding, visits, visitSegments, anchor: visits.find(visit => visit.visitId === binding.visitId)! });
}

/** Attach one prepared snapshot without changing the Score, sources or history members. */
export async function attachDraftSessionSnapshot(source: Uint8Array, limits: OstfpLimits, snapshot: Uint8Array, maxDocumentBytes: number,
  id: string, path: string) {
  if (!identifier(id) || typeof path !== "string" || !path) throw new SdkError("SDK.INVALID_ARGUMENT", "Expected snapshot member ID and path.");
  const original = ByteSequence.capture(snapshot, maxDocumentBytes);
  const project = await inspectNativeOstfpDraft(source, limits);
  await inspectBoundDraftSessionSnapshot(project.score.original, original);
  if (project.memberPaths.some(member => zipPathKey(member) === zipPathKey(path))) {
    throw new SdkError("SDK.INVALID_MANIFEST", "Snapshot path collides with an existing member.");
  }
  const manifestBytes = project.readMember("manifest.json").copyBytes();
  const manifest = parseJson(manifestBytes) as { documents: { id: string; role: string }[] };
  if (manifest.documents.some(document => document.id === id || document.role === "distributedSession")) {
    throw new SdkError("SDK.INVALID_MANIFEST", "Package already declares the snapshot ID or role.");
  }
  const descriptor = { id, path, role: "distributedSession", family: "OSTF-Draft-Distributed-Session", version: "0.1.0-draft.1",
    required: false, sha256: (await original.identify()).sha256 };
  const updatedManifest = appendValidatedRootArrayMember(manifestBytes, "documents", descriptor, limits.maxExpandedBytes);
  const reserved = new Set(["mimetype", "manifest.json", project.scorePath]);
  const trailing: [string, ByteSequence][] = project.memberPaths.filter(member => !reserved.has(member)).map(member => [member, project.readMember(member)]);
  trailing.push([path, original]);
  const output = writeStoredOstfp(project.scorePath, project.readMember("mimetype"), updatedManifest, project.score.original, trailing, limits);
  return (await inspectNativeOstfpDraft(output.copyBytes(), limits)).original;
}

/** Validate explicitly supplied lifecycle records using the caller's authenticated authority identity. */
export async function verifyDraftSessionLifecycle(source: Uint8Array, limits: OstfpLimits, snapshot: Uint8Array,
  events: readonly Uint8Array[], maxDocumentBytes: number, authenticatedParticipantId: string) {
  if (events.length > 100001) throw new SdkError("SDK.RESOURCE_LIMIT", "Draft lifecycle event count exceeds its limit.");
  let remaining = limits.maxExpandedBytes;
  const originals = events.map(event => {
    if (event.byteLength > remaining) throw new SdkError("SDK.RESOURCE_LIMIT", "Draft lifecycle event bytes exceed their combined limit.");
    remaining -= event.byteLength;
    return ByteSequence.capture(event, maxDocumentBytes);
  });
  const project = await inspectNativeOstfpDraft(source, limits);
  const snapshotBytes = ByteSequence.capture(snapshot, maxDocumentBytes);
  const prepared = await inspectBoundDraftSessionSnapshot(project.score.original, snapshotBytes);
  const { sessionId, authorityParticipantId } = prepared.binding;
  if (authenticatedParticipantId !== authorityParticipantId) throw new SdkError("SDK.INVALID_ARGUMENT", "Draft lifecycle requires the authenticated authority.");
  let previous = await snapshotBytes.identify();
  const accepted = new Map<string, ArtifactIdentity>();
  const acceptedEvents: ByteSequence[] = [];
  const visitIndices = new Map(prepared.visits.map((visit, index) => [visit.visitId, index]));
  let visitIndex = visitIndices.get(prepared.binding.visitId)!;
  const roster = new Map<string, BaselineSessionParticipant>(prepared.binding.participants?.map(row => [row.participantId, row]));
  const tracks = prepared.binding.participants === undefined ? new Set<string>()
    : scoreTrackIds(parseJson(project.score.original.copyBytes()) as Record<string, unknown>);
  let state: "prepared" | "playing" | "stopped" = "prepared";
  let clock: { clockId: string; utcEpochMs: number } | undefined;
  for (const original of originals) {
    const value = parseJson(original.copyBytes(), "round-trip") as Record<string, unknown> | null;
    if (!value || !identifier(value.eventId)) throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid draft lifecycle event ID.");
    const identity = await original.identify();
    const earlier = accepted.get(value.eventId);
    if (earlier !== undefined) {
      if (!equalJson(earlier, identity)) throw new SdkError("SDK.IDEMPOTENCY_CONFLICT", "Draft event ID already binds different bytes.");
      continue;
    }
    const index = acceptedEvents.length;
    const kind = value.kind;
    if ((state === "prepared" && kind !== "sessionStarted" && kind !== "assignmentChanged") || state === "stopped" ||
        (state === "playing" && kind !== "visitChanged" && kind !== "sessionStopped" && kind !== "assignmentChanged")) {
      throw new SdkError("SDK.STALE_ARTIFACT", "Draft event is out of lifecycle order.");
    }
    const expected = { profile: "OSTF-Draft-Distributed-Session", profileVersion: "0.1.0-draft.1", recordType: "event",
      sessionId, issuerParticipantId: authorityParticipantId, eventId: value.eventId, prior: previous,
      baseStateRevision: index, resultStateRevision: index + 1, kind };
    if (kind === "assignmentChanged") {
      const participant = typeof value.participantId === "string" ? roster.get(value.participantId) : undefined;
      if (!participant || !validAssignedTracks(value.assignedTrackIds, tracks)) {
        throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Assignment requires a pinned participant and declared Score Tracks.");
      }
      if (!equalJson(value, { ...expected, participantId: participant.participantId, assignedTrackIds: value.assignedTrackIds })) {
        throw new SdkError("SDK.STALE_ARTIFACT", "Draft assignment does not match its prior state or has extra fields.");
      }
      roster.set(participant.participantId, Object.freeze({ ...participant, assignedTrackIds: Object.freeze([...value.assignedTrackIds]) }));
    } else if (kind === "sessionStopped") {
      if (!equalJson(value, expected)) throw new SdkError("SDK.STALE_ARTIFACT", "Draft stop does not match its prior event.");
      state = "stopped";
    } else {
      if (kind === "visitChanged") {
        const target = typeof value.targetVisitId === "string" ? visitIndices.get(value.targetVisitId) : undefined;
        if (target === undefined || target <= visitIndex) {
          throw new SdkError("SDK.STALE_ARTIFACT", "Draft Visit change must target a later Visit in the pinned Plan.");
        }
        visitIndex = target;
      }
      const anchor = prepared.visits[visitIndex];
      const position = value.position as { clockId?: unknown; utcEpochMs?: unknown } | undefined;
      if (!anchor || !identifier(position?.clockId) || typeof position.utcEpochMs !== "number" ||
          !Number.isSafeInteger(position.utcEpochMs) || position.utcEpochMs < 0 ||
          (clock && (clock.clockId !== position.clockId || position.utcEpochMs <= clock.utcEpochMs))) {
        throw new SdkError("SDK.STALE_ARTIFACT", "Draft event has an invalid Visit or clock anchor.");
      }
      clock = { clockId: position.clockId, utcEpochMs: position.utcEpochMs };
      if (!equalJson(value, { ...expected, position: { ...anchor, ...clock },
          ...(kind === "visitChanged" ? { targetVisitId: anchor.visitId } : {}) })) {
        throw new SdkError("SDK.STALE_ARTIFACT", "Draft event does not match the verified state and required anchor.");
      }
      state = "playing";
    }
    accepted.set(value.eventId, identity);
    acceptedEvents.push(original);
    previous = identity;
  }
  return Object.freeze({ sessionId, stateRevision: acceptedEvents.length, sessionStatus: state,
    visitId: prepared.visits[visitIndex]!.visitId, events: Object.freeze(acceptedEvents),
    ...(prepared.binding.participants === undefined ? {} : { participants: Object.freeze([...roster.values()]) }) });
}


export interface BaselineSessionParticipant {
  readonly participantId: string;
  readonly kind: "human" | "softwareAgent" | "physicalRobot";
  readonly assignedTrackIds: readonly string[];
}

export interface BaselineSessionEventEvidence {
  readonly eventId: string;
  readonly uncertaintyMs?: number;
  readonly effectivePerformanceTick?: number;
}

/** Check the fixed 0.7 state-event envelope against the host's current revision. */
export async function inspectBaselineSessionStateEvent(
  baselineScore: Uint8Array, snapshot: Uint8Array, event: Uint8Array, maxScoreBytes: number,
  maxDocumentBytes: number, authenticatedParticipantId: string, currentRevision: number,
  acceptedEvent?: Uint8Array,
) {
  const score = ByteSequence.capture(baselineScore, maxScoreBytes);
  const originalSnapshot = ByteSequence.capture(snapshot, maxDocumentBytes);
  const original = ByteSequence.capture(event, maxDocumentBytes);
  const acceptedOriginal = acceptedEvent === undefined ? undefined : ByteSequence.capture(acceptedEvent, maxDocumentBytes);
  const context = await inspectBaselineSessionContext(score, originalSnapshot, authenticatedParticipantId);
  return inspectBoundBaselineStateEvent(context, original, currentRevision, acceptedOriginal);
}

async function inspectBaselineSessionContext(score: ByteSequence, originalSnapshot: ByteSequence, authenticatedParticipantId: string) {
  const scoreBytes = score.copyBytes();
  validateCoreSongReferences(scoreBytes, scoreBytes.byteLength);
  const root = parseJson(scoreBytes) as Record<string, unknown>;
  const snap = parseJson(originalSnapshot.copyBytes(), "round-trip") as Record<string, unknown> | null;
  if (!snap || snap.profile !== "OSTF-Distributed-Session-0.7" || snap.recordType !== "snapshot" ||
      !identifier(snap.sessionId) || !identifier(snap.performancePlanId) || !identifier(snap.authorityParticipantId) ||
      !Number.isSafeInteger(snap.stateRevision) || Number(snap.stateRevision) < 0) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Expected a fixed Distributed 0.7 snapshot envelope.");
  }
  if (authenticatedParticipantId !== snap.authorityParticipantId) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "State event requires the authenticated session authority.");
  }
  const document = root.document as { id?: unknown; revisionId?: unknown } | undefined;
  const scoreIdentity = await score.identify();
  if (!identifier(document?.id) || !identifier(document.revisionId) || snap.scoreSha256 !== scoreIdentity.sha256 ||
      snap.documentId !== document.id || snap.revisionId !== document.revisionId) {
    throw new SdkError("SDK.STALE_ARTIFACT", "Snapshot does not match the supplied exact Score.");
  }
  const tracks = scoreTrackIds(root);
  const roster = validateRoster(snap.participants as BaselineSessionParticipant[], tracks, snap.authorityParticipantId);
  const plans = Array.isArray(root.performancePlans) ? root.performancePlans as Record<string, unknown>[] : [];
  const matchingPlans = plans.filter(plan => plan?.id === snap.performancePlanId);
  if (matchingPlans.length !== 1 || matchingPlans[0]?.mode !== "orderedFinite") {
    throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Snapshot does not identify one finite Score Performance Plan.");
  }
  return { score, originalSnapshot, root, snap, tracks, roster, plan: matchingPlans[0]!, planId: snap.performancePlanId, authenticatedParticipantId };
}

function inspectBoundBaselineStateEvent(context: Awaited<ReturnType<typeof inspectBaselineSessionContext>>,
  original: ByteSequence, currentRevision: number, acceptedOriginal?: ByteSequence, spend?: () => void) {
  if (!Number.isSafeInteger(currentRevision) || currentRevision < 0) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a nonnegative safe current revision.");
  }
  const { score, originalSnapshot, root, snap, tracks, roster, plan, planId, authenticatedParticipantId } = context;
  const value = parseJson(original.copyBytes(), "round-trip") as Record<string, unknown> | null;
  if (!value || value.profile !== snap.profile || value.recordType !== "event" || !identifier(value.eventId)) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Expected a fixed Distributed 0.7 event envelope.");
  }
  if (value.kind !== "sessionStateChanged") throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Expected a state-changing session event.");
  if (value.issuerParticipantId !== authenticatedParticipantId || currentRevision < Number(snap.stateRevision) ||
      ["sessionId", "documentId", "revisionId", "performancePlanId", "scoreSha256"].some(key => value[key] !== snap[key])) {
    throw new SdkError("SDK.STALE_ARTIFACT", "State event authority or session pin does not match.");
  }
  const base = value.baseStateRevision, result = value.resultStateRevision;
  if (acceptedOriginal !== undefined) {
    const prior = parseJson(acceptedOriginal.copyBytes(), "round-trip") as Record<string, unknown> | null;
    if (!prior || prior.eventId !== value.eventId || prior.profile !== value.profile || prior.recordType !== "event" ||
        prior.kind !== value.kind || prior.issuerParticipantId !== authenticatedParticipantId ||
        ["sessionId", "documentId", "revisionId", "performancePlanId", "scoreSha256"].some(key => prior[key] !== value[key]) ||
        typeof prior.resultStateRevision !== "number" || !Number.isSafeInteger(prior.resultStateRevision) ||
        prior.resultStateRevision <= 0 || prior.resultStateRevision > currentRevision) {
      throw new SdkError("SDK.INVALID_ARGUMENT", "Accepted event does not belong to the supplied session and revision.");
    }
    if (!equalJson(prior, value)) throw new SdkError("SDK.IDEMPOTENCY_CONFLICT", "Accepted event ID already binds a different JSON value.");
  } else if (base !== currentRevision) {
    throw new SdkError("SDK.STALE_ARTIFACT", "State event base revision does not match the current revision.");
  }
  if (typeof base !== "number" || !Number.isSafeInteger(base) || base < 0 || base >= Number.MAX_SAFE_INTEGER ||
      result !== base + 1) {
    throw new SdkError("SDK.STALE_ARTIFACT", "State event revisions do not describe one safe advance.");
  }
  if (!Number.isSafeInteger(value.effectivePerformanceTick) || Number(value.effectivePerformanceTick) < 0) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Expected a nonnegative effective Performance Tick.");
  }
  const changeKind = inspectBaselineStatePayload(value.payload, Number(value.effectivePerformanceTick),
    root, plan, planId, roster, tracks, spend);
  return Object.freeze({ scope: "baseline-session-state-event-envelope" as const, original, originalSnapshot, score,
    eventId: value.eventId, resultStateRevision: acceptedOriginal === undefined ? base + 1 : currentRevision, changeKind,
    replayed: acceptedOriginal !== undefined, ...(acceptedOriginal === undefined ? {} : { acceptedOriginal }) });
}

/** Derive state from a trusted positionless prepared snapshot and received events. */
export async function verifyBaselineSessionStateHistory(baselineScore: Uint8Array, snapshot: Uint8Array,
  events: readonly Uint8Array[], limits: OstfpLimits, maxDocumentBytes: number, authenticatedParticipantId: string) {
  if (events.length > 100001) throw new SdkError("SDK.RESOURCE_LIMIT", "Session event count exceeds its limit.");
  const score = ByteSequence.capture(baselineScore, limits.maxExpandedBytes);
  const originalSnapshot = ByteSequence.capture(snapshot, maxDocumentBytes);
  let remaining = limits.maxExpandedBytes - originalSnapshot.byteLength;
  if (remaining < 0) throw new SdkError("SDK.RESOURCE_LIMIT", "Session history exceeds its combined byte limit.");
  const originals = events.map(event => {
    remaining -= event.byteLength;
    if (remaining < 0) throw new SdkError("SDK.RESOURCE_LIMIT", "Session history exceeds its combined byte limit.");
    return ByteSequence.capture(event, maxDocumentBytes);
  });
  const context = await inspectBaselineSessionContext(score, originalSnapshot, authenticatedParticipantId);
  if (context.snap.sessionStatus !== "prepared" || Object.hasOwn(context.snap, "position")) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "State history requires a positionless prepared snapshot.");
  }
  let revision = Number(context.snap.stateRevision);
  let state: "prepared" | "playing" | "stopped" = "prepared";
  let position: Readonly<Record<string, unknown>> | undefined;
  const participants = new Map(context.roster.map(row => [row.participantId, row]));
  const accepted = new Map<string, ByteSequence>();
  let checks = 0;
  const spend = () => { if (++checks > 100000) throw new SdkError("SDK.RESOURCE_LIMIT", "Session history traversal limit exceeded."); };
  for (const original of originals) {
    const event = parseJson(original.copyBytes(), "round-trip") as Record<string, unknown> | null;
    const retained = typeof event?.eventId === "string" ? accepted.get(event.eventId) : undefined;
    const inspected = inspectBoundBaselineStateEvent(context, original, revision, retained, spend);
    if (inspected.replayed) continue;
    const kind = inspected.changeKind;
    const payload = event!.payload as Record<string, unknown>;
    if (state === "stopped" || (kind === "sessionStarted" && state !== "prepared") ||
        ((kind === "visitChanged" || kind === "sessionStopped") && state !== "playing")) {
      throw new SdkError("SDK.STALE_ARTIFACT", "State event is out of lifecycle order.");
    }
    if (kind === "sessionStarted" || kind === "visitChanged") {
      const next = payload.position as Record<string, unknown>;
      if (position !== undefined && (position.clockDomainId !== next.clockDomainId ||
          position.visitId === next.visitId || Number(next.performanceTick) <= Number(position.performanceTick))) {
        throw new SdkError("SDK.STALE_ARTIFACT", "State event must move forward to a distinct Visit on the same clock.");
      }
      position = Object.freeze({ ...next });
      state = "playing";
    } else if (kind === "sessionStopped") {
      state = "stopped";
    } else {
      const id = payload.participantId as string;
      participants.set(id, Object.freeze({ ...participants.get(id)!, assignedTrackIds: Object.freeze([...(payload.assignedTrackIds as string[])]) }));
    }
    accepted.set(inspected.eventId, original);
    revision = inspected.resultStateRevision;
  }
  return Object.freeze({ originalSnapshot, score, sessionId: context.snap.sessionId, sessionStatus: state, stateRevision: revision,
    position, participants: Object.freeze([...participants.values()]), events: Object.freeze([...accepted.values()]) });
}

function inspectBaselineStatePayload(raw: unknown, tick: number, score: Record<string, unknown>, plan: Record<string, unknown>,
  planId: string, roster: readonly BaselineSessionParticipant[], tracks: ReadonlySet<string>, sharedSpend?: () => void) {
  const invalid = () => new SdkError("SDK.INVALID_STRUCTURE", "Invalid Distributed 0.7 state-event payload.");
  if (!raw || typeof raw !== "object" || Array.isArray(raw)) throw invalid();
  const payload = raw as Record<string, unknown>;
  const kind = payload.changeKind;
  if (kind === "sessionStopped") {
    if (Object.keys(payload).length !== 1) throw invalid();
    return kind;
  }
  if (kind === "assignmentChanged") {
    if (Object.keys(payload).length !== 3 || !identifier(payload.participantId) || !Array.isArray(payload.assignedTrackIds) ||
        new Set(payload.assignedTrackIds).size !== payload.assignedTrackIds.length || !payload.assignedTrackIds.every(identifier)) throw invalid();
    if (!roster.some(row => row.participantId === payload.participantId) || !validAssignedTracks(payload.assignedTrackIds, tracks)) {
      throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Assignment refers to an unknown participant or Score Track.");
    }
    return kind;
  }
  if (kind !== "sessionStarted" && kind !== "visitChanged") throw invalid();
  const position = payload.position as Record<string, unknown> | undefined;
  if (!position || typeof position !== "object" || Array.isArray(position) ||
      Object.keys(payload).length !== (kind === "visitChanged" ? 3 : 2) ||
      !identifier(position.visitId) || !identifier(position.clockDomainId) || position.performancePlanId !== planId ||
      !Number.isSafeInteger(position.sourceTick) || Number(position.sourceTick) < 0 || position.performanceTick !== tick ||
      typeof position.uncertaintyMs !== "number" || !Number.isFinite(position.uncertaintyMs) || position.uncertaintyMs < 0 ||
      !baselineEpoch(position.epochUtc) ||
      Object.keys(position).some(key => !["visitId", "clockDomainId", "performancePlanId", "sourceTick",
        "performanceTick", "uncertaintyMs", "epochUtc", "tempoBpm"].includes(key)) ||
      (kind === "visitChanged" && position.visitId !== payload.targetVisitId)) throw invalid();
  let count = 0;
  const spend = sharedSpend ?? (() => { if (++count > 100000) throw new SdkError("SDK.RESOURCE_LIMIT", "Session Visit traversal limit exceeded."); });
  let cursor = 0;
  let matched = false;
  const visits = orderedFiniteVisits(plan, spend);
  const ids = new Set<string>();
  for (const visit of visits) {
    spend();
    if (!identifier(visit?.id) || ids.has(visit.id)) throw invalid();
    ids.add(visit.id);
    const ranges = visitSourceRanges(score, visit, spend);
    for (const [index, [start, end]] of ranges.entries()) {
      const limit = cursor + (end - start);
      if (!Number.isSafeInteger(limit)) throw invalid();
      if (visit.id === position.visitId && tick >= cursor && tick < limit &&
          position.sourceTick === start + (tick - cursor) && (kind !== "visitChanged" || (index === 0 && tick === cursor))) {
        matched = true;
      }
      cursor = limit;
    }
  }
  if (!matched) throw new SdkError("SDK.STALE_ARTIFACT", "State event position does not match its pinned Visit.");
  const tempo = sourceTempos(score, spend)?.reverse().find(point => point.at <= Number(position.sourceTick));
  if (!tempo) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "State event has no effective Score tempo.");
  if (position.tempoBpm !== undefined) {
    const bpm = position.tempoBpm;
    if (typeof bpm !== "number" || !Number.isFinite(bpm) || bpm <= 0) throw invalid();
    const fraction = bpmFraction(bpm);
    if (fraction[0] * tempo.bpm[1] !== tempo.bpm[0] * fraction[1]) {
      throw new SdkError("SDK.STALE_ARTIFACT", "State event tempo differs from the pinned Score.");
    }
  }
  return kind;
}

function baselineEpoch(value: unknown): boolean {
  if (typeof value !== "string" ||
      !/^\d{4}-\d{2}-\d{2}[Tt](?:[01]\d|2[0-3]):[0-5]\d:[0-5]\d(?:\.\d+)?(?:[Zz]|[+-](?:[01]\d|2[0-3]):[0-5]\d)$/u.test(value) ||
      value.startsWith("0000") || !Number.isFinite(Date.parse(value))) return false;
  const localDate = value.slice(0, 10);
  const midnight = new Date(`${localDate}T00:00:00Z`);
  return Number.isFinite(midnight.valueOf()) && midnight.toISOString().slice(0, 10) === localDate;
}

/** Reissue an authenticated draft lifecycle as a distinct 0.7 session. */
export async function projectDraftSessionLifecycleToBaseline(
  source: Uint8Array, limits: OstfpLimits, snapshot: Uint8Array, events: readonly Uint8Array[],
  baselineScore: Uint8Array, maxDocumentBytes: number, authenticatedParticipantId: string,
  sessionId: string, evidence: readonly BaselineSessionEventEvidence[],
) {
  if (!identifier(sessionId) || evidence.length > 100001) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a new baseline session ID and bounded event evidence.");
  }
  const evidenceById = new Map<string, BaselineSessionEventEvidence>();
  for (const row of evidence) {
    if (!identifier(row?.eventId) || evidenceById.has(row.eventId)) {
      throw new SdkError("SDK.INVALID_ARGUMENT", "Expected one evidence record per accepted event ID.");
    }
    evidenceById.set(row.eventId, { ...row });
  }
  const sourceCopy = ByteSequence.capture(source, limits.maxArchiveBytes).copyBytes();
  const snapshotCopy = ByteSequence.capture(snapshot, maxDocumentBytes).copyBytes();
  const baselineCopy = ByteSequence.capture(baselineScore, limits.maxExpandedBytes).copyBytes();
  const lifecycle = await verifyDraftSessionLifecycle(sourceCopy, limits, snapshotCopy, events, maxDocumentBytes,
    authenticatedParticipantId);
  const prepared = await verifyDraftSessionSnapshot(sourceCopy, limits, snapshotCopy, maxDocumentBytes);
  if (sessionId === prepared.binding.sessionId || prepared.binding.participants === undefined) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Baseline event projection requires a distinct session ID and pinned participants.");
  }
  const projected = await authorBaselinePreparedSession(sourceCopy, limits, snapshotCopy, baselineCopy,
    prepared.binding.participants, maxDocumentBytes);
  const baseline: Record<string, unknown> = { ...parseJson(projected.output.copyBytes()) as Record<string, unknown>, sessionId };
  const encode = (value: unknown) => ByteSequence.capture(new TextEncoder().encode(JSON.stringify(value)), maxDocumentBytes);
  const output = encode(baseline);
  let remaining = limits.maxExpandedBytes - output.byteLength;
  if (remaining < 0) throw new SdkError("SDK.RESOURCE_LIMIT", "Projected session records exceed the combined byte limit.");
  const projectedEvents = lifecycle.events.map(original => {
    const event = parseJson(original.copyBytes()) as {
      eventId: string; kind: string; issuerParticipantId: string; baseStateRevision: number; resultStateRevision: number;
      position?: { visitId: string; sourceTick: number; performanceTick: number; clockId: string; utcEpochMs: number };
      targetVisitId?: string; participantId?: string; assignedTrackIds?: string[];
    };
    const supplied = evidenceById.get(event.eventId);
    if (supplied === undefined) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Missing projection evidence for a draft event.");
    evidenceById.delete(event.eventId);
    let tick: number;
    const payload: Record<string, unknown> = { changeKind: event.kind };
    if (event.position) {
      const { visitId, sourceTick, performanceTick, clockId, utcEpochMs } = event.position;
      if (typeof supplied.uncertaintyMs !== "number" || !Number.isFinite(supplied.uncertaintyMs) ||
          supplied.uncertaintyMs < 0 || supplied.effectivePerformanceTick !== undefined || utcEpochMs > 253402300799999) {
        throw new SdkError("SDK.INVALID_ARGUMENT", "Anchored projection needs clock uncertainty and a representable UTC timestamp.");
      }
      tick = performanceTick;
      payload.position = { performancePlanId: baseline.performancePlanId, visitId, sourceTick, performanceTick,
        clockDomainId: clockId, epochUtc: new Date(utcEpochMs).toISOString(), uncertaintyMs: supplied.uncertaintyMs };
      if (event.targetVisitId !== undefined) payload.targetVisitId = event.targetVisitId;
    } else {
      if (typeof supplied.effectivePerformanceTick !== "number" || !Number.isSafeInteger(supplied.effectivePerformanceTick) ||
          supplied.effectivePerformanceTick < 0 || supplied.uncertaintyMs !== undefined) {
        throw new SdkError("SDK.INVALID_ARGUMENT", "Positionless projection needs an explicit effective Performance Tick.");
      }
      tick = supplied.effectivePerformanceTick;
      if (event.kind === "assignmentChanged") Object.assign(payload, { participantId: event.participantId, assignedTrackIds: event.assignedTrackIds });
    }
    const bytes = encode({ profile: baseline.profile, recordType: "event", sessionId, documentId: baseline.documentId,
      revisionId: baseline.revisionId, performancePlanId: baseline.performancePlanId, scoreSha256: baseline.scoreSha256,
      eventId: event.eventId, issuerParticipantId: event.issuerParticipantId, baseStateRevision: event.baseStateRevision,
      resultStateRevision: event.resultStateRevision, kind: "sessionStateChanged", effectivePerformanceTick: tick, payload });
    remaining -= bytes.byteLength;
    if (remaining < 0) throw new SdkError("SDK.RESOURCE_LIMIT", "Projected session records exceed the combined byte limit.");
    return Object.freeze({ original, output: bytes });
  });
  if (evidenceById.size) throw new SdkError("SDK.INVALID_ARGUMENT", "Projection evidence refers to an unaccepted event.");
  return Object.freeze({ original: prepared.original, output, events: Object.freeze(projectedEvents) });
}

/** Author a positionless 0.7 prepared snapshot pinned to the projected Score. */
export async function authorBaselinePreparedSession(
  source: Uint8Array, limits: OstfpLimits, snapshot: Uint8Array, baselineScore: Uint8Array,
  participants: readonly BaselineSessionParticipant[], maxDocumentBytes: number,
) {
  const draft = await inspectNativeOstfpDraft(source, limits);
  return authorBoundBaselinePreparedSession(draft, limits, snapshot, baselineScore, participants, maxDocumentBytes);
}

export async function authorBoundBaselinePreparedSession(
  draft: Pick<Awaited<ReturnType<typeof inspectNativeOstfpDraft>>, "original"> & {
    score: { original: ByteSequence; version: "6.0.0-draft.1" | "6.0.0" };
  }, limits: OstfpLimits, snapshot: Uint8Array, baselineScore: Uint8Array,
  participants: readonly BaselineSessionParticipant[], maxDocumentBytes: number,
) {
  const original = ByteSequence.capture(snapshot, maxDocumentBytes);
  const inspect = draft.score.version === "6.0.0" ? inspectBoundCandidateSessionSnapshot : inspectBoundDraftSessionSnapshot;
  const { binding, visits } = await inspect(draft.score.original, original);
  const score = ByteSequence.capture(baselineScore, limits.maxExpandedBytes);
  const expected = replaceValidatedNestedString(draft.score.original.copyBytes(), null, "version", "5.4.0", limits.maxExpandedBytes);
  const scoreIdentity = await score.identify();
  if (scoreIdentity.sha256 !== (await expected.identify()).sha256 || score.byteLength !== expected.byteLength) {
    throw new SdkError("SDK.STALE_ARTIFACT", "Baseline Score differs from the projected source Score.");
  }
  const bytes = score.copyBytes();
  validateCoreSongReferences(bytes, limits.maxExpandedBytes);
  const value = parseJson(bytes) as { tracks: { id: string }[] };
  const tracks = new Set(value.tracks.map(track => track.id));
  const participantIds = new Set<string>();
  if (!Array.isArray(participants) || !participants.length) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Prepared session requires explicit participants.");
  }
  const roster = participants.map(participant => {
    if (!participant || !identifier(participant.participantId) || participantIds.has(participant.participantId) ||
        !["human", "softwareAgent", "physicalRobot"].includes(participant.kind) || !Array.isArray(participant.assignedTrackIds) ||
        new Set(participant.assignedTrackIds).size !== participant.assignedTrackIds.length ||
        participant.assignedTrackIds.some((id: string) => !tracks.has(id))) {
      throw new SdkError("SDK.INVALID_ARGUMENT", "Invalid participant, kind or assigned Score Track.");
    }
    participantIds.add(participant.participantId);
    return { participantId: participant.participantId, kind: participant.kind, assignedTrackIds: [...participant.assignedTrackIds] };
  });
  if (!participantIds.has(binding.authorityParticipantId)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "The draft authority must appear in the baseline participant roster.");
  }
  if (binding.participants !== undefined && !equalJson(roster, binding.participants)) {
    throw new SdkError("SDK.STALE_ARTIFACT", "Projection roster differs from the pinned draft participants.");
  }
  const { sessionId, documentId, revisionId, performancePlanId, authorityParticipantId } = binding;
  const output = ByteSequence.capture(new TextEncoder().encode(JSON.stringify({
    profile: "OSTF-Distributed-Session-0.7", recordType: "snapshot", sessionId, documentId, revisionId,
    performancePlanId, scoreSha256: scoreIdentity.sha256, sessionStatus: "prepared", stateRevision: 0,
    authorityParticipantId, participants: roster,
  })), maxDocumentBytes);
  return Object.freeze({ original, originalIdentity: await original.identify(), output, outputIdentity: await output.identify(),
    scoreIdentity, sourceArchiveIdentity: await draft.original.identify(), anchor: visits.find(visit => visit.visitId === binding.visitId)! });
}
