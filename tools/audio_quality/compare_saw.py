"""Compare saw DLLs. Run from a directory containing before/ and after/ builds."""
from pathlib import Path
import math
import struct
import subprocess
import sys

CASES = {32000: (69, 110, 112, 115, 119, 123, 127),
         44100: (69, 116, 118, 121, 124, 127),
         48000: (69, 117, 119, 122, 125, 127),
         96000: (69, 127)}
N = 16384


def capture():
    sys.path.insert(0, str(Path.cwd()))
    from automation import dll, render
    with open("saw.f32", "wb") as out:
        for rate, notes in CASES.items():
            s = dll.ostf_synth_create(rate, 1)
            if not s:
                raise RuntimeError(rate)
            try:
                for note in notes:
                    events = [(0, 176, 10, 0), (0, 176, 74, 127), (0, 144, note, 127)]
                    left, right = render(s, events, N+2048, 257)
                    if any(right) or not all(map(math.isfinite, left)):
                        raise ValueError((rate, note))
                    out.write(struct.pack(f"<{N}f", *left[-N:]))
                # Bend through the blend region and a partial cutoff.
                moves = [(0, 144, notes[1], 127), (300, 224, 127, 127),
                         (1400, 224, 0, 0), (2800, 224, 0, 64)]
                ref = render(s, moves, 4096, 4096)
                if ref != render(s, moves, 4096, 63):
                    raise ValueError("Bend depends on render block size")
            finally:
                dll.ostf_synth_destroy(s)


def level(signal, frequency):
    # Hann-windowed projection at a frequency in cycles per sample.
    step = math.tau*frequency
    return math.hypot(*(math.fsum(x*fn(step*i) for i, x in enumerate(signal))
                        for fn in (math.sin, math.cos)))


def residual(x, f, order):
    # Apply identical FIR notches to each build. The remaining energy is
    # frequency weighted, not an estimate of unweighted total alias power.
    for harmonic in range(1, order):
        c = 2*math.cos(math.tau*f*harmonic)
        x = [a-c*b+d for a, b, d in zip(x, x[1:], x[2:])]
    return math.sqrt(math.fsum(v*v for v in x)/len(x))


def compare():
    for folder in ("before", "after"):
        subprocess.run([sys.executable, "-B", str(Path(__file__).resolve()), "--capture"],
                       cwd=folder, check=True)
    window = [.5-.5*math.cos(math.tau*i/N) for i in range(N)]
    print("Hz MIDI harmonic folded_Hz old_dBc new_dBc reduction_dB fundamental_delta_dB residual_drop_dB")
    with open("before/saw.f32", "rb") as old, open("after/saw.f32", "rb") as new:
        for rate, notes in CASES.items():
            for note in notes:
                a, b = old.read(4*N), new.read(4*N)
                f = 440*2**((note-69)/12)/rate
                if f <= .125:
                    if a != b or len(a) != 4*N:
                        raise ValueError("Low-register PCM changed")
                    continue
                order = math.floor(.5/f)+1
                folded = 1-order*f
                levels, peaks, rms = [], [], []
                for raw in (a, b):
                    pcm = struct.unpack(f"<{N}f", raw)
                    rms.append(residual(pcm, f, order))
                    y = [x*w for x, w in zip(pcm, window)]
                    peaks.append(level(y, f))
                    levels.append(20*math.log10(level(y, folded)/peaks[-1]))
                change = 20*math.log10(peaks[1]/peaks[0])
                reduction = levels[0]-levels[1]
                drop = 20*math.log10(rms[0]/rms[1])
                print(rate, note, order, round(folded*rate, 2),
                      *(round(x, 5) for x in (*levels, reduction, change, drop)))
                if drop < (30 if f >= .16 else .1) or abs(change) > .01 or reduction < (40 if f >= .16 else .1):
                    raise ValueError((rate, note, reduction, change))


if __name__ == "__main__":
    capture() if sys.argv[1:] == ["--capture"] else compare()
