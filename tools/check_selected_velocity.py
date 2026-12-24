"""Build local SDK artifacts and replay the selected score editing contracts against both."""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
SDK = ROOT / "sdk/typescript"
NPM = shutil.which("npm.cmd") or shutil.which("npm")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--no-build-isolation", action="store_true")
    parser.add_argument("--operation", choices=("velocity", "split", "scale", "sync", "catalog", "points", "block", "immediate", "save", "midi", "both", "all"), default="velocity")
    args = parser.parse_args()
    with tempfile.TemporaryDirectory(prefix="ostf-velocity-") as folder:
        work = Path(folder)
        source = work / "python-source"
        shutil.copytree(ROOT / "sdk/python", source, ignore=shutil.ignore_patterns(
            "build", "dist", "*.egg-info", "__pycache__", ".venv"))
        pip = [sys.executable, "-m", "pip", "--disable-pip-version-check"]
        options = ["--no-build-isolation", "--no-index"] if args.no_build_isolation else []
        subprocess.run([*pip, "wheel", "--no-deps", *options, str(source)], cwd=work, check=True)
        wheel, = work.glob("*.whl")
        site = work / "site"
        subprocess.run([*pip, "install", "--no-index", "--no-deps", "--target", str(site), str(wheel)],
                       cwd=work, check=True)
        if args.operation in ("save", "all"):
            replay = ROOT / "examples/sdk/tools-editing/check_piano_roll_tools.py"
            subprocess.run([sys.executable, "-B", replay, site], cwd=work, check=True,
                           env=dict(os.environ, PYTHONPATH="", PYTHONNOUSERSITE="1"))
        if args.operation == "save":
            consumer = ROOT / "examples/sdk/tools-editing/check_save_contract.py"
            subprocess.run([sys.executable, "-B", consumer], cwd=work, check=True,
                           env=dict(os.environ, OSTF_TEST_INSTALLED_PYTHON=str(site), PYTHONPATH="", PYTHONNOUSERSITE="1"))
            return
        packages = []
        for module in (SDK / "node_modules/xmlchars", SDK / "node_modules/saxes", SDK):
            output = subprocess.check_output(
                [NPM, "pack", str(module), "--offline", "--ignore-scripts", "--json"], cwd=work)
            packages.append(json.loads(output)[0]["filename"])
        (work / "package.json").write_text('{"private":true}', encoding="utf8")
        subprocess.run([NPM, "install", "--offline", "--ignore-scripts", "--no-audit", "--no-fund", *packages],
                       cwd=work, check=True)
        env = dict(os.environ, OSTF_TEST_INSTALLED_NPM=str(work / "node_modules/ostf-sdk-development"),
                   OSTF_TEST_INSTALLED_PYTHON=str(site), PYTHONPATH="", PYTHONNOUSERSITE="1")
        suites = {"both": ("velocity", "split"), "all": ("velocity", "split", "scale", "sync", "catalog", "points", "block", "immediate", "save", "midi")}
        for operation in suites.get(args.operation, (args.operation,)):
            if operation == "midi":
                examples = ROOT / "examples/sdk"
                consumer = work / "tool-session"
                consumer.mkdir()
                for name in ("consumer.py", "installed_session.py", "tool.mjs"):
                    shutil.copyfile(examples / "tool-session" / name, consumer / name)
                (work / "core-note-window").mkdir()
                fixture = Path("core-note-window/selection.ostf")
                shutil.copyfile(examples / fixture, work / fixture)
                subprocess.run([sys.executable, "-I", "-S", "-B", "-c",
                                "import runpy, sys; sys.path[:0] = ['site', 'tool-session']; "
                                "runpy.run_path('tool-session/installed_session.py', run_name='__main__')"],
                               cwd=work, env=dict(env, OSTF_MIDI_INSTALLED="1"), check=True)
                continue
            if operation == "immediate":
                examples = ROOT / "examples/sdk/tools-editing"
                installed = dict(env, PYTHONPATH=str(site))
                # The block suite already runs the complete paired proposal tests.
                if args.operation != "all":
                    subprocess.run([sys.executable, "-B", examples / "test_typed_parameter_gate.py"],
                                   cwd=work, env=installed, check=True)
                subprocess.run([sys.executable, "-B", examples / "test_plugin_parameter.py"],
                               cwd=work, env=installed, check=True)
                subprocess.run(["node", "--test", examples / "plugin-parameter.test.mjs"],
                               cwd=work, env=installed, check=True)
                continue
            if operation == "block":
                for name in ("test_typed_parameter_gate.py", "test_timed_offer.py"):
                    subprocess.run([sys.executable, "-B", ROOT / "examples/sdk/tools-editing" / name],
                                   cwd=work, env=dict(env, PYTHONPATH=str(site)), check=True)
                continue
            consumer = ROOT / f"examples/sdk/tools-editing/check_{operation}_contract.py"
            subprocess.run([sys.executable, "-B", consumer], cwd=work, env=env, check=True)


if __name__ == "__main__":
    main()
