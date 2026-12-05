"""Verify the package writer and durable Undo with real native fixture states."""

from contextlib import closing
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from check_native_automation import automation_command, encode_plan, rendered_blocks
from check_native_parameter import HERE, open_native, require
from check_saved_automation import FORMATS, build_fixture, read_plan
from native_plugin_state_package import LIMITS, PRODUCTION, NativeState, read_states
from native_state_checkpoint import PROJECT, _prepare, _restart_undo, _store
from ostf_sdk import ByteSequence, SdkError, inspect_edition_ostfp, replace_ostfp_device_automation_point


def render(pair, plan, *, vst3):
    result = subprocess.run(automation_command(*pair, vst3=vst3), input=encode_plan(plan), text=True,
                            capture_output=True, check=True, timeout=10)
    return rendered_blocks(result.stdout, vst3=vst3)


def verify(paths):
    parameters, states = {}, []
    pairs = (paths[:2], paths[2:])
    for format_name, pair in zip(FORMATS, pairs, strict=True):
        with open_native(pair, clap=format_name == "clap") as native:
            states.append(NativeState(format_name, native.plugin_id, native.capture_state()))
            parameters[format_name] = native.native_parameter_id
    source = build_fixture(tuple(states), parameters)
    original = ByteSequence.capture(source, LIMITS.max_archive_bytes)
    identity = original.identify()
    lane = "vst3-gain-lane"
    stage = replace_ostfp_device_automation_point
    edited = stage(source, identity, LIMITS, lane, 4, .125)
    require(stage(source, identity, LIMITS, lane, 4, .25).copy_bytes() == source, "no-op changed the archive")
    linear = build_fixture(tuple(states), parameters, interpolation="linear")
    try:
        stage(linear, ByteSequence.capture(linear, LIMITS.max_archive_bytes).identify(), LIMITS, lane, 4, .125)
    except SdkError as error:
        require(error.diagnostic.code == "SDK.UNSUPPORTED_FORMAT", "expected linear lane rejection")
    else:
        raise AssertionError("linear lane accepted")
    guards = [(edited.copy_bytes(), lane, 4, .125, "SDK.STALE_ARTIFACT"),
              (source, "missing", 4, .125, "SDK.UNRESOLVED_RESOURCE"),
              (source, lane, 3, .125, "SDK.UNRESOLVED_RESOURCE"),
              (source, lane, 4, True, "SDK.INVALID_ARGUMENT"),
              (source, lane, 4, 1.01, "SDK.INVALID_ARGUMENT")]
    for data, candidate, tick, value, code in guards:
        try:
            stage(data, identity, LIMITS, candidate, tick, value)
        except SdkError as error:
            require(error.diagnostic.code == code, f"expected {code}, got {error.diagnostic.code}")
        else:
            raise AssertionError(f"{code} was not raised")

    opened = inspect_edition_ostfp(source, LIMITS)
    changed = inspect_edition_ostfp(edited.copy_bytes(), LIMITS)
    require(opened.member_paths == changed.member_paths, "member paths changed")
    for member in opened.member_paths:
        if member not in ("manifest.json", PRODUCTION):
            require(opened.read_member(member).copy_bytes() == changed.read_member(member).copy_bytes(),
                    f"unrelated member changed: {member}")
    production = opened.read_member(PRODUCTION).copy_bytes()
    expected_production = production.replace(b'"atTick":4,"value":0.25', b'"atTick":4,"value":0.125', 1)
    require(changed.read_member(PRODUCTION).copy_bytes() == expected_production,
            "another Production token changed")
    require(read_states(edited.copy_bytes()) == tuple(states), "native state changed")
    before = read_plan(source, parameters)
    after = read_plan(edited.copy_bytes(), parameters)
    require(after["clap"] == before["clap"], "the other device lane changed")
    require(render(pairs[0], after["vst3"]["input"], vst3=True) == [[1, .5, .5, .125, 12.5]],
            "VST3 did not render the saved value")
    require(render(pairs[1], after["clap"]["input"], vst3=False) == [[1, .5, .5, .25, -1, -.5, -.5, -.25, 25]],
            "the CLAP lane did not retain its output")

    with TemporaryDirectory() as workspace:
        directory = Path(workspace)
        source_path, output_path, linear_path = (directory / name for name in
                                                 ("before.ostfp", "after.ostfp", "linear.ostfp"))
        source_path.write_bytes(source)
        linear_path.write_bytes(linear)
        subprocess.run(["node", str(HERE / "write-saved-automation.mjs"), str(source_path), str(output_path),
                        str(linear_path)],
                       check=True, timeout=15)
        require(output_path.read_bytes() == edited.copy_bytes(), "the writers disagree on fixture bytes")
        database = directory / "automation.sqlite"
        operation = "edit-vst3-automation"
        with closing(_store(database)) as store:
            require(store.replace(PROJECT, None, original, "seed").state == "saved", "could not seed original")
            base = store.read(PROJECT)
            _prepare(store, base, edited, operation)
            require(store.replace(PROJECT, base.revision, edited, operation).revision == "2", "could not commit lane")
            require(store.read(PROJECT).bytes.copy_bytes() == edited.copy_bytes(), "saved edit did not reopen")
        require(_restart_undo(database, operation) == {"state": "saved", "revision": "3"}, "Undo failed")
        with closing(_store(database)) as reopened:
            restored = reopened.read(PROJECT).bytes.copy_bytes()
        require(restored == source, "Undo failed to recover exact OSTFP bytes")
        require(render(pairs[0], read_plan(restored, parameters)["vst3"]["input"], vst3=True) == [[1, .5, .5, .25, 25]],
                "Undo did not recover original sound")
    print("Saved step lane: both writers agreed; VST3 25% -> 12.5% -> 25%; original OSTFP recovered by durable Undo.")


if __name__ == "__main__":
    if len(sys.argv) != 5:
        raise SystemExit("usage: check_saved_automation_edit.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE")
    verify(sys.argv[1:])
