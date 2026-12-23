"""Run saved point transactions without native binaries using opaque state fixtures."""
from contextlib import closing
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

from check_saved_automation_edit import verify_proposal
from check_saved_automation import FORMATS, build_fixture
from native_plugin_state_package import LIMITS, NativeState
from native_state_checkpoint import PROJECT, _store, _undo
from ostf_sdk import (
    ByteSequence, insert_ostfp_device_automation_point, remove_ostfp_device_automation_point,
    replace_ostfp_device_automation_point,
)
from saved_automation_proposal import INSERT_OPERATION, OPERATION, REMOVE_OPERATION, encode_request, handle_request

HERE = Path(__file__).resolve().parent
LANE = "vst3-gain-lane"


def check_transaction(directory, original, operation, tick, before, after, expected):
    fields = dict(projectId=PROJECT, baseRevision="1", baseSha256=original.identify().sha256,
                  laneId=LANE, atTick=tick, before=before, after=after)
    wire = encode_request(fields, operation=operation)
    db = directory / (operation + ".sqlite")
    with closing(_store(db)) as store:
        assert store.replace(PROJECT, None, original, "seed").state == "saved"

        def request(key, confirmation, grants):
            decisions = iter(grants)
            return handle_request(store, wire, lambda lane, at: next(decisions),
                                  confirmed=confirmation, operation_id=key)["state"]

        for index, confirmation in enumerate(("false", 1, False, None)):
            assert request(f"preview-{index}", confirmation, [True]) == "checked"
        assert request("invalid-grant", True, ["false"]) == "denied"
        assert request("revoked", True, [True, 1]) == "denied"
        assert _undo(store, "revoked") == {"state": "uncommitted"}
        assert store.read(PROJECT).revision == "1"
        assert request("confirmed", True, [True, True]) == "saved"
        assert store.read(PROJECT).bytes.copy_bytes() == expected
        assert request("duplicate", True, [True]) == "stale"
    with closing(_store(db)) as reopened:
        assert _undo(reopened, "confirmed")["state"] == "saved"
        assert reopened.read(PROJECT).bytes.copy_bytes() == original.copy_bytes()
        assert _undo(reopened, "confirmed")["state"] == "already-saved"
        assert handle_request(reopened, wire, lambda *_: True, confirmed=True,
                              operation_id="after-undo")["state"] == "stale"


def main(directory):
    states = tuple(NativeState(name, "fixture." + name, name.encode()) for name in FORMATS)
    ids = {name: "gain" for name in FORMATS}
    source = build_fixture(states, ids)
    original = ByteSequence.capture(source, LIMITS.max_archive_bytes)
    base = (source, original.identify(), LIMITS, LANE)
    paths = [directory / (name + ".ostfp") for name in ("source", "edit", "linear", "insert", "remove")]
    paths[0].write_bytes(source)
    paths[2].write_bytes(build_fixture(states, ids, interpolation="linear"))
    subprocess.run(["node", HERE / "write-saved-automation.mjs", *paths], check=True)
    edited = replace_ostfp_device_automation_point(*base, 4, .125)
    for operation, tick, before, after, output, path in (
        (OPERATION, 4, .25, .125, edited, paths[1]),
        (INSERT_OPERATION, 2, None, .125, insert_ostfp_device_automation_point(*base, 2, .125), paths[3]),
        (REMOVE_OPERATION, 1, .5, None, remove_ostfp_device_automation_point(*base, 1), paths[4]),
    ):
        assert path.read_bytes() == output.copy_bytes()
        check_transaction(directory, original, operation, tick, before, after, output.copy_bytes())
    restored, _, _ = verify_proposal(directory, original, edited, None, None)
    assert restored == source
    print("Saved automation: 3 byte-identical edits, confirmation, grants, durable Undo and Project Sync passed")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without Python optimization.")
    with TemporaryDirectory() as workspace:
        main(Path(workspace))
