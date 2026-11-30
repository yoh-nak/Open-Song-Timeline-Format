"""Exercise the same standalone resource declarations in the Python binding."""
import hashlib
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(sys.argv[1]).resolve()))
from ostf_sdk import SdkError, describe_capabilities, inspect_supplied_core_resource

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
