# SPDX-License-Identifier: MIT

from unittest import TestCase

from check import sha256
from verify_archive_edit_apply import bind_preview, verify_apply


class ArchiveEditApplyTests(TestCase):
    def setUp(self):
        self.notes = b"take-a\n0,480,0,60,90\n"
        self.source = b"source"
        self.candidate = b"candidate"
        common = {"projectId": "song", "instanceId": "tool", "memberPath": "metadata/tools.json", "memberSha256": "digest"}
        report = {
            "mode": "embedded-project", "status": "eligible",
            "source": {**common, "packageSha256": sha256(self.source)},
            "candidate": {**common, "packageSha256": sha256(self.candidate)},
        }
        self.binding = bind_preview(report, "native-project", "epoch:1", self.notes)
        self.live = {"mode": "embedded-project",
                     "host_features": ["edit-transaction", "project-owned-ostfp", "shared-archive-note-undo"],
                     "native_project_id": "native-project", "native_revision": "epoch:1", "notes": self.notes,
                     "source": self.source, "candidate": self.candidate}

    def test_exact_context_is_eligible(self):
        self.assertEqual(verify_apply(self.binding, **self.live)["status"], "eligible")

    def test_changed_mode_project_revision_selection_or_bytes_is_refused(self):
        for key, value, pointer in (
            ("mode", "standalone-export", "/archiveEditMode"),
            ("native_project_id", "other-project", "/project/id"),
            ("native_revision", "epoch:2", "/project/revision"),
            ("notes", self.notes.replace(b"take-a", b"take-b"), "/project/selection"),
            ("source", b"newer", "/source/packageSha256"),
            ("candidate", b"other-candidate", "/candidate/packageSha256"),
        ):
            with self.subTest(key=key):
                result = verify_apply(self.binding, **(self.live | {key: value}))
                self.assertEqual(result["status"], "refused")
                self.assertEqual(result["diagnostic"]["code"], "SDK.STALE_ARTIFACT")
                self.assertEqual(result["diagnostic"]["pointer"], pointer)
                self.assertEqual(result["diagnostic"]["targetId"], "tool")

    def test_revoked_current_feature_does_not_accept_preview(self):
        result = verify_apply(self.binding, **(self.live | {"host_features": ["edit-transaction", "project-owned-ostfp"]}))
        self.assertEqual(result["status"], "refused")
        self.assertEqual(result["diagnostic"]["missingHostFeatures"], ["shared-archive-note-undo"])

    def test_preview_bound_to_an_offer_requires_its_original_profile(self):
        self.binding["profileSha256"] = sha256(b"profile")
        self.assertEqual(verify_apply(self.binding, **self.live, profile=b"profile")["status"], "eligible")
        for profile in (None, b"different profile"):
            with self.subTest(profile=profile):
                result = verify_apply(self.binding, **self.live, profile=profile)
                self.assertEqual(result["diagnostic"]["pointer"], "/implementationProfile/sha256")

    def test_guard_required_by_preview_cannot_be_dropped_at_apply(self):
        self.binding["preflight"]["nativeRevisionGuard"] = True
        refused = verify_apply(self.binding, **self.live)
        self.assertEqual(refused["status"], "refused")
        self.assertEqual(refused["diagnostic"]["missingHostFeatures"], ["native-revision-guard"])
        guarded = self.live | {"host_features": [*self.live["host_features"], "native-revision-guard"]}
        accepted = verify_apply(self.binding, **guarded)
        self.assertEqual(accepted["status"], "eligible")
        self.assertIs(accepted["nativeRevisionGuard"], True)
        changed = verify_apply(self.binding, **(guarded | {"native_revision": "epoch:2"}))
        self.assertEqual(changed["diagnostic"]["pointer"], "/project/revision")

    def test_strict_apply_checks_an_older_preview_and_rejects_a_malformed_flag(self):
        self.assertEqual(verify_apply(self.binding, **self.live, require_native_revision_guard=True)["status"], "refused")
        self.binding["preflight"]["nativeRevisionGuard"] = "true"
        with self.assertRaisesRegex(ValueError, "boolean native revision guard"):
            verify_apply(self.binding, **self.live)
