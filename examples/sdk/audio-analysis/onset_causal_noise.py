# SPDX-License-Identifier: MIT
"""Check causal local noise estimates at known upward and downward steps."""
import argparse
from collections import deque
from copy import deepcopy
import json
import math
from pathlib import Path
import random
from statistics import median, stdev

from onset_local_noise import (COLORS, FREQUENCIES, LONG, OFFSET, ORDERS, PEAK, RATE,
                               REPEATS, SEED, error_db, estimate)

METHODS = ("single","trailing","ema")
PLATEAU = 20
SNR = (40,20,40)
TOLERANCE = 3
RUN = 3


class Tracker:
    """One contiguous 44.1 kHz mono stream at one candidate frequency."""

    def __init__(self,hz):
        if not 330 <= hz <= 700:
            raise ValueError("Candidate out of range")
        self._hz = hz
        self.reset()

    def reset(self):
        self._history = deque(maxlen=2)
        self._ema = None
        self._next = None

    def process(self,samples,start):
        if self._next is not None and start != self._next:
            raise ValueError("Reset before a discontinuity")
        obs = estimate(samples,start,self._hz)
        current = tuple(b["power"] for b in obs["local"])
        if not all(map(math.isfinite,current)):
            raise ValueError("Invalid power")
        n = len(self._history)+1
        trailing = tuple(math.fsum(v/n for v in values)
                         for values in zip(*self._history,current))
        ema = current if self._ema is None else tuple(
            x/2+y/2 for x,y in zip(current,self._ema))
        self._history.append(current)
        self._ema = ema
        self._next = start+LONG
        return dict(frames=obs["frames"],availableAtFrame=self._next,historyWindows=n,
                    power=dict(single=current,trailing=trailing,ema=ema))


class BlockTracker:
    """Buffer arbitrary contiguous blocks for Tracker, anchored at the first frame."""

    def __init__(self, hz):
        self._tracker = Tracker(hz)
        self._tail = []
        self._next = None

    def reset(self):
        """Return the unprocessed half-open range, then forget position and history."""
        pending = [self._next - len(self._tail), self._next] if self._tail else None
        self._tail = []
        self._next = None
        self._tracker.reset()
        return pending

    def process(self, samples, start):
        prepared = self._prepare(list(samples), start)
        self._commit(prepared, start)
        return prepared[0]

    def _prepare(self, block, start):
        if type(start) is not int or start < 0:
            raise ValueError("Expected a nonnegative source frame")
        if self._next is not None and self._next != start:
            raise ValueError("Reset before a discontinuity")
        if not all(math.isfinite(x) for x in block):
            raise ValueError("Expected finite samples")
        if len(self._tail) + len(block) < LONG:
            return [], None, block, len(block)

        # Commit only after every window succeeds, including late power overflows.
        tracker = deepcopy(self._tracker)
        data = self._tail + block
        base = start - len(self._tail)
        end = len(data) // LONG * LONG
        rows = [tracker.process(data[i:i + LONG], base + i)
                for i in range(0, end, LONG)]
        return rows, tracker, data[end:], len(block)

    def _commit(self, prepared, start):
        _, tracker, tail, count = prepared
        if not count:
            return
        if tracker is None:
            self._tail.extend(tail)
        else:
            self._tracker = tracker
            self._tail = tail
        self._next = start + count


class StereoBlockTracker:
    """Planar L/R, one source clock and candidate, independent noise histories."""

    def __init__(self, hz, *, basis="LR"):
        if basis not in ("LR", "MS"):
            raise ValueError("Expected LR or MS")
        self._basis = basis
        self._left = BlockTracker(hz)
        self._right = BlockTracker(hz)

    def reset(self):
        pending = self._left.reset()
        self._right.reset()
        return pending

    def process(self, left, right, start):
        left, right = list(left), list(right)
        if len(left) != len(right):
            raise ValueError("Expected equal left and right frame counts")
        if self._basis == "MS":
            # Preserve total power. Mixing after power estimation would lose phase.
            root = math.sqrt(2)
            left, right = ([(l + r) / root for l, r in zip(left, right)],
                           [(l - r) / root for l, r in zip(left, right)])
        # Neither side advances if the other fails validation or estimation.
        a = self._left._prepare(left, start)
        b = self._right._prepare(right, start)
        rows = [dict(frames=lrow["frames"], availableAtFrame=lrow["availableAtFrame"],
                     historyWindows=lrow["historyWindows"],
                     power={self._basis[0]: lrow["power"], self._basis[1]: rrow["power"]})
                for lrow, rrow in zip(a[0], b[0], strict=True)]
        self._left._commit(a, start)
        self._right._commit(b, start)
        return rows


def expected_power(k,variance,color):
    """Expected three-bin power for white or circularly differenced white noise."""
    if color=="white":
        return 6*variance/LONG
    if color!="difference":
        raise ValueError("Unknown noise shape")
    # The periodic Hann mixes the central DFT bin and its two neighbors.
    def shape(j):
        return 1-math.cos(math.tau*j/LONG)
    return 2*variance/LONG*sum((shape(j-1)+4*shape(j)+shape(j+1))/6
                               for j in range(k-1,k+2))


def confirmation(errors):
    """Frames through the end of the third consecutive in-tolerance window."""
    count = 0
    for i,e in enumerate(errors,1):
        count = count+1 if e is not None and abs(e)<=TOLERANCE else 0
        if count==RUN:
            return i*LONG
    return None


def trial(hz,index,color):
    rng = random.Random(SEED+index)
    phase = math.tau*rng.random()
    tracker = Tracker(hz)
    bins = [round(o*hz*LONG/RATE) for o in ORDERS]
    rows = []
    for i in range(PLATEAU*len(SNR)):
        start = i*LONG
        snr = SNR[i//PLATEAU]
        sigma = PEAK/math.sqrt(2)*10**(-snr/20)
        white = [math.sqrt(3)*sigma*(2*rng.random()-1) for _ in range(LONG)]
        noise = white if color=="white" else [(x-white[j-1])/math.sqrt(2)
                                              for j,x in enumerate(white)]
        mixture = [x+PEAK*math.cos(phase+math.tau*2*hz*(start+j)/RATE)
                   for j,x in enumerate(noise)]
        result = tracker.process(mixture,start)
        result["referencePower"] = [expected_power(k,sigma*sigma,color) for k in bins]
        rows.append(result)
    return dict(hz=hz,trial=index,bins=bins,windows=rows)


def metrics(trials):
    results = {}
    for method in METHODS:
        stages = {}
        for stage,name in enumerate(("initial","rise","fall")):
            delays,spread,bias = [],[],[]
            for t in trials:
                rows = t["windows"][stage*PLATEAU:(stage+1)*PLATEAU]
                for j in range(len(ORDERS)):
                    errors = [error_db(w["power"][method][j],w["referencePower"][j]) for w in rows]
                    if stage:
                        delays.append(confirmation(errors))
                    steady = [e for e in errors[-10:] if e is not None]
                    if len(steady)==10:
                        spread.append(stdev(steady))
                        bias.extend(steady)
            hits = sorted(d for d in delays if d is not None)
            stages[name] = dict(confirmed=len(hits),unconfirmed=len(delays)-len(hits),
                medianFrames=median(hits) if hits else None,
                p90Frames=hits[math.ceil(0.9*len(hits))-1] if hits else None,
                steadyCount=len(spread),medianSteadyStdDb=median(spread) if spread else None,
                medianSignedDb=median(bias) if bias else None)
        results[method] = stages
    return results


def study():
    groups = {}
    for color in COLORS:
        trials = [trial(hz,i,color) for hz in FREQUENCIES for i in range(REPEATS)]
        groups[color] = dict(trials=trials,metrics=metrics(trials))
        print(color,groups[color]["metrics"],flush=True)
    return dict(contract="onset-causal-noise/1",sampleRateHz=RATE,channels=1,
                frames=[0,PLATEAU*len(SNR)*LONG],unprocessed=[],lookaheadFrames=0,
                windowFrames=LONG,hopFrames=LONG,window="periodic Hann",bandBins=3,
                sideOffsetBins=OFFSET,orders=list(ORDERS),seed=SEED,repeats=REPEATS,
                secondHarmonicPeak=PEAK,unit="linear mean square",snrDb=list(SNR),
                plateauWindows=PLATEAU,toleranceDb=TOLERANCE,confirmationWindows=RUN,
                confidence=None,groups=groups)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output",type=Path)
    args = parser.parse_args()
    report = study()
    with args.output.open("x",encoding="utf8") as out:
        json.dump(report,out,allow_nan=False,indent=2)
        out.write("\n")
