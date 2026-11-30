"""Exercise the same standalone resource declarations in the Python binding."""
import hashlib
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(sys.argv[1]).resolve()))
from ostf_sdk import (SdkError, describe_capabilities, inspect_core_migration_source,
                      inspect_supplied_core_resource, migrate_core_to_native_draft)

root = Path(__file__).resolve().parents[1]
fixture = json.loads((root / "sdk/fixtures/core-supplied-resource.json").read_bytes())
profile = json.loads(describe_capabilities())
assert any("core-supplied-resource" in offer["claimIds"] for offer in profile["offers"])
for path in fixture["sources"]:
    score = json.loads((root / path).read_bytes())
    for case in fixture["cases"]:
        value = {**score, "format": case.get("format", score["format"]), "version": case.get("version", score["version"]),
                 "resources": case["rows"]}
        source = bytearray(json.dumps(value, ensure_ascii=False).encode())
        data = bytearray.fromhex(case.get("data", fixture["data"]))
        original, supplied = bytes(source), bytes(data)
        try:
            result = inspect_supplied_core_resource(source, fixture["resourceId"], data,
                case.get("scoreLimit", len(source)), case.get("resourceLimit", len(data)))
        except SdkError as exc:
            assert exc.diagnostic.code == case.get("error"), (case["name"], exc.diagnostic)
            continue
        assert "error" not in case, case["name"]
        source.clear()
        data.clear()
        row = next(r for r in case["rows"] if r["id"] == fixture["resourceId"])
        assert [result[k] for k in ("resourceId", "kind", "uri", "declaredSha256")] == [
            row["id"], row["kind"], row["uri"], row.get("sha256")], case["name"]
        assert result["identity"] == {"sha256": hashlib.sha256(supplied).hexdigest(), "byteLength": len(supplied)}
        assert result["scoreIdentity"] == {"sha256": hashlib.sha256(original).hexdigest(), "byteLength": len(original)}
        assert result["bytes"].copy_bytes() == supplied, case["name"]
print("Python supplied Core resource cases passed:", len(fixture["sources"]) * len(fixture["cases"]))

baseline = json.loads((root / fixture["sources"][0]).read_bytes())
wav = (root / "examples/sdk/workshop/song/base.wav").read_bytes()
saved = {"id": "daybreak.preview", "kind": "audio", "uri": "song/base.wav"}
for pinned in (True, False):
    declaration = {**saved, "sha256": hashlib.sha256(wav).hexdigest()} if pinned else saved
    source = json.dumps({**baseline, "resources": [declaration]}).encode()
    preflight = inspect_core_migration_source(source, 65536)
    assert any(b.code == "standalone-resource-unverified" and b.pointer == "/resources/0" for b in preflight.blockers)
    checked = inspect_supplied_core_resource(source, saved["id"], wav, 65536, len(wav))
    assert checked["declaredSha256"] == declaration.get("sha256")
    try:
        migrate_core_to_native_draft(source, 65536)
    except SdkError as exc:
        assert exc.diagnostic.code == "SDK.UNSUPPORTED_FORMAT" and "standalone-resource-unverified" in exc.diagnostic.message
    else:
        raise AssertionError("Score-only migration unexpectedly accepted external media")
    assert preflight.original.copy_bytes() == source
assert migrate_core_to_native_draft(json.dumps(baseline).encode(), 65536).inspection.version == "6.0.0-draft.1"
print("Standalone 5.4 score-only migration: pinned, unpinned, and resource-free cases passed.")
