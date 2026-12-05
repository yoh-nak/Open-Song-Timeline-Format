import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import { resolve } from "node:path";
import test from "node:test";
import { pathToFileURL } from "node:url";

const installed = process.env.OSTF_TEST_INSTALLED_NPM;
const { describeCapabilities, generateHarmony, inspectImplementationProfile, materializeHarmonyCandidate,
  materializeOstfpHarmonyCandidate, openProject, packageScore } =
  await (installed ? import(pathToFileURL(resolve(installed, "dist", "index.js")).href) : import("../dist/index.js"));

const root = new URL("../../../", import.meta.url);
const fixture = JSON.parse(await readFile(new URL("sdk/fixtures/harmony-generation.json", root)));
const source = await readFile(new URL(fixture.score, root));
const cap = 65536;
const limits = {maxArchiveBytes: cap, maxExpandedBytes: cap, maxMembers: 8};
const codeIs = code => error => error.diagnostic?.code === code;
const encode = value => Buffer.from(JSON.stringify(value));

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
  core.timeline.meterChanges[0].numerator = 3;
  await assert.rejects(generateHarmony(encode(core), request, cap), codeIs("SDK.UNSUPPORTED_FORMAT"));
});
