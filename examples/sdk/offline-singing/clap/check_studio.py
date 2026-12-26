"""Compare the SDK worker with OSTF Studio's JUCE Singer processor, offline."""
import argparse
from hashlib import sha256
import os
from pathlib import Path
import struct
import subprocess
import sys
from tempfile import TemporaryDirectory


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--processor", type=Path, required=True,
                        help="Trusted local Studio ostf_singing_tests executable")
    processor = parser.parse_args().processor.resolve(strict=True)
    here = Path(__file__).resolve().parent
    score = here.parent / "mixed.ostf"
    env = dict(os.environ, OSTF_SINGING_PYTHON=sys.executable,
               OSTF_SINGING_SDK=str(here.parents[3]))
    with TemporaryDirectory(prefix="Studio singing ") as directory:
        references = []
        for voice, profile in (("voice.lead", "extended"), ("voice.lower", "compact-wide")):
            path = Path(directory) / (voice + ".ostfpcm")
            subprocess.run([sys.executable, "-I", "-B", "-X", "utf8", here / "render_voice.py",
                            "--score", score, "--voice", voice, "--singer", profile,
                            "--output", path], check=True, timeout=120)
            data = path.read_bytes()
            magic, rate, count, start = struct.unpack_from("<8sIIQ", data)
            if (magic != b"OSTFPCM1" or rate != 48000 or not 0 < count <= 60 * rate
                    or len(data) != 24 + 2 * count or not any(data[24:])):
                raise ValueError(f"Invalid or silent reference for {voice}")
            print(voice, profile, start, count, sha256(data).hexdigest(), flush=True)
            references.append(path)
        # The processor launches its own worker using a temporary score snapshot.
        # Reference bytes are comparison inputs only, never the worker's output path.
        result = subprocess.run([processor, "--sdk-voice", score, *references],
                                env=env, stdout=subprocess.PIPE, timeout=390)
        sys.stdout.buffer.write(result.stdout)
        result.check_returncode()
        markers = [b"Both SDK voice/profile pairs matched byte for byte", b"Edited score changed PCM"]
        markers.extend(f"SDK {hz} Hz stereo matched".encode() for hz in (44100, 48000, 96000))
        if not all(marker in result.stdout for marker in markers):
            raise RuntimeError("Expected Studio --sdk-voice comparison results are missing")


if __name__ == "__main__":
    main()
