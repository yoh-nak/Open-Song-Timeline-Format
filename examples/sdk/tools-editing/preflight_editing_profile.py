"""Check saved Editing Profile capabilities without starting a host or Tool."""

from argparse import ArgumentParser
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "sdk/python/src"))
from ostf_sdk import SdkError, negotiate_draft_tool, parse_draft_tool_description


def read_description(path):
    with path.open("rb") as descriptor:
        return parse_draft_tool_description(descriptor.read(65537))


def _evaluate(host, tool, operation, target, features):
    # This profile uses revision 1 even when another revision is common.
    if 1 not in host["revisions"] or 1 not in tool["revisions"]:
        return {"status": "revision-unavailable"}
    if "edit-transaction" not in features:
        return {"status": "host-feature-unavailable"}
    agreement = negotiate_draft_tool(
        host | {"revisions": (1,)}, tool | {"revisions": (1,)}, target, features,
    )
    if agreement is None or operation not in agreement["operations"]:
        return {"status": "operation-unavailable"}
    return {"status": "eligible", "agreement": agreement}


def preflight(host_description, tool_description, *, operation, target, features, runtime_description=None):
    host = read_description(host_description)
    advertised = read_description(tool_description)
    declared = _evaluate(host, advertised, operation, target, features)
    result = {"operation": operation, "target": target, "prelaunch": declared}
    if runtime_description is not None:
        runtime = read_description(runtime_description)
        live = _evaluate(host, runtime, operation, target, features)
        result.update(runtime=live, descriptionChanged=advertised != runtime, agreementChanged=declared != live)
    return result


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("host_description", type=Path)
    parser.add_argument("tool_description", type=Path)
    parser.add_argument("--operation", required=True)
    parser.add_argument("--target", required=True)
    parser.add_argument("--host-feature", action="append", default=[], help="Repeat for each available host feature.")
    parser.add_argument("--runtime-description", type=Path, help="Optionally compare a captured describe reply.")
    args = parser.parse_args()
    try:
        result = preflight(
            args.host_description, args.tool_description, operation=args.operation, target=args.target,
            features=set(args.host_feature), runtime_description=args.runtime_description,
        )
    except (OSError, SdkError) as error:
        parser.exit(1, f"{error}\n")
    print(json.dumps(result))


if __name__ == "__main__":
    main()
