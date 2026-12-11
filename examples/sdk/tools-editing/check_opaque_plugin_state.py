"""Verify saved legacy device state survives a supported peer edit."""

from io import BytesIO
import json
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from preflight_editing_profile import sdk
from native_plugin_state_package import DeviceBinding, LIMITS, NativeState, build_package, read_bound_states


def main():
    opaque = NativeState("aax", "example.opaque", b"opaque saved bytes")
    editable = NativeState("vst3", "example.editable", b"previous state")
    replacement = NativeState("vst3", "example.editable", b"replacement state")
    opaque_binding = DeviceBinding("opaque", "opaque-device")
    editable_binding = DeviceBinding("editable", "editable-device")
    bindings = {"opaque": opaque_binding, "editable": editable_binding}
    source = build_package((opaque, editable), bindings=tuple(bindings.values()))
    assert read_bound_states(source, bindings) == {"opaque": opaque, "editable": editable}
    project = sdk.inspect_edition_ostfp(source, LIMITS)
    identity = project.original.identify()
    try:
        sdk.replace_ostfp_plugin_state(source, identity, LIMITS, opaque_binding.channel_id, opaque_binding.device_id,
                                      opaque.format, opaque.plugin_id, replacement.data)
    except sdk.SdkError as error:
        assert error.diagnostic.code == "SDK.INVALID_ARGUMENT"
    else:
        raise AssertionError("The native edit accepted an out-of-scope plug-in format")

    updated = sdk.replace_ostfp_plugin_state(source, identity, LIMITS,
                                            editable_binding.channel_id, editable_binding.device_id,
                                            editable.format, editable.plugin_id, replacement.data).copy_bytes()
    with TemporaryDirectory(prefix="ostf-opaque-device-") as directory:
        root = Path(directory)
        input_path, state_path, output_path = (root / name for name in ("input.ostfp", "state.bin", "output.ostfp"))
        input_path.write_bytes(source)
        state_path.write_bytes(replacement.data)
        script = Path(__file__).with_suffix(".mjs")
        subprocess.run([os.environ.get("OSTF_TEST_NODE", "node"), script, input_path, state_path, output_path],
                       check=True, timeout=30)
        updated_js = output_path.read_bytes()

    for archive in (updated, updated_js):
        assert read_bound_states(archive, bindings) == {"opaque": opaque, "editable": replacement}
        with ZipFile(BytesIO(source)) as original, ZipFile(BytesIO(archive)) as result:
            assert original.namelist() == result.namelist()
            changed = {name for name in original.namelist() if original.read(name) != result.read(name)}
            before, after = (json.loads(package.read("production.json"))["devices"] for package in (original, result))
            assert next(device for device in before if device["id"] == opaque_binding.device_id) == next(
                device for device in after if device["id"] == opaque_binding.device_id)
        assert changed == {"manifest.json", "production.json", "assets/editable-device-state.bin"}
    print("PASS: Both SDKs preserved opaque AAX metadata and state, refused AAX edits and updated the VST3 peer")


if __name__ == "__main__":
    main()
