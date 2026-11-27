"""Replay the Node adoption example from its existing SQLite checkpoint."""

import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "sdk" / "python" / "src"))
from ostf_sdk import (
    DraftGenerationArtifacts, OstfpLimits, SqliteEfficientCheckpointStorage,
    adopt_draft_generation_candidate, read_draft_adoption,
)


def main(directory: Path) -> None:
    database = directory / "adoption.sqlite"
    if not database.is_file():
        raise FileNotFoundError(database)
    maximum = 131072
    limits = OstfpLimits(max_archive_bytes=65536, max_expanded_bytes=65536, max_members=16)
    base = DraftGenerationArtifacts((directory / "base.ostfp").read_bytes(), (directory / "base-context.json").read_bytes())
    candidate = DraftGenerationArtifacts((directory / "candidate.ostfp").read_bytes(),
                                         (directory / "candidate-context.json").read_bytes())
    store = SqliteEfficientCheckpointStorage(database, maximum)
    try:
        receipt = adopt_draft_generation_candidate(store, "example", maximum, "choose-candidate", base, candidate, limits,
                                                  (directory / "request.json").read_bytes(),
                                                  (directory / "outcome.json").read_bytes(), 4096)
        current = read_draft_adoption(store, "example", maximum)
        if receipt["state"] != "adopted" or not receipt["replayed"] or current is None or current.project.copy_bytes() != candidate.project:
            raise RuntimeError("The stored adoption and candidate did not match the example artifacts.")
        print(json.dumps(receipt, indent=2))
    finally:
        store.close()


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python examples/sdk/draft_adoption_replay.py DIRECTORY")
    main(Path(sys.argv[1]))
