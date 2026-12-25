"""Offline queued-voices/1 receiver. Prepare all voices before acknowledging."""
import hashlib
import io
import json
import math
import struct
import sys
import uuid


def prepare(stream, voices):
    line = stream.readline(65537)
    if len(line) > 65536 or not line.endswith(b"\n"):
        raise ValueError("invalid header")
    meta = json.loads(line.decode("utf-8"))
    if (meta["format"] != "queued-voices/1" or str(uuid.UUID(meta["id"])) != meta["id"]
            or not voices or len(set(voices)) != len(voices)
            or meta["voices"] != voices):
        raise ValueError("unexpected voice routing or format")
    if any(type(meta[k]) is not int or not 0 <= meta[k] < 2**53
           for k in ("rateHz", "first", "count", "nextFrame", "wraps")):
        raise ValueError("invalid transport")
    count = meta["count"]
    if (meta["rateHz"] not in (44100, 48000, 96000) or not 1 <= count <= 2880000
            or count * len(voices) > 11520000 or meta["wraps"] > count
            or (not meta["wraps"] and meta["nextFrame"] != meta["first"] + count)):
        raise ValueError("invalid interval")
    digest = hashlib.sha256(line)
    channels = {}
    for voice in voices:
        data = stream.read(4 * count)
        if len(data) != 4 * count or any(not math.isfinite(x) for x, in struct.iter_unpack("<f", data)):
            raise ValueError("invalid PCM")
        digest.update(data)
        channels[voice] = data
    if stream.read(1):
        raise ValueError("extra audio")
    return meta, channels, {"id": meta["id"], "sha256": digest.hexdigest()}


class QueuedReceiver:
    """Single control thread. A host owns one receiver per transport."""

    def __init__(self, voices):
        self.voices = list(voices)
        self.pending = self.active = None

    def stage(self, packet):
        if self.pending is not None:
            raise ValueError("busy")
        meta, channels, receipt = prepare(io.BytesIO(packet), self.voices)
        ticket = {"token": str(uuid.uuid4()), "receipt": receipt}
        self.pending = (ticket, meta, channels)
        return {"token": ticket["token"], "receipt": receipt.copy()}

    def decide(self, op, ticket):
        if op not in ("commit", "discard") or not self.pending or self.pending[0] != ticket:
            raise ValueError("stale ticket")
        if op == "commit":
            self.active = self.pending
        self.pending = None

    def clear(self):
        self.active = self.pending = None

    def current(self):
        if self.active is None:
            return None
        ticket, meta, channels = self.active
        return {"token": ticket["token"], "id": meta["id"],
                "planes": [hashlib.sha256(channels[v]).hexdigest() for v in self.voices]}


def serve(stream, voices):
    receiver = QueuedReceiver(voices)
    while line := stream.readline(4097):
        if len(line) > 4096 or not line.endswith(b"\n"):
            raise ValueError("invalid command")
        request = json.loads(line.decode("utf-8"))
        op = request["op"]
        if op == "stage":
            size = request["bytes"]
            if type(size) is not int or not 0 < size <= 65536 + 4 * 11520000:
                raise ValueError("invalid packet size")
            packet = stream.read(size)
            if len(packet) != size:
                raise ValueError("short packet")
        try:
            if op == "stage":
                result = receiver.stage(packet)
            elif op == "clear":
                receiver.clear()
                result = None
            elif op == "current":
                result = receiver.current()
            else:
                receiver.decide(op, request["ticket"])
                result = receiver.current()
            reply = {"ok": True, "result": result}
        except (ValueError, TypeError, KeyError, AttributeError, OverflowError, RecursionError):
            reply = {"ok": False, "error": "rejected"}
        finally:
            if op == "stage":
                del packet
        print(json.dumps(reply), flush=True)


if __name__ == "__main__":
    if sys.argv[1:2] == ["--session"]:
        serve(sys.stdin.buffer, sys.argv[2:])
    else:
        _, _, receipt = prepare(sys.stdin.buffer, sys.argv[1:])
        print(json.dumps(receipt))
