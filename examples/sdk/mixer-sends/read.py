from pathlib import Path
import sys

from ostf_sdk import OstfpLimits, open_project

path = Path(sys.argv[1] if len(sys.argv) > 1 else "examples/sdk/mixer-sends/two-sends.ostfp")
project = open_project(path.read_bytes(), OstfpLimits(4 * 1024 * 1024, 64, 8 * 1024 * 1024))
routing = getattr(project, "production_routing", None)
if routing is None:
    sys.exit("Choose a project with a Production Session.")

for edge in routing.edges:
    if edge.kind == "send":
        print(edge.id, edge.source_channel_id, "->", edge.target_channel_id, "on" if edge.enabled else "off")
for issue in routing.issues:
    print(issue.path, issue.code, file=sys.stderr)
if routing.issues:
    sys.exit(1)
