"""Stage a committed independent source unit. Never tag, push or publish."""
from pathlib import Path
import argparse
import json
import re
import subprocess
import tempfile

from package_source import ROOT, check_space, committed_sources, sha, write_verified_source_zip

UNITS = {"theory", "multi-rests", "score-layout", "grouped-meter", "instrument-dsp", "singing-dsp", "portable-dsp", "source-separation"}


def check_table(members):
    lines = members["FEATURES.tsv"].decode("utf-8").splitlines()
    if len(lines) < 2 or not lines[0].startswith("Feature\tDistribution\tPublic API or ABI\tOS scope"):
        raise ValueError("Missing feature inventory")
    names = set()
    for line in lines[1:]:
        row = line.split("\t")
        if len(row) != 7 or not all(field.strip() for field in row) or row[0] in names:
            raise ValueError(f"Invalid feature row: {line}")
        if row[1] not in {"Independent source", "Reference example"} or row[-1] not in members:
            raise ValueError(f"Check classification and source path: {line}")
        names.add(row[0])


def stage(unit, version, revision="HEAD", *, output_dir=None):
    if unit not in UNITS or not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+(?:-rc\.[0-9]+)?", version):
        raise ValueError("Expected a known unit and numeric version")
    if revision != "HEAD" and not re.fullmatch("[0-9a-f]{40}", revision):
        raise ValueError("Expected a full commit ID")
    commit = subprocess.check_output(["git", "rev-parse", "--verify", revision + "^{commit}"],
                                     cwd=ROOT, text=True).strip()
    if revision != "HEAD" and commit != revision:
        raise ValueError("Use a commit ID, not a tag object")
    prefix = f"sdk/{unit}/"
    source, modes = committed_sources(commit, prefix)
    members = {k.removeprefix(prefix): v for k, v in source.items()}
    modes = {k.removeprefix(prefix): v for k, v in modes.items()}
    check_table(members)
    if not {"README.md", "LICENSE"} <= members.keys() or {"SOURCE.json", "SHA256SUMS.txt"} & members.keys():
        raise ValueError("Missing notices or reserved member name")
    metadata = dict(unit=unit, version=version, sourceCommit=commit)
    members["SOURCE.json"] = (json.dumps(metadata, indent=2) + "\n").encode()
    members["SHA256SUMS.txt"] = "".join(
        f"{sha(data)}  {name}\n" for name, data in sorted(members.items())
    ).encode()
    modes.update({"SOURCE.json": 0o100644, "SHA256SUMS.txt": 0o100644})
    base = output_dir if output_dir is not None else ROOT / "artifacts" / "release-units"
    free = check_space(base, sum(map(len, members.values())) + 512 * len(members) + 4096)
    base.mkdir(parents=True, exist_ok=True)
    stem = f"{unit}-{version}-{commit[:12]}"
    target = Path(tempfile.mkdtemp(prefix=stem + "-", dir=base))
    archive = target / (stem + ".zip")
    write_verified_source_zip(archive, stem, members, modes, sorted(members))
    record = dict(**metadata, file=archive.name, sha256=sha(archive.read_bytes()),
                  byteLength=archive.stat().st_size, status="staged-unverified",
                  channel="preview" if "-rc." in version else "stable", freeBytesBeforeStage=free)
    (target / "candidate.json").write_text(json.dumps(record, indent=2) + "\n", encoding="utf8")
    print(target)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("unit", choices=sorted(UNITS))
    parser.add_argument("version")
    parser.add_argument("--commit", default="HEAD", help="Reproduce a unit from a full commit ID")
    parser.add_argument("--output-dir", type=Path, help="Stage under an alternate output directory")
    args = parser.parse_args()
    stage(args.unit, args.version, args.commit, output_dir=args.output_dir)
