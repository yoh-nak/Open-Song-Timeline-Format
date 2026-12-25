"""Two synthetic oscillators and a shared-clock control, no hardware or sleep."""
import json

from device_receiver import frame
from external_session import PROTOCOL, Session


def capture(key, origin, step, delay=0):
    # Generate timestamps by advancing one local 200 ms interval per pulse.
    # The 3 ms delay models a late musical event, independent of clock drift.
    ticks = [origin]
    for _ in range(200):
        ticks.append(ticks[-1] + step)
    anchors = [dict(hostUs=i * 200_000, localUs=ticks[i]) for i in (0, 100, 200)]
    frames = []
    for i in range(200):
        frames.append(dict(localUs=ticks[i], osc=frame(1, len(frames) + 1).hex()))
        if i in (5, 75, 150, 195):
            for name, offset, velocity in (("on", 0, 90), ("off", step // 2, 0)):
                local = ticks[i] + offset + delay
                frames.append(dict(localUs=local, cue=f"{name}-{i}",
                                   osc=frame(1, len(frames) + 1, 60, velocity).hex()))
    return dict(id=key, epoch=1, anchors=anchors, frames=frames)


def check():
    host = Session()
    report = {}
    for label, a, b in [
        ("shared", capture("A", 0, 200000), capture("B", 0, 200000)),
        ("drift", capture("A", 50000, 200040), capture("B", 10000, 199980)),
        ("late", capture("A", 50000, 200040), capture("B", 10000, 199980, 3000)),
    ]:
        request = dict(protocol=PROTOCOL, op="device.align", args=dict(devices=[a, b]))
        result = host.handle(json.dumps(request).encode())
        cues = result["cues"]
        if len(cues) != 8 or any(not row["matched"] for row in cues.values()):
            raise ValueError(result["cues"])
        if any(r["outcome"] not in ("note", "heartbeat", "capture-end") for r in result["journal"]):
            raise ValueError("unexpected receiver fault")
        if any(row["alignedUs"] != (3000 if label == "late" else 0) for row in cues.values()):
            raise ValueError(cues)
        report[label] = {field: max(row[field] for row in cues.values())
                         for field in ("rawUs", "offsetOnlyUs", "alignedUs")}
    return report


if __name__ == "__main__":
    print(json.dumps(check()))
