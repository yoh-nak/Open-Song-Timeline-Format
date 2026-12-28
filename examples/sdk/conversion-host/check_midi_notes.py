"""Export a temporary selection without creating a score or a conductor track."""
import json
from ostf_sdk import conversion_worker as worker

REQUEST = dict(source="midi-notes@1", target="smf@1")


def fixture():
    return json.dumps(dict(version=1, ppq=960, notes=[
        dict(startTick=960, endTick=1440, pitch=60, velocity=105),
        dict(startTick=480, endTick=960, pitch=60),
    ])).encode()


def verify(data):
    # Independent SMF bytes: PPQ 960, initial rest, off before retrigger, EOT at last release.
    header = bytes.fromhex("4d546864 00000006 0001 0001 03c0 4d54726b")
    events = bytes.fromhex("8360 90 3c5c 8360 80 3c00 00 90 3c69 8360 80 3c00 00 ff2f00")
    assert data == header + len(events).to_bytes(4, "big") + events


if __name__ == "__main__":
    meta, output = worker.prepare(REQUEST, fixture())
    verify(output)
    print(meta["report"])
