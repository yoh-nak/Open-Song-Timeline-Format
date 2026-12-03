"""Compare SDK staging outputs without writing over the source OSTFP."""

from base64 import b64decode, b64encode
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import subprocess
from wave import open as open_wave
from zipfile import ZipFile

from ostf_sdk import OstfpLimits, SdkError, stage_draft_track_freeze

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
ORIGINAL = (HERE.parent / "mixer-sends/two-sends.ostfp").read_bytes()
LIMITS = OstfpLimits(max_archive_bytes=2_000_000, max_members=16, max_expanded_bytes=2_000_000)

with ZipFile(BytesIO(ORIGINAL)) as archive:
    AUDIO = archive.read("assets/phrase.wav")


def test_render(frames, channels=1):
    output = BytesIO()
    with open_wave(output, "wb") as wav:
        wav.setparams((channels, 2, 12000, 0, "NONE", "not compressed"))
        wav.writeframes(bytes(frames * channels * 2))
    return output.getvalue()


def selection(source=ORIGINAL, **updates):
    return {"channelId": "source", "renderAssetId": "source-freeze", "endTick": 3840,
            "inputProjectSha256": sha256(source).hexdigest(), **updates}


def stage_python(source, render, request, limits=LIMITS):
    return stage_draft_track_freeze(source, limits, render, channel_id=request["channelId"],
                                   render_asset_id=request["renderAssetId"], end_tick=request["endTick"],
                                   input_project_sha256=request["inputProjectSha256"])


def check_saved(source, render, request, staged):
    assert staged.original.copy_bytes() == source
    row = staged.freeze
    assert not row.issues and not row.declaration.issues
    assert row.declaration.input_project_sha256 == request["inputProjectSha256"]
    with ZipFile(BytesIO(source)) as before, ZipFile(BytesIO(staged.output.copy_bytes())) as after:
        added = f"assets/track-freeze/{request['renderAssetId']}.wav"
        assert set(after.namelist()) == {*before.namelist(), added}
        for name in set(before.namelist()) - {"production.json", "manifest.json"}:
            assert before.read(name) == after.read(name), name
        assert after.read(added) == render
        earlier = json.loads(before.read("production.json"))
        later = json.loads(after.read("production.json"))
        freezes = later.pop("trackFreezes")
        assert freezes[:-1] == earlier.pop("trackFreezes", [])
        assert freezes[-1] == {**request, "scoreSha256": sha256(before.read("score.ostf")).hexdigest()}
        assert later["assets"].pop()["id"] == request["renderAssetId"]
        assert earlier == later


NODE = """
import { readFileSync } from "node:fs";
import assert from "node:assert/strict";
import { stageDraftTrackFreeze } from "./sdk/typescript/dist/index.js";
const cases = JSON.parse(readFileSync(0, "utf8"));
const output = [];
for (const [name, source, render, request, limits] of cases) {
  const current = Buffer.from(source, "base64");
  const wav = Buffer.from(render, "base64");
  try {
    const result = await stageDraftTrackFreeze(current, limits, request, wav);
    assert.deepEqual(Buffer.from(result.original.copyBytes()), current, name);
    assert.deepEqual(result.freeze.issues, []);
    assert.deepEqual(result.freeze.declaration.issues, []);
    output.push(Buffer.from(result.output.copyBytes()).toString("base64"));
  } catch (error) {
    if (!error.diagnostic) throw error;
    output.push(error.diagnostic.code);
  }
}
console.log(JSON.stringify(output));
"""

if __name__ == "__main__":
    audio = stage_python(ORIGINAL, AUDIO, selection()).output.copy_bytes()
    midi_render = test_render(360_000)
    too_few_members = OstfpLimits(max_archive_bytes=2_000_000, max_members=5, max_expanded_bytes=2_000_000)
    cases = [
        ("audio channel", ORIGINAL, AUDIO, selection(), LIMITS, None),
        ("MIDI channel with second freeze", audio, midi_render,
         selection(audio, channelId="melody", renderAssetId="melody-freeze", endTick=61440), LIMITS, None),
        ("stale render source", ORIGINAL, AUDIO, selection(inputProjectSha256="0" * 64), LIMITS, "SDK.STALE_ARTIFACT"),
        ("already frozen", audio, AUDIO, selection(audio, renderAssetId="another"), LIMITS, "SDK.INVALID_ARGUMENT"),
        ("asset ID collision", ORIGINAL, AUDIO, selection(renderAssetId="recording"), LIMITS, "SDK.INVALID_ARGUMENT"),
        ("unsafe asset path", ORIGINAL, AUDIO, selection(renderAssetId="../freeze"), LIMITS, "SDK.INVALID_ARGUMENT"),
        ("nonexistent channel", ORIGINAL, AUDIO, selection(channelId="missing"), LIMITS, "SDK.UNRESOLVED_RESOURCE"),
        ("bus is not a freeze owner", ORIGINAL, AUDIO, selection(channelId="parallel"), LIMITS, "SDK.INVALID_STRUCTURE"),
        ("wrong render length", ORIGINAL, test_render(22499), selection(), LIMITS, "SDK.INVALID_STRUCTURE"),
        ("wrong channel count", ORIGINAL, test_render(22500, 2), selection(), LIMITS, "SDK.INVALID_STRUCTURE"),
        ("uncaptured source material", ORIGINAL, test_render(22495), selection(endTick=3839), LIMITS, "SDK.INVALID_ARGUMENT"),
        ("not WAVE", ORIGINAL, b"not a WAVE file", selection(), LIMITS, "SDK.UNSUPPORTED_FORMAT"),
        ("output member limit", ORIGINAL, AUDIO, selection(), too_few_members, "SDK.RESOURCE_LIMIT"),
    ]
    payload = [(name, b64encode(source).decode(), b64encode(render).decode(), request, {
        "maxArchiveBytes": limits.max_archive_bytes, "maxExpandedBytes": limits.max_expanded_bytes,
        "maxMembers": limits.max_members,
    }) for name, source, render, request, limits, _ in cases]
    process = subprocess.run(["node", "--input-type=module", "-e", NODE], cwd=ROOT,
                             input=json.dumps(payload), text=True, capture_output=True, check=True)
    for (name, source, render, request, limits, error), javascript in zip(cases, json.loads(process.stdout), strict=True):
        try:
            staged = stage_python(source, render, request, limits)
        except SdkError as failure:
            assert failure.diagnostic.code == javascript == error, (name, failure.diagnostic, javascript, error)
        else:
            assert error is None, name
            check_saved(source, render, request, staged)
            assert staged.output.copy_bytes() == b64decode(javascript, validate=True), name
    print(f"PASS: {len(cases)} draft freeze staging cases across JavaScript and Python")
