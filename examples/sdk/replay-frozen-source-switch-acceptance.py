# SPDX-License-Identifier: MIT
"""Replay both host families' frozen source switches from the original capture ZIPs."""

from argparse import ArgumentParser
from hashlib import file_digest, sha256
from importlib import import_module
import json
from pathlib import Path, PurePosixPath, PureWindowsPath
from platform import python_version, system
import re
from shutil import copyfileobj, disk_usage
from stat import S_IFREG, S_IFMT
from sysconfig import get_platform
from tempfile import TemporaryDirectory, gettempdir
from zipfile import BadZipFile, ZipFile

from ostf_sdk import SDK_VERSION, SdkError

reaper_timing = import_module("check-frozen-reaper-qualified-live")
reaper_output = import_module("check-frozen-reaper-qualified-endpoint")
transit_output = import_module("check-frozen-transit-qualified-loopback")

PROFILE = Path(__file__).with_name("frozen-source-switch-acceptance.json")
RESULT_LIMIT = 131_072
ROLES = ("review", "reaperTiming", "reaperOutput", "transitOutput")


def unpack(archive, target, expected):
    if archive.stat().st_size != expected["compressedBytes"]:
        raise ValueError(f"{expected['name']}: archive length differs from the pinned capture.")
    with archive.open("rb") as source:
        if file_digest(source, "sha256").hexdigest() != expected["sha256"]:
            raise ValueError(f"{expected['name']}: archive digest differs from the pinned capture.")
        source.seek(0)
        with ZipFile(source) as zipped:
            entries = zipped.infolist()
            if (len(entries) != expected["members"]
                    or sum(entry.file_size for entry in entries) != expected["uncompressedBytes"]):
                raise ValueError(f"{expected['name']}: archive members differ from the pinned capture.")
            names = set()
            for entry in entries:
                name = entry.filename
                member = PurePosixPath(name)
                if (not re.fullmatch(r"[A-Za-z0-9._/ -]+", name) or member.as_posix() != name
                        or member.is_absolute() or any(
                            part == ".." or part.endswith((" ", ".")) or PureWindowsPath(part).is_reserved()
                            for part in member.parts)
                        or name.casefold() in names or entry.is_dir()
                        or S_IFMT(entry.external_attr >> 16) not in (0, S_IFREG)):
                    raise ValueError(f"{expected['name']}: invalid capture archive member.")
                names.add(name.casefold())
                destination = target.joinpath(*member.parts)
                destination.parent.mkdir(parents=True, exist_ok=True)
                with zipped.open(entry) as reader, destination.open("xb") as writer:
                    copyfileobj(reader, writer)


def recorded_device(rehearsal):
    names = {
        transit_output.qualified.case.seek.json_file(rehearsal / phase / "selection.json")["device"]
        for phase in ("fresh", "reopen")
    }
    if len(names) != 1:
        raise ValueError("The Transit rehearsal changed its recorded output device.")
    return next(iter(names))


def measure(role, source, pin, directory):
    if role == "reaperTiming":
        result = reaper_timing.verify(source, pin, directory / "rehearsal", directory / "capture")
    elif role == "reaperOutput":
        result = reaper_output.verify(source, pin, directory / "rehearsal", directory / "endpoint",
                                     process_capture=directory / "process")
    else:
        rehearsal = directory / "rehearsal"
        result = transit_output.verify(source, pin, rehearsal, directory / "capture-44100",
                                       device_label=recorded_device(rehearsal),
                                       separate_48000=directory / "capture-48000")
    return result


def reproduce(role, source, pin, directory):
    result = measure(role, source, pin, directory)
    if result != json.loads(reaper_timing.read(directory, "verified.json", RESULT_LIMIT)):
        raise ValueError(f"{role}: recomputed result differs from the pinned recording report.")
    return result


def verify(paths, *, scratch=None):
    profile_bytes = PROFILE.read_bytes()
    profile = json.loads(profile_bytes)
    if profile["format"] != "OSTF-FrozenSourceSwitchAcceptance-1" or SDK_VERSION != profile["sdkVersion"]:
        raise ValueError(f"This acceptance profile requires SDK {profile['sdkVersion']}; found {SDK_VERSION}.")
    archives = profile["archives"]
    workspace = Path(scratch if scratch is not None else gettempdir())
    required = archives["review"]["uncompressedBytes"] + max(
        archives[role]["uncompressedBytes"] for role in ROLES[1:]
    )
    if disk_usage(workspace).free < required:
        raise ValueError(f"The scratch directory requires at least {required} free bytes for a sequential replay.")
    reports = {}
    with TemporaryDirectory(prefix="ostf-frozen-review-", dir=workspace) as review:
        source = Path(review)
        unpack(paths["review"], source, archives["review"])
        for role in ROLES[1:]:
            with TemporaryDirectory(prefix="ostf-frozen-recording-", dir=workspace) as capture:
                directory = Path(capture)
                unpack(paths[role], directory, archives[role])
                result = reproduce(role, source, profile["suiteSha256"], directory)
                reports[role] = {
                    **profile["scope"][role],
                    "archiveSha256": archives[role]["sha256"],
                    "reportSha256": sha256(reaper_timing.read(directory, "verified.json", RESULT_LIMIT)).hexdigest(),
                    "status": "reproduced",
                    "observation": result,
                }
    return {
        "format": "OSTF-FrozenSourceSwitchReplay-1",
        "profileSha256": sha256(profile_bytes).hexdigest(),
        "reviewArchiveSha256": archives["review"]["sha256"],
        "suiteSha256": profile["suiteSha256"],
        "sdkVersion": SDK_VERSION,
        "capturePlatform": profile["capturedOn"],
        "replayEnvironment": {"system": system(), "pythonPlatform": get_platform(), "python": python_version()},
        "reports": reports,
        "uncaptured": profile["uncaptured"],
    }


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("review", type=Path, help="Reviewed multi-preset two-host acceptance ZIP")
    parser.add_argument("reaper_timing", type=Path, help="REAPER qualified source timing ZIP")
    parser.add_argument("reaper_output", type=Path, help="REAPER qualified WASAPI output ZIP")
    parser.add_argument("transit_output", type=Path, help="Transit qualified process loopback ZIP")
    parser.add_argument("--scratch", type=Path, help="Existing directory for temporary extraction")
    args = parser.parse_args()
    try:
        paths = dict(zip(ROLES, (args.review, args.reaper_timing, args.reaper_output, args.transit_output), strict=True))
        print(json.dumps(verify(paths, scratch=args.scratch), indent=2))
    except (BadZipFile, KeyError, OSError, SdkError, TypeError, ValueError) as error:
        parser.exit(1, f"Frozen source switch replay failed: {error}\n")


if __name__ == "__main__":
    main()
