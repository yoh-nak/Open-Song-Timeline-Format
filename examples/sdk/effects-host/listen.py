# SPDX-License-Identifier: MIT
"""Generate three PCM24 comparisons from the installed-library host."""
from array import array
from pathlib import Path
import subprocess
import sys
import wave


MODES = {
    "": ("--listen", ("dry", "single", "feedback")),
    "--ping": ("--listen-ping", ("dry", "feedback", "ping-pong")),
    "--both": ("--listen-both", ("dry", "fixed", "automated")),
    "--returns": ("--listen-returns", ("dry", "fixed", "automated")),
    "--mix": ("--listen-mix", ("dry", "fixed", "automated")),
    **{"--"+mode: ("--listen-"+mode, ("dry", "reset", "carry"))
       for mode in ("loop", "automation", "redirect")},
}


def main(exe, folder, option=""):
    mode, names = MODES[option]
    audio = array("f")
    audio.frombytes(subprocess.check_output([str(exe.resolve()), mode]))
    if len(audio) != 3*2*48000*5:
        raise ValueError("Unexpected five-second stereo render length")
    folder.mkdir()
    for mode, name in enumerate(names):
        samples = audio[mode*480000:(mode+1)*480000]
        data = b"".join(round(x*8388608).to_bytes(3, "little", signed=True) for x in samples)
        with (folder / (name+".wav")).open("xb") as f, wave.open(f, "wb") as wav:
            wav.setparams((2, 3, 48000, 0, "NONE", ""))
            wav.writeframes(data)


if __name__ == "__main__":
    option = sys.argv[3] if len(sys.argv) == 4 else ""
    if len(sys.argv) not in (3, 4) or option not in MODES:
        raise SystemExit("Usage: python listen.py HOST_EXE NEW_FOLDER [--ping|--loop|--automation|--redirect|--mix|--returns|--both]")
    main(Path(sys.argv[1]), Path(sys.argv[2]), option)
