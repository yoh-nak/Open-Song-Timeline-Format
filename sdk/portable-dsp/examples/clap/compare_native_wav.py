# SPDX-License-Identifier: MIT
"""Compare the native CLAP reference performance with WAV from the installed C ABI."""

import argparse
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import wave

from note_timeline import write_note_timeline


RATE = 48000
CHANNELS = 2


def note_on(frame, note_id, frequency, gain=0.125):
    return {"frame": frame, "kind": "note-on", "noteId": note_id, "frequencyHz": frequency, "linearGain": gain}


def note_program(audition):
    stretch = 384 if audition else 1
    frames = 176 * stretch if audition else 640
    final_on, final_choke = (96 * stretch, 160 * stretch) if audition else (544, 608)
    # Initial expressions are carried by the note-on in the C ABI path.
    return {
        "programVersion": 1, "sampleRateHz": RATE, "channels": CHANNELS, "frames": frames,
        "attackFrames": 48, "releaseFrames": 480,
        "events": [
            note_on(0, 10, 440),
            note_on(16 * stretch, 11, 440 * 2 ** (1 / 12)),
            {"frame": 16 * stretch, "kind": "note-gain", "noteId": 10, "linearGain": 0.0625},
            note_on(32 * stretch, 12, 440 * 2 ** (7 / 12)),
            note_on(32 * stretch, 14, 440),
            {"frame": 48 * stretch, "kind": "note-frequency", "noteId": 11, "frequencyHz": 440 * 2 ** (0.5 / 12)},
            {"frame": 64 * stretch, "kind": "note-off", "noteId": 10},
            {"frame": 64 * stretch, "kind": "note-off", "noteId": 11},
            {"frame": 80 * stretch, "kind": "note-choke", "noteId": 12},
            {"frame": 80 * stretch, "kind": "note-choke", "noteId": 14},
            note_on(final_on, 13, 440, 0.0625),
            {"frame": final_choke, "kind": "note-choke", "noteId": 13},
        ],
    }


def read_pcm(path, width, frames):
    with wave.open(str(path), "rb") as source:
        if source.getparams()[:4] != (CHANNELS, width, RATE, frames):
            raise ValueError(f"Unexpected WAV format in {path.name}")
        raw = source.readframes(frames)
    if len(raw) != frames * CHANNELS * width:
        raise ValueError(f"Truncated PCM data in {path.name}")
    return [int.from_bytes(raw[i:i + width], "little", signed=True) for i in range(0, len(raw), width)]


def measure_peaks(samples, frames):
    window = (frames + 175) // 176
    windows = []
    for start in range(0, frames, window):
        length = min(window, frames - start)
        first = start * CHANNELS
        last = (start + length) * CHANNELS
        windows.append({"startFrame": start, "frames": length,
                        "peakPcmCode": max(map(abs, samples[first:last]))})
    return {"sampleRateHz": RATE, "channels": CHANNELS, "sampleBits": 24,
            "framesPerWindow": window, "windows": windows}


def compare(host, plugin, library, output, *, audition=False):
    host_mode = "--sine-native-audition" if audition else "--sine-native-pcm"
    rendered = subprocess.check_output([host, plugin, host_mode], text=True, timeout=30)
    clap = json.loads(rendered)
    notes = note_program(audition)
    frames = notes["frames"]
    final_on, final_choke = (event["frame"] for event in notes["events"][-2:])
    chord_choke = notes["events"][-3]["frame"]
    if (clap["sampleRateHz"], clap["channels"], clap["frames"]) != (RATE, CHANNELS, frames):
        raise ValueError("Unexpected format from the CLAP reference host")
    program = output / "notes.json"
    program.write_text(json.dumps(notes, indent=2) + "\n", encoding="utf-8")
    renderer = Path(__file__).resolve().parent.parent / "c-api" / "portable_dsp_sine_voice_wav.py"
    for bits in (16, 24):
        width = bits // 8
        clap_path, c_path = output / f"clap-{bits}.wav", output / f"c-abi-{bits}.wav"
        samples = clap[f"pcm{bits}"]
        if len(samples) != frames * CHANNELS or not all(type(sample) is int for sample in samples):
            raise ValueError(f"Unexpected PCM{bits} sample payload from the CLAP reference host")
        with wave.open(str(clap_path), "wb") as destination:
            destination.setparams((CHANNELS, width, RATE, frames, "NONE", "not compressed"))
            destination.writeframes(b"".join(sample.to_bytes(width, "little", signed=True) for sample in samples))
        subprocess.run([sys.executable, "-B", renderer, library, program, c_path, "--voice-pool", "4", "4096",
                        "--block-frames", "61", "--sample-bits", str(bits)], check=True, timeout=30,
                       stdout=subprocess.DEVNULL)
        from_clap, from_c = read_pcm(clap_path, width, frames), read_pcm(c_path, width, frames)
        worst = max(abs(left - right) for left, right in zip(from_clap, from_c, strict=True))
        if worst > 1:
            raise ValueError(f"PCM{bits} differs by up to {worst} codes between CLAP and C ABI")
        if audition and any(from_clap[chord_choke * CHANNELS:final_on * CHANNELS]):
            raise ValueError(f"PCM{bits} is not silent between the opening chord and the final note")
        if not any(from_clap[(final_on + 1) * CHANNELS:final_choke * CHANNELS]) or any(from_clap[final_choke * CHANNELS:]):
            raise ValueError(f"PCM{bits} does not contain the final note followed by silence")
        print(f"PCM{bits}: {frames} stereo frames, largest difference {worst} PCM code(s)")
        if bits == 24:
            peaks = measure_peaks(from_clap, frames)
    (output / "peaks.json").write_text(json.dumps(peaks, indent=2) + "\n", encoding="utf-8")
    write_note_timeline(output / "notes.svg", notes, peaks)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("host", type=Path, help="Built portable_dsp_clap_test executable")
    parser.add_argument("plugin", type=Path, help="Built portable_dsp_sine_native_clap module")
    parser.add_argument("library", type=Path, help="Installed Portable DSP C ABI library")
    parser.add_argument("--audition", action="store_true", help="Stretch the note timings for listening")
    parser.add_argument("--output", type=Path, help="Create this directory and keep the WAVs, note program, peaks and timeline")
    args = parser.parse_args()
    paths = [path.resolve(strict=True) for path in (args.host, args.plugin, args.library)]
    if args.output is None:
        with tempfile.TemporaryDirectory() as folder:
            compare(*paths, Path(folder), audition=args.audition)
    else:
        args.output.mkdir()
        compare(*paths, args.output, audition=args.audition)


if __name__ == "__main__":
    main()
