"""Compare a two-channel native tempo capture with the published reference fixture."""

import argparse
from fractions import Fraction
from io import BytesIO
import json
from pathlib import Path
import struct
from tempfile import TemporaryDirectory
from wave import Error as WaveError, open as open_wave

from ostf_sdk import SdkError, open_project

from check_native_region_tempo import OVERDUB_PATH, WAVE_FRAMES, XML, make_recording_project
from read_initial_tempo import TempoError
from stage_ostfp_initial_tempo import LIMITS
from test_ostfp_tempo_stage import ASSET_PATH, PRODUCTION_PATH, digest


RATE = 12000
CAPTURE_FRAMES = 28800
TOLERANCE = 2
PROFILE = "OSTF-Native-Tempo-DAW-Capture-1"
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


def pcm_wave(samples):
    buffer = BytesIO()
    with open_wave(buffer, "wb") as wav:
        wav.setparams((1, 2, RATE, len(samples), "NONE", "not compressed"))
        wav.writeframes(struct.pack(f"<{len(samples)}h", *samples))
    return buffer.getvalue()


def reference_archives():
    # Different periods and levels distinguish the channels and source offsets.
    recording = pcm_wave(tuple(1000 + frame % 79 * 80 for frame in range(WAVE_FRAMES)))
    overdub = pcm_wave(tuple(-1100 - frame % 113 * 60 for frame in range(WAVE_FRAMES)))
    archives = {}
    for stage in ("seed", "peer", "saved"):
        archives[stage], _ = make_recording_project(
            100 if stage == "saved" else 120, recording, later_tempos=[{"at": 960, "bpm": 144}],
            keep_mark=True, overdub_wave=overdub, overdub_start=1440 if stage == "seed" else 720,
            sample_rate=RATE, overdub_rate=RATE,
        )
    return {**archives, "undo": archives["peer"], "redo": archives["saved"]}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def capture_request():
    return {
        "profile": PROFILE,
        "pcm": {"sampleRateHz": RATE, "channels": 1, "bitsPerSample": 16, "frameCount": CAPTURE_FRAMES},
        "stem": "pre-fader",
        "startTick": 0,
        "stages": list(WINDOWS),
        "channels": list(ASSETS),
        "edits": {"peerOverdubStartTick": 720, "initialTempoAfterSaveBpm": 100},
    }


def read_limited(path, limit):
    with path.open("rb") as source:
        data = source.read(limit + 1)
    require(len(data) <= limit, f"{path.name}: file exceeds {limit} bytes")
    return data


def read_pcm(data, name, count):
    with open_wave(BytesIO(data), "rb") as wav:
        require((wav.getnchannels(), wav.getsampwidth(), wav.getframerate(), wav.getnframes()) == (1, 2, RATE, count),
                f"{name}: expected {count} mono PCM16 frames at {RATE} Hz")
        samples = wav.readframes(count)
    require(len(samples) == count * 2, f"{name}: truncated PCM")
    return struct.unpack(f"<{count}h", samples)


def json_member(project, path):
    return json.loads(project.read_member(path).copy_bytes(), parse_float=Fraction)


def manifest_view(project):
    manifest = json_member(project, "manifest.json")
    del manifest["score"]["sha256"]
    for document in manifest["documents"]:
        del document["sha256"]
    return manifest


def check_archive(project, expected, stage):
    require(set(project.member_paths) == set(expected.member_paths), f"{stage}: unexpected ZIP members")
    require(manifest_view(project) == manifest_view(expected), f"{stage}: Manifest declarations changed")
    require(json_member(project, project.score_path) == json_member(expected, expected.score_path),
            f"{stage}: Core state differs")
    production = json_member(project, PRODUCTION_PATH)
    target = json_member(expected, PRODUCTION_PATH)
    for document in (production, target):
        del document["score"]["sha256"]
    require(production == target, f"{stage}: Production state differs")
    for member in ("mimetype", *ASSETS.values()):
        require(project.read_member(member) == expected.read_member(member), f"{stage}: {member} changed")


def expected_stems(project, stage):
    production = json_member(project, PRODUCTION_PATH)
    for region in production["audioRegions"]:
        channel = region["channelId"]
        start, end = WINDOWS[stage][channel]
        source = project.resolve_resource(PRODUCTION_PATH, "productionAsset", region["sourceAssetId"])
        samples = read_pcm(source.copy_bytes(), channel, WAVE_FRAMES)
        length = min(end - start, region["sourceFrameCount"])
        offset = region["sourceStartFrame"]
        audible = samples[offset:offset + length]
        require(len(audible) == length, f"{stage}/{channel}: source window exceeds the WAV")
        yield channel, (0,) * start + audible + (0,) * (CAPTURE_FRAMES - start - length)


def verify_capture(folder):
    info = json.loads(read_limited(folder / "capture.json", 4096))
    require(isinstance(info, dict) and info.get("profile") == PROFILE and info.get("source") in ("reference", "daw-export")
            and isinstance(info.get("producer"), str) and info["producer"].strip(), "capture.json: invalid capture identity")
    observed = {}
    for stage, expected_bytes in reference_archives().items():
        archive = read_limited(folder / f"{stage}.ostfp", LIMITS.max_archive_bytes)
        project = open_project(archive, LIMITS)
        expected = open_project(expected_bytes, LIMITS)
        check_archive(project, expected, stage)
        channels = {}
        for channel, expected_samples in expected_stems(expected, stage):
            name = f"{stage}-{channel}.wav"
            data = read_limited(folder / name, 2 * CAPTURE_FRAMES + 4096)
            samples = read_pcm(data, name, CAPTURE_FRAMES)
            error = max(abs(actual - target) for actual, target in zip(samples, expected_samples, strict=True))
            require(error <= TOLERANCE, f"{name}: peak PCM error {error} exceeds {TOLERANCE}")
            channels[channel] = {"sha256": digest(data), "peakPcmError": error}
        observed[stage] = {"ostfpSha256": digest(archive), "channels": channels}
    return {"profile": PROFILE, "source": info["source"], "reportedProducer": info["producer"], "stages": observed}


def write_reference_capture(folder):
    (folder / "capture.json").write_text(json.dumps(
        {"profile": PROFILE, "source": "reference", "producer": "OSTF synthetic fixture"}, indent=2,
    ), encoding="utf-8")
    for stage, archive in reference_archives().items():
        (folder / f"{stage}.ostfp").write_bytes(archive)
        for channel, samples in expected_stems(open_project(archive, LIMITS), stage):
            (folder / f"{stage}-{channel}.wav").write_bytes(pcm_wave(samples))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for command in ("prepare", "verify"):
        commands.add_parser(command).add_argument("folder", type=Path)
    commands.add_parser("self-check")
    args = parser.parse_args()
    try:
        if args.command == "prepare":
            args.folder.mkdir()
            (args.folder / "seed.ostfp").write_bytes(reference_archives()["seed"])
            (args.folder / "tempo.musicxml").write_bytes(SOURCE_XML)
            (args.folder / "request.json").write_text(json.dumps(capture_request(), indent=2) + "\n", encoding="utf-8")
            return
        if args.command == "verify":
            result = verify_capture(args.folder)
        else:
            with TemporaryDirectory(prefix="ostf-daw-tempo-") as directory:
                folder = Path(directory)
                write_reference_capture(folder)
                result = verify_capture(folder)
    except (OSError, ValueError, WaveError, EOFError, SdkError, TempoError) as error:
        parser.exit(2, f"{error}\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
