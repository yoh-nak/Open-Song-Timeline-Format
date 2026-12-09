"""Insert a live CLAP effect through the reference host's checked factory."""

from contextlib import ExitStack
from copy import deepcopy
import json
import sys

from check_native_parameter import open_native
from effect_chain_insert import StagedEffect
from plugin_parameter_host import ReferenceParameterClient, ReferencePluginSession


CLAP_GAIN = "org.ostf.portable-dsp.gain-preview"


def check(paths):
    with open_native(paths[:2], clap=False) as vst, ExitStack() as leases:
        layout = {
            "tracks": [{"trackId": "vocal", "trackType": "audio", "name": "Vocal",
                        "enabled": True, "mute": False, "solo": False}],
            "instances": [{"instanceId": "vst", "trackId": "vocal", "kind": "effect", "position": 0, "bypass": False}],
            "connections": [],
        }
        original = deepcopy(layout)
        vst_state = vst.capture_state()
        discarded = []
        staged = []
        fail_readback = True

        def replace(expected, candidate):
            assert layout == expected
            layout.update(candidate)
            if fail_readback and len(candidate["instances"]) == 2:
                layout["instances"][1]["bypass"] = True
            return True

        def stage(key, review):
            assert review["plugin"]["pluginId"] == CLAP_GAIN
            lease = leases.enter_context(ExitStack())
            backend = lease.enter_context(open_native(paths[2:], clap=True))
            staged.append(key)

            def discard():
                lease.close()
                discarded.append(key)

            return StagedEffect(backend, discard)

        session = ReferencePluginSession(
            "native-insert", {"vst": vst}, lambda _: True, lambda *_: True,
            capture_inventory_layout=lambda: layout, replace_effect_layout=replace,
            capture_effect_insert_candidates=lambda _: {
                "catalogRevision": 1, "effects": [{"format": "clap", "pluginId": CLAP_GAIN, "displayName": "Gain"}],
            },
            stage_effect_insert=stage,
        )
        client = ReferenceParameterClient(
            session, lambda _: True, lambda *_: True, lambda *_: True,
            allows_inventory_track=lambda _: True, allows_effect_insert=lambda *_: True,
        )
        request = json.dumps({
            "revision": 1, "operation": "insert-effect", "target": "effect-chain",
            "input": {"projectId": "native-insert", "projectRevision": 1, "catalogRevision": 1,
                      "trackId": "vocal", "before": ["vst"], "afterInstanceId": "vst",
                      "plugin": {"format": "clap", "pluginId": CLAP_GAIN}},
        }).encode()
        try:
            assert client.apply_effect_insertion(request) == {"status": "rolled-back", "cause": "topology-readback"}
            assert discarded == staged and len(discarded) == 1 and layout == original
            assert client.read_catalog(discarded[0]) is None
            fail_readback = False
            result = client.apply_effect_insertion(request)
            assert result["status"] == "applied" and result["revision"] == 2
            key = result["instanceId"]
            assert key == staged[-1] and key not in discarded
            chain = client.read_effect_chain("vocal", 2)["chain"]
            assert [row["instanceId"] for row in chain["effects"]] == ["vst", key]
            catalog = client.read_catalog(key)
            assert catalog["plugin"] == {"format": "clap", "pluginId": CLAP_GAIN}
            assert catalog["parameters"][0]["value"] == 100
            assert client.undo_effect_insertion(2) == {"status": "applied", "revision": 3}
            assert layout == original and discarded == staged
            assert client.read_catalog(key) is None
            assert {row["instanceId"] for row in client.list_instances()} == {"vst"}
            assert vst.capture_state() == vst_state
        finally:
            client.close()
    print("Native effect insert and Undo: CLAP was registered then released; original VST3 state was preserved")


if __name__ == "__main__":
    if len(sys.argv) != 5:
        raise SystemExit("Usage: check_native_effect_insert.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE")
    check(sys.argv[1:])
