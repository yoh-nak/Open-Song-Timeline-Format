"""Read-only package-relative association experiment for draft Tool references."""

from argparse import ArgumentParser
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "sdk/python/src"))
from ostf_sdk import OstfpInspection, OstfpLimits, SdkError, open_project

from check_reference_binding import validated_instances
from scan_discovery_layout import reject_constant, unique_object


FIXTURE_FAMILY = "org.example.tool-reference"
LIMITS = OstfpLimits(1_000_000, 64, 1_000_000)


def inspect_package_reference(source):
    """Require a declared opaque fixture member associated with the package ID."""
    project = open_project(source, LIMITS)
    if not isinstance(project, OstfpInspection):
        raise ValueError("expected an OSTFP project")
    manifest = json.loads(project.read_member("manifest.json").copy_bytes())
    documents = [row for row in manifest["documents"] if row["family"] == FIXTURE_FAMILY]
    if not documents:
        return {"status": "reference-absent"}
    if len(documents) != 1:
        raise ValueError("expected a single fixture reference document")
    declaration = documents[0]
    path = declaration["path"]
    if (declaration["role"] != "metadata" or declaration["required"] is not False or declaration["version"] != "1"
            or path not in project.opaque_document_paths):
        raise ValueError("expected optional opaque fixture metadata")

    raw = project.read_member(path).copy_bytes()
    document = json.loads(raw.decode("utf-8"), object_pairs_hook=unique_object, parse_constant=reject_constant)
    if not isinstance(document, dict) or type(document.get("companionVersion")) is not int or document["companionVersion"] != 1:
        raise ValueError("expected fixture companion version 1")
    if "scoreSha256" in document:
        raise ValueError("expected only the OSTFP project binding")
    project_id = document.get("projectId")
    if not isinstance(project_id, str) or not project_id:
        raise ValueError("expected a package projectId")
    if project_id != manifest["projectId"]:
        return {"status": "project-mismatch", "path": path}
    return {"status": "matched", "path": path, "instances": validated_instances(document.get("instances"))}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    args = parser.parse_args()
    try:
        result = inspect_package_reference(args.project.read_bytes())
    except (OSError, ValueError, RecursionError, SdkError) as error:
        parser.exit(1, f"{error}\n")
    if result["status"] == "matched":
        result["instanceIds"] = [row["instanceId"] for row in result.pop("instances")]
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
