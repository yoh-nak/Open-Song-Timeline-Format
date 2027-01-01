# SPDX-License-Identifier: MIT
"""Zero-lag stereo correlation in the local bands used by fold_down."""
import json
import math
import random

from onset_odd_bands import LONG, OFFSET, ORDERS, RATE, REVERSE, ROOTS, WINDOW, windowed_fft
from onset_ms_delay import fold_down
from onset_ms_gain import AMPLITUDE


def local_stereo(left, right, start, hz, *, min_power=0.0):
    """Measure one window. Apply the correlation floor to each channel separately."""
    if (type(start) is not int or start < 0 or not 330 <= hz <= 700
            or any(len(x) != LONG or not all(map(math.isfinite, x)) for x in (left, right))):
        raise ValueError("Expected a source frame, 330–700 Hz and two finite 2048-frame windows")
    spectra = [windowed_fft(x, 0, WINDOW, REVERSE, ROOTS) for x in (left, right)]
    # Two equal-weight three-bin neighborhoods. DC is omitted by windowed_fft.
    scale = 1 / (LONG * LONG * .375)
    mid, side, details = [], [], []
    for order in ORDERS:
        k = round(order * hz * LONG / RATE)
        indexes = [k + d + j - 1 for d in (-OFFSET, OFFSET) for j in (-1, 0, 1)]
        a, b = [[bins[i] for i in indexes] for bins in spectra]
        pl, pr = [scale * math.fsum(abs(z)**2 for z in channel) for channel in (a, b)]
        if not math.isfinite(pl + pr):
            raise ValueError("Nonfinite band power")
        mid.append(scale / 2 * math.fsum(abs(x + y)**2 for x, y in zip(a, b)))
        side.append(scale / 2 * math.fsum(abs(x - y)**2 for x, y in zip(a, b)))
        # Direct cross-products avoid subtracting nearly equal M/S powers.
        cross = scale * math.fsum((x * y.conjugate()).real for x, y in zip(a, b))
        details.append((pl, pr, cross))

    row = dict(frames=[start, start + LONG], availableAtFrame=start + LONG,
               historyWindows=1, power={"M": {"single": mid}, "S": {"single": side}})
    if min_power is None:
        raise ValueError("Expected a nonnegative power floor")
    result = fold_down(row, min_power=min_power)
    result.update(sampleRate=RATE, candidateHz=hz)
    for band, (pl, pr, cross) in zip(result["bands"], details, strict=True):
        weak = min(pl, pr)
        state = "silentChannel" if not weak else "belowFloor" if weak < min_power else "measured"
        rho = None
        if state == "measured":
            rho = max(-1., min(1., cross / math.sqrt(pl) / math.sqrt(pr)))
        band.update(leftPower=pl, rightPower=pr, correlation=rho, correlationStatus=state)
    return result


def matched(seed):
    rng = random.Random(seed)

    def draw():
        samples = [rng.uniform(-1, 1) for _ in range(LONG)]
        gain = .25 / math.sqrt(math.fsum(x*x for x in samples) / LONG)
        return [gain*x for x in samples]

    x, y = draw(), draw()
    # Swap the pair to keep pooled channel powers identical across conditions.
    for a, b in ((x, y), (y, x)):
        yield "shared", a, a
        yield "independent", a, b
        yield "inverted", a, [-v for v in a]


def comparison():
    tone = [AMPLITUDE * math.cos(math.tau * 64 * i / LONG) for i in range(LONG)]
    groups = {}
    for seed in range(8130, 8146):
        for mode, a, b in matched(seed):
            # Both polarities cancel the finite-sample tone/noise cross term.
            for sign in (0, 1, -1):
                mixed = sign != 0
                l = [x+sign*t for x, t in zip(a, tone)] if mixed else a
                r = [x-sign*t for x, t in zip(b, tone)] if mixed else b
                band = local_stereo(l, r, 9000, 20 * RATE / LONG)["bands"][1]
                groups.setdefault((mode, mixed), []).append(band)
    for (mode, mixed), rows in groups.items():
        power = math.fsum(b["channelMeanPower"] for b in rows)
        yield dict(mode=mode, invertedTone=mixed, windows=len(rows),
                   meanPower=power / len(rows),
                   meanCorrelation=math.fsum(b["correlation"] for b in rows) / len(rows),
                   pooledRetained=math.fsum(b["monoPower"] for b in rows) / power)


if __name__ == "__main__":
    for result in comparison():
        print(json.dumps(result, allow_nan=False))
