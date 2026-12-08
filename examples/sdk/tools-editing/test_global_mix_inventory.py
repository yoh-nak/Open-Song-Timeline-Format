"""Exercise a mixed-format inventory with fixture host facts and caller grants."""

from copy import deepcopy
import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "sdk" / "python" / "src"))

from global_mix_inventory import build_global_plugin_inventory


def sample_snapshot():
    catalog = json.loads((ROOT / "sdk/fixtures/tool-parameter-catalog.json").read_bytes())["catalog"]
    tracks = [{"trackId": identity, "name": identity, "trackType": kind, "enabled": True, "mute": False, "solo": False}
              for identity, kind in (("keys", "instrument"), ("vocal", "audio"), ("room", "return"),
                                     ("band", "bus"), ("mix", "master"), ("hidden", "midi"))]
    placements = (("keys", "keys-eq", "vst3", 2), ("keys", "piano", "vst3", 0),
                  ("room", "vocal-reverb", "clap", 0), ("band", "bus-eq", "vst3", 0),
                  ("mix", "limiter", "au", 0), ("hidden", "secret", "clap", 0))
    instances = [
        {"trackId": track, "instanceId": identity, "format": format_name,
         "pluginId": {"keys-eq": "eq", "bus-eq": "eq", "vocal-reverb": "org.example.reverb"}.get(identity, identity),
         "position": position, "bypass": identity == "bus-eq",
         "kind": "instrument" if identity == "piano" else "effect", "nativeState": "private"}
        for track, identity, format_name, position in placements
    ]
    connections = [
        {"connectionId": identity, "sourceTrackId": source, "destinationTrackId": target, "kind": kind}
        for identity, source, target, kind in (
            ("main", "keys", "band", "output"), ("aux", "keys", "room", "send"),
            ("return", "room", "band", "output"), ("sum", "band", "mix", "output"),
            ("detector", "vocal", "band", "sidechain"), ("feedback", "band", "room", "send"),
            ("hidden-edge", "hidden", "mix", "output"),
        )
    ]
    eq_catalogs = [
        {**catalog, "instanceId": instance_id, "plugin": {"format": "vst3", "pluginId": "eq"},
         "catalogRevision": revision,
         "parameters": [{**catalog["parameters"][0], "semantic": {"id": "mix.wet", "source": "host"},
                         "value": mix}]}
        for instance_id, revision, mix in (("keys-eq", 3, 50), ("bus-eq", 6, 75))
    ]
    return {"projectId": "song-session", "projectRevision": 5, "tracks": tracks,
            "instances": instances, "connections": connections, "catalogs": [catalog, *eq_catalogs]}


def view(snapshot):
    return build_global_plugin_inventory(
        snapshot, visible_tracks={"keys", "vocal", "room", "band", "mix"},
        visible_instances={"keys-eq", "piano", "vocal-reverb", "bus-eq", "secret"},
    )


class GlobalMixInventoryTests(unittest.TestCase):
    def test_project_view_preserves_instance_and_signal_path_identity(self):
        snapshot = sample_snapshot()
        original = deepcopy(snapshot)
        result = view(snapshot)
        tracks = {track["trackId"]: track for track in result["tracks"]}
        self.assertEqual({track["trackType"] for track in tracks.values()}, {"instrument", "audio", "return", "bus", "master"})
        self.assertEqual([plugin["instanceId"] for plugin in tracks["keys"]["plugins"]], ["piano", "keys-eq"])
        eq, bus_eq = tracks["keys"]["plugins"][1], tracks["band"]["plugins"][0]
        self.assertEqual(eq["pluginId"], bus_eq["pluginId"])
        self.assertNotEqual(eq["instanceId"], bus_eq["instanceId"])
        self.assertEqual([item["catalog"]["catalogRevision"] for item in (eq, bus_eq)], [3, 6])
        self.assertEqual([item["catalog"]["parameters"][0]["value"] for item in (eq, bus_eq)], [50, 75])
        self.assertTrue(bus_eq["bypass"])
        self.assertEqual(tracks["room"]["plugins"][0]["catalog"], snapshot["catalogs"][0])
        self.assertEqual(tracks["mix"]["plugins"], [])
        self.assertEqual({edge["connectionId"] for edge in result["routingGraph"]["connections"]},
                         {"main", "aux", "return", "sum", "detector", "feedback"})
        for private in ("secret", "hidden", "nativeState", "limiter"):
            self.assertNotIn(private, json.dumps(result))
        self.assertEqual(snapshot, original)
        full = build_global_plugin_inventory(snapshot, visible_tracks={row["trackId"] for row in snapshot["tracks"]},
                                             visible_instances={row["instanceId"] for row in snapshot["instances"]})
        self.assertEqual({plugin["format"] for track in full["tracks"] for plugin in track["plugins"]},
                         {"vst3", "clap", "au"})

    def test_refuses_an_inconsistent_capture(self):
        for field, value in (("projectRevision", 4), ("projectId", "other"),
                             ("plugin", {"format": "vst3", "pluginId": "org.example.reverb"})):
            with self.subTest(field=field):
                snapshot = sample_snapshot()
                snapshot["catalogs"][0][field] = value
                with self.assertRaisesRegex(ValueError, "Catalog does not match"):
                    view(snapshot)
        snapshot = sample_snapshot()
        snapshot["instances"].append(snapshot["instances"][0])
        with self.assertRaisesRegex(ValueError, "unique nonempty instanceId"):
            view(snapshot)
        snapshot = sample_snapshot()
        snapshot["connections"][0]["destinationTrackId"] = "removed"
        with self.assertRaisesRegex(ValueError, "Invalid routing connection"):
            view(snapshot)


if __name__ == "__main__":
    unittest.main()
