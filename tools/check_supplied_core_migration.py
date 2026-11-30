"""Check preservation and failure boundaries of the explicit standalone media migration."""
import hashlib
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(sys.argv[1]).resolve()))
from ostf_sdk import SdkError, describe_capabilities, migrate_core_with_supplied_resources

root = Path(__file__).resolve().parents[1]
fixture = json.loads((root / "sdk/fixtures/standalone-media-migration.json").read_bytes())
baseline = json.loads((root / fixture["source"]).read_bytes())
assert any("core-media-migration" in o["claimIds"] for o in json.loads(describe_capabilities())["offers"])
for case in fixture["cases"]:
    score = {**baseline, "resources": case["rows"], "version": case.get("version", baseline["version"]),
             "extensions": {"org.example.migration": {"version": "5.4.0"}}}
    if case.get("unresolvedSong"):
        score["song"] = {**score["song"], "primaryMelodyTrackId": "missing"}
    original = json.dumps(score, indent=2).encode()
    source = bytearray(original)
    supplied = {key: bytearray.fromhex(data) for key, data in case["supplied"].items()}
    try:
        report = migrate_core_with_supplied_resources(source, supplied, case.get("scoreLimit", 65536),
                                                      case.get("each", 64), case.get("total", 256))
    except SdkError as exc:
        assert exc.diagnostic.code == case.get("error"), (case["name"], exc.diagnostic)
        assert source == original
        continue
    assert "error" not in case, case["name"]
    source.clear()
    for value in supplied.values():
        value.clear()
    supplied.clear()
    migration, resources = report["migration"], report["resources"]
    expected = original.replace(b'"version": "5.4.0"', b'"version": "6.0.0"', 1)
    assert migration.original.copy_bytes() == original and migration.output.copy_bytes() == expected
    assert migration.inspection.version == "6.0.0"
    assert migration.original_identity.sha256 == hashlib.sha256(original).hexdigest()
    assert migration.output_identity.sha256 == hashlib.sha256(expected).hexdigest()
    assert [r["resourceId"] for r in resources] == [r["id"] for r in case["rows"]]
    for row, declaration in zip(resources, case["rows"]):
        data = bytes.fromhex(case["supplied"][row["resourceId"]])
        assert row["bytes"].copy_bytes() == data
        assert row["uri"] == declaration["uri"] and row["declaredSha256"] == declaration.get("sha256")
        assert row["identity"] == {"sha256": hashlib.sha256(data).hexdigest(), "byteLength": len(data)}
workshop = root / "examples/sdk/workshop"
legacy = (workshop / "daybreak-legacy.ostf").read_bytes()
current = (workshop / "daybreak-with-audio.ostf").read_bytes()
take = (workshop / "song/base.wav").read_bytes()
files = {"daybreak.preview": take}
assert len(legacy) == len(current)
try:
    migrate_core_with_supplied_resources(legacy, files, len(legacy) - 1, len(take), len(take))
except SdkError as exc:
    assert exc.diagnostic.code == "SDK.RESOURCE_LIMIT", exc.diagnostic
else:
    raise AssertionError("Accepted a score one byte over the declared limit")
daybreak = migrate_core_with_supplied_resources(legacy, files, len(legacy), len(take), len(take))
assert daybreak["migration"].output.copy_bytes() == current
assert daybreak["resources"][0]["bytes"].copy_bytes() == take
assert daybreak["resources"][0]["uri"] == "song/base.wav"
print("Daybreak migration reproduced the distributed score and WAV.")
print("Python standalone media migrations passed:", len(fixture["cases"]))
