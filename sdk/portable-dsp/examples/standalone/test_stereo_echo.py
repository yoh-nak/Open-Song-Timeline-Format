# SPDX-License-Identifier: MIT
"""Compare the exported stereo echoes with an independent PCM recurrence."""

from array import array
from fractions import Fraction
from pathlib import Path
import math
import subprocess
import sys
import tempfile
import wave


def read(path):
    with wave.open(str(path), "rb") as stream:
        if stream.getparams()[:4] != (2, 2, 48000, 288000):
            raise ValueError(stream.getparams())
        pcm = array("h", stream.readframes(288000))
        if sys.byteorder != "little":
            pcm.byteswap()
        if len(pcm) != 576000 or max(pcm) < 1000 or max(map(abs, pcm)) >= 32767:
            raise ValueError("Unexpected PCM size or peak")
        return pcm


def check(executable, directory):
    audio = {}
    for mode in ("dry", "stereo", "ping-pong"):
        path = directory / (mode + ".wav")
        subprocess.run([executable, mode, path], check=True)
        audio[mode] = read(path)
    dry = audio["dry"]
    verify(dry, audio["stereo"], "stereo", (12000, 18000))
    verify(dry, audio["ping-pong"], "ping-pong", (12000, 12000))

    cases = [
        ("stereo", "120", "1/8", "1/8."),
        ("ping-pong", "120", "1/8"),
        ("stereo", "123.456", "1/4t", "1/16."),
        ("stereo", "97.5", "1/4.", "1/16t"),
        ("ping-pong", "120", "1/8t"),
        ("ping-pong", "120", "1/8."),
        ("stereo", "20", "1/4"),
        ("stereo", "400", "1/16"),
        ("stereo", "256", "1/16"),  # 2812.5 frames rounds up
    ]
    for index, (mode, bpm, *notes) in enumerate(cases):
        path = directory / f"sync-{index}.wav"
        subprocess.run([executable, mode, path, bpm, *notes], check=True)
        wet = read(path)
        intervals = [frames(bpm, note) for note in notes]
        verify(dry, wet, mode, (intervals[0], intervals[-1]))
        if index < 2 and path.read_bytes() != (directory / (mode + ".wav")).read_bytes():
            raise ValueError("Equivalent note values changed the default export")

    tape_path = directory / "tape.wav"
    subprocess.run([executable, "tape", tape_path, "120", "1/8"], check=True)
    verify_tape(dry, read(tape_path), 12000, 0.5, 0.5)
    custom = directory / "custom.wav"
    subprocess.run([executable, "tape", custom, "97.5", "1/8.", "65", "100"], check=True)
    verify_tape(dry, read(custom), frames("97.5", "1/8."), 0.65, 1)
    bypass = directory / "bypass.wav"
    subprocess.run([executable, "tape", bypass, "120", "1/8", "95", "0"], check=True)
    if read(bypass) != dry:
        raise ValueError("Zero wet mix changed the dry phrase")

    check_chorus(executable, directory)
    check_flanger(executable, directory)
    check_phaser(executable, directory)
    check_modulation(executable, directory)

    invalid = [("stereo", bpm, "1/8") for bpm in
               ("", "19.999", "400.001", "120.", "120.0001", "NaN", "1e2", "-120", "9" * 30)]
    invalid += [("dry", "120", "1/8"), ("ping-pong", "120", "1/8", "1/4"),
                ("stereo", "120", "1/8", "1/8.t"), ("stereo", "120", "1/0")]
    invalid += [("tape",), ("tape", "120", "1/8", "40"),
                ("tape", "120", "1/8", "96", "50"), ("tape", "120", "1/8", "20", "101"),
                ("tape", "120", "1/8", "-1", "50"), ("tape", "120", "1/8", "20", "0x")]
    invalid += [("chorus", *args.split()) for args in (
        "0 3 90 40", "501 3 90 40", "40 11 90 40", "40 3 181 40",
        "40 3 90 101", "40 3 90", "-1 0 0 0", "0.4 3 90 40")]
    invalid += [("flanger", *args.split()) for args in (
        "25 25 90 55 50", "25 20 90 -96 50", "25 20 90 96 50", "25 20 90 --1 50",
        "25 20 90 - 50", "25 20 90 55", "25 20 90 55 101", "25 20 90 x 50")]
    invalid += [("phaser", *args.split()) for args in (
        "3 30 24 90 25 50", "10 30 24 90 25 50", "4 0 24 90 25 50",
        "4 30 37 90 25 50", "4 30 24 181 25 50", "4 30 24 90 -91 50",
        "4 30 24 90 91 50", "4 30 24 90 25 101", "4 30 24 90 25")]
    invalid += [(mode, *args.split()) for mode in ("tremolo", "auto-pan") for args in (
        "square 50 100", "sine 101 100", "sine 50 0", "sine 50 -1", "sine 50",
        "triangle 40 120 1/0", "sine 50 400.001 1/8", "sine 50 1000")]
    path = directory / "invalid.wav"
    for mode, *args in invalid:
        result = subprocess.run([executable, mode, path, *args], capture_output=True)
        if result.returncode != 2 or path.exists():
            raise ValueError((mode, args, result))


def frames(bpm, note):
    modifier = {".": Fraction(3, 2), "t": Fraction(2, 3)}.get(note[-1], 1)
    beats = 4 * Fraction(note.rstrip(".t")) * modifier
    return int(48000 * 60 * beats / Fraction(bpm) + Fraction(1, 2))


def verify(dry, wet, mode, intervals):
    # With a 50/50 mix and 0.5 feedback, eliminate the internal
    # delay state using the earlier output on the source channel.
    # y[t] = dry[t]/2 + dry[t-D]/4 + y[t-D]/2.
    worst = 0
    for i, sample in enumerate(wet):
        ch = i % 2
        previous = i - 2 * (intervals[1 - ch if mode == "ping-pong" else ch])
        if mode == "ping-pong":
            previous ^= 1
        expected = dry[i] / 2
        if previous >= 0:
            expected += dry[previous] / 4 + wet[previous] / 2
        worst = max(worst, abs(sample - expected))
    print(mode, intervals, "maximum PCM16 residual", worst)
    # Each rounded PCM sample contributes at most half a code.
    if worst > 1.125:
        raise ValueError("Echo timing, routing or level mismatch")



def verify_tape(dry, output, center, feedback, wet):
    # Direct time indexing and double precision, using quantized source PCM
    # instead of the C++ generator, circular buffer and native processors.
    cutoff = 2 * math.pi * 3200 / 48000
    k = 1 - math.cos(cutoff)
    alpha = math.sqrt(k * k + 2 * k) - k
    history = [0.0] * len(dry)
    state = [0.0, 0.0]
    worst = 0
    for frame in range(len(dry) // 2):
        t = frame / 48000
        position = frame - center - 48 * math.sin(math.tau * 0.7 * t) - 4 * math.sin(math.tau * 6.1 * t)
        index = math.floor(position)
        blend = position - index
        for ch in (0, 1):
            j = 2 * index + ch
            a = history[j] if j >= 0 else 0
            b = history[j + 2] if j >= -2 else 0
            saturated = 0.24 * math.tanh((a + blend * (b - a)) / 0.24)
            state[ch] += alpha * (saturated - state[ch])
            i = 2 * frame + ch
            history[i] = dry[i] / 32768 + feedback * state[ch]
            predicted = (1 - wet) * dry[i] + wet * 32768 * state[ch]
            worst = max(worst, abs(output[i] - predicted))
    print("tape", center, "maximum PCM16 residual", worst)
    # Half a code of input quantization accumulates through a contracting
    # feedback loop. Allow output rounding and a small Float32 margin.
    if worst > 0.55 + 0.5 * ((1 - wet) + wet / (1 - feedback)):
        raise ValueError("Tape delay reference mismatch")


def check_chorus(executable, directory):
    def render(name, *settings):
        path = directory / (name + ".wav")
        subprocess.run([executable, "chorus", path, *map(str, settings)], check=True)
        return read(path)

    dry = render("chords", 40, 3, 90, 0)
    if dry[::2] != dry[1::2]:
        raise ValueError("Expected a centered dry phrase")
    for name, speed, depth, phase, wet in (("chorus", 40, 3, 90, 40),
                                          ("wide", 65, 5, 180, 45),
                                          ("center", 40, 3, 0, 40)):
        pcm = render(name) if name == "chorus" else render(name, speed, depth, phase, wet)
        worst = mid = side = 0
        for i in range(0, len(dry), 2):
            mid += ((pcm[i] + pcm[i+1]) / 2) ** 2
            side += ((pcm[i] - pcm[i+1]) / 2) ** 2
            for ch in (0, 1):
                # Direct lookup in the original PCM, independent of the C++ ring buffer.
                angle = math.tau * speed / 100 * (i // 2) / 48000 + math.radians(ch * phase)
                position = i // 2 - 720 - 48 * depth * math.sin(angle)
                start = math.floor(position)
                fraction = position - start
                a = dry[2 * start + ch] if start >= 0 else 0
                b = dry[2 * (start + 1) + ch] if start >= -1 else 0
                voice = a + fraction * (b - a)
                expected = dry[i+ch] + wet / 100 * (voice - dry[i+ch])
                worst = max(worst, abs(pcm[i+ch] - expected))
        # Input and output quantization each contribute half a code, plus Float32 rounding.
        if worst > 1.01 or (phase == 0) != (side == 0) or not mid:
            raise ValueError((name, worst, mid, side))
        print(name, "max PCM16 residual", worst, "side/mid RMS", math.sqrt(side / mid),
              "mono dB vs stereo RMS", 10 * math.log10(mid / (mid + side)))


def check_flanger(executable, directory):
    # Use the centered chord export as the input to an independent, full-history model.
    dry = read(directory / "chords.wav")
    for name, gain in (("flanger", 55), ("negative", -55)):
        path = directory / (name + ".wav")
        settings = [] if gain == 55 else ["25", "20", "90", str(gain), "50"]
        subprocess.run([executable, "flanger", path, *settings], check=True)
        pcm = read(path)
        history = [0.0] * len(dry)
        feedback = gain / 100
        worst = 0
        for i in range(0, len(dry), 2):
            angle = math.tau * 0.25 * (i // 2) / 48000
            for ch, lfo in enumerate((math.sin(angle), math.cos(angle))):
                position = i // 2 - 120 - 96 * lfo
                start = math.floor(position)
                blend = position - start
                j = 2 * start + ch
                a = history[j] if j >= 0 else 0
                b = history[j + 2] if j >= -2 else 0
                voice = a + blend * (b - a)
                history[i+ch] = (1 - abs(feedback)) * dry[i+ch] + feedback * voice
                worst = max(worst, abs(pcm[i+ch] - (dry[i+ch] + voice) / 2))
        print(name, "maximum PCM16 residual", worst)
        # Normalized feedback bounds propagated input quantization by half a code.
        if worst > 1.02 or pcm[::2] == pcm[1::2]:
            raise ValueError((name, worst))


def check_phaser(executable, directory):
    dry = read(directory / "chords.wav")
    for count, gain in ((2, 25), (4, 25), (6, -35), (8, 25)):
        path = directory / f"phaser-{count}.wav"
        args = [] if count == 4 else [str(count), "30", "24", "90", str(gain), "50"]
        subprocess.run([executable, "phaser", path, *args], check=True)
        pcm = read(path)
        # Independent direct form. Store x - a*y from the preceding sample,
        # correcting for the change in normalization between successive frames.
        error = 0
        for ch in (0, 1):
            previous = 0
            old_scale = 1
            memory = [0.0] * count
            for i in range(ch, len(dry), 2):
                angle = math.tau * 0.30 * (i // 2) / 48000 + ch * math.pi / 2
                omega = math.tau * 1000 * 2 ** (2 * math.sin(angle)) / 48000
                a = -math.cos(omega) / (1 + math.sin(omega))
                scale = math.sqrt(1 - a*a)
                ratio = scale / old_scale
                old_scale = scale
                x = ((100 - abs(gain)) * dry[i] + gain * previous) / 100
                for stage in range(count):
                    y = a * x + ratio * memory[stage]
                    memory[stage] = x - a * y
                    x = y
                previous = x
                error += (pcm[i] - (dry[i] + x) / 2) ** 2
        rms = math.sqrt(error / len(pcm))
        print("phaser", count, "PCM16 RMS residual", rms)
        # Input and output each contribute at most 0.5 code RMS. The normalized
        # all-pass cascade and feedback mix do not increase total signal energy.
        if rms > 1.01 or pcm[::2] == pcm[1::2]:
            raise ValueError((count, rms))


def check_modulation(executable, directory):
    dry = read(directory / "chords.wav")
    for mode in ("tremolo", "auto-pan"):
        pan = mode == "auto-pan"
        for suffix, args in (("", []), ("-sync", ["triangle", "85", "123.456", "1/8."]),
                             ("-dry", ["sine", "0", "50"])):
            path = directory / (mode + suffix + ".wav")
            subprocess.run([executable, mode, path, *args], check=True)
            pcm = read(path)
            if suffix == "-dry":
                if pcm != dry:
                    raise ValueError("Zero depth changed the original")
                continue
            # Use absolute time and the analytic triangle wave (arcsin of sine).
            sync = suffix == "-sync"
            hz = 123.456 / 60 / 0.75 if sync else (0.5 if pan else 4)
            depth = 0.85 if sync else (1 if pan else 0.75)
            worst = 0
            for i in range(0, len(pcm), 2):
                angle = math.tau * hz * (i // 2) / 48000
                wave = math.sin(angle) if pan else math.cos(angle)
                if sync:
                    wave = 2 * math.asin(wave) / math.pi
                if pan:
                    theta = math.acos(-depth * wave) / 2
                    gains = (math.sqrt(2) * math.cos(theta), math.sqrt(2) * math.sin(theta))
                else:
                    gains = (1 - depth * (1 - wave) / 2,) * 2
                for ch, gain in enumerate(gains):
                    worst = max(worst, abs(pcm[i+ch] - dry[i+ch] * gain))
            print(mode + suffix, "maximum PCM16 residual", worst)
            # Input rounding can be amplified by sqrt(2) at a hard pan.
            if worst > (1.22 if pan else 1.01):
                raise ValueError((mode, suffix, worst))


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        check(sys.argv[1], Path(folder))
