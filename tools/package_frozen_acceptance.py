#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Stage the two-host frozen-track acceptance checks for detached offline replay."""

from argparse import ArgumentParser
from hashlib import sha256
from io import BytesIO
import json
import os
from pathlib import Path, PurePosixPath, PureWindowsPath
import re
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from package_source import ROOT, write_verified_source_zip

STEM = "OSTF-Frozen-Acceptance"
REPLAY = "examples/sdk/replay-frozen-acceptance.py"
SCRIPTS = (
    REPLAY,
    "examples/sdk/check-frozen-routed-live.py",
    "examples/sdk/check-frozen-restore-routes.py",
    "examples/sdk/check-frozen-track-replay.py",
    "examples/sdk/check-instrument-preset-map-audio.py",
    "examples/sdk/check-instrument-preset-map-fallback.py",
    "examples/sdk/check-midi-patch-map.py",
    "examples/sdk/open-frozen-tracks.py",
    "examples/sdk/ostfp_handoff_preview.py",
    "examples/sdk/preset_map_inputs.py",
    "examples/sdk/musicxml-playback/check_notation_daw_playback.py",
)
LIVE_FILES = ("host.json", *(f"{case}/{name}" for case in ("restore", "fresh", "withheld")
                             for name in ("callback.json", "callback.f32le")))
CAPTURE_LIMIT = 3 * 10240 * 8
SEEK_PHASES = ("seek-stale", "seek-current")
SEEK_SCRIPTS = (
    "examples/sdk/check-frozen-daw-mixer-live.py",
    "examples/sdk/frozen_restore_boundary.py",
    "examples/sdk/frozen-restore-boundary.mjs",
    "examples/sdk/replay-frozen-boundary.mjs",
    "examples/sdk/frozen-track-live/reaper-capture.lua",
    "examples/sdk/frozen-track-live/reaper-restore-gate.jsfx",
    "examples/sdk/frozen-track-live/reaper-master-tap.jsfx",
)
ACTIVE_SWITCH_SCRIPTS = (
    "examples/sdk/check-frozen-transit-active-switch.py",
    "examples/sdk/check-frozen-transit-native-selection.py",
    "examples/sdk/check-frozen-transit-seek.py",
)
REAPER_SWITCH_CHECK = "examples/sdk/check-frozen-reaper-clap-switch.py"
REAPER_SWITCH_CAPTURE = "examples/sdk/frozen-track-live/reaper-source-selector.lua"
REAPER_SWITCH_PROJECTS = tuple(f"reaper-switch/{size}/{stage}.rpp"
                               for size in ("128", "1024") for stage in ("before", "after"))
REAPER_VST3_PROJECTS = tuple(f"reaper-vst3-switch/{size}/{stage}.rpp"
                            for size in ("128", "1024") for stage in ("before", "after", "restored/restored"))


def json_bytes(value):
    return (json.dumps(value, indent=2) + "\n").encode("utf-8")


def read_limited(path, limit):
    with path.open("rb") as stream:
        data = stream.read(limit + 1)
    if len(data) > limit:
        raise ValueError(f"Capture exceeds its size limit: {path.name}")
    return data


def stage_seek_capture(capture, report_sha256, staged, env, suite_sha256):
    report_bytes = read_limited(capture / "verified.json", 32_768)
    if sha256(report_bytes).hexdigest() != report_sha256:
        raise ValueError("The seek report differs from its reviewed SHA-256.")
    replay = subprocess.run(
        [sys.executable, "-B", str(ROOT / SEEK_SCRIPTS[0]), str(staged / "evidence"), str(capture),
         "--suite-sha256", suite_sha256, "--seek"],
        env=env, check=True, timeout=30, stdout=subprocess.PIPE,
    )
    if json.loads(replay.stdout) != json.loads(report_bytes):
        raise ValueError("The original seek capture differs from its reviewed report.")
    target = staged / "daw-seek"
    target.mkdir()
    (target / "original-result.json").write_bytes(report_bytes)
    names = ("lead.wav", "peer.wav", *(f"{phase}{suffix}" for phase in SEEK_PHASES
              for suffix in (".rpp", "-completed.rpp", ".f32le", "-capture.tsv", "-seek.tsv",
                             "-switch.tsv", "-before.b64", "-after.b64")))
    for name in names:
        (target / name).write_bytes(read_limited(capture / name, CAPTURE_LIMIT))


def verified_switch_report(capture, report_sha256, staged, env, suite_sha256, script, label, arguments=()):
    report = read_limited(capture / "verified.json", 32_768)
    if sha256(report).hexdigest() != report_sha256:
        raise ValueError(f"The {label} switch report differs from its reviewed SHA-256.")
    replay = subprocess.run(
        [sys.executable, "-B", str(ROOT / script), str(staged / "evidence"),
         str(capture), "--suite-sha256", suite_sha256, *arguments],
        env=env, check=True, timeout=30, stdout=subprocess.PIPE,
    )
    if json.loads(replay.stdout) != json.loads(report):
        raise ValueError(f"The {label} switch differs from its reviewed report.")
    return report


def stage_switch_taps(capture, target, prefixes=("mix", "source-select")):
    for prefix in prefixes:
        playing = []
        for path in sorted(capture.glob(f"{prefix}-*.json")):
            if not re.fullmatch(r"(mix|source-select)-[0-9]+\.json", path.name):
                continue
            content = read_limited(path, 2_000_000)
            points = json.loads(content).get("playingTimeline", {}).get("blocks", [])
            if points and points[0][1] == 0:
                playing.append((path, content))
        (path, content), = playing
        (target / path.name).write_bytes(content)
        pcm = path.with_suffix(".f32")
        (target / pcm.name).write_bytes(read_limited(pcm, 524_288 * 8))


def stage_transit_switch_capture(capture, report_sha256, staged, env, suite_sha256):
    report = verified_switch_report(capture, report_sha256, staged, env, suite_sha256,
                                    ACTIVE_SWITCH_SCRIPTS[0], "Transit")
    target = staged / "transit-switch"
    target.mkdir()
    (target / "original-result.json").write_bytes(report)
    (target / "Audio Files").mkdir()
    for name in ("lead.wav", "peer.wav"):
        (target / "Audio Files" / name).write_bytes(read_limited(capture / "Audio Files" / name, 128_000))
    for phase in ("switch", "retained", "reopened"):
        for stage in ("readback", "saved"):
            name = f"{phase}-{stage}.transit"
            (target / name).write_bytes(read_limited(capture / name, 131_072))
        (target / phase).mkdir()
        name = f"{phase}/selection.json"
        (target / name).write_bytes(read_limited(capture / name, 32_768))
        stage_switch_taps(capture / phase, target / phase)


def stage_reaper_switch_capture(capture, report_sha256, staged, env, suite_sha256, selector_format="clap"):
    vst3 = selector_format == "vst3"
    report = verified_switch_report(capture, report_sha256, staged, env, suite_sha256, REAPER_SWITCH_CHECK,
                                    "REAPER", ("--selector-format", selector_format))
    target = staged / ("reaper-vst3-switch" if vst3 else "reaper-switch")
    target.mkdir()
    (target / "original-result.json").write_bytes(report)
    for size in ("128", "1024"):
        (target / size).mkdir()
        for name, limit in (("before.rpp", 262_144), ("after.rpp", 262_144), ("lead.wav", 128_000),
                            ("audio.tsv", 1024), ("selection.tsv", 1024)):
            (target / size / name).write_bytes(read_limited(capture / size / name, limit))
        state = (target / size / "selection.tsv").read_bytes().strip().split(b"\t")[-1]
        (target / size / "native-state.b64").write_bytes(state)
        stage_switch_taps(capture / size, target / size, ("mix",) if vst3 else ("mix", "source-select"))
        if vst3:
            loaded, module = read_limited(capture / size / "scanner.tsv", 4096).decode().strip().split("\t")
            (target / size / "scanner.tsv").write_bytes(f"{loaded}\t{PureWindowsPath(module).name}\n".encode())
            restored = target / size / "restored"
            restored.mkdir()
            for name, limit in (("restored.rpp", 262_144), ("lead.wav", 128_000),
                                ("audio.tsv", 1024), ("restored.tsv", 1024)):
                (restored / name).write_bytes(read_limited(capture / size / "restored" / name, limit))
            stage_switch_taps(capture / size / "restored", restored, ("mix",))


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


def relocate_project(staged, name, members, allowed_media):
    path = staged / name
    original = path.read_bytes()
    text = original.decode("utf-8")
    media_paths = 0
    render_paths = 0

    def media_ref(match):
        nonlocal media_paths
        filename = PureWindowsPath(match[2])
        if filename.name not in allowed_media or ".." in filename.parts:
            raise ValueError(f"Unexpected media reference in {name}.")
        media_paths += match[2] != filename.name
        return f'{match[1]}"{filename.name}"'

    def render_ref(match):
        nonlocal render_paths
        render_paths += 1
        return match[1] + '""'

    text = re.sub(r'(?m)^([ \t]+FILE )"([^"\r\n]+)"(?=\r?$)', media_ref, text)
    text = re.sub(r'(?m)^([ \t]+RENDER_FILE )"([^"\r\n]+)"(?=\r?$)', render_ref, text)
    if re.search(r'(?im)^[ \t]*[A-Z0-9_]+[ \t]+"(?:[A-Z]:[/\\]|[/\\])', text):
        raise ValueError(f"Found a machine-specific path in {name}.")
    relative = text.encode("utf-8")
    members[name] = {"originalSha256": sha256(original).hexdigest(), "relocatedSha256": sha256(relative).hexdigest(),
                     "mediaPathsChanged": media_paths, "renderPathsCleared": render_paths}
    path.write_bytes(relative)
    return members[name]["relocatedSha256"]


def relocate_capture(staged, original_suite_sha256, seek_pin, transit_switch_pin=None, reaper_switch_pin=None,
                     reaper_vst3_pin=None):
    records = {}
    suite = staged / "evidence/suite.json"
    manifest = json.loads(suite.read_bytes())
    for phase in ("first", "reopen"):
        name = f"evidence/refused/{phase}.project"
        portable_digest = relocate_project(staged, name, records, {"media-1.wav", "media-2.wav"})
        run = manifest["cases"]["refused"]["runs"][phase]
        if run["projectSha256"] != records[name]["originalSha256"]:
            raise ValueError("The original routed project differs from the reviewed capture.")
        run["projectSha256"] = portable_digest
    encoded = json_bytes(manifest)
    suite.write_bytes(encoded)
    if seek_pin is not None:
        for phase in SEEK_PHASES:
            for suffix in (".rpp", "-completed.rpp"):
                relocate_project(staged, f"daw-seek/{phase}{suffix}", records, {"lead.wav", "peer.wav"})
    if reaper_switch_pin is not None:
        for name in REAPER_SWITCH_PROJECTS:
            relocate_project(staged, name, records, {"lead.wav"})
    if reaper_vst3_pin is not None:
        for name in REAPER_VST3_PROJECTS:
            relocate_project(staged, name, records, {"lead.wav"})
    relocated = sha256(encoded).hexdigest()
    report = {"format": "OSTF-FrozenCaptureRelocation-1", "sourceSuiteSha256": original_suite_sha256,
              "suiteSha256": relocated, "files": records}
    if seek_pin is not None:
        report["originalSeekReportSha256"] = seek_pin
    if transit_switch_pin is not None:
        report["originalTransitSwitchReportSha256"] = transit_switch_pin
    if reaper_switch_pin is not None:
        report["originalReaperSwitchReportSha256"] = reaper_switch_pin
    if reaper_vst3_pin is not None:
        report["originalReaperVst3ReportSha256"] = reaper_vst3_pin
    (staged / "capture-relocation.json").write_bytes(json_bytes(report))
    return relocated


def package(capture, suite_sha256, wheel, receipt, output, *, daw_seek=None, transit_switch=None, reaper_switch=None,
            reaper_vst3_switch=None):
    receipt_bytes = receipt.read_bytes()
    release = json.loads(receipt_bytes)
    wheel_bytes = wheel.read_bytes()
    entry = release["assets"][wheel.name]
    if (wheel.suffix != ".whl" or entry["byteLength"] != len(wheel_bytes)
            or entry["sha256"] != sha256(wheel_bytes).hexdigest()):
        raise ValueError("The wheel differs from its published SDK receipt.")

    with TemporaryDirectory(prefix="ostf-frozen-acceptance-", dir=output.parent) as directory:
        work = Path(directory)
        python_site = work / "sdk"
        staged = work / "bundle"
        staged.mkdir()
        pinned = work / wheel.name
        pinned.write_bytes(wheel_bytes)
        subprocess.run([sys.executable, "-m", "pip", "--isolated", "--disable-pip-version-check", "install",
                        "--no-index", "--no-deps", "--no-compile", "--target", str(python_site), str(pinned)],
                       check=True, timeout=120, stdout=subprocess.PIPE)
        env = dict(os.environ, PYTHONPATH=str(python_site))
        subprocess.run([sys.executable, "-B", str(ROOT / "examples/sdk/check-frozen-restore-routes.py"),
                        str(capture / "evidence"), "--suite-sha256", suite_sha256,
                        "--retain", str(staged / "evidence")],
                       env=env, check=True, timeout=30, stdout=subprocess.PIPE)
        for host in ("reaper", "transit"):
            for name in LIVE_FILES:
                path = staged / host / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(read_limited(capture / host / name, CAPTURE_LIMIT))
        if daw_seek:
            stage_seek_capture(*daw_seek, staged, env, suite_sha256)
        if transit_switch:
            stage_transit_switch_capture(*transit_switch, staged, env, suite_sha256)
        if reaper_switch:
            stage_reaper_switch_capture(*reaper_switch, staged, env, suite_sha256)
        if reaper_vst3_switch:
            stage_reaper_switch_capture(*reaper_vst3_switch, staged, env, suite_sha256, "vst3")
        relocated_sha = relocate_capture(staged, suite_sha256, daw_seek[1] if daw_seek else None,
                                         transit_switch[1] if transit_switch else None,
                                         reaper_switch[1] if reaper_switch else None,
                                         reaper_vst3_switch[1] if reaper_vst3_switch else None)
        for name in (*SCRIPTS, *(SEEK_SCRIPTS if daw_seek else ()),
                     *(ACTIVE_SWITCH_SCRIPTS if transit_switch or reaper_switch or reaper_vst3_switch else ()),
                     *((REAPER_SWITCH_CHECK, REAPER_SWITCH_CAPTURE) if reaper_switch or reaper_vst3_switch else ())):
            path = staged / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes((ROOT / name).read_bytes())

        run = subprocess.run(
            [sys.executable, "-B", "-c",
             "from importlib import import_module; import json; from pathlib import Path; import sys; "
             "sys.path.insert(0, 'examples/sdk'); replay = import_module('replay-frozen-acceptance'); "
             "print(json.dumps(replay.replay(Path.cwd(), sys.argv[1]), indent=2))", relocated_sha],
            cwd=staged, env=env, check=True, timeout=30, stdout=subprocess.PIPE,
        )
        results = json.loads(run.stdout)
        phases = ("offline", "live", *(("dawSeek",) if daw_seek else ()),
                  *(("transitSwitch",) if transit_switch else ()), *(("reaperSwitch",) if reaper_switch else ()),
                  *(("reaperVst3Switch",) if reaper_vst3_switch else ()))
        if any(results[phase]["sdkVersion"] != release["sdkVersion"] for phase in phases):
            raise ValueError("The packaged evidence did not use the released SDK.")
        members = {path.relative_to(staged).as_posix(): path.read_bytes()
                   for path in staged.rglob("*") if path.is_file()}

    manifest = {"format": "OSTF-FrozenRoutedAcceptance-1", "sdkVersion": release["sdkVersion"],
                "specificationVersion": release["specificationVersion"], "suiteSha256": relocated_sha,
                "sourceSuiteSha256": suite_sha256}
    members.update({
        "acceptance.json": json_bytes(manifest),
        "verified-result.json": json_bytes(results),
        "sdk-release-receipt.json": receipt_bytes,
        f"wheels/{wheel.name}": wheel_bytes,
        "LICENSE": (ROOT / "LICENSE").read_bytes(),
        "LICENSE-CODE": (ROOT / "LICENSE-CODE").read_bytes(),
    })
    members["README.md"] = f"""# OSTF frozen-track acceptance

This development evidence bundle exercises OSTF {release["specificationVersion"]} with the released SDK {release["sdkVersion"]}.
It contains the reviewed OSTFP, saved project captures, observed audio, expected results and the official Python wheel.
No DAW, plug-in binary, network connection or repository checkout is needed for replay.

Create and activate an empty Python 3.11 or later virtual environment. From the extracted directory run:

```sh
python -m pip install --no-index --no-deps wheels/{wheel.name}
python -B examples/sdk/replay-frozen-acceptance.py .
```

The replay checks the file hashes, both offline save and reopen captures, and both live CLAP fixture captures.
It also substitutes silence for the active second track during lead restoration and requires rejection.
The saved Windows observations cover the offline mixer routes and the live fixture output.
The replay result does not measure the local audio device or claim live support on the operating system running Python.

`capture-relocation.json` maps the original project hashes to the hashes of the bundled copies.
The copies use relative media references, and local render destinations were removed.
{("The DAW seek comparison includes both original and relocated observations. Replay verifies that relative-path "
  "conversion preserved the measured master audio, the seek range and the choice of source." if daw_seek else "")}
{("To compare the measured source decisions with the independent JavaScript selector, run "
  "`node examples/sdk/replay-frozen-boundary.mjs verified-result.json`. Tested with Node.js 24." if daw_seek else "")}
{("The saved Transit switch cases include accepted and mismatched instrument state and an accepted switch after reopening. "
  "The replay compares each captured block with the complete retained WAV or instrument reference and rejects a modified "
  "sample even when both captured taps are changed together." if transit_switch else "")}
{("The REAPER switch cases replay measured 144- and 1,024-frame callbacks from relocated projects. "
  "The archive includes the capture script and verifies that a merged input route is refused." if reaper_switch else "")}
{("The REAPER VST3 captures verify switching at both measured block sizes and the source restored "
  "by a fresh host process. The saved capture includes the registered VST3 class and both saved state records." if reaper_vst3_switch else "")}

`verified-result.json` contains the expected results and `SHA256SUMS.txt` lists the package members.
Check the ZIP against the separately supplied SHA-256 before extracting it.
""".encode("utf-8")
    members["SHA256SUMS.txt"] = "".join(f"{sha256(data).hexdigest()}  {name}\n"
                                         for name, data in sorted(members.items())).encode("utf-8")
    write_verified_source_zip(output, STEM, members, dict.fromkeys(members, 0o100644), sorted(members))
    return {"files": len(members), "filename": output.name, "sha256": sha256(output.read_bytes()).hexdigest(), **manifest}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("capture", type=Path)
    parser.add_argument("wheel", type=Path)
    parser.add_argument("receipt", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--suite-sha256", required=True)
    parser.add_argument("--daw-seek", nargs=2, metavar=("CAPTURE", "REPORT_SHA256"))
    parser.add_argument("--transit-switch", nargs=2, metavar=("CAPTURE", "REPORT_SHA256"))
    parser.add_argument("--reaper-switch", nargs=2, metavar=("CAPTURE", "REPORT_SHA256"))
    parser.add_argument("--reaper-vst3-switch", nargs=2, metavar=("CAPTURE", "REPORT_SHA256"))
    args = parser.parse_args()
    captures = {name: (Path(option[0]), option[1]) for name, option in (
        ("daw_seek", args.daw_seek), ("transit_switch", args.transit_switch),
        ("reaper_switch", args.reaper_switch), ("reaper_vst3_switch", args.reaper_vst3_switch)) if option}
    pins = [args.suite_sha256, *(pin for _, pin in captures.values())]
    if not all(re.fullmatch(r"[0-9a-f]{64}", pin) for pin in pins):
        parser.error("The reviewed suite and report digests require lowercase SHA-256.")
    try:
        result = package(args.capture.resolve(strict=True), args.suite_sha256, args.wheel, args.receipt,
                         args.output.resolve(), **captures)
    except (KeyError, OSError, TypeError, ValueError, subprocess.SubprocessError) as error:
        parser.exit(1, f"Could not package frozen-track evidence: {error}\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
