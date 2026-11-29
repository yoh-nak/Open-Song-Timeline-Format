"""Replay a retained session event and fetch the Daybreak package in reverse order."""
import json
from pathlib import Path

from ostf_sdk import (ByteSequence, OstfpLimits, assemble_efficient_blob, read_blob_range,
                      restore_efficient_blob_chunk, verify_baseline_session_state_history)


HERE = Path(__file__).resolve().parent
LIMIT = 65536


def replay():
    fixture = json.loads((HERE.parents[2] / "sdk/fixtures/baseline-session-checkpoint.json").read_bytes())
    score, snapshot, event = (fixture[key].encode() for key in ("scoreUtf8", "snapshotUtf8", "eventUtf8"))
    limits = OstfpLimits(max_archive_bytes=LIMIT, max_expanded_bytes=LIMIT, max_members=10)
    state = verify_baseline_session_state_history(score, snapshot, [event, event], limits, 4096, "host")
    print("Session:", state["sessionStatus"], "revision:", state["stateRevision"],
          "accepted events:", len(state["events"]))


def fetch():
    original = ByteSequence.capture((HERE / "song/variation.ostfp").read_bytes(), LIMIT)
    identity = original.identify()
    # In this offline example only the selected project's package can be served.
    def resolve(request):
        return original if request.blob == identity else None

    middle = identity.byte_length // 2
    chunks = []
    for offset, end in [(middle, identity.byte_length), (0, middle)]:
        request = json.dumps({
            "protocol": "OSTF-Efficient-Exchange", "protocolVersion": "1.0.0",
            "operation": "blobRequest", "messageId": f"part.{offset}",
            "payload": {"blob": identity.as_dict(), "offset": offset, "byteLength": end - offset},
        }).encode()
        reply = read_blob_range(request, f"reply.{offset}", resolve, max_chunk_bytes=LIMIT,
                                max_message_bytes=LIMIT, max_blob_bytes=LIMIT)
        chunks.append(restore_efficient_blob_chunk(request, reply.copy_bytes(), LIMIT, LIMIT))
    recovered = assemble_efficient_blob(identity, chunks, LIMIT, 2)
    if recovered.copy_bytes() != original.copy_bytes():
        raise ValueError("The reconstructed file differs from the authorized package")
    print("Restored:", identity.byte_length, "bytes, SHA-256:", identity.sha256)


if __name__ == "__main__":
    replay()
    fetch()
