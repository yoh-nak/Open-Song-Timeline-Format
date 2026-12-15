# SPDX-License-Identifier: MIT
"""Replay a receiving host's sidechain source selections across a transport seek."""

from argparse import ArgumentParser
import json
from math import isfinite
from pathlib import Path
import struct
import sys

sys.path.insert(0, str(Path(__file__).resolve().with_name("tools-editing")))

from check_clap_sidechain_evidence import identity
from check_sidechain_daw_wave import TOLERANCE, read_wave
from sidechain_resume_boundary import admit_sidechain_boundary


def numbers(path, fields):
    values = [int(value) for value in path.read_text(encoding="ascii").strip().split(",")]
    if len(values) != fields or not all(value >= 0 for value in values):
        raise ValueError(f"Invalid transport capture: {path.name}.")
    return values


def verify(staged, capture):
    receipt = json.loads((staged / "receipt.json").read_bytes())
    approval = json.loads((capture / "approved.json").read_bytes())
    project = identity((capture / "paired.rpp").read_bytes())
    clock = receipt["playback"]["clock"]
    channels = receipt["playback"]["channels"]
    if receipt["playback"]["media"] != "retained.wav":
        raise ValueError("Expected the reviewed retained WAV member.")
    rate, retained, retained_id, _ = read_wave(staged / "retained.wav", channels)
    if (rate != clock["sampleRateHz"] or len(retained) != clock["frames"] * channels
            or retained_id != receipt["files"][receipt["playback"]["media"]]):
        raise ValueError("The retained PCM differs from its approved coverage.")
    timeline_start = 48_000
    records = {}
    for case in ("seek-old", "seek-renewed"):
        path = capture / case
        generation, issued, ready, boundary, block = numbers(path / "published.csv", 5)
        requested_from, observed_after, invalidated, expected_next, jumped_to = numbers(path / "seek.csv", 5)
        if not (issued == invalidated == generation and 0 < ready < requested_from < timeline_start
                and jumped_to <= observed_after < requested_from <= expected_next and block > 0):
            raise ValueError(f"{case}: no observed backward seek invalidating the issued generation.")
        active_generation = generation + 1
        if case == "seek-renewed":
            refreshed, issued, ready, new_boundary, new_block = numbers(path / "renewed.csv", 5)
            if not (refreshed == issued == active_generation and observed_after < ready < boundary
                    and new_boundary == boundary and new_block == block):
                raise ValueError("The new readiness is not bound to the post-seek generation.")
        choice = admit_sidechain_boundary(
            approval, receipt, project, route_activation="seek-sidechain", generation=active_generation,
            playback_start_frame=timeline_start, boundary_frame=boundary,
            prepared_generation=issued, ready_frame=ready,
        )
        native = choice["selectedSource"] == "native"
        if native != (case == "seek-renewed"):
            raise ValueError(f"{case}: the expected source was not eligible.")
        switched_offset = boundary - timeline_start if native else clock["frames"]
        flags = (path / "selection.bin").read_bytes()
        if flags != bytes([1]) * switched_offset + bytes([2]) * (clock["frames"] - switched_offset):
            raise ValueError(f"{case}: the audio callback chose a different source.")
        pcm = (path / "master.f32le").read_bytes()
        samples = [value for value, in struct.iter_unpack("<f", pcm)]
        if not all(map(isfinite, samples)):
            raise ValueError(f"{case}: output PCM contains a non-finite sample.")
        error = max(abs(a - b) for a, b in zip(samples, retained, strict=True))
        if not error <= TOLERANCE:
            raise ValueError(f"{case}: output PCM does not match the retained reference.")
        records[case] = {"boundaryFrame": boundary, "readyFrame": ready, "requestedFromFrame": requested_from,
                         "invalidatedGeneration": invalidated, "observedAfterFrame": observed_after,
                         "requiredGeneration": active_generation, "publishedGeneration": issued, "blockFrames": block,
                         "nativeFrames": flags.count(2), "masterPcm": identity(pcm),
                         "selection": choice, "maxAbsoluteError": error}
    return {"scope": "native-sidechain-backward-seek", "sampleRateHz": rate, "frames": clock["frames"],
            "project": project, "cases": records}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("staged", type=Path)
    parser.add_argument("capture", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(verify(args.staged, args.capture), indent=2, allow_nan=False))
    except (KeyError, OSError, TypeError, ValueError, struct.error) as error:
        parser.exit(1, f"Could not replay the sidechain seek: {error}\n")


if __name__ == "__main__":
    main()
