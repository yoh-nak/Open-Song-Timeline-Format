# SPDX-License-Identifier: MIT
"""Check the separate export gate against changed native save observations."""

import json
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase, main
from unittest.mock import patch

import replay_native_save_export as replay_export
from check import sha256
from check_external_archive_velocity import NativeSaveMismatch, check_native_save, native_save_receipt


class NativeSaveTests(TestCase):
    def test_peer_comparison_requires_distinct_hosts_and_matching_edit(self):
        with TemporaryDirectory() as storage:
            root = Path(storage).resolve(strict=True)

            def fixture(name, digest, proposal):
                folder = root / name
                folder.mkdir()
                files = {}
                for path in ("source.ostfp", "candidate.ostfp", "exported.ostfp",
                             "capture/selection.json", "capture/preview/proposal.json"):
                    destination = folder / Path(path).name
                    destination.write_text(proposal if path.endswith("proposal.json") else "{}", encoding="utf-8")
                    files[path] = destination
                recorded = {"recordedOrigin": {"hostExecutableSha256": digest},
                            "replayed": {"source": {"packageSha256": "a" * 64}, "candidate": {},
                                         "velocities": {"applied": [80]}, "nativeSave": {"nativeTake": name}},
                            "exportedArchiveSha256": "b" * 64, "refusals": {}}
                return recorded, files

            left = fixture("first", "1" * 64, '{"velocity":80}')
            right = fixture("second", "2" * 64, '{"velocity":80}')
            with patch.object(replay_export, "replay", side_effect=[left, right]):
                result = replay_export.compare_peers(root / "first", root / "second")
            self.assertEqual([row["nativeSave"]["nativeTake"] for row in result["observations"]], ["first", "second"])
            with patch.object(replay_export, "replay", side_effect=[left, left]):
                with self.assertRaisesRegex(ValueError, "same host executable"):
                    replay_export.compare_peers(root / "first", root / "first")
            right[1]["capture/preview/proposal.json"].write_text('{"velocity":81}', encoding="utf-8")
            with patch.object(replay_export, "replay", side_effect=[left, right]):
                with self.assertRaisesRegex(ValueError, "saved Tool edit differs"):
                    replay_export.compare_peers(root / "first", root / "second")

    def test_bundle_matches_the_exact_export_and_both_refusals(self):
        with TemporaryDirectory() as storage:
            root = Path(storage).resolve(strict=True)
            for name in replay_export.FILES:
                path = root / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(b"fixture")
            candidates = {
                "origin.json": {"version": 1, "instanceId": "tool", "hostBuild": "Fixture host",
                                "os": "Windows", "architecture": "x86_64", "hostExecutableSha256": "d" * 64},
                "preflight.json": {"mode": "standalone-export"},
                "capture/selection.json": dict.fromkeys(("operation", "mode", "target", "noteIds", "startTick", "endTick")),
            }
            for name, payload in candidates.items():
                (root / name).write_text(json.dumps(payload), encoding="utf-8")
            accepted = {"scope": "native-note-undo-and-separate-ostfp",
                        "candidate": {"packageSha256": sha256(b"fixture")}}
            refusals = []
            for phase, pointer in replay_export.REFUSALS.items():
                error = NativeSaveMismatch("tool", pointer, "Stale controlled observation.")
                refusals.append(error)
                (root / phase / "refusal.json").write_text(
                    json.dumps({"status": "refused", "diagnostic": error.diagnostic}), encoding="utf-8",
                )
            with patch.object(replay_export, "verify", side_effect=[accepted, *refusals]):
                report, _ = replay_export.replay(root)
            self.assertEqual(set(report["refusals"]), set(replay_export.REFUSALS))
            (root / "exported.ostfp").write_bytes(b"changed")
            with patch.object(replay_export, "verify", return_value=accepted):
                with self.assertRaisesRegex(ValueError, "export differs"):
                    replay_export.replay(root)
            (root / "exported.ostfp").write_bytes(b"fixture")
            (root / "notes-changed/exported.ostfp").write_bytes(b"unexpected")
            with patch.object(replay_export, "verify", return_value=accepted):
                with self.assertRaisesRegex(ValueError, "refused capture has an export output"):
                    replay_export.replay(root)

    def test_exact_save_and_fresh_notes_are_both_required(self):
        with TemporaryDirectory() as storage:
            root = Path(storage).resolve(strict=True)
            native = root / "native.project"
            notes = root / "notes.csv"
            saved = b"native session bytes"
            reopened = b"2\n0,1920,0,77,80\n1920,3840,0,76,96\n"
            native.write_bytes(saved)
            notes.write_bytes(reopened.replace(b"\n", b"\r\n"))
            report = {"nativeTake": "2", "source": {"packageSha256": "a" * 64, "instanceId": "tool"},
                      "candidate": {"packageSha256": "b" * 64}}
            receipt = native_save_receipt(report, native, reopened)
            result = check_native_save(report, receipt, native, notes, reopened)
            self.assertEqual(result["status"], "matched-native-save")
            notes.write_bytes(reopened.replace(b",80", b",77"))
            with self.assertRaises(NativeSaveMismatch) as mismatch:
                check_native_save(report, receipt, native, notes, reopened)
            self.assertEqual(mismatch.exception.diagnostic["pointer"], "/nativeSave/notes")
            notes.write_bytes(reopened)
            native.write_bytes(b"resaved with the same notes")
            with self.assertRaises(NativeSaveMismatch) as mismatch:
                check_native_save(report, receipt, native, notes, reopened)
            self.assertEqual(mismatch.exception.diagnostic["pointer"], "/nativeSave/projectSha256")
            native.write_bytes(saved)
            with self.assertRaises(NativeSaveMismatch) as mismatch:
                check_native_save(report, {**receipt, "candidatePackageSha256": "c" * 64}, native, notes, reopened)
            self.assertEqual(mismatch.exception.diagnostic["pointer"], "/nativeSaveReceipt")


if __name__ == "__main__":
    main()
