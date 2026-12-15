#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Stage detached replay of both strict frozen-source host observations."""

from argparse import ArgumentParser
from hashlib import sha256
from importlib import import_module
from io import BytesIO
import json
from pathlib import Path, PurePosixPath, PureWindowsPath
import re
import sys
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, BadZipFile, ZipFile, ZipInfo

from package_source import ARCHIVE_TIME, ROOT, write_verified_source_zip
from package_frozen_acceptance import json_bytes, relocate_project

SDK = ROOT / "examples/sdk"
sys.path.insert(0, str(SDK))
replay = import_module("replay-frozen-source-switch-acceptance")

STEM = "OSTF-Frozen-Source-Switch-Acceptance"
CAPTURES = ("reaperTiming", "reaperOutput", "transitOutput")
MEDIA = {"lead.wav", "peer.wav"}
REVIEW_MEDIA = {"media-1.wav", "media-2.wav"}
PATH_TEXT = re.compile(
    rb"(?i)(?<![a-z0-9])[a-z]:[/\\]|(?<![a-z0-9:/])/(?:Users|home|tmp|Volumes|mnt|private)/"
    rb"|file:/+|(?<!\\)\\\\[^\s\\]+\\"
)
TEXT_EXTENSIONS = {".json", ".rpp", ".transit", ".txt", ".b64", ".tsv", ".ostf"}


def assert_no_local_path(name, payload):
    suffix = Path(name).suffix
    if suffix in TEXT_EXTENSIONS and PATH_TEXT.search(payload):
        raise ValueError(f"A local path remains in the staged archive member {name}.")
    if suffix == ".ostfp":
        with ZipFile(BytesIO(payload)) as package:
            for member in package.infolist():
                if Path(member.filename).suffix in TEXT_EXTENSIONS:
                    assert_no_local_path(f"{name}/{member.filename}", package.read(member))


def assert_transit_media(root):
    for path in root.rglob("*.transit"):
        for source in json.loads(path.read_bytes())["sources"]:
            name = source["path"]
            relative = PurePosixPath(name)
            if (relative.as_posix() != name or relative.is_absolute() or PureWindowsPath(name).drive
                    or ".." in relative.parts or not (path.parent / relative).is_file()):
                raise ValueError(f"Transit project {path.name} lacks a relative media file.")


def capture_zip(root):
    assert_transit_media(root)
    output = BytesIO()
    size = 0
    with ZipFile(output, "w", ZIP_DEFLATED, compresslevel=9) as archive:
        for path in sorted(root.rglob("*")):
            if not path.is_file():
                continue
            name = path.relative_to(root).as_posix()
            data = path.read_bytes()
            assert_no_local_path(name, data)
            info = ZipInfo(name, ARCHIVE_TIME)
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            archive.writestr(info, data, compress_type=ZIP_DEFLATED, compresslevel=9)
            size += len(data)
        count = len(archive.infolist())
    payload = output.getvalue()
    return payload, {"sha256": sha256(payload).hexdigest(), "compressedBytes": len(payload),
                     "uncompressedBytes": size, "members": count}


def replay_scripts():
    # The replay invokes the same local validators that verified the staged evidence.
    runtime_sources = (SDK, ROOT / "sdk/portable-dsp/examples/c-api")
    paths = set()
    for module in sys.modules.copy().values():
        file = getattr(module, "__file__", None)
        if file and Path(file).suffix == ".py" and any(Path(file).is_relative_to(root) for root in runtime_sources):
            paths.add(Path(file))
    return {path.relative_to(ROOT).as_posix(): path.read_bytes() for path in paths}


def assert_equivalent(original, relocated, old_pin, new_pin):
    # The capture results carry a suite identity at the result root or in its host report.
    selector = "host" if "host" in original else None
    if selector:
        source, target = original[selector], relocated[selector]
    else:
        source, target = original, relocated
    if source["suiteSha256"] != old_pin or target["suiteSha256"] != new_pin:
        raise ValueError("The replay results did not report the expected source and relocated suites.")
    rebased = {**source, "suiteSha256": new_pin}
    if selector:
        rebased = {**original, selector: rebased}
    if rebased != relocated:
        raise ValueError("Relative-path relocation changed the measured acceptance result.")


def stage_review(root, old_pin, changes):
    source = replay.reaper_timing.mixed.off
    reference = source.verify(root, old_pin)
    for phase in ("first", "reopen"):
        project = f"reaper/{phase}.rpp"
        relocate_project(root, project, changes, REVIEW_MEDIA)
    # The review ZIP's RPPs sit one level below the original interchangeable WAVs.
    for wav in sorted(REVIEW_MEDIA):
        (root / "reaper" / wav).write_bytes((root / wav).read_bytes())
    media_dir = root / "transit" / "Audio Files"
    media_dir.mkdir()
    tracks = json.loads((root / "plan.json").read_bytes())["tracks"]
    for index, track in enumerate(tracks, 1):
        track_id = track["trackId"]
        if not re.fullmatch(r"[A-Za-z0-9_-]+", track_id):
            raise ValueError("The reviewed Transit track ID does not map to a portable media file.")
        (media_dir / f"{track_id}.wav").write_bytes((root / f"media-{index}.wav").read_bytes())
    manifest_path = root / "suite.json"
    manifest = json.loads(manifest_path.read_bytes())
    for project, value in changes.items():
        if manifest["files"][project] != value["originalSha256"]:
            raise ValueError("A relocated review project did not match its reviewed identity.")
        manifest["files"][project] = value["relocatedSha256"]
    payload = json_bytes(manifest)
    manifest_path.write_bytes(payload)
    pin = sha256(payload).hexdigest()
    located = source.verify(root, pin)
    assert_equivalent(reference, located, old_pin, pin)
    (root / "comparison.json").write_bytes(json_bytes(located))
    return pin


def package(archives, output, scratch):
    if output.exists() or not output.parent.is_dir():
        raise ValueError("Choose a new output archive in an existing directory.")
    profile_bytes = replay.PROFILE.read_bytes()
    profile = json.loads(profile_bytes)
    if (profile["format"] != "OSTF-FrozenSourceSwitchAcceptance-1"
            or profile["sdkVersion"] != replay.SDK_VERSION):
        raise ValueError("The original capture profile requires its recorded support version.")
    old_pin = profile["suiteSha256"]
    records = {role: {} for role in replay.ROLES}
    revised = {}
    members = {}

    def add_archive(role, root):
        payload, metadata = capture_zip(root)
        name = profile["archives"][role]["name"]
        members[f"captures/{name}"] = payload
        revised[role] = {"name": name, **metadata}

    with (TemporaryDirectory(dir=scratch, prefix="ostf-mixed-review-") as original_path,
          TemporaryDirectory(dir=scratch, prefix="ostf-mixed-relative-") as portable_path):
        original, portable = map(Path, (original_path, portable_path))
        for folder in (original, portable):
            replay.unpack(archives["review"], folder, profile["archives"]["review"])
        pin = stage_review(portable, old_pin, records["review"])
        add_archive("review", portable)
        for role in CAPTURES:
            with TemporaryDirectory(dir=scratch, prefix="ostf-mixed-capture-") as stage:
                root = Path(stage)
                replay.unpack(archives[role], root, profile["archives"][role])
                before = replay.reproduce(role, original, old_pin, root)
                for path in sorted(root.rglob("*.rpp")):
                    name = path.relative_to(root).as_posix()
                    relocate_project(root, name, records[role], MEDIA)
                    for wav in MEDIA:
                        if not path.with_name(wav).is_file():
                            raise ValueError(f"A relative RPP media file is missing beside {name}.")
                after = replay.measure(role, portable, pin, root)
                assert_equivalent(before, after, old_pin, pin)
                (root / "verified.json").write_bytes(json_bytes(after))
                add_archive(role, root)

    members.update(replay_scripts())
    profile_name = replay.PROFILE.relative_to(ROOT).as_posix()
    members[profile_name] = json_bytes({**profile, "suiteSha256": pin, "archives": revised})
    members["capture-relocation.json"] = json_bytes({
        "format": "OSTF-FrozenSourceSwitchRelocation-1",
        "sourceProfileSha256": sha256(profile_bytes).hexdigest(),
        "sourceSuiteSha256": old_pin, "relocatedSuiteSha256": pin,
        "originalArchives": profile["archives"], "projects": records,
    })
    for name in ("LICENSE", "LICENSE-CODE"):
        members[name] = (ROOT / name).read_bytes()
    args = " ".join(f"captures/{revised[role]['name']}" for role in replay.ROLES)
    members["README.md"] = f"""# Frozen source switch acceptance

Use a Python environment with the published OSTF SDK 1.0.0 installed. From this extracted directory run:

```sh
python -B examples/sdk/replay-frozen-source-switch-acceptance.py {args}
```

The replay recomputes the REAPER timing, REAPER digital output, and Transit process-loopback reports.
The archive contains the original measured audio with relative REAPER media references.
The capture-relocation record maps the source project hashes and suite identity to this portable copy.
These measurements describe the captured Windows host and callback paths. Replay runs offline.
""".encode("utf-8")
    members["SHA256SUMS.txt"] = "".join(
        f"{sha256(data).hexdigest()}  {name}\n" for name, data in sorted(members.items())
    ).encode("ascii")
    write_verified_source_zip(output, STEM, members, dict.fromkeys(members, 0o100644), sorted(members))
    return {"format": "OSTF-FrozenSourceSwitchRelocation-1", "suiteSha256": pin,
            "relocatedProjects": sum(len(projects) for projects in records.values()),
            "members": len(members), "archiveSha256": sha256(output.read_bytes()).hexdigest()}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("review", type=Path)
    parser.add_argument("reaper_timing", type=Path)
    parser.add_argument("reaper_output", type=Path)
    parser.add_argument("transit_output", type=Path)
    parser.add_argument("--scratch", type=Path, help="An existing directory for temporary extraction")
    args = parser.parse_args()
    try:
        archives = dict(zip(replay.ROLES, (args.review, args.reaper_timing, args.reaper_output, args.transit_output),
                            strict=True))
        print(json.dumps(package(archives, args.output, args.scratch), indent=2))
    except (BadZipFile, KeyError, OSError, TypeError, ValueError, replay.SdkError) as error:
        parser.exit(1, f"Could not package frozen source switch acceptance: {error}\n")


if __name__ == "__main__":
    main()
