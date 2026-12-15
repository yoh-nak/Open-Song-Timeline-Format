# SPDX-License-Identifier: MIT
"""Verify and optionally retain a saved reference audition without loading its engines."""

from argparse import ArgumentParser
from importlib import import_module
import json
from math import isfinite
from pathlib import Path
from struct import unpack

fixture = import_module("build-instrument-preset-map-fixture")
maps = fixture.maps
audio = import_module("check-instrument-preset-map-audio")
RENDER_NAMES = ("before.wav", "after.wav", "unity-render.wav", "missing-render.wav")
PEER_RENDER_NAMES = tuple(f"peer-{name}" for name in RENDER_NAMES)


def verify(directory):
    def read(name, limit):
        path = directory / name
        if path.is_symlink():
            raise ValueError(f"Expected ordinary evidence file: {name}")
        return maps.files.read_bounded(path, limit)

    def report(name):
        data[name] = read(name, maps.MAX_MAP)
        return json.loads(data[name], object_pairs_hook=maps.unique_object)

    data = fixture.build(read("source.ostfp", maps.patch.LIMITS.max_archive_bytes))
    for name, expected in data.items():
        if read(name, len(expected)) != expected:
            raise ValueError(f"Captured fixture differs from the rebuilt input: {name}")
    gain = 0.5
    native = report("native.playback.json")
    if native != {"status": "rendered", "receipt": json.loads(data["native.receipt.json"]), "gain": gain}:
        raise ValueError("Unexpected captured native playback report")
    frames = maps.files.receiver.FRAMES
    pcm_name = "external.channel-major.f32le"
    pcm = data[pcm_name] = read(pcm_name, frames * 8)
    if len(pcm) != frames * 8:
        raise ValueError("Unexpected captured PCM length")
    samples = unpack(f"<{frames * 2}f", pcm)
    peak = maps.files.receiver.peak
    if (not all(map(isfinite, samples)) or peak(samples[:4096]) <= 0
            or peak(samples[5120:frames]) > 1e-7 or peak(samples[frames:]) > 1e-7):
        raise ValueError("Captured PCM failed the note, release or isolation check")
    digest = maps.patch.digest(pcm)
    external = report("external.playback.json")
    if external != {"status": "rendered", "receipt": json.loads(data["external.receipt.json"]), "pcmSha256": digest}:
        raise ValueError("Unexpected captured external playback report")
    refusals = {}
    for name, code, pointer in (
        ("stale", "SDK.STALE_ARTIFACT", "/receipt"),
        ("missing", "SDK.UNRESOLVED_RESOURCE", "/externalAssets/0"),
    ):
        response = report(f"{name}.playback.json")
        diagnostic = response["diagnostic"]
        if (response["status"] != "refused" or diagnostic["code"] != code or not diagnostic["cause"]
                or diagnostic["pointer"] != pointer):
            raise ValueError(f"Unexpected captured {name} refusal")
        refusals[name] = code
    result = {"scope": "saved-reference-audition", "gain": gain, "frames": frames, "pcmSha256": digest,
              "refusals": refusals}

    def has_capture(names):
        return any((directory / name).exists() or (directory / name).is_symlink() for name in names)

    def capture(names):
        # Capture each file once so the verified WAV bytes are the retained bytes.
        captured = [read(name, audio.MAX_WAV_BYTES) for name in names]
        data.update(zip(names, captured, strict=True))
        return captured

    if has_capture(PEER_RENDER_NAMES):
        result.update(audio.verify_peers(capture(RENDER_NAMES), capture(PEER_RENDER_NAMES)))
    elif has_capture(RENDER_NAMES):
        result["hostAudio"] = audio.verify(*capture(RENDER_NAMES))
    return result, data


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--evidence", required=True, type=Path)
    parser.add_argument("--retain", type=Path, help="Copy checked inputs to a new directory")
    args = parser.parse_args()
    result, data = verify(args.evidence)
    if args.retain:
        args.retain.mkdir()
        for name, content in data.items():
            (args.retain / name).write_bytes(content)
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()
