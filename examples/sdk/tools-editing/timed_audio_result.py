"""Bounded, connection-local storage for oversized audition results."""

from base64 import b64encode
from hashlib import sha256
import struct
from time import monotonic
from uuid import uuid4


# MCP echoes structured data as text, so the base64 chunk appears twice on the wire.
AUDIO_CHUNK_BYTES = 16 * 1024
AUDIO_RESULT_BYTES = 4 * 1024 * 1024
AUDIO_RESULT_TTL_SECONDS = 60


class TimedAudioResult:
    """Keep one immutable PCM snapshot per connection."""

    def __init__(self, *, clock=monotonic):
        self._clock = clock
        self._entry = None

    def clear(self):
        self._entry = None

    def capture(self, instance_id, parameter_id, result):
        samples = result["samples"]
        if len(samples) * 8 > AUDIO_RESULT_BYTES:
            return {"status": "response-too-large"}
        data = struct.pack(f"<{len(samples)}d", *samples)
        artifact = {"id": uuid4().hex, "encoding": "f64le", "byteLength": len(data),
                    "sha256": sha256(data).hexdigest(), "maxChunkBytes": AUDIO_CHUNK_BYTES,
                    "ttlSeconds": AUDIO_RESULT_TTL_SECONDS}
        self._entry = (instance_id, parameter_id, artifact["id"], self._clock() + AUDIO_RESULT_TTL_SECONDS, data)
        return {**{key: value for key, value in result.items() if key != "samples"}, "audioArtifact": artifact}

    def read(self, instance_id, artifact_id, byte_offset, byte_length, allows):
        if self._entry is None:
            return {"status": "not-found"}
        owner_instance, parameter_id, key, expires, data = self._entry
        if self._clock() >= expires or not allows(owner_instance, parameter_id):
            self.clear()
            return {"status": "not-found"}
        if (instance_id, artifact_id) != (owner_instance, key):
            return {"status": "not-found"}
        if (type(byte_offset) is not int or not 0 <= byte_offset < len(data)
                or type(byte_length) is not int or not 0 < byte_length <= AUDIO_CHUNK_BYTES
                or byte_offset + byte_length > len(data)):
            return {"status": "invalid-range"}
        chunk = data[byte_offset:byte_offset + byte_length]
        return {"status": "read", "artifactId": artifact_id, "byteOffset": byte_offset,
                "byteLength": len(chunk), "dataBase64": b64encode(chunk).decode("ascii")}
