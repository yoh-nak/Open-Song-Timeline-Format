"""Print a native report containing a fresh measurement alongside fixed example 09's authored expectations."""

import json
import platform
import sysconfig
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(root / "sdk/python/src"))
from ostf_sdk import OstfpLimits, inspect_ostfp, record_packaged_equality_observation

source = (root / "reference/ostf-5.4.0/examples/09-reproducibility.ostfp").read_bytes()
project = inspect_ostfp(source, OstfpLimits(max_archive_bytes=100000, max_expanded_bytes=100000, max_members=25))
actor = dict(observationId="measured.bytes", environmentId="local.comparison", observer="OSTF example 09 comparison",
             operatingSystem=platform.system(),
             architecture=platform.machine() or sysconfig.get_platform().removeprefix("win-"))
result = record_packaged_equality_observation(project, "different-stored-bytes", actor, 61)
report = json.loads(project.read_member(result["path"]).copy_bytes())
report["environments"].append(result["environment"])
report["observations"].append(result["observation"])
print(json.dumps(report, indent=2))
