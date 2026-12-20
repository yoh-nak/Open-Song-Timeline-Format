# SPDX-License-Identifier: MIT
"""Generate three PCM24 comparisons from the installed-library host."""
from array import array
from pathlib import Path
import subprocess
import sys
import wave


def main(exe, folder, ping=False):
    audio = array("f")
    audio.frombytes(subprocess.check_output([str(exe.resolve()), "--listen-ping" if ping else "--listen"]))
    if len(audio) != 3*2*48000*5:
        raise ValueError("Unexpected five-second stereo render length")
    folder.mkdir()
    names = ("dry", "feedback", "ping-pong") if ping else ("dry", "single", "feedback")
    for mode, name in enumerate(names):
        samples = audio[mode*480000:(mode+1)*480000]
        data = b"".join(round(x*8388608).to_bytes(3, "little", signed=True) for x in samples)
        with (folder / (name+".wav")).open("xb") as f, wave.open(f, "wb") as wav:
            wav.setparams((2, 3, 48000, 0, "NONE", ""))
            wav.writeframes(data)


if __name__ == "__main__":
    if len(sys.argv) not in (3, 4) or (len(sys.argv) == 4 and sys.argv[3] != "--ping"):
        raise SystemExit("Usage: python listen.py HOST_EXE NEW_FOLDER [--ping]")
    main(Path(sys.argv[1]), Path(sys.argv[2]), len(sys.argv) == 4)
