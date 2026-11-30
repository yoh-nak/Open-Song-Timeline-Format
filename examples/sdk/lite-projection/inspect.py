import json
from pathlib import Path

from ostf_sdk import LiteCollapseError, LiteConversionLocations, project_core_to_lite

source = Path(__file__).with_name("rehearsal.ostf").read_bytes()
locations = LiteConversionLocations("rehearsal.ostf", "rehearsal.ostfl.json")
try:
    result = project_core_to_lite(source, 16384, 16384, 512, ["subtitle"], locations)
    report = result.report
except LiteCollapseError as error:
    if error.report is None:
        raise
    report = error.report
print(json.dumps(report, ensure_ascii=False, indent=2))
