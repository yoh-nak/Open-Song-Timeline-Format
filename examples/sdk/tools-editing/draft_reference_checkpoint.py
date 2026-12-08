"""A host-local checkpoint for the draft standalone Score and Tool reference pair."""

from contextlib import closing
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "sdk/python/src"))
from ostf_sdk import ByteSequence, SqliteEfficientCheckpointStorage, inspect_native_core_candidate

from check_reference_binding import inspect_reference_binding


MAGIC = b"OSTF-TOOL-PAIR\x00"
LIMIT = 2_000_000


def validate_pair(score, companion):
    inspect_native_core_candidate(score, LIMIT)
    if inspect_reference_binding(score, companion)["status"] != "matched":
        raise ValueError("companion does not match the Score bytes")


def pack_pair(score, companion):
    if len(MAGIC) + 4 + len(score) + len(companion) > LIMIT:
        raise ValueError("checkpoint pair exceeds the byte limit")
    validate_pair(score, companion)
    return ByteSequence.capture(MAGIC + len(score).to_bytes(4, "big") + score + companion, LIMIT)


def unpack_pair(payload):
    start = len(MAGIC) + 4
    if not payload.startswith(MAGIC) or len(payload) <= start:
        raise ValueError("invalid project pair checkpoint header")
    score_length = int.from_bytes(payload[len(MAGIC):start], "big")
    end = start + score_length
    if score_length == 0 or end >= len(payload):
        raise ValueError("invalid project pair checkpoint extent")
    pair = payload[start:end], payload[end:]
    validate_pair(*pair)
    return pair


class ReferenceCheckpoint:
    def __init__(self, database, namespace):
        self.database = database
        self.namespace = namespace

    def read(self):
        with closing(SqliteEfficientCheckpointStorage(self.database, LIMIT)) as store:
            entry = store.read(self.namespace)
        if entry is None:
            return None
        return entry.revision, unpack_pair(entry.bytes.copy_bytes())

    def save(self, expected_revision, score, companion, operation_id):
        data = pack_pair(score, companion)
        with closing(SqliteEfficientCheckpointStorage(self.database, LIMIT)) as store:
            return store.replace(self.namespace, expected_revision, data, operation_id)
