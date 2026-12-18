"""Reopen the TypeScript fixture independently, then with a selected Python SDK."""
from hashlib import sha256
import json
from pathlib import Path
import sys
from zipfile import ZipFile

if not __debug__:
    raise RuntimeError("Assertions are required")
folder = Path("artifacts/d6113-compat")
spec = Path("artifacts/official-6.0.0/OSTF-6.0.0-specification.zip")
wheel = Path("artifacts/d6113-sdk125.whl")
assert sha256(spec.read_bytes()).hexdigest() == "0e30431efa2cbbb1e53c256480edfe028d1983b94bede6c2351d0ae08c663e60"
with ZipFile(spec) as z:
    catalog = json.loads(z.read("public-schema-catalog.json"))
    assert catalog["catalogVersion"] == 7
    assert b"ostf:multi-measure-rest" not in z.read(catalog["specificationEntryPoint"])
    schemas = {p: json.loads(z.read(p)) for p in z.namelist()
               if p.startswith(("schema/6.0.0/", "baseline/")) and p.endswith(".schema.json")}
    (folder / "schemas.json").write_text(json.dumps(schemas), encoding="utf-8")

# No SDK imports here. Resolve measure IDs by written order and unfold finite visits.
ranges = {"base": (), "legacy": ((1, 5),), "preserved": ((1, 5),), "migrated": ((1, 5),),
          "added": ((1, 5),), "resized": ((2, 5),), "cleared": (), "released": ()}
files = {k: (folder / (k + ".ostf")).read_bytes() for k in ranges}
for name, data in files.items():
    doc = json.loads(data)
    n = doc["notation"]
    bars = sorted(n["measures"], key=lambda m: m["order"])
    ids = [m["id"] for m in bars]
    assert len(set(ids)) == 8 and doc["ppq"] == 480
    assert [m["durationQuarter"] for m in bars] == [
        {"numerator": beats, "denominator": 1} for beats in [4]*5 + [3]*3]
    voices = [v["id"] for v in n["voices"]]
    assert voices == ["voice", "lower-voice"]
    for bar in ids[1:5]:
        rests = [e for e in n["events"] if e["measureId"] == bar]
        assert sorted(e["voiceId"] for e in rests) == sorted(voices)
        assert all(e["kind"] == "rest" and e["fullMeasureRest"] for e in rests)
    assert [(m["at"], m["numerator"], m["denominator"]) for m in doc["timeline"]["meterChanges"]] == [
        (0, 4, 4), (9600, 3, 4)]
    assert n["attributeChanges"][0]["measureId"] == ids[5]
    assert [(r["kind"], r["anchor"]["measureId"]) for r in n["navigation"]] == [
        ("repeat-start", ids[0]), ("repeat-end", ids[4])]
    assert n["navigation"][1]["repeatCount"] == 2
    attacks = sorted((c["start"] + a["start"], a["id"]) for t in doc["tracks"]
                     for c in t["clips"] for a in c["notes"])
    assert attacks == [(0, "a"), (480, "c"), (9600, "b"), (12480, "d")]
    cursor, played = 0, []
    for visit in doc["performancePlans"][0]["visits"]:
        segment = visit["sourceRange"]
        start, duration = segment["start"], segment["duration"]
        played.extend((cursor + t - start, key) for t, key in attacks if start <= t < start + duration)
        cursor += duration
    assert cursor == 23520 and played == [(0, "a"), (480, "c"), (9600, "a"), (10080, "c"),
                                          (19200, "b"), (22080, "d")]
    found = []
    if name in ("legacy", "preserved"):
        ext = n.pop("extensions")["io.github.yoh-nak.ostf.multimeasure-rests"]
        assert ext["version"] == "1.0.0" and ext["data"]["groups"] == [ids[1:5]]
        found.append((1, 5))
    elif ranges[name]:
        span, = n["spans"]
        assert (span["kind"], span["code"]) == ("other", "ostf:multi-measure-rest")
        lo, hi = (ids.index(span[k]["measureId"]) for k in ("start", "end"))
        assert span["start"]["offsetQuarter"] == {"numerator": 0, "denominator": 1}
        assert span["end"]["offsetQuarter"] == bars[hi]["durationQuarter"]
        found.append((lo, hi+1))
        n["spans"].clear()
    assert tuple(found) == ranges[name] and doc == json.loads(files["base"]), name
print("Independent reopen:", len(files), "scores", played, cursor)

if sys.argv[1:] == ["published"]:
    assert sha256(wheel.read_bytes()).hexdigest() == "770b1431b3e99755700c6c64befd2c9e754d1e9efc802464e8c8acea30dad17a"
    root = wheel.resolve()
else:
    assert not sys.argv[1:]
    root = Path("sdk/python/src").resolve()
sys.path.insert(0, str(root))
import ostf_sdk.core as sdk
assert Path(sdk.__file__).is_relative_to(root)
for name, data in files.items():
    assert sdk.read_notation_multi_measure_rests(data) == ranges[name], name
for before, after in [("base", "added"), ("added", "resized"), ("resized", "cleared")]:
    assert sdk.stage_notation_multi_measure_rests(files[before], ranges[after]).copy_bytes() == files[after]
resaved = sdk.stage_notation_marks(files["legacy"], [], []).copy_bytes()
if root == wheel.resolve():
    assert resaved == files["migrated"] and not hasattr(sdk, "export_notation_multi_measure_rests")
else:
    assert resaved == files["legacy"]
    convert = sdk.export_notation_multi_measure_rests
    assert convert(resaved, "d6-113")[0].copy_bytes() == files["migrated"]
    for name in ("legacy", "migrated", "resized"):
        warning = ("OSTF.MULTI_MEASURE_REST_DISPLAY_LOSS",)
        assert convert(files[name], "ostf-6.0.0") == (None, warning)
        result, diagnostics = convert(files[name], "ostf-6.0.0", True)
        assert result.copy_bytes() == files["released"] and diagnostics == warning
print("Python reopen and byte comparison passed:", root.name)
