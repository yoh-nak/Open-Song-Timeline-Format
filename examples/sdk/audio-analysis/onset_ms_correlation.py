# SPDX-License-Identifier: MIT
"""Zero-lag stereo correlation in the local bands used by fold_down."""
from copy import copy
import json
import math
import random

from onset_odd_bands import LONG, OFFSET, ORDERS, RATE, REVERSE, ROOTS, WINDOW, windowed_fft
from onset_ms_delay import fold_down
from onset_ms_gain import AMPLITUDE


def _check_rate(sample_rate):
    if type(sample_rate) is not int or sample_rate not in (44100, 48000):
        raise ValueError("Expected 44100 or 48000 Hz")


def _band_bins(order, hz, sample_rate):
    center = round(order * hz * LONG / sample_rate)
    return center, [center + d + j for d in (-OFFSET, OFFSET) for j in (-1, 0, 1)]


def stereo_measurement(row):
    """Describe the source clock and actual FFT bins of a local or pooled result."""
    try:
        rate, hz = row["sampleRate"], row["candidateHz"]
        start, end = row["frames"]
        count, available = row["historyWindows"], row["availableAtFrame"]
        orders = tuple(b["order"] for b in row["bands"])
    except (KeyError, TypeError, ValueError) as exc:
        raise ValueError("Expected a stereo correlation result") from exc
    _check_rate(rate)
    if (type(hz) not in (int, float) or not 330 <= hz <= 700 or orders != ORDERS
            or any(type(v) is not int for v in (start, end, count, available))
            or start < 0 or count < 1 or end - start != count * LONG or available != end):
        raise ValueError("Inconsistent stereo measurement geometry")

    bands = []
    for order in ORDERS:
        center, bins = _band_bins(order, hz, rate)
        bands.append(dict(order=order, targetHz=order * hz, centerBin=center,
                          centerHz=center * rate / LONG, bins=bins,
                          frequenciesHz=[i * rate / LONG for i in bins]))
    return dict(sampleRate=rate, candidateHz=hz, window="periodicHann", windowFrames=LONG,
                hopFrames=LONG, windowSeconds=LONG / rate, binSpacingHz=rate / LONG,
                frames=[start, end], historyWindows=count, durationSeconds=(end - start) / rate,
                availableAtFrame=available, bands=bands)


def local_stereo(left, right, start, hz, *, min_power=0.0, sample_rate=RATE):
    """Measure one window. Apply the correlation floor to each channel separately."""
    _check_rate(sample_rate)
    stats = _measure(left, right, start, hz, sample_rate)
    return _report(stats, start, 1, hz, min_power, sample_rate)


def _measure(left, right, start, hz, sample_rate):
    if (type(start) is not int or start < 0 or not 330 <= hz <= 700
            or any(len(x) != LONG or not all(map(math.isfinite, x)) for x in (left, right))):
        raise ValueError("Expected a source frame, 330–700 Hz and two finite 2048-frame windows")
    spectra = [windowed_fft(x, 0, WINDOW, REVERSE, ROOTS) for x in (left, right)]
    # Two equal-weight three-bin neighborhoods. DC is omitted by windowed_fft.
    scale = 1 / (LONG * LONG * .375)
    mid, side, details = [], [], []
    for order in ORDERS:
        _, bins = _band_bins(order, hz, sample_rate)
        a, b = [[spectrum[i - 1] for i in bins] for spectrum in spectra]
        pl, pr = [scale * math.fsum(abs(z)**2 for z in channel) for channel in (a, b)]
        if not math.isfinite(pl + pr):
            raise ValueError("Nonfinite band power")
        mid.append(scale / 2 * math.fsum(abs(x + y)**2 for x, y in zip(a, b)))
        side.append(scale / 2 * math.fsum(abs(x - y)**2 for x, y in zip(a, b)))
        # Direct cross-products avoid subtracting nearly equal M/S powers.
        cross = scale * math.fsum((x * y.conjugate()).real for x, y in zip(a, b))
        details.append((pl, pr, cross))

    return [(*item, m, s) for item, m, s in zip(details, mid, side, strict=True)]


def _report(stats, start, count, hz, min_power, sample_rate):
    end = start + count * LONG
    mid, side = [v[3] for v in stats], [v[4] for v in stats]
    row = dict(frames=[start, end], availableAtFrame=end,
               historyWindows=count, power={"M": {"single": mid}, "S": {"single": side}})
    if min_power is None:
        raise ValueError("Expected a nonnegative power floor")
    result = fold_down(row, min_power=min_power)
    result.update(sampleRate=sample_rate, candidateHz=hz)
    for band, (pl, pr, cross, _, _) in zip(result["bands"], stats, strict=True):
        weak = min(pl, pr)
        state = "silentChannel" if not weak else "belowFloor" if weak < min_power else "measured"
        rho = None
        if state == "measured":
            rho = max(-1., min(1., cross / math.sqrt(pl) / math.sqrt(pr)))
        band.update(leftPower=pl, rightPower=pr, correlation=rho, correlationStatus=state)
    return result


def _duration_plan(duration_ms, rate):
    """Nearest whole windows, exact ties upward, at least one window."""
    if (type(duration_ms) not in (int, float) or duration_ms <= 0
            or (type(duration_ms) is float and not math.isfinite(duration_ms))):
        raise ValueError("Expected a finite positive duration in milliseconds")
    numerator, denominator = duration_ms.as_integer_ratio()
    unit = LONG * 1000 * denominator
    count, remainder = divmod(numerator * rate, unit)
    count = max(1, count + (2 * remainder >= unit))
    frames = count * LONG
    try:
        span = frames * 1000 / rate
    except OverflowError as exc:
        raise ValueError("Duration outside numeric range") from exc
    error = (frames * 1000 * denominator - numerator * rate) / (rate * denominator)
    return count, dict(requestedMs=duration_ms, plannedMs=span, plannedFrames=frames,
                       roundingErrorMs=error)


class RollingStereo:
    """Trailing, equally long windows. Keep band statistics only, never PCM."""

    def __init__(self, hz, windows=None, *, duration_ms=None, min_power=0.0, sample_rate=RATE):
        _check_rate(sample_rate)
        self._plan = None
        if duration_ms is not None:
            if windows is not None:
                raise ValueError("Choose either windows or duration_ms")
            windows, self._plan = _duration_plan(duration_ms, sample_rate)
        if type(windows) is not int or windows < 1 or not 330 <= hz <= 700:
            raise ValueError("Expected a positive window count and 330–700 Hz")
        if type(min_power) not in (int, float) or not math.isfinite(min_power) or min_power < 0:
            raise ValueError("Expected a finite nonnegative power floor")
        self._rate = sample_rate
        self._hz = hz
        self._windows = windows
        self._floor = min_power
        self.reset()

    def reset(self):
        self._history = []
        self._next = None

    def process(self, left, right, start):
        if self._next is not None and start != self._next:
            raise ValueError("Reset before a discontinuity")
        stats = _measure(left, right, start, self._hz, self._rate)
        history = (self._history + [stats])[-self._windows:]
        n = len(history)
        # Re-sum the retained windows to avoid subtractive drift after eviction.
        pooled = [tuple(math.fsum(values) / n for values in zip(*band, strict=True))
                  for band in zip(*history, strict=True)]
        end = start + LONG
        result = _report(pooled, end - n * LONG, n, self._hz, self._floor, self._rate)
        result.update(method="pooled", requestedWindows=self._windows)
        if self._plan is not None:
            result.update(self._plan, measuredMs=n * LONG * 1000 / self._rate,
                          historyComplete=n == self._windows)
        self._history = history
        self._next = end
        return result


class RollingStereoBlocks:
    """Collect contiguous planar stereo blocks without padding incomplete windows."""

    def __init__(self, hz, windows=None, *, duration_ms=None, min_power=0.0, sample_rate=RATE):
        self._meter = RollingStereo(hz, windows, duration_ms=duration_ms,
                                    min_power=min_power, sample_rate=sample_rate)
        self._left = []
        self._right = []
        self._next = None

    def pending_frames(self):
        """Return the unanalysed source range without discarding it."""
        return [self._next - len(self._left), self._next] if self._left else None

    def reset(self):
        pending = self.pending_frames()
        self._meter.reset()
        self._left.clear()
        self._right.clear()
        self._next = None
        return pending

    def process(self, left, right, start):
        if type(start) is not int or start < 0:
            raise ValueError("Expected a nonnegative source frame")
        if self._next is not None and start != self._next:
            raise ValueError("Reset before a discontinuity")
        left, right = list(left), list(right)
        if len(left) != len(right) or not all(map(math.isfinite, left)) or not all(map(math.isfinite, right)):
            raise ValueError("Expected equal-length finite stereo blocks")
        if not left:
            return []

        count = len(self._left) + len(left)
        if count < LONG:
            self._left.extend(left)
            self._right.extend(right)
            self._next = start + len(left)
            return []

        # RollingStereo replaces its history on every update. Stage all windows
        # on a shallow copy so a later overflow cannot commit a partial block.
        meter = copy(self._meter)
        base = start - len(self._left)
        a, b = self._left + left, self._right + right
        end = count - count % LONG
        rows = [meter.process(a[i:i+LONG], b[i:i+LONG], base+i)
                for i in range(0, end, LONG)]
        self._left, self._right = a[end:], b[end:]
        self._meter = meter
        self._next = base + count
        return rows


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
