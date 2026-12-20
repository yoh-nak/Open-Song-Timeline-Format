# SPDX-License-Identifier: MIT
"""Generate three PCM24 comparisons from the installed-library host."""
from array import array
from pathlib import Path
import subprocess
import sys
import wave


def main(exe, folder):
    audio = array("f")
    audio.frombytes(subprocess.check_output([str(exe.resolve()), "--listen"]))
    if len(audio) != 3*2*48000*5:
        raise ValueError("Unexpected five-second stereo render length")
    folder.mkdir()
    for mode, name in enumerate(("dry", "single", "feedback")):
        samples = audio[mode*480000:(mode+1)*480000]
        data = b"".join(round(x*8388608).to_bytes(3, "little", signed=True) for x in samples)
        with (folder / (name+".wav")).open("xb") as f, wave.open(f, "wb") as wav:
            wav.setparams((2, 3, 48000, 0, "NONE", ""))
            wav.writeframes(data)


if __name__ == "__main__":
    main(*map(Path, sys.argv[1:]))
