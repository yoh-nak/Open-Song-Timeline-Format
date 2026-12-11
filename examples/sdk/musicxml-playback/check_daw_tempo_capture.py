"""Compare a two-channel native tempo capture with the published reference fixture."""

import argparse
from fractions import Fraction
from hashlib import file_digest
from io import BytesIO
import json
from math import isfinite
from pathlib import Path
from re import fullmatch
from shutil import copytree
import struct
import subprocess
import sys
from tempfile import TemporaryDirectory
from wave import Error as WaveError, open as open_wave

from ostf_sdk import ByteSequence, OstfpNativePhase, SdkError, open_project
from ostf_sdk._generation_exchange import _inspect_pcm_wave
from ostf_sdk._json import _equal_json, _parse_exact_json

from check_native_region_tempo import OVERDUB_PATH, PLAN_ID, VISIT_ID, WAVE_FRAMES, XML, make_recording_project
from check_tempo_save import capture, exercise_save, tempo_projection, tempo_view
from read_initial_tempo import MAX_BYTES, TempoError
from review_native_region_tempo import (
    accept_native_region_tempo, review_native_region_tempo, verify_native_region_acceptance,
)
from stage_ostfp_initial_tempo import LIMITS
from stage_reviewed_native_region_tempo import stage_reviewed_native_region_tempo
from test_ostfp_tempo_stage import ASSET_PATH, PRODUCTION_PATH, digest


RATE = 12000
CAPTURE_FRAMES = 28800
TOLERANCE = 2
REPORT_LIMIT = 65_536
PROFILE = "OSTF-Native-Tempo-DAW-Capture-1"
PROFILES = {RATE: PROFILE, 48000: "OSTF-Native-Tempo-DAW-Capture-2"}
SAVE_TRACE_KIND = "OSTF-Tempo-Capture-Save-Trace"
REVIEW_PROOF_KIND = "OSTF-Tempo-Capture-Review-Proof"
REQUEST_KIND = "OSTF-Tempo-Capture-Request"
SAVE_STEPS = (
    ("seed", "saved", None, "seed"),
    ("peer", "saved", "seed", "peer"),
    ("conflict", "rejected", "seed", "peer"),
    ("saved", "saved", "peer", "saved"),
    ("undo", "saved", "saved", "undo"),
    ("redo", "saved", "undo", "redo"),
)
SOURCE_XML = XML.replace(b'tempo="108.125"', b'tempo="100"', 1)
ASSETS = {"recording": ASSET_PATH, "overdub": OVERDUB_PATH}
# Output start and region end calculated at 480 PPQ, 12 kHz and the authored
# tempo spans. The two source windows exhaust before the ends of their regions.
WINDOWS = {
    "seed": {"recording": (6000, 17000), "overdub": (17000, 22000)},
    "peer": {"recording": (6000, 17000), "overdub": (9000, 14500)},
    "saved": {"recording": (7200, 19400), "overdub": (10800, 16900)},
    "undo": {"recording": (6000, 17000), "overdub": (9000, 14500)},
    "redo": {"recording": (7200, 19400), "overdub": (10800, 16900)},
}
ARCHIVES = {stage: f"{stage}.ostfp" for stage in WINDOWS}
STEMS = {stage: {channel: f"{stage}-{channel}.wav" for channel in ASSETS} for stage in WINDOWS}
STAGE_ACTIONS = {
    "seed": {"action": "open-input-and-stage-tempo"},
    "peer": {"action": "move-audio-region", "regionId": "overdub-region", "startTick": 720},
    "conflict": {"action": "save-stale-candidate", "candidateBasedOn": "seed"},
    "saved": {"action": "review-and-save-tempo", "initialQuarterBpm": 100},
    "undo": {"action": "undo-tempo", "restoreState": "peer"},
    "redo": {"action": "redo-tempo", "restoreState": "saved"},
}


def pcm_wave(samples, rate=RATE):
    buffer = BytesIO()
    with open_wave(buffer, "wb") as wav:
        wav.setparams((1, 2, rate, len(samples), "NONE", "not compressed"))
        wav.writeframes(struct.pack(f"<{len(samples)}h", *samples))
    return buffer.getvalue()


def reference_archives(rate=RATE):
    scale = rate // RATE
    frames = WAVE_FRAMES * scale
    # Different periods and levels distinguish the channels and source offsets.
    recording = pcm_wave(tuple(1000 + frame // scale % 79 * 80 for frame in range(frames)), rate)
    overdub = pcm_wave(tuple(-1100 - frame // scale % 113 * 60 for frame in range(frames)), rate)
    archives = {}
    for stage in ("seed", "peer", "saved"):
        archives[stage], _ = make_recording_project(
            STAGE_ACTIONS["saved"]["initialQuarterBpm"] if stage == "saved" else 120,
            recording, later_tempos=[{"at": 960, "bpm": 144}], keep_mark=True, overdub_wave=overdub,
            overdub_start=1440 if stage == "seed" else STAGE_ACTIONS["peer"]["startTick"],
            sample_rate=rate, overdub_rate=rate, frame_scale=scale,
        )
    return {**archives, "undo": archives["peer"], "redo": archives["saved"]}


def require(condition, message):
    if not condition:
        raise ValueError(message)


class CaptureDiagnostic(ValueError):
    def __init__(self, code, message, **details):
        super().__init__(message)
        self.code = code
        self.details = details

    def with_matches(self, description, matches):
        return CaptureDiagnostic(self.code, f"{self}; {description} {', '.join(matches)}",
                               **self.details, referenceMatches=matches)


def capture_request(rate, seed):
    return {
        "kind": REQUEST_KIND,
        "version": 1,
        "profile": PROFILES[rate],
        "inputs": {
            "ostfp": {"path": ARCHIVES["seed"], "sha256": digest(seed)},
            "musicXml": {"path": "tempo.musicxml", "sha256": digest(SOURCE_XML)},
        },
        "pcm": {"sampleRateHz": rate, "channels": 1, "bitsPerSample": 16, "frameCount": CAPTURE_FRAMES * (rate // RATE)},
        "stem": "pre-fader",
        "startTick": 0,
        "stages": list(WINDOWS),
        "channels": list(ASSETS),
        "edits": {"peerOverdubStartTick": STAGE_ACTIONS["peer"]["startTick"],
                  "initialTempoAfterSaveBpm": STAGE_ACTIONS["saved"]["initialQuarterBpm"]},
        "captureMetadata": {"path": "capture.json", "source": "daw-export",
                            "requiredFields": ["profile", "source", "producer"]},
        "operations": [
            {
                "step": step, "expectedOutcome": outcome, "baseStep": base, "latestSavedStep": state,
                **STAGE_ACTIONS[step],
                "capture": {"ostfp": ARCHIVES[step], "stems": STEMS[step]} if step in ARCHIVES else None,
            }
            for step, outcome, base, state in SAVE_STEPS
        ],
        "optionalSaveTrace": {"kind": SAVE_TRACE_KIND, "version": 1, "path": "save-trace.json",
                              "steps": [step for step, *_ in SAVE_STEPS]},
        "optionalReviewProof": {"kind": REVIEW_PROOF_KIND, "version": 1, "path": "review-proof.json",
                                "source": "tempo.musicxml", "receipts": {"beforeConflict": "seed", "afterConflict": "peer"}},
    }


def read_limited(path, limit):
    with path.open("rb") as source:
        data = source.read(limit + 1)
    if len(data) > limit:
        raise CaptureDiagnostic("capture-file-too-large", f"{path.name}: file exceeds {limit} bytes",
                                file=path.name, limitBytes=limit, observedAtLeastBytes=len(data))
    return data


def finite_json_number(token):
    number = float(token)
    if not isfinite(number):
        raise ValueError("non-finite number in capture JSON")
    return number


def parse_capture_json(data, path):
    try:
        return json.loads(data, parse_float=finite_json_number, parse_constant=finite_json_number)
    except UnicodeDecodeError as error:
        offset = len(data) - len(error.object) + error.start
        raise CaptureDiagnostic("capture-json-encoding", f"{path.name}: invalid {error.encoding} at byte {offset}",
                                file=path.name, encoding=error.encoding, byteOffset=offset) from error
    except json.JSONDecodeError as error:
        raise CaptureDiagnostic("capture-json-invalid", f"{path.name}: invalid JSON at line {error.lineno}, "
                                f"column {error.colno}: {error.msg}", file=path.name, line=error.lineno,
                                column=error.colno, characterOffset=error.pos) from error
    except (ValueError, RecursionError) as error:
        raise CaptureDiagnostic("capture-json-invalid", f"{path.name}: invalid JSON: {error}", file=path.name) from error


def read_capture_json(path, limit):
    return parse_capture_json(read_limited(path, limit), path)


def read_pcm(data, name, count, rate=RATE, **context):
    expected = {"sampleRateHz": rate, "channels": 1, "bitsPerSample": 16, "frameCount": count}
    def require_format(actual_rate, channels, bits, frames):
        observed = {"sampleRateHz": actual_rate, "channels": channels, "bitsPerSample": bits, "frameCount": frames}
        if observed != expected:
            fields = [key for key in expected if expected[key] != observed[key]]
            differences = ", ".join(f"{key} {observed[key]} (expected {expected[key]})" for key in fields)
            raise CaptureDiagnostic("wav-format-mismatch", f"{name}: {differences}", wavPath=name,
                                    expected=expected, observed=observed, mismatchedFields=fields, **context)

    decoded = _inspect_pcm_wave(ByteSequence.capture(data, len(data)))
    if decoded is not None:
        frames, channels, actual_rate, bits, offset = decoded
        require_format(actual_rate, channels, bits, frames)
        return struct.unpack_from(f"<{count}h", data, offset)

    # Preserve the more specific metadata and short-PCM diagnostics when the
    # complete file does not pass the SDK's structural check.
    try:
        with open_wave(BytesIO(data), "rb") as wav:
            require_format(wav.getframerate(), wav.getnchannels(), wav.getsampwidth() * 8, wav.getnframes())
            samples = wav.readframes(count)
    except (WaveError, EOFError) as error:
        raise CaptureDiagnostic("wav-invalid", f"{name}: invalid PCM WAVE: {error}", wavPath=name, **context) from error
    if len(samples) != count * 2:
        raise CaptureDiagnostic("wav-truncated", f"{name}: truncated PCM", wavPath=name,
                                expectedPcmBytes=count * 2, observedPcmBytes=len(samples), **context)
    raise CaptureDiagnostic("wav-invalid", f"{name}: invalid integer PCM RIFF/WAVE structure", wavPath=name, **context)


def json_member(project, path):
    return _parse_exact_json(project.read_member(path).copy_bytes())


def manifest_view(project):
    manifest = json_member(project, "manifest.json")
    del manifest["score"]["sha256"]
    for document in manifest["documents"]:
        del document["sha256"]
    return manifest


def check_archive(project, expected, stage):
    def check(condition, part, message):
        if not condition:
            raise CaptureDiagnostic("archive-state-mismatch", f"{stage}: {message}", stage=stage, part=part)

    check(set(project.member_paths) == set(expected.member_paths), "members", "unexpected ZIP members")
    for channel, path in ASSETS.items():
        actual = project.read_member(path)
        original = expected.read_member(path)
        if actual != original:
            matching_channels = [other for other, source in ASSETS.items()
                                 if other != channel and actual == expected.read_member(source)]
            expected_sha256 = original.identify().sha256
            actual_sha256 = actual.identify().sha256
            error = CaptureDiagnostic("source-wav-mismatch", f"{stage}: source WAV {path} for {channel} changed "
                                    f"(expected SHA-256 {expected_sha256}, observed {actual_sha256})",
                                    stage=stage, channelId=channel, memberPath=path,
                                    expectedSha256=expected_sha256, observedSha256=actual_sha256)
            if matching_channels:
                raise error.with_matches("matches source WAV for", matching_channels)
            raise error
    check(_equal_json(manifest_view(project), manifest_view(expected)), "manifest", "Manifest declarations changed")
    check(_equal_json(json_member(project, project.score_path), json_member(expected, expected.score_path)),
          "core", "Core state differs")
    production = json_member(project, PRODUCTION_PATH)
    target = json_member(expected, PRODUCTION_PATH)
    for document in (production, target):
        del document["score"]["sha256"]
    same_production = _equal_json(production, target)
    if not same_production:
        check_region_sources(production, target, stage)
    check(same_production, "production", "Production state differs")
    check(project.read_member("mimetype") == expected.read_member("mimetype"), "mimetype", "mimetype changed")

def check_region_sources(production, target, stage):
    original_regions = {region["id"]: region for region in target["audioRegions"]}
    regions = production.get("audioRegions")
    if not isinstance(regions, list):
        return
    for region in regions:
        if not isinstance(region, dict) or not isinstance(region.get("id"), str):
            continue
        original = original_regions.get(region["id"])
        if original is not None and region.get("sourceAssetId") != original["sourceAssetId"]:
            raise CaptureDiagnostic(
                "region-source-mismatch", f"{stage}: region {original['id']} on {original['channelId']} references source asset "
                f"{region.get('sourceAssetId')}, expected {original['sourceAssetId']}", stage=stage,
                regionId=original["id"], channelId=original["channelId"],
                observedAssetId=region.get("sourceAssetId"), expectedAssetId=original["sourceAssetId"],
            )


def check_capture_archive(project, expected_projects, stage):
    try:
        check_archive(project, expected_projects[stage], stage)
    except CaptureDiagnostic as error:
        matching = []
        for other_stage, expected in expected_projects.items():
            if other_stage == stage:
                continue
            try:
                check_archive(project, expected, other_stage)
            except CaptureDiagnostic:
                continue
            matching.append(ARCHIVES[other_stage])
        if matching:
            raise error.with_matches("OSTFP matches reference state for", matching) from error
        raise



def capture_windows(rate):
    scale = rate // RATE
    return {stage: {channel: [start * scale, end * scale] for channel, (start, end) in channels.items()}
            for stage, channels in WINDOWS.items()}


def expected_stems(project, windows, rate):
    scale = rate // RATE
    production = json_member(project, PRODUCTION_PATH)
    for region in production["audioRegions"]:
        channel = region["channelId"]
        start, end = windows[channel]
        source = project.resolve_resource(PRODUCTION_PATH, "productionAsset", region["sourceAssetId"])
        samples = read_pcm(source.copy_bytes(), channel, WAVE_FRAMES * scale, rate)
        length = min(end - start, int(region["sourceFrameCount"]))
        offset = int(region["sourceStartFrame"])
        audible = samples[offset:offset + length]
        require(len(audible) == length, f"{channel}: source window exceeds the WAV")
        yield channel, (0,) * start + audible + (0,) * (CAPTURE_FRAMES * scale - start - length)


def check_native_timing(archive, project, stage, windows, rate):
    review = review_native_region_tempo(SOURCE_XML, archive, multiple=True)
    slices = {slice_.region_id: slice_ for slice_ in project.inspect_audio_visit(PLAN_ID, VISIT_ID, 1000).slices}
    require(len(slices) == len(windows), f"{stage}: unexpected native region count")
    for recording in review["recordings"]:
        region, timing = recording["region"], recording["before"]
        start, end = windows[region["channelId"]]
        source_start, source_limit = region["sourceWindow"]
        require(region["sampleRateHz"] == rate
                and (Fraction(timing["startSeconds"]) * rate, Fraction(timing["endSeconds"]) * rate) == (start, end),
                f"{stage}/{region['id']}: tempo review differs from the reference capture window")
        phase = slices[region["id"]].phase
        require(isinstance(phase, OstfpNativePhase) and phase.status == "integrated",
                f"{stage}/{region['id']}: native sample position is unresolved")
        phase_start = Fraction(int(phase.start.numerator), int(phase.start.denominator))
        phase_end = Fraction(int(phase.end.numerator), int(phase.end.denominator))
        require((phase_start, phase_end) == (source_start, source_start + end - start)
                and phase.exhaustion == "reaches-window-end"
                and min(phase_end, source_limit) == Fraction(timing["sourceEndFrame"]),
                f"{stage}/{region['id']}: native source phase differs from the capture window")


def compare_javascript_capture(archives, observed, windows, rate):
    # Pass the exact archive bytes already checked instead of reopening the
    # submitted files, which can be replaced while this process is running.
    with TemporaryDirectory(prefix="ostf-verified-tempo-") as directory:
        for stage, archive in archives.items():
            (Path(directory) / ARCHIVES[stage]).write_bytes(archive)
        command = ["node", str(Path(__file__).with_suffix(".mjs")), directory, str(rate)]
        result = subprocess.run(command, capture_output=True, encoding="utf-8")
    require(result.returncode == 0, f"JavaScript native timing comparison failed: {result.stderr.strip()}")
    expected = {stage: {"ostfpSha256": record["ostfpSha256"], "windows": windows[stage]}
                for stage, record in observed.items()}
    require(_equal_json(json.loads(result.stdout), expected),
            "JavaScript OSTFP identifiers or native Visit windows differ from the verified capture")


def compare_pcm(samples, expected, stage, channel, window):
    first_bad = None
    peak = 0
    for frame, (actual, target) in enumerate(zip(samples, expected, strict=True)):
        error = abs(actual - target)
        peak = max(peak, error)
        if error > TOLERANCE and first_bad is None:
            first_bad = frame, actual, target
    if first_bad is not None:
        frame, actual, target = first_bad
        start, end = window
        if frame < start:
            segment = "leading silence"
        elif frame >= end:
            segment = "after region end"
        else:
            segment = "source audio" if target else "silent tail"
        name = STEMS[stage][channel]
        raise CaptureDiagnostic(
            "stem-pcm-mismatch", f"{name}: peak PCM error {peak} exceeds {TOLERANCE}; first mismatch at frame {frame} "
            f"({segment}), observed {actual}, expected {target}", stage=stage, channelId=channel, stemPath=name,
            frame=frame, segment=segment, observedSample=actual, expectedSample=target, peakPcmError=peak,
            tolerance=TOLERANCE,
        )
    return peak


def matching_stems(samples, name, expected_projects, windows, rate):
    return [STEMS[stage][channel] for stage, project in expected_projects.items()
            for channel, target in expected_stems(project, windows[stage], rate)
            if STEMS[stage][channel] != name
            and all(abs(actual - reference) <= TOLERANCE for actual, reference in zip(samples, target, strict=True))]


def verify_save_trace(trace, observed):
    """Bind the reported storage transitions to the verified capture bytes."""
    if (not isinstance(trace, dict) or trace.keys() != {"kind", "version", "steps"}
            or trace["kind"] != SAVE_TRACE_KIND or type(trace["version"]) is not int or trace["version"] != 1
            or not isinstance(trace["steps"], list) or len(trace["steps"]) != len(SAVE_STEPS)):
        raise CaptureDiagnostic("save-trace-invalid", "Save trace: invalid kind, version or step count")
    revisions = {}
    previous_revision = None
    for row, (step, outcome, base, state) in zip(trace["steps"], SAVE_STEPS, strict=True):
        if not isinstance(row, dict) or row.keys() != {
            "step", "outcome", "expectedStorageRevision", "storageRevision", "baseSha256", "ostfpSha256",
        }:
            raise CaptureDiagnostic("save-trace-invalid", f"Save trace {step}: invalid step or outcome", step=step)
        expected_fields = {
            "step": (step, "invalid step or outcome"),
            "outcome": (outcome, "invalid step or outcome"),
            "expectedStorageRevision": (revisions.get(base), "wrong expected or resulting revision"),
            "baseSha256": (observed[base]["ostfpSha256"] if base else None, "wrong base OSTFP"),
            "ostfpSha256": (observed[state]["ostfpSha256"], f"ZIP digest differs from captured {state}.ostfp"),
        }
        revision = row["storageRevision"]
        if previous_revision is None:
            if type(revision) is not int or revision < 0:
                raise CaptureDiagnostic("save-trace-mismatch", f"Save trace {step}: wrong expected or resulting revision",
                                        step=step, field="storageRevision", expected="non-negative integer", observed=revision)
        else:
            expected_fields["storageRevision"] = (previous_revision + (outcome == "saved"),
                                                  "invalid storage revision transition")
        for field, (expected, reason) in expected_fields.items():
            actual = row[field]
            if type(actual) is not type(expected) or actual != expected:
                raise CaptureDiagnostic("save-trace-mismatch", f"Save trace {step}: {reason}",
                                        step=step, field=field, expected=expected, observed=actual)
        revisions[step] = revision
        previous_revision = revision
    return trace


def verify_review_proof(proof, xml, archives):
    if (not isinstance(proof, dict) or proof.keys() != {"kind", "version", "beforeConflict", "afterConflict"}
            or proof["kind"] != REVIEW_PROOF_KIND or type(proof["version"]) is not int or proof["version"] != 1):
        raise CaptureDiagnostic("review-proof-invalid", "Review proof: invalid kind, version or acceptance records")
    accepted = {}
    for key, stage in (("beforeConflict", "seed"), ("afterConflict", "peer")):
        receipt = proof[key]
        try:
            accepted[key] = verify_native_region_acceptance(xml, archives[stage], receipt, multiple=True)
        except TempoError as error:
            expected = {"packageSha256": digest(archives[stage]), "sourceSha256": digest(xml)}
            actual = {field: receipt.get(field) for field in expected} if isinstance(receipt, dict) else None
            raise CaptureDiagnostic("review-acceptance-failed", f"Review proof {key}: {error.code}: {error}",
                                    step=key, stage=stage, reason=error.code, expected=expected, observed=actual) from error
    peer_review = accepted["afterConflict"]
    for stage in ("saved", "redo"):
        result = review_native_region_tempo(xml, archives[stage], multiple=True)
        expected = {"quarterBpm": peer_review["tempo"]["afterQuarterBpm"],
                    "recordings": [{"region": item["region"], "timing": item["after"]} for item in peer_review["recordings"]]}
        actual = {"quarterBpm": result["tempo"]["beforeQuarterBpm"],
                  "recordings": [{"region": item["region"], "timing": item["before"]} for item in result["recordings"]]}
        if expected != actual:
            raise CaptureDiagnostic("review-timing-mismatch", f"Review proof {stage}: saved recording timing differs "
                                    "from the accepted review", stage=stage, expected=expected, observed=actual)
    return {
        "sourceSha256": peer_review["sourceSha256"],
        **{key: {"reviewSha256": review["reviewSha256"], "ostfpSha256": review["packageSha256"]}
           for key, review in accepted.items()},
    }


def require_capture_files(folder, save_trace, review_proof):
    required = [folder / "capture.json"]
    for stage, archive in ARCHIVES.items():
        required.append(folder / archive)
        required.extend(folder / filename for filename in STEMS[stage].values())
    if save_trace is not None:
        required.append(save_trace)
    if review_proof is not None:
        required.extend((review_proof, folder / "tempo.musicxml"))
    missing = [path.name for path in required if not path.is_file()]
    if missing:
        raise CaptureDiagnostic("capture-files-missing", "Missing capture files: " + ", ".join(missing),
                                missingFiles=missing)


def verify_capture(folder, *, compare_javascript=False, save_trace=None, review_proof=None):
    require_capture_files(folder, save_trace, review_proof)
    input_hashes = {}

    def capture_input(role, path, limit):
        data = read_limited(path, limit)
        input_hashes[role] = digest(data)
        return data

    def capture_json(role, path, limit):
        return parse_capture_json(capture_input(role, path, limit), path)

    info = capture_json("capture.json", folder / "capture.json", 4096)
    require(isinstance(info, dict) and info.get("profile") in tuple(PROFILES.values())
            and info.get("source") in ("reference", "daw-export")
            and isinstance(info.get("producer"), str) and info["producer"].strip(), "capture.json: invalid capture identity")
    trace = capture_json("save-trace.json", save_trace, 16384) if save_trace is not None else None
    proof = capture_json("review-proof.json", review_proof, 16384) if review_proof is not None else None
    xml = capture_input("tempo.musicxml", folder / "tempo.musicxml", MAX_BYTES) if review_proof is not None else None
    rate = next(rate for rate, profile in PROFILES.items() if profile == info["profile"])
    frames = CAPTURE_FRAMES * (rate // RATE)
    windows = capture_windows(rate)
    observed = {}
    archives = {}
    expected_projects = {stage: open_project(data, LIMITS) for stage, data in reference_archives(rate).items()}
    for stage, expected in expected_projects.items():
        archive = read_limited(folder / ARCHIVES[stage], LIMITS.max_archive_bytes)
        project = open_project(archive, LIMITS)
        check_capture_archive(project, expected_projects, stage)
        check_native_timing(archive, project, stage, windows[stage], rate)
        if compare_javascript or review_proof is not None:
            archives[stage] = archive
        channels = {}
        for channel, expected_samples in expected_stems(expected, windows[stage], rate):
            name = STEMS[stage][channel]
            limit = 2 * frames + 4096
            # A valid header can describe the wrong rate or channel count even
            # when the file is too large for the requested mono capture.
            with (folder / name).open("rb") as stream:
                data = stream.read(limit + 1)
            samples = read_pcm(data, name, frames, rate, stage=stage, channelId=channel)
            require(len(data) <= limit, f"{name}: file exceeds {limit} bytes")
            try:
                error = compare_pcm(samples, expected_samples, stage, channel, windows[stage][channel])
            except CaptureDiagnostic as error:
                matches = matching_stems(samples, name, expected_projects, windows, rate)
                if matches:
                    raise error.with_matches("PCM matches reference output for", matches) from error
                raise
            channels[channel] = {"sha256": digest(data), "peakPcmError": error}
        observed[stage] = {
            "ostfpSha256": digest(archive),
            "sourceAudioSha256": {channel: project.read_member(path).identify().sha256 for channel, path in ASSETS.items()},
            "channels": channels,
        }
    if compare_javascript:
        compare_javascript_capture(archives, observed, windows, rate)
    report = {
        "profile": info["profile"], "source": info["source"], "reportedProducer": info["producer"],
        "nativeTimingCheckedWith": ["Python", "JavaScript"] if compare_javascript else ["Python"],
        "stages": observed,
        "evidenceFileSha256": input_hashes,
    }
    if save_trace is not None:
        report["reportedSaveTrace"] = verify_save_trace(trace, observed)
    if review_proof is not None:
        report["reviewProof"] = verify_review_proof(proof, xml, archives)
    return report


def file_sha256(path):
    with path.open("rb") as stream:
        return file_digest(stream, "sha256").hexdigest()


def replay_capture(folder, retained, *, compare_javascript=False, save_trace=None, review_proof=None,
                   attribution=None):
    if (not isinstance(retained, dict) or not isinstance(retained.get("stages"), dict)
            or set(retained["stages"]) != set(ARCHIVES)
            or retained.get("nativeTimingCheckedWith") not in (["Python"], ["Python", "JavaScript"])):
        raise CaptureDiagnostic("capture-report-invalid", "Invalid MusicXML capture report.")

    def match(expected, actual, field, **location):
        if type(expected) is not type(actual) or expected != actual:
            raise CaptureDiagnostic("capture-report-mismatch", f"Retained capture report differs at {field}.",
                                    field=field, **location)

    attribution = attribution if attribution is not None else {}
    missing = object()
    for field in ("sourceCommit", "checkerSha256", "hostExecutableSha256", "hostTransactionLogSha256"):
        if field in retained or field in attribution:
            match(retained.get(field, missing), attribution.get(field, missing), field)

    if save_trace is None and "reportedSaveTrace" in retained:
        save_trace = folder / "save-trace.json"
    if review_proof is None and "reviewProof" in retained:
        review_proof = folder / "review-proof.json"
    result = verify_capture(folder, compare_javascript=compare_javascript or "JavaScript" in retained["nativeTimingCheckedWith"],
                            save_trace=save_trace, review_proof=review_proof)
    for field in ("profile", "source", "reportedProducer"):
        match(retained.get(field), result[field], field, file="capture.json")
    for stage, archive in ARCHIVES.items():
        expected = retained["stages"][stage]
        actual = result["stages"][stage]
        if (not isinstance(expected, dict) or not isinstance(expected.get("channels"), dict)
                or set(expected["channels"]) != set(ASSETS)):
            raise CaptureDiagnostic("capture-report-invalid", "Invalid stage in MusicXML capture report.", stage=stage)
        match(expected.get("ostfpSha256"), actual["ostfpSha256"], "ostfpSha256", stage=stage, file=archive)
        match(expected.get("sourceAudioSha256"), actual["sourceAudioSha256"], "sourceAudioSha256", stage=stage, file=archive)
        for channel, name in STEMS[stage].items():
            expected_channel = expected["channels"][channel]
            if not isinstance(expected_channel, dict):
                raise CaptureDiagnostic("capture-report-invalid", "Invalid channel in MusicXML capture report.",
                                        stage=stage, channelId=channel)
            for field in ("sha256", "peakPcmError"):
                match(expected_channel.get(field), actual["channels"][channel][field], field,
                      stage=stage, channelId=channel, file=name)
    for field, path in (("reportedSaveTrace", save_trace), ("reviewProof", review_proof)):
        if field in retained:
            # Compare JSON types too, so a boolean cannot stand in for a revision integer.
            match(json.dumps(retained[field], sort_keys=True), json.dumps(result[field], sort_keys=True),
                  field, file=path.name)
    if "evidenceFileSha256" in retained:
        expected = retained["evidenceFileSha256"]
        actual = result["evidenceFileSha256"]
        paths = {"capture.json": folder / "capture.json"}
        if "reportedSaveTrace" in retained:
            paths["save-trace.json"] = save_trace
        if "reviewProof" in retained:
            paths.update({"review-proof.json": review_proof, "tempo.musicxml": folder / "tempo.musicxml"})
        if not isinstance(expected, dict) or expected.keys() != paths.keys():
            raise CaptureDiagnostic("capture-report-invalid", "Invalid evidence file hashes in MusicXML capture report.")
        for name, identity in expected.items():
            match(identity, actual[name], "evidenceFileSha256", file=paths[name].name)
    return {**result, **attribution}


def write_reference_capture(folder, rate=RATE):
    (folder / "capture.json").write_text(json.dumps(
        {"profile": PROFILES[rate], "source": "reference", "producer": "OSTF synthetic fixture"}, indent=2,
    ), encoding="utf-8")
    windows = capture_windows(rate)
    for stage, archive in reference_archives(rate).items():
        (folder / ARCHIVES[stage]).write_bytes(archive)
        for channel, samples in expected_stems(open_project(archive, LIMITS), windows[stage], rate):
            (folder / STEMS[stage][channel]).write_bytes(pcm_wave(samples, rate))


def stage_reference_capture(folder):
    seed = capture(read_limited(folder / "seed.ostfp", LIMITS.max_archive_bytes))
    peer = capture(read_limited(folder / "peer.ostfp", LIMITS.max_archive_bytes))
    seed_archive = seed.copy_bytes()
    review = review_native_region_tempo(SOURCE_XML, seed_archive, multiple=True)
    original_receipt = accept_native_region_tempo(SOURCE_XML, seed_archive, review["reviewSha256"], multiple=True)
    proof = {"kind": REVIEW_PROOF_KIND, "version": 1, "beforeConflict": original_receipt}
    checkpoints = {}

    def stage(base):
        archive = base.copy_bytes()
        if base == seed:
            return capture(stage_reviewed_native_region_tempo(SOURCE_XML, archive, original_receipt, multiple=True))
        try:
            stage_reviewed_native_region_tempo(SOURCE_XML, archive, original_receipt, multiple=True)
        except TempoError as error:
            if error.code != "review-changed":
                raise
        else:
            raise ValueError("The older timing receipt survived the competing region move.")
        current = review_native_region_tempo(SOURCE_XML, archive, multiple=True)
        receipt = accept_native_region_tempo(SOURCE_XML, archive, current["reviewSha256"], multiple=True)
        proof["afterConflict"] = receipt
        return capture(stage_reviewed_native_region_tempo(SOURCE_XML, archive, receipt, multiple=True))

    def view(artifact):
        project = open_project(artifact.copy_bytes(), LIMITS)
        score = json.loads(project.score.original.copy_bytes())
        return tempo_projection(tempo_view(score, json_member(project, "manifest.json")["title"]))

    def export_checkpoint(label, artifact, revision):
        stage = "saved" if label == "import" else label
        (folder / ARCHIVES[stage]).write_bytes(artifact.copy_bytes())
        checkpoints[stage] = {"storageRevision": int(revision), "ostfpSha256": artifact.identify().sha256}

    original = open_project(seed_archive, LIMITS)
    title = json_member(original, "manifest.json")["title"]
    with TemporaryDirectory(prefix="ostf-tempo-storage-") as directory:
        trace = exercise_save(Path(directory) / "reference.sqlite", seed, peer, stage, view,
                              saved_title=title, export_checkpoint=export_checkpoint)
    conflict = trace[0]
    steps = [
        {
            "step": step,
            "outcome": conflict["result"] if step == "conflict" else outcome,
            "expectedStorageRevision": checkpoints[base]["storageRevision"] if base else None,
            "storageRevision": int(conflict["storageRevision"]) if step == "conflict"
            else checkpoints[state]["storageRevision"],
            "baseSha256": checkpoints[base]["ostfpSha256"] if base else None,
            "ostfpSha256": checkpoints[state]["ostfpSha256"],
        }
        for step, outcome, base, state in SAVE_STEPS
    ]
    save_trace = {"kind": SAVE_TRACE_KIND, "version": 1, "steps": steps}
    (folder / "save-trace.json").write_text(json.dumps(save_trace, indent=2) + "\n", encoding="utf-8")
    (folder / "review-proof.json").write_text(json.dumps(proof, indent=2) + "\n", encoding="utf-8")
    (folder / "tempo.musicxml").write_bytes(SOURCE_XML)
    return trace


def run_capture_adapter(input_folder, output_folder, adapter, *, timeout, compare_javascript=False,
                        diagnostics_json=False, require_evidence=False):
    input_request = input_folder / "request.json"
    request_bytes = read_limited(input_request, 32768)
    request = parse_capture_json(request_bytes, input_request)
    require(isinstance(request, dict) and request.get("profile") in tuple(PROFILES.values()),
            "request.json: invalid capture profile")
    rate = next(rate for rate, profile in PROFILES.items() if profile == request["profile"])
    seed = read_limited(input_folder / ARCHIVES["seed"], LIMITS.max_archive_bytes)
    xml = read_limited(input_folder / "tempo.musicxml", MAX_BYTES)
    require(request == capture_request(rate, seed) and xml == SOURCE_XML,
            "request.json: the request or its input files differ from the prepared capture")
    expected_seed = reference_archives(rate)["seed"]
    check_archive(open_project(seed, LIMITS), open_project(expected_seed, LIMITS), "adapter seed")
    adapter = adapter.resolve(strict=True)
    adapter_sha256 = file_sha256(adapter)
    require(timeout > 0, "Adapter timeout must be positive.")
    output_folder.mkdir()
    command = [sys.executable, str(adapter)] if adapter.suffix.lower() == ".py" else [str(adapter)]
    with TemporaryDirectory(prefix="ostf-tempo-adapter-") as directory:
        inputs = Path(directory)
        request_path = inputs / "request.json"
        request_path.write_bytes(request_bytes)
        (inputs / ARCHIVES["seed"]).write_bytes(seed)
        (inputs / "tempo.musicxml").write_bytes(xml)
        try:
            subprocess.run([*command, str(request_path), str(output_folder.resolve())], check=True,
                           timeout=timeout, stdout=subprocess.DEVNULL,
                           stderr=subprocess.DEVNULL if diagnostics_json else None)
        except subprocess.CalledProcessError as error:
            raise CaptureDiagnostic("adapter-exit", f"DAW adapter returned exit status {error.returncode}.",
                                    exitStatus=error.returncode) from error
        except subprocess.TimeoutExpired as error:
            raise CaptureDiagnostic("adapter-timeout", f"DAW adapter exceeded the {timeout}-second timeout.",
                                    timeoutSeconds=timeout) from error
    save_trace = output_folder / "save-trace.json"
    review_proof = output_folder / "review-proof.json"
    verified = verify_capture(output_folder, compare_javascript=compare_javascript,
                              save_trace=save_trace if require_evidence or save_trace.exists() else None,
                              review_proof=review_proof if require_evidence or review_proof.exists() else None)
    require(verified["profile"] == request["profile"], "Adapter capture profile differs from the request.")
    require(verified["stages"]["seed"]["ostfpSha256"] == digest(seed), "Adapter seed OSTFP differs from the prepared input.")
    if "reviewProof" in verified:
        require(verified["reviewProof"]["sourceSha256"] == digest(xml), "Adapter review used different MusicXML bytes.")
    verified["adapterRun"] = {"adapterSha256": adapter_sha256, "requestSha256": digest(request_bytes)}
    return verified


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    prepare = commands.add_parser("prepare")
    prepare.add_argument("folder", type=Path)
    prepare.add_argument("--sample-rate", type=int, choices=PROFILES, default=RATE)
    verify = commands.add_parser("verify")
    verify.add_argument("folder", type=Path)
    verify.add_argument("--compare-javascript", action="store_true")
    verify.add_argument("--save-trace", type=Path, help="Also verify a submitted revision trace against these archives.")
    verify.add_argument("--review-proof", type=Path, help="Verify both timing receipts against the archives and MusicXML.")
    verify.add_argument("--verify-evidence", type=Path, help="Recheck the capture and compare it with a saved report.")
    verify.add_argument("--diagnostics-json", action="store_true", help="Write errors as JSON to stderr.")
    self_check = commands.add_parser("self-check")
    self_check.add_argument("--compare-javascript", action="store_true")
    self_check.add_argument("--sample-rate", type=int, choices=PROFILES, default=RATE)
    self_check.add_argument("--output", type=Path, help="Export the verified reference files to a new folder.")
    adapter_run = commands.add_parser("run-adapter")
    adapter_run.add_argument("input_folder", type=Path)
    adapter_run.add_argument("output_folder", type=Path)
    adapter_run.add_argument("--adapter", type=Path, required=True)
    adapter_run.add_argument("--timeout", type=int, default=900, metavar="SECONDS")
    adapter_run.add_argument("--compare-javascript", action="store_true")
    adapter_run.add_argument("--require-evidence", action="store_true",
                             help="Require the save trace, timing review proof and its MusicXML source.")
    adapter_run.add_argument("--diagnostics-json", action="store_true", help="Write errors as JSON to stderr.")
    for capture_command in (verify, adapter_run):
        capture_command.add_argument("--host-evidence", nargs=2, type=Path, metavar=("HOST_EXECUTABLE", "TRANSACTION_LOG"),
                                     help="Record or verify exact DAW executable and transaction log fingerprints.")
        capture_command.add_argument("--source-commit", help="Record a Git SHA or require that SHA and checker on replay.")
    args = parser.parse_args()
    source_commit = getattr(args, "source_commit", None)
    if source_commit is not None and not fullmatch(r"[0-9a-f]{40}", source_commit):
        parser.error("--source-commit requires a 40-digit lowercase Git SHA.")
    try:
        if args.command == "prepare":
            args.folder.mkdir()
            seed = reference_archives(args.sample_rate)["seed"]
            (args.folder / ARCHIVES["seed"]).write_bytes(seed)
            (args.folder / "tempo.musicxml").write_bytes(SOURCE_XML)
            request = capture_request(args.sample_rate, seed)
            (args.folder / "request.json").write_text(json.dumps(request, indent=2) + "\n", encoding="utf-8")
            return
        attribution = {}
        if source_commit is not None:
            attribution.update(sourceCommit=source_commit, checkerSha256=file_sha256(Path(__file__)))
        host_evidence = getattr(args, "host_evidence", None)
        if host_evidence is not None:
            host_executable, host_log = host_evidence
            attribution["hostExecutableSha256"] = file_sha256(host_executable)
            if args.command == "verify":
                attribution["hostTransactionLogSha256"] = file_sha256(host_log)
        if args.command == "verify":
            options = {"compare_javascript": args.compare_javascript, "save_trace": args.save_trace,
                       "review_proof": args.review_proof}
            if args.verify_evidence is None:
                result = {**verify_capture(args.folder, **options), **attribution}
            else:
                result = replay_capture(args.folder, read_capture_json(args.verify_evidence, REPORT_LIMIT),
                                        attribution=attribution, **options)
        elif args.command == "run-adapter":
            result = run_capture_adapter(args.input_folder, args.output_folder, args.adapter, timeout=args.timeout,
                                         compare_javascript=args.compare_javascript, diagnostics_json=args.diagnostics_json,
                                         require_evidence=args.require_evidence)
            if host_evidence is not None:
                require(file_sha256(host_executable) == attribution["hostExecutableSha256"],
                        "The DAW executable changed during capture.")
                attribution["hostTransactionLogSha256"] = file_sha256(host_log)
            result.update(attribution)
        else:
            with TemporaryDirectory(prefix="ostf-daw-tempo-") as directory:
                folder = Path(directory)
                write_reference_capture(folder, args.sample_rate)
                trace = stage_reference_capture(folder)
                result = verify_capture(folder, compare_javascript=args.compare_javascript,
                                        save_trace=folder / "save-trace.json", review_proof=folder / "review-proof.json")
                result["referenceStorageTrace"] = trace
                if args.output is not None:
                    copytree(folder, args.output)
    except (OSError, ValueError, WaveError, EOFError, SdkError, TempoError) as error:
        if getattr(args, "diagnostics_json", False):
            if isinstance(error, CaptureDiagnostic):
                diagnostic = {"code": error.code, "message": str(error), **error.details}
            else:
                diagnostic = {"code": "capture-verification-failed", "message": str(error)}
            parser.exit(2, json.dumps(diagnostic) + "\n")
        parser.exit(2, f"{error}\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
