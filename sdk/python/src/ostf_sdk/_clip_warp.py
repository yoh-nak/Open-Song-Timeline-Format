"""Private clip timing projection. Native processing is optional and package-local."""
from array import array
from bisect import bisect_right
from fractions import Fraction
from functools import lru_cache
import math
from pathlib import Path
import sys


@lru_cache(maxsize=1)
def backend():
    suffix = {"win32": ".dll", "darwin": ".dylib"}.get(sys.platform, ".so")
    library = Path(__file__).resolve().with_name("_stretch_v1" + suffix)
    if not library.is_file():
        return None
    try:
        import ctypes as c
        process = c.CDLL(str(library)).ostf_private_stretch_132_v1
        process.argtypes = [c.c_void_p, c.c_int, c.c_int, c.c_int, c.c_int,
                            c.c_int, c.c_void_p, c.c_int, c.c_void_p]
        process.restype = c.c_int
        return process
    except (ImportError, OSError, AttributeError):
        return None


def transform(pcm, width, channels, rate, first, span, edit, at, start_frame, count, clock, require, path, budget):
    beat_at, seconds = clock
    warp = edit.get("warp", {})
    ranges = edit.get("pitchRanges", [])
    wp = path + "/warp"
    require(isinstance(warp, dict) and set(warp) <= {
        "cycleBeats", "leadingBeats", "limitBeats", "phase", "loop", "markers", "preservePitch"
    }, "unsupported", "WARP_OPTION", wp)
    require(isinstance(ranges, list) and len(ranges) <= 4096, "invalid", "PITCH_RANGES", path)
    require(warp or ranges, "invalid", "EMPTY_EDIT", path)

    def valid(n, low, high):
        return type(n) in (float, int) and math.isfinite(n) and low <= n <= high

    def beats(name):
        value = warp.get(name, 0)
        require(valid(value, 0, 2**31-1), "invalid", "BEATS", wp + "/" + name)
        return Fraction(str(value))

    cycle = beats("cycleBeats")
    require(not cycle or cycle >= Fraction(1, 1000000), "unsupported", "CYCLE_GRID", wp)
    leading = beats("leadingBeats")
    limit = beats("limitBeats")
    phase = warp.get("phase", 0)
    loop = warp.get("loop", False)
    preserve = warp.get("preservePitch", False)
    require(valid(phase, 0, 1) and type(loop) is bool and type(preserve) is bool,
            "invalid", "TIMING", wp)
    require(not (loop and limit), "unsupported", "LOOP_LIMIT", wp)
    markers = warp.get("markers", [])
    require(isinstance(markers, list) and len(markers) <= 128, "invalid", "MARKERS", wp)
    require(cycle or not (markers or preserve), "invalid", "CYCLE_REQUIRED", wp)
    x, y = [0.], [0.]
    for i, point in enumerate(markers):
        require(isinstance(point, list) and len(point) == 2 and
                all(valid(v, 0, 1) for v in point) and x[-1] < point[0] < 1 and y[-1] < point[1] < 1,
                "invalid", "MARKER_ORDER", f"{wp}/markers/{i}")
        x.append(point[0])
        y.append(point[1])
    x.append(1.)
    y.append(1.)

    def source(pos):
        if pos >= 1:
            return span
        k = bisect_right(x, pos) - 1
        return span * (y[k] + (pos-x[k]) * (y[k+1]-y[k]) / (x[k+1]-x[k]))

    edits = []
    previous = 0
    for i, item in enumerate(ranges):
        location = f"{path}/pitchRanges/{i}"
        require(isinstance(item, dict) and set(item) == {"start", "end", "semitones"},
                "invalid", "PITCH_RANGE", location)
        a, b, shift = item["start"], item["end"], item["semitones"]
        require(valid(a, previous, 1) and valid(b, 0, 1) and a < b and type(shift) is int
                and -24 <= shift <= 24, "invalid", "PITCH_RANGE", location)
        previous = b
        begin, stop = round(a * span), round(b * span)
        require(stop > begin, "unsupported", "PITCH_GRID", location)
        if shift:
            edits.append((begin, stop, shift))

    if edits or preserve:
        require(backend() is not None, "unsupported", "STRETCH_REQUIRED", path)
        require(8000 <= rate <= 192000, "unsupported", "STRETCH_RATE", path)
    budget[0] -= span * channels
    require(budget[0] >= 0, "limit", "WARP_SAMPLES", path)
    samples = array("f", (int.from_bytes(pcm[i:i+width], "little", signed=True) / (1 << (8*width-1))
                          for i in range(first*channels*width, (first+span)*channels*width, width)))

    def stretch(length, shift, offset, mapping=None):
        budget[1] -= 1
        # Bound repeated full-source stretches even if each output cycle is tiny.
        budget[2] -= channels * ((span if mapping is not None else length) + rate // 4)
        require(budget[2] >= 0, "limit", "STRETCH_SAMPLES", path)
        require(budget[1] >= 0, "limit", "STRETCH_PASSES", path)
        output = array("f", [0.]) * (length * channels)
        rc = backend()(samples.buffer_info()[0], span, channels, rate, shift, offset,
                       mapping.buffer_info()[0] if mapping is not None else None, length, output.buffer_info()[0])
        require(rc == 0, "failed", "STRETCH", path)
        return output

    if edits:
        changed = samples[:]
        for begin, stop, shift in edits:
            block = stretch(stop-begin, shift, begin)
            fade = min((stop-begin)//2, max(1, round(rate * .005)))
            for i in range(fade):
                wet = i / fade
                for frame in (i, stop-begin-1-i):
                    for c in range(channels):
                        j = frame * channels + c
                        block[j] = block[j]*wet + samples[begin*channels+j]*(1-wet)
            changed[begin*channels:stop*channels] = block
        samples = changed

    onset = at + leading
    delay = min(count, max(0, int(seconds(onset)*rate + Fraction(1, 2)) - start_frame))
    length = count-delay
    if limit:
        length = min(length, max(0, int(seconds(onset+limit)*rate + Fraction(1, 2))-start_frame-delay))
    result = array("f", [0.]) * (count * channels)
    start = float(onset)
    period = float(cycle)
    rendered = 0
    if preserve:
        # Each cycle is independent. Stop the analysis window at the actual edit boundary.
        origin = onset - Fraction(str(phase)) * cycle
        if loop and phase == 1:
            origin += cycle
        t0 = seconds(onset)
        while rendered < length:
            stop = min(length, int((seconds(origin+cycle)-t0)*rate + Fraction(1, 2)))
            if stop == rendered and not loop and phase == 1:
                break
            require(stop > rendered, "unsupported", "CYCLE_GRID", wp)
            base, zero = float(origin), float(t0)
            mapping = array("d", (source(max(0., (beat_at(zero+i/rate)-base)/period))
                                  for i in range(rendered, stop+1)))
            block = stretch(stop-rendered, 0, 0, mapping)
            result[(delay+rendered)*channels:(delay+stop)*channels] = block
            rendered = stop
            if not loop:
                break
            origin += cycle
    else:
        for i in range(length):
            pos = (max(0., beat_at((start_frame+delay+i)/rate)-start) / period if cycle else i/span) + phase
            if loop:
                pos %= 1
            if pos >= 1:
                break
            frame = source(pos)
            a = min(span-1, int(frame))
            b = min(span-1, a+1)
            for c in range(channels):
                v = samples[a*channels+c]
                result[(delay+i)*channels+c] = v + (samples[b*channels+c]-v) * (frame-a)
            rendered += 1
    return result, dict(leadingFrames=delay, paddedFrames=count-delay-rendered, pitchRanges=len(edits),
                        pitchPreserved=preserve, nativeStretch=bool(edits or preserve))
