"""Check the TypeScript-generated Audio Model fixtures with one isolated Python SDK."""

import base64
import json
import sys


def main():
    sys.path.insert(0, sys.argv[1])
    from ostf_sdk import (
        OstfpLimits, SdkError, inspect_native_ostfp_candidate, inspect_native_ostfp_draft,
        validate_candidate_audio_model,
    )

    matrix = json.load(sys.stdin)
    bounds = matrix["limits"]
    limits = OstfpLimits(max_archive_bytes=bounds["maxArchiveBytes"], max_members=bounds["maxMembers"],
                         max_expanded_bytes=bounds["maxExpandedBytes"])
    for case in matrix["cases"]:
        archive = base64.b64decode(case["archive"], validate=True)
        inspect = inspect_native_ostfp_candidate if case["candidate"] else inspect_native_ostfp_draft
        try:
            reopened = inspect(archive, limits)
        except SdkError as error:
            assert (error.diagnostic.code, error.diagnostic.message) == (case["code"], case["message"])
        else:
            assert not case["message"], f"Expected rejection: {case['message']}"
            assert reopened.original.copy_bytes() == archive
            mask = reopened.resolve_resource("production.json", "productionAsset", "mask")
            assert mask.copy_bytes().hex() == matrix["mask"]
        if case.get("pointer"):
            diagnostics = validate_candidate_audio_model(archive, limits).diagnostics
            assert [(d.code, d.message, d.document_path, d.pointer) for d in diagnostics] == [
                (case["code"], case["message"], "production.json", case["pointer"])]
    print(len(matrix["cases"]))


if __name__ == "__main__":
    main()
