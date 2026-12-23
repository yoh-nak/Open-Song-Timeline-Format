import { SdkError } from "./errors.js";
import { ByteSequence, type ArtifactIdentity } from "./index.js";
import { inspectCoreVersion } from "./core.js";
import { extendValidatedScaleTargets, parseJson, replaceValidatedClipNoteRows } from "./json.js";
import { copyDraftToolProposal, draftToolProposalByteLimit } from "./tool-negotiation.js";
import { orderedFiniteVisits, requireCoreNoteEditExtensionReview, visitSourceRanges, visitTickRange } from "./validation.js";

export interface DraftSplitNote {
  readonly noteId: string;
  readonly startTick: number;
  readonly endTick: number;
}

export interface DraftNoteSplit {
  readonly noteId: string;
  readonly strokes: readonly { readonly startTick: number; readonly endTick: number; readonly velocity: number }[];
}

/** Prepare an edit to direct Notes in a basic standalone Core 5.4 Score. */
export async function writeDraftCoreNoteSplits(
  source: Uint8Array, expected: ArtifactIdentity, maxBytes: number, trackId: string, clipId: string,
  selectedIds: readonly string[], proposal: Uint8Array, newNoteIds: readonly string[],
) {
  const original = ByteSequence.capture(source, maxBytes);
  const { sha256, byteLength } = expected;
  if (!Array.isArray(selectedIds) || !Array.isArray(newNoteIds)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected Note ID arrays.");
  }
  const selection = [...selectedIds];
  const request = copyDraftToolProposal(proposal);
  const additions = [...newNoteIds];
  const identity = await original.identify();
  if (identity.sha256 !== sha256 || identity.byteLength !== byteLength) {
    throw new SdkError("SDK.STALE_ARTIFACT", "Core bytes changed since the Note split selection.");
  }
  const bytes = original.copyBytes();
  const root = parseJson(bytes) as { tracks: { id: string; directions?: unknown; instrument?: { playablePitchRange?: unknown }; clips?: { id: string; start: number; duration: number; notes: Record<string, unknown>[] }[] }[];
    version?: unknown; lyrics: Record<string, unknown>; harmony: Record<string, unknown>; song: Record<string, unknown>; timeline: Record<string, unknown>; performancePlans?: unknown };
  const version = root?.version;
  if (version !== "5.4.0" && version !== "6.0.0-draft.1" && version !== "6.0.0") {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Expected OSTF Core 5.4.0, 6.0.0-draft.1 or 6.0.0.");
  }
  inspectCoreVersion(original, root, version);
  const fields = (value: unknown, allowed: string): value is Record<string, unknown> =>
    value !== null && typeof value === "object" && !Array.isArray(value) && Object.keys(value).every(key => allowed.split(" ").includes(key));
  const rootFields = "format version ppq song timeline harmony tracks soundSlots lyrics resources performancePlans extensions";
  if (!fields(root, version === "5.4.0" ? rootFields : rootFields + " document") ||
      !Object.values(root.lyrics).every(value => Array.isArray(value) && !value.length) ||
      !fields(root.harmony, "chords scales") || !Array.isArray(root.harmony.chords) ||
      (root.harmony.scales !== undefined && !Array.isArray(root.harmony.scales))) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Core references require separate Note split review.");
  }
  if (root.tracks.some(track => !track || (track.clips !== undefined && !Array.isArray(track.clips)) ||
      (track.clips ?? []).some(clip => !clip || (clip.notes !== undefined && !Array.isArray(clip.notes))))) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Expected Track, Clip and Note containers.");
  }
  const id = (value: unknown): value is string => typeof value === "string" && value.length > 0;
  const invalidDirection = () => new SdkError("SDK.INVALID_STRUCTURE", "Invalid playingRole Direction or Visit replacement for Note split.");
  const roleCache = new Map<object, Map<string, { role: string; start: number; end: number }>>();
  let checks = 0;
  const spend = () => {
    if (++checks > 100000) throw new SdkError("SDK.RESOURCE_LIMIT", "Performance Plan Note split check limit exceeded.");
  };
  function roleDirections(track: typeof root.tracks[number]) {
    const cached = roleCache.get(track);
    if (cached !== undefined) return cached;
    const rows = track.directions === undefined ? [] : track.directions;
    if (!Array.isArray(rows)) throw invalidDirection();
    const roles = new Map<string, { role: string; start: number; end: number }>();
    const ids = new Set<string>();
    for (const direction of rows) {
      spend();
      if (!direction || !id(direction.id) || ids.has(direction.id)) throw invalidDirection();
      ids.add(direction.id);
      if (direction.type !== "playingRole") continue;
      if (!fields(direction, "id start duration label instruction type parameters") ||
          (direction.label !== undefined && typeof direction.label !== "string") ||
          (direction.instruction !== undefined && typeof direction.instruction !== "string") ||
          !fields(direction.parameters, "role") || !id(direction.parameters.role)) throw invalidDirection();
      const [start, end] = visitTickRange(direction.start, direction.duration);
      roles.set(direction.id as string, { role: direction.parameters.role, start, end });
    }
    const ordered = [...roles.values()].sort((a, b) => a.start - b.start);
    if (ordered.some((row, i) => i > 0 && row.start < ordered[i - 1]!.end)) throw invalidDirection();
    roleCache.set(track, roles);
    return roles;
  }
  if (root.performancePlans !== undefined) {
    const invalidPlan = () => new SdkError("SDK.INVALID_STRUCTURE", "Invalid Performance Plan for Note split.");
    const plans = root.performancePlans;
    if (!Array.isArray(plans)) throw invalidPlan();
    const planIds = new Set<string>();
    const owners = new Map<string, typeof root.tracks[number] | null>();
    for (const track of root.tracks) owners.set(track.id, owners.has(track.id) ? null : track);
    for (const plan of plans) {
      spend();
      if (!fields(plan, "id name mode defaultRealization visits") || !id(plan.id) || planIds.has(plan.id) ||
          plan.mode !== "orderedFinite" || !["fixed", "silent", "unspecified"].includes(plan.defaultRealization as string) ||
          (plan.name !== undefined && typeof plan.name !== "string") || !Array.isArray(plan.visits) || !plan.visits.length) {
        throw invalidPlan();
      }
      planIds.add(plan.id);
      const visitIds = new Set<string>();
      for (const visit of orderedFiniteVisits(plan, spend)) {
        if (!fields(visit, "id ordinal label sourceSectionIds sourceRange parts") || !id(visit.id) || visitIds.has(visit.id) ||
            (visit.label !== undefined && typeof visit.label !== "string") || !Array.isArray(visit.parts) ||
            (visit.sourceRange !== undefined && !fields(visit.sourceRange, "start duration"))) throw invalidPlan();
        visitIds.add(visit.id);
        const ranges = visitSourceRanges(root, visit, spend);
        const parts = new Set<string>();
        for (const part of visit.parts) {
          spend();
          if (!fields(part, "trackId realization role replacesDirectionIds") || !id(part.trackId) || !owners.get(part.trackId) ||
              parts.has(part.trackId) || !["fixed", "open", "silent"].includes(part.realization as string) ||
              (part.role !== undefined && !id(part.role))) throw invalidPlan();
          parts.add(part.trackId);
          const replacements = part.replacesDirectionIds === undefined ? [] : part.replacesDirectionIds;
          if (!Array.isArray(replacements) || replacements.some(value => !id(value)) ||
              new Set(replacements).size !== replacements.length || (replacements.length && part.role === undefined)) {
            throw invalidDirection();
          }
          if (part.role !== undefined) {
            const intersecting = new Map<string, string>();
            for (const [directionId, direction] of roleDirections(owners.get(part.trackId)!)) {
              if (ranges.some(([from, to]) => {
                spend();
                return direction.start < to && from < direction.end;
              })) intersecting.set(directionId, direction.role);
            }
            const replaced = new Set(replacements);
            if (replacements.some(directionId => !intersecting.has(directionId)) ||
                [...intersecting].some(([directionId, role]) => role !== part.role && !replaced.has(directionId))) {
              throw invalidDirection();
            }
          }
        }
      }
    }
  }
  const tracks = root.tracks.filter(track => track?.id === trackId);
  const clips = tracks.length === 1 ? tracks[0]!.clips?.filter(clip => clip?.id === clipId) : undefined;
  if (clips?.length !== 1) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Missing or ambiguous Clip owner.");
  const track = tracks[0]!;
  const clip = clips[0]!;
  if (!fields(track, "id name role instrument enabled clips trackType preferredView soundSource directions") ||
      !fields(clip, "id name start duration enabled notes") || !Array.isArray(clip.notes) ||
      !Number.isSafeInteger(clip.start) || clip.start < 0 || !Number.isSafeInteger(clip.duration) ||
      clip.duration < 1 || clip.duration > Number.MAX_SAFE_INTEGER - clip.start) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Clip is outside the supported Note split scope.");
  }
  roleDirections(track);
  const pitchIntervals: (readonly [number, number])[] = [];
  const improvisationIntervals: (readonly [number, number])[] = [];
  const tonic = (value: unknown) => fields(value, "step alter") &&
    ["A", "B", "C", "D", "E", "F", "G"].includes(value.step as string) &&
    typeof value.alter === "number" && Number.isInteger(value.alter) && Math.abs(value.alter) <= 2;
  const intervals = (values: unknown, max: number) => Array.isArray(values) && values.includes(0) &&
    new Set(values).size === values.length && values.every(value => Number.isInteger(value) && value >= 0 && value <= max);
  const scaleFields = (scale: Record<string, unknown>) => tonic(scale.tonic) &&
    (scale.label === undefined || typeof scale.label === "string") && intervals(scale.intervals, 11);
  const chordIds = new Set<string>();
  for (const chord of root.harmony.chords as unknown[]) {
    spend();
    if (!fields(chord, "id start duration label root intervals bass voicing") || !id(chord.id) || chordIds.has(chord.id) ||
        !id(chord.label) || ((chord.root !== undefined || chord.intervals !== undefined) &&
          (!tonic(chord.root) || !intervals(chord.intervals, 35))) ||
        (chord.bass !== undefined && !tonic(chord.bass))) {
      throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid Harmony Chord for Note split.");
    }
    visitTickRange(chord.start, chord.duration);
    chordIds.add(chord.id);
    const voicing = chord.voicing;
    if (voicing !== undefined && (!fields(voicing, "pitches velocities") || !Array.isArray(voicing.pitches) ||
        !voicing.pitches.length || voicing.pitches.some(pitch => !Number.isInteger(pitch) || pitch < 0 || pitch > 127) ||
        (voicing.velocities !== undefined && (!Array.isArray(voicing.velocities) ||
          voicing.velocities.length !== voicing.pitches.length || voicing.velocities.some(value =>
            value !== null && (!Number.isInteger(value) || value < 1 || value > 127)))))) {
      throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid Harmony Chord voicing for Note split.");
    }
  }
  const harmonyRanges = new Map<string, readonly [number, number]>();
  const scales = root.harmony.scales as unknown[] | undefined;
  const noteTargets: { scaleIndex: number; targetIndex: number; noteId: string }[] = [];
  if (scales?.length) {
    const counts = new Map<string, number>();
    const index = (type: string, owner: { id?: unknown } | null) => {
      spend();
      if (id(owner?.id)) {
        const key = JSON.stringify([type, owner.id]);
        counts.set(key, (counts.get(key) ?? 0) + 1);
      }
    };
    for (const owner of root.tracks) {
      index("track", owner);
      for (const item of owner.clips ?? []) {
        index("clip", item);
        for (const note of item.notes ?? []) index("note", note);
      }
    }
    for (const section of root.timeline.sections as ({ id?: unknown } | null)[]) index("section", section);
    for (const chordId of chordIds) index("chord", { id: chordId });
    for (const [scaleIndex, scale] of scales.entries()) {
      spend();
      if (!fields(scale, "id start duration tonic intervals label targets") ||
          !id(scale.id) || harmonyRanges.has(scale.id) || !scaleFields(scale)) {
        throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid Harmony Scale for Note split.");
      }
      harmonyRanges.set(scale.id, visitTickRange(scale.start, scale.duration));
      if (scale.targets === undefined) continue;
      if (!Array.isArray(scale.targets) || scale.targets.length === 0) {
        throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid Harmony Scale targets for Note split.");
      }
      const seen = new Set<string>();
      for (const [targetIndex, target] of scale.targets.entries()) {
        spend();
        if (!fields(target, "type id") || !id(target.id) ||
            !["section", "track", "clip", "chord", "note"].includes(target.type as string)) {
          throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid Harmony Scale target for Note split.");
        }
        const key = JSON.stringify([target.type, target.id]);
        if (seen.has(key) || counts.get(key) !== 1) {
          throw new SdkError("SDK.INVALID_STRUCTURE", "Duplicate or unresolved Harmony Scale target for Note split.");
        }
        seen.add(key);
        if (target.type === "note") noteTargets.push({ scaleIndex, targetIndex, noteId: target.id });
      }
    }
  }
  const supportedKey = (key: unknown) => fields(key, "state tonic mode label") && key.state === "tonal" &&
    tonic(key.tonic) && (key.label === undefined || typeof key.label === "string") &&
    ["major", "minor", "dorian", "phrygian", "lydian", "mixolydian", "locrian"].includes(key.mode as string);
  let keyChanges: { at: number; key: unknown }[] | undefined;
  const pitchBounds = (range: Record<string, unknown>) => {
    const { lowPitch, highPitch } = range;
    if (typeof lowPitch !== "number" || typeof highPitch !== "number" || !Number.isInteger(lowPitch) ||
        !Number.isInteger(highPitch) || lowPitch < 0 || highPitch > 127 || lowPitch > highPitch) {
      throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid Note split pitch range bounds.");
    }
    return { lowPitch, highPitch };
  };
  for (const direction of Array.isArray(track.directions) ? track.directions : []) {
    if (direction.type === "playingRole") continue;
    if (direction.type === "vendor") {
      const point = Object.hasOwn(direction, "at");
      const parameters = direction.parameters;
      if (!fields(direction, point ? "id at label instruction type parameters" : "id start duration label instruction type parameters") ||
          (direction.label !== undefined && typeof direction.label !== "string") ||
          (direction.instruction !== undefined && typeof direction.instruction !== "string") ||
          !fields(parameters, "namespace name version data") ||
          typeof parameters.namespace !== "string" ||
          !/^[a-z][a-z0-9-]*(?:\.[a-z][a-z0-9-]*){2,}(?![\s\S])/u.test(parameters.namespace) ||
          parameters.namespace.startsWith("org.ostf.") ||
          typeof parameters.name !== "string" || !parameters.name.length ||
          (parameters.version !== undefined && (typeof parameters.version !== "string" || !parameters.version.length)) ||
          !parameters.data || typeof parameters.data !== "object" || Array.isArray(parameters.data)) {
        throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid vendor Direction for Note split.");
      }
      if (point) {
        if (typeof direction.at !== "number" || !Number.isSafeInteger(direction.at) || direction.at < 0) {
          throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid vendor Direction point Tick.");
        }
      } else {
        visitTickRange(direction.start, direction.duration);
      }
      continue;
    }
    if (!fields(direction, "id start duration label instruction type parameters") ||
        (direction.label !== undefined && typeof direction.label !== "string") ||
        (direction.instruction !== undefined && typeof direction.instruction !== "string")) {
      throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid Direction fields for Note split.");
    }
    const interval = visitTickRange(direction.start, direction.duration);
    if (direction.type === "improvisation") {
      const parameters = direction.parameters;
      if (!fields(parameters, "pitchSource adherence") || (parameters.adherence !== "strict" && parameters.adherence !== "preferred") ||
          !fields(parameters.pitchSource, "type scale scaleIds")) {
        throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid improvisation Direction for Note split.");
      }
      const source = parameters.pitchSource;
      if (source.type === "explicitScale") {
        if (!fields(source, "type scale") || !fields(source.scale, "tonic intervals label") || !scaleFields(source.scale)) {
          throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid explicitScale for Note split.");
        }
      } else if (source.type === "songScale") {
        const scale = root.song.scale;
        if (!fields(source, "type") || !fields(scale, "id tonic intervals label") || !id(scale.id) || !scaleFields(scale)) {
          throw new SdkError("SDK.INVALID_STRUCTURE", "Unresolved songScale for Note split.");
        }
      } else if (source.type === "harmonyScales") {
        if (!fields(source, "type scaleIds") || !Array.isArray(source.scaleIds) || !source.scaleIds.length ||
            new Set(source.scaleIds).size !== source.scaleIds.length) {
          throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid harmonyScales reference for Note split.");
        }
        const ranges: [number, number][] = [];
        for (const scaleId of source.scaleIds) {
          spend();
          const range = id(scaleId) ? harmonyRanges.get(scaleId) : undefined;
          if (range === undefined) throw new SdkError("SDK.INVALID_STRUCTURE", "Unresolved harmonyScales reference for Note split.");
          const start = Math.max(range[0], interval[0]), end = Math.min(range[1], interval[1]);
          if (start < end) ranges.push([start, end]);
        }
        ranges.sort((a, b) => a[0] - b[0]);
        if (ranges.some(([start], i) => i > 0 && start < ranges[i - 1]![1])) {
          throw new SdkError("SDK.INVALID_STRUCTURE", "Overlapping harmonyScales inside improvisation Direction.");
        }
      } else if (source.type === "effectiveKeyScale") {
        if (!fields(source, "type")) throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid effectiveKeyScale reference.");
        if (keyChanges === undefined) {
          const entries = root.timeline.keyChanges === undefined ? [] : root.timeline.keyChanges;
          if (!Array.isArray(entries)) throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid Key changes for Note split.");
          const times = new Set<number>();
          const ids = new Set<string>();
          keyChanges = entries.map(entry => {
            spend();
            if (!fields(entry, "id at key label") || !id(entry.id) || ids.has(entry.id) || typeof entry.at !== "number" ||
                !Number.isSafeInteger(entry.at) || entry.at <= 0 || times.has(entry.at) || entry.key === undefined ||
                (entry.label !== undefined && typeof entry.label !== "string")) {
              throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid Key changes for Note split.");
            }
            ids.add(entry.id);
            times.add(entry.at);
            return { at: entry.at, key: entry.key };
          }).sort((a, b) => a.at - b.at);
        }
        const [start, end] = interval;
        let key = root.song.key;
        for (const change of keyChanges) {
          spend();
          if (change.at >= end) break;
          if (change.at > start && !supportedKey(key)) {
            throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Unresolved effectiveKeyScale for Note split.");
          }
          key = change.key;
        }
        if (!supportedKey(key)) throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Unresolved effectiveKeyScale for Note split.");
      } else {
        throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Unsupported improvisation pitch source on the edited Track.");
      }
      improvisationIntervals.push(interval);
      continue;
    }
    if (direction.type !== "pitchRange") {
      throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Unsupported Direction type on the edited Track.");
    }
    if (!fields(direction.parameters, "lowPitch highPitch constraint") ||
        (direction.parameters.constraint !== "strict" && direction.parameters.constraint !== "preferred")) {
      throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid pitchRange Direction for Note split.");
    }
    const pitch = pitchBounds(direction.parameters);
    const capability = track.instrument?.playablePitchRange;
    if (capability !== undefined) {
      if (!fields(capability, "lowPitch highPitch")) throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid instrument playable pitch range.");
      const playable = pitchBounds(capability);
      if (pitch.lowPitch < playable.lowPitch || pitch.highPitch > playable.highPitch) {
        throw new SdkError("SDK.INVALID_STRUCTURE", "Direction exceeds the instrument playable pitch range.");
      }
    }
    pitchIntervals.push(interval);
  }
  for (const [kind, ranges] of [["pitchRange", pitchIntervals], ["improvisation", improvisationIntervals]] as const) {
    ranges.sort((a, b) => a[0] - b[0]);
    if (ranges.some(([start], i) => i > 0 && start < ranges[i - 1]![1])) {
      throw new SdkError("SDK.INVALID_STRUCTURE", `Overlapping ${kind} Directions on the edited Track.`);
    }
  }
  const wanted = new Set(selection);
  if (wanted.size !== selection.length || selection.some(id => typeof id !== "string" || !id)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected unique selected Note IDs.");
  }
  const positions = new Map<string, number>();
  clip.notes.forEach((note, index) => {
    if (typeof note?.id !== "string" || !wanted.has(note.id)) return;
    if (positions.has(note.id)) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Ambiguous selected Note.");
    positions.set(note.id, index);
  });
  const selected = selection.map(noteId => {
    const index = positions.get(noteId);
    if (index === undefined) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Missing selected Note.");
    const note = clip.notes[index]!;
    const { start, duration, pitch, releaseVelocity, probability, velocityDeviation, velocity } = note;
    if (!fields(note, "id start duration pitch velocity enabled releaseVelocity probability velocityDeviation") || typeof start !== "number" ||
        !Number.isSafeInteger(start) || start < 0 || typeof duration !== "number" || !Number.isSafeInteger(duration) ||
        duration < 1 || duration > clip.duration - start || typeof pitch !== "number" ||
        !Number.isInteger(pitch) || pitch < 0 || pitch > 127 ||
        (velocity !== undefined && (typeof velocity !== "number" || !Number.isInteger(velocity) || velocity < 1 || velocity > 127)) ||
        (releaseVelocity !== undefined && (typeof releaseVelocity !== "number" ||
          !Number.isInteger(releaseVelocity) || releaseVelocity < 0 || releaseVelocity > 127)) ||
        (probability !== undefined && probability !== 0 && probability !== 1) ||
        (velocityDeviation !== undefined && (typeof velocityDeviation !== "number" ||
          !Number.isInteger(velocityDeviation) || Math.abs(velocityDeviation) > 126 || typeof velocity !== "number" ||
          !Number.isInteger(velocity) || velocity < 1 || velocity > 127 ||
          velocity + velocityDeviation < 1 || velocity + velocityDeviation > 127)) ||
        (note.enabled !== undefined && typeof note.enabled !== "boolean")) {
      throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Selected Note attributes or timing require review.");
    }
    return { noteId, startTick: clip.start + start, endTick: clip.start + start + duration };
  });
  const reserved = root.tracks.flatMap(track => (track?.clips ?? []).flatMap(clip =>
    (clip?.notes ?? []).flatMap(note => typeof note?.id === "string" ? [note.id] : [])));
  const plan = planNoteSplits(request, selected, [...reserved, ...chordIds, ...harmonyRanges.keys()], additions)
    .filter(group => {
      const note = clip.notes[positions.get(group.sourceNoteId)!]!;
      const stroke = group.notes[0]!;
      return group.notes.length !== 1 || stroke.startTick - clip.start !== note.start ||
        stroke.endTick - stroke.startTick !== note.duration || stroke.velocity !== note.velocity;
    });
  requireCoreNoteEditExtensionReview(root, bytes.byteLength, trackId, clipId, new Set(plan.map(group => group.sourceNoteId)));
  const replacements = new Map(plan.map(group => {
    const index = positions.get(group.sourceNoteId)!;
    const note = clip.notes[index]!;
    const deviation = note.velocityDeviation as number | undefined;
    if (deviation !== undefined && group.notes.some(stroke => stroke.velocity + deviation < 1 || stroke.velocity + deviation > 127)) {
      throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Note split velocity would put the inherited deviation outside 1..127.");
    }
    return [index, group.notes.map(stroke => ({ ...note, id: stroke.noteId, start: stroke.startTick - clip.start,
      duration: stroke.endTick - stroke.startTick, velocity: stroke.velocity }))] as const;
  }));
  const fragmentIds = new Map(plan.map(group => [group.sourceNoteId, group.notes.slice(1).map(note => note.noteId)]));
  const targetAdditions = new Map<number, Map<number, readonly string[]>>();
  for (const { scaleIndex, targetIndex, noteId } of noteTargets) {
    const additions = fragmentIds.get(noteId);
    if (!additions?.length) continue;
    const indices = targetAdditions.get(scaleIndex) ?? new Map();
    indices.set(targetIndex, additions);
    targetAdditions.set(scaleIndex, indices);
  }
  const editedNotes = replacements.size ? replaceValidatedClipNoteRows(bytes, root.tracks.indexOf(track), track.clips!.indexOf(clip),
    replacements, maxBytes) : original;
  const output = extendValidatedScaleTargets(editedNotes, targetAdditions, maxBytes);
  return Object.freeze({ original, output, inspection: inspectCoreVersion(output, parseJson(output.copyBytes()), version) });
}

/** Assign host-provided IDs to a proposal at the same project revision. */
export function stageDraftNoteSplits(
  source: Uint8Array, selectedNotes: readonly DraftSplitNote[], expectedRevision: number, currentRevision: number,
  reservedIds: readonly string[], newNoteIds: readonly string[],
) {
  if (![expectedRevision, currentRevision].every(revision => Number.isSafeInteger(revision) && revision >= 0)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected nonnegative safe revisions.");
  }
  if (expectedRevision !== currentRevision) throw new SdkError("SDK.STALE_ARTIFACT", "Note split selection revision changed.");
  return planNoteSplits(source, selectedNotes, reservedIds, newNoteIds);
}

function validIdList(ids: unknown): boolean {
  return Array.isArray(ids) && [...ids].every(id => typeof id === "string" && id.length > 0);
}

function planNoteSplits(
  source: Uint8Array, selectedNotes: readonly DraftSplitNote[], reservedIds: readonly string[], newNoteIds: readonly string[],
) {
  if (!validIdList(reservedIds) || !validIdList(newNoteIds)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected Note ID arrays.");
  }
  const groups = parseDraftNoteSplits(source, selectedNotes).filter(group => group.strokes.length > 0);
  const needed = groups.reduce((total, group) => total + group.strokes.length - 1, 0);
  if (newNoteIds.length !== needed) throw new SdkError("SDK.INVALID_ARGUMENT", "Incorrect number of new Note IDs.");
  const occupied = new Set([...reservedIds, ...selectedNotes.map(note => note.noteId)]);
  for (const id of newNoteIds) {
    if (typeof id !== "string" || !/^[A-Za-z0-9][A-Za-z0-9._:-]{0,127}(?![\s\S])/u.test(id) || occupied.has(id)) {
      throw new SdkError("SDK.INVALID_ARGUMENT", "Invalid or occupied new Note ID.");
    }
    occupied.add(id);
  }
  let next = 0;
  return Object.freeze(groups.map(group => Object.freeze({ sourceNoteId: group.noteId,
    notes: Object.freeze(group.strokes.map((stroke, index) =>
      Object.freeze({ ...stroke, noteId: index === 0 ? group.noteId : newNoteIds[next++]! }))) })));
}

/** Check proposed strokes against the host's snapshot of selected Note intervals. */
export function parseDraftNoteSplits(source: Uint8Array, selectedNotes: readonly DraftSplitNote[]): readonly DraftNoteSplit[] {
  if (source.byteLength > draftToolProposalByteLimit) throw new SdkError("SDK.RESOURCE_LIMIT", "Note split proposal exceeds 65536 bytes.");
  if (!Array.isArray(selectedNotes)) throw new SdkError("SDK.INVALID_ARGUMENT", "Expected selected Note intervals.");
  const selected = new Map<string, DraftSplitNote>();
  for (const note of selectedNotes) {
    if (!note || typeof note.noteId !== "string" || !note.noteId || selected.has(note.noteId) ||
        !Number.isSafeInteger(note.startTick) || !Number.isSafeInteger(note.endTick) ||
        note.startTick < 0 || note.endTick <= note.startTick) {
      throw new SdkError("SDK.INVALID_ARGUMENT", "Invalid or duplicate selected Note interval.");
    }
    selected.set(note.noteId, note);
  }
  const groups = parseJson(source, "round-trip");
  if (!Array.isArray(groups)) throw new SdkError("SDK.INVALID_STRUCTURE", "Expected a Note split array.");
  const seen = new Set<string>();
  return Object.freeze(groups.map(row => {
    if (!row || typeof row !== "object" || Object.keys(row).length !== 2 ||
        typeof row.noteId !== "string" || !Array.isArray(row.strokes) || seen.has(row.noteId)) {
      throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid or duplicate Note split group.");
    }
    const note = selected.get(row.noteId);
    if (!note) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Note split is outside the selection.");
    seen.add(row.noteId);
    let cursor = note.startTick;
    const strokes = row.strokes.map((stroke: { startTick: number; endTick: number; velocity: number }) => {
      if (!stroke || typeof stroke !== "object" || Object.keys(stroke).length !== 3 ||
          !Number.isSafeInteger(stroke.startTick) || !Number.isSafeInteger(stroke.endTick) ||
          stroke.startTick < cursor || stroke.endTick <= stroke.startTick || stroke.endTick > note.endTick ||
          !Number.isInteger(stroke.velocity) || stroke.velocity < 1 || stroke.velocity > 127) {
        throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid or overlapping Note split stroke.");
      }
      cursor = stroke.endTick;
      return Object.freeze({ startTick: stroke.startTick, endTick: stroke.endTick, velocity: stroke.velocity });
    });
    return Object.freeze({ noteId: row.noteId, strokes: Object.freeze(strokes) });
  }));
}
