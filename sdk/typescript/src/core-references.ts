import { SdkError } from "./errors.js";

type Row = Record<string, unknown>;

function malformed(path: string): never {
  throw new SdkError("SDK.INVALID_STRUCTURE", `Invalid Core reference declaration at ${path}.`);
}

function object(value: unknown, path: string): Row {
  if (!value || typeof value !== "object" || Array.isArray(value)) malformed(path);
  return value as Row;
}

function rows(value: unknown, path: string): Row[] {
  if (!Array.isArray(value)) malformed(path);
  return value.map((item, index) => object(item, `${path}/${index}`));
}

function keyed(items: Row[], path: string): Map<string, Row> {
  const result = new Map<string, Row>();
  for (const item of items) {
    if (typeof item.id !== "string" || !item.id || result.has(item.id)) malformed(path);
    result.set(item.id, item);
  }
  return result;
}

function resolve<T>(index: ReadonlyMap<string, T>, key: unknown, path: string, exactPath = false): T {
  const value = typeof key === "string" ? index.get(key) : undefined;
  if (value === undefined) throw new SdkError("SDK.UNRESOLVED_RESOURCE", `Missing or ambiguous Core reference at ${path}.`, exactPath ? path : undefined);
  return value;
}

function ids(value: unknown, path: string): string[] {
  if (!Array.isArray(value) || !value.length || value.some(id => typeof id !== "string" || !id) || new Set(value).size !== value.length) malformed(path);
  return value;
}

export function rational(value: unknown, path: string, nonnegative = true): [bigint, bigint] {
  const { numerator, denominator } = object(value, path);
  if (typeof numerator !== "number" || !Number.isSafeInteger(numerator) || (nonnegative && numerator < 0) ||
      typeof denominator !== "number" || !Number.isSafeInteger(denominator) || denominator <= 0) malformed(path);
  const n = BigInt(numerator), d = BigInt(denominator);
  let a = n < 0n ? -n : n, b = d;
  while (b !== 0n) [a, b] = [b, a % b];
  if (a !== 1n) malformed(path);
  return [n, d];
}

export function inspectCoreVocalReferences(score: Row, checkMidi = false) {
  const trackRows = rows(score.tracks, "/tracks");
  const tracks = keyed(trackRows, "/tracks");
  const midi = !checkMidi || score.midi === undefined ? { buses: [] } : object(score.midi, "/midi");
  const buses = keyed(rows(midi.buses, "/midi/buses"), "/midi/buses");
  const lyrics = object(score.lyrics, "/lyrics");
  const documents = keyed(rows(lyrics.documents, "/lyrics/documents"), "/lyrics/documents");
  const phrases = keyed(rows(lyrics.phrases, "/lyrics/phrases"), "/lyrics/phrases");
  const units = keyed(rows(lyrics.units, "/lyrics/units"), "/lyrics/units");
  const voices = keyed(rows(lyrics.voices === undefined ? [] : lyrics.voices, "/lyrics/voices"), "/lyrics/voices");
  for (const phrase of phrases.values()) resolve(documents, phrase.documentId, "/lyrics/phrases/documentId");
  const documentOfUnit = new Map<string, unknown>();
  for (const [id, unit] of units) documentOfUnit.set(id, resolve(phrases, unit.phraseId, "/lyrics/units/phraseId").documentId);
  for (const voice of voices.values()) {
    resolve(tracks, voice.trackId, "/lyrics/voices/trackId");
    resolve(documents, voice.documentId, "/lyrics/voices/documentId");
  }
  const notes = new Map<string, { track: Row; note: Row } | null>();
  const clips: { track: Row; clip: Row; local: Map<string, Row>; path: string }[] = [];
  for (const [ti, track] of trackRows.entries()) {
    if (checkMidi && track.midi !== undefined) {
      const settings = object(track.midi, `/tracks/${ti}/midi`);
      if (settings.busId !== undefined) resolve(buses, settings.busId, `/tracks/${ti}/midi/busId`);
    }
    for (const [ci, clip] of rows(track.clips, `/tracks/${ti}/clips`).entries()) {
      const path = `/tracks/${ti}/clips/${ci}`;
      const events = keyed(rows(!checkMidi || clip.midiEvents === undefined ? [] : clip.midiEvents, `${path}/midiEvents`), `${path}/midiEvents`);
      for (const event of events.values()) {
        if (!Number.isSafeInteger(event.start) || !Number.isSafeInteger(Number(clip.start) + Number(event.start)) ||
            Number(clip.start) + Number(event.start) < 0 ||
            !["controlChange", "channelMode", "programChange", "pitchBend", "channelPressure", "polyPressure"].includes(event.type as string)) {
          malformed(`${path}/midiEvents`);
        }
      }
      const local = keyed(rows(clip.notes, `${path}/notes`), `${path}/notes`);
      for (const [id, note] of local) notes.set(id, notes.has(id) ? null : { track, note });
      clips.push({ track, clip, local, path });
    }
  }
  const aligned = new Map<string, Set<Row>>();
  const pitched = (note: Row) => typeof note.pitch === "number" && note.pitchRole !== "fixedTrigger";
  for (const [i, row] of rows(lyrics.alignments, "/lyrics/alignments").entries()) {
    const path = `/lyrics/alignments/${i}`;
    const voice = row.voiceId === undefined ? undefined : resolve(voices, row.voiceId, `${path}/voiceId`, true);
    for (const id of ids(row.unitIds, `${path}/unitIds`)) {
      const document = resolve(documentOfUnit, id, `${path}/unitIds`);
      if (voice && voice.documentId !== document) malformed(`${path}/unitIds`);
    }
    for (const id of ids(row.noteIds, `${path}/noteIds`)) {
      const reference = resolve(notes, id, `${path}/noteIds`);
      if (reference === null || (voice && (voice.trackId !== reference.track.id || !pitched(reference.note)))) malformed(`${path}/noteIds`);
      if (voice) {
        const voiceId = row.voiceId as string;
        const assigned = aligned.get(voiceId) ?? new Set<Row>();
        assigned.add(reference.note);
        aligned.set(voiceId, assigned);
      }
    }
  }
  for (const { track, clip, local, path } of clips) {
    if (clip.vocalPerformances === undefined) continue;
    const used = new Set<unknown>();
    for (const [i, performance] of rows(clip.vocalPerformances, `${path}/vocalPerformances`).entries()) {
      const owner = `${path}/vocalPerformances/${i}`;
      const voice = resolve(voices, performance.voiceId, `${owner}/voiceId`, true);
      if (track.id !== voice.trackId || used.has(performance.voiceId)) malformed(`${owner}/voiceId`);
      used.add(performance.voiceId);
      if (performance.noteIds !== undefined) {
        const selected = new Set(ids(performance.noteIds, `${owner}/noteIds`).map(id => resolve(local, id, `${owner}/noteIds`)));
        const assigned = aligned.get(performance.voiceId as string);
        if ([...selected].some(note => !pitched(note)) || (assigned && [...local.values()].some(note => assigned.has(note) && !selected.has(note)))) {
          malformed(`${owner}/noteIds`);
        }
      }
      const phonemes = keyed(rows(performance.phonemeEvents === undefined ? [] : performance.phonemeEvents, `${owner}/phonemeEvents`), `${owner}/phonemeEvents`);
      for (const phoneme of phonemes.values()) {
        if (resolve(documentOfUnit, phoneme.unitId, `${owner}/phonemeEvents/unitId`) !== voice.documentId) malformed(`${owner}/phonemeEvents/unitId`);
        if (phoneme.noteId !== undefined && !pitched(resolve(local, phoneme.noteId, `${owner}/phonemeEvents/noteId`))) malformed(`${owner}/phonemeEvents/noteId`);
      }
      const pitchTargets = new Set<unknown>();
      for (const key of ["pitchCurves", "expressionCurves", "techniques"]) {
        for (const item of rows(performance[key] === undefined ? [] : performance[key], `${owner}/${key}`)) {
          if (key !== "pitchCurves" && item.targetNoteId === undefined) continue;
          if (!pitched(resolve(local, item.targetNoteId, `${owner}/${key}/targetNoteId`))) malformed(`${owner}/${key}/targetNoteId`);
          if (key === "pitchCurves") {
            if (pitchTargets.has(item.targetNoteId)) malformed(`${owner}/${key}/targetNoteId`);
            pitchTargets.add(item.targetNoteId);
          }
        }
      }
    }
  }
  return { documents, voices };
}

export function inspectDraftCoreReferences(score: Row): void {
  const { documents, voices } = inspectCoreVocalReferences(score, true);
  if (score.specialTracks !== undefined) {
    const path = "/specialTracks/tracks";
    const declarations = keyed(rows(object(score.specialTracks, "/specialTracks").tracks, path), path);
    const vocalVoices = new Set<unknown>();
    for (const [id, declaration] of declarations) {
      const owner = `${path}/${id}`;
      if (declaration.kind === "lyrics") {
        resolve(documents, declaration.documentId, `${owner}/documentId`);
        if (declaration.voiceIds !== undefined) {
          for (const voiceId of ids(declaration.voiceIds, `${owner}/voiceIds`)) {
            if (resolve(voices, voiceId, `${owner}/voiceIds`).documentId !== declaration.documentId) malformed(`${owner}/voiceIds`);
          }
        }
      } else if (declaration.kind === "vocal") {
        resolve(voices, declaration.voiceId, `${owner}/voiceId`);
        if (vocalVoices.has(declaration.voiceId)) malformed(`${owner}/voiceId`);
        vocalVoices.add(declaration.voiceId);
      } else if (declaration.kind === "chorus") {
        for (const member of ids(declaration.memberTrackIds, `${owner}/memberTrackIds`)) {
          if (resolve(declarations, member, `${owner}/memberTrackIds`).kind !== "vocal") malformed(`${owner}/memberTrackIds`);
        }
      } else malformed(`${owner}/kind`);
    }
  }
  if (score.notation !== undefined) inspectNotation(score);
  if (score.interchange !== undefined) inspectInterchange(score);
  inspectDraftEntityRefs(score);
}

export function createDraftEntityResolver(score: Row, production?: Row, packaged = false) {
  const index = new Map<string, Map<string, string | null | undefined>>();
  const add = (domain: string, type: string, value: unknown, owner?: string) => {
    const key = `${domain}/${type}`;
    const entries = index.get(key) ?? new Map();
    for (const row of rows(value === undefined ? [] : value, key)) {
      if (typeof row.id !== "string" || !row.id) malformed(key);
      entries.set(row.id, entries.has(row.id) ? null : owner);
    }
    index.set(key, entries);
  };
  const lyrics = object(score.lyrics, "/lyrics"), timeline = object(score.timeline, "/timeline"), harmony = object(score.harmony, "/harmony");
  const special = score.specialTracks === undefined ? {} : object(score.specialTracks, "/specialTracks");
  for (const [type, value] of Object.entries({ track: score.tracks, resource: score.resources, soundSlot: score.soundSlots,
    takeGroup: score.takeGroups, performancePlan: score.performancePlans, section: timeline.sections, chord: harmony.chords, scale: harmony.scales,
    lyricDocument: lyrics.documents, lyricPhrase: lyrics.phrases, lyricUnit: lyrics.units, lyricAlignment: lyrics.alignments,
    lyricVoice: lyrics.voices, specialTrack: special.tracks })) add("core", type, value);
  for (const track of rows(score.tracks, "/tracks")) {
    add("core", "clip", track.clips, track.id as string);
    for (const clip of rows(track.clips, "/tracks/clips")) {
      for (const [type, value] of Object.entries({ note: clip.notes, midiEvent: clip.midiEvents, vocalPerformance: clip.vocalPerformances })) {
        add("core", type, value, clip.id as string);
      }
    }
  }
  for (const plan of rows(score.performancePlans ?? [], "/performancePlans")) add("core", "visit", plan.visits, plan.id as string);
  const model = score.musicalModel === undefined ? {} : object(score.musicalModel, "/musicalModel");
  for (const [type, field] of Object.entries({ object: "objects", relation: "relations", clock: "clocks", timeMap: "timeMaps", occurrence: "occurrences" })) add("model", type, model[field]);
  add("model", "document", model.id === undefined ? [] : [model]);
  const notation = score.notation === undefined ? {} : object(score.notation, "/notation");
  for (const [type, field] of Object.entries({ part: "parts", partGroup: "partGroups", instrument: "instruments", staff: "staves", voice: "voices",
    measure: "measures", event: "events", attributeChange: "attributeChanges", mark: "marks", span: "spans", lyric: "lyrics", navigation: "navigation", layout: "layouts" })) {
    add("notation", type, notation[field], notation.id as string | undefined);
  }
  add("notation", "document", notation.id === undefined ? [] : [notation], notation.id as string | undefined);
  const productionTypes = { asset: "assets", audioRegion: "audioRegions", channel: "channels", device: "devices", audioTakeGroup: "audioTakeGroups" };
  for (const [type, field] of Object.entries(productionTypes)) add("production", type, production?.[field]);
  const audioTypes = { source: "sources", analysis: "analyses", hypothesis: "hypotheses", object: "objects",
    representation: "representations", decomposition: "decompositions", editPlan: "editPlans", render: "renders" };
  function indexAudio() {
    if (index.has("audio/editPlan")) return;
    const audio = production?.audioModel === undefined ? {} : object(production.audioModel, "/audioModel");
    for (const [type, field] of Object.entries(audioTypes)) add("audio", type, audio[field]);
    add("audio", "document", audio.id === undefined ? [] : [audio]);
    for (const plan of rows(audio.editPlans ?? [], "/audioModel/editPlans")) {
      add("audio", `operation/${plan.id}`, plan.operations, plan.id as string);
    }
  }

  function check(value: Row, path: string) {
    const { domain, type, id, ownerId } = value;
    if (typeof domain !== "string" || typeof type !== "string" || typeof id !== "string" || !id ||
        (ownerId !== undefined && (typeof ownerId !== "string" || !ownerId)) ||
        Object.keys(value).some(key => !["domain", "type", "id", "ownerId"].includes(key))) malformed(path);
    if (domain === "production" && !packaged && Object.hasOwn(productionTypes, type)) return;
    if (domain === "audio") {
      if (type === "operation") {
        if (typeof ownerId !== "string") malformed(path);
        if (!packaged && production === undefined) return;
        indexAudio();
        const plans = index.get("audio/editPlan")!;
        const operations = index.get(`audio/operation/${ownerId}`);
        if (!plans.has(ownerId) || plans.get(ownerId) === null || !operations?.has(id) || operations.get(id) === null) {
          throw new SdkError("SDK.UNRESOLVED_RESOURCE", `Missing or ambiguous scoped Audio operation at ${path}.`);
        }
        return;
      }
      if (type === "document" || Object.hasOwn(audioTypes, type)) {
        if (ownerId !== undefined) malformed(path);
        if (!packaged && production === undefined) return;
        indexAudio();
      }
    }
    const entries = index.get(`${domain}/${type}`);
    if (!entries) {
      if (["core/note", "core/clip", "core/midiEvent", "core/vocalPerformance", "core/visit"].includes(`${domain}/${type}`)) {
        throw new SdkError("SDK.UNRESOLVED_RESOURCE", `Missing typed Core entity at ${path}.`);
      }
      throw new SdkError("SDK.UNSUPPORTED_FORMAT", `Unsupported EntityRef domain or type at ${path}.`);
    }
    const owner = entries.get(id);
    if (!entries.has(id) || owner === null) throw new SdkError("SDK.UNRESOLVED_RESOURCE", `Missing or ambiguous typed entity at ${path}.`);
    if (domain === "notation" ? ownerId !== undefined && ownerId !== owner : ownerId !== owner) malformed(path);
  }
  return check;
}

export function inspectInterchangeTargets(score: Row, production?: Row, packaged = false,
  resolver?: ReturnType<typeof createDraftEntityResolver>): readonly string[] {
  if (score.interchange === undefined) return [];
  const interchange = object(score.interchange, "/interchange");
  const deferred: string[] = [];
  let check = resolver;
  const checkTargets = (value: unknown, path: string, required: boolean) => {
    const targets = rows(value, path);
    if (required && !targets.length) malformed(path);
    for (const [i, target] of targets.entries()) {
      const pointer = `${path}/${i}`;
      check ??= createDraftEntityResolver(score, production, packaged);
      check(target, pointer);
      if (!packaged && production === undefined && (target.domain === "production" || target.domain === "audio")) {
        deferred.push(pointer);
      }
    }
  };
  for (const [index, binding] of rows(interchange.bindings, "/interchange/bindings").entries()) {
    if (binding.status === "mapped" || binding.status === "estimated") {
      const path = `/interchange/bindings/${index}/targets`;
      checkTargets(binding.targets, path, true);
    }
  }
  for (const [i, conversion] of rows(interchange.conversions, "/interchange/conversions").entries()) {
    const path = `/interchange/conversions/${i}/decisions`;
    for (const [j, decision] of rows(conversion.decisions, path).entries()) {
      if (decision.targets !== undefined && ["mapped", "approximated"].includes(decision.disposition as string)) {
        checkTargets(decision.targets, `${path}/${j}/targets`, false);
      }
    }
  }
  return Object.freeze(deferred);
}

export function inspectDraftEntityRefs(score: Row, production?: Row, packaged = false): void {
  if (score.notation === undefined && score.interchange === undefined && score.musicalModel === undefined) return;
  const check = createDraftEntityResolver(score, production, packaged);
  const model = score.musicalModel === undefined ? {} : object(score.musicalModel, "/musicalModel");
  const notation = score.notation === undefined ? {} : object(score.notation, "/notation");
  if (score.musicalModel !== undefined) inspectModelTime(score, model, production, check);
  inspectInterchangeTargets(score, production, packaged, check);
  for (const layout of rows(notation.layouts ?? [], "/notation/layouts")) {
    const path = `/notation/layouts/${layout.id}/targetRefs`;
    for (const ref of rows(layout.targetRefs ?? [], path)) check(ref, path);
  }
  for (const relation of rows(model.relations ?? [], "/musicalModel/relations")) {
    const path = `/musicalModel/relations/${relation.id}`;
    if (!["proposed", "confirmed", "rejected", "stale", "conflicted"].includes(relation.status as string)) malformed(`${path}/status`);
    if (relation.status !== "proposed" && relation.status !== "confirmed") continue;
    for (const field of ["from", "to"]) {
      const endpoints = rows(relation[field], `${path}/${field}`);
      const distinct = new Set<string>();
      if (!endpoints.length) malformed(`${path}/${field}`);
      for (const target of endpoints) {
        check(target, `${path}/${field}`);
        const key = JSON.stringify([target.domain, target.type, target.id, target.ownerId]);
        if (distinct.has(key)) malformed(`${path}/${field}`);
        distinct.add(key);
      }
    }
    if (relation.occurrenceId !== undefined) check({ domain: "model", type: "occurrence", id: relation.occurrenceId }, `${path}/occurrenceId`);
    if (relation.timeMapIds !== undefined) {
      if (!Array.isArray(relation.timeMapIds) || new Set(relation.timeMapIds).size !== relation.timeMapIds.length) malformed(`${path}/timeMapIds`);
      for (const id of relation.timeMapIds) check({ domain: "model", type: "timeMap", id }, `${path}/timeMapIds`);
    }
  }
}

function inspectModelTime(score: Row, model: Row, production: Row | undefined, check: (value: Row, path: string) => void): void {
  const clocks = keyed(rows(model.clocks, "/musicalModel/clocks"), "/musicalModel/clocks");
  const occurrences = keyed(rows(model.occurrences, "/musicalModel/occurrences"), "/musicalModel/occurrences");
  const plans = keyed(rows(score.performancePlans ?? [], "/performancePlans"), "/performancePlans");
  const assets = keyed(rows(production?.assets ?? [], "/production/assets"), "/production/assets");
  const finite = (id: unknown, path: string) => {
    const plan = resolve(plans, id, path);
    if (plan.mode !== "orderedFinite") malformed(path);
    return plan;
  };
  const positiveInteger = (value: unknown, max: number) => typeof value === "number" && Number.isSafeInteger(value) && value >= 1 && value <= max;
  for (const [id, clock] of clocks) {
    const path = `/musicalModel/clocks/${id}`;
    const { unit, role } = clock;
    if (!["quarter", "tick", "second", "sampleFrame"].includes(unit as string) ||
        !["sourceScore", "performance", "audioAsset", "notationMeasure"].includes(role as string)) malformed(path);
    const owner = clock.owner === undefined ? undefined : object(clock.owner, `${path}/owner`);
    if (owner) check(owner, `${path}/owner`);
    if (unit === "tick" && (!positiveInteger(clock.ppq, 960000) ||
        ((role === "sourceScore" || role === "performance") && clock.ppq !== score.ppq))) malformed(`${path}/ppq`);
    if (role === "notationMeasure" && (unit !== "quarter" || owner?.domain !== "notation" || owner.type !== "measure")) malformed(`${path}/owner`);
    if (role === "performance") {
      if (owner?.domain !== "core" || owner.type !== "performancePlan") malformed(`${path}/owner`);
      finite(owner.id, `${path}/owner`);
    }
    if (role === "audioAsset" || unit === "sampleFrame") {
      if (owner?.domain !== "production" || owner.type !== "asset") malformed(`${path}/owner`);
      if (unit === "sampleFrame" && !positiveInteger(clock.sampleRateHz, 768000)) malformed(`${path}/sampleRateHz`);
      if (production) {
        const asset = resolve(assets, owner.id, `${path}/owner`);
        if (asset.purpose !== "audioSource" || (unit === "sampleFrame" && asset.sampleRateHz !== clock.sampleRateHz)) malformed(path);
      }
    }
  }
  const visitsByPlan = new Map<unknown, Map<string, Row>>();
  for (const [id, occurrence] of occurrences) {
    const path = `/musicalModel/occurrences/${id}`;
    const plan = finite(occurrence.performancePlanId, `${path}/performancePlanId`);
    const visits = visitsByPlan.get(plan.id) ?? keyed(rows(plan.visits, `${path}/visitId`), `${path}/visitId`);
    visitsByPlan.set(plan.id, visits);
    resolve(visits, occurrence.visitId, `${path}/visitId`);
    if (occurrence.source !== undefined) check(object(occurrence.source, `${path}/source`), `${path}/source`);
  }
  for (const map of rows(model.timeMaps, "/musicalModel/timeMaps")) {
    const path = `/musicalModel/timeMaps/${map.id}`;
    resolve(clocks, map.fromClockId, `${path}/fromClockId`);
    resolve(clocks, map.toClockId, `${path}/toClockId`);
    const anchors = rows(map.anchors, `${path}/anchors`);
    if (map.fromClockId === map.toClockId || map.interpolation !== "linear" || anchors.length < 2 ||
        !["notationToScore", "scoreToAudio", "sourceToPerformance", "warp", "alignment"].includes(map.kind as string) ||
        !["exact", "estimated", "approximated"].includes(map.accuracy as string) ||
        !["valid", "stale", "conflicted"].includes(map.status as string)) malformed(path);
    if (map.occurrenceId !== undefined) resolve(occurrences, map.occurrenceId, `${path}/occurrenceId`);
    if (map.maxError !== undefined) rational(map.maxError, `${path}/maxError`);
    let previous: [bigint, bigint][] = [];
    for (const [index, anchor] of anchors.entries()) {
      const pair = [rational(anchor.source, `${path}/anchors/${index}/source`, false), rational(anchor.target, `${path}/anchors/${index}/target`, false)];
      for (const [i, [n, d]] of pair.entries()) {
        const prior = previous[i];
        if (prior && n * prior[1] <= prior[0] * d) malformed(`${path}/anchors/${index}`);
      }
      previous = pair;
    }
  }
}

export function inspectNotation(score: Row): void {
  const notation = object(score.notation, "/notation");
  if (notation.profileVersion !== "1.0.0" || typeof notation.id !== "string" || !notation.id) malformed("/notation");
  const global = new Set<unknown>([notation.id]);
  const required = new Set(["parts", "staves", "voices", "measures", "events"]);
  const registry = new Map<string, Map<string, Row>>();
  for (const field of ["parts", "staves", "voices", "measures", "events", "partGroups", "instruments",
    "attributeChanges", "marks", "spans", "lyrics", "navigation", "layouts"]) {
    const path = `/notation/${field}`;
    const entries = keyed(rows(notation[field] === undefined && !required.has(field) ? [] : notation[field], path), path);
    for (const id of entries.keys()) {
      if (global.has(id)) malformed(path);
      global.add(id);
    }
    registry.set(field, entries);
  }
  const get = (field: string, key: unknown, path: string) => resolve(registry.get(field)!, key, path);
  const model = score.musicalModel === undefined ? { objects: [] } : object(score.musicalModel, "/musicalModel");
  const objects = keyed(rows(model.objects, "/musicalModel/objects"), "/musicalModel/objects");
  for (const type of ["staves", "voices", "measures", "events"]) {
    for (const entry of registry.get(type)!.values()) {
      const path = `/notation/${type}/${entry.id}`;
      get("parts", entry.partId, `${path}/partId`);
      if (type === "voices" && entry.defaultStaffId !== undefined && get("staves", entry.defaultStaffId, `${path}/defaultStaffId`).partId !== entry.partId) malformed(`${path}/defaultStaffId`);
      if (type === "events") {
        for (const [field, target] of [["staffId", "staves"], ["voiceId", "voices"], ["measureId", "measures"]] as const) {
          if (get(target, entry[field], `${path}/${field}`).partId !== entry.partId) malformed(`${path}/${field}`);
        }
      }
    }
  }
  for (const [collection, field, target] of [["parts", "instrumentIds", "instruments"], ["events", "instrumentIds", "instruments"],
    ["partGroups", "partIds", "parts"], ["measures", "alignedMeasureIds", "measures"]] as const) {
    for (const entry of registry.get(collection)!.values()) {
      if (entry[field] === undefined && collection !== "partGroups") continue;
      const path = `/notation/${collection}/${entry.id}/${field}`;
      const values = entry[field];
      if (Array.isArray(values) && !values.length && collection !== "partGroups") continue;
      for (const id of ids(values, path)) get(target, id, path);
    }
  }
  for (const collection of ["parts", "events"]) {
    for (const entry of registry.get(collection)!.values()) {
      if (entry.musicalObjectId !== undefined) resolve(objects, entry.musicalObjectId, `/notation/${collection}/${entry.id}/musicalObjectId`);
    }
  }
  for (const lyric of registry.get("lyrics")!.values()) get("events", lyric.eventId, `/notation/lyrics/${lyric.id}/eventId`);
  const graceParents = new Map<string, string>();
  const graceOrders = new Set<string>();
  for (const [id, event] of registry.get("events")!) {
    const path = `/notation/events/${event.id}`;
    const measure = get("measures", event.measureId, `${path}/measureId`);
    const [offset, offsetScale] = rational(event.offsetQuarter, `${path}/offsetQuarter`);
    const [duration, durationScale] = rational(event.durationQuarter, `${path}/durationQuarter`);
    const [extent, extentScale] = rational(measure.durationQuarter, `${path}/measureId`);
    if ((event.grace === undefined && duration === 0n) ||
        (event.grace !== undefined && (duration !== 0n || durationScale !== 1n)) ||
        (offset * durationScale + duration * offsetScale) * extentScale > extent * offsetScale * durationScale) malformed(`${path}/durationQuarter`);
    if (event.grace !== undefined) {
      const grace = object(event.grace, `${path}/grace`);
      const target = get("events", grace.anchorEventId, `${path}/grace/anchorEventId`);
      if (target.partId !== event.partId || (grace.placement !== "before" && grace.placement !== "after") ||
          typeof grace.order !== "number" || !Number.isSafeInteger(grace.order) || grace.order < 0) malformed(`${path}/grace`);
      const key = JSON.stringify([target.id, grace.placement, grace.order]);
      if (graceOrders.has(key)) malformed(`${path}/grace/order`);
      graceOrders.add(key);
      graceParents.set(id, target.id as string);
    }
  }
  const checkedGrace = new Set<string>();
  for (const id of graceParents.keys()) {
    const chain = new Set<string>();
    let current: string | undefined = id;
    while (current !== undefined && !checkedGrace.has(current)) {
      if (chain.has(current)) malformed(`/notation/events/${current}/grace/anchorEventId`);
      chain.add(current);
      current = graceParents.get(current);
    }
    for (const visited of chain) checkedGrace.add(visited);
  }
  const anchor = (value: unknown, path: string) => {
    const row = object(value, path);
    if (row.eventId !== undefined) {
      if ((row.edge !== "start" && row.edge !== "end") || row.measureId !== undefined || row.offsetQuarter !== undefined) malformed(path);
      get("events", row.eventId, path);
    } else {
      if (row.edge !== undefined) malformed(path);
      const measure = get("measures", row.measureId, path);
      const [offset, scale] = rational(row.offsetQuarter, path);
      const [extent, divisions] = rational(measure.durationQuarter, path);
      if (offset * divisions > extent * scale) malformed(path);
    }
  };
  for (const mark of registry.get("marks")!.values()) anchor(mark.anchor, `/notation/marks/${mark.id}/anchor`);
  for (const span of registry.get("spans")!.values()) {
    anchor(span.start, `/notation/spans/${span.id}/start`);
    anchor(span.end, `/notation/spans/${span.id}/end`);
  }
  for (const item of registry.get("navigation")!.values()) {
    anchor(item.anchor, `/notation/navigation/${item.id}/anchor`);
    if (item.end !== undefined) anchor(item.end, `/notation/navigation/${item.id}/end`);
  }
  if (notation.performancePlanRefs !== undefined) {
    const path = "/notation/performancePlanRefs";
    const plans = keyed(rows(score.performancePlans === undefined ? [] : score.performancePlans, "/performancePlans"), "/performancePlans");
    for (const ref of rows(notation.performancePlanRefs, path)) {
      if (ref.domain !== "core" || ref.type !== "performancePlan" || ref.ownerId !== undefined) malformed(path);
      resolve(plans, ref.id, path);
    }
  }
}

/** Return resources whose exact bytes must be locally bound in a draft OSTFP. */
function inspectInterchangeLocator(value: unknown, path: string, sourceLength?: number): void {
  const locator = object(value, path);
  const { kind, value: text, namespaces, pageIndex, region } = locator;
  if (typeof text !== "string" || !text.length) malformed(`${path}/value`);
  if (typeof kind !== "string" || !["xmlId", "xpath", "byteRange", "midiEvent", "pageRegion", "opaque"].includes(kind) ||
      Object.keys(locator).some(key => !["kind", "value", "namespaces", "pageIndex", "region"].includes(key))) malformed(path);
  if (namespaces !== undefined &&
      Object.values(object(namespaces, `${path}/namespaces`)).some(uri => typeof uri !== "string")) malformed(`${path}/namespaces`);
  if ((kind === "pageRegion" || pageIndex !== undefined) &&
      (typeof pageIndex !== "number" || !Number.isSafeInteger(pageIndex) || pageIndex < 0)) malformed(`${path}/pageIndex`);
  if (kind === "pageRegion" || region !== undefined) {
    const box = object(region, `${path}/region`);
    const { x, y, width, height } = box;
    if (Object.keys(box).length !== 4 || typeof x !== "number" || typeof y !== "number" ||
        typeof width !== "number" || typeof height !== "number" || x < 0 || y < 0 ||
        width <= 0 || height <= 0 || x + width > 1 || y + height > 1) malformed(`${path}/region`);
  }
  if (kind !== "byteRange" && kind !== "midiEvent") return;
  if (!/^\d+:\d+$/u.test(text)) malformed(`${path}/value`);
  if (kind === "midiEvent") return;
  const [start, length] = text.split(":");
  if (length === undefined || !/[1-9]/u.test(length)) malformed(`${path}/value`);
  if (sourceLength !== undefined) {
    const offset = Number(start), count = Number(length);
    if (offset > sourceLength || count > sourceLength - offset) malformed(`${path}/value`);
  }
}

export function inspectInterchange(score: Row, resourceLength?: (id: string) => number | undefined): Set<string> {
  const required = new Set<string>();
  if (score.interchange === undefined) return required;
  const interchange = object(score.interchange, "/interchange");
  if (interchange.profileVersion !== "1.0.0") malformed("/interchange/profileVersion");
  const resources = keyed(rows(score.resources, "/resources"), "/resources");
  const sources = keyed(rows(interchange.sources, "/interchange/sources"), "/interchange/sources");
  const checkResource = (entry: Row, path: string, retained: boolean) => {
    const resource = resolve(resources, entry.resourceId, `${path}/resourceId`);
    if (typeof entry.sha256 !== "string" || !/^[0-9a-f]{64}$(?![\s\S])/u.test(entry.sha256) || entry.sha256 !== resource.sha256) {
      throw new SdkError("SDK.STALE_ARTIFACT", `Interchange resource digest mismatch at ${path}.`);
    }
    if (retained) required.add(resource.id as string);
  };
  for (const [id, entry] of sources) {
    const path = `/interchange/sources/${id}`;
    if (typeof entry.originalPreserved !== "boolean") malformed(`${path}/originalPreserved`);
    checkResource(entry, path, entry.originalPreserved);
    if (entry.parentSourceId !== undefined) resolve(sources, entry.parentSourceId, `${path}/parentSourceId`);
  }
  const checked = new Set<string>();
  for (const source of sources.keys()) {
    const chain = new Set<string>();
    let key: string | undefined = source;
    while (key !== undefined && !checked.has(key)) {
      if (chain.has(key)) malformed(`/interchange/sources/${key}/parentSourceId`);
      chain.add(key);
      key = sources.get(key)!.parentSourceId as string | undefined;
    }
    for (const id of chain) checked.add(id);
  }
  for (const collection of ["bindings", "fragments", "conversions"]) {
    for (const [id, entry] of keyed(rows(interchange[collection], `/interchange/${collection}`), `/interchange/${collection}`)) {
      const path = `/interchange/${collection}/${id}`;
      if (collection === "conversions") {
        inspectInterchangeConversion(entry, path, sources, resources, required);
      } else {
        const source = resolve(sources, entry.sourceId, `${path}/sourceId`);
        if (collection === "bindings" || entry.locator !== undefined) {
          const kind = object(entry.locator, `${path}/locator`).kind;
          const current = entry.status !== "stale" && entry.status !== "unresolved" && entry.status !== "conflicted";
          const sourceLength = kind === "byteRange" && current ? resourceLength?.(source.resourceId as string) : undefined;
          inspectInterchangeLocator(entry.locator, `${path}/locator`, sourceLength);
        }
        if (collection === "fragments") checkResource(entry, path, true);
      }
    }
  }
  return required;
}

function inspectInterchangeConversion(
  entry: Row, path: string, sources: Map<string, Row>, resources: Map<string, Row>, required: Set<string>,
): void {
  const sourceIds = entry.sourceIds;
  if (!Array.isArray(sourceIds) || new Set(sourceIds).size !== sourceIds.length) malformed(`${path}/sourceIds`);
  const inputs = sourceIds.map(id => resolve(sources, id, `${path}/sourceIds`));
  const output = entry.outputResourceId === undefined ? undefined
    : resolve(resources, entry.outputResourceId, `${path}/outputResourceId`);
  const decisions = rows(entry.decisions, `${path}/decisions`);
  const features = new Set<string>();
  for (const [index, decision] of decisions.entries()) {
    const pointer = `${path}/decisions/${index}`;
    for (const key of ["code", "feature", "message"] as const) {
      if (typeof decision[key] !== "string" || !decision[key]) malformed(`${pointer}/${key}`);
    }
    if (!["mapped", "preservedOpaque", "approximated", "omitted", "conflicted", "unsupported"].includes(decision.disposition as string)) {
      malformed(`${pointer}/disposition`);
    }
    if (!["info", "warning", "error"].includes(decision.severity as string) ||
        (entry.status === "complete" && decision.severity === "error")) malformed(`${pointer}/severity`);
    if (decision.sourceId !== undefined) resolve(sources, decision.sourceId, `${pointer}/sourceId`);
    features.add(decision.feature as string);
  }
  if (entry.fidelity === "semanticSubset" || entry.featureScope !== undefined) {
    const scope = entry.featureScope;
    if (!Array.isArray(scope) || !scope.length || new Set(scope).size !== scope.length ||
        scope.some(feature => typeof feature !== "string" || !feature ||
          (entry.fidelity === "semanticSubset" && !features.has(feature)))) malformed(`${path}/featureScope`);
  }
  if (entry.fidelity === "byteIdentical") {
    const originals = inputs.filter(source => source.originalPreserved === true);
    if (entry.direction !== "export" || entry.status === "failed" || !originals.length) malformed(`${path}/fidelity`);
    if (output !== undefined && !originals.some(source => source.sha256 === output.sha256)) {
      throw new SdkError("SDK.STALE_ARTIFACT", `Byte-identical Interchange output disagrees with the original at ${path}/outputResourceId.`);
    }
  }
  if (output !== undefined) required.add(output.id as string);
}
