# SPDX-License-Identifier: MIT

from unittest import TestCase

from preflight_clip_replacement import check_replacement


SELECTED = {"projectId": "project", "stateToken": "42", "trackId": "lead", "clipId": "melody"}


class ClipReplacementPreflight(TestCase):
    def test_complete_inventory_without_references_is_eligible(self):
        outcome = check_replacement(SELECTED, {**SELECTED, "referenceCoverage": "complete", "references": []})
        self.assertEqual(outcome, {"decision": "eligible-for-replacement", "targetId": "melody"})

    def test_no_link_found_in_an_incomplete_inventory_is_insufficient(self):
        for coverage in ("partial", "unavailable"):
            with self.subTest(coverage=coverage):
                outcome = check_replacement(SELECTED, {**SELECTED, "referenceCoverage": coverage, "references": []})
                self.assertEqual(outcome["decision"], "blocked")
                self.assertEqual(outcome["diagnostic"]["pointer"], "/current/referenceCoverage")

    def test_reports_bound_reference_on_the_target(self):
        references = [{"kind": "clip-group", "id": "10"}]
        outcome = check_replacement(SELECTED, {**SELECTED, "referenceCoverage": "partial", "references": references})
        self.assertEqual(outcome["decision"], "blocked")
        self.assertEqual(outcome["diagnostic"]["targetId"], "melody")
        self.assertEqual(outcome["diagnostic"]["references"], references)
        self.assertEqual(outcome["diagnostic"]["code"], "TOOLS.PROJECT_DEPENDENCIES_REQUIRE_CHECK")

    def test_changed_project_scope_or_revision_refuses_old_selection(self):
        for key in SELECTED:
            with self.subTest(key=key):
                current = {**SELECTED, key: "changed", "referenceCoverage": "complete", "references": []}
                outcome = check_replacement(SELECTED, current)
                self.assertEqual(outcome["diagnostic"]["code"], "SDK.STALE_ARTIFACT")
                self.assertEqual(outcome["diagnostic"]["pointer"], f"/current/{key}")

    def test_malformed_or_repeated_references_are_refused(self):
        valid = {"kind": "clip-group", "id": "10"}
        for references in (None, [{}], [valid, valid]):
            with self.subTest(references=references):
                outcome = check_replacement(SELECTED, {**SELECTED, "referenceCoverage": "complete", "references": references})
                self.assertEqual(outcome["decision"], "blocked")
                self.assertEqual(outcome["diagnostic"]["code"], "TOOLS.PREFLIGHT_INPUT_INVALID")
