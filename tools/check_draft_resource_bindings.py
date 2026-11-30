"""Check independent package snapshots in one isolated Python interpreter."""
from base64 import b64decode
import json
import sys

sys.path.insert(0, sys.argv[1])
from ostf_sdk import OstfpLimits, SdkError, inspect_native_ostfp_draft


def check(case):
    archive = b64decode(case["archive"], validate=True)
    limits = OstfpLimits(max_archive_bytes=2000000, max_expanded_bytes=2000000, max_members=100)
    try:
        inspection = inspect_native_ostfp_draft(archive, limits)
    except SdkError as exc:
        assert exc.diagnostic.code == case["expectedCode"], exc.diagnostic
        if case["expectedMessage"]:
            assert exc.diagnostic.message == case["expectedMessage"], exc.diagnostic
        return

    assert not case["expectedCode"], "Unexpected ZIP member reference acceptance"
    assert inspection.score_path == case["expectedPath"], inspection.score_path
    if case["expectedResourceHex"]:
        for resource_id in case["resourceIds"]:
            resolved = inspection.resolve_resource(case["ownerPath"], case["ownerKind"], resource_id)
            assert resolved.copy_bytes().hex() == case["expectedResourceHex"], resource_id


for case in json.load(sys.stdin.buffer):
    try:
        check(case)
    except Exception as exc:
        raise RuntimeError(f"Failed resource binding case: {case['label']}") from exc
    print(f"PASS {case['label']} (TypeScript and Python)")
