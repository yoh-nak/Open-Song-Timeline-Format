# SPDX-License-Identifier: MIT
"""Project a checked retained render and an authorized WAV into one receiving session."""

import argparse
from base64 import b64decode, b64encode
from importlib import import_module
from io import BytesIO
import json
from math import isfinite
from pathlib import Path
import struct
from wave import Error as WaveError, open as open_wave
from zipfile import ZipFile

from ostf_sdk import SdkError
from ostfp_handoff_preview import (
    LIMITS, PCM_FRAME_LIMIT, PRESET_LIMIT, digest, encode_mono_pcm16, mono_pcm16, write_new_handoff_file,
)
from preset_map_inputs import read_bounded

receiver = import_module("receive-retained-effect")
placement = import_module("place-external-ostfp-audio").placement
dawproject = import_module("export-retained-dawproject")
RATE = dawproject.RATE
EXTERNAL_PATH = "audio/external.wav"


def prepare(source, receipt, receipt_sha256, inventory, audio, asset_id, region_id, *, preset=None):
    assets = {asset_id: audio}
    if preset is not None:
        preset_id = json.loads(receipt)["subjects"]["externalPreset"]["id"]
        if preset_id == asset_id:
            raise ValueError("The preset and audio selections must identify different assets.")
        assets[preset_id] = preset
    review, retained = receiver.prepare(source, receipt, receipt_sha256, inventory, external_assets=assets)
    if retained is None:
        return review, None, None
    if review.get("sampleRateHz", RATE) != RATE:
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "The receiving fixture requires 48 kHz retained audio.")
    external = placement(source, assets, digest(source), asset_id, region_id)
    first, end = review["targetFrameRange"]
    second, stop = external["targetFrameRange"]
    if not 0 <= first < end < second < stop or stop >= PCM_FRAME_LIMIT:
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "The fixture needs two bounded, separated audio regions in timeline order.")
    retained_frames, retained_pcm = mono_pcm16(retained)
    if retained_frames != end - first:
        raise ValueError("The verified retained WAV differs from its planned length.")
    _, external_pcm = mono_pcm16(audio)
    source_first, source_end = external["sourceFrameRange"]
    crop = external_pcm[source_first * 2:source_end * 2]
    external_wave = encode_mono_pcm16(crop)
    tracks = [
        ("retained", "Retained render", dawproject.WAVE_PATH, first, retained_frames, retained),
        ("external", "Authorized external audio", EXTERNAL_PATH, second, stop - second, external_wave),
    ]
    bundle = dawproject.audio_dawproject(
        tracks, application="OSTF SDK two-region handoff", title="OSTF two-region handoff",
        comment="Keep the source OSTFP for the native device, preset references and editable tracks.",
    )
    report = {
        "status": "ready", "format": "OSTF-TwoRegionReceivingHandoff-1", "sampleRateHz": RATE,
        "archiveIdentity": review["archiveIdentity"], "receiptSha256": receipt_sha256,
        "dawprojectSha256": digest(bundle), "savedNativeState": review["savedState"],
        "nativeDeviceDiagnostic": review["nativeEffectDiagnostic"],
        "retained": {"wavePath": dawproject.WAVE_PATH, "waveSha256": review["wavSha256"],
                     "targetFrameRange": [first, end], "subjects": review["retainedRenderSubjects"]},
        "external": {**external, "wavePath": EXTERNAL_PATH, "croppedWaveSha256": digest(external_wave)},
        "silenceBetweenClips": [end, second],
    }
    expected = bytes(first * 2) + retained_pcm + bytes((second - end) * 2) + crop
    return report, bundle, expected


def compare_render(expected, actual, report, *, stereo=False):
    if stereo:
        with open_wave(BytesIO(actual), "rb") as stream:
            if stream.getparams()[:3] != (2, 2, RATE):
                raise ValueError("Expected a 48 kHz stereo PCM16 WAV.")
            frames = stream.getnframes()
            pcm = stream.readframes(frames)
            if len(pcm) != frames * 4:
                raise ValueError("The stereo WAV payload is shorter than declared.")
    else:
        frames, pcm = mono_pcm16(actual)
    first, stop = report["retained"]["targetFrameRange"][0], report["external"]["targetFrameRange"][1]
    if frames < stop:
        return {"status": "refused", "code": "HANDOFF_TRUNCATED_RENDER", "frames": frames, "requiredThroughFrame": stop}
    reference = expected + bytes(frames * 2 - len(expected))
    stride = 4 if stereo else 2
    for frame in range(frames):
        offset = frame * stride
        sample = reference[frame * 2:frame * 2 + 2]
        if sample * (stride // 2) != pcm[offset:offset + stride]:
            end, second = report["silenceBetweenClips"]
            area = ("leading-silence" if frame < first else "retained" if frame < end else
                    "silence-between" if frame < second else "external" if frame < stop else "trailing-silence")
            finding = {"status": "refused", "code": "HANDOFF_PCM_MISMATCH", "zone": area, "frame": frame}
            if stereo:
                finding["channels"] = [channel for index, channel in enumerate(("left", "right"))
                                       if sample != pcm[offset + index * 2:offset + index * 2 + 2]]
            return finding
    return {"status": "matched", "frames": frames, "pcmSha256": digest(pcm)}


def check_receiving_project(package, report):
    actual = digest(package)
    expected = report["dawprojectSha256"]
    if actual == expected:
        return {"status": "matched", "sha256": actual}
    return {"status": "refused", "code": "SDK.STALE_ARTIFACT", "pointer": "/receivingProject",
            "expectedSha256": expected, "observedSha256": actual,
            "cause": "The saved DAWproject differs from the export verified against the current OSTFP."}


def check_browser(browser, package, expected, report):
    freshness = check_receiving_project(package, report)
    if freshness["status"] != "matched":
        return freshness
    harness = import_module("check-retained-dawproject-web-audio")
    paths = (dawproject.WAVE_PATH, EXTERNAL_PATH)
    with ZipFile(BytesIO(package)) as archive:
        members = {"xml": b64encode(harness.read_entry(archive, "project.xml", 65536)).decode("ascii"),
                   "waves": {path: b64encode(harness.read_entry(archive, path, LIMITS.max_expanded_bytes)).decode("ascii")
                             for path in paths}}
    capture = harness.browser_capture_members(browser, members, "two-region-dawproject-web-audio.js")
    first, end = report["retained"]["targetFrameRange"]
    second, stop = report["external"]["targetFrameRange"]
    if capture["clips"] != [{"path": paths[0], "first": first, "end": end},
                            {"path": paths[1], "first": second, "end": stop}]:
        raise ValueError("The browser read a different arrangement.")
    actual = b64decode(capture["float32"], validate=True)
    if len(actual) != (stop + 128) * 4:
        raise ValueError("The browser rendered a different number of frames.")
    for start, finish in ((0, first), (end, second), (stop, stop + 128)):
        if any(value for (value,) in struct.iter_unpack("<f", actual[start * 4:finish * 4])):
            raise ValueError(f"The browser rendered nonzero audio in the silence range [{start}, {finish}).")
    quantized = bytearray()
    for (sample,) in struct.iter_unpack("<f", actual):
        if not isfinite(sample):
            raise ValueError("The browser returned a non-finite or out-of-range sample.")
        code = round(sample * 32768)
        if not -32768 <= code <= 32767:
            raise ValueError("The browser returned a non-finite or out-of-range sample.")
        quantized.extend(struct.pack("<h", code))
    return {"host": capture["browser"], "capturedFloat32Sha256": digest(actual),
            "pcm16Quantization": "nearest-ties-to-even",
            **compare_render(expected, encode_mono_pcm16(quantized), report)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("receipt", type=Path)
    parser.add_argument("inventory", type=Path)
    parser.add_argument("external_wave", type=Path)
    parser.add_argument("--receipt-sha256", required=True)
    parser.add_argument("--asset-id", required=True)
    parser.add_argument("--region-id", required=True)
    parser.add_argument("--external-preset", type=Path)
    project_file = parser.add_mutually_exclusive_group()
    project_file.add_argument("--output", type=Path, help="New DAWproject ZIP")
    project_file.add_argument("--verify-project", type=Path,
                              help="Check a previously exported DAWproject against the current OSTFP and receipt")
    renders = parser.add_mutually_exclusive_group()
    renders.add_argument("--renders", nargs=2, type=Path, metavar=("SAVED_WAV", "REOPENED_WAV"),
                         help="Verify mono PCM16 renders from frame zero, allowing silent trailing frames")
    renders.add_argument("--stereo-renders", nargs=2, type=Path, metavar=("SAVED_WAV", "REOPENED_WAV"),
                         help="Verify unity stereo PCM16 renders from frame zero, allowing silent trailing frames")
    parser.add_argument("--browser", type=Path, help="Render the saved bundle in two fresh Chromium processes")
    args = parser.parse_args()
    try:
        report, bundle, expected = prepare(
            read_bounded(args.archive, LIMITS.max_archive_bytes), read_bounded(args.receipt, 65536), args.receipt_sha256,
            read_bounded(args.inventory, receiver.inventory_contract.INVENTORY_LIMIT),
            read_bounded(args.external_wave, LIMITS.max_expanded_bytes), args.asset_id, args.region_id,
            preset=read_bounded(args.external_preset, PRESET_LIMIT) if args.external_preset is not None else None,
        )
        reviewed_package = bundle
        if bundle is not None and args.verify_project is not None:
            reviewed_package = read_bounded(args.verify_project, LIMITS.max_expanded_bytes)
            freshness = check_receiving_project(reviewed_package, report)
            if freshness["status"] != "matched":
                print(json.dumps({**freshness, "archiveIdentity": report["archiveIdentity"]}, indent=2))
                return 1
            report["receivingProject"] = freshness
        if reviewed_package is not None and args.browser is not None:
            report["browserRenders"] = {name: check_browser(str(args.browser), reviewed_package, expected, report)
                                        for name in ("firstOpen", "reopen")}
            if any(result["status"] != "matched" for result in report["browserRenders"].values()):
                report["status"] = "refused"
        render_paths = args.renders or args.stereo_renders
        if bundle is not None and render_paths is not None:
            report["renders"] = {
                name: compare_render(expected, read_bounded(path, LIMITS.max_expanded_bytes), report,
                                     stereo=args.stereo_renders is not None)
                for name, path in zip(("saved", "reopened"), render_paths, strict=True)
            }
            if any(result["status"] != "matched" for result in report["renders"].values()):
                report["status"] = "refused"
        if report["status"] == "ready" and args.output is not None:
            write_new_handoff_file(args.output, bundle)
            report["status"] = "exported"
    except (OSError, ValueError, KeyError, WaveError, EOFError) as error:
        report = {"status": "refused", "code": error.diagnostic.code if isinstance(error, SdkError)
                  else "HANDOFF_INVALID_INPUT", "cause": str(error)}
    print(json.dumps(report, indent=2, allow_nan=False))
    return int(report["status"] == "refused")


if __name__ == "__main__":
    raise SystemExit(main())
