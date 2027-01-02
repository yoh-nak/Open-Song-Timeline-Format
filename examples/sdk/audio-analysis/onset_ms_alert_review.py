# SPDX-License-Identifier: MIT
"""Read-only audition ranges for completed and interrupted stereo alerts."""
from onset_ms_alert_frames import StereoAlertBlocks
from onset_ms_correlation import LONG


def _interval(row, alert, end, reason, decision=None):
    first = alert["firstReadingFrames"]
    return dict(sourceId=row["sourceId"], sampleRate=row["sampleRate"],
                candidateHz=row["candidateHz"], order=alert["order"],
                reviewFrames=[first[0], end], firstReadingFrames=list(first),
                activatedAtFrame=alert["activatedAtFrame"], endReason=reason,
                endDecisionFrame=decision["atFrame"] if decision else None,
                endReadingFrames=list(decision["frames"]) if decision else None,
                endCorrelation=decision["correlation"] if decision else None)


class StereoAlertReview:
    """Wrap the event meter without storing completed intervals or editing audio."""

    def __init__(self, source_id, hz, count, **settings):
        self._alerts = StereoAlertBlocks(source_id, hz, count, **settings)
        self._processed_end = None

    def process(self, left, right, start):
        row = self._alerts.process(left, right, start)
        if row["processedFrames"] is not None:
            self._processed_end = row["processedFrames"][1]
        intervals = []
        for event in row["transitions"]:
            if event["kind"] == "enter":
                continue
            reason = "release" if event["kind"] == "release" else event["status"]
            # Exclude only the new hop that ended the alert. A pooled reading
            # can overlap earlier evidence, including the confirmation itself.
            end = event["atFrame"] - LONG
            intervals.append(_interval(row, event, end, reason, event))
        return dict(row, intervals=intervals)

    def reset(self, reason):
        if reason not in ("seek", "stop"):
            raise ValueError("Expected seek or stop")
        row = self._alerts.reset()
        intervals = [_interval(row, alert, self._processed_end, reason)
                     for alert in row["interrupted"]]
        self._processed_end = None
        return dict(row, intervals=intervals)
