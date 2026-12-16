# SPDX-License-Identifier: MIT
"""Replay saved two-host captures of the retained gain/filter/delay effect."""

from argparse import ArgumentParser
from importlib import import_module
from io import BytesIO
import json
from math import isclose
from pathlib import Path, PureWindowsPath
import re
import struct
import wave

from ostf_sdk import SDK_VERSION
from preset_map_inputs import read_bounded

receiver = import_module("receive-retained-effect")
capture = import_module("check-retained-dawproject-capture")
digest = receiver.digest
RATE = capture.RATE


def reaper_route(source, start, end):
    body = source.decode("utf-8").replace("\r\n", "\n")
    position = re.findall(r"^      POSITION (\S+)$", body, re.M)
    length = re.findall(r"^      LENGTH (\S+)$", body, re.M)
    media = re.findall(r'^        FILE "([^"]+)"', body, re.M)
    required_lines = ("  MASTER_VOLUME 1 0 -1 -1 1", "  MASTERMUTESOLO 0", "    VOLPAN 1 0 1 -1 1",
                      "    MUTESOLO 0 0 0", "    MAINSEND 1 0", "      SOFFS 0", "      LOOP 0",
                      "      VOLPAN 1 0 1 -1", "      PLAYRATE 1 1 0 -1 0 0.0025",
                      "      FADEIN 1 0 0 1 0 0 0 1 0 0 1 0 0", "      FADEOUT 1 0 0 1 0 0 0 1 0 0 1 0 0")
    saved_fields = set(body.splitlines())
    if (body.count("\n  <TRACK ") != 1 or body.count("\n    <ITEM\n") != 1
            or len(position) != 1 or len(length) != 1 or len(media) != 1
            or PureWindowsPath(media[0]).name != "retained.wav"
            or not isclose(float(position[0]) * RATE, start, rel_tol=0, abs_tol=1e-6)
            or not isclose(float(length[0]) * RATE, end - start, rel_tol=0, abs_tol=1e-6)
            or not saved_fields.issuperset(required_lines)
            or re.search(r"^ {4,}(<FXCHAIN|<\w*ENV|AUXRECV|HWOUT)\b|^ +PT\b", body, re.M)):
        raise ValueError("The saved REAPER project differs from the retained placement.")


def transit_route(source, start, end):
    project = receiver.inventory_contract.load_json(source)
    audio_track, master = project["tracks"]
    media, = project["sources"]
    clip, = (clip for lane in audio_track["playlists"] for clip in lane["clips"])
    if ((audio_track["kind"], master["kind"], project["sample_rate"]) != ("Audio", "Master", RATE)
            or (clip["start"], clip["length"]) != (start, end - start)
            or clip["content"]["Audio"] != {"source": media["id"], "offset": 0}
            or media["path"] != "Audio Files/Retained effect.wav"
            or (media["frames"], media["sample_rate"], media["channels"]) != (end - start, RATE, 1)
            or project["busses"] or clip["muted"] or clip["fade_in"]["len"] or clip["fade_out"]["len"]
            or clip["gain_db"] or clip["gain_env"] or clip["stretch"] != 1 or clip["looping"]):
        raise ValueError("The saved Transit project differs from the retained placement.")
    for track in (audio_track, master):
        mixer = track["mixer"]
        if (track["instrument"] or mixer["output"] != "Main" or mixer["mute"] or mixer["volume_db"]
                or mixer["pan"] != ([0] if track["kind"] == "Audio" else [-1, 1]) or mixer["solo"]
                or mixer["trim_db"] or mixer["phase_invert"] or track["automation"]
                or any(mixer["inserts"]) or any(mixer["sends"])):
            raise ValueError("The saved Transit project adds unsupported routing or processing.")


def capture_limits(transit):
    prefix = "fallback" if transit else "missing"
    extension = "transit" if transit else "rpp"
    limits = {f"{prefix}-inventory.json": 65536, f"{prefix}-selection.json": 65536,
              "listed-inventory.json": 65536, "listed-selection.json": 65536,
              "host-report.json": 65536, "retained.wav": 2_000_000}
    for phase in ("fallback", "reopen"):
        limits[f"{phase}.{extension}"] = 131072
        limits[f"{phase}.wav"] = 2_000_000
    if transit:
        limits["Audio Files/Retained effect.wav"] = 2_000_000
    return limits


def check_capture(files, source, receipt, pin, *, transit):
    inventory_name = "fallback-inventory.json" if transit else "missing-inventory.json"
    inventory = files[inventory_name]
    report, payload = receiver.prepare(source, receipt, pin, inventory)
    if payload is None or files["retained.wav"] != payload:
        raise ValueError("The receiving inventory and OSTFP did not reproduce the saved retained WAV.")
    selection_name = "fallback-selection.json" if transit else "missing-selection.json"
    saved = json.loads(files[selection_name])
    # Earlier captures predate these fields. Their values come from the
    # freshly checked opening and receipt, and must agree when recorded.
    for field in ("externalAssetFindings", "retainedRenderSubjects"):
        if field not in saved:
            saved[field] = report[field]
    saved_render = saved.get("portableRender")
    current_render = report.get("portableRender")
    if isinstance(saved_render, dict) and isinstance(current_render, dict) and "preflight" in current_render:
        saved_render.setdefault("preflight", current_render["preflight"])
    if report != saved:
        raise ValueError("The saved receive report differs from the replayed selection.")
    listed = files["listed-inventory.json"]
    excluded, excluded_payload = receiver.prepare(source, receipt, pin, listed)
    if (excluded_payload is not None or excluded.get("code") != "HANDOFF_NATIVE_EFFECT_LISTED"
            or excluded != json.loads(files["listed-selection.json"])):
        raise ValueError("The installed-effect control did not refuse the fallback-only receive path.")
    first, end = report["targetFrameRange"]
    frames, pcm = capture.mono_pcm16(payload)
    observation = json.loads(files["host-report.json"])
    export_end = end + 128
    if frames != end - first or observation["targetFrameRange"] != [first, end] or observation["exportFrameRange"] != [0, export_end]:
        raise ValueError("Saved host observation has a different presentation range.")
    if transit:
        media_frames, media = capture.float32_wave(files["Audio Files/Retained effect.wav"], 1)
        if (media_frames != frames or any(sample != value / 32768 for (sample,), (value,) in
                                            zip(struct.iter_unpack("<f", media), struct.iter_unpack("<h", pcm), strict=True))):
            raise ValueError("The Transit media copy differs from the selected retained waveform.")
    runs = {}
    extension = "transit" if transit else "rpp"
    for phase in ("fallback", "reopen"):
        project = files[f"{phase}.{extension}"]
        rendered = files[f"{phase}.wav"]
        if transit:
            transit_route(project, first, end)
            count, actual = capture.float32_wave(rendered, 2)
            if count != export_end:
                raise ValueError("The Transit render has a different extent.")
            findings = [capture.compare_float_render(actual, pcm, 0, first, end, -3, channel)
                        for channel in ("left", "right")]
            if any(mismatch is not None for mismatch, _ in findings):
                raise ValueError("The Transit render differs from the placed retained waveform.")
            error = {"maxFloat32Error": max(peak for _, peak in findings)}
        else:
            reaper_route(project, first, end)
            with wave.open(BytesIO(rendered), "rb") as wav:
                if wav.getparams()[:4] != (2, 3, RATE, export_end):
                    raise ValueError("Expected a stereo PCM24 render of the complete presentation interval.")
                actual = wav.readframes(export_end)
            expected = (bytes(first * 6) + b"".join((b"\0" + value) * 2
                        for value, in struct.iter_unpack("<2s", pcm)) + bytes((export_end - end) * 6))
            if actual != expected:
                raise ValueError("The REAPER render differs from the placed retained waveform.")
            error = {"maxPcm24Error": 0}
        runs[phase] = {"projectSha256": digest(project), "pcmSha256": digest(actual), **error}
    if runs["fallback"]["pcmSha256"] != runs["reopen"]["pcmSha256"] or runs != observation["observations"]:
        raise ValueError("The rendered audio changed after reopening or differs from the recorded observations.")
    return {"hostDeclared": observation["host"], "selection": report, "observations": runs}


def read_capture(directory, *, transit):
    return {name: read_bounded(directory / name, maximum) for name, maximum in capture_limits(transit).items()}


def check_host(directory, source, receipt, pin, *, transit):
    return check_capture(read_capture(directory, transit=transit), source, receipt, pin, transit=transit)


def check_required_preset_recovery(inputs, captures, reports):
    archive, archive_pin, receipt_path, receipt_pin, preset_path = inputs
    source = read_bounded(Path(archive), receiver.LIMITS.max_archive_bytes)
    if digest(source) != archive_pin:
        raise receiver.SdkError("SDK.STALE_ARTIFACT", "Recovery archive does not match the opening assessment SHA-256.",
                                pointer="/originalIdentity/sha256")
    receipt = read_bounded(Path(receipt_path), 65536)
    if digest(receipt) != receipt_pin:
        raise receiver.SdkError("SDK.STALE_ARTIFACT", "Recovery receipt does not match the reviewed SHA-256.",
                                pointer="/receipt/sha256")
    preset = read_bounded(Path(preset_path), receiver.PRESET_LIMIT)
    wrong = bytes([preset[0] ^ 1]) + preset[1:] if preset else b"\0"
    recovery = []
    for inventory_name, files, observed in zip(
            ("missing-inventory.json", "fallback-inventory.json"), captures, reports, strict=True):
        inventory = files[inventory_name]
        refusals = {}
        for case, supplied, expected in (("missing", None, "SDK.UNRESOLVED_RESOURCE"),
                                         ("mismatched", wrong, "SDK.STALE_ARTIFACT")):
            report, payload = receiver.prepare(source, receipt, receipt_pin, inventory, external_preset=supplied)
            finding = next((row for row in report.get("findings", ())
                            if row["code"] == expected and row["targetId"] == "required-preset"), None)
            if (payload is not None or report.get("code") != "HANDOFF_PREVIEW_BLOCKED"
                    or finding is None):
                raise ValueError("Recovery did not refuse a missing or mismatched required preset.")
            refusals[case] = finding
        restored, wav = receiver.prepare(source, receipt, receipt_pin, inventory, external_preset=preset)
        if restored.get("status") != "retained-audio" or wav != files["retained.wav"]:
            raise ValueError("Recovery did not reproduce the checked host waveform.")
        for field in ("retainedRenderSubjects", "coverage", "targetFrameRange", "wavSha256"):
            if restored[field] != observed["selection"][field]:
                raise ValueError(f"Recovered render differs from the observed host selection: {field}")
        if restored["archiveIdentity"]["sha256"] != archive_pin:
            raise ValueError("Recovered selection refers to a different archive.")
        recovery.append({"hostDeclared": observed["hostDeclared"], "status": restored["status"],
                         "archiveIdentity": restored["archiveIdentity"],
                         "preset": restored["suppliedPreset"], "wavSha256": restored["wavSha256"],
                         "wavByteLength": len(wav),
                         "receiptSha256": receipt_pin, "portablePreflight": restored["portableRender"]["preflight"],
                         "targetFrameRange": restored["targetFrameRange"], "refusals": refusals,
                         "scope": "replay-against-recorded-host-audio"})
    return recovery


def bind_native_recovery(path, pin, host_recovery):
    raw = read_bounded(path, 4_000_000)
    if digest(raw) != pin:
        raise receiver.SdkError("SDK.STALE_ARTIFACT", "The native recovery report differs from the reviewed SHA-256.",
                                pointer="/nativeRecoveryReport/sha256")
    report = json.loads(raw)
    if report["abiVersion"] != 1 or report["sdkVersion"] != SDK_VERSION:
        raise receiver.SdkError("SDK.UNSUPPORTED_FORMAT", "The native recovery report has a different SDK or Package C ABI version.",
                                pointer="/nativeRecoveryReport")
    cases = report["cases"]["portablePresetRecovery"]
    verified = cases["verified"]
    withdrawn = cases["withdrawn"]
    if (verified != cases["restored"] or verified["waveIdentity"] != withdrawn["waveIdentity"]
            or verified["nativeOpening"]["operations"]["offlineRender"]["status"] != "requires-check"
            or withdrawn["nativeOpening"]["operations"]["offlineRender"]["status"] != "blocked"
            or withdrawn["preview"]["code"] != "HANDOFF_PREVIEW_BLOCKED"
            or "portableRender" in withdrawn["preview"]):
        raise receiver.SdkError("SDK.STALE_ARTIFACT", "The native report does not verify withdrawal and successful restoration.",
                                pointer="/nativeRecoveryReport/cases/portablePresetRecovery")
    preview = verified["preview"]
    if preview["status"] != "retained-audio" or preview["wavSha256"] != verified["waveIdentity"]["sha256"]:
        raise receiver.SdkError("SDK.STALE_ARTIFACT", "The native recovery report identifies a different exported WAV.",
                                pointer="/nativeRecoveryReport/cases/portablePresetRecovery/verified/waveIdentity")
    clock = preview["sourceClockBoundaries"]
    target_frames = [clock[0]["sampleFrame"], clock[-1]["sampleFrame"]]
    for host in host_recovery:
        if (host["targetFrameRange"] != target_frames or host["archiveIdentity"] != preview["archiveIdentity"]
                or host["archiveIdentity"] != verified["nativeOpening"]["originalIdentity"]
                or host["archiveIdentity"] != withdrawn["nativeOpening"]["originalIdentity"]
                or host["receiptSha256"] != preview["receiptSha256"]
                or host["receiptSha256"] != withdrawn["preview"]["receiptSha256"]
                or host["preset"]["identity"] != preview["suppliedPreset"]["identity"]
                or host["portablePreflight"] != preview["portableRender"]["preflight"]
                or verified["waveIdentity"] != {"sha256": host["wavSha256"], "byteLength": host["wavByteLength"]}):
            raise receiver.SdkError("SDK.STALE_ARTIFACT",
                                    "The native recovery and recorded host audio do not identify the same offline handoff.",
                                    pointer="/nativeRecoveryReport/cases/portablePresetRecovery/verified")
    return {"reportIdentity": {"sha256": pin, "byteLength": len(raw)},
            "sdkVersion": report["sdkVersion"], "packageAbiVersion": report["abiVersion"],
            "archiveIdentity": preview["archiveIdentity"], "wavIdentity": verified["waveIdentity"]}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("receipt", type=Path)
    parser.add_argument("reaper_capture", type=Path)
    parser.add_argument("transit_capture", type=Path)
    parser.add_argument("--receipt-sha256", required=True)
    parser.add_argument("--required-preset-recovery", nargs=5,
                        metavar=("ARCHIVE", "ARCHIVE_SHA256", "RECEIPT", "RECEIPT_SHA256", "PRESET"),
                        help="Replay a pinned required-preset recovery against the two saved host captures")
    parser.add_argument("--native-recovery-report", nargs=2, metavar=("REPORT", "SHA256"),
                        help="Bind the reviewed Package C recovery report to the recorded host audio")
    parser.add_argument("--retain", type=Path, help="New directory for the exact inputs used from both host captures")
    args = parser.parse_args()
    if not re.fullmatch(r"[0-9a-f]{64}", args.receipt_sha256):
        parser.error("--receipt-sha256 requires a lowercase SHA-256 digest.")
    if args.required_preset_recovery and any(not re.fullmatch(r"[0-9a-f]{64}", args.required_preset_recovery[i])
                                            for i in (1, 3)):
        parser.error("--required-preset-recovery requires lowercase archive and receipt SHA-256 digests.")
    if args.native_recovery_report and (not args.required_preset_recovery
                                        or not re.fullmatch(r"[a-f0-9]{64}", args.native_recovery_report[1])):
        parser.error("--native-recovery-report requires --required-preset-recovery and a lowercase SHA-256.")
    source = read_bounded(args.archive, receiver.LIMITS.max_archive_bytes)
    receipt = read_bounded(args.receipt, 65536)
    reaper = read_capture(args.reaper_capture, transit=False)
    transit = read_capture(args.transit_capture, transit=True)
    reports = [check_capture(files, source, receipt, args.receipt_sha256, transit=is_transit)
               for files, is_transit in ((reaper, False), (transit, True))]
    result = {"archiveSha256": digest(source), "receivers": reports}
    if args.required_preset_recovery:
        try:
            result["requiredPresetRecovery"] = check_required_preset_recovery(
                args.required_preset_recovery, (reaper, transit), reports)
            if args.native_recovery_report:
                native_report, native_pin = args.native_recovery_report
                try:
                    result["nativeRecoveryEvidence"] = bind_native_recovery(
                        Path(native_report), native_pin, result["requiredPresetRecovery"],
                    )
                except (KeyError, TypeError, json.JSONDecodeError, UnicodeError) as error:
                    raise receiver.SdkError("SDK.INVALID_ARGUMENT", "Malformed Package C recovery report.",
                                            pointer="/nativeRecoveryReport") from error
        except receiver.SdkError as error:
            target_id = {"/originalIdentity/sha256": "archive", "/receipt/sha256": "receipt"}.get(error.pointer)
            if error.pointer and error.pointer.startswith("/nativeRecoveryReport"):
                target_id = "nativeRecoveryReport"
            if target_id is None or error.diagnostic.code not in (
                "SDK.STALE_ARTIFACT", "SDK.UNSUPPORTED_FORMAT", "SDK.INVALID_ARGUMENT",
            ):
                raise
            print(json.dumps({"status": "refused", "code": error.diagnostic.code, "targetId": target_id,
                              "pointer": error.pointer, "cause": error.diagnostic.message}))
            return 1
    if args.retain:
        args.retain.mkdir()
        for label, files in (("reaper", reaper), ("transit", transit)):
            for name, data in files.items():
                path = args.retain / label / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(data)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    raise SystemExit(main())
