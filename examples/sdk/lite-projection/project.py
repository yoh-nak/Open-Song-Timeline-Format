import json
from pathlib import Path

from ostf_sdk import LiteConversionLocations, OstfpLimits, project_ostfp_to_lite

source = Path(__file__).with_name("rehearsal.ostfp").read_bytes()
limits = OstfpLimits(max_archive_bytes=65536, max_expanded_bytes=65536, max_members=3)
result = project_ostfp_to_lite(source, limits, "rehearsal", 16384, 512, ["subtitle", "languages"],
                               LiteConversionLocations("rehearsal.ostfp", "four-bars.ostfl.json"))
print(json.dumps({"liteJson": result.output.copy_bytes().decode("utf-8"), "report": result.report},
                 ensure_ascii=False, indent=2))
