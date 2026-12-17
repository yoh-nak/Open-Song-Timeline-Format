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
    check_reverb(executable, directory)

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
    invalid += [("room", *args.split()) for args in (
        "201 90 9 100 40", "8 19 9 100 40", "8 601 9 100 40", "8 90 0 100 40",
        "8 90 21 100 40", "8 90 9 101 40", "8 90 9 100 101", "8 90 9 100")]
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


def check_reverb(executable, directory):
    def render(name, mode, frames, *settings):
        path = directory / (name + ".wav")
        subprocess.run([executable, mode, path, *map(str, settings)], check=True)
        with wave.open(str(path), "rb") as stream:
            if stream.getparams()[:4] != (2, 2, 48000, frames):
                raise ValueError(stream.getparams())
            pcm = array("h", stream.readframes(frames))
            if sys.byteorder != "little":
                pcm.byteswap()
            if len(pcm) != 2 * frames or max(map(abs, pcm)) >= 32767:
                raise ValueError("Clipped or incomplete reverb")
            return pcm

    def decay(pcm):
        # Reverse-integrate stereo energy. Extrapolate a 60 dB decay from
        # the -5 and -25 dB crossings, without claiming a room measurement.
        energy = [l*l + r*r for l, r in zip(pcm[::2], pcm[1::2])]
        total = 0
        for i in reversed(range(len(energy))):
            total += energy[i]
            energy[i] = total
        def crossing(db):
            threshold = total * 10 ** (db / 10)
            return next(i for i, e in enumerate(energy) if e <= threshold)
        return 3 * (crossing(-25) - crossing(-5)) / 48000

    def early_windows(pcm, pre):
        # Count 1 ms windows reaching -60 dBFS in either channel after pre-delay.
        return sum(max(map(abs, pcm[i:i+96])) >= 33
                   for i in range(2*pre, 2*pre + 50*96, 96))

    estimates = []
    counts = []
    for mode, pre, spacing, tail in (("room", 384, 73, 67200), ("hall", 1680, 197, 168000)):
        ir = render(mode + "-ir", mode + "-ir", tail)
        if any(ir[:2*pre]) or ir[2*pre] != 5243 or ir[2*(pre+2*spacing)+1] != 3441:
            raise ValueError("Wrong pre-delay or early reflection")
        estimate = decay(ir)
        estimates.append(estimate)
        counts.append(early_windows(ir, pre))
        phrase = render(mode, mode, 288000 + tail)
        if not any(phrase[2*192000:2*201600]):
            raise ValueError("Missing reverberation after the last note")
        print(mode, "first return", pre, "frames, estimated decay", estimate, "s")
    if not 0 < estimates[0] < estimates[1]:
        raise ValueError(estimates)
    plate = render("plate-ir", "plate-ir", 129600)
    pre = 720
    if any(plate[:2*pre]):
        raise ValueError("Unexpected plate signal before pre-delay")
    # Compare the first 743 frames before feedback-line returns with a
    # convolution of the six all-pass impulse responses on each side.
    for ch, lengths in enumerate(((17, 31, 53, 83, 137, 211), (19, 37, 59, 97, 149, 223))):
        response = [16384 * (0.8 if ch == 0 else 0.2) * 0.45] + [0.0] * 742
        for delay in lengths:
            result = [-0.65 * v for v in response]
            for offset in range(delay, len(response), delay):
                gain = (1 - 0.65**2) * 0.65**(offset // delay - 1)
                for j in range(offset, len(response)):
                    result[j] += gain * response[j-offset]
            response = result
        if max(abs(x - plate[2*(pre+j)+ch]) for j, x in enumerate(response)) > 0.51:
            raise ValueError("Plate diffuser impulse mismatch")
    counts.append(early_windows(plate, pre))
    seconds = decay(plate)
    print("room/hall/plate active windows", counts, "plate estimated decay", seconds, "s")
    if counts[2] <= max(counts[:2]) or not 0.5 < seconds < 3:
        raise ValueError("Unexpected plate density or decay")
    phrase = render("plate", "plate", 288000 + 129600)
    if not any(phrase[2*192000:2*201600]):
        raise ValueError("Missing plate tail")
    narrow = render("narrow-plate", "plate-ir", 129600, 0, 220, 12, 0, 100)
    if narrow[::2] != narrow[1::2] or not narrow[0]:
        raise ValueError("Plate width or zero pre-delay mismatch")
    dark = render("dark-ir", "room-ir", 67200, 8, 90, 1, 100, 100)
    bright = render("bright-ir", "room-ir", 67200, 8, 90, 20, 100, 100)
    longer = render("long-ir", "room-ir", 120000, 8, 200, 9, 100, 100)

    def brightness(pcm):
        # First-difference energy relative to signal energy, after early taps.
        x = pcm[2*4800::2]
        return sum((a-b)**2 for a, b in zip(x, x[1:])) / sum(a*a for a in x)

    if not brightness(dark) < brightness(bright) or decay(longer) <= estimates[0]:
        raise ValueError("Damping or decay control did not change the tail as expected")
    mono = render("mono-ir", "room-ir", 67200, 0, 90, 9, 0, 100)
    if mono[::2] != mono[1::2] or not mono[0]:
        raise ValueError("Zero width must center the wet return")
    bypass = render("room-bypass", "room", 355200, 8, 90, 9, 100, 0)
    if bypass[:576000] != read(directory / "dry.wav") or any(bypass[576000:]):
        raise ValueError("Zero wet changed source or introduced a tail")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        check(sys.argv[1], Path(folder))
