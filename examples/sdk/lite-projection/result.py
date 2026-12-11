import json
from pathlib import Path

import ostf_sdk
from ostf_sdk import OstfpLimits, conversion
from ostf_sdk.conversion import LiteConversionLocations, convert_core_to_lite_result, convert_ostfp_to_lite_result

for name in conversion.__all__:
    if getattr(conversion, name) is not getattr(ostf_sdk, name):
        raise AssertionError(name)

original = Path(__file__).with_name("rehearsal.ostf").read_bytes()
locations = LiteConversionLocations("rehearsal.ostf", "four-bars.ostfl")
clean = json.loads(original)
del clean["song"]["subtitle"]
del clean["song"]["languages"]
cases = [
    ("strict", original, None),
    ("partial", original, ["subtitle", "languages"]),
    ("insufficient-permission", original, ["subtitle"]),
    ("complete", json.dumps(clean, ensure_ascii=False, separators=(",", ":")).encode("utf-8"), None),
]
results = []
for example, source, omissions in cases:
    result = convert_core_to_lite_result(source, 65536, 16384, 512, locations, omit_song_fields=omissions)
    row = {"example": example, "status": result.status, "report": result.report}
    if result.candidate is not None:
        row["candidate"] = result.candidate.copy_bytes().decode("utf-8")
    results.append(row)

archive = Path(__file__).with_name("rehearsal.ostfp").read_bytes()
limits = OstfpLimits(max_archive_bytes=65536, max_expanded_bytes=65536, max_members=3)
archive_locations = LiteConversionLocations("rehearsal.ostfp", locations.output_uri)
for example, wrapper_id, omissions in (
    ("ostfp-partial", "rehearsal", ["subtitle", "languages"]),
    ("ostfp-rejected", "different-project", ["subtitle"]),
    ("ostfp-wrapper-retained", None, None),
):
    result = convert_ostfp_to_lite_result(archive, limits, wrapper_id, 16384, 512, archive_locations,
                                         omit_song_fields=omissions)
    row = {"example": example, "status": result.status, "report": result.report}
    if result.candidate is not None:
        row["candidate"] = result.candidate.copy_bytes().decode("utf-8")
    results.append(row)
print(json.dumps(results, ensure_ascii=False, indent=2))
