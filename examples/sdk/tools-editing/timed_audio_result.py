"""Bounded, connection-local storage for oversized audition results."""

from base64 import b64encode
from copy import deepcopy
from dataclasses import dataclass
from hashlib import sha256
import struct
from time import monotonic
from uuid import uuid4


# MCP echoes structured data as text, so the base64 chunk appears twice on the wire.
AUDIO_CHUNK_BYTES = 16 * 1024
AUDIO_RESULT_BYTES = 4 * 1024 * 1024
AUDIO_RESULT_TTL_SECONDS = 60


@dataclass(frozen=True)
class _AudioSnapshot:
    instance_id: str
    parameter_id: str
    block_id: str
    expires: float
    reply: dict
    data: bytes


class TimedAudioResult:
    """Keep one immutable PCM snapshot per connection."""

    def __init__(self, *, clock=monotonic):
        self._clock = clock
        self._entry = None

    def clear(self):
        self._entry = None

    def capture(self, instance_id, parameter_id, block_id, result):
        samples = result["samples"]
        if len(samples) * 8 > AUDIO_RESULT_BYTES:
            return {"status": "response-too-large"}
        data = struct.pack(f"<{len(samples)}d", *samples)
        artifact = {"id": uuid4().hex, "encoding": "f64le", "byteLength": len(data),
                    "sha256": sha256(data).hexdigest(), "maxChunkBytes": AUDIO_CHUNK_BYTES,
                    "ttlSeconds": AUDIO_RESULT_TTL_SECONDS}
        reply = {**{key: value for key, value in result.items() if key != "samples"}, "audioArtifact": artifact}
        self._entry = _AudioSnapshot(instance_id, parameter_id, block_id, self._clock() + AUDIO_RESULT_TTL_SECONDS,
                                     deepcopy(reply), data)
        return reply

    def _authorized(self, instance_id, allows):
        entry = self._entry
        if entry is None:
            return None
        if self._clock() >= entry.expires or not allows(entry.instance_id, entry.parameter_id):
            self.clear()
            return None
        return entry if entry.instance_id == instance_id else None

    def describe(self, instance_id, block_id, allows):
        entry = self._authorized(instance_id, allows)
        if entry is None or block_id != entry.block_id:
            return {"status": "not-found"}
        return deepcopy(entry.reply)

    def read(self, instance_id, artifact_id, byte_offset, byte_length, allows):
        entry = self._authorized(instance_id, allows)
        if entry is None or artifact_id != entry.reply["audioArtifact"]["id"]:
            return {"status": "not-found"}
        data = entry.data
        if (type(byte_offset) is not int or not 0 <= byte_offset < len(data)
                or type(byte_length) is not int or not 0 < byte_length <= AUDIO_CHUNK_BYTES
                or byte_offset + byte_length > len(data)):
            return {"status": "invalid-range"}
        chunk = data[byte_offset:byte_offset + byte_length]
        return {"status": "read", "artifactId": artifact_id, "byteOffset": byte_offset,
                "byteLength": len(chunk), "dataBase64": b64encode(chunk).decode("ascii")}
