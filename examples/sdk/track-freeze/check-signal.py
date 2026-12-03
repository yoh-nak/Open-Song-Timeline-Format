"""Exercise a MIDI freeze using a reference instrument and compare both SDK routing reports."""

from base64 import b64encode
from hashlib import sha256
from io import BytesIO
import json
from math import isclose
from pathlib import Path
from struct import pack, unpack
import subprocess
from wave import open as open_wave

from ostf_sdk import (ByteSequence, OstfpLimits, inspect_draft_ostfp_track_freezes,
                      read_core_note_window, stage_draft_track_freeze, stage_draft_track_unfreeze)
from ostf_sdk._package import _open_draft_track_freeze_archive
from ostf_sdk._track_freeze import _write_production_archive

HERE = Path(__file__).resolve().parent
LIMITS = OstfpLimits(max_archive_bytes=2_000_000, max_expanded_bytes=2_000_000, max_members=16)
PATH = "production.json"
CHANNEL = "melody"
RENDER = "melody-freeze"
RATE = 12000
END = 61440
HALF_DB = -6.020599913279624


def encode(value):
    return ByteSequence.capture(json.dumps(value, separators=(",", ":")).encode(), LIMITS.max_expanded_bytes)


def rewrite(source, edit, channel_id=CHANNEL):
    project = _open_draft_track_freeze_archive(source, LIMITS)
    production = json.loads(project.read_member(PATH).copy_bytes())
    manifest = json.loads(project.read_member("manifest.json").copy_bytes())
    channel = next(row for row in production["channels"] if row["id"] == channel_id)
    edit(production, channel)
    updated = encode(production)
    next(row for row in manifest["documents"] if row["path"] == PATH)["sha256"] = updated.identify().sha256
    return _write_production_archive(project, PATH, updated, encode(manifest), LIMITS).copy_bytes()


def configure(production, channel):
    slots = [("fixture-instrument", "instrument"), ("fixture-echo", "effect")]
    channel["deviceIds"] = [device_id for device_id, _ in slots]
    production["devices"] = [
        {"id": device_id, "role": role, "enabled": True, "bypass": False,
         "plugin": {"format": "builtin", "pluginId": device_id, "name": device_id}}
        for device_id, role in slots
    ]
    post = channel["sends"][0]
    post["gainDb"] = HALF_DB
    channel["sends"].append({**post, "id": "melody-pre", "preFader": True})


def frame_at(tick):
    # This fixture has fixed 128 BPM, 960 PPQ and 12 kHz. Round boundaries up.
    return (tick * 375 + 63) // 64


def render_chain(project, calls):
    score = project.score.original.copy_bytes()
    data = json.loads(score)
    assert data["ppq"] == 960 and data["timeline"]["tempoChanges"] == [{"at": 0, "bpm": 128}]
    notes = read_core_note_window(score, 0, END, 200_000, 1000, "lite.melody")
    samples = [0] * frame_at(END)
    for slot in project.inspect_production_device_chain(CHANNEL):
        assert slot.enabled and not slot.bypass
        calls.append(slot.device_id)
        if slot.device_id == "fixture-instrument":
            for note in notes:
                start, end = frame_at(note.start_tick), frame_at(note.end_tick)
                # Integer square oscillator. Velocity sets amplitude; pitch sets its period.
                assert note.pitch is not None
                velocity = 64 if note.velocity is None else note.velocity
                period = round(RATE / (440 * 2 ** ((note.pitch - 69) / 12)))
                for frame in range(start, end):
                    sign = 1 if (frame - start) % period < period // 2 else -1
                    samples[frame] += sign * velocity * 32
        elif slot.device_id == "fixture-echo":
            dry = samples
            samples = [sample + (dry[index - 1] // 2 if index else 0) for index, sample in enumerate(dry)]
        else:
            raise AssertionError(f"Unexpected fixture processor {slot.device_id}")
    return samples


def wave_bytes(samples):
    output = BytesIO()
    with open_wave(output, "wb") as wav:
        wav.setparams((1, 2, RATE, 0, "NONE", "not compressed"))
        wav.writeframes(pack(f"<{len(samples)}h", *samples))
    return output.getvalue()


def observe(source, expected, frozen, attenuated):
    project = _open_draft_track_freeze_archive(source, LIMITS)
    inspection = inspect_draft_ostfp_track_freezes(source, LIMITS)
    calls = []
    if frozen:
        row, = inspection.records
        assert row.declaration.channel_id == CHANNEL and row.declaration.render_asset_id == RENDER
        assert not row.issues and not row.declaration.issues
        bound = project.resolve_resource(PATH, "productionAsset", RENDER)
        with open_wave(BytesIO(bound.copy_bytes()), "rb") as wav:
            assert (wav.getframerate(), wav.getnchannels(), wav.getsampwidth()) == (RATE, 1, 2)
            count = wav.getnframes()
            samples = list(unpack(f"<{count}h", wav.readframes(count)))
    else:
        assert not inspection.records
        samples = render_chain(project, calls)
    assert calls == ([] if frozen else ["fixture-instrument", "fixture-echo"])
    assert samples == expected

    production = json.loads(project.read_member(PATH).copy_bytes())
    channel = next(row for row in production["channels"] if row["id"] == CHANNEL)
    sends = {send["id"]: send for send in channel["sends"]}
    # Measure only the selected track's contribution to the bus and master.
    playback = project.inspect_playback_at(0)
    assert {edge.id: (edge.tap_point, edge.gate) for edge in playback.routing.edges if edge.kind == "send"} == {
        "melody-pre": ("preFader", "passes"), "melody-send": ("postFader", "passes"),
        "recording-send": ("postFader", "disabled"),
    }
    assert all(edge.tap_point is None for edge in playback.routing.edges if edge.kind == "output")
    edges = [edge for edge in playback.routing.edges if edge.source_channel_id == CHANNEL]
    output, = [edge for edge in edges if edge.kind == "output"]
    assert output.target_channel_id == "master" and output.gate == "passes"
    assert any(edge.source_channel_id == "parallel" and edge.target_channel_id == "master"
               and edge.gate == "passes" for edge in playback.routing.edges)
    taps = {}
    dry = samples[1]
    wet = dry * 10 ** (channel["gainDb"] / 20)
    for edge in edges:
        if edge.kind == "send" and edge.gate == "passes":
            assert edge.target_channel_id == "parallel"
            assert edge.tap_point in ("preFader", "postFader")
            tap = dry if edge.tap_point == "preFader" else wet
            taps[edge.id] = tap * 10 ** (sends[edge.id]["gainDb"] / 20)
    assert taps.keys() == {"melody-pre", "melody-send"}
    assert isclose(taps["melody-pre"], 1920)
    assert isclose(taps["melody-send"], 960 if attenuated else 1920)
    master = wet + sum(taps.values())
    assert isclose(master, 4800 if attenuated else 7680)
    return (taps["melody-pre"], taps["melody-send"], master)


NODE = """
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { openDraftTrackFreezeArchive } from "./sdk/typescript/dist/package.js";
const limits = { maxArchiveBytes: 2_000_000, maxExpandedBytes: 2_000_000, maxMembers: 16 };
for (const encoded of JSON.parse(readFileSync(0, "utf8"))) {
  const project = await openDraftTrackFreezeArchive(Buffer.from(encoded, "base64"), limits);
  const edges = project.inspectPlaybackAt(0).routing.edges;
  const sends = Object.fromEntries(edges.filter(edge => edge.kind === "send").map(
    edge => [edge.id, [edge.tapPoint, edge.gate]]));
  assert.deepEqual(sends, {
    "melody-pre": ["preFader", "passes"],
    "melody-send": ["postFader", "passes"],
    "recording-send": ["postFader", "disabled"],
  });
  assert(edges.filter(edge => edge.kind === "output").every(edge => edge.tapPoint === null));
}
"""


def main():
    original = rewrite((HERE.parent / "mixer-sends/two-sends.ostfp").read_bytes(), configure)
    project = _open_draft_track_freeze_archive(original, LIMITS)
    samples = render_chain(project, [])
    assert samples[:2] == [2560, 3840] and samples[frame_at(960) + 1] == 0
    render = wave_bytes(samples)
    frozen = stage_draft_track_freeze(
        original, LIMITS, render, channel_id=CHANNEL, render_asset_id=RENDER,
        end_tick=END, input_project_sha256=sha256(original).hexdigest(),
    ).output.copy_bytes()
    mixed = rewrite(frozen, lambda _, channel: channel.update(gainDb=HALF_DB))
    restored = stage_draft_track_unfreeze(
        mixed, LIMITS, channel_id=CHANNEL, expected_project_sha256=sha256(mixed).hexdigest(),
    ).output.copy_bytes()
    stages = (
        ("live", original, False, False), ("frozen", frozen, True, False),
        ("frozen with fader lowered", mixed, True, True), ("unfrozen", restored, False, True),
    )
    for label, artifact, is_frozen, attenuated in stages:
        snapshot = _open_draft_track_freeze_archive(artifact, LIMITS)
        assert snapshot.score.original == project.score.original
        assert snapshot.inspect_production_device_chain(CHANNEL) == project.inspect_production_device_chain(CHANNEL)
        pre, post, master = observe(artifact, samples, is_frozen, attenuated)
        print(f"{label}: pre={pre:g} post={post:g} master={master:g}")
    subprocess.run(["node", "--input-type=module", "-e", NODE], cwd=HERE.parents[2], check=True, timeout=45,
                   input=json.dumps([b64encode(artifact).decode("ascii") for _, artifact, _, _ in stages]), text=True)
    print(f"PASS: {len(samples)} PCM frames; live/frozen selection and four mixer stages")


if __name__ == "__main__":
    main()
