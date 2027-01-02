# SPDX-License-Identifier: MIT
"""Source-frame transitions for rolling stereo correlation alerts."""
from collections import deque

from onset_ms_alerts import CorrelationAlert, ZERO
from onset_ms_correlation import LONG, ORDERS, RATE, RollingStereoBlocks


class StereoAlertBlocks:
    """One source and clock per instance, one independent gate per band."""

    def __init__(self, source_id, hz, count, *, windows=None, duration_ms=None,
                 sample_rate=RATE, min_power=0., enter=-ZERO, release=-ZERO):
        if not isinstance(source_id, str) or not source_id.strip():
            raise ValueError("Expected a nonempty source ID")
        self._meter = RollingStereoBlocks(hz, windows, duration_ms=duration_ms,
                                          sample_rate=sample_rate, min_power=min_power)
        self._gates = {o: CorrelationAlert(count, enter=enter, release=release)
                       for o in ORDERS}
        self._settings = dict(sourceId=source_id, sampleRate=sample_rate, candidateHz=hz,
                              consecutive=count, enter=enter, release=release,
                              minPower=min_power, windows=windows, durationMs=duration_ms)
        self._recent = deque(maxlen=count)
        self._active = {}

    def _snapshot(self):
        return [dict(order=o, firstReadingFrames=list(first), activatedAtFrame=at)
                for o, (first, at) in sorted(self._active.items())]

    def process(self, left, right, start):
        rows = self._meter.process(left, right, start)
        transitions = []
        for row in rows:
            self._recent.append(tuple(row["frames"]))
            at = row["availableAtFrame"]
            for band in row["bands"]:
                order = band["order"]
                value = band["correlation"]
                active = self._gates[order].update(value)
                if active == (order in self._active):
                    continue
                if active:
                    # The oldest of the last count readings began this run.
                    first, activated = self._recent[0], at
                    self._active[order] = first, activated
                    kind = "enter"
                else:
                    first, activated = self._active.pop(order)
                    kind = "unavailable" if value is None else "release"
                transitions.append(dict(order=order, kind=kind, atFrame=at,
                                        firstReadingFrames=list(first),
                                        activatedAtFrame=activated, frames=list(row["frames"]),
                                        correlation=value, status=band["correlationStatus"]))
        return dict(self._settings, transitions=transitions, active=self._snapshot(),
                    pendingFrames=self._meter.pending_frames(),
                    processedFrames=[rows[0]["frames"][1] - LONG, rows[-1]["frames"][1]]
                    if rows else None)

    def reset(self):
        """Report unfinished alerts separately from measured release events."""
        result = dict(self._settings, interrupted=self._snapshot(),
                      pendingFrames=self._meter.reset())
        for gate in self._gates.values():
            gate.reset()
        self._active.clear()
        self._recent.clear()
        return result
