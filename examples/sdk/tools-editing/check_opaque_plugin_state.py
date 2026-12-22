"""Replay the bounded state replacement contract with both installed SDKs."""

import hashlib
from io import BytesIO
import json
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from preflight_editing_profile import sdk
from native_plugin_state_package import DeviceBinding, LIMITS, NativeState, build_package, read_bound_states, with_shared_vst3_state


def expect(code, action):
    try:
        action()
    except sdk.SdkError as error:
        assert error.diagnostic.code == code, error
    else:
        raise AssertionError(f"Expected {code}")


def main():
    formats = ("vst3", "clap", "au")
    states = {name: NativeState(name, f"example.{name}", f"previous {name} state".encode())
              for name in (*formats, "aax")}
    bindings = {name: DeviceBinding(name, f"{name}-device") for name in states}
    source = build_package(tuple(states.values()), bindings=tuple(bindings.values()))
    original = bytearray(source)
    identity = sdk.inspect_edition_ostfp(source, LIMITS).original.identify()
    replacement = bytearray(b"Replacement native state with a different byte length\x00")
    state_snapshot = bytes(replacement)
    shared = with_shared_vst3_state(source)
    shared_identity = sdk.inspect_edition_ostfp(shared, LIMITS).original.identify()

    def edit(package, pin, name, data, plugin_id=None, device_id=None):
        binding = bindings[name]
        return sdk.replace_ostfp_plugin_state(package, pin, LIMITS, binding.channel_id,
                                              device_id or binding.device_id, name,
                                              plugin_id or states[name].plugin_id, data).copy_bytes()

    expect("SDK.INVALID_ARGUMENT", lambda: edit(original, identity, "aax", replacement))
    expect("SDK.UNSUPPORTED_FORMAT", lambda: edit(shared, shared_identity, "vst3", replacement))
    with TemporaryDirectory(prefix="ostf-plugin-state-") as directory:
        folder = Path(directory)
        input_path, payload_path, shared_path = (folder / name for name in ("input.ostfp", "state.bin", "shared.ostfp"))
        input_path.write_bytes(source)
        payload_path.write_bytes(state_snapshot)
        shared_path.write_bytes(shared)
        subprocess.run([os.environ.get("OSTF_TEST_NODE", "node"), Path(__file__).with_suffix(".mjs"),
                        input_path, payload_path, folder, shared_path], check=True, timeout=45)
        for name in formats:
            assert edit(original, identity, name, states[name].data) == source
            candidate = edit(original, identity, name, replacement)
            expect("SDK.STALE_ARTIFACT", lambda: edit(candidate, identity, name, replacement))
            expect("SDK.INVALID_ARGUMENT", lambda: edit(original, identity, name, replacement, plugin_id="example.other"))
            expect("SDK.INVALID_ARGUMENT", lambda: edit(original, identity, name, b""))
            expect("SDK.UNRESOLVED_RESOURCE", lambda: edit(original, identity, name, replacement, device_id="unknown"))

            expected = {**states, name: NativeState(name, states[name].plugin_id, state_snapshot)}
            for archive in (candidate, (folder / f"{name}.ostfp").read_bytes()):
                assert read_bound_states(archive, bindings) == expected
                with ZipFile(BytesIO(source)) as before, ZipFile(BytesIO(archive)) as after:
                    assert before.namelist() == after.namelist()
                    changed = {member for member in before.namelist() if before.read(member) != after.read(member)}
                    state_path = f"assets/{bindings[name].device_id}-state.bin"
                    assert changed == {"manifest.json", "production.json", state_path}
                    production_bytes = after.read("production.json")
                    manifest = json.loads(after.read("manifest.json"))
                    production = json.loads(production_bytes)
                    previous_manifest = json.loads(before.read("manifest.json"))
                    previous_production = json.loads(before.read("production.json"))
                    assert manifest["bindings"] == previous_manifest["bindings"]
                    assert production["devices"] == previous_production["devices"]
                    asset, = (row for row in manifest["assets"] if row["path"] == state_path)
                    resource, = (row for row in production["assets"] if row["uri"] == state_path)
                    digest = hashlib.sha256(state_snapshot).hexdigest()
                    assert (asset["sha256"], asset["sizeBytes"]) == (digest, len(state_snapshot))
                    assert (resource["sha256"], resource["byteLength"]) == (digest, len(state_snapshot))
                    assert manifest["documents"][0]["sha256"] == hashlib.sha256(production_bytes).hexdigest()
    assert original == source and replacement == state_snapshot
    print("PASS: installed state replacement, no-op and refusals for VST3, CLAP and AU; AAX bytes preserved")


if __name__ == "__main__":
    main()
