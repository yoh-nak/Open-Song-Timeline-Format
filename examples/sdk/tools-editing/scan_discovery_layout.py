"""List descriptor candidates in explicit roots for the draft Tools discovery example."""

from argparse import ArgumentParser
import json
from pathlib import Path
import re
import stat


MANIFEST = "ostf-tool.json"
MANIFEST_LIMIT = 65536
LABEL = r"[a-z0-9](?:[a-z0-9-]*[a-z0-9])?"
TOOL_ID = re.compile(rf"{LABEL}(?:\.{LABEL}){{2,}}", re.ASCII)
NUMBER = r"(?:0|[1-9][0-9]*)"
PRE = rf"(?:{NUMBER}|[0-9]*[A-Za-z-][0-9A-Za-z-]*)"
BUILD = r"[0-9A-Za-z-]+"
VERSION = re.compile(rf"{NUMBER}\.{NUMBER}\.{NUMBER}(?:-{PRE}(?:\.{PRE})*)?(?:\+{BUILD}(?:\.{BUILD})*)?", re.ASCII)


def unique_object(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("duplicate JSON key")
    return result


def reject_constant(value):
    raise ValueError(f"invalid JSON value {value}")


def validate_metadata(path, tool_id, version):
    with path.open("rb") as stream:
        source = stream.read(MANIFEST_LIMIT + 1)
    if len(source) > MANIFEST_LIMIT:
        raise ValueError("descriptor exceeds 64 KiB")
    data = json.loads(source.decode("utf-8"), object_pairs_hook=unique_object, parse_constant=reject_constant)
    if not isinstance(data, dict) or type(data.get("manifestVersion")) is not int or data["manifestVersion"] != 1:
        raise ValueError("expected descriptor version 1")
    if (data.get("toolId"), data.get("version")) != (tool_id, version):
        raise ValueError("descriptor identity differs from its directory")


def is_link(entry):
    return stat.S_ISLNK(entry.st_mode) or bool(
        getattr(entry, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT
    )


def scan_roots(roots):
    candidates = []
    diagnostics = []
    seen = set()

    def report(path, reason, error=None):
        diagnostics.append({"path": str(path), "reason": reason, **({"detail": str(error)} if error else {})})

    def children(path):
        try:
            return sorted(path.iterdir(), key=lambda child: child.name)
        except OSError as error:
            report(path, "unreadable-directory", error)
            return []

    def local_entry(path, expected_type):
        try:
            entry = path.lstat()
        except FileNotFoundError:
            return False
        except OSError as error:
            report(path, "unreadable-entry", error)
            return False
        if is_link(entry):
            report(path, "linked-entry")
            return False
        return expected_type(entry.st_mode)

    for rank, root in enumerate(roots):
        root = Path(root)
        if not root.is_absolute():
            raise ValueError(f"expected an absolute search root: {root}")
        try:
            resolved = root.resolve(strict=True)
        except FileNotFoundError:
            continue
        except (OSError, RuntimeError) as error:
            report(root, "unreadable-root", error)
            continue
        if resolved in seen:
            continue
        seen.add(resolved)
        for tool in children(resolved):
            if not TOOL_ID.fullmatch(tool.name) or not local_entry(tool, stat.S_ISDIR):
                continue
            for version in children(tool):
                if not VERSION.fullmatch(version.name) or not local_entry(version, stat.S_ISDIR):
                    continue
                descriptor = next((child for child in children(version) if child.name == MANIFEST), None)
                if descriptor is None or not local_entry(descriptor, stat.S_ISREG):
                    continue
                try:
                    validate_metadata(descriptor, tool.name, version.name)
                except (OSError, ValueError, RecursionError) as error:
                    report(descriptor, "invalid-descriptor", error)
                    continue
                candidates.append({"toolId": tool.name, "version": version.name,
                                   "rootRank": rank, "descriptor": str(descriptor)})
    return {"candidates": candidates, "diagnostics": diagnostics}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("roots", nargs="+", type=Path, help="Absolute search roots in priority order")
    args = parser.parse_args()
    try:
        print(json.dumps(scan_roots(args.roots), indent=2))
    except ValueError as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
