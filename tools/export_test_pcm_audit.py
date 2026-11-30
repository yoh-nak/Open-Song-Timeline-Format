"""Emit the installed Python SDK's record for the shared CLI test project."""
import json
from pathlib import Path
import sys


def main():
    site, profile, claim, index, project_file, member, external_id, external_file = sys.argv[1:]
    if site:
        sys.path.insert(0, site)
    from ostf_sdk import (OstfpLimits, PcmComparisonUnavailableError, inspect_ostfp,
                          recompute_packaged_observation)

    limit = 65536
    project = inspect_ostfp(Path(project_file).read_bytes(), OstfpLimits(
        max_archive_bytes=limit, max_expanded_bytes=limit, max_members=64))
    try:
        recompute_packaged_observation(
            Path(profile).read_bytes(), limit, claim, int(index), project, member, limit,
            limit, limit, 2, external_resources={external_id: Path(external_file).read_bytes()},
        )
    except PcmComparisonUnavailableError as error:
        assert error.mismatch == {"field": "audioChannels", "subject": 2, "reference": 1}
        print(json.dumps(error.to_audit_record()))
        return
    raise AssertionError("Stereo versus mono must not produce a numeric comparison.")


if __name__ == "__main__":
    main()
