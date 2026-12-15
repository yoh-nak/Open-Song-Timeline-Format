import { ByteSequence, SDK_VERSION, type ArtifactIdentity } from "./index.js";
import { SdkError, type Diagnostic } from "./errors.js";
import { equalJson, parseJson, resolvePointer } from "./json.js";
import { inspectPcmWave, signedWavePcmReader } from "./generation_exchange.js";
import { inspectResourceDependencies, type OstfpInspection } from "./package.js";
import { inspectOstfpHostInventory } from "./ostfp-host-inventory.js";
import { musicXmlCoreLimit, musicXmlSourceLimit } from "./musicxml-tempo.js";

type Row = Record<string, unknown>;
const actions = "read preserve write edit render generate convert exchange".split(" ");
const modules = "basic midi notation vocal audio production generative expression portable-dsp reproducibility lite efficient-exchange".split(" ");
const upperBounds = "maxProjectBytes maxAssetBytes maxJsonDepth maxTracks maxNodes maxFrames maxConcurrentJobs maxChunkBytes".split(" ");
const setBounds = new Map([["sampleRatesHz", 768000], ["audioChannels", 256]]);
type Limits = Readonly<Record<string, number | readonly number[]>>;

/** Return a fresh UTF-8 snapshot of this binding's bounded operation offers. */
export function describeCapabilities(): Uint8Array {
  function claim(id: string, module: string, action: string, family: string, versions: string[], feature: string, limitation: string) {
    return {id, module, moduleVersion: "1.0.0", actions: [action], families: [{family, versions}],
      featureIds: [feature], scope: "bounded", limitations: [limitation], dependencyIds: [], basis: "self-declared", evidence: []};
  }
  const measured = [
    claim("core-media-migration", "basic", "convert", "OSTF", ["5.4.0"],
      "org.ostf.sdk.core-media-migration.v1", "Standalone 5.4.0 to 6.0.0 with complete host-supplied resources. Preserves saved URIs. No filesystem operations."),
    {
      ...claim("musicxml-opening-tempo", "notation", "convert", "MusicXML", ["4.0"],
        "org.ostf.sdk.musicxml-opening-tempo.v1",
        `Opening tempo only. Uncompressed UTF-8 score-partwise MusicXML up to ${musicXmlSourceLimit} bytes. Requires an existing standalone Core 6.0.0 base and a mapped opening measure for a printed mark. Returns an unapplied Core candidate.`),
      families: [{ family: "MusicXML", versions: ["4.0"] }, { family: "OSTF", versions: ["6.0.0"] }],
      limits: { maxProjectBytes: musicXmlCoreLimit },
    },
    claim("core-supplied-resource", "basic", "read", "OSTF", ["5.4.0", "6.0.0"],
      "org.ostf.sdk.core-supplied-resource.v1", "Check complete host-supplied bytes for one declared Core resource. No URI fetching or media decoding."),
    claim("core-note-window", "midi", "read", "OSTF", ["6.0.0"],
      "org.ostf.sdk.core-note-window.v1", "Standalone saved Core notes in a source-tick window. Optional track/clip scope. Clip Choices and Visit/live selection excluded."),
    claim("core-visit-note-window", "midi", "read", "OSTF", ["6.0.0"],
      "org.ostf.sdk.core-visit-note-window.v1", "Fixed orderedFinite Score notes on the performance clock with saved Visit Comp selection. Part overrides and Clip Choices excluded."),
    claim("core-lyric-window", "vocal", "read", "OSTF", ["6.0.0"],
      "org.ostf.sdk.core-lyric-window.v1", "Selected track notes and complete authored lyric alignments on the source clock. Clip Choices excluded."),
    claim("core-phoneme-window", "vocal", "read", "OSTF", ["6.0.0"],
      "org.ostf.sdk.core-phoneme-window.v1", "Authored phoneme events in a selected voice and clip on the Core source clock. Clip Choices excluded."),
    claim("core-midi-event-window", "midi", "read", "OSTF", ["6.0.0"],
      "org.ostf.sdk.core-midi-event-window.v1", "Stored MIDI messages in one Core clip on the source clock. No inherited channel state, Visit expansion or Clip Choices."),
    claim("core-source-frame-positions", "audio", "read", "OSTF", ["5.4.0", "6.0.0"],
      "org.ostf.sdk.core-source-frame-positions.v1", "Exact source frame positions and nearest-even sample indices from original step-tempo BPM tokens."),
    claim("core-visit-part-note-window", "midi", "read", "OSTF", ["6.0.0"],
      "org.ostf.sdk.core-visit-part-note-window.v1", "Fixed and silent per-track Visit Parts, resolved defaults and saved Comp selection. Open or unresolved realization and Clip Choices excluded."),
    claim("core-song-metadata-to-lite", "lite", "convert", "OSTF", ["5.4.0"],
      "org.ostf.sdk.core-song-metadata-to-lite.v1", "Core score to Lite 1.0.0. Omit only selected Song subtitle, description or languages; all remaining data must survive strict collapse. Requires source and output URIs."),
    claim("project-song-metadata-to-lite", "lite", "convert", "OSTFP", ["1.4.0"],
      "org.ostf.sdk.project-song-metadata-to-lite.v1", "Score-only OSTFP with Core 5.4.0 to Lite 1.0.0. Requires a matching dispensable wrapper ID and title, explicit Song metadata omissions and artifact URIs. Assets, bindings, companions and project metadata prevent export."),
    claim("lite-note-window", "lite", "read", "OSTF-Lite", ["1.0.0"],
      "org.ostf.sdk.lite-note-window.v1", "Standalone Lite melody notes intersecting a half-open song-tick interval at 960 PPQ. Caller supplies byte and event limits."),
    claim("offline-harmony", "generative", "generate", "OSTF", ["6.0.0"],
      "org.ostf.sdk.offline-harmony.v1", "Four one-bar diatonic Chords from an empty source range in fixed 4/4 and a specified major key. Returns a detached Core candidate."),
    claim("offline-harmony-ending", "generative", "generate", "OSTF", ["6.0.0"],
      "org.ostf.sdk.offline-harmony-ending.v1", "Four-bar diatonic Harmony with an explicit tonic, fifth-degree or plagal ending. The same ending is checked for a caller's Provider."),
    claim("offline-harmony-minor", "generative", "generate", "OSTF", ["6.0.0"],
      "org.ostf.sdk.offline-harmony-minor.v1", "Four-bar diatonic Harmony in a natural-minor key. A dominant ending uses minor degree v."),
    claim("offline-harmony-harmonic-minor", "generative", "generate", "OSTF", ["6.0.0"],
      "org.ostf.sdk.offline-harmony-harmonic-minor.v1", "Four-bar Harmony with a raised seventh in a minor key and a major dominant."),
    claim("offline-harmony-seed", "generative", "generate", "OSTF", ["6.0.0"],
      "org.ostf.sdk.offline-harmony-seed.v1", "An unsigned 32-bit seed selects a repeatable built-in diatonic Harmony recipe for the requested ending."),
    claim("offline-harmony-3-4", "generative", "generate", "OSTF", ["6.0.0"],
      "org.ostf.sdk.offline-harmony-3-4.v1", "Four one-bar Harmony Chords over a fixed 3/4 Source Tick grid."),
    claim("offline-harmony-6-8", "generative", "generate", "OSTF", ["6.0.0"],
      "org.ostf.sdk.offline-harmony-6-8.v1", "Four one-bar Harmony Chords over a fixed 6/8 Source Tick grid."),
    claim("offline-melody", "generative", "generate", "OSTF", ["6.0.0"],
      "org.ostf.sdk.offline-melody.v1", "Four quarter Notes from one structured triad over a complete fixed 4/4 bar in an existing empty melodic Clip."),
    claim("offline-melody-3-4", "generative", "generate", "OSTF", ["6.0.0"],
      "org.ostf.sdk.offline-melody-3-4.v1", "Three quarter Notes from one structured triad over a complete fixed 3/4 bar in an existing empty melodic Clip."),
    claim("offline-melody-6-8", "generative", "generate", "OSTF", ["6.0.0"],
      "org.ostf.sdk.offline-melody-6-8.v1", "Two dotted-quarter Notes from one structured triad over a complete fixed 6/8 bar with even PPQ in an existing empty melodic Clip."),
    claim("offline-bass", "generative", "generate", "OSTF", ["6.0.0"],
      "org.ostf.sdk.offline-bass.v1", "One half Note and two quarter Notes from the written root and fifth over a complete fixed 4/4 bar."),
    claim("offline-bass-3-4", "generative", "generate", "OSTF", ["6.0.0"],
      "org.ostf.sdk.offline-bass-3-4.v1", "One half Note and one quarter Note from the written root and fifth over a complete fixed 3/4 bar."),
    claim("offline-bass-6-8", "generative", "generate", "OSTF", ["6.0.0"],
      "org.ostf.sdk.offline-bass-6-8.v1", "Two dotted-quarter Notes from the written root and fifth over a complete fixed 6/8 bar with even PPQ."),
    claim("offline-rhythm", "generative", "generate", "OSTF", ["6.0.0"],
      "org.ostf.sdk.offline-rhythm.v1", "Eighth-note hits for three explicit Sound Slot IDs in one assigned Drum Kit and empty drum Clip."),
    claim("offline-rhythm-3-4", "generative", "generate", "OSTF", ["6.0.0"],
      "org.ostf.sdk.offline-rhythm-3-4.v1", "Six eighth-note positions for three explicit Drum Kit slots in one fixed 3/4 bar."),
    claim("offline-rhythm-6-8", "generative", "generate", "OSTF", ["6.0.0"],
      "org.ostf.sdk.offline-rhythm-6-8.v1", "Compound six-eighth-note pattern for one bar and three explicit Drum Kit slots."),
    claim("offline-phrase", "generative", "generate", "OSTF", ["6.0.0"],
      "org.ostf.sdk.offline-phrase.v1", "Coordinated Melody, Bass and Rhythm candidates over one shared bar and original Core."),
    claim("offline-phrase-3-4", "generative", "generate", "OSTF", ["6.0.0"],
      "org.ostf.sdk.offline-phrase-3-4.v1", "Coordinated Melody, Bass and Rhythm candidates over one shared fixed 3/4 bar."),
    claim("offline-phrase-6-8", "generative", "generate", "OSTF", ["6.0.0"],
      "org.ostf.sdk.offline-phrase-6-8.v1", "Coordinated Melody, Bass and Rhythm candidates over one shared fixed 6/8 bar with PPQ divisible by four."),
    claim("expression-source", "expression", "read", "OSTF-Musical-Expression", ["1.0.0","1.1.0"],
      "org.ostf.sdk.source-lane.v1", "One inline basic 1.0.0 dimension on the Score clock. Step or linear curves, with a caller-supplied point budget."),
    claim("expression-velocity", "expression", "render", "OSTF-Musical-Expression", ["1.0.0","1.1.0"],
      "org.ostf.sdk.velocity-proposal.v1", "One note-velocity mapping at the effective onset, up to 16 song or Core track lanes of one dimension. The host must check protection and hard constraints. Output is a detached report."),
    claim("serial-dsp", "portable-dsp", "render", "OSTF-Portable-DSP", ["1.0.0","1.1.0"],
      "org.ostf.sdk.serial-gain-delay.v1", "Raw float64le at the graph rate. One main input through static gain and integer delay from reset. No parameters, instruments or device mixing. Input, output and combined delay storage each allow up to 8388608 samples subject to caller budgets."),
    claim("serial-dsp-hard-clip", "portable-dsp", "render", "OSTF-Portable-DSP", ["1.0.0","1.1.0"],
      "org.ostf.sdk.serial-hard-clip.v1", "Serial mono/stereo hard-clip with static drive, ceiling and mix. May be combined with gain and integer delay. Float64le input at graph rate; no parameter streams or tanh."),
    claim("serial-dsp-tanh", "portable-dsp", "render", "OSTF-Portable-DSP", ["1.0.0","1.1.0"],
      "org.ostf.sdk.serial-tanh.v1", "Serial mono/stereo tanh saturation with static drive, ceiling and mix. Float64le PCM, reset state, no automation. Transcendental results use the specified tolerance."),
    claim("serial-dsp-biquad", "portable-dsp", "render", "OSTF-Portable-DSP", ["1.0.0","1.1.0"],
      "org.ostf.sdk.serial-biquad.v1", "Static normalized mono/stereo biquad from zero history in a serial graph. Float64le input at graph rate, ordered arithmetic, no coefficient automation."),
    claim("serial-dsp-inline-fir", "portable-dsp", "render", "OSTF-Portable-DSP", ["1.0.0","1.1.0"],
      "org.ostf.sdk.serial-inline-fir.v1", "Direct mono/stereo convolution from zero history with a shared inline kernel and ascending lag accumulation. Float64le input at graph rate."),
    claim("serial-dsp-resource-fir", "portable-dsp", "render", "OSTF-Portable-DSP", ["1.0.0","1.1.0"],
      "org.ostf.sdk.serial-resource-fir.v1", "Direct mono/stereo convolution with a finite binary64 little-endian kernel bound through the OSTFP Manifest."),
    claim("serial-dsp-pcm16-fir", "portable-dsp", "render", "OSTF-Portable-DSP", ["1.0.0","1.1.0"],
      "org.ostf.sdk.serial-pcm16-fir.v1", "Direct convolution with a PCM16 WAV window in the pinned Production Session, using mono-shared or parallel channels at the graph rate."),
    claim("serial-dsp-pcm24-fir", "portable-dsp", "render", "OSTF-Portable-DSP", ["1.0.0","1.1.0"],
      "org.ostf.sdk.serial-pcm24-fir.v1", "Direct convolution with signed packed PCM24 WAV at the graph rate, including full-width extensible PCM, using mono-shared or parallel channels."),
    claim("serial-dsp-pcm32-fir", "portable-dsp", "render", "OSTF-Portable-DSP", ["1.0.0","1.1.0"],
      "org.ostf.sdk.serial-pcm32-fir.v1", "Direct convolution with signed PCM32 WAV at the graph rate, including full-width extensible PCM, using mono-shared or parallel channels."),
    claim("serial-dsp-float32-fir", "portable-dsp", "render", "OSTF-Portable-DSP", ["1.0.0","1.1.0"],
      "org.ostf.sdk.serial-float32-fir.v1", "Direct convolution with finite IEEE Float32 WAV coefficients in a bound audio window at the graph rate, including the extensible float subtype."),
    claim("serial-dsp-pcm8-fir", "portable-dsp", "render", "OSTF-Portable-DSP", ["1.0.0","1.1.0"],
      "org.ostf.sdk.serial-pcm8-fir.v1", "Direct convolution with unsigned PCM8 WAV recorded at the graph rate, with 128 mapped to zero in a bound mono-shared or parallel window."),
    claim("serial-dsp-zero-lookahead-limiter", "portable-dsp", "render", "OSTF-Portable-DSP", ["1.0.0","1.1.0"],
      "org.ostf.sdk.serial-zero-lookahead-limiter.v1", "Linked sample-peak limiting with zero lookahead and the declared release in frames."),
    claim("serial-dsp-lookahead-limiter", "portable-dsp", "render", "OSTF-Portable-DSP", ["1.0.0","1.1.0"],
      "org.ostf.sdk.serial-lookahead-limiter.v1", "Linked sample-peak limiting with a bounded positive lookahead window, declared release and raw output alignment."),
    claim("serial-dsp-internal-detector-compressor", "portable-dsp", "render", "OSTF-Portable-DSP", ["1.0.0","1.1.0"],
      "org.ostf.sdk.serial-internal-detector-compressor.v1", "Static linked compressor with amplitude-domain smoothing, an internal input detector, adjustable knee and makeup gain."),
    claim("wave-pcm-comparison", "reproducibility", "read", "OSTF-Reproducibility", ["1.0.0"],
      "org.ostf.sdk.wave-pcm-comparison.v1", "Compare signed 16- and 24-bit PCM RIFF/WAVE at the same sampling rate and channel count. Maximum absolute error or RMS over equal-length frame windows."),
    claim("observed-equality", "reproducibility", "write", "OSTF-Reproducibility", ["1.0.0"],
      "org.ostf.sdk.equality-observation.v1", "Fixed OSTFP only. Unconditional preserved-result/bytes-equal or semantic-equivalence/json-value-equal against local bound resources. Emits independent-evaluation records with host-supplied observer and platform."),
  ];
  const profile = {
    profile: "OSTF-Implementation-Profile", profileVersion: "1.0.0", id: "sdk-typescript",
    implementation: { id: "org.ostf.sdk.typescript", name: "OSTF TypeScript SDK", version: SDK_VERSION },
    claims: [{
      id: "standalone-lite-conversion", module: "lite", moduleVersion: "1.0.0", actions: ["convert"],
      families: [{ family: "OSTF-Lite", versions: ["1.0.0"] }, { family: "OSTF", versions: ["5.4.0"] }],
      featureIds: ["lite.expand", "lite.collapse"], scope: "bounded",
      limitations: [
        "Standalone Lite and Core only. Callers supply byte and event limits.",
        "Strict collapse requires a supported Score whose Lite expansion reproduces its logical content.",
      ],
      dependencyIds: [], basis: "self-declared", evidence: [],
    }, ...measured],
    offers: [{ id: "standalone-lite", claimIds: ["standalone-lite-conversion"], dependencyIds: [] },
      ...measured.map(item => ({id: item.id, claimIds: [item.id], dependencyIds: []}))],
    dependencies: [],
  };
  return new TextEncoder().encode(JSON.stringify(profile));
}

function invalid(path: string): never {
  throw new SdkError("SDK.INVALID_STRUCTURE", `Invalid Implementation Profile declaration at ${path}.`,
    path.startsWith("/report/") ? path.slice(7) : undefined);
}

function object(value: unknown, path: string): Row {
  if (!value || typeof value !== "object" || Array.isArray(value)) invalid(path);
  return value as Row;
}

function list(value: unknown, path: string, minimum = 0): unknown[] {
  if (!Array.isArray(value) || value.length < minimum) invalid(path);
  return value;
}

function string(value: unknown, path: string): string {
  if (typeof value !== "string" || !value) invalid(path);
  return value;
}

function id(value: unknown, path: string): string {
  const text = string(value, path);
  if (!/^[A-Za-z0-9][A-Za-z0-9._:-]{0,127}$(?![\s\S])/u.test(text)) invalid(path);
  return text;
}

function oneOf(value: unknown, allowed: readonly string[], path: string): string {
  const text = string(value, path);
  if (!allowed.includes(text)) invalid(path);
  return text;
}

function unique(values: string[], path: string) {
  if (new Set(values).size !== values.length) invalid(path);
  return Object.freeze(values);
}

function references(value: unknown, targets: ReadonlySet<string>, path: string, minimum = 0) {
  const ids = unique(list(value, path, minimum).map(item => id(item, path)), path);
  if (ids.some(item => !targets.has(item))) {
    throw new SdkError("SDK.UNRESOLVED_RESOURCE", `Unresolved Implementation Profile reference at ${path}.`,
      path.startsWith("/report/") ? path.slice(7) : undefined);
  }
  return ids;
}

function exactVersion(value: unknown, path: string) {
  const version = string(value, path);
  if (/^(?:latest|x)$/iu.test(version) || /[\s*^~<>=|,]/u.test(version) || /(?:^|\.)x(?:\.|$)/iu.test(version)) invalid(path);
  return version;
}

function inspectEvidenceReference(value: unknown, path: string) {
  const row = object(value, path);
  const recordId = id(row.recordId, `${path}/recordId`);
  const artifact = object(row.document, `${path}/document`);
  if (typeof artifact.sha256 !== "string" || !/^[0-9a-f]{64}$(?![\s\S])/u.test(artifact.sha256) ||
      typeof artifact.byteLength !== "number" || !Number.isSafeInteger(artifact.byteLength) || artifact.byteLength < 0) invalid(`${path}/document`);
  return Object.freeze({ recordId, recordType: oneOf(row.recordType, ["claim", "observation", "external-report"], `${path}/recordType`),
    document: Object.freeze({ sha256: artifact.sha256, byteLength: artifact.byteLength,
      mediaType: string(artifact.mediaType, `${path}/document/mediaType`),
      ...(artifact.uri === undefined ? {} : { uri: string(artifact.uri, `${path}/document/uri`) }) }) });
}

function inspectLimits(value: unknown, path: string): Limits {
  if (value === undefined) return Object.freeze({});
  const declared: Record<string, number | readonly number[]> = {};
  for (const [key, limit] of Object.entries(object(value, path))) {
    const field = `${path}/${key}`;
    if (upperBounds.includes(key)) {
      if (typeof limit !== "number" || !Number.isSafeInteger(limit) || limit < 1) invalid(field);
      declared[key] = limit;
      continue;
    }
    const maximum = setBounds.get(key);
    if (maximum === undefined) invalid(field);
    const values = list(limit, field, 1).map(item => {
      if (typeof item !== "number" || !Number.isInteger(item) || item < 1 || item > maximum) invalid(field);
      return item;
    });
    if (new Set(values).size !== values.length) invalid(field);
    declared[key] = Object.freeze(values);
  }
  return Object.freeze(declared);
}

function intersectLimits(limits: readonly Limits[], spend: (count: number) => void) {
  const effective: Record<string, number | readonly number[]> = {};
  for (const declaration of limits) {
    spend(1);
    for (const [key, limit] of Object.entries(declaration)) {
      const prior = effective[key];
      if (typeof limit === "number") {
        spend(1);
        effective[key] = typeof prior === "number" ? Math.min(prior, limit) : limit;
      } else {
        spend(limit.length + (Array.isArray(prior) ? prior.length : 0));
        if (typeof prior !== "object") {
          effective[key] = Object.freeze([...limit].sort((a, b) => a - b));
        } else {
          const allowed = new Set(limit);
          effective[key] = Object.freeze(prior.filter(item => allowed.has(item)));
        }
      }
    }
  }
  return Object.freeze({ effectiveLimits: Object.freeze(effective),
    emptyLimitIntersections: Object.freeze(Object.keys(effective).filter(key => {
      const value = effective[key];
      return Array.isArray(value) && value.length === 0;
    }).sort()) });
}

/** Inspect declaration references and retain the exact bytes without resolving evidence artifacts. */
export function inspectImplementationProfile(source: Uint8Array, maxByteLength: number) {
  const original = ByteSequence.capture(source, maxByteLength);
  const profile = object(parseJson(original.copyBytes(), "round-trip"), "/");
  if (profile.profile !== "OSTF-Implementation-Profile" || profile.profileVersion !== "1.0.0") {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Expected an OSTF Implementation Profile 1.0.0 document.");
  }
  const profileId = id(profile.id, "/id");
  const implementation = object(profile.implementation, "/implementation");
  const implementationId = id(implementation.id, "/implementation/id");
  string(implementation.name, "/implementation/name");
  const implementationVersion = string(implementation.version, "/implementation/version");
  const dependencies = list(profile.dependencies, "/dependencies").map((value, i) => {
    const path = `/dependencies/${i}`, row = object(value, path);
    return Object.freeze({ id: id(row.id, path), identifier: string(row.identifier, `${path}/identifier`),
      kind: oneOf(row.kind, ["engine", "model", "plugin", "resource", "environment", "permission"], `${path}/kind`),
      availability: oneOf(row.availability, ["available", "unavailable", "unknown"], path) });
  });
  const dependencyIds = new Set(unique(dependencies.map(row => row.id), "/dependencies"));
  const dependenciesById = new Map(dependencies.map(row => [row.id, row]));
  const claims = list(profile.claims, "/claims", 1).map((value, i) => {
    const path = `/claims/${i}`, row = object(value, path);
    if (row.moduleVersion !== "1.0.0") invalid(`${path}/moduleVersion`);
    const scope = oneOf(row.scope, ["complete", "bounded"], `${path}/scope`);
    const limitations = Object.freeze(list(row.limitations, `${path}/limitations`, scope === "bounded" ? 1 : 0)
      .map(item => string(item, `${path}/limitations`)));
    const basis = oneOf(row.basis, ["self-declared", "authored-fixture", "reported-observation"], `${path}/basis`);
    const evidence = Object.freeze(list(row.evidence, `${path}/evidence`).map((item, j) => inspectEvidenceReference(item, `${path}/evidence/${j}`)));
    if (basis === "reported-observation" && !evidence.some(reference => reference.recordType !== "claim")) invalid(`${path}/evidence`);
    const families = list(row.families, `${path}/families`, 1).map(item => {
      const family = object(item, `${path}/families`);
      return Object.freeze({ family: string(family.family, `${path}/families/family`),
        versions: unique(list(family.versions, `${path}/families/versions`, 1)
          .map(version => exactVersion(version, `${path}/families/versions`)), `${path}/families/versions`) });
    });
    const featurePath = `${path}/featureIds`;
    const featureIds = row.featureIds === undefined ? [] : list(row.featureIds, featurePath);
    return Object.freeze({ id: id(row.id, path), module: oneOf(row.module, modules, `${path}/module`),
      moduleVersion: row.moduleVersion, featureIds: unique(featureIds.map(item => string(item, featurePath)), featurePath),
      basis, scope, limitations,
      actions: unique(list(row.actions, `${path}/actions`, 1).map(action => oneOf(action, actions, `${path}/actions`)), `${path}/actions`),
      families: Object.freeze(families), dependencyIds: references(row.dependencyIds, dependencyIds, `${path}/dependencyIds`),
      evidence, evidenceRecordTypes: Object.freeze(evidence.map(reference => reference.recordType)),
      limits: inspectLimits(row.limits, `${path}/limits`) });
  });
  unique(claims.map(row => row.id), "/claims");
  const claimsById = new Map(claims.map(row => [row.id, row]));
  const claimIds = new Set(claimsById.keys());
  let limitChecks = 0;
  const spend = (count: number) => {
    limitChecks += count;
    if (limitChecks > 1000000) throw new SdkError("SDK.RESOURCE_LIMIT", "Implementation Profile offer analysis budget exceeded.");
  };
  const offers = list(profile.offers, "/offers", 1).map((value, i) => {
    const path = `/offers/${i}`, row = object(value, path);
    const selected = references(row.claimIds, claimIds, `${path}/claimIds`, 1);
    const selectedClaims = selected.map(key => claimsById.get(key)!);
    const limits = inspectLimits(row.limits, `${path}/limits`);
    const directDependencies = references(row.dependencyIds, dependencyIds, `${path}/dependencyIds`);
    spend(directDependencies.length);
    const required = new Set(directDependencies);
    for (const claim of selectedClaims) {
      spend(1 + claim.dependencyIds.length);
      for (const dependency of claim.dependencyIds) required.add(dependency);
    }
    return Object.freeze({ id: id(row.id, path), claimIds: selected, limits,
      dependencyIds: directDependencies,
      requiredDependencies: Object.freeze([...required].map(key => dependenciesById.get(key)!)),
      ...intersectLimits([...selectedClaims.map(claim => claim.limits), limits], spend) });
  });
  unique(offers.map(row => row.id), "/offers");
  return Object.freeze({ scope: "implementation-profile-declarations" as const, original, profileId, implementationId,
    implementationVersion, claims: Object.freeze(claims), offers: Object.freeze(offers), dependencies: Object.freeze(dependencies) });
}

/** Verify a supplied evidence artifact and resolve only supported native report record types. */
export async function inspectImplementationProfileEvidence(source: Uint8Array, maxProfileBytes: number,
  claimId: string, evidenceIndex: number, reportSource: Uint8Array, maxReportBytes: number) {
  if (!Number.isSafeInteger(evidenceIndex) || evidenceIndex < 0) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a nonnegative evidence index.");
  }
  const profile = inspectImplementationProfile(source, maxProfileBytes);
  const claim = profile.claims.find(row => row.id === claimId);
  const reference = claim?.evidence[evidenceIndex];
  if (!reference) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "The selected Implementation Profile evidence reference does not exist.");
  const report = ByteSequence.capture(reportSource, maxReportBytes);
  const reportIdentity = await report.identify();
  if (reportIdentity.sha256 !== reference.document.sha256 || reportIdentity.byteLength !== reference.document.byteLength) {
    throw new SdkError("SDK.STALE_ARTIFACT", "Supplied evidence report does not match its declared byte identity.");
  }
  const result = { original: profile.original, report, reportIdentity, reference };
  if (reference.recordType === "external-report") return Object.freeze({ ...result, status: "artifact-only" as const });
  const value = object(parseJson(report.copyBytes(), "round-trip"), "/report");
  if (value.profile !== "OSTF-Reproducibility" || value.profileVersion !== "1.0.0") {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Expected a Reproducibility 1.0.0 report.");
  }
  const findRecord = (registry: unknown, recordId: string, path: string) => {
    const records = list(registry === undefined ? [] : registry, path).map(row => object(row, path));
    unique(records.map(row => id(row.id, path)), path);
    const record = records.find(row => row.id === recordId);
    if (!record) throw new SdkError("SDK.UNRESOLVED_RESOURCE", `Referenced record is missing at ${path}.`);
    return record;
  };
  if (reference.recordType === "claim") {
    const declared = findRecord(value.claims, reference.recordId, "/report/claims");
    const assertion = oneOf(declared.assertion, ["supported", "unsupported", "unknown"], "/report/claims/assertion");
    const basis = oneOf(declared.basis, ["provider-declaration", "author-declaration", "authored-fixture"], "/report/claims/basis");
    return Object.freeze({ ...result, status: "claim-reference" as const, assertion, basis });
  }
  const observation = findRecord(value.observations, reference.recordId, "/report/observations");
  const linkedClaimId = id(observation.claimId, "/report/observations/claimId");
  findRecord(value.claims, linkedClaimId, "/report/claims");
  const basis = oneOf(observation.basis, ["execution", "independent-evaluation", "human-decision", "authored-fixture"], "/report/observations/basis");
  const observedStatus = oneOf(observation.status, ["met", "unmet", "unknown", "not-run"], "/report/observations/status");
  if (basis === "authored-fixture" && (observedStatus !== "not-run" ||
      ["observedAt", "measurements", "evidenceResourceIds"].some(key => Object.hasOwn(observation, key)))) {
    invalid("/report/observations");
  }
  return Object.freeze({ ...result, status: "observation-reference" as const, basis, observedStatus, linkedClaimId });
}

/** Verify direct artifact bindings of an observation reported as met or unmet. */
export async function verifyImplementationObservationBindings(source: Uint8Array, maxProfileBytes: number,
  claimId: string, evidenceIndex: number, reportSource: Uint8Array, maxReportBytes: number,
  suppliedResources: ReadonlyMap<string, Uint8Array>, maxResourceBytes: number, maxTotalResourceBytes: number,
  includeDependencies = false,
  includeProcessResources = false,
  includeObservationEnvironmentResources = false,
) {
  if ([maxResourceBytes, maxTotalResourceBytes].some(value => !Number.isSafeInteger(value) || value < 0)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected nonnegative resource byte limits.");
  }
  const { ids, byId, result } = await selectObservationResources(source, maxProfileBytes, claimId, evidenceIndex,
    reportSource, maxReportBytes, includeDependencies, includeProcessResources, includeObservationEnvironmentResources);
  let remaining = maxTotalResourceBytes;
  const retained = [];
  for (const resourceId of ids) {
    const descriptor = byId.get(resourceId)!;
    const input = suppliedResources.get(resourceId);
    if (input === undefined) {
      throw new SdkError("SDK.UNRESOLVED_RESOURCE", `Bytes are unavailable for report resource ${resourceId}.`);
    }
    if (typeof descriptor.sha256 !== "string" || !/^[0-9a-f]{64}$(?![\s\S])/u.test(descriptor.sha256) ||
        typeof descriptor.byteLength !== "number" || !Number.isSafeInteger(descriptor.byteLength) || descriptor.byteLength < 0) {
      invalid("/report/resources");
    }
    const bytes = ByteSequence.capture(input, Math.min(remaining, maxResourceBytes));
    remaining -= bytes.byteLength;
    retained.push({ resourceId, bytes, sha256: descriptor.sha256, byteLength: descriptor.byteLength });
  }
  const bindings = [];
  for (const { resourceId, bytes, sha256, byteLength } of retained) {
    const identity = await bytes.identify();
    if (identity.sha256 !== sha256 || identity.byteLength !== byteLength) {
      throw new SdkError("SDK.STALE_ARTIFACT", `Supplied bytes differ from report resource ${resourceId}.`);
    }
    const dependencies = includeDependencies
      ? Object.freeze([...(byId.get(resourceId)!.dependencies as string[] | undefined ?? [])]) : undefined;
    bindings.push(Object.freeze({ resourceId, original: bytes, identity, ...(dependencies && { dependencies }) }));
  }
  return Object.freeze({ ...result, bindings: Object.freeze(bindings) });
}

/** Inspect only the selected observation's Manifest resource bindings. */
export async function inspectPackagedObservationAvailability(source: Uint8Array, maxProfileBytes: number, claimId: string,
  evidenceIndex: number, project: OstfpInspection, memberPath: string, maxReportBytes: number,
  evidence: ObservationEvidenceOptions = {},
) {
  if (project.opaqueDocumentPaths.includes(memberPath)) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Expected a native Reproducibility companion.");
  }
  const member = project.readMember(memberPath);
  const { ids, result, criterionKind } = await selectObservationResources(source, maxProfileBytes, claimId, evidenceIndex,
    member.copyRange(0, member.byteLength, maxReportBytes), maxReportBytes, evidence.includeDependencies ?? true,
    evidence.includeProcessResources ?? false, evidence.includeObservationEnvironmentResources ?? false);
  const resources = [...ids].map(resourceId => {
    try {
      project.resolveResource(memberPath, "reproducibilityResource", resourceId);
      return Object.freeze({ resourceId, status: "bound" as const });
    } catch (error) {
      if (!(error instanceof SdkError) || error.diagnostic.code !== "SDK.UNRESOLVED_RESOURCE") throw error;
      return Object.freeze({ resourceId, status: "unbound" as const });
    }
  });
  return Object.freeze({ ...result, scope: "packaged-observation-availability" as const, memberPath, criterionKind,
    resources: Object.freeze(resources) });
}

async function selectObservationResources(source: Uint8Array, maxProfileBytes: number, claimId: string, evidenceIndex: number,
  reportSource: Uint8Array, maxReportBytes: number, includeDependencies: boolean,
  includeProcessResources: boolean, includeObservationEnvironmentResources: boolean) {
  if ([includeDependencies, includeProcessResources, includeObservationEnvironmentResources].some(value => typeof value !== "boolean")) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected boolean resource verification options.");
  }
  const inspected = await inspectImplementationProfileEvidence(source, maxProfileBytes, claimId, evidenceIndex, reportSource, maxReportBytes);
  if (inspected.status !== "observation-reference" || (inspected.observedStatus !== "met" && inspected.observedStatus !== "unmet")) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Binding verification requires an observation reported as met or unmet.");
  }
  const value = object(parseJson(inspected.report.copyBytes(), "round-trip"), "/report");
  const observation = (value.observations as Row[]).find(row => row.id === inspected.reference.recordId)!;
  const claim = (value.claims as Row[]).find(row => row.id === inspected.linkedClaimId)!;
  string(observation.observedAt, "/report/observations/observedAt");
  string(observation.observer, "/report/observations/observer");
  let observationEnvironment: Row | undefined;
  if (inspected.basis !== "human-decision" || observation.environmentId !== undefined) {
    const environmentId = id(observation.environmentId, "/report/observations/environmentId");
    const environments = list(value.environments, "/report/environments").map(row => object(row, "/report/environments"));
    unique(environments.map(row => id(row.id, "/report/environments")), "/report/environments");
    observationEnvironment = environments.find(row => row.id === environmentId);
    if (!observationEnvironment) {
      throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Observation environment is absent from the report.");
    }
  }
  const subjectId = id(object(claim.subject, "/report/claims/subject").resourceId, "/report/claims/subject/resourceId");
  const referenceId = claim.reference === undefined ? undefined
    : id(object(claim.reference, "/report/claims/reference").resourceId, "/report/claims/reference/resourceId");
  const requiredIds = unique(list(claim.requiredResourceIds, "/report/claims/requiredResourceIds")
    .map(entry => id(entry, "/report/claims/requiredResourceIds")), "/report/claims/requiredResourceIds");
  const evidenceIds = unique(list(observation.evidenceResourceIds, "/report/observations/evidenceResourceIds", 1)
    .map(entry => id(entry, "/report/observations/evidenceResourceIds")), "/report/observations/evidenceResourceIds");
  const resources = list(value.resources, "/report/resources").map(row => object(row, "/report/resources"));
  const resourceKeys = unique(resources.map(row => id(row.id, "/report/resources")), "/report/resources");
  const byId = new Map(resourceKeys.map((key, i) => [key, resources[i]!]));
  const provenance = inspectProcessReferences(value, claim, observation, new Set(byId.keys()));
  const ids = new Set([subjectId, ...(referenceId === undefined ? [] : [referenceId]), ...requiredIds, ...evidenceIds]);
  const criterion = object(claim.criterion, "/report/claims/criterion");
  const criterionPath = "/report/claims/criterion";
  let externalCriterion;
  if (criterion.kind === "identified-method") {
    const resourceId = id(criterion.methodResourceId, `${criterionPath}/methodResourceId`);
    const resultUnit = string(criterion.resultUnit, `${criterionPath}/resultUnit`);
    const comparison = oneOf(criterion.comparison, ["less-or-equal", "greater-or-equal", "equal"], `${criterionPath}/comparison`);
    if (typeof criterion.threshold !== "number" || !Number.isFinite(criterion.threshold)) invalid(criterionPath);
    externalCriterion = Object.freeze({ kind: "identified-method" as const, resourceId, resultUnit,
      comparison, threshold: criterion.threshold });
  } else if (criterion.kind === "human-protocol") {
    if (inspected.basis !== "human-decision") invalid("/report/observations/basis");
    const resourceId = id(criterion.protocolResourceId, `${criterionPath}/protocolResourceId`);
    const question = string(criterion.question, `${criterionPath}/question`);
    externalCriterion = Object.freeze({ kind: "human-protocol" as const, resourceId, question });
  }
  if (externalCriterion) ids.add(externalCriterion.resourceId);
  const processResourceIds = includeProcessResources
    ? Object.freeze([...new Set(provenance?.flatMap(row => row.resourceIds) ?? [])]) : undefined;
  for (const resourceId of processResourceIds ?? []) ids.add(resourceId);
  const observationEnvironmentResourceIds = includeObservationEnvironmentResources
    ? Object.freeze(observationEnvironment ? environmentArtifactIds(observationEnvironment, new Set(byId.keys())) : [])
    : undefined;
  for (const resourceId of observationEnvironmentResourceIds ?? []) ids.add(resourceId);
  const directResourceIds = includeDependencies ? Object.freeze([...ids]) : undefined;
  if (includeDependencies) {
    const reachable = new Map<string, Row>();
    for (const resourceId of ids) {
      const resource = byId.get(resourceId);
      if (!resource) throw new SdkError("SDK.UNRESOLVED_RESOURCE", `Report resource ${resourceId} is absent.`);
      reachable.set(resourceId, resource);
      if (resource.dependencies === undefined) continue;
      const path = "/report/resources/dependencies";
      for (const dependency of list(resource.dependencies, path)) ids.add(id(dependency, path));
    }
    inspectResourceDependencies(reachable, "SDK.INVALID_STRUCTURE");
  }
  const reportedMethodMeasurement = externalCriterion?.kind === "identified-method"
    ? inspectReportedMethodMeasurement(observation, externalCriterion.resultUnit, externalCriterion.comparison,
      externalCriterion.threshold, inspected.observedStatus)
    : undefined;
  for (const resourceId of ids) {
    if (!byId.has(resourceId)) throw new SdkError("SDK.UNRESOLVED_RESOURCE", `Report resource ${resourceId} is absent.`);
  }
  const result = { ...inspected, scope: includeDependencies
    ? "implementation-observation-transitive-bindings" as const : "implementation-observation-direct-bindings" as const,
    subjectId, referenceId, evidenceIds,
    ...(externalCriterion && { externalCriterion }), ...(reportedMethodMeasurement && { reportedMethodMeasurement }),
    ...(directResourceIds && { directResourceIds }), ...(provenance && { provenance }),
    ...(processResourceIds && { processResourceIds }), ...(observationEnvironmentResourceIds && { observationEnvironmentResourceIds }) };
  return { ids, byId, result, criterionKind: criterion.kind };
}

function environmentArtifactIds(environment: Row, registered: ReadonlySet<string>, path = "/report/environments") {
  const optional = (value: unknown) => value === undefined ? [] : value;
  const ids = new Set(references(optional(environment.configurationResourceIds), registered, `${path}/configurationResourceIds`));
  for (const [field, artifactFields] of [["software", ["artifactResourceId"]],
    ["randomStreams", ["seedResourceId", "initialStateResourceId"]]] as const) {
    const rowPath = `${path}/${field}`;
    const rows = list(field === "software" ? environment[field] : optional(environment[field]), rowPath, field === "software" ? 1 : 0)
      .map(row => object(row, rowPath));
    unique(rows.map(row => id(row.id, rowPath)), rowPath);
    for (const [i, row] of rows.entries()) {
      const pointer = `${rowPath}/${i}`;
      if (field === "software") {
        for (const key of references(optional(row.configurationResourceIds), registered, `${pointer}/configurationResourceIds`)) ids.add(key);
      }
      for (const field of artifactFields) {
        if (row[field] !== undefined) ids.add(references([row[field]], registered, `${pointer}/${field}`)[0]!);
      }
    }
  }
  return [...ids];
}

function inspectDependencyList(value: unknown, targets: ReadonlySet<string>, path: string,
  check: <T>(operation: () => T) => T | undefined) {
  const entries = check(() => list(value === undefined ? [] : value, path));
  const resolved = new Set<string>();
  for (const [i, entry] of (entries ?? []).entries()) {
    const pointer = `${path}/${i}`;
    const target = check(() => {
      const key = references([entry], targets, pointer)[0]!;
      if (resolved.has(key)) invalid(pointer);
      return key;
    });
    if (target !== undefined) resolved.add(target);
  }
  return { dependencies: [...resolved], complete: entries !== undefined && entries.length === resolved.size };
}

/** Validate document-local declarations without selecting or executing an observation. */
export function validateReproducibilityGraph(source: Uint8Array, maxBytes: number, maxFindings?: number) {
  if (maxFindings !== undefined && (!Number.isSafeInteger(maxFindings) || maxFindings < 1)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a positive finding limit.");
  }
  const findings: (Diagnostic & { pointer: string })[] = [];
  let truncated = false;
  function reportFinding(error: SdkError): boolean {
    if (maxFindings === undefined || error.diagnostic.code === "SDK.INVALID_ARGUMENT") throw error;
    if (findings.length === maxFindings) truncated = true;
    else findings.push(Object.freeze({ ...error.diagnostic, pointer: error.pointer ?? "" }));
    return !truncated;
  }
  function check<T>(operation: () => T): T | undefined {
    if (truncated) return undefined;
    try {
      return operation();
    } catch (error) {
      if (!(error instanceof SdkError)) throw error;
      reportFinding(error);
      return undefined;
    }
  }
  const original = ByteSequence.capture(source, maxBytes);
  const report = object(parseJson(original.copyBytes(), "round-trip"), "/report");
  if (report.profile !== "OSTF-Reproducibility" || (report.profileVersion !== "1.0.0" && report.profileVersion !== "1.1.0")) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Expected Reproducibility 1.0.0 or 1.1.0.");
  }
  if (report.profileVersion === "1.1.0" && object(report.score, "/report/score").formatVersion !== "6.0.0") {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Reproducibility 1.1.0 requires a Score 6.0.0 pin.");
  }
  const registry = (field: string) => {
    const path = `/report/${field}`;
    const source = report[field] === undefined && field !== "resources" ? [] : report[field];
    const rows = list(source, path).map(row => object(row, path));
    return new Map(unique(rows.map(row => id(row.id, path)), path).map((key, i) => [key, rows[i]!]));
  };
  const resources = registry("resources");
  const resourceIds = new Set(resources.keys());
  const resourceGraph = new Map<string, Row>();
  const resourcePositions = new Map<string, number>();
  for (const [i, [key, row]] of [...resources].entries()) {
    const { dependencies } = inspectDependencyList(row.dependencies, resourceIds, `/report/resources/${i}/dependencies`, check);
    resourceGraph.set(key, { dependencies });
    resourcePositions.set(key, i);
  }
  check(() => inspectResourceDependencies(resourceGraph, "SDK.INVALID_STRUCTURE", "resource", reportFinding,
    key => `/resources/${resourcePositions.get(key)}/dependencies`));
  const environments = registry("environments");
  for (const [i, environment] of [...environments.values()].entries()) {
    check(() => environmentArtifactIds(environment, resourceIds, `/report/environments/${i}`));
  }
  const processes = registry("processes");
  const provenance = check(() => inspectProcessReferences(report, { processIds: [...processes.keys()] }, {}, resourceIds, check, reportFinding));
  const claims = registry("claims");
  const observations = registry("observations");
  const processIds = new Set(processes.keys());
  const claimIds = new Set(claims.keys());
  const environmentIds = new Set(environments.keys());
  for (const [i, claim] of [...claims.values()].entries()) {
    const path = `/report/claims/${i}`;
    check(() => references([object(claim.subject, `${path}/subject`).resourceId], resourceIds, `${path}/subject/resourceId`));
    if (claim.reference !== undefined) {
      check(() => references([object(claim.reference, `${path}/reference`).resourceId], resourceIds, `${path}/reference/resourceId`));
    }
    check(() => references(claim.requiredResourceIds, resourceIds, `${path}/requiredResourceIds`));
    const criterion = check(() => object(claim.criterion, `${path}/criterion`));
    if (criterion?.kind === "identified-method") {
      check(() => references([criterion.methodResourceId], resourceIds, `${path}/criterion/methodResourceId`));
    } else if (criterion?.kind === "human-protocol") {
      check(() => references([criterion.protocolResourceId], resourceIds, `${path}/criterion/protocolResourceId`));
    }
    if (claim.processIds !== undefined) check(() => references(claim.processIds, processIds, `${path}/processIds`));
  }
  for (const [i, observation] of [...observations.values()].entries()) {
    const path = `/report/observations/${i}`;
    check(() => references([observation.claimId], claimIds, `${path}/claimId`));
    if (observation.processId !== undefined) check(() => references([observation.processId], processIds, `${path}/processId`));
    if (observation.environmentId !== undefined) check(() => references([observation.environmentId], environmentIds, `${path}/environmentId`));
    if (observation.evidenceResourceIds !== undefined) {
      check(() => references(observation.evidenceResourceIds, resourceIds, `${path}/evidenceResourceIds`, 1));
    }
  }
  return Object.freeze({ original, provenance, resourceCount: resources.size, environmentCount: environments.size,
    claimCount: claims.size, observationCount: observations.size, findings: Object.freeze(findings), truncated });
}

function inspectProcessReferences(report: Row, claim: Row, observation: Row, resourceIds: ReadonlySet<string>,
  check: <T>(operation: () => T) => T | undefined = operation => operation(),
  reportCycle?: (error: SdkError) => boolean) {
  if (claim.processIds === undefined && observation.processId === undefined) return undefined;
  const index = (source: unknown, path: string) => {
    const rows = list(source, path).map(row => object(row, path));
    return new Map(unique(rows.map(row => id(row.id, path)), path).map((key, i) => [key, rows[i]!]));
  };
  const optional = (value: unknown) => value === undefined ? [] : value;
  const processes = index(optional(report.processes), "/report/processes");
  const environments = index(optional(report.environments), "/report/environments");
  const registered = new Set(processes.keys());
  const processIndices = new Map([...processes.keys()].map((key, i) => [key, i]));
  const processIds = new Set(references(optional(claim.processIds), registered, "/report/claims/processIds"));
  if (observation.processId !== undefined) processIds.add(id(observation.processId, "/report/observations/processId"));
  const graph = new Map<string, Row>();
  const checked = [];
  for (const processId of processIds) {
    const path = `/report/processes/${processIndices.get(processId)}`;
    const process = processes.get(processId);
    if (!process) throw new SdkError("SDK.UNRESOLVED_RESOURCE", `Report Process ${processId} is absent.`);
    const { dependencies, complete } = inspectDependencyList(process.dependsOnProcessIds, registered, `${path}/dependsOnProcessIds`, check);
    for (const dependency of dependencies) processIds.add(dependency);
    graph.set(processId, { dependencies });
    const row = check(() => {
      const environmentId = id(process.environmentId, `${path}/environmentId`);
      const environment = environments.get(environmentId);
      if (!environment) throw new SdkError("SDK.UNRESOLVED_RESOURCE", `Process environment ${environmentId} is absent.`,
        `${path.slice(7)}/environmentId`);
      const software = index(environment.software, "/report/environments/software");
      const streams = index(optional(environment.randomStreams), "/report/environments/randomStreams");
      const softwareId = references([process.softwareId], new Set(software.keys()), `${path}/softwareId`)[0]!;
      const streamIds = references(optional(process.randomStreamIds), new Set(streams.keys()), `${path}/randomStreamIds`);
      const bindings = new Set<string>();
      for (const field of ["inputResourceIds", "outputResourceIds", "stateBeforeResourceIds", "stateAfterResourceIds"]) {
        const required = field === "inputResourceIds" || field === "outputResourceIds";
        for (const key of references(!required && process[field] === undefined ? [] : process[field], resourceIds, `${path}/${field}`)) {
          bindings.add(key);
        }
      }
      if (process.parameterResourceId !== undefined) {
        bindings.add(references([process.parameterResourceId], resourceIds, `${path}/parameterResourceId`)[0]!);
      }
      const implementation = software.get(softwareId)!;
      for (const row of [environment, implementation]) {
        for (const key of references(optional(row.configurationResourceIds), resourceIds, "/report/environments/configurationResourceIds")) {
          bindings.add(key);
        }
      }
      if (implementation.artifactResourceId !== undefined) {
        bindings.add(references([implementation.artifactResourceId], resourceIds, "/report/environments/software/artifactResourceId")[0]!);
      }
      for (const streamId of streamIds) {
        const stream = streams.get(streamId)!;
        for (const field of ["seedResourceId", "initialStateResourceId"]) {
          if (stream[field] !== undefined) {
            bindings.add(references([stream[field]], resourceIds, `/report/environments/randomStreams/${field}`)[0]!);
          }
        }
      }
      return Object.freeze({ processId, environmentId, softwareId, streamIds, dependencies, resourceIds: Object.freeze([...bindings]) });
    });
    if (row && complete) checked.push(row);
  }
  check(() => inspectResourceDependencies(graph, "SDK.INVALID_STRUCTURE", "Process", reportCycle));
  return Object.freeze(checked);
}

function inspectReportedMethodMeasurement(observation: Row, unit: string, comparison: string, threshold: number, status: string) {
  const measurements = observation.measurements;
  if (measurements === undefined) return Object.freeze({ status: "missing" as const });
  if (!Array.isArray(measurements) || !measurements.length ||
      measurements.some(row => !row || typeof row !== "object" || typeof row.metric !== "string")) {
    return Object.freeze({ status: "invalid" as const });
  }
  const matches = measurements.filter(row => row.metric === "identified-method");
  if (!matches.length) return Object.freeze({ status: "missing" as const });
  if (matches.length > 1) return Object.freeze({ status: "ambiguous" as const });
  const measurement = matches[0];
  if (measurement.unit !== unit || !Number.isFinite(measurement.value)) return Object.freeze({ status: "invalid" as const });
  const value = measurement.value;
  const meets = comparison === "equal" ? value === threshold
    : comparison === "less-or-equal" ? value <= threshold : value >= threshold;
  return Object.freeze({ status: (meets ? "met" : "unmet") === status ? "match" as const : "mismatch" as const, reportedValue: value });
}

function selectEqualityOperand(bytes: ByteSequence, selector: unknown, criterion: "bytes-equal" | "json-value-equal") {
  const path = "/report/claims/selector";
  if (criterion === "bytes-equal") {
    if (selector === undefined) return bytes.copyBytes();
    const choice = object(selector, path);
    if (choice.kind !== "byte-range") throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Byte equality requires whole bytes or a byte range.");
    const range = object(choice.range, path);
    if (typeof range.offset !== "number" || !Number.isSafeInteger(range.offset) || range.offset < 0 ||
        typeof range.length !== "number" || !Number.isSafeInteger(range.length) || range.length < 1) invalid(path);
    if (range.length > bytes.byteLength - range.offset) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Byte range exceeds the bound resource.");
    return bytes.copyRange(range.offset, range.length, bytes.byteLength);
  }
  const value = parseJson(bytes.copyBytes(), "round-trip");
  const pending = [value];
  while (pending.length) {
    const item = pending.pop();
    if (typeof item === "string" && /[\uD800-\uDFFF]/u.test(item)) {
      throw new SdkError("SDK.INVALID_JSON", "JSON equality requires Unicode scalar strings.");
    }
    if (item && typeof item === "object") {
      for (const [key, member] of Object.entries(item)) pending.push(key, member);
    }
  }
  if (selector === undefined) return value;
  const choice = object(selector, path);
  const pointer = choice.kind === "json-pointer" ? choice.pointer : choice.collectionPointer;
  if (choice.kind !== "json-pointer" && choice.kind !== "local-id") {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "JSON equality requires a whole value, JSON Pointer or local ID.");
  }
  if (typeof pointer !== "string" || (pointer !== "" && !pointer.startsWith("/")) || /~(?:[^01]|$)/u.test(pointer)) invalid(path);
  const selected = resolvePointer(value, pointer);
  if (choice.kind === "json-pointer") {
    if (selected === undefined) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "JSON Pointer target is absent.");
    return selected;
  }
  const recordId = id(choice.id, path);
  const matches = Array.isArray(selected) ? selected.filter(row => row && typeof row === "object" && !Array.isArray(row) && row.id === recordId) : [];
  if (matches.length !== 1) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Local ID must select exactly one JSON record.");
  return matches[0];
}

function inspectMeasurement(observation: Row, criterion: string, computedValue: boolean | number,
  domain?: { frames: number; channels: number }) {
  if (observation.measurements === undefined) return Object.freeze({ status: "missing" as const });
  if (!Array.isArray(observation.measurements) || observation.measurements.length === 0 ||
      observation.measurements.some(row => !row || typeof row !== "object" || Array.isArray(row) || typeof row.metric !== "string")) {
    return Object.freeze({ status: "invalid" as const });
  }
  const matching = observation.measurements.filter(row => row.metric === criterion);
  if (matching.length === 0) return Object.freeze({ status: "missing" as const });
  if (matching.length > 1) return Object.freeze({ status: "ambiguous" as const });
  const measurement = matching[0];
  if (domain
    ? measurement.unit !== "normalized-linear-amplitude" || !Number.isFinite(measurement.value) || measurement.value < 0 ||
      !Number.isSafeInteger(measurement.comparedFrames) || measurement.comparedFrames < 1 ||
      ![1, 2].includes(measurement.comparedChannels)
    : measurement.unit !== "boolean" || typeof measurement.value !== "boolean") {
    return Object.freeze({ status: "invalid" as const });
  }
  const domainMatches = !domain || (measurement.comparedFrames === domain.frames && measurement.comparedChannels === domain.channels);
  return Object.freeze({ status: domainMatches && measurement.value === computedValue ? "match" as const : "mismatch" as const,
    reportedValue: measurement.value, ...(domain && { reportedFrames: measurement.comparedFrames, reportedChannels: measurement.comparedChannels }) });
}

/** Recompute a native equality criterion over verified direct resource bindings. */
export interface ObservationEvidenceOptions {
  readonly includeDependencies?: boolean;
  readonly includeProcessResources?: boolean;
  readonly includeObservationEnvironmentResources?: boolean;
}

export interface PackagedObservationEvidenceOptions extends ObservationEvidenceOptions {
  readonly externalResources?: ReadonlyMap<string, Uint8Array>;
}

/** Recompute a native comparison using package bindings and explicitly supplied external evidence. */
export async function recomputePackagedObservation(source: Uint8Array, maxProfileBytes: number, claimId: string,
  evidenceIndex: number, project: OstfpInspection, memberPath: string, maxReportBytes: number,
  maxResourceBytes: number, maxTotalResourceBytes: number, maxComparedFrames?: number,
  evidence: PackagedObservationEvidenceOptions = {},
) {
  if ([maxResourceBytes, maxTotalResourceBytes].some(limit => !Number.isSafeInteger(limit) || limit < 0)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected nonnegative resource byte limits.");
  }
  const options = { ...evidence, includeDependencies: evidence.includeDependencies ?? true };
  const selected = await inspectPackagedObservationAvailability(source, maxProfileBytes, claimId, evidenceIndex,
    project, memberPath, maxReportBytes, options);
  const equality = selected.criterionKind === "bytes-equal" || selected.criterionKind === "json-value-equal";
  const pcm = selected.criterionKind === "pcm-max-absolute-error" || selected.criterionKind === "pcm-root-mean-square-error";
  if (!equality && !pcm) throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Expected a native equality or PCM comparison.");
  if (pcm && (maxComparedFrames === undefined || !Number.isSafeInteger(maxComparedFrames) || maxComparedFrames < 1)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a positive compared frame limit.");
  }
  const { resources, externalIds } = loadPackagedObservationResources(project, memberPath, selected.resources,
    maxResourceBytes, maxTotalResourceBytes, evidence.externalResources);
  const args = [source, maxProfileBytes, claimId, evidenceIndex, selected.report.copyBytes(), maxReportBytes,
    resources, maxResourceBytes, maxTotalResourceBytes] as const;
  try {
    const result = await (equality ? recomputeImplementationObservationEquality(...args, options)
      : recomputeImplementationObservationPcm(...args, maxComparedFrames!, options));
    return Object.freeze({ ...result, externallySuppliedResourceIds: externalIds });
  } catch (error) {
    if (!(error instanceof PcmComparisonUnavailableError)) throw error;
    throw new PcmComparisonUnavailableError(error.message, error.verifiedEvidence, error.mismatch, externalIds,
      await project.original.identify());
  }
}

function loadPackagedObservationResources(project: OstfpInspection, memberPath: string,
  selected: readonly { resourceId: string; status: "bound" | "unbound" }[],
  maxResourceBytes: number, maxTotalResourceBytes: number, external?: ReadonlyMap<string, Uint8Array>) {
  if (external) {
    const unbound = new Set(selected.filter(row => row.status === "unbound").map(row => row.resourceId));
    for (const resourceId of external.keys()) {
      if (!unbound.has(resourceId)) {
        throw new SdkError("SDK.INVALID_ARGUMENT", `External resource ${resourceId} is not selected and unbound.`);
      }
    }
  }
  const resources = new Map<string, Uint8Array>();
  const externallySuppliedResourceIds: string[] = [];
  let remaining = maxTotalResourceBytes;
  for (const { resourceId, status } of selected) {
    const limit = Math.min(maxResourceBytes, remaining);
    const supplied = status === "unbound" ? external?.get(resourceId) : undefined;
    if (supplied !== undefined) {
      const bytes = ByteSequence.capture(supplied, limit);
      resources.set(resourceId, bytes.copyBytes());
      externallySuppliedResourceIds.push(resourceId);
      remaining -= bytes.byteLength;
    } else {
      const bytes = project.resolveResource(memberPath, "reproducibilityResource", resourceId);
      resources.set(resourceId, bytes.copyRange(0, bytes.byteLength, limit));
      remaining -= bytes.byteLength;
    }
  }
  return { resources, externalIds: Object.freeze(externallySuppliedResourceIds) };
}

export async function recomputeImplementationObservationEquality(source: Uint8Array, maxProfileBytes: number,
  claimId: string, evidenceIndex: number, reportSource: Uint8Array, maxReportBytes: number,
  suppliedResources: ReadonlyMap<string, Uint8Array>, maxResourceBytes: number, maxTotalResourceBytes: number,
  evidence: ObservationEvidenceOptions = {},
) {
  const verified = await verifyImplementationObservationBindings(source, maxProfileBytes, claimId, evidenceIndex, reportSource,
    maxReportBytes, suppliedResources, maxResourceBytes, maxTotalResourceBytes,
    evidence.includeDependencies, evidence.includeProcessResources, evidence.includeObservationEnvironmentResources);
  const report = object(parseJson(verified.report.copyBytes(), "round-trip"), "/report");
  const claim = (report.claims as Row[]).find(row => row.id === verified.linkedClaimId)!;
  const criterion = object(claim.criterion, "/report/claims/criterion").kind;
  if (criterion !== "bytes-equal" && criterion !== "json-value-equal") {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "This operation supports native byte and JSON equality only.");
  }
  if (verified.referenceId === undefined && (criterion !== "bytes-equal" || claim.kind !== "preserved-result")) {
    throw new SdkError("SDK.UNRESOLVED_RESOURCE", "The equality criterion requires a comparison reference.");
  }
  const equal = compareEqualitySelection(object(claim.subject, "/report/claims/subject"),
    verified.referenceId === undefined ? undefined : object(claim.reference, "/report/claims/reference"), criterion,
    new Map(verified.bindings.map(item => [item.resourceId, item.original])));
  const computedStatus = equal ? "met" as const : "unmet" as const;
  const observation = (report.observations as Row[]).find(row => row.id === verified.reference.recordId)!;
  const measurementConsistency = inspectMeasurement(observation, criterion, equal);
  return Object.freeze({ ...verified, scope: "implementation-observation-equality" as const, criterion,
    equal, computedStatus, matchesReportedStatus: computedStatus === verified.observedStatus, measurementConsistency });
}

export interface EqualityObserver {
  readonly observationId: string;
  readonly environmentId: string;
  readonly observer: string;
  readonly operatingSystem: string;
  readonly architecture: string;
}

/** Execute an unconditional fixed Reproducibility equality claim against its local Manifest bindings. */
export async function recordPackagedEqualityObservation(project: OstfpInspection, claimId: string,
  actor: EqualityObserver, maxTotalResourceBytes: number) {
  id(claimId, "/claimId");
  const args = object(actor, "/actor");
  const observationId = id(args.observationId, "/observationId"), environmentId = id(args.environmentId, "/environmentId");
  const observer = string(args.observer, "/observer");
  const platform = {operatingSystem: string(args.operatingSystem, "/operatingSystem"), architecture: string(args.architecture, "/architecture")};
  if (!Number.isSafeInteger(maxTotalResourceBytes) || maxTotalResourceBytes < 0) throw new SdkError("SDK.INVALID_ARGUMENT", "Invalid combined resource byte limit.");
  const inventory = await inspectOstfpHostInventory(project);
  const member = inventory.documents.find(item => item.role === "reproducibility");
  if (!member) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "No active Reproducibility document.");
  if (inventory.packageVersion !== "1.4.0" || member.family !== "OSTF-Reproducibility" || member.version !== "1.0.0") {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Expected fixed OSTFP 1.4 with Reproducibility 1.0.");
  }
  const report = object(parseJson(project.readMember(member.path).copyBytes(), "round-trip"), "/report");
  function registry(key: string) {
    const path = "/report/" + key, items = list(report[key], path).map(item => object(item, path));
    unique(items.map(item => id(item.id, path)), path);
    return new Map(items.map(item => [item.id as string, item]));
  }
  if (registry("observations").has(observationId) || registry("environments").has(environmentId)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Supply fresh observation and environment IDs.");
  }
  const claim = registry("claims").get(claimId);
  if (!claim) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Missing Reproducibility claim.");
  const criterion = object(claim.criterion, "/report/claims/criterion").kind;
  if (!(criterion === "bytes-equal" && claim.kind === "preserved-result" ||
        criterion === "json-value-equal" && claim.kind === "semantic-equivalence")) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Expected a preservation or JSON equivalence claim.");
  }
  if (list(claim.conditions, "/report/claims/conditions").length ||
      ["processIds", "environmentIds", "generationLinks"].some(key => key in claim && list(claim[key], "/report/claims/" + key).length) ||
      [report, claim].some(item => item.extensions !== undefined && Object.keys(object(item.extensions, "/report/extensions")).length)) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Additional conditions, provenance or extensions require independent review.");
  }
  const resources = registry("resources"), subject = object(claim.subject, "/report/claims/subject");
  const reference = claim.reference === undefined ? undefined : object(claim.reference, "/report/claims/reference");
  if (criterion === "json-value-equal" && !reference) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Missing JSON reference.");
  const subjectId = id(subject.resourceId, "/report/claims/subject/resourceId");
  const referenceId = reference && id(reference.resourceId, "/report/claims/reference/resourceId");
  const required = references(claim.requiredResourceIds, new Set(resources.keys()), "/report/claims/requiredResourceIds");
  const evidenceResourceIds = [...new Set([subjectId, ...(referenceId ? [referenceId] : []), ...required])];
  let remaining = maxTotalResourceBytes;
  const operands = new Map<string, ByteSequence>();
  for (const resourceId of evidenceResourceIds) {
    const resource = resources.get(resourceId);
    if (!resource) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Missing comparison resource.");
    if (resource.dependencies !== undefined && list(resource.dependencies, "/report/resources/dependencies").length ||
        resource.extensions !== undefined && Object.keys(object(resource.extensions, "/report/resources/extensions")).length) {
      throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Resource dependencies and extensions require independent review.");
    }
    const bytes = project.resolveResource(member.path, "reproducibilityResource", resourceId);
    if (bytes.byteLength > remaining) throw new SdkError("SDK.RESOURCE_LIMIT", "Combined comparison resource limit exceeded.");
    remaining -= bytes.byteLength;
    const identity = await bytes.identify();
    if (identity.sha256 !== resource.sha256 || identity.byteLength !== resource.byteLength) throw new SdkError("SDK.STALE_ARTIFACT", "Comparison resource identity changed.");
    operands.set(resourceId, bytes);
  }
  const equal = compareEqualitySelection(subject, reference, criterion, operands);
  const environment = {id: environmentId, software: [{id: "ostf-sdk-typescript", name: "OSTF TypeScript SDK", version: SDK_VERSION}], platform, limitations: []};
  const observation = {id: observationId, claimId, status: equal ? "met" : "unmet", basis: "independent-evaluation",
    observedAt: new Date().toISOString(), observer, environmentId, evidenceResourceIds,
    measurements: [{metric: criterion, value: equal, unit: "boolean"}], details: "Compared the selected Manifest-bound resource bytes under the declared criterion."};
  return {archiveIdentity: inventory.identity, reportSha256: member.sha256, path: member.path, environment, observation};
}

function compareEqualitySelection(subject: Row, reference: Row | undefined, criterion: "bytes-equal" | "json-value-equal", operands: Map<string, ByteSequence>) {
  const left = selectEqualityOperand(operands.get(subject.resourceId as string)!, subject.selector, criterion);
  if (!reference) return true; // Caller verified the complete subject identity before selecting a range.
  const right = selectEqualityOperand(operands.get(reference.resourceId as string)!, reference.selector, criterion);
  if (criterion === "json-value-equal") return equalJson(left, right);
  const a = left as Uint8Array, b = right as Uint8Array;
  return a.length === b.length && a.every((byte, i) => byte === b[i]);
}

export const pcmWaveS16leDecoder = "ostf-sdk-riff-wave-s16le-v1";
/** Identifies packed signed 24-bit linear PCM in a supported RIFF/WAVE stream. */
export const pcmWaveS24leDecoder = "ostf-sdk-riff-wave-s24le-v1";

function pcmFrameWindow(value: unknown, total: number, path: string) {
  if (value === undefined) return { startFrame: 0, frameCount: total };
  const window = object(value, path);
  const { startFrame, frameCount } = window;
  if (typeof startFrame !== "number" || !Number.isSafeInteger(startFrame) || startFrame < 0 ||
      typeof frameCount !== "number" || !Number.isSafeInteger(frameCount) || frameCount < 1) invalid(path);
  if (frameCount > total - startFrame) {
    throw new SdkError("SDK.UNRESOLVED_RESOURCE", "PCM frame window exceeds the bound resource.", path.slice(7));
  }
  return { startFrame, frameCount };
}

export class PcmComparisonUnavailableError extends SdkError {
  constructor(message: string,
    readonly verifiedEvidence: Awaited<ReturnType<typeof verifyImplementationObservationBindings>>,
    readonly mismatch: Readonly<{ field: "sampleRateHz" | "audioChannels" | "comparedFrames"; subject: number; reference: number }>,
    readonly externallySuppliedResourceIds: readonly string[] = Object.freeze([]),
    readonly packageIdentity?: ArtifactIdentity,
  ) {
    super("SDK.UNSUPPORTED_FORMAT", message);
    this.name = "PcmComparisonUnavailableError";
  }

  /** Describe this local check without embedding original report or resource bytes. */
  toAuditRecord({ includePackageIdentity = true } = {}) {
    const evidence = this.verifiedEvidence;
    return Object.freeze({
      kind: "ostf-sdk-pcm-comparison-audit" as const,
      version: 1 as const,
      comparison: "unavailable" as const,
      reportIdentity: evidence.reportIdentity,
      ...(includePackageIdentity && this.packageIdentity && { packageIdentity: this.packageIdentity }),
      observationId: evidence.reference.recordId,
      claimId: evidence.linkedClaimId,
      reportedStatus: evidence.observedStatus,
      reportedBasis: evidence.basis,
      evidenceScope: Object.freeze({
        includeDependencies: evidence.directResourceIds !== undefined,
        includeProcessResources: evidence.processResourceIds !== undefined,
        includeObservationEnvironmentResources: evidence.observationEnvironmentResourceIds !== undefined,
      }),
      diagnostic: this.diagnostic,
      mismatch: this.mismatch,
      verifiedResources: Object.freeze(evidence.bindings.map(({ resourceId, identity }) =>
        Object.freeze({ resourceId, identity }))),
      externallySuppliedResourceIds: this.externallySuppliedResourceIds,
    });
  }
}

async function inspectPcmAuditDeclarations(audit: unknown, report: ByteSequence) {
  const record = object(audit, "/audit");
  if (record.kind !== "ostf-sdk-pcm-comparison-audit" || record.version !== 1 || record.comparison !== "unavailable") {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Expected a version 1 PCM comparison audit.");
  }
  const reportIdentity = await report.identify();
  const pin = object(record.reportIdentity, "/audit/reportIdentity");
  if (pin.sha256 !== reportIdentity.sha256 || pin.byteLength !== reportIdentity.byteLength) {
    throw new SdkError("SDK.STALE_ARTIFACT", "Report bytes differ from the audit identity.");
  }
  const value = object(parseJson(report.copyBytes(), "round-trip"), "/report");
  if (value.profile !== "OSTF-Reproducibility" || value.profileVersion !== "1.0.0") {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Expected Reproducibility 1.0.0.");
  }
  const observationId = id(record.observationId, "/audit/observationId");
  const claimId = id(record.claimId, "/audit/claimId");
  const observations = list(value.observations, "/report/observations").map(row => object(row, "/report/observations"));
  const matching = observations.filter(row => row.id === observationId);
  const [selected] = matching;
  if (matching.length !== 1 || selected?.claimId !== claimId ||
      selected.status !== record.reportedStatus || selected.basis !== record.reportedBasis) {
    throw new SdkError("SDK.STALE_ARTIFACT", "Audit observation metadata differs from the pinned report.");
  }
  const resources = list(value.resources, "/report/resources").map(row => object(row, "/report/resources"));
  const registry = new Map(unique(resources.map(row => id(row.id, "/report/resources")), "/report/resources")
    .map((key, i) => [key, resources[i]]));
  const listed = list(record.verifiedResources, "/audit/verifiedResources", 1)
    .map(row => object(row, "/audit/verifiedResources"));
  unique(listed.map(row => id(row.resourceId, "/audit/verifiedResources")), "/audit/verifiedResources");
  const entries = listed.map(row => {
    const resourceId = row.resourceId as string;
    const declared = registry.get(resourceId);
    if (!declared) throw new SdkError("SDK.UNRESOLVED_RESOURCE", `Audit resource ${resourceId} is unavailable.`);
    const identity = object(row.identity, "/audit/verifiedResources/identity");
    if (typeof identity.sha256 !== "string" || !/^[0-9a-f]{64}$(?![\s\S])/u.test(identity.sha256) ||
        typeof identity.byteLength !== "number" || !Number.isSafeInteger(identity.byteLength) || identity.byteLength < 0) {
      invalid("/audit/verifiedResources/identity");
    }
    if (identity.sha256 !== declared.sha256 || identity.byteLength !== declared.byteLength) {
      throw new SdkError("SDK.STALE_ARTIFACT", `Audit resource ${resourceId} identity does not match.`);
    }
    return { resourceId, identity };
  });
  return { record, reportIdentity, observationId, claimId, entries };
}

/** Recheck the report and the resources explicitly listed in a version 1 local audit. */
export async function verifyPcmAuditRecord(audit: unknown, reportSource: Uint8Array, maxReportBytes: number,
  suppliedResources: ReadonlyMap<string, Uint8Array>, maxResourceBytes: number, maxTotalResourceBytes: number,
) {
  if ([maxResourceBytes, maxTotalResourceBytes].some(limit => !Number.isSafeInteger(limit) || limit < 0)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected nonnegative resource byte limits.");
  }
  const { reportIdentity, observationId, claimId, entries } =
    await inspectPcmAuditDeclarations(audit, ByteSequence.capture(reportSource, maxReportBytes));
  let remaining = maxTotalResourceBytes;
  const verifiedResources = [];
  for (const { resourceId, identity: expected } of entries) {
    const supplied = suppliedResources.get(resourceId);
    if (supplied === undefined) {
      throw new SdkError("SDK.UNRESOLVED_RESOURCE", `Audit resource ${resourceId} is unavailable.`);
    }
    const bytes = ByteSequence.capture(supplied, Math.min(remaining, maxResourceBytes));
    remaining -= bytes.byteLength;
    const identity = await bytes.identify();
    if (identity.sha256 !== expected.sha256 || identity.byteLength !== expected.byteLength) {
      throw new SdkError("SDK.STALE_ARTIFACT", `Audit resource ${resourceId} identity does not match.`);
    }
    verifiedResources.push(Object.freeze({ resourceId, identity }));
  }
  return Object.freeze({ scope: "pcm-audit-listed-identities" as const, reportIdentity, observationId, claimId,
    verifiedResources: Object.freeze(verifiedResources) });
}

/** Recheck the saved package/external classification of the listed resources. */
export async function verifyPackagedPcmAuditOrigins(audit: unknown, project: OstfpInspection, memberPath: string, maxReportBytes: number) {
  if (project.opaqueDocumentPaths.includes(memberPath)) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Expected a native Reproducibility companion.");
  }
  const member = project.readMember(memberPath);
  const report = ByteSequence.capture(member.copyRange(0, member.byteLength, maxReportBytes), maxReportBytes);
  const { record, reportIdentity, observationId, claimId, entries } = await inspectPcmAuditDeclarations(audit, report);
  let packageIdentity;
  if (record.packageIdentity !== undefined) {
    const expected = object(record.packageIdentity, "/audit/packageIdentity");
    packageIdentity = await project.original.identify();
    if (expected.sha256 !== packageIdentity.sha256 || expected.byteLength !== packageIdentity.byteLength) {
      throw new SdkError("SDK.STALE_ARTIFACT", "Package bytes differ from the audit identity.");
    }
  }
  const path = "/audit/externallySuppliedResourceIds";
  const auditedIds = new Set(entries.map(row => row.resourceId));
  const external = new Set(references(record.externallySuppliedResourceIds, auditedIds, path));
  const resources = entries.map(({ resourceId }) => {
    let bound = true;
    try {
      project.resolveResource(memberPath, "reproducibilityResource", resourceId);
    } catch (error) {
      if (!(error instanceof SdkError) || error.diagnostic.code !== "SDK.UNRESOLVED_RESOURCE") throw error;
      bound = false;
    }
    if (bound === external.has(resourceId)) {
      throw new SdkError("SDK.STALE_ARTIFACT", `Audit resource ${resourceId} origin differs from its Manifest binding.`);
    }
    return Object.freeze({ resourceId, status: bound ? "bound" as const : "unbound" as const });
  });
  return Object.freeze({ scope: "pcm-audit-package-origins" as const, memberPath, reportIdentity, observationId, claimId,
    ...(packageIdentity && { packageIdentity }),
    resources: Object.freeze(resources) });
}

/** Verify archive pins, provenance, and selected evidence bytes without rerunning the comparison. */
export async function verifyPackagedPcmAudit(audit: unknown, source: Uint8Array, maxProfileBytes: number,
  claimId: string, evidenceIndex: number, project: OstfpInspection, memberPath: string, maxReportBytes: number,
  maxResourceBytes: number, maxTotalResourceBytes: number, evidence: PackagedObservationEvidenceOptions = {},
) {
  if ([maxResourceBytes, maxTotalResourceBytes].some(limit => !Number.isSafeInteger(limit) || limit < 0)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected nonnegative resource byte limits.");
  }
  const origins = await verifyPackagedPcmAuditOrigins(audit, project, memberPath, maxReportBytes);
  const { resources } = loadPackagedObservationResources(project, memberPath, origins.resources,
    maxResourceBytes, maxTotalResourceBytes, evidence.externalResources);
  const member = project.readMember(memberPath);
  const verified = await verifyPcmAuditScope(audit, source, maxProfileBytes, claimId, evidenceIndex,
    member.copyRange(0, member.byteLength, maxReportBytes), maxReportBytes, resources,
    maxResourceBytes, maxTotalResourceBytes, evidence);
  return Object.freeze({ ...verified, scope: "pcm-audit-package-evidence" as const, origins });
}

/** Recheck all evidence required by the caller's selected observation scope. */
export async function verifyPcmAuditScope(audit: unknown, source: Uint8Array, maxProfileBytes: number,
  claimId: string, evidenceIndex: number, reportSource: Uint8Array, maxReportBytes: number,
  suppliedResources: ReadonlyMap<string, Uint8Array>, maxResourceBytes: number, maxTotalResourceBytes: number,
  evidence: ObservationEvidenceOptions = {},
) {
  const record = object(audit, "/audit");
  const declared = record.evidenceScope === undefined ? undefined : object(record.evidenceScope, "/audit/evidenceScope");
  const option = (key: keyof ObservationEvidenceOptions): boolean => {
    const requested = evidence[key];
    if (requested !== undefined && typeof requested !== "boolean") {
      throw new SdkError("SDK.INVALID_ARGUMENT", "Expected boolean resource verification options.");
    }
    if (declared === undefined) return requested ?? false;
    const saved = declared[key];
    if (typeof saved !== "boolean") invalid(`/audit/evidenceScope/${key}`);
    if (requested !== undefined && requested !== saved) {
      throw new SdkError("SDK.INVALID_ARGUMENT", `Requested scope differs from audit evidenceScope.${key}.`);
    }
    return saved;
  };
  const evidenceScope = Object.freeze({
    includeDependencies: option("includeDependencies"),
    includeProcessResources: option("includeProcessResources"),
    includeObservationEnvironmentResources: option("includeObservationEnvironmentResources"),
  });
  const { ids, result, criterionKind } = await selectObservationResources(source, maxProfileBytes, claimId, evidenceIndex,
    reportSource, maxReportBytes, evidenceScope.includeDependencies, evidenceScope.includeProcessResources,
    evidenceScope.includeObservationEnvironmentResources);
  if (criterionKind !== "pcm-max-absolute-error" && criterionKind !== "pcm-root-mean-square-error") {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Expected a selected PCM observation.");
  }
  const verified = await verifyPcmAuditRecord(audit, result.report.copyBytes(), maxReportBytes,
    suppliedResources, maxResourceBytes, maxTotalResourceBytes);
  if (verified.observationId !== result.reference.recordId || verified.claimId !== result.linkedClaimId) {
    throw new SdkError("SDK.STALE_ARTIFACT", "Audit observation differs from the selected profile evidence.");
  }
  const audited = new Set(verified.verifiedResources.map(row => row.resourceId));
  for (const resourceId of ids) {
    if (!audited.has(resourceId)) throw new SdkError("SDK.UNRESOLVED_RESOURCE", `Audit omits selected resource ${resourceId}.`);
  }
  for (const resourceId of audited) {
    if (!ids.has(resourceId)) throw new SdkError("SDK.INVALID_STRUCTURE", `Audit includes out-of-scope resource ${resourceId}.`);
  }
  return Object.freeze({ ...verified, scope: "pcm-audit-selected-identities" as const, evidenceScope });
}

/** Compare decoded amplitudes in bound signed 16- or 24-bit WAVE recordings on their declared frame clocks. */
export async function recomputeImplementationObservationPcm(source: Uint8Array, maxProfileBytes: number,
  claimId: string, evidenceIndex: number, reportSource: Uint8Array, maxReportBytes: number,
  suppliedResources: ReadonlyMap<string, Uint8Array>, maxResourceBytes: number, maxTotalResourceBytes: number,
  maxComparedFrames: number,
  evidence: ObservationEvidenceOptions = {},
) {
  if (!Number.isSafeInteger(maxComparedFrames) || maxComparedFrames < 1) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a positive compared frame limit.");
  }
  const verified = await verifyImplementationObservationBindings(source, maxProfileBytes, claimId, evidenceIndex,
    reportSource, maxReportBytes, suppliedResources, maxResourceBytes, maxTotalResourceBytes,
    evidence.includeDependencies, evidence.includeProcessResources, evidence.includeObservationEnvironmentResources);
  const report = object(parseJson(verified.report.copyBytes(), "round-trip"), "/report");
  const claim = (report.claims as Row[]).find(row => row.id === verified.linkedClaimId)!;
  const criterion = object(claim.criterion, "/report/claims/criterion");
  const kind = criterion.kind;
  if (kind !== "pcm-max-absolute-error" && kind !== "pcm-root-mean-square-error") {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "This operation supports native PCM error criteria only.");
  }
  if (criterion.alignment !== "none" || typeof criterion.tolerance !== "number" ||
      !Number.isFinite(criterion.tolerance) || criterion.tolerance < 0) invalid("/report/claims/criterion");
  if (verified.referenceId === undefined) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "PCM comparison requires a reference resource.");
  const subject = object(claim.subject, "/report/claims/subject");
  const reference = object(claim.reference, "/report/claims/reference");
  if ((subject.selector === undefined) !== (reference.selector === undefined) ||
      (criterion.window !== undefined && subject.selector !== undefined)) invalid("/report/claims/window");
  const claimIndex = (report.claims as Row[]).indexOf(claim);
  const read = (resourceId: string, operand: Row, role: "subject" | "reference") => {
    const bytes = verified.bindings.find(row => row.resourceId === resourceId)!.original;
    const row = (report.resources as Row[]).find(item => item.id === resourceId)!;
    const declared = object(row.decodedAudio, "/report/resources/decodedAudio");
    const wave = inspectPcmWave(bytes);
    if (!wave || !(wave.bits === 16 && declared.decoderDescription === pcmWaveS16leDecoder ||
                   wave.bits === 24 && declared.decoderDescription === pcmWaveS24leDecoder) ||
        declared.sampleConvention !== "normalized-linear-amplitude") {
      throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Expected the declared signed 16- or 24-bit RIFF/WAVE decoder to match the recording.");
    }
    if (wave.frameCount <= 0 || wave.sampleRate > 768000 || declared.sampleRateHz !== wave.sampleRate ||
        declared.audioChannels !== wave.channels || declared.frameCount !== wave.frameCount) {
      throw new SdkError("SDK.STALE_ARTIFACT", "Decoded PCM metadata differs from the bound WAVE bytes.");
    }
    let requested = criterion.window;
    let path = `/report/claims/${claimIndex}/criterion/window`;
    if (operand.selector !== undefined) {
      const selector = object(operand.selector, "/report/claims/selector");
      if (selector.kind !== "audio-frames") throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Expected an audio-frame selector.");
      if (selector.window === undefined) invalid("/report/claims/selector/window");
      requested = selector.window;
      path = `/report/claims/${claimIndex}/${role}/selector/window`;
    }
    return { bytes, wave, ...pcmFrameWindow(requested, wave.frameCount, path) };
  };
  const left = read(verified.subjectId, subject, "subject"), right = read(verified.referenceId, reference, "reference");
  if (left.wave.sampleRate !== right.wave.sampleRate) {
    throw new PcmComparisonUnavailableError(
      `PCM sample rates differ: subject ${left.wave.sampleRate} Hz, reference ${right.wave.sampleRate} Hz.`, verified,
      Object.freeze({ field: "sampleRateHz", subject: left.wave.sampleRate, reference: right.wave.sampleRate }));
  }
  if (left.wave.channels !== right.wave.channels) {
    throw new PcmComparisonUnavailableError(
      `PCM channel counts differ: subject ${left.wave.channels}, reference ${right.wave.channels}.`, verified,
      Object.freeze({ field: "audioChannels", subject: left.wave.channels, reference: right.wave.channels }));
  }
  if (left.frameCount !== right.frameCount) {
    throw new PcmComparisonUnavailableError(
      `PCM selected frame counts differ: subject ${left.frameCount}, reference ${right.frameCount}.`, verified,
      Object.freeze({ field: "comparedFrames", subject: left.frameCount, reference: right.frameCount }));
  }
  if (left.frameCount > maxComparedFrames) throw new SdkError("SDK.RESOURCE_LIMIT", "PCM comparison exceeds its frame limit.");
  const sampleReader = (operand: typeof left) => {
    const { dataOffset, alignment } = operand.wave;
    const length = operand.frameCount * alignment;
    const bytes = operand.bytes.copyRange(dataOffset + operand.startFrame * alignment, length, maxResourceBytes);
    const view = new DataView(bytes.buffer, bytes.byteOffset, bytes.byteLength);
    if (operand.wave.bits === 24) return signedWavePcmReader(view, 24);
    const read = signedWavePcmReader(view, 16);
    return (index: number) => read(index) * 256;
  };
  const readLeft = sampleReader(left), readRight = sampleReader(right);
  const samples = left.frameCount * left.wave.channels;
  // Both readers return signed integers on the same 24-bit amplitude scale.
  let computedValue: number;
  if (kind === "pcm-max-absolute-error") {
    let peak = 0;
    for (let index = 0; index < samples; index++) {
      peak = Math.max(peak, Math.abs(readLeft(index) - readRight(index)));
    }
    computedValue = peak / 8388608;
  } else {
    // Each squared difference is below 2^48, so 32 terms fit exactly in a binary64 integer.
    let sumSquares = 0n;
    for (let start = 0; start < samples; start += 32) {
      const end = Math.min(start + 32, samples);
      let blockSquares = 0;
      for (let index = start; index < end; index++) {
        const delta = readLeft(index) - readRight(index);
        blockSquares += delta * delta;
      }
      sumSquares += BigInt(blockSquares);
    }
    computedValue = Math.sqrt(Number(sumSquares) / samples) / 8388608;
  }
  const computedStatus = computedValue <= criterion.tolerance ? "met" as const : "unmet" as const;
  const observation = (report.observations as Row[]).find(row => row.id === verified.reference.recordId)!;
  const measurementConsistency = inspectMeasurement(observation, kind, computedValue,
    { frames: left.frameCount, channels: left.wave.channels });
  return Object.freeze({ ...verified, scope: "implementation-observation-pcm" as const, criterion: kind,
    computedValue, unit: "normalized-linear-amplitude" as const, comparedFrames: left.frameCount, comparedChannels: left.wave.channels,
    sampleRateHz: left.wave.sampleRate, computedStatus, matchesReportedStatus: computedStatus === verified.observedStatus,
    measurementConsistency });
}

export interface ImplementationOfferRequirement {
  readonly module: string;
  readonly moduleVersion?: string;
  readonly family: string;
  readonly version: string;
  readonly action: string;
  readonly featureIds?: readonly string[];
}

export interface ImplementationOfferRequest {
  readonly requirements: readonly ImplementationOfferRequirement[];
  readonly limits?: Limits;
}

type ProfileDeclarations = ReturnType<typeof inspectImplementationProfile>;
type ProfileOffer = ProfileDeclarations["offers"][number];

function offerRequirements(request: ImplementationOfferRequest) {
  return {
    requirements: list(object(request, "/request").requirements, "/request/requirements", 1),
    limits: inspectLimits(request.limits, "/request/limits"),
  };
}

function offerWorkBudget() {
  let remaining = 1000000;
  return (count: number) => {
    remaining -= count;
    if (remaining < 0) throw new SdkError("SDK.RESOURCE_LIMIT", "Implementation Profile matching budget exceeded.");
  };
}

/** Compare declared conditions for one explicitly named offer. */
export function checkImplementationOffer(source: Uint8Array, maxByteLength: number, offerId: string, request: ImplementationOfferRequest) {
  const profile = inspectImplementationProfile(source, maxByteLength);
  const requestedOfferId = id(offerId, "/offerId");
  const offer = profile.offers.find(row => row.id === requestedOfferId);
  if (offer === undefined) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "The requested Implementation Profile offer does not exist.");
  return assessOffer(profile, offer, offerRequirements(request), offerWorkBudget(), dependencyLocations(profile));
}

/** Choose the first fully matched declaration in document order. */
export function selectOffer(source: Uint8Array, maxByteLength: number, request: ImplementationOfferRequest) {
  const profile = inspectImplementationProfile(source, maxByteLength);
  const requirements = offerRequirements(request);
  const spend = offerWorkBudget();
  const locations = dependencyLocations(profile);
  const assessments = [];
  let selectedOfferId: string | null = null;
  for (const offer of profile.offers) {
    const { status, findings } = assessOffer(profile, offer, requirements, spend, locations);
    assessments.push(Object.freeze({ offerId: offer.id, status, findings }));
    if (status === "declared-match") {
      selectedOfferId = offer.id;
      break;
    }
  }
  return Object.freeze({ scope: "implementation-offer-selection" as const, original: profile.original,
    selectedOfferId, assessments: Object.freeze(assessments) });
}

function dependencyLocations(profile: ProfileDeclarations) {
  return new Map(profile.dependencies.map((dependency, index) => [dependency.id, `/dependencies/${index}/availability`]));
}

function assessOffer(profile: ProfileDeclarations, offer: ProfileOffer, request: ReturnType<typeof offerRequirements>,
    spend: (count: number) => void, locations: ReadonlyMap<string, string>) {
  const { requirements, limits: requestedLimits } = request;
  spend(1 + requirements.length + profile.claims.length + offer.claimIds.length + offer.requiredDependencies.length);
  const selected = new Set(offer.claimIds);
  const declared = new Map<string, { complete: boolean; features: Set<string> }>();
  const keyOf = (module: string, family: string, version: string, action: string) =>
    JSON.stringify([module, family, version, action]);
  for (const claim of profile.claims) {
    if (!selected.has(claim.id)) continue;
    for (const family of claim.families) for (const version of family.versions) for (const action of claim.actions) {
      spend(1 + claim.featureIds.length);
      const key = keyOf(claim.module, family.family, version, action);
      const entry = declared.get(key) ?? { complete: false, features: new Set<string>() };
      if (claim.scope === "complete") entry.complete = true;
      for (const feature of claim.featureIds) entry.features.add(feature);
      declared.set(key, entry);
    }
  }
  type Finding = Readonly<{ status: "unsupported" | "unavailable" | "unknown"; code: string; path: string;
    targetId?: string; profilePointer?: string }>;
  const findings: Finding[] = [];
  const report = (status: Finding["status"], code: string, path: string) => findings.push(Object.freeze({ status, code, path }));
  for (const [index, value] of requirements.entries()) {
    const path = `/request/requirements/${index}`, row = object(value, path);
    const action = oneOf(row.action, actions, `${path}/action`);
    const key = keyOf(oneOf(row.module, modules, `${path}/module`), string(row.family, `${path}/family`),
      exactVersion(row.version, `${path}/version`), action);
    const featurePath = `${path}/featureIds`;
    const requestedFeatures = row.featureIds === undefined ? [] : list(row.featureIds, featurePath);
    spend(requestedFeatures.length);
    const required = unique(requestedFeatures.map(item => string(item, featurePath)), featurePath);
    const entry = declared.get(key);
    const moduleVersion = row.moduleVersion === undefined ? "1.0.0" : exactVersion(row.moduleVersion, `${path}/moduleVersion`);
    if (moduleVersion !== "1.0.0") {
      report("unsupported", "module-version-not-in-offer", `${path}/moduleVersion`);
      continue;
    }
    if (!entry) {
      report("unsupported", "claim-not-in-offer", path);
      continue;
    }
    if (!entry.complete) report("unknown", "bounded-claim-scope", path);
    for (const [i, feature] of required.entries()) {
      const direction = row.module === "lite" && action === "convert" &&
        (feature === "lite.expand" || feature === "lite.collapse") &&
        ((row.family === "OSTF-Lite" && row.version === "1.0.0") || (row.family === "OSTF" && row.version === "5.4.0"));
      if (entry.complete && direction) continue;
      if (!entry.features.has(feature)) report("unknown", "feature-not-declared", `${featurePath}/${i}`);
      else if (!direction) report("unknown", "feature-semantics-unchecked", `${featurePath}/${i}`);
    }
    if (action === "generate") report("unknown", "generation-offer-unresolved", path);
  }
  for (const key of offer.emptyLimitIntersections) report("unsupported", "empty-limit-intersection", `/limits/${key}`);
  for (const [key, requested] of Object.entries(requestedLimits)) {
    if (offer.emptyLimitIntersections.includes(key)) continue;
    const effective = offer.effectiveLimits[key];
    if (effective === undefined) report("unknown", "limit-undeclared", `/limits/${key}`);
    else if (typeof requested === "number") {
      if (requested > (effective as number)) report("unsupported", "limit-not-met", `/limits/${key}`);
    } else {
      spend((effective as readonly number[]).length + requested.length);
      const allowed = new Set(effective as readonly number[]);
      if (requested.some(item => !allowed.has(item))) report("unsupported", "limit-not-met", `/limits/${key}`);
    }
  }
  for (const dependency of offer.requiredDependencies) {
    if (dependency.availability === "available") continue;
    const unavailable = dependency.availability === "unavailable";
    findings.push(Object.freeze({
      status: unavailable ? "unavailable" : "unknown",
      code: unavailable ? "dependency-declared-unavailable" : "dependency-availability-unknown",
      path: `/dependencies/${dependency.id}`,
      targetId: dependency.id,
      profilePointer: locations.get(dependency.id)!,
    }));
  }
  const status = (["unsupported", "unavailable", "unknown"] as const).find(kind => findings.some(row => row.status === kind))
    ?? "declared-match";
  return Object.freeze({ scope: "implementation-offer-conditions" as const, original: profile.original, offer, status,
    findings: Object.freeze(findings) });
}
