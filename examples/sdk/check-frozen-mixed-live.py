# SPDX-License-Identifier: MIT
"""Prepare and replay the mixed preset suite on the direct-route REAPER gate."""

from argparse import ArgumentParser
from base64 import b64encode
from importlib import import_module
import json
from pathlib import Path

from ostf_sdk import SdkError

from frozen_restore_boundary import BINDING_FORMAT

off = import_module("check-frozen-multi-preset-receive")
gate = import_module("check-frozen-daw-mixer-live")
receiver, audio, digest = off.receiver, off.audio, off.digest


def inputs(evidence, suite_sha256):
    offline = off.verify(evidence, suite_sha256)
    files = off.read_case(evidence, suite_sha256)
    load = receiver.fallback.load_json
    plan = load(files["plan.json"])
    lead, peer = plan["tracks"]
    if "mixer" in plan or (lead["channelId"], peer["channelId"]) != ("lead-channel", "peer-channel"):
        raise ValueError("Expected the direct unity mix from the reviewed two-track capture.")
    source = files["source.ostfp"]
    state_project = receiver.stage_draft_track_unfreeze_all(source, receiver.LIMITS,
                                                            expected_project_sha256=offline["archiveSha256"])
    project = receiver.inspect_edition_ostfp(state_project.output.copy_bytes(), receiver.LIMITS)
    slot, = project.inspect_production_device_chain(lead["channelId"])
    approved = slot.state_bytes.copy_bytes()
    if slot.state_bytes.identify().sha256 != lead["savedNativeState"]["sha256"]:
        raise ValueError("Prepared state differs from the reviewed lead preset.")
    score = project.score.original.copy_bytes()
    document = load(score)
    track, = [row for row in document["tracks"] if row["id"] == lead["trackId"]]
    clip, = track["clips"]
    note, = clip["notes"]
    start = clip["start"] + note["start"]
    end = start + note["duration"]
    clock = receiver.fallback.read_core_source_frame_positions(score, [start, end], audio.RATE, len(score), 32)
    if any(row.denominator != "1" for row in clock):
        raise ValueError("The reviewed onset and release must align with sample frames.")
    note_frames = [row.sample_frame for row in clock]
    if note_frames != [audio.START, audio.END]:
        raise ValueError("The approved lead note differs from the supported live fixture window.")
    recipe = [1, 1, 1, 0, 0, note["pitch"], note["velocity"], *note_frames]
    wave_files = {"lead.wav": files["media-1.wav"], "peer.wav": files["media-2.wav"]}
    prepared = {**wave_files, "native-state.b64": b64encode(approved),
                "recipe.txt": " ".join(map(str, recipe)).encode("ascii")}
    binding = {"format": BINDING_FORMAT, "archiveSha256": offline["archiveSha256"],
               "reviewSha256": plan["reviewSha256"], "channelId": lead["channelId"],
               "rendererKind": lead["nativeDiscovery"]["renderer"]["kind"],
               "rendererId": lead["nativeDiscovery"]["renderer"]["id"],
               "stateSha256": digest(approved), "waveSha256": lead["identity"]["sha256"],
               "generation": 2, "sampleRateHz": audio.RATE, "boundaryFrame": gate.PREFIX + 2 * audio.FRAMES}
    return prepared, approved, binding, offline["reasons"]


def run(evidence, suite_sha256, capture, *, prepare):
    payloads, approved, binding, reasons = inputs(evidence, suite_sha256)
    expected = {"sourceSuiteSha256": suite_sha256, "sourceReasons": reasons, "stateSha256": digest(approved)}
    if prepare:
        capture.mkdir()
        for name, data in payloads.items():
            (capture / name).write_bytes(data)
        return expected
    for name, data in payloads.items():
        if off.restore.read(capture / name, len(data)) != data:
            raise ValueError(f"Prepared live input differs from review: {name}.")
    pcm = [audio.read_capture(payloads[name]) for name in ("lead.wav", "peer.wav")]
    return {**expected, **gate.verify_captures(capture, approved, pcm, (1, 1), None, suite_sha256,
                                               dynamic=True, tickets=True, binding=binding)}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("evidence", type=Path)
    parser.add_argument("capture", type=Path)
    parser.add_argument("--suite-sha256", required=True)
    parser.add_argument("--prepare", action="store_true")
    args = parser.parse_args()
    try:
        print(json.dumps(run(**vars(args)), indent=2))
    except (KeyError, OSError, SdkError, TypeError, ValueError) as error:
        parser.exit(1, f"Mixed preset live replay failed: {error}\n")


if __name__ == "__main__":
    main()
