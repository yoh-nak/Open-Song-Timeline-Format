"""Exercise the opt-in OSTFP freeze reader with real embedded WAV bytes."""

import base64
from io import BytesIO
import json
from hashlib import sha256
from pathlib import Path
import subprocess
from zipfile import ZipFile

from ostf_sdk import OstfpLimits, SdkError, inspect_draft_ostfp_track_freezes, open_project

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
SOURCE = HERE.parent / "mixer-sends/two-sends.ostfp"
LIMITS = OstfpLimits(max_archive_bytes=200_000, max_expanded_bytes=200_000, max_members=16)


def digest(data):
    return sha256(data).hexdigest()


def draft(*, bpm=None, tempo_change=None, end_tick=3840, rate=None, missing_binding=False, bad_pcm=False,
          stale=False, tampered=False):
    with ZipFile(SOURCE) as archive:
        files = {name: archive.read(name) for name in archive.namelist()}
    manifest = json.loads(files["manifest.json"])
    production = json.loads(files["production.json"])
    if bpm is not None or tempo_change is not None:
        score = json.loads(files["score.ostf"])
        tempos = score["timeline"]["tempoChanges"]
        if bpm is not None:
            tempos[0]["bpm"] = bpm
        if tempo_change is not None:
            tempos.append(tempo_change)
        files["score.ostf"] = json.dumps(score).encode()
    score_sha = digest(files["score.ostf"])
    manifest["score"]["sha256"] = production["score"]["sha256"] = score_sha
    production["trackFreezes"] = [{
        "channelId": "melody", "renderAssetId": "source-audio", "endTick": end_tick,
        "scoreSha256": "0" * 64 if stale else score_sha, "inputProjectSha256": digest(SOURCE.read_bytes()),
    }]
    if rate is not None:
        production["assets"][0]["sampleRateHz"] = rate
    if missing_binding:
        manifest["bindings"].clear()
    if bad_pcm or tampered:
        wav = bytearray(files["assets/phrase.wav"])
        wav[0] = 0
        files["assets/phrase.wav"] = bytes(wav)
        if bad_pcm:
            manifest["assets"][0]["sha256"] = production["assets"][0]["sha256"] = digest(wav)
    files["production.json"] = json.dumps(production).encode()
    manifest["documents"][0]["sha256"] = digest(files["production.json"])
    files["manifest.json"] = json.dumps(manifest).encode()
    result = BytesIO()
    with ZipFile(result, "w") as archive:
        for name, data in files.items():
            archive.writestr(name, data)
    return result.getvalue()


def expected(*issues, observed=None, expected=None, declarations=()):
    return [{"issues": list(issues), "declarations": list(declarations), "observed": observed, "expected": expected}]


CASES = [
    ("published project without freezes", SOURCE.read_bytes(), []),
    ("exact endpoint", draft(), expected(observed=22500, expected=22500)),
    ("fractional frame ceiling", draft(bpm=128.001), expected(observed=22500, expected=22500)),
    ("step tempo change", draft(tempo_change={"at": 1920, "bpm": 256}),
     expected("render-length-mismatch", observed=22500, expected=16875)),
    ("render too long", draft(end_tick=3839), expected("render-length-mismatch", observed=22500, expected=22495)),
    ("wrong declared sample rate", draft(rate=12001), expected("pcm-declaration-mismatch", observed=22500, expected=22500)),
    ("unbound render", draft(missing_binding=True), expected("unbound-render")),
    ("malformed PCM", draft(bad_pcm=True), expected("unsupported-pcm")),
    ("changed bytes with old Manifest digest", draft(tampered=True), {"error": "SDK.INVALID_MANIFEST"}),
    ("stale Score in freeze", draft(stale=True), expected(declarations=("stale-score",))),
    ("endpoint outside saved duration", draft(end_tick=61441), expected("timing-unavailable", observed=22500)),
]


def inspect_python(source):
    try:
        result = inspect_draft_ostfp_track_freezes(source, LIMITS)
    except SdkError as error:
        return {"error": error.diagnostic.code}
    assert result.original.copy_bytes() == source
    assert result.production_path == "production.json"
    return [{"issues": list(row.issues), "declarations": list(row.declaration.issues),
             "observed": row.observed_frame_count, "expected": row.expected_frame_count} for row in result.records]


NODE = """
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { inspectDraftOstfpTrackFreezes, openProject } from "./sdk/typescript/dist/index.js";
const limits = { maxArchiveBytes: 200_000, maxExpandedBytes: 200_000, maxMembers: 16 };
const cases = JSON.parse(readFileSync(0, "utf8"));
await assert.rejects(openProject(Buffer.from(cases[1][1], "base64"), limits),
  error => error.diagnostic.code === "SDK.INVALID_MANIFEST");
const output = [];
for (const [name, encoded] of cases) {
  const bytes = Buffer.from(encoded, "base64");
  let result;
  try {
    result = await inspectDraftOstfpTrackFreezes(bytes, limits);
  } catch (error) {
    output.push({error: error.diagnostic.code});
    continue;
  }
  assert.deepEqual(Buffer.from(result.original.copyBytes()), bytes, name);
  assert.equal(result.productionPath, "production.json");
  output.push(result.records.map(row => ({
    issues: row.issues, declarations: row.declaration.issues,
    observed: row.observedFrameCount, expected: row.expectedFrameCount,
  })));
}
console.log(JSON.stringify(output));
"""

if __name__ == "__main__":
    try:
        open_project(CASES[1][1], LIMITS)
    except SdkError as error:
        assert error.diagnostic.code == "SDK.INVALID_MANIFEST"
    else:
        raise AssertionError("Published reader accepted the freeze draft")
    payload = [(name, base64.b64encode(source).decode("ascii")) for name, source, _ in CASES]
    process = subprocess.run(["node", "--input-type=module", "-e", NODE], cwd=ROOT,
                             input=json.dumps(payload), text=True, capture_output=True, check=True)
    for (name, source, wanted), javascript in zip(CASES, json.loads(process.stdout), strict=True):
        python = inspect_python(source)
        assert javascript == python == wanted, (name, javascript, python, wanted)
    print(f"PASS: {len(CASES)} bound draft freeze cases across JavaScript and Python")
