# SPDX-License-Identifier: MIT
"""Compare a DAW's saved-session WAV export to a checked retained timeline."""

import argparse
from importlib import import_module
from io import BytesIO
import json
from math import isfinite
from pathlib import Path
import re
import struct
import sys
from wave import Error as WaveError
from zipfile import BadZipFile, ZipFile

from ostfp_handoff_preview import RETAINED_RENDER_SUBJECT_NAMES, digest, encode_mono_pcm16, mono_pcm16


WAVE_PATH = "audio/retained.wav"
RATE = 48000
HOST_TIMELINE_FORMAT = "OSTF-RetainedReceivingTimeline-1"
FLOAT_TOLERANCE = 1e-7
FLOAT_WAVE_SUBTYPE = bytes.fromhex("0300000000001000800000aa00389b71")


class ReceivingHandoffError(ValueError):
    def __init__(self, code, cause, project_digest, *, member_path=None, target_id=None, pointer=None, timeline_frame=None):
        super().__init__(cause)
        finding = {"code": code, "cause": cause}
        if member_path is not None:
            finding["memberPath"] = member_path
        if target_id is not None:
            finding["targetId"] = target_id
        if pointer is not None:
            finding["pointer"] = pointer
        if timeline_frame is not None:
            finding["timelineFrame"] = timeline_frame
        self.report = {"status": "refused", "dawprojectSha256": project_digest, "findings": [finding]}


def read_bounded(path, limit):
    with path.open("rb") as stream:
        payload = stream.read(limit + 1)
    if not 1 <= len(payload) <= limit:
        raise ValueError(f"{path.name} is empty or exceeds the acceptance limit.")
    return payload


def float32_wave(payload, channels, sample_rate=RATE):
    if len(payload) < 12 or struct.unpack_from("<4sI4s", payload) != (b"RIFF", len(payload) - 8, b"WAVE"):
        raise ValueError("Expected a complete Float32 RIFF/WAVE file.")
    fmt = samples = None
    offset = 12
    while offset < len(payload):
        if offset + 8 > len(payload):
            raise ValueError("Incomplete Float32 WAV chunk header.")
        key, size = struct.unpack_from("<4sI", payload, offset)
        start = offset + 8
        offset = start + size + (size & 1)
        if offset > len(payload):
            raise ValueError("Incomplete Float32 WAV chunk.")
        if key == b"fmt ":
            if fmt is not None or size < 16:
                raise ValueError("Missing or duplicate Float32 WAV format.")
            fmt = payload[start:start + size]
        elif key == b"data":
            if fmt is None or samples is not None:
                raise ValueError("Missing format or duplicate Float32 WAV data.")
            samples = payload[start:start + size]
    width = channels * 4
    if not samples or len(samples) % width:
        raise ValueError("Missing or incomplete Float32 WAV samples.")
    encoding, wave_channels, rate, byte_rate, stride, bits = struct.unpack_from("<HHIIHH", fmt)
    if encoding == 0xfffe and len(fmt) >= 40:
        extra, valid_bits, mask, subtype = struct.unpack_from("<HHI16s", fmt, 16)
        speaker_mask = 4 if channels == 1 else 3
        if (22 <= extra <= len(fmt) - 18 and valid_bits == 32 and mask in (0, speaker_mask)
                and subtype == FLOAT_WAVE_SUBTYPE):
            encoding = 3
    if (encoding, wave_channels, rate, byte_rate, stride, bits) != (3, channels, sample_rate, sample_rate * width, width, 32):
        raise ValueError(f"Expected {sample_rate} Hz Float32 WAV with {channels} channel(s).")
    return len(samples) // width, samples


def compare_float_render(actual, pcm, export_start, target_start, target_end, gain_db, channel=None):
    try:
        gain = 10 ** (gain_db / 20) / 32768
    except OverflowError:
        gain = float("inf")
    if not isfinite(gain) or gain <= 0:
        raise ValueError("The declared render gain must yield a finite positive scale.")
    reference = struct.iter_unpack("<h", pcm)
    first_difference = None
    peak_error = 0.0
    layout = "<f" if channel is None else "<ff"
    channel_index = int(channel == "right")
    for frame, samples in enumerate(struct.iter_unpack(layout, actual), export_start):
        if not all(map(isfinite, samples)):
            raise ValueError(f"Non-finite Float32 sample at frame {frame}.")
        value = samples[channel_index]
        in_clip = target_start <= frame < target_end
        expected = next(reference)[0] * gain if in_clip else 0.0
        error = abs(value - expected)
        peak_error = max(peak_error, error)
        if first_difference is None and error > (FLOAT_TOLERANCE if in_clip else 0):
            first_difference = frame
    return first_difference, peak_error


def check_host_timeline(receipt, report):
    identities = ("dawprojectSha256", "savedHostProjectSha256", "exportWaveSha256", "hostBuildDeclared")
    if (not isinstance(receipt, dict) or receipt.get("format") != HOST_TIMELINE_FORMAT
            or any(receipt.get(key) != report[key] for key in identities)):
        raise ValueError("The receiving timeline receipt does not identify this handoff, host project and export.")
    first, end = report["targetFrameRange"]
    if first <= 0:
        raise ValueError("The receiving timeline exercise requires a nonzero placement for Undo and Redo.")
    export_range = receipt.get("exportFrameRange")
    if (not isinstance(export_range, list) or any(type(value) is not int for value in export_range)
            or export_range != report["exportFrameRange"]
            or type(receipt.get("sampleRateHz")) is not int or receipt["sampleRateHz"] != RATE):
        raise ValueError("The receiving timeline receipt specifies a different export clock or range.")
    old = [0, end - first]
    placed = [first, end]
    input_mode = receipt.get("inputMode", "audio-media")
    transition = {}
    if input_mode == "audio-media":
        expected_stages = (
            ("import", old), ("place", placed), ("undo", old), ("redo", placed), ("reopen", placed),
        )
    elif input_mode == "dawproject":
        expected_stages = (("import", placed), ("move", old), ("undo", placed), ("reopen", placed))
    elif input_mode == "native-resave":
        parent = receipt.get("previousSavedHostProjectSha256")
        if (not isinstance(parent, str) or not re.fullmatch("[0-9a-f]{64}", parent)
                or parent == report["savedHostProjectSha256"]):
            raise ReceivingHandoffError(
                "SDK.INVALID_STRUCTURE", "A native resave must identify a distinct previous native save.",
                report["dawprojectSha256"], target_id="saved-project", pointer="/previousSavedHostProjectSha256",
            )
        transition["previousSavedHostProjectSha256"] = parent
        expected_stages = (("open", placed), ("edit", placed), ("reopen", placed))
    else:
        raise ValueError("The receiving timeline inputMode must be audio-media, dawproject or native-resave.")
    stages = receipt.get("stages")
    if not isinstance(stages, list) or len(stages) != len(expected_stages):
        names = ", ".join(stage for stage, _ in expected_stages)
        raise ValueError(f"Provide the receiving host's observations in order: {names}.")
    for index, (row, (stage, expected)) in enumerate(zip(stages, expected_stages, strict=True)):
        if not isinstance(row, dict) or row.get("stage") != stage:
            raise ValueError(f"Expected the {stage} stage in the receiving timeline receipt.")
        actual = row.get("clipFrameRange")
        if (not isinstance(actual, list) or any(type(value) is not int for value in actual)
                or actual != expected):
            if input_mode == "native-resave":
                valid_range = (isinstance(actual, list) and len(actual) == 2
                               and all(type(value) is int for value in actual) and 0 <= actual[0] < actual[1])
                raise ReceivingHandoffError(
                    "HANDOFF_CLIP_RANGE_CHANGED" if valid_range else "SDK.INVALID_STRUCTURE",
                    f"The receiving host's {stage} stage has a different clip range.",
                    report["dawprojectSha256"], member_path="receiving-timeline.json", target_id="retained-clip",
                    pointer=f"/stages/{index}/clipFrameRange",
                )
            raise ValueError(f"The receiving host's {stage} stage has a different clip range.")
    return {"format": HOST_TIMELINE_FORMAT, "inputMode": input_mode, "stages": [row["stage"] for row in stages],
            "basis": "declared-host-timeline-observations", **transition}


def checked_handoff(project_path, timeline_path, source_path, *, reviewed_export=None):
    return checked_handoff_bytes(
        read_bounded(project_path, 2_000_000), read_bounded(timeline_path, 65536),
        read_bounded(source_path, 65536) if reviewed_export is None else None,
        reviewed_export=reviewed_export,
    )


def checked_handoff_bytes(project, timeline_bytes, source_bytes, *, reviewed_export=None):
    timeline = json.loads(timeline_bytes)
    if reviewed_export is None:
        source = json.loads(source_bytes)
        if not isinstance(source, dict):
            raise ValueError("Expected the native reader observation of the retained audio.")
        # Only a reviewed OSTFP replay can establish render subjects in this check.
        source.pop("retainedRenderSubjects", None)
    else:
        # The evidence caller supplies the regenerated export, after verifying both reviewed pins.
        source = {**reviewed_export, "sourceFrameRange": reviewed_export["targetFrameRange"],
                  "coverage": reviewed_export["sourceTickCoverage"]}
    project_digest = digest(project)
    if timeline["format"] != "OSTF-RetainedDawprojectReopened-1":
        raise ValueError("Expected a reopened DAWproject timeline report.")
    if timeline["dawprojectSha256"] != project_digest:
        raise ReceivingHandoffError("SDK.STALE_ARTIFACT",
                                    "The reopened timeline report does not identify the supplied DAWproject.",
                                    project_digest)
    if reviewed_export is None and (
            source["format"] != "OSTF-RetainedWaveNativeReaderObservation-1" or source["sampleRateHz"] != RATE):
        raise ValueError("Expected the mono 48 kHz native reader observation of the retained audio.")
    if reviewed_export is not None and source["sampleRateHz"] != RATE:
        raise ValueError("Expected a reviewed mono 48 kHz export.")
    if timeline["targetFrameRange"] != source["sourceFrameRange"] or timeline["waveSha256"] != source["waveSha256"]:
        raise ValueError("The timeline and OSTFP observations describe different retained audio.")
    first, end = timeline["targetFrameRange"]
    if type(first) is not int or type(end) is not int or not 0 <= first < end:
        raise ValueError("The expected timeline range must use ordered nonnegative frame indices.")
    with ZipFile(BytesIO(project)) as bundle:
        count = bundle.namelist().count(WAVE_PATH)
        if not count:
            raise ReceivingHandoffError("SDK.UNRESOLVED_RESOURCE", "The retained WAV member is missing.",
                                        project_digest, member_path=WAVE_PATH)
        if count != 1:
            raise ReceivingHandoffError("SDK.INVALID_MANIFEST", "The retained WAV member occurs more than once.",
                                        project_digest, member_path=WAVE_PATH)
        with bundle.open(WAVE_PATH) as stream:
            reference = stream.read(2_000_001)
    if len(reference) > 2_000_000:
        raise ReceivingHandoffError("SDK.RESOURCE_LIMIT", "The embedded WAV exceeds the acceptance byte limit.",
                                    project_digest, member_path=WAVE_PATH)
    if digest(reference) != source["waveSha256"]:
        raise ReceivingHandoffError("SDK.STALE_ARTIFACT", "The embedded WAV does not match its checked identity.",
                                    project_digest, member_path=WAVE_PATH)
    frames, pcm = mono_pcm16(reference)
    if frames != end - first or digest(pcm) != source["pcmSha256"]:
        raise ValueError("The retained PCM or its frame range has changed.")
    return project, source, (first, end), reference, pcm


def prepare_receiving_media(project_path, timeline_path, source_path, output):
    project, source, (first, end), reference, _ = checked_handoff(project_path, timeline_path, source_path)
    if first <= 0:
        raise ValueError("The placement exercise requires a nonzero target start.")
    export_end = end + 128
    if export_end > (2_000_000 - 44) // 2:
        raise ValueError("The export extent exceeds the acceptance byte limit.")
    silence = encode_mono_pcm16(bytes(export_end * 2))
    placement = {
        "format": "OSTF-RetainedReceivingMedia-1",
        "dawprojectSha256": digest(project),
        "sourceArchive": source["archiveIdentity"],
        "sampleRateHz": RATE,
        "importFrameRange": [0, end - first],
        "targetFrameRange": [first, end],
        "exportFrameRange": [0, export_end],
        "retainedWaveSha256": digest(reference),
        "extentWaveSha256": digest(silence),
    }
    output.mkdir()
    (output / "retained.wav").write_bytes(reference)
    (output / "silent-extent.wav").write_bytes(silence)
    (output / "placement.json").write_text(json.dumps(placement, indent=2) + "\n", encoding="utf-8")
    return placement


def check(project_path, timeline_path, source_path, saved_path, export_path, export_start, host_build,
          receiving_timeline_path=None, *, float_render_gain_db=None, float_render_channel=None,
          handoff_report_path=None, reviewed_export=None, verified_render_subjects=None):
    handoff = checked_handoff(project_path, timeline_path, source_path, reviewed_export=reviewed_export)
    return check_saved_capture(
        handoff, read_bounded(saved_path, 64 * 1024 * 1024), read_bounded(export_path, 2_000_000),
        export_start, host_build,
        receiving_timeline=read_bounded(receiving_timeline_path, 65536) if receiving_timeline_path is not None else None,
        handoff_bytes=read_bounded(handoff_report_path, 65536) if handoff_report_path is not None else None,
        reviewed_source=reviewed_export is not None, verified_render_subjects=verified_render_subjects,
        float_render_gain_db=float_render_gain_db, float_render_channel=float_render_channel,
    )


def check_saved_capture(handoff, saved, captured, export_start, host_build, *,
                        receiving_timeline=None, handoff_bytes=None, reviewed_source=False,
                        verified_render_subjects=None, float_render_gain_db=None, float_render_channel=None):
    project, source, (first, end), reference, pcm = handoff
    handoff_identity = None
    render_review = None
    if handoff_bytes is not None:
        if verified_render_subjects is not None:
            source = {**source, "retainedRenderSubjects": verified_render_subjects}
        render_review = verify_export_handoff(json.loads(handoff_bytes), source, digest(project), [first, end])
        handoff_identity = digest(handoff_bytes)
    if saved in (project, captured, reference):
        raise ValueError("Provide the receiving DAW's saved project as a separate artifact.")
    if float_render_channel is not None and (float_render_gain_db is None or float_render_channel not in ("left", "right")):
        raise ValueError("A stereo channel requires a Float32 render gain and left or right selection.")
    if float_render_gain_db is None:
        captured_frames, actual = mono_pcm16(captured)
    else:
        captured_frames, actual = float32_wave(captured, 1 if float_render_channel is None else 2)
    export_end = export_start + captured_frames
    if not (0 <= export_start <= max(0, first - 1) and end < export_end):
        raise ValueError("The export must cover the placed clip and the surrounding silence.")
    if float_render_gain_db is None:
        expected = bytes((first - export_start) * 2) + pcm + bytes((export_end - end) * 2)
        different_frame = next((frame for frame, (played, wanted) in enumerate(zip(
            struct.iter_unpack("<h", actual), struct.iter_unpack("<h", expected), strict=True
        ), export_start) if played != wanted), None)
    else:
        different_frame, peak_error = compare_float_render(
            actual, pcm, export_start, first, end, float_render_gain_db, float_render_channel
        )
    report = {
        "format": "OSTF-RetainedDawprojectDawCapture-1", "hostBuildDeclared": host_build,
        "dawprojectSha256": digest(project), "sourceArchive": source["archiveIdentity"],
        "savedHostProjectSha256": digest(saved), "exportWaveSha256": digest(captured),
        "exportPcmSha256": digest(actual), "targetFrameRange": [first, end],
        "exportFrameRange": [export_start, export_end], "sampleRateHz": RATE,
        "matches": different_frame is None, "firstDifferentTimelineFrame": different_frame,
    }
    if float_render_gain_db is not None:
        report["comparison"] = {
            "mode": "float32-render", "expectedGainDb": float_render_gain_db,
            "maximumAbsoluteError": peak_error, "absoluteTolerance": FLOAT_TOLERANCE,
            "surroundingSilenceTolerance": 0,
        }
        if float_render_channel is not None:
            report["comparison"]["channel"] = float_render_channel
    if reviewed_source:
        report["sourceVerification"] = "reviewed-ostfp-and-receipt-replay"
    if receiving_timeline is not None:
        report["receivingTimeline"] = {
            **check_host_timeline(json.loads(receiving_timeline), report), "receiptSha256": digest(receiving_timeline),
        }
    if handoff_identity is not None:
        report["dawprojectHandoffReportSha256"] = handoff_identity
        if render_review is not None:
            report["retainedRenderReview"] = render_review
        for field in ("suppliedPreset", "bakedAutomationLaneIds"):
            if field in source:
                report[field] = source[field]
    return report


def verify_export_handoff(handoff, source, project_digest, frame_range):
    if not isinstance(handoff, dict):
        raise ReceivingHandoffError("SDK.INVALID_STRUCTURE", "Expected a DAWproject handoff record.",
                                    project_digest, target_id="handoff", pointer="")
    expected = {"format": "OSTF-RetainedDawprojectHandoff-1", "dawprojectSha256": project_digest,
                "targetFrameRange": frame_range, "sampleRateHz": RATE, "wavePath": WAVE_PATH,
                "archiveIdentity": source["archiveIdentity"], "receiptSha256": source["receiptSha256"],
                "waveSha256": source["waveSha256"], "pcmSha256": source["pcmSha256"],
                "sourceTickCoverage": source["coverage"]}
    changed = [field for field, value in expected.items() if handoff.get(field) != value]
    for field in ("suppliedPreset", "bakedAutomationLaneIds", "reviewedRequiredCompanions"):
        if handoff.get(field) != source.get(field):
            changed.append(field)
    if changed:
        raise ValueError(f"The DAWproject handoff report differs from the observed source: {', '.join(changed)}.")
    field = "retainedRenderSubjects"
    if field not in handoff and field not in source:
        return None
    subjects = handoff.get(field)
    if (not isinstance(subjects, dict) or set(subjects) != set(RETAINED_RENDER_SUBJECT_NAMES)
            or any(not isinstance(identity, dict) or set(identity) != {"sha256", "byteLength"}
                   or not isinstance(identity["sha256"], str) or not re.fullmatch("[a-f0-9]{64}", identity["sha256"])
                   or type(identity["byteLength"]) is not int or not 0 <= identity["byteLength"] <= 2_000_000
                   for identity in subjects.values())):
        raise ReceivingHandoffError("SDK.INVALID_STRUCTURE", "The DAWproject handoff must identify all retainedRenderSubjects.",
                                    project_digest, target_id="handoff", pointer="/retainedRenderSubjects")
    if field not in source:
        return {"status": "source-review-required"}
    for name, identity in subjects.items():
        if identity != source[field].get(name):
            raise ReceivingHandoffError("SDK.STALE_ARTIFACT", "A retained render subject differs from the reviewed source.",
                                        project_digest, target_id="handoff", pointer=f"/retainedRenderSubjects/{name}")
    return {"status": "verified", "subjects": subjects}



def check_process_playback(reference, export_path, pcm_path, receipt_path, capture_start):
    """Compare a process capture across the same extent as a checked stereo export."""
    directory = str(Path(__file__).resolve().parent / "tools-editing")
    if directory not in sys.path:
        sys.path.insert(0, directory)
    compare_playback = import_module("check_sidechain_daw_wave").compare_playback
    payload = read_bounded(export_path, 2_000_000)
    sample_rate = reference.get("sampleRateHz", RATE)
    frames, samples = float32_wave(payload, 2, sample_rate)
    first, end = reference["exportFrameRange"]
    if digest(payload) != reference["exportWaveSha256"] or frames != end - first:
        raise ValueError("The stereo export has changed since the source and placement checks.")
    report = compare_playback({"sampleRateHz": sample_rate, "frames": frames}, pcm_path, receipt_path, capture_start, samples)
    return {**report, "scope": "process-loopback", "referenceWaveSha256": reference["exportWaveSha256"],
            "exportTimelineFrameRange": [first, end], "sampleValuesExactlyEqual": report["maxAbsoluteError"] == 0}


def main():
    if sys.argv[1:2] == ["--prepare-receiving-media"]:
        parser = argparse.ArgumentParser(description="Extract checked WAVs and a placement plan for an audio receiver.")
        parser.add_argument("--prepare-receiving-media", required=True, type=Path, metavar="OUTPUT")
        parser.add_argument("dawproject", type=Path)
        parser.add_argument("timeline_report", type=Path)
        parser.add_argument("source_observation", type=Path)
        args = parser.parse_args()
        try:
            placement = prepare_receiving_media(args.dawproject, args.timeline_report, args.source_observation,
                                                args.prepare_receiving_media)
        except ReceivingHandoffError as error:
            parser.exit(2, json.dumps(error.report) + "\n")
        except (OSError, ValueError, KeyError, TypeError, BadZipFile) as error:
            parser.exit(2, f"{error}\n")
        print(json.dumps(placement, indent=2))
        return 0
    parser = argparse.ArgumentParser(description=__doc__,
                                     epilog="Use --prepare-receiving-media OUTPUT DAWPROJECT TIMELINE SOURCE to stage the import files.")
    parser.add_argument("dawproject", type=Path)
    parser.add_argument("timeline_report", type=Path, help="Reopened DAWproject report")
    parser.add_argument("source_observation", type=Path, help="Native reader observation of the source OSTFP")
    parser.add_argument("saved_project", type=Path)
    parser.add_argument("export_wave", type=Path, help="48 kHz PCM16 or IEEE Float32 WAV from the receiving DAW")
    parser.add_argument("--export-start-frame", required=True, type=int, help="Timeline origin of the supplied export")
    parser.add_argument("--host-build", required=True, help="Declared receiving product, build, OS and architecture")
    parser.add_argument("--receiving-timeline", type=Path, help="Saved receiving host timeline observations")
    parser.add_argument("--handoff-report", type=Path, help="Bind the capture to the DAWproject export report and verified preset")
    parser.add_argument("--float-render-gain-db", type=float,
                        help="Compare Float32 output against the declared route gain in dB")
    parser.add_argument("--float-render-channel", choices=("left", "right"),
                        help="Select one channel from a stereo Float32 export")
    parser.add_argument("--process-playback", nargs=3, metavar=("PCM", "RECEIPT", "CAPTURE_START"),
                        help="Compare both channels of a continuous 48 kHz process capture with the checked stereo export")
    args = parser.parse_args()
    if args.process_playback and (args.float_render_gain_db is None or args.float_render_channel is not None):
        parser.error("Use --process-playback with --float-render-gain-db to check both stereo channels.")
    inputs = (args.dawproject, args.timeline_report, args.source_observation, args.saved_project, args.export_wave,
              args.export_start_frame, args.host_build, args.receiving_timeline)
    try:
        if args.process_playback:
            left, right = (check(*inputs, float_render_gain_db=args.float_render_gain_db, float_render_channel=channel,
                                 handoff_report_path=args.handoff_report)
                           for channel in ("left", "right"))
            pcm, receipt, start = args.process_playback
            playback = check_process_playback(left, args.export_wave, Path(pcm), Path(receipt), int(start))
            report = {"matches": left["matches"] and right["matches"] and playback["matches"],
                      "leftExport": left, "rightExport": right, "processPlayback": playback}
        else:
            report = check(*inputs, float_render_gain_db=args.float_render_gain_db,
                           float_render_channel=args.float_render_channel, handoff_report_path=args.handoff_report)
    except ReceivingHandoffError as error:
        parser.exit(2, json.dumps(error.report) + "\n")
    except (OSError, ValueError, KeyError, TypeError, BadZipFile, WaveError) as error:
        parser.exit(2, f"{error}\n")
    print(json.dumps(report, indent=2))
    return 0 if report["matches"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
