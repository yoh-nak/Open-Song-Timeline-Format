"""Build two Rust shared libraries and verify the C boundary in both compiler directions."""

import argparse
import io
import json
from pathlib import Path
import subprocess
import sys
import tarfile
import tempfile


ROOT = Path(__file__).resolve().parents[3]
SCORE = ROOT / "examples/6.0/a-path-into-the-chorus.ostf"
VERSIONS = ("1.85.1", "1.86.0")
# First revision with Windows and POSIX consumers for the Score C ABI.
BASELINE_COMMIT = "11bd67873dc2fbc58b01d54c3776bc4e1b19049c"
LIBRARY_NAMES = {
    "win32": "ostf_rust_score.dll",
    "linux": "libostf_rust_score.so",
    "darwin": "libostf_rust_score.dylib",
}


def run(*args, **kwargs):
    return subprocess.run(args, check=True, **kwargs)


def compiler(args, version):
    key = version.replace(".", "")
    binary = getattr(args, f"rustc_{key}")
    sysroot = getattr(args, f"sysroot_{key}")
    command = [str(binary.resolve())] if binary else ["rustup", "run", version, "rustc"]
    if sysroot:
        command += ["--sysroot", str(sysroot.resolve())]
    identity = run(*command, "--version", capture_output=True, text=True).stdout.strip()
    if identity.split()[:2] != ["rustc", version]:
        raise ValueError(f"Expected rustc {version}, got {identity}")
    print(identity, flush=True)
    return [*command, "--edition", "2021", "-D", "warnings"]


def build(tree, folder, cmd):
    folder.mkdir()
    source = tree / "sdk/rust/score-c-abi"
    rlib = folder / "libostf_sdk_development.rlib"
    library = folder / LIBRARY_NAMES[sys.platform]
    consumer = folder / ("check.exe" if sys.platform == "win32" else "check")
    run(*cmd, "--crate-name", "ostf_sdk_development", "--crate-type", "rlib",
        tree / "sdk/rust/src/lib.rs", "-o", rlib)
    run(*cmd, "--crate-name", "ostf_rust_score", "--crate-type", "cdylib",
        "--extern", f"ostf_sdk_development={rlib}", source / "lib.rs", "-o", library)
    run(*cmd, source / "check.rs", "-o", consumer)
    return consumer, library, rlib


def extract_baseline(folder):
    repo = run("git", "rev-parse", "--show-toplevel", cwd=ROOT,
               capture_output=True, text=True).stdout.strip()
    archive = subprocess.run(
        ["git", "archive", BASELINE_COMMIT, "sdk/rust",
         "examples/sdk/package-c-rust/windows_dll.rs"],
        cwd=repo, capture_output=True,
    )
    if archive.returncode:
        raise RuntimeError(f"Cannot read ABI baseline {BASELINE_COMMIT}: "
                           f"{archive.stderr.decode(errors='replace').strip()}")
    with tarfile.open(fileobj=io.BytesIO(archive.stdout)) as bundle:
        bundle.extractall(folder, filter="data")


def build_c_consumer(tree, work):
    source = tree / "sdk/rust/score-c-abi/check_c.c"
    if sys.platform == "win32":
        consumer = work / "check_c.exe"
        run("cl", "/nologo", "/std:c11", "/W4", "/WX", source,
            f"/Fe:{consumer}", f"/Fo:{work / 'check_c.obj'}")
    else:
        consumer = work / "check_c"
        flags = ["-ldl"] if sys.platform == "linux" else []
        run("cc", "-std=c11", "-Wall", "-Wextra", "-Werror", source,
            "-o", consumer, *flags)
    return consumer


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for version in VERSIONS:
        key = version.replace(".", "")
        parser.add_argument(f"--rustc-{key}", type=Path, help=f"explicit Rust {version} compiler")
        parser.add_argument(f"--sysroot-{key}", type=Path, help=f"explicit Rust {version} standard library root")
    parser.add_argument("--temp-root", type=Path)
    args = parser.parse_args()
    if sys.platform not in LIBRARY_NAMES:
        parser.error("The replay supports Windows, Linux and macOS.")
    commands = {version: compiler(args, version) for version in VERSIONS}
    with tempfile.TemporaryDirectory(prefix="rust-score-toolchains-", dir=args.temp_root) as directory:
        work = Path(directory)
        score = json.loads(SCORE.read_text(encoding="utf-8"))
        score["song"]["title"] = "夜明けのスコア"
        fixture = work / "unicode.ostf"
        fixture.write_text(json.dumps(score, ensure_ascii=False), encoding="utf-8")
        title = work / "title.txt"
        title.write_bytes(score["song"]["title"].encode("utf-8"))

        outputs = {version: build(ROOT, work / version, cmd) for version, cmd in commands.items()}
        libraries = [library for _, library, _ in outputs.values()]
        for version, (consumer, _, _) in outputs.items():
            print(f"Rust {version} consumer against both producer versions", flush=True)
            run(consumer, fixture, title, *libraries)

        baseline = work / "baseline-source"
        extract_baseline(baseline)
        prior_consumer, prior_library, _ = build(baseline, work / "baseline-build", commands[VERSIONS[0]])
        prior_executable = prior_consumer.read_bytes()
        print(f"Baseline consumer {BASELINE_COMMIT} against both current libraries", flush=True)
        run(prior_consumer, fixture, title, *libraries)
        if prior_consumer.read_bytes() != prior_executable:
            raise AssertionError("The baseline consumer changed during replay.")
        print("Current Rust 1.86.0 consumer against the baseline and current libraries", flush=True)
        run(outputs[VERSIONS[1]][0], fixture, title, prior_library, libraries[1])

        c_consumer = build_c_consumer(ROOT, work)
        run(c_consumer, fixture, title, prior_library, *libraries)

        # The pinned compilers reject each other's .rlib metadata. This checks
        # the Rust-native boundary separately from the DLL test above.
        probe = work / "native_probe.rs"
        probe.write_text("extern crate ostf_sdk_development; fn main() {}\n", encoding="utf-8")
        for consumer, producer in (VERSIONS, VERSIONS[::-1]):
            rejected = subprocess.run(
                [*commands[consumer], "--error-format=json", "--emit=metadata",
                 "--extern", f"ostf_sdk_development={outputs[producer][2]}",
                 probe, "-o", work / "native_probe.rmeta"],
                capture_output=True, encoding="utf-8",
            )
            codes = {row["code"]["code"] for row in map(json.loads, rejected.stderr.splitlines())
                     if isinstance(row.get("code"), dict)}
            if rejected.returncode == 0 or "E0514" not in codes:
                raise AssertionError(f"Expected incompatible .rlib metadata: {rejected.stderr}")
            print(f"Rust {consumer} rejected {producer} .rlib metadata (E0514)", flush=True)


if __name__ == "__main__":
    main()
