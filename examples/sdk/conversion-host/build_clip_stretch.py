"""Build the optional private module into a trusted, writable SDK installation."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

import ostf_sdk

HEADERS = {
    "signalsmith-stretch.h": "1188667959ac19dd40c0a6abbce694e44705615ec4f0e8db8af0f1cfb4c5dea7",
    "signalsmith-linear/fft.h": "fb55f69ac14cdbac66b9c76053069ff63bc36d18af20d8c028b9acc0aad6516a",
    "signalsmith-linear/stft.h": "7422ff5ddc2a017dc0587dcce99ce5ba30a2414bc2996081f6b00d56905d9b8c",
    "LICENSE.txt": "ee2ef82481ffb445ecdd4b3a4c1f82c0cddb2da8fe39d8e8dc384fffb3e7f06f",
    "signalsmith-linear/LICENSE.txt": "072b5e9eb5b22880bdf6256324654cf3ce53dba828edb911921121e1be09d9c3",
}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("include", type=Path, help="pinned Stretch and Linear header tree")
    args = parser.parse_args()
    package = Path(ostf_sdk.__file__).resolve().parent
    src = package / "clip_stretch.cpp"
    suffix = {"win32": ".dll", "darwin": ".dylib"}.get(sys.platform, ".so")
    target = package / ("_stretch_v1" + suffix)
    if target.exists():
        parser.error("use a fresh installation")
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        for name, expected in HEADERS.items():
            data = (args.include / name).read_bytes()
            if sha256(data).hexdigest() != expected:
                parser.error("unexpected dependency bytes for " + name)
            copy = root / name
            copy.parent.mkdir(exist_ok=True)
            copy.write_bytes(data)
        shutil.copyfile(src, root / src.name)
        if sys.platform == "win32":
            cmd = ["cl", "/nologo", "/O2", "/EHsc", "/LD", "/std:c++20", "/utf-8",
                   "/I.", src.name, "/Fe:" + target.name]
        else:
            cmd = ["c++", "-std=c++20", "-O2", "-fPIC", "-fvisibility=hidden", "-I.",
                   "-dynamiclib" if sys.platform == "darwin" else "-shared", src.name, "-o", target.name]
        subprocess.run(cmd, cwd=root, check=True)
        for name, subdir in (("stretch", root), ("linear", root / "signalsmith-linear")):
            notice = package / ("_stretch_v1." + name + ".LICENSE.txt")
            with notice.open("xb") as out:
                out.write((subdir / "LICENSE.txt").read_bytes())
        with target.open("xb") as out:
            out.write((root / target.name).read_bytes())
        print(target.name, sha256(target.read_bytes()).hexdigest())


if __name__ == "__main__":
    main()
