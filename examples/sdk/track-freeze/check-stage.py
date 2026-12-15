"""Compare SDK staging outputs without writing over the source OSTFP."""

from base64 import b64decode, b64encode
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import subprocess
from wave import open as open_wave
from zipfile import ZipFile

from ostf_sdk import (OstfpLimits, SdkError, inspect_draft_ostfp_track_freezes, inspect_edition_ostfp, open_project,
                      stage_draft_track_freeze, stage_draft_track_rerender,
                      stage_draft_track_unfreeze, stage_draft_track_unfreeze_all)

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


def stage_python(source, render, request, limits=LIMITS, *, rerender=False):
    operation = stage_draft_track_rerender if rerender else stage_draft_track_freeze
    return operation(source, limits, render, channel_id=request["channelId"],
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
        for name in set(before.namelist()) - {"production.json", "manifest.json", "dsp.json"}:
            assert before.read(name) == after.read(name), name
        dsp_digest = check_dsp_pin(before, after)
        assert after.read(added) == render
        earlier = json.loads(before.read("production.json"))
        later = json.loads(after.read("production.json"))
        expected = earlier.pop("trackFreezes", [])
        index = next((index for index, record in enumerate(expected) if record["channelId"] == request["channelId"]),
                     len(expected))
        expected[index:index + 1] = [{**request, "scoreSha256": sha256(before.read("score.ostf")).hexdigest()}]
        assert later.pop("trackFreezes") == expected
        assert later["assets"].pop()["id"] == request["renderAssetId"]
        assert earlier == later
        old_manifest = json.loads(before.read("manifest.json"))
        new_manifest = json.loads(after.read("manifest.json"))
        assert new_manifest["assets"].pop()["path"] == added
        assert new_manifest["bindings"].pop()["resourceId"] == request["renderAssetId"]
        next(row for row in old_manifest["documents"] if row["role"] == "productionSession")["sha256"] = (
            sha256(after.read("production.json")).hexdigest()
        )
        if dsp_digest is not None:
            next(row for row in old_manifest["documents"] if row["role"] == "dsp")["sha256"] = dsp_digest
        assert new_manifest == old_manifest


def zip_files(files):
    output = BytesIO()
    with ZipFile(output, "w") as archive:
        for name, data in files.items():
            archive.writestr(name, data)
    return output.getvalue()


def update_dsp_pin(files, manifest):
    dsp = json.loads(files["dsp.json"])
    dsp["productionSha256"] = sha256(files["production.json"]).hexdigest()
    files["dsp.json"] = json.dumps(dsp).encode()
    next(row for row in manifest["documents"] if row["role"] == "dsp")["sha256"] = sha256(files["dsp.json"]).hexdigest()


def portable_fixture(*, enabled=True, bypass=False, native_state=False, selected="portable", automation=()):
    with ZipFile(ROOT / "examples/5.4/04-portable-dsp.ostfp") as old, ZipFile(BytesIO(ORIGINAL)) as example:
        files = {name: example.read(name) for name in example.namelist()}
        previous = json.loads(old.read("manifest.json"))
        manifest = json.loads(files["manifest.json"])
        production = json.loads(files["production.json"])
        device, = json.loads(old.read("production.json"))["devices"]
        device.update(enabled=enabled, bypass=bypass, rendererSelection=selected)
        if native_state:
            device.update(plugin={"format": "builtin", "pluginId": "fixture-fx", "name": "Fixture effect"},
                          stateAssetId="unbound-plugin-state")
            production["assets"].append({"id": "unbound-plugin-state", "purpose": "pluginState", "uri": "state.bin",
                                         "sha256": sha256(b"state").hexdigest(), "byteLength": 5,
                                         "mediaType": "application/octet-stream"})
        production["devices"] = [device]
        if automation:
            production["automation"] = [
                {"id": f"fx-{parameter}", "target": {"kind": "deviceControl", "deviceId": device["id"],
                 "parameter": parameter}, "valueType": "boolean", "interpolation": "step",
                 "points": [{"atTick": tick, "value": value} for tick, value in points]}
                for parameter, points in automation
            ]
        next(row for row in production["channels"] if row["id"] == "source")["deviceIds"] = [device["id"]]
        files["production.json"] = json.dumps(production).encode()
        manifest["documents"][0]["sha256"] = sha256(files["production.json"]).hexdigest()
        dsp = json.loads(old.read("dsp.json"))
        dsp.update(profileVersion="1.1.0", score=production["score"], graphs=dsp["graphs"][:1])
        files["dsp.json"] = json.dumps(dsp).encode()
        manifest["documents"].append({**next(row for row in previous["documents"] if row["role"] == "dsp"),
                                      "version": "1.1.0"})
        binding = next(row for row in previous["bindings"] if row["resourceKind"] == "dspResource")
        asset = next(row for row in previous["assets"] if row["id"] == binding["assetId"])
        manifest["assets"].append(asset)
        manifest["bindings"].append(binding)
        files[asset["path"]] = old.read(asset["path"])
    update_dsp_pin(files, manifest)
    files["manifest.json"] = json.dumps(manifest).encode()
    return zip_files(files)


def check_dsp_pin(before, after):
    if "dsp.json" not in before.namelist():
        return None
    old_digest = sha256(before.read("production.json")).hexdigest().encode()
    new_digest = sha256(after.read("production.json")).hexdigest().encode()
    dsp = after.read("dsp.json")
    assert dsp == before.read("dsp.json").replace(old_digest, new_digest, 1)
    digest = sha256(dsp).hexdigest()
    manifest = json.loads(after.read("manifest.json"))
    assert next(row for row in manifest["documents"] if row["role"] == "dsp")["sha256"] == digest
    return digest


def variant(source, *, mixer=False, unsupported_render=False, missing_input=False,
            missing_track=False, region_changes=None, asset_changes=None, missing_dsp_input=False):
    with ZipFile(BytesIO(source)) as archive:
        files = {name: archive.read(name) for name in archive.namelist()}
    production = json.loads(files["production.json"])
    manifest = json.loads(files["manifest.json"])
    if mixer:
        channel = next(channel for channel in production["channels"] if channel["id"] == "source")
        channel.update(gainDb=-5, pan=0.25)
        channel["sends"][0].update(gainDb=-8, enabled=True)
    if unsupported_render:
        asset = next(asset for asset in manifest["assets"] if asset["id"] == "source-freeze")
        content = b"X" + files[asset["path"]][1:]
        files[asset["path"]] = content
        asset["sha256"] = sha256(content).hexdigest()
        next(row for row in production["assets"] if row["id"] == "source-freeze")["sha256"] = asset["sha256"]
    if missing_input:
        manifest["bindings"] = [binding for binding in manifest["bindings"] if binding["resourceId"] != "source-audio"]
    if missing_track:
        next(row for row in production["channels"] if row["id"] == "melody")["trackId"] = "unknown-score-track"
    if region_changes is not None:
        production["audioRegions"][0].update(region_changes)
    if asset_changes is not None:
        next(row for row in production["assets"] if row["id"] == "source-audio").update(asset_changes)
    files["production.json"] = json.dumps(production).encode()
    manifest["documents"][0]["sha256"] = sha256(files["production.json"]).hexdigest()
    if "dsp.json" in files:
        update_dsp_pin(files, manifest)
    if missing_dsp_input:
        manifest["bindings"] = [binding for binding in manifest["bindings"] if binding["resourceKind"] != "dspResource"]
    files["manifest.json"] = json.dumps(manifest).encode()
    return zip_files(files)


def check_unfrozen(source, channel, staged):
    assert staged.original.copy_bytes() == source
    output = staged.output.copy_bytes()
    with ZipFile(BytesIO(source)) as before, ZipFile(BytesIO(output)) as after:
        if "production.json" not in before.namelist():
            assert channel is None and not staged.removed and output == source
            return
        initial = json.loads(before.read("production.json"))
        freezes = initial.pop("trackFreezes", [])
        removed = [freeze for freeze in freezes if channel is None or freeze["channelId"] == channel]
        if channel is None:
            assert [row.channel_id for row in staged.removed] == [row["channelId"] for row in removed]
        else:
            assert (staged.removed.channel_id if staged.removed else None) == (channel if removed else None)
        if not removed:
            assert output == source
            return
        assert set(before.namelist()) == set(after.namelist())
        for name in set(before.namelist()) - {"production.json", "manifest.json", "dsp.json"}:
            assert before.read(name) == after.read(name), name
        expected = [] if channel is None else [freeze for freeze in freezes if freeze["channelId"] != channel]
        latest = json.loads(after.read("production.json"))
        assert latest.pop("trackFreezes", None) == (expected or None)
        assert latest == initial
        manifest = json.loads(before.read("manifest.json"))
        manifest["documents"][0]["sha256"] = sha256(after.read("production.json")).hexdigest()
        dsp_digest = check_dsp_pin(before, after)
        if dsp_digest is not None:
            next(row for row in manifest["documents"] if row["role"] == "dsp")["sha256"] = dsp_digest
        assert json.loads(after.read("manifest.json")) == manifest
        if not expected:
            assert open_project(output, LIMITS).original.copy_bytes() == output


NODE = """
import { readFileSync } from "node:fs";
import assert from "node:assert/strict";
import { stageDraftTrackFreeze, stageDraftTrackRerender } from "./sdk/typescript/dist/index.js";
const stage = process.argv[1] === "rerender" ? stageDraftTrackRerender : stageDraftTrackFreeze;
const cases = JSON.parse(readFileSync(0, "utf8"));
const output = [];
for (const [name, source, render, request, limits] of cases) {
  const current = Buffer.from(source, "base64");
  const wav = Buffer.from(render, "base64");
  try {
    const result = await stage(current, limits, request, wav);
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

def check_render_cases(cases, *, rerender=False):
    payload = [(name, b64encode(source).decode(), b64encode(render).decode(), request, {
        "maxArchiveBytes": limits.max_archive_bytes, "maxExpandedBytes": limits.max_expanded_bytes,
        "maxMembers": limits.max_members,
    }) for name, source, render, request, limits, _ in cases]
    operation = "rerender" if rerender else "freeze"
    process = subprocess.run(["node", "--input-type=module", "-e", NODE, operation], cwd=ROOT,
                             input=json.dumps(payload), text=True, capture_output=True, check=True)
    for (name, source, render, request, limits, error), javascript in zip(cases, json.loads(process.stdout), strict=True):
        try:
            staged = stage_python(source, render, request, limits, rerender=rerender)
        except SdkError as failure:
            assert failure.diagnostic.code == javascript == error, (name, failure.diagnostic, javascript, error)
        else:
            assert error is None, name
            check_saved(source, render, request, staged)
            assert staged.output.copy_bytes() == b64decode(javascript, validate=True), name
    print(f"PASS: {len(cases)} draft {operation} staging cases across JavaScript and Python")


def check_rerender_cases(audio, midi_render, portable):
    second = selection(audio, channelId="melody", renderAssetId="melody-freeze", endTick=61440)
    both = stage_python(audio, midi_render, second).output.copy_bytes()
    mixed = variant(both, mixer=True)
    damaged = variant(audio, unsupported_render=True)
    missing = variant(audio, missing_input=True)
    frozen_dsp = stage_python(portable, AUDIO, selection(portable)).output.copy_bytes()
    request = selection(mixed, renderAssetId="source-rerender")
    replacement = test_render(22500)
    tight = OstfpLimits(max_archive_bytes=2_000_000, max_members=6, max_expanded_bytes=2_000_000)
    cases = [
        ("replace only the first freeze and retain later mixer edits", mixed, replacement, request, LIMITS, None),
        ("recover from an undecodable saved render", damaged, replacement,
         selection(damaged, renderAssetId="source-rerender"), LIMITS, None),
        ("rerender refreshes the Portable DSP pin", frozen_dsp, replacement,
         selection(frozen_dsp, renderAssetId="source-rerender"), LIMITS, None),
        ("rerender requires a saved freeze", ORIGINAL, replacement,
         selection(renderAssetId="source-rerender"), LIMITS, "SDK.INVALID_ARGUMENT"),
        ("cannot overwrite the previous WAVE", mixed, replacement,
         selection(mixed), LIMITS, "SDK.INVALID_ARGUMENT"),
        ("cannot use another channel's render ID", mixed, replacement,
         selection(mixed, renderAssetId="melody-freeze"), LIMITS, "SDK.INVALID_ARGUMENT"),
        ("old ZIP digest after mixer edit", mixed, replacement,
         {**request, "inputProjectSha256": sha256(both).hexdigest()}, LIMITS, "SDK.STALE_ARTIFACT"),
        ("new render does not cover the interval", mixed, test_render(22499), request, LIMITS, "SDK.INVALID_STRUCTURE"),
        ("missing original audio", missing, replacement, selection(missing, renderAssetId="source-rerender"),
         LIMITS, "SDK.UNRESOLVED_RESOURCE"),
        ("replacement would exceed the member limit", audio, replacement,
         selection(audio, renderAssetId="source-rerender"), tight, "SDK.RESOURCE_LIMIT"),
    ]
    check_render_cases(cases, rerender=True)


NODE_UNFREEZE = """
import { readFileSync } from "node:fs";
import assert from "node:assert/strict";
import { stageDraftTrackUnfreeze, stageDraftTrackUnfreezeAll } from "./sdk/typescript/dist/index.js";
const output = [];
for (const [name, source, channel, expected] of JSON.parse(readFileSync(0, "utf8"))) {
  const input = Buffer.from(source, "base64");
  const limits = { maxArchiveBytes: 2_000_000, maxMembers: 16, maxExpandedBytes: 2_000_000 };
  try {
    const staged = channel === null
      ? await stageDraftTrackUnfreezeAll(input, limits, expected)
      : await stageDraftTrackUnfreeze(input, limits, channel, expected);
    assert.deepEqual(Buffer.from(staged.original.copyBytes()), input, name);
    const removed = channel === null ? staged.removed.map(record => record.channelId) : staged.removed?.channelId ?? null;
    output.push([removed, Buffer.from(staged.output.copyBytes()).toString("base64")]);
  } catch (error) {
    if (!error.diagnostic) throw error;
    output.push(error.diagnostic.code);
  }
}
console.log(JSON.stringify(output));
"""


def check_unfreeze_cases(audio, midi_render, portable, boundary, midway):
    both = stage_python(audio, midi_render, selection(audio, channelId="melody",
                        renderAssetId="melody-freeze", endTick=61440)).output.copy_bytes()
    mixed = variant(both, mixer=True)
    frozen_dsp = stage_python(portable, AUDIO, selection(portable)).output.copy_bytes()
    frozen_boundary = stage_python(boundary, AUDIO, selection(boundary)).output.copy_bytes()
    frozen_midway = stage_python(midway, AUDIO, selection(midway)).output.copy_bytes()
    cases = [
        ("keep other freeze and later mixer edits", mixed, "source", sha256(mixed).hexdigest(), None),
        ("remove final freeze with undecodable render", variant(audio, unsupported_render=True), "source", None, None),
        ("already live", audio, "melody", None, None),
        ("already live in published project", ORIGINAL, "source", None, None),
        ("stale after mixer edit", mixed, "source", sha256(both).hexdigest(), "SDK.STALE_ARTIFACT"),
        ("unknown channel", audio, "unknown", None, "SDK.UNRESOLVED_RESOURCE"),
        ("ineligible channel", audio, "parallel", None, "SDK.INVALID_STRUCTURE"),
        ("missing original input", variant(audio, missing_input=True), "source", None, "SDK.UNRESOLVED_RESOURCE"),
        ("missing original Core track", variant(both, missing_track=True), "melody", None, "SDK.INVALID_MANIFEST"),
        ("original window exceeds source WAV", variant(audio, region_changes={"sourceStartFrame": 1}),
         "source", None, "SDK.INVALID_STRUCTURE"),
        ("original source sample rate disagrees with WAV", variant(audio, asset_changes={"sampleRateHz": 24000}),
         "source", None, "SDK.INVALID_STRUCTURE"),
        ("keep DSP bytes and later mixer edits", variant(frozen_dsp, mixer=True), "source", None, None),
        ("missing selected DSP coefficient on reactivation", variant(frozen_dsp, missing_dsp_input=True),
         "source", None, "SDK.UNRESOLVED_RESOURCE"),
        ("missing DSP input after freeze endpoint blocks live reactivation", frozen_boundary,
         "source", None, "SDK.UNRESOLVED_RESOURCE"),
        ("missing DSP input while active only by automation", variant(frozen_midway, missing_dsp_input=True),
         "source", None, "SDK.UNRESOLVED_RESOURCE"),
    ]
    return check_unfreeze_requests(cases)


def check_unfreeze_requests(cases):
    payload = [(name, b64encode(source).decode(), channel, expected or sha256(source).hexdigest())
               for name, source, channel, expected, _ in cases]
    result = subprocess.run(["node", "--input-type=module", "-e", NODE_UNFREEZE], cwd=ROOT,
                            input=json.dumps(payload), text=True, capture_output=True, check=True)
    for (name, source, channel, expected, error), javascript in zip(cases, json.loads(result.stdout), strict=True):
        try:
            digest = expected or sha256(source).hexdigest()
            if channel is None:
                staged = stage_draft_track_unfreeze_all(source, LIMITS, expected_project_sha256=digest)
            else:
                staged = stage_draft_track_unfreeze(source, LIMITS, channel_id=channel, expected_project_sha256=digest)
        except SdkError as failure:
            assert failure.diagnostic.code == javascript == error, (name, failure.diagnostic, javascript, error)
        else:
            assert error is None, name
            check_unfrozen(source, channel, staged)
            removed = [row.channel_id for row in staged.removed] if channel is None else (
                staged.removed.channel_id if staged.removed else None
            )
            assert javascript == [removed, b64encode(staged.output.copy_bytes()).decode()], name
    return len(cases)


def check_unfreeze_all_cases(midi_render, portable):
    midi = stage_python(ORIGINAL, midi_render, selection(
        channelId="melody", renderAssetId="melody-freeze", endTick=61440,
    )).output.copy_bytes()
    both = stage_python(midi, AUDIO, selection(midi)).output.copy_bytes()
    mixed = variant(both, mixer=True)
    missing = variant(both, missing_input=True)
    frozen_dsp = stage_python(portable, AUDIO, selection(portable)).output.copy_bytes()
    score_only = (ROOT / "examples/6.0/a-path-into-the-chorus.ostfp").read_bytes()
    return check_unfreeze_requests([
        ("remove both records and keep later mixer changes", mixed, None, None, None),
        ("remove both with an undecodable old WAV", variant(both, unsupported_render=True), None, None, None),
        ("second target has no original input", missing, None, None, "SDK.UNRESOLVED_RESOURCE"),
        ("first target alone can still be staged", missing, "melody", None, None),
        ("stale all-track request after a competing mixer edit", mixed, None, sha256(both).hexdigest(), "SDK.STALE_ARTIFACT"),
        ("all live with Production", ORIGINAL, None, None, None),
        ("score-only project has no freeze", score_only, None, None, None),
        ("all-track removal refreshes the Portable DSP pin", frozen_dsp, None, None, None),
        ("all-track removal checks the selected DSP resource", variant(frozen_dsp, missing_dsp_input=True),
         None, None, "SDK.UNRESOLVED_RESOURCE"),
    ])


def check_external_freeze_assets():
    external = b"required preset test bytes"
    with ZipFile(BytesIO(ORIGINAL)) as archive:
        files = {name: archive.read(name) for name in archive.namelist()}
    manifest = json.loads(files["manifest.json"])
    manifest["externalAssets"] = [{"id": "preset", "purpose": "pluginPreset",
                                   "uri": "https://example.invalid/preset", "authorizationRequired": True,
                                   "onMissing": "fail", "sha256": sha256(external).hexdigest()}]
    files["manifest.json"] = json.dumps(manifest).encode()
    source = zip_files(files)
    assets = {"preset": external}

    def stage(operation, archive, render_id):
        result = operation(archive, LIMITS, AUDIO, channel_id="source", render_asset_id=render_id, end_tick=3840,
                           input_project_sha256=sha256(archive).hexdigest(), external_assets=assets)
        return result.output.copy_bytes()

    frozen = stage(stage_draft_track_freeze, source, "first-render")
    assert not inspect_draft_ostfp_track_freezes(frozen, LIMITS, external_assets=assets).records[0].issues
    replaced = stage(stage_draft_track_rerender, frozen, "second-render")
    fingerprint = sha256(replaced).hexdigest()
    single = stage_draft_track_unfreeze(replaced, LIMITS, channel_id="source", expected_project_sha256=fingerprint,
                                        external_assets=assets).output.copy_bytes()
    all_tracks = stage_draft_track_unfreeze_all(replaced, LIMITS, expected_project_sha256=fingerprint,
                                                external_assets=assets).output.copy_bytes()
    assert single == all_tracks
    for archive in (frozen, replaced, all_tracks):
        with ZipFile(BytesIO(archive)) as result:
            assert json.loads(result.read("manifest.json"))["externalAssets"] == manifest["externalAssets"]
            assert not any(result.read(name) == external for name in result.namelist())
    mutable = bytearray(external)
    inspection = inspect_edition_ostfp(all_tracks, LIMITS, external_assets={"preset": mutable})
    mutable[:] = bytes(len(mutable))
    assert inspection.resolve_external_asset("preset").copy_bytes() == external
    for lookup in (lambda: inspection.resolve_external_asset("not-declared"),
                   lambda: inspection.read_member("preset"),
                   lambda: inspection.resolve_resource("production.json", "productionAsset", "preset")):
        try:
            lookup()
        except SdkError as failure:
            assert failure.diagnostic.code == "SDK.UNRESOLVED_RESOURCE"
        else:
            raise AssertionError("An external snapshot leaked into member or binding resolution")
    refused = []
    for supplied in (None, {"preset": b"changed"}, {"preset": external, "undeclared": external}):
        try:
            inspect_draft_ostfp_track_freezes(frozen, LIMITS, external_assets=supplied)
        except SdkError as failure:
            refused.append([failure.diagnostic.code, failure.pointer])
        else:
            raise AssertionError("Invalid external preset supply passed")
    js = r'''
import { readFileSync } from "node:fs";
import { createHash } from "node:crypto";
import { inspectDraftOstfpTrackFreezes, inspectEditionOstfp, stageDraftTrackFreeze, stageDraftTrackRerender,
  stageDraftTrackUnfreeze, stageDraftTrackUnfreezeAll } from "./sdk/typescript/dist/index.js";
const [source, render, preset] = JSON.parse(readFileSync(0, "utf8")).map(value => Buffer.from(value, "base64"));
const limits = { maxArchiveBytes: 2000000, maxExpandedBytes: 2000000, maxMembers: 16 };
const digest = bytes => createHash("sha256").update(bytes).digest("hex");
const request = (bytes, renderAssetId) => ({ channelId: "source", renderAssetId, endTick: 3840,
  inputProjectSha256: digest(bytes) });
const mutable = Buffer.from(preset);
const assets = new Map([["preset", mutable]]);
const inFlight = stageDraftTrackFreeze(source, limits, request(source, "first-render"), render, assets);
mutable.fill(0);
const frozen = (await inFlight).output.copyBytes();
assets.set("preset", preset);
const replaced = (await stageDraftTrackRerender(frozen, limits, request(frozen, "second-render"), render, assets))
  .output.copyBytes();
const single = (await stageDraftTrackUnfreeze(replaced, limits, "source", digest(replaced), assets)).output.copyBytes();
const all = (await stageDraftTrackUnfreezeAll(replaced, limits, digest(replaced), assets)).output.copyBytes();
const snapshotInput = Buffer.from(preset);
const opening = inspectEditionOstfp(all, limits, new Map([["preset", snapshotInput]]));
snapshotInput.fill(0);
const inspection = await opening;
const snapshot = Buffer.from(inspection.resolveExternalAsset("preset").copyBytes()).toString("base64");
const refusals = [];
for (const supplied of [undefined, new Map([["preset", Buffer.from("changed")]]),
    new Map([["preset", preset], ["undeclared", preset]])]) {
  try { await inspectDraftOstfpTrackFreezes(frozen, limits, supplied); }
  catch (error) { refusals.push([error.diagnostic.code, error.pointer]); }
}
console.log(JSON.stringify({ archives: [frozen, replaced, single, all].map(bytes => Buffer.from(bytes).toString("base64")),
  snapshot, refusals }));
'''
    payload = json.dumps([b64encode(value).decode() for value in (source, AUDIO, external)])
    result = subprocess.run(["node", "--input-type=module", "-e", js], cwd=ROOT,
                            input=payload, text=True, capture_output=True, check=True)
    report = json.loads(result.stdout)
    assert [b64decode(value) for value in report["archives"]] == [frozen, replaced, single, all_tracks]
    assert report["refusals"] == refused
    assert b64decode(report["snapshot"]) == external
    print("PASS: external asset bytes stay out of freeze candidates; Python and JavaScript archives and refusals agree")


if __name__ == "__main__":
    audio = stage_python(ORIGINAL, AUDIO, selection()).output.copy_bytes()
    midi_render = test_render(360_000)
    too_few_members = OstfpLimits(max_archive_bytes=2_000_000, max_members=5, max_expanded_bytes=2_000_000)
    missing_track = variant(ORIGINAL, missing_track=True)
    bad_window = variant(ORIGINAL, region_changes={"sourceStartFrame": 1})
    bad_fades = variant(ORIGINAL, region_changes={"fadeInTicks": 2300, "fadeOutTicks": 2300})
    inflated_source = variant(ORIGINAL, region_changes={"sourceStartFrame": 1}, asset_changes={"frameCount": 22501})
    wrong_source_channels = variant(ORIGINAL, asset_changes={"audioChannels": 2})
    portable = portable_fixture()
    unbound_dsp = variant(portable, missing_dsp_input=True)
    bypassed_dsp = variant(portable_fixture(bypass=True), missing_dsp_input=True)
    portable_with_native_state = portable_fixture(native_state=True)
    native_with_unbound_state = portable_fixture(native_state=True, selected="native")
    late_enable = (("enabled", ((1920, True),)),)
    midway_dsp = portable_fixture(enabled=False, automation=late_enable)
    unbound_midway = variant(midway_dsp, missing_dsp_input=True)
    unbound_native_midway = portable_fixture(enabled=False, native_state=True, selected="native", automation=late_enable)
    frozen_end_enable = variant(portable_fixture(enabled=False, automation=(("enabled", ((3840, True),)),)),
                                missing_dsp_input=True)
    swapped_controls = variant(portable_fixture(enabled=False, automation=(
        ("enabled", ((1920, True),)), ("bypass", ((1920, True),)),
    )), missing_dsp_input=True)
    overridden_at_zero = variant(portable_fixture(automation=(("enabled", ((0, False),)),)), missing_dsp_input=True)
    unbypassed_midway = variant(portable_fixture(bypass=True, automation=(("bypass", ((1920, False),)),)),
                                missing_dsp_input=True)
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
        ("missing Core track", missing_track, midi_render,
         selection(missing_track, channelId="melody", endTick=61440), LIMITS, "SDK.INVALID_MANIFEST"),
        ("region beyond source WAV", bad_window, AUDIO, selection(bad_window), LIMITS, "SDK.INVALID_STRUCTURE"),
        ("fades exceed region", bad_fades, AUDIO, selection(bad_fades), LIMITS, "SDK.INVALID_STRUCTURE"),
        ("inflated source frame count", inflated_source, AUDIO, selection(inflated_source), LIMITS, "SDK.INVALID_STRUCTURE"),
        ("wrong source channel metadata", wrong_source_channels, AUDIO, selection(wrong_source_channels),
         LIMITS, "SDK.INVALID_STRUCTURE"),
        ("rebind selected DSP graph and keep coefficient bytes", portable, AUDIO, selection(portable), LIMITS, None),
        ("missing selected DSP coefficient", unbound_dsp, AUDIO, selection(unbound_dsp),
         LIMITS, "SDK.UNRESOLVED_RESOURCE"),
        ("bypassed DSP does not use its unbound coefficient", bypassed_dsp, AUDIO, selection(bypassed_dsp), LIMITS, None),
        ("portable selection does not require alternate native state", portable_with_native_state, AUDIO,
         selection(portable_with_native_state), LIMITS, None),
        ("native selection still requires its state", native_with_unbound_state, AUDIO,
         selection(native_with_unbound_state), LIMITS, "SDK.UNRESOLVED_RESOURCE"),
        ("bound DSP enabled by automation", midway_dsp, AUDIO, selection(midway_dsp), LIMITS, None),
        ("missing DSP input when enabled midway", unbound_midway, AUDIO,
         selection(unbound_midway), LIMITS, "SDK.UNRESOLVED_RESOURCE"),
        ("missing native state when enabled midway", unbound_native_midway, AUDIO,
         selection(unbound_native_midway), LIMITS, "SDK.UNRESOLVED_RESOURCE"),
        ("enable at exclusive freeze endpoint", frozen_end_enable, AUDIO, selection(frozen_end_enable), LIMITS, None),
        ("same-tick enable and bypass have no active gap", swapped_controls, AUDIO, selection(swapped_controls), LIMITS, None),
        ("point at zero overrides saved enabled flag", overridden_at_zero, AUDIO,
         selection(overridden_at_zero), LIMITS, None),
        ("missing DSP input when bypass turns off midway", unbypassed_midway, AUDIO,
         selection(unbypassed_midway), LIMITS, "SDK.UNRESOLVED_RESOURCE"),
    ]
    check_render_cases(cases)
    check_rerender_cases(audio, midi_render, portable)
    unfreeze_count = check_unfreeze_cases(audio, midi_render, portable, frozen_end_enable, midway_dsp)
    print(f"PASS: {unfreeze_count} draft unfreeze staging cases across JavaScript and Python")
    all_count = check_unfreeze_all_cases(midi_render, portable)
    print(f"PASS: {all_count} all-track unfreeze and comparison cases across JavaScript and Python")
    check_external_freeze_assets()
