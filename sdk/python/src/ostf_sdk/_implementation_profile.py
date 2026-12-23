"""Bounded inspection of Implementation Profile 1.0 declarations."""

import json
import re
from datetime import datetime, timezone
from math import isfinite, sqrt

from . import ByteSequence, MAX_SAFE_INTEGER, SDK_VERSION, SdkError
from ._generation_exchange import _inspect_pcm_wave, _signed_wave_pcm_samples
from ._json import _equal_json, _resolve_pointer, parse_json
from ._package import OstfpInspection, _inspect_resource_dependencies
from ._ostfp_host_inventory import inspect_ostfp_host_inventory
from ._musicxml import CORE_LIMIT as _MUSICXML_CORE_LIMIT, MAX_BYTES as _MUSICXML_SOURCE_LIMIT

_ACTIONS = "read preserve write edit render generate convert exchange".split()
_MODULES = "basic midi notation vocal audio production generative expression portable-dsp reproducibility lite efficient-exchange".split()
_UPPER_BOUNDS = set("maxProjectBytes maxAssetBytes maxJsonDepth maxTracks maxNodes maxFrames maxConcurrentJobs maxChunkBytes".split())
_SET_BOUNDS = {"sampleRatesHz": 768000, "audioChannels": 256}


def describe_capabilities() -> bytes:
    """Return a fresh UTF-8 snapshot of this binding's bounded operation offers."""
    def claim(identifier, module, action, family, versions, feature, limitation):
        return dict(id=identifier, module=module, moduleVersion="1.0.0", actions=[action], families=[dict(family=family, versions=versions)],
                    featureIds=[feature], scope="bounded", limitations=[limitation], dependencyIds=[], basis="self-declared", evidence=[])

    measured = [
        claim("core-media-migration", "basic", "convert", "OSTF", ["5.4.0"],
          "org.ostf.sdk.core-media-migration.v1", "Standalone 5.4.0 to 6.0.0 with complete host-supplied resources. Preserves saved URIs. No filesystem operations."),
        {
            **claim("musicxml-opening-tempo", "notation", "convert", "MusicXML", ["4.0"],
                    "org.ostf.sdk.musicxml-opening-tempo.v1",
                    f"Opening tempo only. Uncompressed UTF-8 score-partwise MusicXML up to {_MUSICXML_SOURCE_LIMIT} bytes. "
                    "Requires an existing standalone Core 6.0.0 base and a mapped opening measure for a printed mark. "
                    "Returns an unapplied Core candidate."),
            "families": [{"family": "MusicXML", "versions": ["4.0"]}, {"family": "OSTF", "versions": ["6.0.0"]}],
            "limits": {"maxProjectBytes": _MUSICXML_CORE_LIMIT},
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
        claim("core-midi-value-staging", "midi", "edit", "OSTF", ["6.0.0"],
          "org.ostf.sdk.core-midi-value-staging.v1",
          "Preview: stage CC, Program Change, pitch bend or pressure values for up to 1024 selected existing events in one standalone clip. Host reviews, commits and owns Undo."),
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
    ]
    profile = {
        "profile": "OSTF-Implementation-Profile", "profileVersion": "1.0.0", "id": "sdk-python",
        "implementation": {"id": "org.ostf.sdk.python", "name": "OSTF Python SDK", "version": SDK_VERSION},
        "claims": [{
            "id": "standalone-lite-conversion", "module": "lite", "moduleVersion": "1.0.0", "actions": ["convert"],
            "families": [{"family": "OSTF-Lite", "versions": ["1.0.0"]}, {"family": "OSTF", "versions": ["5.4.0"]}],
            "featureIds": ["lite.expand", "lite.collapse"], "scope": "bounded",
            "limitations": [
                "Standalone Lite and Core only. Callers supply byte and event limits.",
                "Strict collapse requires a supported Score whose Lite expansion reproduces its logical content.",
            ],
            "dependencyIds": [], "basis": "self-declared", "evidence": [],
        }, *measured],
        "offers": [{"id": "standalone-lite", "claimIds": ["standalone-lite-conversion"], "dependencyIds": []},
                   *(dict(id=c["id"], claimIds=[c["id"]], dependencyIds=[]) for c in measured)],
        "dependencies": [],
    }
    return json.dumps(profile, separators=(",", ":")).encode("utf-8")


def _invalid(path):
    raise SdkError("SDK.INVALID_STRUCTURE", f"Invalid Implementation Profile declaration at {path}.",
                   pointer=path[7:] if path.startswith("/report/") else None)


def _object(value, path):
    if not isinstance(value, dict):
        _invalid(path)
    return value


def _list(value, path, minimum=0):
    if not isinstance(value, list) or len(value) < minimum:
        _invalid(path)
    return value


def _string(value, path):
    if not isinstance(value, str) or not value:
        _invalid(path)
    return value


def _id(value, path):
    text = _string(value, path)
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._:-]{0,127}", text):
        _invalid(path)
    return text


def _one_of(value, allowed, path):
    text = _string(value, path)
    if text not in allowed:
        _invalid(path)
    return text


def _unique(values, path):
    result = tuple(values)
    if len(set(result)) != len(result):
        _invalid(path)
    return result


def _references(value, targets, path, minimum=0):
    ids = _unique((_id(item, path) for item in _list(value, path, minimum)), path)
    if any(item not in targets for item in ids):
        raise SdkError("SDK.UNRESOLVED_RESOURCE", f"Unresolved Implementation Profile reference at {path}.",
                       pointer=path[7:] if path.startswith("/report/") else None)
    return ids


def _exact_version(value, path):
    version = _string(value, path)
    if version.lower() in ("latest", "x") or re.search(r"[\s*^~<>=|,]|(?:^|\.)[xX](?:\.|$)", version):
        _invalid(path)
    return version


def _inspect_evidence_reference(value, path):
    row = _object(value, path)
    record_id = _id(row.get("recordId"), f"{path}/recordId")
    document = _object(row.get("document"), f"{path}/document")
    digest, length = document.get("sha256"), document.get("byteLength")
    if (not isinstance(digest, str) or not re.fullmatch(r"[0-9a-f]{64}", digest)
            or type(length) is not float or not length.is_integer() or not 0 <= length <= MAX_SAFE_INTEGER):
        _invalid(f"{path}/document")
    artifact = {"sha256": digest, "byteLength": int(length),
                "mediaType": _string(document.get("mediaType"), f"{path}/document/mediaType")}
    if "uri" in document:
        artifact["uri"] = _string(document["uri"], f"{path}/document/uri")
    return {"recordId": record_id,
            "recordType": _one_of(row.get("recordType"), ("claim", "observation", "external-report"), f"{path}/recordType"),
            "document": artifact}


def _limit_integer(value, maximum, path):
    if type(value) not in (int, float) or not 1 <= value <= maximum or value != int(value):
        _invalid(path)
    return int(value)


def _inspect_limits(value, path):
    declared = {}
    for key, value in _object(value, path).items():
        field = f"{path}/{key}"
        if key in _UPPER_BOUNDS:
            declared[key] = _limit_integer(value, MAX_SAFE_INTEGER, field)
        elif key in _SET_BOUNDS:
            declared[key] = _unique((_limit_integer(item, _SET_BOUNDS[key], field) for item in _list(value, field, 1)), field)
        else:
            _invalid(field)
    return declared


def _intersect_limits(declarations, spend):
    effective = {}
    for declaration in declarations:
        spend(1)
        for key, limit in declaration.items():
            prior = effective.get(key)
            if isinstance(limit, int):
                spend(1)
                effective[key] = min(prior, limit) if prior is not None else limit
            else:
                spend(len(limit) + (len(prior) if prior is not None else 0))
                if prior is None:
                    effective[key] = tuple(sorted(limit))
                else:
                    allowed = set(limit)
                    effective[key] = tuple(item for item in prior if item in allowed)
    empty = tuple(sorted(key for key, limit in effective.items() if limit == ()))
    return {"effectiveLimits": effective, "emptyLimitIntersections": empty}


def inspect_implementation_profile(source: bytes | bytearray, max_byte_length: int) -> dict[str, object]:
    """Inspect local declaration references and retain exact bytes without resolving evidence artifacts."""
    original = ByteSequence.capture(source, max_byte_length)
    profile = _object(parse_json(original.copy_bytes(), require_number_round_trip=True), "/")
    if profile.get("profile") != "OSTF-Implementation-Profile" or profile.get("profileVersion") != "1.0.0":
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected an OSTF Implementation Profile 1.0.0 document.")
    profile_id = _id(profile.get("id"), "/id")
    implementation = _object(profile.get("implementation"), "/implementation")
    implementation_id = _id(implementation.get("id"), "/implementation/id")
    _string(implementation.get("name"), "/implementation/name")
    version = _string(implementation.get("version"), "/implementation/version")
    dependencies = []
    for i, value in enumerate(_list(profile.get("dependencies"), "/dependencies")):
        path = f"/dependencies/{i}"
        row = _object(value, path)
        dependencies.append({"id": _id(row.get("id"), path),
                             "identifier": _string(row.get("identifier"), f"{path}/identifier"),
                             "kind": _one_of(row.get("kind"), ("engine", "model", "plugin", "resource", "environment", "permission"),
                                             f"{path}/kind"),
                             "availability": _one_of(row.get("availability"), ("available", "unavailable", "unknown"), path)})
    dependency_ids = set(_unique((row["id"] for row in dependencies), "/dependencies"))
    dependencies_by_id = {row["id"]: row for row in dependencies}
    claims = []
    for i, value in enumerate(_list(profile.get("claims"), "/claims", 1)):
        path = f"/claims/{i}"
        row = _object(value, path)
        if row.get("moduleVersion") != "1.0.0":
            _invalid(f"{path}/moduleVersion")
        scope = _one_of(row.get("scope"), ("complete", "bounded"), f"{path}/scope")
        limitations = tuple(_string(item, f"{path}/limitations")
                            for item in _list(row.get("limitations"), f"{path}/limitations", 1 if scope == "bounded" else 0))
        basis = _one_of(row.get("basis"), ("self-declared", "authored-fixture", "reported-observation"), f"{path}/basis")
        evidence = tuple(_inspect_evidence_reference(item, f"{path}/evidence/{j}")
                         for j, item in enumerate(_list(row.get("evidence"), f"{path}/evidence")))
        record_types = tuple(reference["recordType"] for reference in evidence)
        if basis == "reported-observation" and not any(kind != "claim" for kind in record_types):
            _invalid(f"{path}/evidence")
        families = []
        for item in _list(row.get("families"), f"{path}/families", 1):
            family = _object(item, f"{path}/families")
            version_path = f"{path}/families/versions"
            versions = _unique((_exact_version(item, version_path) for item in _list(family.get("versions"), version_path, 1)),
                               version_path)
            families.append({"family": _string(family.get("family"), f"{path}/families/family"), "versions": versions})
        action_path = f"{path}/actions"
        actions = _unique((_one_of(item, _ACTIONS, action_path) for item in _list(row.get("actions"), action_path, 1)),
                          action_path)
        feature_path = f"{path}/featureIds"
        feature_ids = _unique((_string(item, feature_path) for item in _list(row.get("featureIds", []), feature_path)), feature_path)
        claims.append({"id": _id(row.get("id"), path), "module": _one_of(row.get("module"), _MODULES, f"{path}/module"),
                       "moduleVersion": row["moduleVersion"], "featureIds": feature_ids,
                       "basis": basis, "scope": scope, "limitations": limitations, "actions": actions, "families": tuple(families),
                       "dependencyIds": _references(row.get("dependencyIds"), dependency_ids, f"{path}/dependencyIds"),
                       "evidence": evidence, "evidenceRecordTypes": record_types,
                       "limits": _inspect_limits(row.get("limits", {}), f"{path}/limits")})
    claim_ids = set(_unique((row["id"] for row in claims), "/claims"))
    claims_by_id = {row["id"]: row for row in claims}
    limit_checks = 0

    def spend(count):
        nonlocal limit_checks
        limit_checks += count
        if limit_checks > 1_000_000:
            raise SdkError("SDK.RESOURCE_LIMIT", "Implementation Profile offer analysis budget exceeded.")

    offers = []
    for i, value in enumerate(_list(profile.get("offers"), "/offers", 1)):
        path = f"/offers/{i}"
        row = _object(value, path)
        selected = _references(row.get("claimIds"), claim_ids, f"{path}/claimIds", 1)
        selected_claims = [claims_by_id[key] for key in selected]
        limits = _inspect_limits(row.get("limits", {}), f"{path}/limits")
        direct_dependencies = _references(row.get("dependencyIds"), dependency_ids, f"{path}/dependencyIds")
        spend(len(direct_dependencies))
        required = dict.fromkeys(direct_dependencies)
        for claim in selected_claims:
            spend(1 + len(claim["dependencyIds"]))
            required.update(dict.fromkeys(claim["dependencyIds"]))
        offers.append({"id": _id(row.get("id"), path), "claimIds": selected, "limits": limits,
                       "dependencyIds": direct_dependencies,
                       "requiredDependencies": tuple(dependencies_by_id[key] for key in required),
                       **_intersect_limits([*(claim["limits"] for claim in selected_claims), limits], spend)})
    _unique((row["id"] for row in offers), "/offers")
    return {"scope": "implementation-profile-declarations", "original": original, "profileId": profile_id,
            "implementationId": implementation_id, "implementationVersion": version,
            "claims": tuple(claims), "offers": tuple(offers), "dependencies": tuple(dependencies)}


def inspect_implementation_profile_evidence(source: bytes | bytearray, max_profile_bytes: int, claim_id: str,
                                          evidence_index: int, report_source: bytes | bytearray,
                                          max_report_bytes: int) -> dict[str, object]:
    """Verify a supplied artifact and resolve only supported native report record types."""
    if type(evidence_index) is not int or not 0 <= evidence_index <= MAX_SAFE_INTEGER:
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a nonnegative evidence index.")
    profile = inspect_implementation_profile(source, max_profile_bytes)
    claim = next((row for row in profile["claims"] if row["id"] == claim_id), None)
    if claim is None or evidence_index >= len(claim["evidence"]):
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "The selected Implementation Profile evidence reference does not exist.")
    reference = claim["evidence"][evidence_index]
    report = ByteSequence.capture(report_source, max_report_bytes)
    identity = report.identify()
    if identity.sha256 != reference["document"]["sha256"] or identity.byte_length != reference["document"]["byteLength"]:
        raise SdkError("SDK.STALE_ARTIFACT", "Supplied evidence report does not match its declared byte identity.")
    result = {"original": profile["original"], "report": report, "reportIdentity": identity, "reference": reference}
    if reference["recordType"] == "external-report":
        return {**result, "status": "artifact-only"}
    value = _object(parse_json(report.copy_bytes(), require_number_round_trip=True), "/report")
    if value.get("profile") != "OSTF-Reproducibility" or value.get("profileVersion") != "1.0.0":
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected a Reproducibility 1.0.0 report.")

    def find_record(registry, record_id):
        path = f"/report/{registry}"
        records = [_object(row, path) for row in _list(value.get(registry, []), path)]
        _unique((_id(row.get("id"), path) for row in records), path)
        found = next((row for row in records if row["id"] == record_id), None)
        if found is None:
            raise SdkError("SDK.UNRESOLVED_RESOURCE", f"Referenced record is missing at {path}.")
        return found

    if reference["recordType"] == "claim":
        declared = find_record("claims", reference["recordId"])
        assertion = _one_of(declared.get("assertion"), ("supported", "unsupported", "unknown"), "/report/claims/assertion")
        basis = _one_of(declared.get("basis"), ("provider-declaration", "author-declaration", "authored-fixture"), "/report/claims/basis")
        return {**result, "status": "claim-reference", "assertion": assertion, "basis": basis}
    observation = find_record("observations", reference["recordId"])
    linked_claim_id = _id(observation.get("claimId"), "/report/observations/claimId")
    find_record("claims", linked_claim_id)
    basis = _one_of(observation.get("basis"), ("execution", "independent-evaluation", "human-decision", "authored-fixture"),
                    "/report/observations/basis")
    status = _one_of(observation.get("status"), ("met", "unmet", "unknown", "not-run"), "/report/observations/status")
    if basis == "authored-fixture" and (status != "not-run"
            or any(key in observation for key in ("observedAt", "measurements", "evidenceResourceIds"))):
        _invalid("/report/observations")
    return {**result, "status": "observation-reference", "basis": basis, "observedStatus": status, "linkedClaimId": linked_claim_id}


def verify_implementation_observation_bindings(
    source: bytes | bytearray, max_profile_bytes: int, claim_id: str, evidence_index: int,
    report_source: bytes | bytearray, max_report_bytes: int, supplied_resources: dict[str, bytes | bytearray],
    max_resource_bytes: int, max_total_resource_bytes: int,
    *, include_dependencies: bool = False, include_process_resources: bool = False,
    include_observation_environment_resources: bool = False,
) -> dict[str, object]:
    """Verify artifact bindings of an observation reported as met or unmet."""
    if any(type(value) is not int or not 0 <= value <= MAX_SAFE_INTEGER
           for value in (max_resource_bytes, max_total_resource_bytes)):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected nonnegative resource byte limits.")

    ids, by_id, result, _ = _select_observation_resources(source, max_profile_bytes, claim_id, evidence_index,
        report_source, max_report_bytes, include_dependencies, include_process_resources,
        include_observation_environment_resources)
    remaining = max_total_resource_bytes
    bindings = []
    for resource_id in ids:
        descriptor, supplied = by_id[resource_id], supplied_resources.get(resource_id)
        if supplied is None:
            raise SdkError("SDK.UNRESOLVED_RESOURCE", f"Bytes are unavailable for report resource {resource_id}.")
        digest, length = descriptor.get("sha256"), descriptor.get("byteLength")
        if (not isinstance(digest, str) or not re.fullmatch(r"[0-9a-f]{64}", digest)
                or type(length) is not float or not length.is_integer() or not 0 <= length <= MAX_SAFE_INTEGER):
            _invalid("/report/resources")
        original = ByteSequence.capture(supplied, min(remaining, max_resource_bytes))
        remaining -= original.byte_length
        identity = original.identify()
        if identity.sha256 != digest or identity.byte_length != length:
            raise SdkError("SDK.STALE_ARTIFACT", f"Supplied bytes differ from report resource {resource_id}.")
        binding = {"resourceId": resource_id, "original": original, "identity": identity}
        if include_dependencies:
            binding["dependencies"] = tuple(descriptor.get("dependencies", []))
        bindings.append(binding)
    return {**result, "bindings": tuple(bindings)}


def inspect_packaged_observation_availability(
    source: bytes | bytearray, max_profile_bytes: int, claim_id: str, evidence_index: int,
    project: OstfpInspection, member_path: str, max_report_bytes: int, *, include_dependencies: bool = True,
    include_process_resources: bool = False, include_observation_environment_resources: bool = False,
) -> dict[str, object]:
    """Inspect the selected observation's Manifest resource bindings."""
    if member_path in project.opaque_document_paths:
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected a native Reproducibility companion.")
    member = project.read_member(member_path)
    ids, _, result, criterion_kind = _select_observation_resources(source, max_profile_bytes, claim_id, evidence_index,
        member.copy_range(0, member.byte_length, max_report_bytes), max_report_bytes, include_dependencies,
        include_process_resources, include_observation_environment_resources)
    resources = []
    for resource_id in ids:
        try:
            project.resolve_resource(member_path, "reproducibilityResource", resource_id)
            status = "bound"
        except SdkError as error:
            if error.diagnostic.code != "SDK.UNRESOLVED_RESOURCE":
                raise
            status = "unbound"
        resources.append({"resourceId": resource_id, "status": status})
    return {**result, "scope": "packaged-observation-availability", "memberPath": member_path, "criterionKind": criterion_kind,
            "resources": tuple(resources)}


def recompute_packaged_observation(
    source: bytes | bytearray, max_profile_bytes: int, claim_id: str, evidence_index: int,
    project: OstfpInspection, member_path: str, max_report_bytes: int, max_resource_bytes: int,
    max_total_resource_bytes: int, max_compared_frames: int | None = None, *,
    include_dependencies: bool = True, include_process_resources: bool = False,
    include_observation_environment_resources: bool = False,
    external_resources: dict[str, bytes | bytearray] | None = None,
) -> dict[str, object]:
    """Recompute using package bindings and explicitly supplied external evidence."""
    if any(type(limit) is not int or not 0 <= limit <= MAX_SAFE_INTEGER
           for limit in (max_resource_bytes, max_total_resource_bytes)):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected nonnegative resource byte limits.")
    options = dict(include_dependencies=include_dependencies, include_process_resources=include_process_resources,
                   include_observation_environment_resources=include_observation_environment_resources)
    selected = inspect_packaged_observation_availability(source, max_profile_bytes, claim_id, evidence_index,
                                                         project, member_path, max_report_bytes, **options)
    kind = selected["criterionKind"]
    equality = kind in ("bytes-equal", "json-value-equal")
    pcm = kind in ("pcm-max-absolute-error", "pcm-root-mean-square-error")
    if not equality and not pcm:
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected a native equality or PCM comparison.")
    if pcm and (type(max_compared_frames) is not int or not 1 <= max_compared_frames <= MAX_SAFE_INTEGER):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a positive compared frame limit.")
    resources, externally_supplied = _load_packaged_observation_resources(
        project, member_path, selected["resources"], max_resource_bytes, max_total_resource_bytes, external_resources)
    args = (source, max_profile_bytes, claim_id, evidence_index, selected["report"].copy_bytes(), max_report_bytes,
            resources, max_resource_bytes, max_total_resource_bytes)
    try:
        if equality:
            result = recompute_implementation_observation_equality(*args, **options)
        else:
            result = recompute_implementation_observation_pcm(*args, max_compared_frames, **options)
    except PcmComparisonUnavailableError as error:
        error.externally_supplied_resource_ids = externally_supplied
        error.package_identity = project.original.identify()
        raise
    return {**result, "externallySuppliedResourceIds": externally_supplied}


def _load_packaged_observation_resources(project, member_path, selected, max_resource_bytes, max_total_resource_bytes,
                                         external_resources):
    external = {} if external_resources is None else external_resources
    if external:
        unbound = {row["resourceId"] for row in selected if row["status"] == "unbound"}
        for resource_id in external:
            if resource_id not in unbound:
                raise SdkError("SDK.INVALID_ARGUMENT", f"External resource {resource_id} is not selected and unbound.")
    resources = {}
    externally_supplied = []
    remaining = max_total_resource_bytes
    for row in selected:
        resource_id = row["resourceId"]
        limit = min(max_resource_bytes, remaining)
        if row["status"] == "unbound" and resource_id in external:
            artifact = ByteSequence.capture(external[resource_id], limit)
            resources[resource_id] = artifact.copy_bytes()
            externally_supplied.append(resource_id)
        else:
            artifact = project.resolve_resource(member_path, "reproducibilityResource", resource_id)
            resources[resource_id] = artifact.copy_range(0, artifact.byte_length, limit)
        remaining -= artifact.byte_length
    return resources, tuple(externally_supplied)


def _select_observation_resources(source, max_profile_bytes, claim_id, evidence_index, report_source, max_report_bytes,
                                  include_dependencies, include_process_resources, include_observation_environment_resources):
    if any(type(option) is not bool for option in
           (include_dependencies, include_process_resources, include_observation_environment_resources)):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected boolean resource verification options.")
    inspected = inspect_implementation_profile_evidence(source, max_profile_bytes, claim_id, evidence_index,
                                                        report_source, max_report_bytes)
    if inspected["status"] != "observation-reference" or inspected["observedStatus"] not in ("met", "unmet"):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Binding verification requires an observation reported as met or unmet.")
    value = _object(parse_json(inspected["report"].copy_bytes(), require_number_round_trip=True), "/report")
    observation = next(row for row in value["observations"] if row["id"] == inspected["reference"]["recordId"])
    claim = next(row for row in value["claims"] if row["id"] == inspected["linkedClaimId"])
    _string(observation.get("observedAt"), "/report/observations/observedAt")
    _string(observation.get("observer"), "/report/observations/observer")
    observation_environment = None
    if inspected["basis"] != "human-decision" or "environmentId" in observation:
        environment_id = _id(observation.get("environmentId"), "/report/observations/environmentId")
        environments = [_object(row, "/report/environments") for row in _list(value.get("environments"), "/report/environments")]
        _unique((_id(row.get("id"), "/report/environments") for row in environments), "/report/environments")
        observation_environment = next((row for row in environments if row["id"] == environment_id), None)
        if observation_environment is None:
            raise SdkError("SDK.UNRESOLVED_RESOURCE", "Observation environment is absent from the report.")
    subject = _object(claim.get("subject"), "/report/claims/subject")
    subject_id = _id(subject.get("resourceId"), "/report/claims/subject/resourceId")
    reference_id = None
    if "reference" in claim:
        reference = _object(claim["reference"], "/report/claims/reference")
        reference_id = _id(reference.get("resourceId"), "/report/claims/reference/resourceId")
    required_path, evidence_path = "/report/claims/requiredResourceIds", "/report/observations/evidenceResourceIds"
    required_ids = _unique((_id(entry, required_path) for entry in _list(claim.get("requiredResourceIds"), required_path)),
                           required_path)
    evidence_ids = _unique((_id(entry, evidence_path) for entry in _list(observation.get("evidenceResourceIds"), evidence_path, 1)),
                           evidence_path)
    resources = [_object(row, "/report/resources") for row in _list(value.get("resources"), "/report/resources")]
    _unique((_id(row.get("id"), "/report/resources") for row in resources), "/report/resources")
    by_id = {row["id"]: row for row in resources}
    provenance = _inspect_process_references(value, claim, observation, by_id.keys())
    ids = dict.fromkeys((subject_id, *((reference_id,) if reference_id is not None else ()), *required_ids, *evidence_ids))
    criterion_path = "/report/claims/criterion"
    criterion = _object(claim.get("criterion"), criterion_path)
    kind = criterion.get("kind")
    external = None
    if kind == "identified-method":
        resource_id = _id(criterion.get("methodResourceId"), criterion_path + "/methodResourceId")
        unit = _string(criterion.get("resultUnit"), criterion_path + "/resultUnit")
        comparison, threshold = criterion.get("comparison"), criterion.get("threshold")
        if (comparison not in ("less-or-equal", "greater-or-equal", "equal")
                or type(threshold) is not float or not isfinite(threshold)):
            _invalid(criterion_path)
        external = {"kind": kind, "resourceId": resource_id, "resultUnit": unit,
                    "comparison": comparison, "threshold": threshold}
    elif kind == "human-protocol":
        if inspected["basis"] != "human-decision":
            _invalid("/report/observations/basis")
        resource_id = _id(criterion.get("protocolResourceId"), criterion_path + "/protocolResourceId")
        question = _string(criterion.get("question"), criterion_path + "/question")
        external = {"kind": kind, "resourceId": resource_id, "question": question}
    if external is not None:
        ids[external["resourceId"]] = None
    process_resource_ids = None
    if include_process_resources:
        process_resource_ids = tuple(dict.fromkeys(key for row in provenance or () for key in row["resourceIds"]))
        ids.update(dict.fromkeys(process_resource_ids))
    observation_environment_ids = None
    if include_observation_environment_resources:
        observation_environment_ids = (_environment_artifact_ids(observation_environment, by_id.keys())
                                       if observation_environment is not None else ())
        ids.update(dict.fromkeys(observation_environment_ids))
    direct_resource_ids = tuple(ids) if include_dependencies else None
    if include_dependencies:
        reachable = {}
        pending = list(ids)
        for resource_id in pending:
            resource = by_id.get(resource_id)
            if resource is None:
                raise SdkError("SDK.UNRESOLVED_RESOURCE", f"Report resource {resource_id} is absent.")
            reachable[resource_id] = resource
            path = "/report/resources/dependencies"
            for dependency in _list(resource.get("dependencies", []), path):
                target = _id(dependency, path)
                if target not in ids:
                    ids[target] = None
                    pending.append(target)
        _inspect_resource_dependencies(reachable, "SDK.INVALID_STRUCTURE")
    method_measurement = (_inspect_reported_method_measurement(observation, external, inspected["observedStatus"])
                          if kind == "identified-method" else None)
    for resource_id in ids:
        if resource_id not in by_id:
            raise SdkError("SDK.UNRESOLVED_RESOURCE", f"Report resource {resource_id} is absent.")
    scope = ("implementation-observation-transitive-bindings" if include_dependencies
             else "implementation-observation-direct-bindings")
    result = {**inspected, "scope": scope, "subjectId": subject_id,
            "referenceId": reference_id, "evidenceIds": evidence_ids,
            **({"externalCriterion": external} if external is not None else {}),
            **({"reportedMethodMeasurement": method_measurement} if method_measurement is not None else {}),
            **({"directResourceIds": direct_resource_ids} if include_dependencies else {}),
            **({"provenance": provenance} if provenance is not None else {}),
            **({"processResourceIds": process_resource_ids} if include_process_resources else {}),
            **({"observationEnvironmentResourceIds": observation_environment_ids}
               if include_observation_environment_resources else {})}
    return ids, by_id, result, criterion.get("kind")


def _environment_artifact_ids(environment, registered, path="/report/environments"):
    ids = dict.fromkeys(_references(environment.get("configurationResourceIds", []), registered,
                                   path + "/configurationResourceIds"))
    for field, artifacts in (("software", ("artifactResourceId",)),
                             ("randomStreams", ("seedResourceId", "initialStateResourceId"))):
        row_path = path + "/" + field
        source = environment.get(field) if field == "software" else environment.get(field, [])
        rows = [_object(row, row_path) for row in _list(source, row_path, int(field == "software"))]
        _unique((_id(row.get("id"), row_path) for row in rows), row_path)
        for i, row in enumerate(rows):
            pointer = f"{row_path}/{i}"
            if field == "software":
                ids.update(dict.fromkeys(_references(row.get("configurationResourceIds", []), registered,
                                                     pointer + "/configurationResourceIds")))
            for artifact in artifacts:
                if artifact in row:
                    key, = _references([row[artifact]], registered, pointer + "/" + artifact)
                    ids[key] = None
    return tuple(ids)


def _inspect_dependency_list(value, targets, path, check):
    entries = check(_list, value, path)
    resolved = {}

    def resolve(entry, pointer):
        key, = _references([entry], targets, pointer)
        if key in resolved:
            _invalid(pointer)
        return key

    for i, entry in enumerate(entries or ()):
        target = check(resolve, entry, f"{path}/{i}")
        if target is not None:
            resolved[target] = None
    return tuple(resolved), entries is not None and len(entries) == len(resolved)


def validate_reproducibility_graph(source: bytes | bytearray, max_bytes: int, max_findings: int | None = None) -> dict[str, object]:
    """Validate document-local declarations without selecting or executing an observation."""
    if max_findings is not None and (type(max_findings) is not int or not 1 <= max_findings <= MAX_SAFE_INTEGER):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a positive finding limit.")
    findings = []
    truncated = False

    def report_finding(error):
        nonlocal truncated
        if max_findings is None or error.diagnostic.code == "SDK.INVALID_ARGUMENT":
            raise error
        if len(findings) == max_findings:
            truncated = True
        else:
            findings.append({"code": error.diagnostic.code, "message": error.diagnostic.message,
                             "pointer": error.pointer or ""})
        return not truncated

    def check(operation, *args):
        if truncated:
            return None
        try:
            return operation(*args)
        except SdkError as error:
            report_finding(error)
            return None
    original = ByteSequence.capture(source, max_bytes)
    report = _object(parse_json(original.copy_bytes(), require_number_round_trip=True), "/report")
    if report.get("profile") != "OSTF-Reproducibility" or report.get("profileVersion") not in ("1.0.0", "1.1.0"):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected Reproducibility 1.0.0 or 1.1.0.")
    if report["profileVersion"] == "1.1.0" and _object(report.get("score"), "/report/score").get("formatVersion") != "6.0.0":
        raise SdkError("SDK.INVALID_STRUCTURE", "Reproducibility 1.1.0 requires a Score 6.0.0 pin.")

    def registry(field):
        path = "/report/" + field
        source = report.get(field) if field == "resources" else report.get(field, [])
        rows = [_object(row, path) for row in _list(source, path)]
        return dict(zip(_unique((_id(row.get("id"), path) for row in rows), path), rows))

    resources = registry("resources")
    resource_graph = {}
    resource_positions = {}
    for i, (key, row) in enumerate(resources.items()):
        dependencies, _ = _inspect_dependency_list(row.get("dependencies", []), resources,
                                                   f"/report/resources/{i}/dependencies", check)
        resource_graph[key] = {"dependencies": list(dependencies)}
        resource_positions[key] = i
    check(_inspect_resource_dependencies, resource_graph, "SDK.INVALID_STRUCTURE", "resource", report_finding,
          lambda key: f"/resources/{resource_positions[key]}/dependencies")
    environments = registry("environments")
    for i, environment in enumerate(environments.values()):
        check(_environment_artifact_ids, environment, resources, f"/report/environments/{i}")
    processes = registry("processes")
    provenance = check(_inspect_process_references, report, {"processIds": list(processes)}, {}, resources, check, report_finding)
    claims, observations = registry("claims"), registry("observations")
    for i, claim in enumerate(claims.values()):
        path = f"/report/claims/{i}"
        subject = check(_object, claim.get("subject"), path + "/subject")
        if subject is not None:
            check(_references, [subject.get("resourceId")], resources, path + "/subject/resourceId")
        if "reference" in claim:
            reference = check(_object, claim["reference"], path + "/reference")
            if reference is not None:
                check(_references, [reference.get("resourceId")], resources, path + "/reference/resourceId")
        check(_references, claim.get("requiredResourceIds"), resources, path + "/requiredResourceIds")
        criterion = check(_object, claim.get("criterion"), path + "/criterion")
        for kind, field in (("identified-method", "methodResourceId"), ("human-protocol", "protocolResourceId")):
            if criterion is not None and criterion.get("kind") == kind:
                check(_references, [criterion.get(field)], resources, path + "/criterion/" + field)
        if "processIds" in claim:
            check(_references, claim["processIds"], processes, path + "/processIds")
    for i, observation in enumerate(observations.values()):
        path = f"/report/observations/{i}"
        check(_references, [observation.get("claimId")], claims, path + "/claimId")
        for field, targets in (("processId", processes), ("environmentId", environments)):
            if field in observation:
                check(_references, [observation[field]], targets, path + "/" + field)
        if "evidenceResourceIds" in observation:
            check(_references, observation["evidenceResourceIds"], resources, path + "/evidenceResourceIds", 1)
    return {"original": original, "provenance": provenance, "resourceCount": len(resources),
            "environmentCount": len(environments), "claimCount": len(claims), "observationCount": len(observations),
            "findings": tuple(findings), "truncated": truncated}


def _inspect_process_references(report, claim, observation, resource_ids, check=None, report_cycle=None):
    if "processIds" not in claim and "processId" not in observation:
        return None
    if check is None:
        def check(operation, *args):
            return operation(*args)

    def index(source, path):
        rows = [_object(row, path) for row in _list(source, path)]
        return dict(zip(_unique((_id(row.get("id"), path) for row in rows), path), rows))

    path = "/report/processes"
    processes = index(report.get("processes", []), path)
    process_indices = {key: i for i, key in enumerate(processes)}
    environments = index(report.get("environments", []), "/report/environments")
    roots = _references(claim.get("processIds", []), processes, "/report/claims/processIds")
    pending = dict.fromkeys(roots)
    if "processId" in observation:
        pending[_id(observation["processId"], "/report/observations/processId")] = None
    queue = list(pending)
    graph, checked = {}, []
    for process_id in queue:
        process = processes.get(process_id)
        if process is None:
            raise SdkError("SDK.UNRESOLVED_RESOURCE", f"Report Process {process_id} is absent.")
        path = f"/report/processes/{process_indices[process_id]}"
        dependencies, complete = _inspect_dependency_list(process.get("dependsOnProcessIds", []), processes,
                                                          path + "/dependsOnProcessIds", check)
        for dependency in dependencies:
            if dependency not in pending:
                pending[dependency] = None
                queue.append(dependency)
        graph[process_id] = {"dependencies": list(dependencies)}

        def inspect_row():
            environment_id = _id(process.get("environmentId"), path + "/environmentId")
            environment = environments.get(environment_id)
            if environment is None:
                raise SdkError("SDK.UNRESOLVED_RESOURCE", f"Process environment {environment_id} is absent.",
                               pointer=path[7:] + "/environmentId")
            software = index(environment.get("software"), "/report/environments/software")
            streams = index(environment.get("randomStreams", []), "/report/environments/randomStreams")
            software_id, = _references([process.get("softwareId")], software, path + "/softwareId")
            stream_ids = _references(process.get("randomStreamIds", []), streams, path + "/randomStreamIds")
            bindings = {}
            for field in ("inputResourceIds", "outputResourceIds", "stateBeforeResourceIds", "stateAfterResourceIds"):
                values = process.get(field) if field in ("inputResourceIds", "outputResourceIds") else process.get(field, [])
                for key in _references(values, resource_ids, path + "/" + field):
                    bindings[key] = None
            if "parameterResourceId" in process:
                parameter, = _references([process["parameterResourceId"]], resource_ids, path + "/parameterResourceId")
                bindings[parameter] = None
            implementation = software[software_id]
            for row in (environment, implementation):
                for key in _references(row.get("configurationResourceIds", []), resource_ids,
                                       "/report/environments/configurationResourceIds"):
                    bindings[key] = None
            if "artifactResourceId" in implementation:
                artifact, = _references([implementation["artifactResourceId"]], resource_ids,
                                        "/report/environments/software/artifactResourceId")
                bindings[artifact] = None
            for stream_id in stream_ids:
                stream = streams[stream_id]
                for field in ("seedResourceId", "initialStateResourceId"):
                    if field in stream:
                        key, = _references([stream[field]], resource_ids, "/report/environments/randomStreams/" + field)
                        bindings[key] = None
            return {"processId": process_id, "environmentId": environment_id, "softwareId": software_id,
                    "streamIds": stream_ids, "dependencies": dependencies, "resourceIds": tuple(bindings)}

        row = check(inspect_row)
        if row is not None and complete:
            checked.append(row)
    check(_inspect_resource_dependencies, graph, "SDK.INVALID_STRUCTURE", "Process", report_cycle)
    return tuple(checked)


def _inspect_reported_method_measurement(observation, criterion, status):
    if "measurements" not in observation:
        return {"status": "missing"}
    measurements = observation["measurements"]
    if (not isinstance(measurements, list) or not measurements
            or any(not isinstance(row, dict) or not isinstance(row.get("metric"), str) for row in measurements)):
        return {"status": "invalid"}
    matches = [row for row in measurements if row["metric"] == "identified-method"]
    if not matches:
        return {"status": "missing"}
    if len(matches) > 1:
        return {"status": "ambiguous"}
    measurement = matches[0]
    value = measurement.get("value")
    if measurement.get("unit") != criterion["resultUnit"] or type(value) is not float or not isfinite(value):
        return {"status": "invalid"}
    comparison, threshold = criterion["comparison"], criterion["threshold"]
    if comparison == "equal":
        meets = value == threshold
    elif comparison == "less-or-equal":
        meets = value <= threshold
    else:
        meets = value >= threshold
    return {"status": "match" if ("met" if meets else "unmet") == status else "mismatch", "reportedValue": value}


def _select_equality_operand(original, descriptor, criterion):
    path = "/report/claims/selector"
    if criterion == "bytes-equal":
        if "selector" not in descriptor:
            return original.copy_bytes()
        selector = _object(descriptor["selector"], path)
        if selector.get("kind") != "byte-range":
            raise SdkError("SDK.UNSUPPORTED_FORMAT", "Byte equality requires whole bytes or a byte range.")
        span = _object(selector.get("range"), path)
        offset, length = span.get("offset"), span.get("length")
        if (type(offset) is not float or not offset.is_integer() or not 0 <= offset <= MAX_SAFE_INTEGER
                or type(length) is not float or not length.is_integer() or not 1 <= length <= MAX_SAFE_INTEGER):
            _invalid(path)
        if length > original.byte_length - offset:
            raise SdkError("SDK.UNRESOLVED_RESOURCE", "Byte range exceeds the bound resource.")
        return original.copy_range(int(offset), int(length), original.byte_length)
    value = parse_json(original.copy_bytes(), require_number_round_trip=True)
    pending = [value]
    while pending:
        item = pending.pop()
        if ((isinstance(item, str) and re.search(r"[\ud800-\udfff]", item))
                or (type(item) is float and not isfinite(item))):
            raise SdkError("SDK.INVALID_JSON", "JSON equality requires Unicode scalar strings and finite numbers.")
        if isinstance(item, dict):
            pending.extend(item)
            pending.extend(item.values())
        elif isinstance(item, list):
            pending.extend(item)
    if "selector" not in descriptor:
        return value
    selector = _object(descriptor["selector"], path)
    kind = selector.get("kind")
    if kind not in ("json-pointer", "local-id"):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "JSON equality requires a whole value, JSON Pointer or local ID.")
    pointer = selector.get("pointer" if kind == "json-pointer" else "collectionPointer")
    if not isinstance(pointer, str) or (pointer != "" and not pointer.startswith("/")) or re.search(r"~(?:[^01]|$)", pointer):
        _invalid(path)
    missing = object()
    selected = _resolve_pointer(value, pointer, missing)
    if kind == "json-pointer":
        if selected is missing:
            raise SdkError("SDK.UNRESOLVED_RESOURCE", "JSON Pointer target is absent.")
        return selected
    record_id = _id(selector.get("id"), path)
    matches = [row for row in selected if isinstance(row, dict) and row.get("id") == record_id] if isinstance(selected, list) else []
    if len(matches) != 1:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "Local ID must select exactly one JSON record.")
    return matches[0]


def _inspect_measurement(observation, criterion, computed_value, domain=None):
    if "measurements" not in observation:
        return {"status": "missing"}
    measurements = observation["measurements"]
    if (not isinstance(measurements, list) or not measurements
            or any(not isinstance(row, dict) or not isinstance(row.get("metric"), str) for row in measurements)):
        return {"status": "invalid"}
    matching = [row for row in measurements if row["metric"] == criterion]
    if not matching:
        return {"status": "missing"}
    if len(matching) > 1:
        return {"status": "ambiguous"}
    measurement = matching[0]
    reported_value = measurement.get("value")
    if domain is not None:
        frames, channels = measurement.get("comparedFrames"), measurement.get("comparedChannels")
        if (measurement.get("unit") != "normalized-linear-amplitude"
                or type(reported_value) is not float or not isfinite(reported_value) or reported_value < 0
                or type(frames) is not float or not 1 <= frames <= MAX_SAFE_INTEGER or not frames.is_integer()
                or type(channels) is not float or channels not in (1, 2)):
            return {"status": "invalid"}
        matches = (frames, channels) == domain and reported_value == computed_value
        return {"status": "match" if matches else "mismatch", "reportedValue": reported_value,
                "reportedFrames": int(frames), "reportedChannels": int(channels)}
    if measurement.get("unit") != "boolean" or type(reported_value) is not bool:
        return {"status": "invalid"}
    return {"status": "match" if reported_value == computed_value else "mismatch", "reportedValue": reported_value}


def recompute_implementation_observation_equality(
    source: bytes | bytearray, max_profile_bytes: int, claim_id: str, evidence_index: int,
    report_source: bytes | bytearray, max_report_bytes: int, supplied_resources: dict[str, bytes | bytearray],
    max_resource_bytes: int, max_total_resource_bytes: int,
    *, include_dependencies: bool = False, include_process_resources: bool = False,
    include_observation_environment_resources: bool = False,
) -> dict[str, object]:
    """Recompute a native equality criterion over verified resource bindings."""
    verified = verify_implementation_observation_bindings(source, max_profile_bytes, claim_id, evidence_index,
                                                          report_source, max_report_bytes, supplied_resources,
                                                          max_resource_bytes, max_total_resource_bytes,
                                                          include_dependencies=include_dependencies,
                                                          include_process_resources=include_process_resources,
                                                          include_observation_environment_resources=
                                                          include_observation_environment_resources)
    report = _object(parse_json(verified["report"].copy_bytes(), require_number_round_trip=True), "/report")
    claim = next(row for row in report["claims"] if row["id"] == verified["linkedClaimId"])
    criterion = _object(claim.get("criterion"), "/report/claims/criterion").get("kind")
    if criterion not in ("bytes-equal", "json-value-equal"):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "This operation supports native byte and JSON equality only.")
    resources = {row["resourceId"]: row["original"] for row in verified["bindings"]}
    if verified["referenceId"] is None and (criterion != "bytes-equal" or claim.get("kind") != "preserved-result"):
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "The equality criterion requires a comparison reference.")
    equal = _compare_equality_selection(_object(claim.get("subject"), "/report/claims/subject"),
                                        None if verified["referenceId"] is None else _object(claim.get("reference"), "/report/claims/reference"),
                                        criterion, resources)
    computed_status = "met" if equal else "unmet"
    observation = next(row for row in report["observations"] if row["id"] == verified["reference"]["recordId"])
    return {**verified, "scope": "implementation-observation-equality", "criterion": criterion, "equal": equal,
            "computedStatus": computed_status, "matchesReportedStatus": computed_status == verified["observedStatus"],
            "measurementConsistency": _inspect_measurement(observation, criterion, equal)}


def _compare_equality_selection(subject, reference, criterion, resources):
    left = _select_equality_operand(resources[subject["resourceId"]], subject, criterion)
    if reference is None:
        return True  # Caller verified the complete subject identity before selecting a range.
    right = _select_equality_operand(resources[reference["resourceId"]], reference, criterion)
    return left == right if criterion == "bytes-equal" else _equal_json(left, right)


def record_packaged_equality_observation(project: OstfpInspection, claim_id: str, actor: dict, max_total_resource_bytes: int) -> dict:
    """Execute an unconditional fixed Reproducibility equality claim against its local Manifest bindings."""
    _id(claim_id, "/claimId")
    actor = _object(actor, "/actor")
    observation_id = _id(actor.get("observationId"), "/observationId")
    environment_id = _id(actor.get("environmentId"), "/environmentId")
    observer = _string(actor.get("observer"), "/observer")
    platform = {key: _string(actor.get(key), "/" + key) for key in ("operatingSystem", "architecture")}
    if type(max_total_resource_bytes) is not int or not 0 <= max_total_resource_bytes <= MAX_SAFE_INTEGER:
        raise SdkError("SDK.INVALID_ARGUMENT", "Invalid combined resource byte limit.")
    inventory = inspect_ostfp_host_inventory(project)
    member = next((doc for doc in inventory["documents"] if doc["role"] == "reproducibility"), None)
    if member is None:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "No active Reproducibility document.")
    if inventory["packageVersion"] != "1.4.0" or member["family"] != "OSTF-Reproducibility" or member["version"] != "1.0.0":
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected fixed OSTFP 1.4 with Reproducibility 1.0.")
    report = _object(parse_json(project.read_member(member["path"]).copy_bytes(), require_number_round_trip=True), "/report")

    def registry(key):
        path = "/report/" + key
        items = [_object(item, path) for item in _list(report.get(key), path)]
        keys = _unique((_id(row.get("id"), path) for row in items), path)
        return dict(zip(keys, items))

    if observation_id in registry("observations") or environment_id in registry("environments"):
        raise SdkError("SDK.INVALID_ARGUMENT", "Supply fresh observation and environment IDs.")
    claim = registry("claims").get(claim_id)
    if claim is None:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "Missing Reproducibility claim.")
    criterion = _object(claim.get("criterion"), "/report/claims/criterion").get("kind")
    if (criterion, claim.get("kind")) not in (("bytes-equal", "preserved-result"), ("json-value-equal", "semantic-equivalence")):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected a preservation or JSON equivalence claim.")
    if (_list(claim.get("conditions"), "/report/claims/conditions")
            or any(_list(claim.get(k, []), "/report/claims/" + k) for k in ("processIds", "environmentIds", "generationLinks"))
            or any(_object(row.get("extensions", {}), "/report/extensions") for row in (report, claim))):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Additional conditions, provenance or extensions require independent review.")
    resources = registry("resources")
    subject = _object(claim.get("subject"), "/report/claims/subject")
    reference = _object(claim["reference"], "/report/claims/reference") if "reference" in claim else None
    if criterion == "json-value-equal" and reference is None:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "Missing JSON reference.")
    operand_ids = [_id(subject.get("resourceId"), "/report/claims/subject/resourceId")]
    if reference is not None:
        operand_ids.append(_id(reference.get("resourceId"), "/report/claims/reference/resourceId"))
    required = _references(claim.get("requiredResourceIds"), resources, "/report/claims/requiredResourceIds")
    evidence_ids = list(dict.fromkeys([*operand_ids, *required]))
    remaining, operands = max_total_resource_bytes, {}
    for resource_id in evidence_ids:
        resource = resources.get(resource_id)
        if resource is None:
            raise SdkError("SDK.UNRESOLVED_RESOURCE", "Missing comparison resource.")
        if _list(resource.get("dependencies", []), "/report/resources/dependencies") or _object(resource.get("extensions", {}), "/report/resources/extensions"):
            raise SdkError("SDK.UNSUPPORTED_FORMAT", "Resource dependencies and extensions require independent review.")
        original = project.resolve_resource(member["path"], "reproducibilityResource", resource_id)
        if original.byte_length > remaining:
            raise SdkError("SDK.RESOURCE_LIMIT", "Combined comparison resource limit exceeded.")
        remaining -= original.byte_length
        identity = original.identify()
        if identity.sha256 != resource.get("sha256") or identity.byte_length != resource.get("byteLength"):
            raise SdkError("SDK.STALE_ARTIFACT", "Comparison resource identity changed.")
        operands[resource_id] = original
    equal = _compare_equality_selection(subject, reference, criterion, operands)
    environment = dict(id=environment_id, software=[dict(id="ostf-sdk-python", name="OSTF Python SDK", version=SDK_VERSION)],
                       platform=platform, limitations=[])
    observation = dict(id=observation_id, claimId=claim_id, status="met" if equal else "unmet", basis="independent-evaluation",
                       observedAt=datetime.now(timezone.utc).isoformat(timespec="milliseconds"), observer=observer,
                       environmentId=environment_id, evidenceResourceIds=evidence_ids,
                       measurements=[dict(metric=criterion, value=equal, unit="boolean")],
                       details="Compared the selected Manifest-bound resource bytes under the declared criterion.")
    return dict(archiveIdentity=inventory["identity"], reportSha256=member["sha256"], path=member["path"],
                environment=environment, observation=observation)


PCM_WAVE_S16LE_DECODER = "ostf-sdk-riff-wave-s16le-v1"
PCM_WAVE_S24LE_DECODER = "ostf-sdk-riff-wave-s24le-v1"


def _pcm_frame_window(window, total, path):
    if window is None:
        return 0, total
    value = _object(window, path)
    start, count = value.get("startFrame"), value.get("frameCount")
    if (type(start) is not float or not start.is_integer() or not 0 <= start <= MAX_SAFE_INTEGER
            or type(count) is not float or not count.is_integer() or not 1 <= count <= MAX_SAFE_INTEGER):
        _invalid(path)
    if count > total - start:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "PCM frame window exceeds the bound resource.", pointer=path[7:])
    return int(start), int(count)


class PcmComparisonUnavailableError(SdkError):
    """A comparison mismatch after the evidence and both PCM operands were verified."""

    def __init__(self, message, verified_evidence, field, subject, reference):
        super().__init__("SDK.UNSUPPORTED_FORMAT", message)
        self.verified_evidence = verified_evidence
        self.mismatch = {"field": field, "subject": subject, "reference": reference}
        self.externally_supplied_resource_ids: tuple[str, ...] = ()
        self.package_identity = None

    def to_audit_record(self, *, include_package_identity: bool = True) -> dict[str, object]:
        """Describe this local check without embedding original report or resource bytes."""
        evidence = self.verified_evidence
        return {
            "kind": "ostf-sdk-pcm-comparison-audit",
            "version": 1,
            "comparison": "unavailable",
            "reportIdentity": evidence["reportIdentity"].as_dict(),
            **({"packageIdentity": self.package_identity.as_dict()}
               if include_package_identity and self.package_identity is not None else {}),
            "observationId": evidence["reference"]["recordId"],
            "claimId": evidence["linkedClaimId"],
            "reportedStatus": evidence["observedStatus"],
            "reportedBasis": evidence["basis"],
            "evidenceScope": {
                "includeDependencies": "directResourceIds" in evidence,
                "includeProcessResources": "processResourceIds" in evidence,
                "includeObservationEnvironmentResources": "observationEnvironmentResourceIds" in evidence,
            },
            "diagnostic": {"code": self.diagnostic.code, "message": self.diagnostic.message},
            "mismatch": dict(self.mismatch),
            "verifiedResources": [{"resourceId": row["resourceId"], "identity": row["identity"].as_dict()}
                                  for row in evidence["bindings"]],
            "externallySuppliedResourceIds": list(self.externally_supplied_resource_ids),
        }


def _inspect_pcm_audit_declarations(audit, report):
    record = _object(audit, "/audit")
    if (record.get("kind") != "ostf-sdk-pcm-comparison-audit" or type(record.get("version")) not in (int, float)
            or record["version"] != 1 or record.get("comparison") != "unavailable"):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected a version 1 PCM comparison audit.")
    report_identity = report.identify()
    pin = _object(record.get("reportIdentity"), "/audit/reportIdentity")
    if pin.get("sha256") != report_identity.sha256 or pin.get("byteLength") != report_identity.byte_length:
        raise SdkError("SDK.STALE_ARTIFACT", "Report bytes differ from the audit identity.")
    value = _object(parse_json(report.copy_bytes(), require_number_round_trip=True), "/report")
    if value.get("profile") != "OSTF-Reproducibility" or value.get("profileVersion") != "1.0.0":
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected Reproducibility 1.0.0.")
    observation_id = _id(record.get("observationId"), "/audit/observationId")
    claim_id = _id(record.get("claimId"), "/audit/claimId")
    observations = [_object(row, "/report/observations") for row in _list(value.get("observations"), "/report/observations")]
    matches = [row for row in observations if row.get("id") == observation_id]
    if (len(matches) != 1 or matches[0].get("claimId") != claim_id
            or matches[0].get("status") != record.get("reportedStatus") or matches[0].get("basis") != record.get("reportedBasis")):
        raise SdkError("SDK.STALE_ARTIFACT", "Audit observation metadata differs from the pinned report.")
    resources = [_object(row, "/report/resources") for row in _list(value.get("resources"), "/report/resources")]
    registry = dict(zip(_unique((_id(row.get("id"), "/report/resources") for row in resources), "/report/resources"), resources))
    path = "/audit/verifiedResources"
    listed = [_object(row, path) for row in _list(record.get("verifiedResources"), path, 1)]
    keys = _unique((_id(row.get("resourceId"), path) for row in listed), path)
    entries = []
    for resource_id, row in zip(keys, listed):
        declared = registry.get(resource_id)
        if declared is None:
            raise SdkError("SDK.UNRESOLVED_RESOURCE", f"Audit resource {resource_id} is unavailable.")
        identity = _object(row.get("identity"), path + "/identity")
        digest, length = identity.get("sha256"), identity.get("byteLength")
        if (not isinstance(digest, str) or not re.fullmatch(r"[0-9a-f]{64}", digest)
                or type(length) not in (int, float) or not 0 <= length <= MAX_SAFE_INTEGER or int(length) != length):
            _invalid(path + "/identity")
        if digest != declared.get("sha256") or length != declared.get("byteLength"):
            raise SdkError("SDK.STALE_ARTIFACT", f"Audit resource {resource_id} identity does not match.")
        entries.append((resource_id, identity))
    return record, report_identity, observation_id, claim_id, entries


def verify_pcm_audit_record(
    audit: object, report_source: bytes | bytearray, max_report_bytes: int,
    supplied_resources: dict[str, bytes | bytearray], max_resource_bytes: int, max_total_resource_bytes: int,
) -> dict[str, object]:
    """Recheck the report and the resources explicitly listed in a version 1 local audit."""
    if any(type(limit) is not int or not 0 <= limit <= MAX_SAFE_INTEGER
           for limit in (max_resource_bytes, max_total_resource_bytes)):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected nonnegative resource byte limits.")
    _, report_identity, observation_id, claim_id, entries = _inspect_pcm_audit_declarations(
        audit, ByteSequence.capture(report_source, max_report_bytes))
    remaining = max_total_resource_bytes
    verified_resources = []
    for resource_id, expected in entries:
        supplied = supplied_resources.get(resource_id)
        if supplied is None:
            raise SdkError("SDK.UNRESOLVED_RESOURCE", f"Audit resource {resource_id} is unavailable.")
        original = ByteSequence.capture(supplied, min(remaining, max_resource_bytes))
        remaining -= original.byte_length
        identity = original.identify()
        if identity.sha256 != expected["sha256"] or identity.byte_length != expected["byteLength"]:
            raise SdkError("SDK.STALE_ARTIFACT", f"Audit resource {resource_id} identity does not match.")
        verified_resources.append({"resourceId": resource_id, "identity": identity})
    return {"scope": "pcm-audit-listed-identities", "reportIdentity": report_identity, "observationId": observation_id,
            "claimId": claim_id, "verifiedResources": tuple(verified_resources)}


def verify_packaged_pcm_audit_origins(audit: object, project: OstfpInspection, member_path: str,
                                      max_report_bytes: int) -> dict[str, object]:
    """Recheck the saved package/external classification of the listed resources."""
    if member_path in project.opaque_document_paths:
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected a native Reproducibility companion.")
    member = project.read_member(member_path)
    report = ByteSequence.capture(member.copy_range(0, member.byte_length, max_report_bytes), max_report_bytes)
    record, report_identity, observation_id, claim_id, entries = _inspect_pcm_audit_declarations(audit, report)
    package_identity = None
    if "packageIdentity" in record:
        expected = _object(record["packageIdentity"], "/audit/packageIdentity")
        package_identity = project.original.identify()
        if expected.get("sha256") != package_identity.sha256 or expected.get("byteLength") != package_identity.byte_length:
            raise SdkError("SDK.STALE_ARTIFACT", "Package bytes differ from the audit identity.")
    targets = {resource_id for resource_id, _ in entries}
    external = set(_references(record.get("externallySuppliedResourceIds"), targets, "/audit/externallySuppliedResourceIds"))
    resources = []
    for resource_id, _ in entries:
        try:
            project.resolve_resource(member_path, "reproducibilityResource", resource_id)
            bound = True
        except SdkError as error:
            if error.diagnostic.code != "SDK.UNRESOLVED_RESOURCE":
                raise
            bound = False
        if bound == (resource_id in external):
            raise SdkError("SDK.STALE_ARTIFACT", f"Audit resource {resource_id} origin differs from its Manifest binding.")
        resources.append({"resourceId": resource_id, "status": "bound" if bound else "unbound"})
    return {"scope": "pcm-audit-package-origins", "memberPath": member_path, "reportIdentity": report_identity,
            "observationId": observation_id, "claimId": claim_id, "resources": tuple(resources),
            **({"packageIdentity": package_identity} if package_identity is not None else {})}


def verify_packaged_pcm_audit(
    audit: object, source: bytes | bytearray, max_profile_bytes: int, claim_id: str, evidence_index: int,
    project: OstfpInspection, member_path: str, max_report_bytes: int, max_resource_bytes: int,
    max_total_resource_bytes: int, *, external_resources: dict[str, bytes | bytearray] | None = None,
    include_dependencies: bool | None = None, include_process_resources: bool | None = None,
    include_observation_environment_resources: bool | None = None,
) -> dict[str, object]:
    """Verify archive pins, provenance, and selected evidence bytes without rerunning the comparison."""
    if any(type(limit) is not int or not 0 <= limit <= MAX_SAFE_INTEGER
           for limit in (max_resource_bytes, max_total_resource_bytes)):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected nonnegative resource byte limits.")
    origins = verify_packaged_pcm_audit_origins(audit, project, member_path, max_report_bytes)
    resources, _ = _load_packaged_observation_resources(project, member_path, origins["resources"],
                                                       max_resource_bytes, max_total_resource_bytes, external_resources)
    member = project.read_member(member_path)
    verified = verify_pcm_audit_scope(audit, source, max_profile_bytes, claim_id, evidence_index,
        member.copy_range(0, member.byte_length, max_report_bytes), max_report_bytes, resources,
        max_resource_bytes, max_total_resource_bytes, include_dependencies=include_dependencies,
        include_process_resources=include_process_resources,
        include_observation_environment_resources=include_observation_environment_resources)
    return {**verified, "scope": "pcm-audit-package-evidence", "origins": origins}


def verify_pcm_audit_scope(
    audit: object, source: bytes | bytearray, max_profile_bytes: int, claim_id: str, evidence_index: int,
    report_source: bytes | bytearray, max_report_bytes: int, supplied_resources: dict[str, bytes | bytearray],
    max_resource_bytes: int, max_total_resource_bytes: int, *, include_dependencies: bool | None = None,
    include_process_resources: bool | None = None, include_observation_environment_resources: bool | None = None,
) -> dict[str, object]:
    """Recheck all evidence required by the caller's selected observation scope."""
    record = _object(audit, "/audit")
    declared = _object(record["evidenceScope"], "/audit/evidenceScope") if "evidenceScope" in record else None

    def option(key, requested):
        if requested is not None and type(requested) is not bool:
            raise SdkError("SDK.INVALID_ARGUMENT", "Expected boolean resource verification options.")
        if declared is None:
            return requested if requested is not None else False
        saved = declared.get(key)
        if type(saved) is not bool:
            _invalid("/audit/evidenceScope/" + key)
        if requested is not None and requested != saved:
            raise SdkError("SDK.INVALID_ARGUMENT", f"Requested scope differs from audit evidenceScope.{key}.")
        return saved

    evidence_scope = {
        "includeDependencies": option("includeDependencies", include_dependencies),
        "includeProcessResources": option("includeProcessResources", include_process_resources),
        "includeObservationEnvironmentResources": option("includeObservationEnvironmentResources",
                                                        include_observation_environment_resources),
    }
    ids, _, selected, criterion_kind = _select_observation_resources(
        source, max_profile_bytes, claim_id, evidence_index, report_source, max_report_bytes, *evidence_scope.values(),
    )
    if criterion_kind not in ("pcm-max-absolute-error", "pcm-root-mean-square-error"):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected a selected PCM observation.")
    verified = verify_pcm_audit_record(audit, selected["report"].copy_bytes(), max_report_bytes, supplied_resources,
                                       max_resource_bytes, max_total_resource_bytes)
    if (verified["observationId"] != selected["reference"]["recordId"]
            or verified["claimId"] != selected["linkedClaimId"]):
        raise SdkError("SDK.STALE_ARTIFACT", "Audit observation differs from the selected profile evidence.")
    audited = dict.fromkeys(row["resourceId"] for row in verified["verifiedResources"])
    for resource_id in ids:
        if resource_id not in audited:
            raise SdkError("SDK.UNRESOLVED_RESOURCE", f"Audit omits selected resource {resource_id}.")
    for resource_id in audited:
        if resource_id not in ids:
            raise SdkError("SDK.INVALID_STRUCTURE", f"Audit includes out-of-scope resource {resource_id}.")
    return {**verified, "scope": "pcm-audit-selected-identities", "evidenceScope": evidence_scope}


def recompute_implementation_observation_pcm(
    source: bytes | bytearray, max_profile_bytes: int, claim_id: str, evidence_index: int,
    report_source: bytes | bytearray, max_report_bytes: int, supplied_resources: dict[str, bytes | bytearray],
    max_resource_bytes: int, max_total_resource_bytes: int, max_compared_frames: int,
    *, include_dependencies: bool = False, include_process_resources: bool = False,
    include_observation_environment_resources: bool = False,
) -> dict[str, object]:
    """Compare normalized samples from bound signed 16- or 24-bit WAVE recordings."""
    if type(max_compared_frames) is not int or not 1 <= max_compared_frames <= MAX_SAFE_INTEGER:
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a positive compared frame limit.")
    verified = verify_implementation_observation_bindings(source, max_profile_bytes, claim_id, evidence_index,
                                                          report_source, max_report_bytes, supplied_resources,
                                                          max_resource_bytes, max_total_resource_bytes,
                                                          include_dependencies=include_dependencies,
                                                          include_process_resources=include_process_resources,
                                                          include_observation_environment_resources=
                                                          include_observation_environment_resources)
    report = _object(parse_json(verified["report"].copy_bytes(), require_number_round_trip=True), "/report")
    claim = next(row for row in report["claims"] if row["id"] == verified["linkedClaimId"])
    criterion = _object(claim.get("criterion"), "/report/claims/criterion")
    kind, tolerance = criterion.get("kind"), criterion.get("tolerance")
    if kind not in ("pcm-max-absolute-error", "pcm-root-mean-square-error"):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "This operation supports native PCM error criteria only.")
    if criterion.get("alignment") != "none" or type(tolerance) is not float or not isfinite(tolerance) or tolerance < 0:
        _invalid("/report/claims/criterion")
    if verified["referenceId"] is None:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "PCM comparison requires a reference resource.")
    subject = _object(claim.get("subject"), "/report/claims/subject")
    reference = _object(claim.get("reference"), "/report/claims/reference")
    if (("selector" in subject) != ("selector" in reference)
            or ("window" in criterion and "selector" in subject)):
        _invalid("/report/claims/window")
    if "window" in criterion and criterion["window"] is None:
        _invalid("/report/claims/window")

    claim_index = report["claims"].index(claim)

    def read(resource_id, operand, role):
        original = next(row["original"] for row in verified["bindings"] if row["resourceId"] == resource_id)
        descriptor = next(row for row in report["resources"] if row["id"] == resource_id)
        declared = _object(descriptor.get("decodedAudio"), "/report/resources/decodedAudio")
        wave = _inspect_pcm_wave(original)
        if (wave is None or (wave[3], declared.get("decoderDescription")) not in
                ((16, PCM_WAVE_S16LE_DECODER), (24, PCM_WAVE_S24LE_DECODER))
                or declared.get("sampleConvention") != "normalized-linear-amplitude"):
            raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected the declared signed 16- or 24-bit RIFF/WAVE decoder to match the recording.")
        frame_count, channels, rate, bits, offset = wave
        width = bits // 8
        if (frame_count <= 0 or rate > 768000 or any(type(declared.get(key)) is not float or declared[key] != actual
                for key, actual in (("sampleRateHz", rate), ("audioChannels", channels), ("frameCount", frame_count)))):
            raise SdkError("SDK.STALE_ARTIFACT", "Decoded PCM metadata differs from the bound WAVE bytes.")
        requested = criterion.get("window")
        path = f"/report/claims/{claim_index}/criterion/window"
        if "selector" in operand:
            selector = _object(operand["selector"], "/report/claims/selector")
            if selector.get("kind") != "audio-frames":
                raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected an audio-frame selector.")
            if selector.get("window") is None:
                _invalid("/report/claims/selector/window")
            requested = selector["window"]
            path = f"/report/claims/{claim_index}/{role}/selector/window"
        start, selected_count = _pcm_frame_window(requested, frame_count, path)
        return original, rate, channels, selected_count, offset + start * channels * width, width

    first, rate, channels, frames, first_offset, first_width = read(verified["subjectId"], subject, "subject")
    second, second_rate, second_channels, second_frames, second_offset, second_width = read(verified["referenceId"], reference, "reference")
    if rate != second_rate:
        raise PcmComparisonUnavailableError(f"PCM sample rates differ: subject {rate} Hz, reference {second_rate} Hz.",
                                            verified, "sampleRateHz", rate, second_rate)
    if channels != second_channels:
        raise PcmComparisonUnavailableError(f"PCM channel counts differ: subject {channels}, reference {second_channels}.",
                                            verified, "audioChannels", channels, second_channels)
    if frames != second_frames:
        raise PcmComparisonUnavailableError(f"PCM selected frame counts differ: subject {frames}, reference {second_frames}.",
                                            verified, "comparedFrames", frames, second_frames)
    if frames > max_compared_frames:
        raise SdkError("SDK.RESOURCE_LIMIT", "PCM comparison exceeds its frame limit.")

    def samples(source, offset, width):
        data = source.copy_range(offset, frames * channels * width, max_resource_bytes)
        values = _signed_wave_pcm_samples(data, width * 8)
        if width == 2:
            return (value * 256 for value in values)
        return values

    first_samples = samples(first, first_offset, first_width)
    second_samples = samples(second, second_offset, second_width)
    # Accumulate on the common 24-bit integer scale so quiet samples survive loud ones.
    differences = (a - b for a, b in zip(first_samples, second_samples, strict=True))
    if kind == "pcm-max-absolute-error":
        computed = max(abs(delta) for delta in differences) / 8388608
    else:
        squares = sum(delta * delta for delta in differences)
        computed = sqrt(float(squares) / (frames * channels)) / 8388608
    computed_status = "met" if computed <= tolerance else "unmet"
    observation = next(row for row in report["observations"] if row["id"] == verified["reference"]["recordId"])
    return {**verified, "scope": "implementation-observation-pcm", "criterion": kind,
            "computedValue": computed, "unit": "normalized-linear-amplitude", "comparedFrames": frames,
            "comparedChannels": channels, "sampleRateHz": rate, "computedStatus": computed_status,
            "matchesReportedStatus": computed_status == verified["observedStatus"],
            "measurementConsistency": _inspect_measurement(observation, kind, computed, (frames, channels))}


def _offer_requirements(request):
    request = _object(request, "/request")
    return (_list(request.get("requirements"), "/request/requirements", 1),
            _inspect_limits(request.get("limits", {}), "/request/limits"))


def _offer_work_budget():
    remaining = 1_000_000

    def spend(count):
        nonlocal remaining
        remaining -= count
        if remaining < 0:
            raise SdkError("SDK.RESOURCE_LIMIT", "Implementation Profile matching budget exceeded.")

    return spend


def check_implementation_offer(source: bytes | bytearray, max_byte_length: int, offer_id: str,
                               request: dict[str, object]) -> dict[str, object]:
    """Compare declared conditions for one explicitly named offer."""
    profile = inspect_implementation_profile(source, max_byte_length)
    requested_id = _id(offer_id, "/offerId")
    offer = next((row for row in profile["offers"] if row["id"] == requested_id), None)
    if offer is None:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "The requested Implementation Profile offer does not exist.")
    return _assess_offer(profile, offer, _offer_requirements(request), _offer_work_budget(),
                         _dependency_locations(profile))


def select_offer(source: bytes | bytearray, max_byte_length: int, request: dict[str, object]) -> dict[str, object]:
    """Choose the first fully matched declaration in document order."""
    profile = inspect_implementation_profile(source, max_byte_length)
    requirements = _offer_requirements(request)
    spend = _offer_work_budget()
    locations = _dependency_locations(profile)
    assessments = []
    selected_id = None
    for offer in profile["offers"]:
        result = _assess_offer(profile, offer, requirements, spend, locations)
        assessments.append({"offerId": offer["id"], "status": result["status"], "findings": result["findings"]})
        if result["status"] == "declared-match":
            selected_id = offer["id"]
            break
    return {"scope": "implementation-offer-selection", "original": profile["original"],
            "selectedOfferId": selected_id, "assessments": tuple(assessments)}


def _dependency_locations(profile):
    return {dependency["id"]: f"/dependencies/{index}/availability"
            for index, dependency in enumerate(profile["dependencies"])}


def _assess_offer(profile, offer, request, spend, locations):
    requirements, requested_limits = request
    spend(1 + len(requirements) + len(profile["claims"]) + len(offer["claimIds"]) + len(offer["requiredDependencies"]))
    selected = set(offer["claimIds"])
    declared = {}
    for claim in profile["claims"]:
        if claim["id"] not in selected:
            continue
        for family in claim["families"]:
            for version in family["versions"]:
                for action in claim["actions"]:
                    spend(1 + len(claim["featureIds"]))
                    key = claim["module"], family["family"], version, action
                    entry = declared.setdefault(key, {"complete": False, "features": set()})
                    if claim["scope"] == "complete":
                        entry["complete"] = True
                    entry["features"].update(claim["featureIds"])
    findings = []

    def report(status, code, path):
        findings.append({"status": status, "code": code, "path": path})

    for i, value in enumerate(requirements):
        path = f"/request/requirements/{i}"
        row = _object(value, path)
        action = _one_of(row.get("action"), _ACTIONS, f"{path}/action")
        key = (_one_of(row.get("module"), _MODULES, f"{path}/module"), _string(row.get("family"), f"{path}/family"),
               _exact_version(row.get("version"), f"{path}/version"), action)
        feature_path = f"{path}/featureIds"
        requested_features = _list(row.get("featureIds", []), feature_path)
        spend(len(requested_features))
        required = _unique((_string(item, feature_path) for item in requested_features), feature_path)
        entry = declared.get(key)
        module_version = _exact_version(row.get("moduleVersion", "1.0.0"), f"{path}/moduleVersion")
        if module_version != "1.0.0":
            report("unsupported", "module-version-not-in-offer", f"{path}/moduleVersion")
            continue
        if entry is None:
            report("unsupported", "claim-not-in-offer", path)
            continue
        if not entry["complete"]:
            report("unknown", "bounded-claim-scope", path)
        for j, feature in enumerate(required):
            direction = (row["module"] == "lite" and action == "convert" and feature in ("lite.expand", "lite.collapse")
                         and (row["family"], row["version"]) in (("OSTF-Lite", "1.0.0"), ("OSTF", "5.4.0")))
            if entry["complete"] and direction:
                continue
            if feature not in entry["features"]:
                report("unknown", "feature-not-declared", f"{feature_path}/{j}")
            elif not direction:
                report("unknown", "feature-semantics-unchecked", f"{feature_path}/{j}")
        if action == "generate":
            report("unknown", "generation-offer-unresolved", path)
    empty = offer["emptyLimitIntersections"]
    for key in empty:
        report("unsupported", "empty-limit-intersection", f"/limits/{key}")
    for key, requested in requested_limits.items():
        if key in empty:
            continue
        effective = offer["effectiveLimits"].get(key)
        if effective is None:
            report("unknown", "limit-undeclared", f"/limits/{key}")
        else:
            if isinstance(requested, int):
                unmet = requested > effective
            else:
                spend(len(requested) + len(effective))
                unmet = not set(requested).issubset(effective)
            if unmet:
                report("unsupported", "limit-not-met", f"/limits/{key}")
    for dependency in offer["requiredDependencies"]:
        if dependency["availability"] == "available":
            continue
        unavailable = dependency["availability"] == "unavailable"
        identifier = dependency["id"]
        findings.append({
            "status": "unavailable" if unavailable else "unknown",
            "code": "dependency-declared-unavailable" if unavailable else "dependency-availability-unknown",
            "path": f"/dependencies/{identifier}",
            "targetId": identifier,
            "profilePointer": locations[identifier],
        })
    status = next((kind for kind in ("unsupported", "unavailable", "unknown")
                   if any(row["status"] == kind for row in findings)), "declared-match")
    return {"scope": "implementation-offer-conditions", "original": profile["original"], "offer": offer,
            "status": status, "findings": tuple(findings)}
