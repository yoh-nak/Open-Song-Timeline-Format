# SPDX-License-Identifier: MIT
"""Prepare or replay Transit master captures that seek with reviewed retained audio."""

from argparse import ArgumentParser
from base64 import b64decode
from copy import deepcopy
from fractions import Fraction
from importlib import import_module
import json
from math import isfinite
from pathlib import Path, PureWindowsPath
from struct import iter_unpack
from tempfile import TemporaryDirectory

from ostf_sdk import SDK_VERSION, SdkError

routes = import_module("check-frozen-restore-routes")
audio, mix = routes.audio, routes.mix
STARTS = (4096, 32768, 65536, 86016)
PEER_DELAY = 2048
LOCATE = 61440
TAP = "clap:org.ostf.portable-dsp.gain-preview"
PROJECT_LIMIT = 131_072
TRACE_LIMIT = 2_000_000
CALLBACK_PCM_LIMIT = 524_288 * 8
CLAP_SECTIME_FACTOR = 1 << 31


def json_file(path, limit=PROJECT_LIMIT):
    return json.loads(routes.read(path, limit))


def approved_inputs(evidence, suite_sha256):
    with TemporaryDirectory(prefix="ostf-transit-seek-") as directory:
        retained = Path(directory) / "verified"
        verified = routes.verify(evidence, suite_sha256, retained)
        if verified["independentPeers"]["readback"]["selectionReason"] != "native-state-readback-mismatch":
            raise ValueError("Expected the reviewed Transit state-readback fallback capture.")
        project = json_file(retained / "peer-readback/first.project")
        plan = json_file(retained / "peer-readback/plan.json")
        waves = [routes.read(retained / f"refused/media-{index}.wav", audio.MAX_WAV_BYTES) for index in (1, 2)]
        media = [routes.read(retained / f"peer-readback/media-{index}.wav", 128_000) for index in (1, 2)]
    return project, plan, waves, media


def prepare(evidence, suite_sha256, target):
    project, plan, _, media = approved_inputs(evidence, suite_sha256)
    sources = {source["id"]: source for source in project["sources"]}
    target.mkdir()
    for index, (track, wave) in enumerate(zip(project["tracks"][:2], media, strict=True)):
        playlist, = track["playlists"]
        clip, = playlist["clips"]
        playlist["clips"] = [{**deepcopy(clip), "id": 100 + index * 10 + position,
                              "start": start + index * PEER_DELAY} for position, start in enumerate(STARTS)]
        path = source_path(sources[clip["content"]["Audio"]["source"]], plan["tracks"][index]["trackId"])
        (target / path).parent.mkdir(exist_ok=True)
        (target / path).write_bytes(wave)
    project["next_id"] = max(project["next_id"], 114)
    output = target / "setup.transit"
    output.write_text(json.dumps(project, indent=2), encoding="utf-8")
    return {"setup": output.name, "sourceSuiteSha256": suite_sha256, "locateFrame": LOCATE}


def source_path(source, track_id):
    expected = f"Audio Files/{track_id}.wav"
    if (source["path"] != expected or Path(expected).name != track_id + ".wav"
            or PureWindowsPath(track_id).name != track_id
            or (source["frames"], source["sample_rate"], source["channels"]) != (audio.FRAMES, audio.RATE, 2)):
        raise ValueError("The saved Transit audio source differs from the reviewed placement.")
    return expected


def verify_saved_project(project, plan, directory, waves, starts=STARTS):
    inserts = project["tracks"][-1]["mixer"]["inserts"]
    tap = inserts[0]
    if (tap["plugin"] != TAP or tap["params"] or tap["bypass"] or not tap["active"]
            or b64decode(tap["state"], validate=True) != b"PDSG\x01\0\0\0\0\0\x80\x3f"
            or any(inserts[1:])):
        raise ValueError("The saved master does not use only the unity-gain measurement tap.")
    inserts[0] = None
    mix.check_transit_mixer(json.dumps(project).encode(), mix.mixer_routes(plan),
                            ["Audio", "Audio"], [row["trackId"] for row in plan["tracks"]])
    sources = {source["id"]: source for source in project["sources"]}
    if len(project["sources"]) != 2 or len(sources) != 2:
        raise ValueError("The master capture must retain exactly two reviewed sources.")
    for index, wave in enumerate(waves):
        track = project["tracks"][index]
        playlist, = track["playlists"]
        clips = playlist["clips"]
        if [clip["start"] for clip in clips] != [frame + index * PEER_DELAY for frame in starts]:
            raise ValueError("The saved source clips differ from the seek marker layout.")
        media = clips[0]["content"]["Audio"]["source"]
        for clip in clips:
            content = clip["content"]["Audio"]
            if (content != {"source": media, "offset": 0} or clip["length"] != audio.FRAMES or clip["muted"]
                    or clip["looping"] or clip["stretch"] != 1 or clip["gain_db"] != 0 or clip["gain_env"]
                    or clip["fade_in"]["len"] or clip["fade_out"]["len"]):
                raise ValueError("The saved clip range or playback state changed.")
        path = source_path(sources.pop(media), plan["tracks"][index]["trackId"])
        data = routes.read(directory / path, 128_000)
        if data != wave and routes.normalize_media(data, audio.FRAMES, path, audio.RATE) != audio.read_capture(wave):
            raise ValueError("Imported Transit audio differs from the reviewed retained source.")


def compare_capture(directory, expected):
    before, after, stop = (json_file(directory / name) for name in
                           ("before-locate.json", "after-locate.json", "before-stop.json"))
    if (json_file(directory / "locate.json")["at"] != LOCATE or not all(row["playing"] for row in (before, after, stop))
            or not 18432 <= before["position"] < STARTS[1] or not LOCATE <= after["position"] < STARTS[2]
            or stop["position"] < 100800 or json_file(directory / "device.json") != "No hardware (silent)"):
        raise ValueError("The control results do not describe an active forward locate in the null audio engine.")
    blocks, skipped, digest = playing_capture(directory)
    errors = [max(abs(round(sample * audio.SCALE) - (expected[at] if at < len(expected) else 0))
                  for at, sample in enumerate(samples, frame * 2)) for frame, samples in blocks]
    end_frame = blocks[-1][0] + len(blocks[-1][1]) // 2
    (left, right), = skipped
    if not before["position"] <= left < STARTS[1] or right != LOCATE or end_frame < 100800 or max(errors) > 1:
        raise ValueError(f"The master did not reproduce the reviewed seek mix: {skipped}, PCM24 error {max(errors)}.")
    return {"skippedProjectFrames": skipped[0], "playingCallbacks": len(errors), "lastProjectFrameExclusive": end_frame,
            "maxPcm24Difference": max(errors), "masterPcmSha256": digest}


def playing_trace(directory, prefix):
    playback = []
    for path in sorted(directory.glob(f"{prefix}-*.json")):
        trace = json_file(path, TRACE_LIMIT)
        timeline = trace.get("playingTimeline", {}).get("blocks", [])
        if timeline and timeline[0][1] == 0:
            playback.append((path, trace))
    selected, = playback
    return selected


def playing_capture(directory, prefix="mix", *, sample_rate=audio.RATE):
    path, trace = playing_trace(directory, prefix)
    timing, timeline = trace["callbackTiming"], trace["playingTimeline"]
    pcm = trace["callbackPcm"]
    if trace["sampleRate"] != sample_rate or timing["omitted"] or timeline["omitted"]:
        raise ValueError("Incomplete master callback trace.")
    if (pcm["activationFrames"] != pcm["frames"] or pcm["channels"] != 2 or not pcm["written"]
            or pcm["encoding"] != "float32-interleaved" or pcm["byteOrder"] != "little"
            or pcm["file"] != path.with_suffix(".f32").name):
        raise ValueError("Unexpected master trace PCM format.")
    data = routes.read(directory / pcm["file"], CALLBACK_PCM_LIMIT)
    if len(data) != pcm["frames"] * 8:
        raise ValueError("The master PCM extent differs from its trace.")
    samples = [value for value, in iter_unpack("<f", data)]
    if not all(isfinite(value) for value in samples):
        raise ValueError("The master PCM contains a nonfinite sample.")
    lengths = {}
    offset = 0
    for count, _, completed in timing["blocks"]:
        if count <= 0:
            raise ValueError("Unexpected empty callback.")
        lengths[offset] = (count, completed)
        offset += count
    if offset != pcm["frames"]:
        raise ValueError("The callback sizes do not cover the master capture.")
    end_offset = end_frame = None
    skipped = []
    blocks = []
    for start, seconds in timeline["blocks"]:
        count, completed = lengths[start]
        if completed != 1:
            raise ValueError("The master tap did not complete a playing callback.")
        frame = round(Fraction(seconds * sample_rate, CLAP_SECTIME_FACTOR))
        if end_frame is None and frame != 0:
            raise ValueError("Playback did not begin at project frame zero.")
        if end_offset is not None and start != end_offset:
            raise ValueError("The locate contains a gap in the playing callbacks.")
        if end_frame is not None and frame != end_frame:
            skipped.append([end_frame, frame])
        if frame < 0:
            raise ValueError("The callback has a negative project position.")
        blocks.append((frame, samples[start * 2:(start + count) * 2]))
        end_offset, end_frame = start + count, frame + count
    return blocks, skipped, routes.digest(data)


def verify(evidence, suite_sha256, capture):
    _, plan, waves, _ = approved_inputs(evidence, suite_sha256)
    gains = mix.route_gains(mix.mixer_routes(plan))
    expected = [0.0] * ((STARTS[-1] + PEER_DELAY + audio.FRAMES) * 2)
    for index, (wave, gain) in enumerate(zip(waves, gains, strict=True)):
        stem = audio.samples(audio.read_capture(wave))
        for start in STARTS:
            for offset, sample in enumerate(stem, (start + index * PEER_DELAY) * 2):
                expected[offset] += sample * gain
    expected = [round(value) for value in expected]
    results = {}
    for phase in ("first", "reopen"):
        project = routes.read(capture / f"{phase}.transit", PROJECT_LIMIT)
        verify_saved_project(json.loads(project), plan, capture, waves)
        results[phase] = {"projectSha256": routes.digest(project), **compare_capture(capture / phase, expected)}
    return {"sdkVersion": SDK_VERSION, "scope": "transit-retained-master-forward-seek", "suiteSha256": suite_sha256,
            "retainedReason": "native-state-readback-mismatch", "sampleRateHz": audio.RATE,
            "sourceStarts": [list(STARTS), [frame + PEER_DELAY for frame in STARTS]], "runs": results}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("evidence", type=Path)
    parser.add_argument("capture", type=Path)
    parser.add_argument("--suite-sha256", required=True)
    parser.add_argument("--prepare", action="store_true")
    args = parser.parse_args()
    try:
        command = prepare if args.prepare else verify
        print(json.dumps(command(args.evidence, args.suite_sha256, args.capture), indent=2))
    except (EOFError, KeyError, OSError, SdkError, TypeError, ValueError) as error:
        parser.exit(1, f"Could not replay the Transit master seek: {error}\n")


if __name__ == "__main__":
    main()
