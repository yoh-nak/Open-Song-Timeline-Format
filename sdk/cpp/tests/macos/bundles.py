# SPDX-License-Identifier: MIT
"""Assemble local development bundles without installing anything in a DAW."""
from pathlib import Path
import plistlib
import shutil
import subprocess
import sys


def bundle(root, name, binary):
    path = root / name
    executable = path.stem
    folder = path / "Contents/MacOS"
    folder.mkdir(parents=True, exist_ok=True)
    shutil.copy2(binary, folder / executable)
    info = dict(CFBundleExecutable=executable, CFBundleName=executable,
                CFBundleIdentifier="org.ostf.reference." + name.lower(),
                CFBundlePackageType="BNDL", CFBundleVersion="1", CFBundleShortVersionString="0.1.0",
                CFBundleInfoDictionaryVersion="6.0")
    (folder.parent / "Info.plist").write_bytes(plistlib.dumps(info))
    subprocess.run(["codesign", "--force", "--sign", "-", path], check=True)
    subprocess.run(["codesign", "--verify", "--strict", path], check=True)


if __name__ == "__main__":
    names = ("ToolsGain.vst3", "NoteInstrument.vst3", "PortableGain.clap", "SineInstrument.clap")
    for name, binary in zip(names, sys.argv[2:], strict=True):
        bundle(Path(sys.argv[1]), name, binary)
