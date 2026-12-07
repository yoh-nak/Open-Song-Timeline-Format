import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import { resolve } from "node:path";
import test from "node:test";
import { pathToFileURL } from "node:url";

const installed = process.env.OSTF_TEST_INSTALLED_NPM;
const { describeCapabilities, generateBass, generateHarmony, generateMelody, generatePhrase, generateRhythm,
  inspectImplementationProfile, materializeBassCandidate, materializeHarmonyCandidate, materializePhraseCandidate, materializeRhythmCandidate,
  materializeMelodyCandidate, materializeOstfpHarmonyCandidate, materializeOstfpMelodyCandidate, materializeOstfpPhraseCandidate,
  openProject, packageScore, readCoreNoteWindow } =
  await (installed ? import(pathToFileURL(resolve(installed, "dist", "index.js")).href) : import("../dist/index.js"));

const root = new URL("../../../", import.meta.url);
const fixture = JSON.parse(await readFile(new URL("sdk/fixtures/harmony-generation.json", root)));
const source = await readFile(new URL(fixture.score, root));
const cap = 65536;
const limits = {maxArchiveBytes: cap, maxExpandedBytes: cap, maxMembers: 8};
const codeIs = code => error => error.diagnostic?.code === code;
const encode = value => Buffer.from(JSON.stringify(value));
const melody = JSON.parse(await readFile(new URL("sdk/fixtures/melody-generation.json", root)));
const melodySource = await readFile(new URL(melody.score, root));
const bass = JSON.parse(await readFile(new URL("sdk/fixtures/bass-generation.json", root)));
const bassSource = await readFile(new URL(bass.score, root));
const rhythm = JSON.parse(await readFile(new URL("sdk/fixtures/rhythm-generation.json", root)));
const rhythmSource = await readFile(new URL(rhythm.score, root));
const phrase = JSON.parse(await readFile(new URL("sdk/fixtures/phrase-generation.json", root)));
const phraseSource = await readFile(new URL(phrase.score, root));

test("Harmony fills four complete bars in fixed 3/4", async () => {
  const profile = inspectImplementationProfile(describeCapabilities(), cap);
  assert.deepEqual(profile.claims.find(claim => claim.id === "offline-harmony-3-4").actions, ["generate"]);
  for (const ppq of [480, 960]) {
    const core = JSON.parse(source);
    core.ppq = ppq;
    core.timeline.barOrigin = 1;
    core.timeline.meterChanges[0].numerator = 3;
    const bar = 3 * ppq;
    const request = {...fixture.offline.request, startTick: bar};
    const input = encode(core);
    const candidate = await generateHarmony(input, request, cap);
    assert.equal(candidate.context.meter, "3/4");
    assert.deepEqual(candidate.chords.map(chord => [chord.label, chord.start, chord.duration]),
      fixture.offline.labels.map((label, index) => [label, (index + 1) * bar, bar]));
    const result = await materializeHarmonyCandidate(input, request, candidate, cap);
    const reopened = JSON.parse(Buffer.from(result.output.copyBytes()));
    assert.deepEqual(reopened.timeline, core.timeline);
    assert.deepEqual(reopened.harmony.chords.map(chord => [chord.label, chord.start, chord.duration]),
      fixture.offline.labels.map((label, index) => [label, (index + 1) * bar, bar]));
    await assert.rejects(generateHarmony(input, {...request, startTick: 4 * ppq}, cap),
      codeIs("SDK.INVALID_ARGUMENT"));
    core.timeline.meterChanges.push({at: 2 * bar, numerator: 4, denominator: 4});
    await assert.rejects(generateHarmony(encode(core), request, cap), codeIs("SDK.UNSUPPORTED_FORMAT"));
  }
});

test("Harmony preserves the fixed 6/8 signature and gives the provider the full bar", async () => {
  const profile = inspectImplementationProfile(describeCapabilities(), cap);
  assert.deepEqual(profile.claims.find(claim => claim.id === "offline-harmony-6-8").actions, ["generate"]);
  const core = JSON.parse(source);
  core.ppq = 481;
  core.timeline.meterChanges = [{at: 0, numerator: 6, denominator: 8}];
  const bar = 1443;
  const request = {...fixture.offline.request, startTick: bar};
  const input = encode(core);
  const candidate = await generateHarmony(input, request, cap, context => {
    assert.equal(context.ticksPerBar, bar);
    assert.equal(context.meter, "6/8");
    return fixture.external.provider;
  });
  const result = await materializeHarmonyCandidate(input, request, candidate, cap);
  const {meter, ...oldContext} = candidate.context;
  assert.equal(meter, "6/8");
  const legacy = await materializeHarmonyCandidate(input, request, {...candidate, context: oldContext}, cap);
  assert.deepEqual(legacy.output.copyBytes(), result.output.copyBytes());
  await assert.rejects(materializeHarmonyCandidate(input, request,
    {...candidate, context: {...candidate.context, meter: "3/4"}}, cap), codeIs("SDK.INVALID_STRUCTURE"));
  const reopened = JSON.parse(Buffer.from(result.output.copyBytes()));
  assert.deepEqual(reopened.timeline, core.timeline);
  assert.deepEqual(reopened.harmony.chords.map(chord => [chord.start, chord.duration]),
    [[1443,1443], [2886,1443], [4329,1443], [5772,1443]]);
  core.timeline.meterChanges[0].numerator = 9;
  await assert.rejects(generateHarmony(encode(core), request, cap), codeIs("SDK.UNSUPPORTED_FORMAT"));
});

test("Harmony uses the local bar origin between meter changes", async () => {
  const core = JSON.parse(source);
  core.ppq = 480;
  core.timeline.meterChanges = [
    {at: 0, numerator: 4, denominator: 4},
    {at: 1920, numerator: 6, denominator: 8},
    {at: 7680, numerator: 3, denominator: 4},
  ];
  const intro = {id: "intro", start: 0, duration: 1920, label: "G"};
  core.harmony.chords.push(intro);
  const input = encode(core);
  const request = {...fixture.offline.request, startTick: 1920, protectedRanges: [{startTick: 0, endTick: 1920}]};
  const candidate = await generateHarmony(input, request, cap);
  assert.equal(candidate.context.meter, "6/8");
  assert.deepEqual(candidate.chords.map(chord => [chord.label, chord.start, chord.duration]),
    [["C", 1920, 1440], ["F", 3360, 1440], ["G", 4800, 1440], ["C", 6240, 1440]]);
  const {output} = await materializeHarmonyCandidate(input, request, candidate, cap);
  const reopened = JSON.parse(Buffer.from(output.copyBytes()));
  assert.deepEqual(reopened.timeline, core.timeline);
  assert.deepEqual(reopened.harmony.chords[0], intro);
  const archive = await packageScore(input, limits, "meter-span", "Meter span");
  const applied = await materializeOstfpHarmonyCandidate(archive.original.copyBytes(), await archive.original.identify(),
    limits, request, candidate);
  assert.deepEqual((await openProject(applied.copyBytes(), limits)).score.original.copyBytes(), output.copyBytes());
  await assert.rejects(generateHarmony(input, {...request, startTick: 2880}, cap), codeIs("SDK.INVALID_ARGUMENT"));
  await assert.rejects(generateHarmony(input, {...request, startTick: 3360}, cap), codeIs("SDK.UNSUPPORTED_FORMAT"));
  core.timeline.meterChanges[1].at = 1919;
  await assert.rejects(generateHarmony(encode(core), request, cap), codeIs("SDK.UNSUPPORTED_FORMAT"));
});

test("Source Tick generation preserves display bar numbering", async () => {
  const harmonyCore = JSON.parse(source);
  harmonyCore.timeline.barOrigin = 1;
  const harmonyInput = encode(harmonyCore);
  const harmonyRequest = fixture.offline.request;
  const harmony = await generateHarmony(harmonyInput, harmonyRequest, cap);
  assert.equal(harmony.chords[0].start, 0);
  const harmonyResult = await materializeHarmonyCandidate(harmonyInput, harmonyRequest, harmony, cap);
  assert.equal(JSON.parse(Buffer.from(harmonyResult.output.copyBytes())).timeline.barOrigin, 1);
  await assert.rejects(generateHarmony(harmonyInput, {...harmonyRequest, startTick: 1}, cap),
    codeIs("SDK.INVALID_ARGUMENT"));

  const phraseCore = JSON.parse(phraseSource);
  phraseCore.timeline.barOrigin = 1;
  const phraseInput = encode(phraseCore);
  const {request} = phrase;
  const candidate = await generatePhrase(phraseInput, request, cap);
  const {output} = await materializePhraseCandidate(phraseInput, request, candidate, cap);
  assert.equal(JSON.parse(Buffer.from(output.copyBytes())).timeline.barOrigin, 1);
  for (const part of [request.melody, request.bass, request.rhythm]) {
    const notes = readCoreNoteWindow(output.copyBytes(), 1920, 3840, cap, 100, part.trackId, part.clipId);
    assert.equal(notes[0].startTick, 1920);
  }
  await assert.rejects(generatePhrase(phraseInput, {...request,
    melody: {...request.melody, startTick: 1921}, bass: {...request.bass, startTick: 1921},
    rhythm: {...request.rhythm, startTick: 1921}}, cap), codeIs("SDK.INVALID_ARGUMENT"));
});

test("3/4 Rhythm and Phrase share a six-step grid and one verified Core", async () => {
  const profile = inspectImplementationProfile(describeCapabilities(), cap);
  for (const id of ["offline-rhythm-3-4", "offline-phrase-3-4"]) {
    assert.deepEqual(profile.claims.find(claim => claim.id === id).actions, ["generate"]);
  }
  const core = JSON.parse(phraseSource);
  core.timeline.meterChanges[0].numerator = 3;
  Object.assign(core.harmony.chords[0], {start: 1440, duration: 1440});
  core.tracks[0].clips[0].start = 1200;
  const input = encode(core);
  const request = {...phrase.request, melody: {...phrase.request.melody, startTick: 1440},
    bass: {...phrase.request.bass, startTick: 1440}, rhythm: {...phrase.request.rhythm, startTick: 1440}};
  const candidate = await generatePhrase(input, request, cap);
  assert.deepEqual(candidate.rhythm.provider.hits.map(hit => [hit.step, hit.slotIndex]),
    [[0, 0], [0, 2], [1, 2], [2, 1], [2, 2], [3, 2], [4, 0], [4, 2], [5, 2]]);
  const {output} = await materializePhraseCandidate(input, request, candidate, cap);
  for (const [index, part] of [request.melody, request.bass, request.rhythm].entries()) {
    const notes = readCoreNoteWindow(output.copyBytes(), 1440, 2880, cap, 100, part.trackId, part.clipId);
    assert.equal(notes.length, [3, 2, 9][index]);
    assert.equal(notes[0].startTick, 1440);
    assert.ok(notes.every(note => note.endTick <= 2880));
  }
  const project = await packageScore(input, limits, "phrase-waltz", "Phrase waltz");
  const archive = await materializeOstfpPhraseCandidate(project.original.copyBytes(), await project.original.identify(),
    limits, request, candidate);
  assert.deepEqual((await openProject(archive.copyBytes(), limits)).score.original.copyBytes(), output.copyBytes());
  await assert.rejects(generateRhythm(input, request.rhythm, cap, context => {
    assert.equal(context.beatsPerBar, 3);
    return {...rhythm.provider, hits: [{step: 6, slotIndex: 1}]};
  }), codeIs("SDK.INVALID_STRUCTURE"));
});

for (const mixedMeter of [false, true]) test(`6/8 Phrase saves two dotted-quarter slots and eight drum hits (${mixedMeter ? "after a 4/4 intro" : "fixed meter"})`, async () => {
  const config = phrase.compound;
  const bar = mixedMeter ? 1920 : config.startTick;
  const end = bar + config.startTick;
  const core = JSON.parse(phraseSource);
  const compound = {at: mixedMeter ? bar : 0, numerator: 6, denominator: 8};
  core.timeline.meterChanges = mixedMeter
    ? [core.timeline.meterChanges[0], compound, {at: end, numerator: 3, denominator: 4}]
    : [compound];
  Object.assign(core.harmony.chords[0], {start: bar, duration: config.startTick});
  core.tracks[0].clips[0].start = bar - 240;
  const input = encode(core);
  const request = {...phrase.request, melody: {...phrase.request.melody, startTick: bar},
    bass: {...phrase.request.bass, startTick: bar}, rhythm: {...phrase.request.rhythm, startTick: bar}};
  const profile = inspectImplementationProfile(describeCapabilities(), cap);
  assert.deepEqual(profile.claims.find(claim => claim.id === "offline-phrase-6-8").actions, ["generate"]);
  const candidate = await generatePhrase(input, request, cap);
  assert.equal(candidate.melody.context.beatTicks, config.beatTicks);
  assert.equal(candidate.bass.context.beatTicks, config.beatTicks);
  assert.equal(candidate.rhythm.context.meter, "6/8");
  const {output} = await materializePhraseCandidate(input, request, candidate, cap);
  const edited = output.copyBytes();
  assert.deepEqual(JSON.parse(Buffer.from(edited)).timeline, core.timeline);
  for (const [index, part] of [request.melody, request.bass, request.rhythm].entries()) {
    const notes = readCoreNoteWindow(edited, bar, end, cap, 100, part.trackId, part.clipId);
    assert.equal(notes.length, config.counts[index]);
    assert.equal(notes[0].startTick, bar);
    if (index < 2) {
      assert.deepEqual(notes.map(note => [note.startTick, note.endTick]),
        [[bar, bar + config.beatTicks], [bar + config.beatTicks, end]]);
    } else {
      assert.deepEqual(notes.map(note => note.soundSlotId), rhythm.compound.slotIds);
    }
  }
  if (mixedMeter) {
    const crossing = structuredClone(core);
    crossing.timeline.meterChanges[2].at -= 240;
    await assert.rejects(generatePhrase(encode(crossing), request, cap), codeIs("SDK.UNSUPPORTED_FORMAT"));
    const offGrid = Object.fromEntries(
      ["melody", "bass", "rhythm"].map(part => [part, {...request[part], startTick: bar + 240}]));
    await assert.rejects(generatePhrase(input, {...request, ...offGrid}, cap), codeIs("SDK.INVALID_ARGUMENT"));
  }
  const packed = await packageScore(input, limits, "phrase-6-8", "Phrase 6/8");
  const project = await materializeOstfpPhraseCandidate(packed.original.copyBytes(), await packed.original.identify(),
    limits, request, candidate);
  assert.deepEqual((await openProject(project.copyBytes(), limits)).score.original.copyBytes(), edited);
});

test("6/8 Rhythm uses two groups of three eighth notes and pins the meter", async () => {
  const config = rhythm.compound;
  const core = JSON.parse(rhythmSource);
  core.timeline.meterChanges = [{at:0, numerator:6, denominator:8}];
  core.tracks[0].clips[0].start = 1200;
  const request = {...rhythm.request, startTick:1440};
  const input = encode(core);
  const candidate = await generateRhythm(input, request, cap);
  const profile = inspectImplementationProfile(describeCapabilities(), cap);
  assert.deepEqual(profile.claims.find(claim => claim.id === "offline-rhythm-6-8").actions, ["generate"]);
  assert.equal(candidate.context.meter, "6/8");
  assert.equal(candidate.context.beatsPerBar, undefined);
  assert.equal(candidate.provider.engineId, "org.ostf.rhythm.compound");
  const {output} = await materializeRhythmCandidate(input, request, candidate, cap);
  const reopened = JSON.parse(Buffer.from(output.copyBytes()));
  assert.deepEqual(reopened.timeline, core.timeline);
  const notes = readCoreNoteWindow(output.copyBytes(), 1440, 2880, cap, 100, request.trackId, request.clipId);
  assert.deepEqual(notes.map(note => note.startTick), config.sourceStarts);
  assert.deepEqual(notes.map(note => note.soundSlotId), config.slotIds);
  const supplied = await generateRhythm(input, request, cap, context => {
    assert.equal(context.meter, "6/8");
    return config.provider;
  });
  assert.deepEqual(supplied.notes.map(note => note.soundSlotId), ["bd", "sd"]);
  await assert.rejects(generateRhythm(input, request, cap, () =>
    ({...config.provider, hits:[{step:6, slotIndex:0}]})), codeIs("SDK.INVALID_STRUCTURE"));
});

test("3/4 Phrase keeps mixer routes and the bound asset in an existing project", async () => {
  const input = await readFile(new URL(phrase.waltzProject, root));
  const original = await openProject(input, limits);
  const score = original.score.original.copyBytes();
  const request = {...phrase.request, melody: {...phrase.request.melody, startTick: 1440},
    bass: {...phrase.request.bass, startTick: 1440}, rhythm: {...phrase.request.rhythm, startTick: 1440}};
  const candidate = await generatePhrase(score, request, cap);
  const result = await materializeOstfpPhraseCandidate(input, await original.original.identify(), limits, request, candidate);
  assert.deepEqual(await result.identify(), phrase.waltzMaterializedProject);
  const project = await openProject(result.copyBytes(), limits);
  const expected = await materializePhraseCandidate(score, request, candidate, cap);
  assert.deepEqual(project.score.original.copyBytes(), expected.output.copyBytes());
  assert.deepEqual(project.memberPaths, original.memberPaths);
  assert.deepEqual(project.readMember("settings.txt").copyBytes(), original.readMember("settings.txt").copyBytes());
  const readJson = (pkg, name) => JSON.parse(Buffer.from(pkg.readMember(name).copyBytes()));
  const production = readJson(original, "production.json");
  const manifest = readJson(original, "manifest.json");
  const digest = (await project.score.original.identify()).sha256;
  production.score.sha256 = digest;
  manifest.score.sha256 = digest;
  manifest.documents[0].sha256 = (await project.readMember("production.json").identify()).sha256;
  assert.deepEqual(readJson(project, "production.json"), production);
  assert.deepEqual(readJson(project, "manifest.json"), manifest);
  assert.deepEqual(input, await readFile(new URL(phrase.waltzProject, root)));
});

test("Phrase verifies three candidates against the same Core and writes one exact result", async () => {
  const {request} = phrase;
  const profile = inspectImplementationProfile(describeCapabilities(), cap);
  assert.deepEqual(profile.claims.find(claim => claim.id === "offline-phrase").actions, ["generate"]);
  const candidate = await generatePhrase(phraseSource, request, cap);
  for (const [index, key] of ["melody", "bass", "rhythm"].entries()) {
    assert.deepEqual(candidate[key].context.baseIdentity, candidate.baseIdentity);
    assert.equal(candidate[key].notes[0].start, phrase.clipStarts[index]);
  }
  const {original, output} = await materializePhraseCandidate(phraseSource, request, candidate, cap);
  assert.deepEqual(await output.identify(), phrase.materializedCore);
  assert.deepEqual(Buffer.from(original.copyBytes()), phraseSource);
  for (const [index, part] of [request.melody, request.bass, request.rhythm].entries()) {
    const notes = readCoreNoteWindow(output.copyBytes(), 1920, 3840, cap, 100, part.trackId, part.clipId);
    assert.equal(notes.length, phrase.counts[index]);
    assert.equal(notes[0].startTick, 1920);
  }
});

test("Phrase writes one OSTFP and preserves all three mixer routes and the bound attachment", async () => {
  const archive = await readFile(new URL(phrase.project, root));
  const reviewed = await readFile(new URL(phrase.companionReviewProject, root));
  const project = await openProject(archive, limits);
  const identity = await project.original.identify();
  const score = project.score.original.copyBytes();
  const {request} = phrase;
  const candidate = await generatePhrase(score, request, cap);
  const output = await materializeOstfpPhraseCandidate(archive, identity, limits, request, candidate);
  assert.deepEqual(await output.identify(), phrase.materializedProject);
  const reopened = await openProject(output.copyBytes(), limits);
  assert.deepEqual(await reopened.score.original.identify(), phrase.materializedCore);
  assert.deepEqual(reopened.memberPaths, project.memberPaths);
  assert.deepEqual(reopened.readMember("settings.txt").copyBytes(), project.readMember("settings.txt").copyBytes());
  const readJson = (pkg, name) => JSON.parse(Buffer.from(pkg.readMember(name).copyBytes()));
  const production = readJson(project, "production.json");
  assert.deepEqual(production.channels.slice(0, 3).map(channel => [channel.trackId, channel.outputChannelId]),
    [["lead", "master"], ["bass", "master"], ["drums", "master"]]);
  production.score.sha256 = phrase.materializedCore.sha256;
  assert.deepEqual(readJson(reopened, "production.json"), production);
  const manifest = readJson(project, "manifest.json");
  manifest.score.sha256 = phrase.materializedCore.sha256;
  manifest.documents[0].sha256 = (await reopened.readMember("production.json").identify()).sha256;
  assert.deepEqual(readJson(reopened, "manifest.json"), manifest);
  const stale = await generatePhrase(Buffer.concat([score, Buffer.from(" ")]), request, cap);
  const invalid = {...candidate, rhythm: {...candidate.rhythm, notes: candidate.rhythm.notes.slice(1)}};
  const reviewIdentity = await (await openProject(reviewed, limits)).original.identify();
  for (const [input, pin, proposal, code] of [
    [reviewed, identity, candidate, "SDK.STALE_ARTIFACT"],
    [archive, identity, stale, "SDK.STALE_ARTIFACT"],
    [archive, identity, invalid, "SDK.INVALID_STRUCTURE"],
    [reviewed, reviewIdentity, candidate, "SDK.UNSUPPORTED_FORMAT"],
  ]) {
    await assert.rejects(materializeOstfpPhraseCandidate(input, pin, limits, request, proposal), codeIs(code));
  }
  assert.deepEqual(archive, await readFile(new URL(phrase.project, root)));
  assert.deepEqual(reviewed, await readFile(new URL(phrase.companionReviewProject, root)));
});

test("Phrase snapshots its inputs and refuses a stale, invalid, or oversized complete edit", async () => {
  const request = structuredClone(phrase.request);
  const mutable = Buffer.from(phraseSource);
  const proposal = await generatePhrase(mutable, request, cap, {
    melody: async () => {
      mutable.fill(0);
      request.rhythm.hatSlotId = "bad";
      return {engineId:"org.example.phrase", engineVersion:"1", pitchIndices:[0, 1, 2, 1]};
    },
  });
  const output = await materializePhraseCandidate(phraseSource, phrase.request, proposal, cap);
  assert.deepEqual(await output.output.identify(), phrase.materializedCore);
  const lastPartInvalid = {...proposal, rhythm:{...proposal.rhythm, notes: proposal.rhythm.notes.slice(1)}};
  await assert.rejects(materializePhraseCandidate(phraseSource, phrase.request, lastPartInvalid, cap),
    codeIs("SDK.INVALID_STRUCTURE"));
  await assert.rejects(materializePhraseCandidate(Buffer.concat([phraseSource, Buffer.from(" ")]), phrase.request, proposal, cap),
    codeIs("SDK.STALE_ARTIFACT"));
  await assert.rejects(materializePhraseCandidate(phraseSource, phrase.request, proposal, phrase.materializedCore.byteLength - 1),
    codeIs("SDK.RESOURCE_LIMIT"));
  const {melody, bass, rhythm} = phrase.request;
  for (const altered of [
    {melody, bass:{...bass, trackId:melody.trackId}, rhythm},
    {melody, bass:{...bass, id:melody.id}, rhythm},
    {melody, bass, rhythm:{...rhythm, startTick:0}},
  ]) {
    await assert.rejects(generatePhrase(phraseSource, {...phrase.request, ...altered}, cap), codeIs("SDK.INVALID_ARGUMENT"));
  }
  assert.deepEqual(phraseSource, await readFile(new URL(phrase.score, root)));
});

test("offline Rhythm writes exact simultaneous Sound Slot notes for one assigned Drum Kit", async () => {
  const {request} = rhythm;
  const profile = inspectImplementationProfile(describeCapabilities(), cap);
  assert.deepEqual(profile.claims.find(claim => claim.id === "offline-rhythm").actions, ["generate"]);
  const candidate = await generateRhythm(rhythmSource, request, cap);
  assert.deepEqual(candidate.context.slotIds, ["bd", "sd", "hh"]);
  assert.deepEqual(candidate.notes.map(note => note.soundSlotId), rhythm.slotIds);
  const {original, output} = await materializeRhythmCandidate(rhythmSource, request, candidate, cap);
  assert.deepEqual(await output.identify(), rhythm.materializedCore);
  assert.deepEqual(Buffer.from(original.copyBytes()), rhythmSource);
  const notes = readCoreNoteWindow(output.copyBytes(), 1920, 3840, cap, 100, request.trackId, request.clipId);
  assert.deepEqual(notes.map(note => note.startTick), rhythm.sourceStarts);
  assert.deepEqual(notes.map(note => note.soundSlotId), rhythm.slotIds);
  assert.ok(notes.every(note => note.pitch === undefined && note.endTick - note.startTick === rhythm.duration));
});

test("Rhythm validates distinct hits, kit membership, bar grid, scope and candidate freshness", async () => {
  const request = {...rhythm.request, velocity: 77};
  const candidate = await generateRhythm(rhythmSource, request, cap, context => {
    assert.equal(context.kitId, request.kitId);
    return rhythm.provider;
  });
  assert.deepEqual(candidate.notes.map(note => note.soundSlotId), rhythm.providerSlots);
  assert.ok(candidate.notes.every(note => note.velocity === 77));
  await materializeRhythmCandidate(rhythmSource, request, candidate, cap);
  const altered = {...candidate, notes: [{...candidate.notes[0], soundSlotId: "ride"}, ...candidate.notes.slice(1)]};
  await assert.rejects(materializeRhythmCandidate(rhythmSource, request, altered, cap), codeIs("SDK.INVALID_STRUCTURE"));
  await assert.rejects(materializeRhythmCandidate(Buffer.concat([rhythmSource, Buffer.from(" ")]), request, candidate, cap),
    codeIs("SDK.STALE_ARTIFACT"));
  await assert.rejects(generateRhythm(rhythmSource, {...request, hatSlotId: "ride"}, cap), codeIs("SDK.UNRESOLVED_RESOURCE"));
  await assert.rejects(generateRhythm(rhythmSource, {...request, kitId: "jazz-kit"}, cap), codeIs("SDK.UNRESOLVED_RESOURCE"));
  await assert.rejects(generateRhythm(rhythmSource, {...request, hatSlotId: "bd"}, cap), codeIs("SDK.INVALID_ARGUMENT"));
  for (const hits of [[], [{step: 8, slotIndex: 2}], [{step: 0, slotIndex: 0}, {step: 0, slotIndex: 0}]]) {
    await assert.rejects(generateRhythm(rhythmSource, request, cap, () => ({...rhythm.provider, hits})),
      codeIs("SDK.INVALID_STRUCTURE"));
  }
  const core = JSON.parse(rhythmSource);
  core.ppq = 479;
  core.tracks[0].clips[0].start = 0;
  await assert.rejects(generateRhythm(encode(core), {...request, startTick: 0}, cap), codeIs("SDK.UNSUPPORTED_FORMAT"));
  await assert.rejects(generateRhythm(rhythmSource, {...request, protectedRanges:[{startTick: 3839, endTick: 3840}]}, cap),
    codeIs("SDK.UNSUPPORTED_FORMAT"));
  const duplicateKit = JSON.parse(rhythmSource);
  duplicateKit.drumKits.push({...duplicateKit.drumKits[0]});
  await assert.rejects(generateRhythm(encode(duplicateKit), request, cap), codeIs("SDK.INVALID_STRUCTURE"));
});

test("6/8 Bass uses exact dotted-quarter slots and retains the Lead", async () => {
  const config = bass.compound;
  const core = JSON.parse(bassSource);
  core.timeline.meterChanges = [{at: 0, numerator: 6, denominator: 8}];
  Object.assign(core.harmony.chords[0], {start: config.startTick, duration: config.startTick});
  core.tracks[1].clips[0].start = config.startTick - 240;
  const request = {...bass.request, startTick: config.startTick};
  const input = encode(core);
  const profile = inspectImplementationProfile(describeCapabilities(), cap);
  assert.deepEqual(profile.claims.find(claim => claim.id === "offline-bass-6-8").actions, ["generate"]);
  const candidate = await generateBass(input, request, cap);
  assert.equal(candidate.provider.engineId, "org.ostf.bass.compound");
  assert.deepEqual(candidate.notes.map(({start, duration, pitch}) => [start, duration, pitch]), config.clipGates);
  const supplied = await generateBass(input, request, cap, context => {
    assert.deepEqual([context.meter, context.beatsPerBar, context.beatTicks], ["6/8", 2, config.beatTicks]);
    return {...bass.provider, pitchIndices: [1, 0]};
  });
  const {output} = await materializeBassCandidate(input, request, supplied, cap);
  const edited = output.copyBytes();
  const reread = JSON.parse(Buffer.from(edited));
  assert.deepEqual(reread.timeline, core.timeline);
  assert.deepEqual(reread.tracks[0], core.tracks[0]);
  const notes = readCoreNoteWindow(edited, config.startTick, 2 * config.startTick, cap, 100, request.trackId, request.clipId);
  assert.deepEqual(notes.map(({startTick, endTick, pitch}) => [startTick, endTick, pitch]), config.providerSourceGates);
  await assert.rejects(generateBass(input, request, cap, () => bass.provider), codeIs("SDK.INVALID_STRUCTURE"));
  await assert.rejects(materializeBassCandidate(input, request, {...supplied, context: {...supplied.context, beatTicks: 480}}, cap),
    codeIs("SDK.INVALID_STRUCTURE"));
  core.ppq = 481;
  await assert.rejects(generateBass(encode(core), {...request, startTick: 1443}, cap), codeIs("SDK.UNSUPPORTED_FORMAT"));
});

test("3/4 Bass uses two note gates and retains the Lead", async () => {
  const profile = inspectImplementationProfile(describeCapabilities(), cap);
  assert.deepEqual(profile.claims.find(claim => claim.id === "offline-bass-3-4").actions, ["generate"]);
  const core = JSON.parse(bassSource);
  core.timeline.meterChanges[0].numerator = 3;
  Object.assign(core.harmony.chords[0], {start: 1440, duration: 1440});
  core.tracks[1].clips[0].start = 1200;
  const input = encode(core);
  const request = {...bass.request, startTick: 1440};
  const candidate = await generateBass(input, request, cap);
  assert.equal(candidate.context.beatsPerBar, 3);
  assert.deepEqual(candidate.notes.map(({start, duration, pitch}) => [start, duration, pitch]),
    [[240, 960, 36], [1200, 480, 43]]);
  const changed = await generateBass(input, request, cap, context => {
    assert.equal(context.beatsPerBar, 3);
    return {...bass.provider, pitchIndices: [1, 0]};
  });
  const {output} = await materializeBassCandidate(input, request, changed, cap);
  assert.deepEqual(JSON.parse(Buffer.from(output.copyBytes())).tracks[0], core.tracks[0]);
  const notes = readCoreNoteWindow(output.copyBytes(), 1440, 2880, cap, 100, request.trackId, request.clipId);
  assert.deepEqual(notes.map(({startTick, endTick, pitch}) => [startTick, endTick, pitch]),
    [[1440, 2400, 43], [2400, 2880, 36]]);
  await assert.rejects(generateBass(input, request, cap, () => bass.provider), codeIs("SDK.INVALID_STRUCTURE"));
});

test("offline Bass materializes three gates in the designated Clip and preserves the Lead", async () => {
  const {request} = bass;
  const profile = inspectImplementationProfile(describeCapabilities(), cap);
  assert.deepEqual(profile.claims.find(claim => claim.id === "offline-bass").actions, ["generate"]);
  const candidate = await generateBass(bassSource, request, cap);
  assert.deepEqual(candidate.context.bassPitches, [36, 43]);
  assert.deepEqual(candidate.notes.map(note => note.start), bass.clipStarts);
  assert.deepEqual(candidate.notes.map(note => note.duration), bass.durations);
  assert.ok(candidate.notes.every(note => !Object.hasOwn(note, "velocity")));
  const {original, output} = await materializeBassCandidate(bassSource, request, candidate, cap);
  assert.deepEqual(await output.identify(), bass.materializedCore);
  assert.deepEqual(Buffer.from(original.copyBytes()), bassSource);
  const reopened = readCoreNoteWindow(output.copyBytes(), 1920, 3840, cap, 100, request.trackId, request.clipId);
  assert.deepEqual(reopened.map(note => [note.startTick, note.endTick, note.pitch]), bass.sourceGates);
  assert.deepEqual(JSON.parse(Buffer.from(output.copyBytes())).tracks[0], JSON.parse(bassSource).tracks[0]);
});

test("Bass checks provider choices, written fifth, stale candidate and protected scope", async () => {
  const request = {...bass.request, velocity: 82};
  const choice = await generateBass(bassSource, request, cap, async context => {
    assert.deepEqual(context.bassPitches, [36, 43]);
    return bass.provider;
  });
  assert.deepEqual(choice.notes.map(note => note.pitch), bass.providerPitches);
  assert.ok(choice.notes.every(note => note.velocity === 82));
  await materializeBassCandidate(bassSource, request, choice, cap);
  await assert.rejects(generateBass(bassSource, request, cap, () => ({...bass.provider, pitchIndices: [0, 2, 1]})),
    codeIs("SDK.INVALID_STRUCTURE"));
  await assert.rejects(materializeBassCandidate(Buffer.concat([bassSource, Buffer.from(" ")]), request, choice, cap),
    codeIs("SDK.STALE_ARTIFACT"));
  await assert.rejects(materializeBassCandidate(bassSource, request, {...choice, notes: choice.notes.slice(1)}, cap),
    codeIs("SDK.INVALID_STRUCTURE"));
  await assert.rejects(generateBass(bassSource, {...request, protectedRanges: [{startTick: 3839, endTick: 3840}]}, cap),
    codeIs("SDK.UNSUPPORTED_FORMAT"));
  const diminished = JSON.parse(bassSource);
  diminished.harmony.chords[0].intervals = [0, 3, 6];
  assert.deepEqual((await generateBass(encode(diminished), request, cap)).notes.map(note => note.pitch), [36, 42, 36]);
  const occupied = JSON.parse(bassSource);
  occupied.tracks[1].clips.push({id: "spill", start: 1800, duration: 300,
    notes: [{id: "spill-note", start: 0, duration: 300, pitch: 43, enabled: false}]});
  await assert.rejects(generateBass(encode(occupied), request, cap), codeIs("SDK.UNSUPPORTED_FORMAT"));
});

test("apply Melody in an OSTFP and keep the mixer and bound attachment", async () => {
  const archive = await readFile(new URL(melody.project, root));
  const reviewed = await readFile(new URL(melody.companionReviewProject, root));
  const project = await openProject(archive, limits);
  const reviewProject = await openProject(reviewed, limits);
  const identity = await project.original.identify();
  const score = project.score.original.copyBytes();
  const {request} = melody;
  const candidate = await generateMelody(score, request, cap);
  const output = await materializeOstfpMelodyCandidate(archive, identity, limits, request, candidate);
  assert.deepEqual(await output.identify(), melody.materializedProject);
  const reopened = await openProject(output.copyBytes(), limits);
  assert.deepEqual(reopened.score.original.copyBytes(),
    (await materializeMelodyCandidate(score, request, candidate, cap)).output.copyBytes());
  assert.deepEqual(reopened.memberPaths, project.memberPaths);
  assert.deepEqual(reopened.readMember("settings.txt").copyBytes(), project.readMember("settings.txt").copyBytes());
  const readJson = (package_, path) => JSON.parse(Buffer.from(package_.readMember(path).copyBytes()));
  const scoreSha = (await reopened.score.original.identify()).sha256;
  const mix = readJson(project, "production.json");
  assert.equal(mix.channels[0].trackId, request.trackId);
  mix.score.sha256 = scoreSha;
  assert.deepEqual(readJson(reopened, "production.json"), mix);
  const manifest = readJson(project, "manifest.json");
  manifest.score.sha256 = scoreSha;
  manifest.documents[0].sha256 = (await reopened.readMember("production.json").identify()).sha256;
  assert.deepEqual(readJson(reopened, "manifest.json"), manifest);
  await assert.rejects(materializeOstfpMelodyCandidate(reviewed, identity, limits, request, candidate),
    codeIs("SDK.STALE_ARTIFACT"));
  const stale = await generateMelody(Buffer.concat([score, Buffer.from(" ")]), request, cap);
  await assert.rejects(materializeOstfpMelodyCandidate(archive, identity, limits, request, stale),
    codeIs("SDK.STALE_ARTIFACT"));
  await assert.rejects(materializeOstfpMelodyCandidate(reviewed, await reviewProject.original.identify(),
    limits, request, candidate), codeIs("SDK.UNSUPPORTED_FORMAT"));
  assert.deepEqual(archive, await readFile(new URL(melody.project, root)));
  assert.deepEqual(reviewed, await readFile(new URL(melody.companionReviewProject, root)));
});

test("6/8 Melody gives the provider two exact dotted-quarter slots", async () => {
  const profile = inspectImplementationProfile(describeCapabilities(), cap);
  assert.deepEqual(profile.claims.find(claim => claim.id === "offline-melody-6-8").actions, ["generate"]);
  const compound = melody.compound;
  const core = JSON.parse(melodySource);
  Object.assign(core.timeline.meterChanges[0], {numerator: 6, denominator: 8});
  Object.assign(core.harmony.chords[0], {start: compound.startTick, duration: compound.startTick});
  core.tracks[0].clips[0].start = compound.clipStartTick;
  const input = encode(core);
  const request = {...melody.request, startTick: compound.startTick};
  const candidate = await generateMelody(input, request, cap);
  assert.equal(candidate.provider.engineId, "org.ostf.melody.compound");
  assert.deepEqual(candidate.notes.map(({start, duration, pitch}) => [start, duration, pitch]), compound.notes);
  const custom = await generateMelody(input, request, cap, context => {
    assert.deepEqual([context.meter, context.beatsPerBar, context.beatTicks], ["6/8", 2, compound.beatTicks]);
    return {...melody.provider, pitchIndices: compound.providerIndices};
  });
  const result = await materializeMelodyCandidate(input, request, custom, cap);
  assert.deepEqual(await result.output.identify(), compound.providerCore);
  const edited = result.output.copyBytes();
  const reread = JSON.parse(Buffer.from(edited));
  assert.deepEqual(reread.timeline, core.timeline);
  assert.deepEqual(reread.tracks[1], core.tracks[1]);
  const notes = readCoreNoteWindow(edited, request.startTick, request.startTick * 2, cap, 100, request.trackId, request.clipId);
  assert.deepEqual(notes.map(({startTick, endTick, pitch}) => [startTick, endTick, pitch]), compound.providerNotes);
  const packed = await packageScore(input, limits, "melody-6-8", "Melody 6/8");
  const updated = await materializeOstfpMelodyCandidate(packed.original.copyBytes(), await packed.original.identify(),
    limits, request, custom);
  const reopened = await openProject(updated.copyBytes(), limits);
  assert.deepEqual(reopened.score.original.copyBytes(), edited);
  const tampered = {...custom, context: {...custom.context, beatTicks: compound.beatTicks - 1}};
  await assert.rejects(materializeMelodyCandidate(input, request, tampered, cap), codeIs("SDK.INVALID_STRUCTURE"));
  await assert.rejects(generateMelody(input, request, cap, () => melody.provider), codeIs("SDK.INVALID_STRUCTURE"));
  const protectedStart = request.startTick + compound.beatTicks;
  await assert.rejects(generateMelody(input, {...request, protectedRanges: [{startTick: protectedStart, endTick: protectedStart + 1}]},
    cap), codeIs("SDK.UNSUPPORTED_FORMAT"));
  core.ppq = 961;
  await assert.rejects(generateMelody(encode(core), {...request, startTick: 2883}, cap), codeIs("SDK.UNSUPPORTED_FORMAT"));
});

test("3/4 Melody gives the provider three beats and preserves the other Track", async () => {
  const profile = inspectImplementationProfile(describeCapabilities(), cap);
  assert.deepEqual(profile.claims.find(claim => claim.id === "offline-melody-3-4").actions, ["generate"]);
  const core = JSON.parse(melodySource);
  core.timeline.meterChanges[0].numerator = 3;
  Object.assign(core.harmony.chords[0], {start: 2880, duration: 2880});
  core.tracks[0].clips[0].start = 2400;
  const input = encode(core);
  const request = {...melody.request, startTick: 2880};
  const candidate = await generateMelody(input, request, cap);
  assert.equal(candidate.context.beatsPerBar, 3);
  assert.deepEqual(candidate.notes.map(({start, duration, pitch}) => [start, duration, pitch]),
    [[480, 960, 60], [1440, 960, 64], [2400, 960, 67]]);
  const provider = context => {
    assert.equal(context.beatsPerBar, 3);
    return {...melody.provider, pitchIndices: [2, 1, 0]};
  };
  const changed = await generateMelody(input, request, cap, provider);
  const result = await materializeMelodyCandidate(input, request, changed, cap);
  const output = JSON.parse(Buffer.from(result.output.copyBytes()));
  assert.deepEqual(output.tracks[1], core.tracks[1]);
  const notes = readCoreNoteWindow(result.output.copyBytes(), 2880, 5760, cap, 100, request.trackId, request.clipId);
  assert.deepEqual(notes.map(({startTick, endTick, pitch}) => [startTick, endTick, pitch]),
    [[2880, 3840, 67], [3840, 4800, 64], [4800, 5760, 60]]);
  await assert.rejects(generateMelody(input, request, cap, () => melody.provider), codeIs("SDK.INVALID_STRUCTURE"));
  await assert.rejects(generateMelody(input, {...request, startTick: 3840}, cap), codeIs("SDK.INVALID_ARGUMENT"));
});

test("offline Melody writes only the authorized notes with clip-local starts", async () => {
  const {request} = melody;
  const profile = inspectImplementationProfile(describeCapabilities(), cap);
  assert.deepEqual(profile.claims.find(claim => claim.id === "offline-melody").actions, ["generate"]);
  const candidate = await generateMelody(melodySource, request, cap);
  assert.deepEqual(candidate.notes.map(note => note.start), melody.clipStarts);
  assert.deepEqual(candidate.notes.map(note => note.pitch), melody.pitches);
  assert.ok(candidate.notes.every(note => !Object.hasOwn(note, "velocity") && note.duration === 960));
  const materialized = await materializeMelodyCandidate(melodySource, request, candidate, cap);
  const expected = melodySource.toString().replace('"notes": []', `"notes": [${candidate.notes.map(note => JSON.stringify(note)).join(",")}]`);
  assert.equal(Buffer.from(materialized.output.copyBytes()).toString(), expected);
  assert.deepEqual(Buffer.from(materialized.original.copyBytes()), melodySource);
  const window = readCoreNoteWindow(materialized.output.copyBytes(), 3840, 7680, cap, 100, request.trackId, request.clipId);
  assert.deepEqual(window.map(note => note.startTick), melody.sourceStarts);
  assert.deepEqual(window.map(note => note.pitch), melody.pitches);
  await assert.rejects(materializeMelodyCandidate(materialized.output.copyBytes(), request, candidate, cap),
    codeIs("SDK.STALE_ARTIFACT"));
  const supplied = await generateMelody(melodySource, {...request, velocity: 75}, cap, context => {
    assert.deepEqual(context.chordPitches, [60,64,67]);
    assert.equal(context.clipStartTick, 3360);
    return melody.provider;
  });
  assert.deepEqual(supplied.notes.map(note => note.pitch), melody.providerPitches);
  assert.ok(supplied.notes.every(note => note.velocity === 75));
  await materializeMelodyCandidate(melodySource, {...request, velocity: 75}, supplied, cap);
});

test("Melody rejects stale, protected and overlapping edits and resolves a later Clip path", async () => {
  const {request} = melody;
  const candidate = await generateMelody(melodySource, request, cap);
  const changed = Buffer.concat([melodySource, Buffer.from(" ")]);
  await assert.rejects(materializeMelodyCandidate(changed, request, candidate, cap), codeIs("SDK.STALE_ARTIFACT"));
  const changedNote = {...candidate, notes:[{...candidate.notes[0], pitch:62}, ...candidate.notes.slice(1)]};
  await assert.rejects(materializeMelodyCandidate(melodySource, request, changedNote, cap), codeIs("SDK.INVALID_STRUCTURE"));
  await assert.rejects(generateMelody(melodySource, {...request, rootPitch:61}, cap), codeIs("SDK.INVALID_ARGUMENT"));
  await assert.rejects(generateMelody(melodySource, {...request, protectedRanges:[{startTick:7679,endTick:7680}]}, cap),
    codeIs("SDK.UNSUPPORTED_FORMAT"));
  await generateMelody(melodySource, {...request, protectedRanges:[{startTick:7680,endTick:7681}]}, cap);
  const core = JSON.parse(melodySource);
  core.tracks.reverse();
  const lead = core.tracks[1];
  lead.clips[0].duration = 4320;
  lead.clips.unshift({id:"earlier", start:0,duration:960,notes:[]});
  const nested = encode(core);
  const next = await generateMelody(nested, request, cap);
  const output = await materializeMelodyCandidate(nested, request, next, cap);
  core.tracks[1].clips[1].notes = next.notes;
  assert.deepEqual(JSON.parse(Buffer.from(output.output.copyBytes())), core);
  lead.clips[1].notes = [];
  lead.clips[0] = {id:"overlap",start:3840,duration:960,notes:[{id:"overlap-note",start:0,duration:100,pitch:58}]};
  await assert.rejects(generateMelody(encode(core), request, cap), codeIs("SDK.UNSUPPORTED_FORMAT"));
  lead.clips[0].notes[0].enabled = false;
  await assert.rejects(generateMelody(encode(core), request, cap), codeIs("SDK.UNSUPPORTED_FORMAT"));
});

function checkChords(chords, config) {
  assert.deepEqual(chords.map(chord => chord.id), [1,2,3,4].map(index => `${config.request.id}.chord.${index}`));
  assert.deepEqual(chords.map(chord => chord.label), config.labels);
  assert.deepEqual(chords.map(chord => chord.root), config.roots);
  assert.deepEqual(chords.map(chord => chord.intervals), config.intervals);
  assert.deepEqual(chords.map(chord => chord.start), config.starts);
  assert.ok(chords.every(chord => chord.duration === config.duration));
}

test("offline harmony proposes four chords and reopens the exact materialized Score", async () => {
  const config = fixture.offline;
  const candidate = await generateHarmony(source, config.request, cap);
  const profile = inspectImplementationProfile(describeCapabilities(), cap);
  const claim = profile.claims.find(value => value.id === "offline-harmony");
  assert.deepEqual(claim.actions, ["generate"]);
  assert.deepEqual(claim.families, [{family:"OSTF",versions:["6.0.0"]}]);
  checkChords(candidate.chords, config);
  const applied = await materializeHarmonyCandidate(source, config.request, candidate, cap);
  const originalText = source.toString();
  const expected = originalText.replace('"chords": []', `"chords": [${candidate.chords.map(chord => JSON.stringify(chord)).join(",")}]`);
  assert.equal(Buffer.from(applied.output.copyBytes()).toString(), expected);
  assert.deepEqual(Buffer.from(applied.original.copyBytes()), source);

  const project = await packageScore(applied.output.copyBytes(), limits, "harmony-review", "Harmony review");
  const reopened = await openProject(project.original.copyBytes(), limits);
  assert.deepEqual(reopened.score.original.copyBytes(), applied.output.copyBytes());
  await assert.rejects(materializeHarmonyCandidate(source, config.request, candidate, source.length),
    codeIs("SDK.RESOURCE_LIMIT"));
});

test("the same harmony verifier accepts an injected provider at a different PPQ", async () => {
  const config = fixture.external;
  const core = JSON.parse(source);
  core.ppq = config.ppq;
  const base = encode(core);
  const candidate = await generateHarmony(base, config.request, cap, async context => {
    assert.equal(context.key, config.request.key);
    assert.equal(context.startTick, config.request.startTick);
    assert.equal(context.ticksPerBar, config.duration);
    base[0] = 0;
    return config.provider;
  });
  checkChords(candidate.chords, config);
  assert.deepEqual(candidate.provider, config.provider);
  const applied = await materializeHarmonyCandidate(encode(core), config.request, candidate, cap);
  checkChords(JSON.parse(Buffer.from(applied.output.copyBytes())).harmony.chords, config);
});

test("apply harmony to an existing project with both input identities pinned", async () => {
  const archive = await readFile(new URL(fixture.project, root));
  const reviewed = await readFile(new URL(fixture.companionReviewProject, root));
  const project = await openProject(archive, limits);
  const reviewProject = await openProject(reviewed, limits);
  const identity = await project.original.identify();
  const {request} = fixture.offline;
  const baseScore = project.score.original.copyBytes();
  const candidate = await generateHarmony(baseScore, request, cap);
  const prepared = await materializeOstfpHarmonyCandidate(archive, identity, limits, request, candidate);
  assert.deepEqual(await prepared.identify(), fixture.materializedProject);
  const reopened = await openProject(prepared.copyBytes(), limits);
  assert.deepEqual(reopened.score.original.copyBytes(),
    (await materializeHarmonyCandidate(baseScore, request, candidate, cap)).output.copyBytes());
  assert.deepEqual(reopened.memberPaths, project.memberPaths);
  for (const path of ["mimetype", "settings.txt"]) {
    assert.deepEqual(reopened.readMember(path).copyBytes(), project.readMember(path).copyBytes());
  }
  const readJson = (package_, path) => JSON.parse(Buffer.from(package_.readMember(path).copyBytes()));
  const scoreSha = (await reopened.score.original.identify()).sha256;
  const mixPath = "production.json";
  const expectedMix = readJson(project, mixPath);
  expectedMix.score.sha256 = scoreSha;
  assert.deepEqual(readJson(reopened, mixPath), expectedMix);
  const expectedManifest = readJson(project, "manifest.json");
  expectedManifest.score.sha256 = scoreSha;
  expectedManifest.documents[0].sha256 = (await reopened.readMember(mixPath).identify()).sha256;
  assert.deepEqual(readJson(reopened, "manifest.json"), expectedManifest);
  await assert.rejects(materializeOstfpHarmonyCandidate(reviewed, identity, limits, request, candidate),
    codeIs("SDK.STALE_ARTIFACT"));
  const staleCandidate = await generateHarmony(Buffer.concat([baseScore, Buffer.from(" ")]), request, cap);
  await assert.rejects(materializeOstfpHarmonyCandidate(archive, identity, limits, request, staleCandidate),
    codeIs("SDK.STALE_ARTIFACT"));
  await assert.rejects(materializeOstfpHarmonyCandidate(reviewed, await reviewProject.original.identify(),
    limits, request, candidate), codeIs("SDK.UNSUPPORTED_FORMAT"));
  assert.deepEqual(archive, await readFile(new URL(fixture.project, root)));
  assert.deepEqual(reviewed, await readFile(new URL(fixture.companionReviewProject, root)));
});

test("an explicit Harmony ending is verified for offline and injected providers", async () => {
  const config = fixture.dominant;
  const {request} = config;
  const profile = inspectImplementationProfile(describeCapabilities(), cap);
  const claim = profile.claims.find(value => value.id === "offline-harmony-ending");
  assert.deepEqual(claim.actions, ["generate"]);
  const builtIn = await generateHarmony(source, request, cap);
  assert.deepEqual(builtIn.provider.degrees, [1, 6, 2, 5]);
  checkChords(builtIn.chords, config);
  assert.equal(builtIn.context.ending, "dominant");
  const output = await materializeHarmonyCandidate(source, request, builtIn, cap);
  checkChords(JSON.parse(Buffer.from(output.output.copyBytes())).harmony.chords, config);
  const provider = context => {
    assert.equal(context.ending, "dominant");
    return fixture.external.provider;
  };
  const accepted = await generateHarmony(source, request, cap, provider);
  assert.equal(accepted.chords[3].label, "G");
  await materializeHarmonyCandidate(source, request, accepted, cap);
  await assert.rejects(generateHarmony(source, request, cap, () => ({...accepted.provider, degrees: [1, 4, 5, 1]})),
    codeIs("SDK.INVALID_STRUCTURE"));
  const tonic = {...request, ending: "tonic"};
  const closed = await generateHarmony(source, tonic, cap);
  assert.deepEqual(closed.provider.degrees, [1, 4, 5, 1]);
  await assert.rejects(materializeHarmonyCandidate(source, tonic, accepted, cap), codeIs("SDK.INVALID_STRUCTURE"));
  const unspecified = {id: request.id, startTick: request.startTick, key: request.key};
  await assert.rejects(materializeHarmonyCandidate(source, unspecified, closed, cap), codeIs("SDK.INVALID_STRUCTURE"));
  await assert.rejects(generateHarmony(source, {...request, ending: "subdominant"}, cap), codeIs("SDK.INVALID_ARGUMENT"));
});

test("a plagal Harmony ending requires degree four followed by the tonic", async () => {
  const {request, degrees, labels, minorLabels, materializedCore, materializedCoreCrlf} = fixture.plagal;
  const lfSource = source.toString("utf8").replaceAll("\r\n", "\n");
  for (const [newlines, expected] of [[lfSource, materializedCore], [lfSource.replaceAll("\n", "\r\n"), materializedCoreCrlf]]) {
    const input = Buffer.from(newlines);
    const major = await generateHarmony(input, request, cap);
    assert.deepEqual(major.provider.degrees, degrees);
    const written = await materializeHarmonyCandidate(input, request, major, cap);
    assert.deepEqual(await written.output.identify(), expected);
    assert.deepEqual(JSON.parse(Buffer.from(written.output.copyBytes())).harmony.chords.map(chord => chord.label), labels);
  }
  const minor = await generateHarmony(source, {...request, key: "A", mode: "minor"}, cap);
  assert.deepEqual(minor.chords.map(chord => chord.label), minorLabels);
  const external = await generateHarmony(source, request, cap, context => {
    assert.equal(context.ending, "plagal");
    return {...fixture.external.provider, degrees: [1, 2, 4, 1]};
  });
  await materializeHarmonyCandidate(source, request, external, cap);
  for (const wrong of [[1, 6, 5, 1], [1, 6, 4, 5]]) {
    const provider = {...external.provider, degrees: wrong};
    await assert.rejects(generateHarmony(source, request, cap, () => provider), codeIs("SDK.INVALID_STRUCTURE"));
    await assert.rejects(materializeHarmonyCandidate(source, request, {...external, provider}, cap),
      codeIs("SDK.INVALID_STRUCTURE"));
  }
});

test("a Harmony seed selects a stable recipe and binds the candidate", async () => {
  const {request, variants} = fixture.seeded;
  const profile = inspectImplementationProfile(describeCapabilities(), cap);
  assert.deepEqual(profile.claims.find(value => value.id === "offline-harmony-seed").actions, ["generate"]);
  const unseeded = await generateHarmony(source, request, cap);
  assert.equal(unseeded.provider.engineVersion, "1");
  assert.equal(Object.hasOwn(unseeded.context, "seed"), false);
  assert.equal((await generateHarmony(source, {...request, seed: -0}, cap)).context.seed, 0);
  for (const {seed, degrees, labels} of variants) {
    const seeded = {...request, seed};
    const candidate = await generateHarmony(source, seeded, cap);
    assert.equal(candidate.provider.engineVersion, "2");
    assert.equal(candidate.context.seed, seed);
    assert.deepEqual(candidate.provider.degrees, degrees);
    assert.deepEqual(await generateHarmony(source, seeded, cap), candidate);
    const written = await materializeHarmonyCandidate(source, seeded, candidate, cap);
    assert.deepEqual(JSON.parse(Buffer.from(written.output.copyBytes())).harmony.chords.map(chord => chord.label), labels);
    await assert.rejects(materializeHarmonyCandidate(source, {...seeded, seed: seed === 0 ? 1 : 0}, candidate, cap),
      codeIs("SDK.INVALID_STRUCTURE"));
  }
  const custom = await generateHarmony(source, {...request, seed: 9}, cap, context => {
    assert.equal(context.seed, 9);
    return {...fixture.external.provider, degrees: [1, 2, 4, 1]};
  });
  await materializeHarmonyCandidate(source, {...request, seed: 9}, custom, cap);
  for (const bad of [-1, 1.25, 2 ** 32, true]) {
    await assert.rejects(generateHarmony(source, {...request, seed: bad}, cap), codeIs("SDK.INVALID_ARGUMENT"));
  }
});

test("natural minor follows the authored key and timed Scale", async () => {
  const config = fixture.minor;
  const {request} = config;
  const core = JSON.parse(source);
  core.song.key = {state:"tonal", tonic:{step:"A", alter:0}, mode:"minor"};
  core.harmony.scales.push({id:"minor-song", start:0, duration:15360,
    tonic:core.song.key.tonic, intervals:config.scale});
  const input = encode(core);
  const generated = await generateHarmony(input, request, cap);
  const profile = inspectImplementationProfile(describeCapabilities(), cap);
  assert.deepEqual(profile.claims.find(value => value.id === "offline-harmony-minor").actions, ["generate"]);
  checkChords(generated.chords, config);
  const output = await materializeHarmonyCandidate(input, request, generated, cap);
  const written = JSON.parse(Buffer.from(output.output.copyBytes()));
  assert.deepEqual(written.song.key, core.song.key);
  assert.deepEqual(written.harmony.scales, core.harmony.scales);
  checkChords(written.harmony.chords, config);
  const supplied = await generateHarmony(input, request, cap, context => {
    assert.equal(context.mode, "minor");
    return fixture.external.provider;
  });
  assert.deepEqual(supplied.chords.map(chord => chord.label), ["Am", "F", "G", "Em"]);
  await assert.rejects(generateHarmony(input, {...request, mode:"major"}, cap), codeIs("SDK.UNSUPPORTED_FORMAT"));
  const invalid = {...generated, context:{...generated.context, mode:"major"}};
  await assert.rejects(materializeHarmonyCandidate(input, request, invalid, cap), codeIs("SDK.INVALID_STRUCTURE"));
  core.harmony.scales[0].intervals = [0,2,3,5,7,8,11];
  await assert.rejects(generateHarmony(encode(core), request, cap), codeIs("SDK.UNSUPPORTED_FORMAT"));
});

test("harmonic minor uses a raised seventh and preserves the authored minor key", async () => {
  const config = fixture.harmonicMinor;
  const {request} = config;
  const core = JSON.parse(source);
  core.song.key = {state:"tonal", tonic:{step:"A", alter:0}, mode:"minor"};
  core.harmony.scales.push({id:"raised-seventh-scale", start:0, duration:15360,
    tonic:core.song.key.tonic, intervals:config.scale});
  const input = encode(core);
  const profile = inspectImplementationProfile(describeCapabilities(), cap);
  assert.deepEqual(profile.claims.find(value => value.id === "offline-harmony-harmonic-minor").actions, ["generate"]);
  const generated = await generateHarmony(input, request, cap);
  checkChords(generated.chords, config);
  const output = await materializeHarmonyCandidate(input, request, generated, cap);
  const written = JSON.parse(Buffer.from(output.output.copyBytes()));
  assert.deepEqual(written.song.key, core.song.key);
  assert.deepEqual(written.harmony.scales, core.harmony.scales);
  checkChords(written.harmony.chords, config);
  const supplied = await generateHarmony(input, request, cap, context => {
    assert.equal(context.mode, "harmonic-minor");
    return config.provider;
  });
  assert.deepEqual(supplied.chords.map(chord => chord.label), config.providerLabels);
  assert.deepEqual(supplied.chords[1].intervals, [0,4,8]);
  assert.deepEqual(supplied.chords[2].root, {step:"G", alter:1});
  await materializeHarmonyCandidate(input, request, supplied, cap);
  core.harmony.scales[0].intervals = fixture.minor.scale;
  await assert.rejects(generateHarmony(encode(core), request, cap), codeIs("SDK.UNSUPPORTED_FORMAT"));
});

test("harmony rejects stale, conflicting, out-of-scope and malformed candidates", async () => {
  const request = fixture.offline.request;
  const candidate = await generateHarmony(source, request, cap);
  const stale = Buffer.concat([source, Buffer.from(" ")]);
  await assert.rejects(materializeHarmonyCandidate(stale, request, candidate, cap), codeIs("SDK.STALE_ARTIFACT"));
  const altered = {...candidate, chords: [{...candidate.chords[0], label: "X"}, ...candidate.chords.slice(1)]};
  await assert.rejects(materializeHarmonyCandidate(source, request, altered, cap), codeIs("SDK.INVALID_STRUCTURE"));
  await assert.rejects(materializeHarmonyCandidate(source, {...request, startTick: 3840}, candidate, cap),
    codeIs("SDK.INVALID_STRUCTURE"));
  await assert.rejects(generateHarmony(source, {...request, startTick: 1}, cap), codeIs("SDK.INVALID_ARGUMENT"));
  await assert.rejects(generateHarmony(source, {...request, constraints: [{priority:"required"}]}, cap),
    codeIs("SDK.UNSUPPORTED_FORMAT"));
  await assert.rejects(generateHarmony(source, request, cap, () => ({...fixture.external.provider, degrees: [1,2,3,8]})),
    codeIs("SDK.INVALID_STRUCTURE"));
  await assert.rejects(generateHarmony(source, {...request, protectedRanges: [{startTick:1,endTick:2}]}, cap),
    codeIs("SDK.UNSUPPORTED_FORMAT"));
  await generateHarmony(source, {...request, protectedRanges: [{startTick:15360,endTick:15361}]}, cap);
  const fractionalPpq = Buffer.from(source.toString().replace('"ppq": 960', '"ppq": 960.00000000000001'));
  await assert.rejects(generateHarmony(fractionalPpq, request, cap), codeIs("SDK.NUMBER_RANGE"));

  const core = JSON.parse(source);
  core.harmony.chords.push({id:"existing",start:0,duration:1,label:"C"});
  await assert.rejects(generateHarmony(encode(core), request, cap), codeIs("SDK.UNSUPPORTED_FORMAT"));
  core.harmony.chords[0].start = 15360;
  const adjacent = encode(core);
  const generated = await generateHarmony(adjacent, request, cap);
  const output = await materializeHarmonyCandidate(adjacent, request, generated, cap);
  assert.deepEqual(JSON.parse(Buffer.from(output.output.copyBytes())).harmony.chords[0], core.harmony.chords[0]);
  core.harmony.chords[0].id = candidate.chords[0].id;
  await assert.rejects(generateHarmony(encode(core), request, cap), codeIs("SDK.INVALID_ARGUMENT"));
  core.harmony.chords = [];
  core.song.key = {state:"tonal", tonic:{step:"G", alter:0}, mode:"major"};
  await assert.rejects(generateHarmony(encode(core), request, cap), codeIs("SDK.UNSUPPORTED_FORMAT"));
  delete core.song.key;
  core.timeline.meterChanges[0].numerator = 5;
  await assert.rejects(generateHarmony(encode(core), request, cap), codeIs("SDK.UNSUPPORTED_FORMAT"));
});
