# SPDX-License-Identifier: MIT
"""Check the input boundary of saved SoundFont receiver replay."""

from importlib import import_module
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch


replay = import_module("check-soundfont-patch-handoff")


class SavedPatchTests(unittest.TestCase):
    def test_changed_inputs_stop_replay_before_inspection_or_output(self):
        names = ("map.json", "instrument.sf2", "external-instrument.ostfp", "receiverLibrary")
        identities = {name: replay.patch.digest(name.encode()) for name in names}
        for member in names:
            with self.subTest(member=member), TemporaryDirectory() as directory:
                root = Path(directory)
                output = root / "result"
                for name in names:
                    (root / name).write_bytes(name.encode())
                (root / "report.json").write_text(json.dumps({
                    "mapSha256": identities["map.json"], "archiveSha256": identities["external-instrument.ostfp"],
                    "external": {"declaredSha256": identities["instrument.sf2"]},
                    "receiverLibrarySha256": identities["receiverLibrary"],
                }), encoding="utf-8")
                (root / member).write_bytes(b"changed")
                with patch.object(replay, "inspect_edition_ostfp") as inspect:
                    with self.assertRaises(replay.SdkError) as refused:
                        replay.reopen_saved(root, root / "receiverLibrary", output)
                    inspect.assert_not_called()
                self.assertEqual(refused.exception.diagnostic.code, "SDK.STALE_ARTIFACT")
                self.assertEqual(refused.exception.pointer, f"/{member}")
                self.assertFalse(output.exists())


if __name__ == "__main__":
    unittest.main()
