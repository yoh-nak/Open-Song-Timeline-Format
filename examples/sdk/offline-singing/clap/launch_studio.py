"""Launch a trusted OSTF Studio executable with this SDK's offline voice worker."""
import argparse
import os
from pathlib import Path
import subprocess
import sys


def studio_environment():
    here = Path(__file__).resolve().parent
    root = here.parents[3]
    for path in (here / "render_voice.py", here.parent / "continuous.py",
                 root / "sdk/python/src/ostf_sdk/__init__.py"):
        if not path.is_file():
            raise FileNotFoundError(f"Incomplete SDK checkout: {path}")
    return dict(os.environ, OSTF_SINGING_PYTHON=sys.executable, OSTF_SINGING_SDK=str(root))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--studio", required=True, type=Path, help="Trusted Studio executable")
    parser.add_argument("--check", action="store_true", help="Check local files without starting Studio")
    args = parser.parse_args()
    studio = args.studio.resolve(strict=True)
    if not studio.is_file():
        parser.error("expected the Studio executable")
    env = studio_environment()
    if args.check:
        print("Studio:", studio)
        print("Python:", env["OSTF_SINGING_PYTHON"])
        print("SDK:", env["OSTF_SINGING_SDK"])
        return
    subprocess.Popen([str(studio)], cwd=studio.parent, env=env)


if __name__ == "__main__":
    main()
