"""Inspect an OSTFP, write its original bytes, and optionally project its Score."""

from dataclasses import asdict
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "sdk" / "python" / "src"))
from ostf_sdk import (
    OstfpLimits, SdkError, inspect_ostfp, validate_core_song_references,
)
from ostf_sdk.conversion import project_ostfp_to_score


def main() -> int:
    if len(sys.argv) not in (3, 4):
        print("Usage: python examples/sdk/inspect_ostfp.py INPUT.ostfp COPY.ostfp [SCORE.ostf]", file=sys.stderr)
        return 2
    try:
        limits = OstfpLimits(32 * 1024 * 1024, 512, 64 * 1024 * 1024)
        package = inspect_ostfp(Path(sys.argv[1]).read_bytes(), limits)
        score_bytes = package.score.original.copy_bytes()
        validation = validate_core_song_references(score_bytes, len(score_bytes))
        with Path(sys.argv[2]).open("xb") as output:
            output.write(package.original.copy_bytes())
        projection = project_ostfp_to_score(package) if len(sys.argv) == 4 else None
        if projection is not None:
            with Path(sys.argv[3]).open("xb") as output:
                output.write(projection.output.copy_bytes())
    except (OSError, SdkError) as error:
        print(error.diagnostic if isinstance(error, SdkError) else error, file=sys.stderr)
        return 1

    print(json.dumps({
        "scope": package.scope,
        "validation": validation.scope,
        "title": package.score.title,
        "paths": package.member_paths,
        "requiredOpaque": package.required_opaque_document_paths,
        "dspGraphIds": package.dsp_graph_ids,
        "storedRenderers": asdict(package.stored_renderers) if package.stored_renderers is not None else None,
        "playback": asdict(package.playback) if package.playback is not None else None,
        "productionRouting": asdict(package.production_routing) if package.production_routing is not None else None,
        "portableDeviceDependencies": [asdict(device) for device in package.portable_device_dependencies],
        "resourceUses": [asdict(use) for use in package.resource_uses],
        "unboundResources": [asdict(resource) for resource in package.unbound_resources],
        "unresolvedExternalAssets": package.unresolved_external_asset_ids,
        "omittedFromScore": projection.omitted_member_paths if projection else None,
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
