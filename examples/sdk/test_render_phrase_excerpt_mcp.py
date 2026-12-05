# SPDX-License-Identifier: MIT
"""Verify a generated Core excerpt through the local MCP and direct WAV entry points."""

from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import wave


HERE = Path(__file__).resolve().parent
RENDERER = (HERE.parents[1] / "sdk" / "portable-dsp" / "examples" / "c-api" / "portable_dsp_sine_voice_wav.py")


def check(library, directory):
    score = directory / "composed.ostf"
    program = directory / "second-bar.json"
    output = directory / "second-bar.wav"
    direct = directory / "direct.wav"
    composition = subprocess.check_output([
        sys.executable, HERE / "compose-offline.py", HERE / "composition-four-bars-six-eight.ostf",
    ], timeout=30)
    core = json.loads(composition)
    core["timeline"]["barOrigin"] = 12
    core["timeline"]["tempoChanges"].append({"at": 1800, "bpm": 90})
    original = json.dumps(core).encode()
    score.write_bytes(original)

    command = [sys.executable, HERE / "render-phrase-excerpt-mcp.py", library, score, output,
               "--display-bar", "13", "--bars", "1", "--drum-cues", "--block-frames", "257"]
    observed = json.loads(subprocess.check_output(command, timeout=40))
    assert observed["excerpt"] == {"startBar": 2, "displayBar": 13, "barCount": 1, "frames": 90000, "eventCount": 24,
                                  "tracks": {"lead": 2, "bass": 2, "drums": 8}}
    assert observed["artifact"] == {"name": output.name, "mediaType": "audio/wav"}
    subprocess.run([sys.executable, HERE / "preview-generated-phrase.py", score, program, "--start-bar", "2",
                    "--bars", "1", "--drum-cues"],
                   check=True, capture_output=True, timeout=30)
    receipt = json.loads(subprocess.check_output([
        sys.executable, RENDERER, library, program, direct,
        "--block-frames", "4096", "--voice-pool", "4", "65536",
    ], timeout=30))
    assert observed["audioResult"] == receipt == {"sampleRateHz": 48000, "channels": 2, "outputFrames": 90000,
                                                 "eventCount": 24, "maxVoices": 4, "maxStorageBytes": 65536}
    written = output.read_bytes()
    assert written == direct.read_bytes()
    with wave.open(str(output), "rb") as audio:
        assert audio.getparams()[:4] == (2, 2, 48000, 90000)
        assert any(audio.readframes(120))
    failed = subprocess.run(command, capture_output=True, timeout=40)
    assert failed.returncode == 1 and b"output_open" in failed.stderr
    assert output.read_bytes() == written and score.read_bytes() == original

    invalid = directory / "invalid.wav"
    failed = subprocess.run([sys.executable, HERE / "render-phrase-excerpt-mcp.py", library, score, invalid,
                             "--start-bar", "5", "--bars", "1"], capture_output=True, timeout=30)
    assert failed.returncode == 1 and b"Expected notes" in failed.stderr and not invalid.exists()
    print(f"Phrase excerpt: local MCP and CLI matched all 90000 PCM16 stereo frames; SHA-256 {sha256(written).hexdigest()}.")


if __name__ == "__main__":
    if len(sys.argv) != 2 or not __debug__:
        raise SystemExit("usage: python test_render_phrase_excerpt_mcp.py SHARED_LIBRARY")
    with TemporaryDirectory(prefix="ostf-phrase-mcp-test-") as temporary:
        check(Path(sys.argv[1]).resolve(strict=True), Path(temporary))
