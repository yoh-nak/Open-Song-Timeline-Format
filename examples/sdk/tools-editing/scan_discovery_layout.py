"""List descriptor candidates in explicit roots for the draft Tools discovery example."""

from argparse import ArgumentParser
from hashlib import sha256
import json
from pathlib import Path
import re
import stat

from preflight_editing_profile import SdkError, index_description_operations, parse_draft_tool_description


MANIFEST = "ostf-tool.json"
MANIFEST_LIMIT = 65536
PLATFORMS = ("windows", "macos", "linux")
ARCHITECTURES = ("x86_64", "arm64")
STDIO_TRANSPORT = "framed-json-stdio-v1"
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


def read_metadata(path, tool_id, version):
    with path.open("rb") as stream:
        source = stream.read(MANIFEST_LIMIT + 1)
    if len(source) > MANIFEST_LIMIT:
        raise ValueError("descriptor exceeds 64 KiB")
    data = json.loads(source.decode("utf-8"), object_pairs_hook=unique_object, parse_constant=reject_constant)
    if not isinstance(data, dict) or type(data.get("manifestVersion")) is not int or data["manifestVersion"] != 1:
        raise ValueError("expected descriptor version 1")
    if (data.get("toolId"), data.get("version")) != (tool_id, version):
        raise ValueError("descriptor identity differs from its directory")
    return data, source


def executable_parts(path):
    if not isinstance(path, str) or "\\" in path or ":" in path or "\x00" in path:
        raise ValueError("expected a package-relative executable path with / separators")
    parts = path.split("/")
    if any(not part or part.endswith((".", " ")) for part in parts):
        raise ValueError("expected a package-relative executable path with / separators")
    return parts


def inspect_target(data, target, package, local_entry):
    capabilities = parse_draft_tool_description(
        json.dumps(data.get("capabilities"), ensure_ascii=False, allow_nan=False).encode("utf-8")
    )
    index_description_operations(capabilities, "prelaunch")
    settings_schemas = data.get("settingsSchemas", [])
    if not isinstance(settings_schemas, list) or not all(isinstance(schema, str) and schema for schema in settings_schemas):
        raise ValueError("expected a list of nonempty settings schema identifiers")
    entries = data.get("entryPoints")
    if not isinstance(entries, list) or not entries:
        raise ValueError("expected one or more entry points")

    indexed = {}
    for entry in entries:
        if not isinstance(entry, dict):
            raise ValueError("expected an entry point object")
        platform, architecture, transport = (entry.get(field) for field in ("os", "arch", "transport"))
        if (platform not in PLATFORMS or architecture not in ARCHITECTURES
                or not isinstance(transport, str) or not transport):
            raise ValueError("invalid entry point platform, architecture or transport")
        key = platform, architecture, transport
        if key in indexed:
            raise ValueError("duplicate entry point platform, architecture and transport")
        indexed[key] = executable_parts(entry.get("executable"))

    parts = indexed.get(target)
    executable = None
    if parts is not None:
        current = package
        for part in parts[:-1]:
            current /= part
            if not local_entry(current, stat.S_ISDIR):
                raise ValueError("entry point directory is missing or linked")
        current /= parts[-1]
        if not local_entry(current, stat.S_ISREG):
            raise ValueError("entry point executable is missing, linked or not a regular file")
        executable = "/".join(parts)
    return {"capabilities": capabilities, "entryPoint": executable, "settingsSchemas": settings_schemas}


def is_link(entry):
    return stat.S_ISLNK(entry.st_mode) or bool(
        getattr(entry, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT
    )


def scan_roots(roots, *, target=None):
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
                    data, source = read_metadata(descriptor, tool.name, version.name)
                    inspected = {}
                    if target is not None:
                        inspected = inspect_target(data, target, version, local_entry)
                        inspected["descriptorSha256"] = sha256(source).hexdigest()
                except (OSError, ValueError, RecursionError, SdkError) as error:
                    report(descriptor, "invalid-descriptor", error)
                    continue
                candidates.append({"toolId": tool.name, "version": version.name,
                                   "rootRank": rank, "descriptor": str(descriptor), **inspected})
    return {"candidates": candidates, "diagnostics": diagnostics}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("roots", nargs="+", type=Path, help="Absolute search roots in priority order")
    parser.add_argument("--platform", choices=PLATFORMS, help="Inspect the entry point for this OS")
    parser.add_argument("--arch", choices=ARCHITECTURES, help="Inspect the entry point for this architecture")
    args = parser.parse_args()
    if bool(args.platform) != bool(args.arch):
        parser.error("--platform and --arch must be supplied together")
    target = (args.platform, args.arch, STDIO_TRANSPORT) if args.platform else None
    try:
        print(json.dumps(scan_roots(args.roots, target=target), indent=2))
    except ValueError as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
