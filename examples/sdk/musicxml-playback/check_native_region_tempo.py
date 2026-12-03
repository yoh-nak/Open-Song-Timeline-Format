"""Compare two authored tempo maps with the same native Audio Region and WAV."""

import argparse
from fractions import Fraction
from io import BytesIO
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from wave import open as open_wave

from ostf_sdk import OstfpNativePhase, open_project

from read_initial_tempo import TempoError
from stage_ostfp_initial_tempo import LIMITS, preview_ostfp_initial_tempo
from test_ostfp_tempo_stage import ASSET_PATH, MARK_ID, MEASURE, PRODUCTION_PATH, XML, digest, fixture, stage


REGION_ID = "native-recording"
PLAN_ID, VISIT_ID = "soundcheck", "first-visit"
START_TICK, DURATION_TICKS = 480, 960
SAMPLE_RATE, WAVE_FRAMES = 8000, 12000
SOURCE_START, SOURCE_COUNT = 2000, 8400


def recorded_wav():
    buffer = BytesIO()
    with open_wave(buffer, "wb") as wav:
        wav.setparams((1, 2, SAMPLE_RATE, WAVE_FRAMES, "NONE", "not compressed"))
        wav.writeframes(b"\x01\x00" * WAVE_FRAMES)
    return buffer.getvalue()


def make_recording_project(bpm, wav):
    """Author the bracketed examples independently of the tempo importer."""
    def setup_score(score):
        score["timeline"]["duration"] = 1920
        score["timeline"]["tempoChanges"] = [] if bpm is None else [{"at": 0, "bpm": bpm}]
        score["performancePlans"] = [{
            "id": PLAN_ID, "mode": "orderedFinite", "defaultRealization": "fixed",
            "visits": [{"id": VISIT_ID, "ordinal": 0, "sourceRange": {"start": 0, "duration": 1920}, "parts": []}],
        }]

    def setup_production(production):
        channel = {key: value for key, value in production["channels"][0].items() if key != "trackId"}
        production["channels"].append({**channel, "id": "recording", "kind": "audioTrack", "audioChannels": 1})
        production["assets"] = [{
            "id": "recorded-audio", "purpose": "audioSource", "uri": "../" + ASSET_PATH, "sha256": digest(wav),
            "mediaType": "audio/wav", "sampleRateHz": SAMPLE_RATE, "frameCount": WAVE_FRAMES, "audioChannels": 1,
        }]
        production["audioRegions"] = [{
            "id": REGION_ID, "channelId": "recording", "sourceAssetId": "recorded-audio",
            "startTick": START_TICK, "durationTicks": DURATION_TICKS, "playbackMode": "native",
            "sourceStartFrame": SOURCE_START, "sourceFrameCount": SOURCE_COUNT, "gainDb": 0, "mute": False,
        }]

    def setup_manifest(manifest):
        manifest["bindings"].append({"assetId": "wave", "documentPath": PRODUCTION_PATH,
                                     "resourceKind": "productionAsset", "resourceId": "recorded-audio"})

    return fixture(audio_bytes=wav, modify_score=setup_score, modify_production=setup_production,
                   modify_manifest=setup_manifest)[:2]


def observe(package, wav):
    project = open_project(package, LIMITS)
    score = json.loads(project.score.original.copy_bytes(), parse_float=Fraction)
    production = json.loads(project.read_member(PRODUCTION_PATH).copy_bytes())
    region, = production["audioRegions"]
    asset, = production["assets"]
    audio = project.resolve_resource(PRODUCTION_PATH, "productionAsset", asset["id"]).copy_bytes()
    assert audio == project.read_member(ASSET_PATH).copy_bytes() == wav
    with open_wave(BytesIO(audio), "rb") as source:
        assert (source.getframerate(), source.getnframes(), source.getnchannels()) == (SAMPLE_RATE, WAVE_FRAMES, 1)
    slice_, = project.inspect_audio_visit(PLAN_ID, VISIT_ID, 1000).slices
    phase = slice_.phase
    assert isinstance(phase, OstfpNativePhase) and phase.status == "integrated"
    assert (slice_.region_id, slice_.start_tick, slice_.end_tick) == (REGION_ID, START_TICK, START_TICK + DURATION_TICKS)
    assert phase.source_start_frame == SOURCE_START and phase.source_frame_count == SOURCE_COUNT
    start_frame = Fraction(int(phase.start.numerator), int(phase.start.denominator))
    end_frame = Fraction(int(phase.end.numerator), int(phase.end.denominator))
    assert start_frame == SOURCE_START

    # Independent constant-tempo oracle for the arrangement clock, using the exact JSON BPM.
    tempo, = score["timeline"]["tempoChanges"]
    assert tempo["at"] == 0
    seconds_per_tick = Fraction(60, score["ppq"]) / tempo["bpm"]
    start_seconds = region["startTick"] * seconds_per_tick
    end_seconds = (region["startTick"] + region["durationTicks"]) * seconds_per_tick
    assert end_frame == SOURCE_START + SAMPLE_RATE * (end_seconds - start_seconds)
    audible_seconds = min(end_seconds - start_seconds, Fraction(SOURCE_COUNT, SAMPLE_RATE))
    return {
        "startSeconds": str(start_seconds), "endSeconds": str(end_seconds),
        "sourceWindow": [SOURCE_START, SOURCE_START + SOURCE_COUNT],
        "idealEndFrame": str(end_frame), "exhaustion": phase.exhaustion,
        "silentTailSeconds": str(end_seconds - start_seconds - audible_seconds),
        "wavSha256": digest(audio),
    }


def run_checks():
    wav = recorded_wav()
    original, original_score = make_recording_project(120, wav)
    slower, slower_score = make_recording_project(108.125, wav)
    original_production = open_project(original, LIMITS).read_member(PRODUCTION_PATH).copy_bytes()
    slower_production = open_project(slower, LIMITS).read_member(PRODUCTION_PATH).copy_bytes()
    assert slower_production == original_production.replace(digest(original_score).encode(), digest(slower_score).encode(), 1)
    plans = {"original": original, "slower": slower}
    observations = {label: observe(package, wav) for label, package in plans.items()}
    assert observations == {
        "original": {"startSeconds": "1/2", "endSeconds": "3/2", "sourceWindow": [2000, 10400],
                     "idealEndFrame": "10000", "exhaustion": "within-window", "silentTailSeconds": "0",
                     "wavSha256": digest(wav)},
        "slower": {"startSeconds": "96/173", "endSeconds": "288/173", "sourceWindow": [2000, 10400],
                   "idealEndFrame": "1882000/173", "exhaustion": "reaches-window-end", "silentTailSeconds": "207/3460",
                   "wavSha256": digest(wav)},
    }

    unstaged, score = make_recording_project(None, wav)
    # Both the preview and candidate writer must defer time-dependent Production.
    for operation in (
        lambda: preview_ostfp_initial_tempo(XML, unstaged, measure_id=MEASURE, mark_id=MARK_ID),
        lambda: stage(unstaged, score),
    ):
        try:
            operation()
        except TempoError as error:
            assert error.code == "companion-review"
        else:
            raise AssertionError("Tempo import accepted an audio arrangement without review.")
    return observations, plans


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--compare-javascript", action="store_true")
    args = parser.parse_args()
    observed, packages = run_checks()
    if args.compare_javascript:
        with TemporaryDirectory(prefix="ostf-native-tempo-") as temporary:
            directory = Path(temporary)
            for label, package in packages.items():
                (directory / f"{label}.ostfp").write_bytes(package)
            result = subprocess.run(
                ["node", str(Path(__file__).with_suffix(".mjs")), temporary],
                check=True, stdout=subprocess.PIPE, encoding="utf-8",
            )
            assert json.loads(result.stdout) == observed
    print(json.dumps(observed, indent=2))
