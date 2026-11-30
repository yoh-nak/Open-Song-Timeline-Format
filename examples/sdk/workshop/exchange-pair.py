"""Transfer the Daybreak project between the installed JavaScript and Python SDKs."""
import json
from pathlib import Path
import subprocess
import sys

from ostf_sdk import ByteSequence, assemble_efficient_blob, read_blob_range, restore_efficient_blob_chunk

FOLDER = Path(__file__).resolve().parent
LIMIT = 65536


def requests_for(identity):
    middle = identity.byte_length // 2
    for offset, end in ((middle, identity.byte_length), (0, middle)):
        yield json.dumps({
            "protocol": "OSTF-Efficient-Exchange", "protocolVersion": "1.0.0",
            "operation": "blobRequest", "messageId": f"part.{offset}",
            "payload": {"blob": identity.as_dict(), "offset": offset, "byteLength": end - offset},
        }).encode()


def receive_in_python(identity, pairs):
    chunks = [restore_efficient_blob_chunk(request, reply, LIMIT, LIMIT) for request, reply in pairs]
    return assemble_efficient_blob(identity, chunks, LIMIT, 4).copy_bytes()


def receive_in_js(peer, identity, pairs):
    # The local pipe carries retained request/reply strings. Each is an independent wire message.
    batch = json.dumps([[request.decode(), reply.decode()] for request, reply in pairs]).encode()
    return subprocess.run([*peer, "assemble", identity.sha256, str(identity.byte_length)],
                          input=batch, capture_output=True, check=True).stdout


def exchange(node="node"):
    peer = [node, str(FOLDER / "exchange-peer.mjs")]
    source = (FOLDER / "song/variation.ostfp").read_bytes()
    original = ByteSequence.capture(source, LIMIT)
    identity = original.identify()

    def resolve(request):
        return original if request.blob == identity else None

    from_js, from_python = [], []
    for request in requests_for(identity):
        js_reply = subprocess.run([*peer, "reply"], input=request, capture_output=True, check=True).stdout
        from_js.append((request, js_reply))
        reply_id = json.loads(request)["messageId"] + ".reply"
        py_reply = read_blob_range(request, reply_id, resolve, max_chunk_bytes=LIMIT,
                                   max_message_bytes=LIMIT, max_blob_bytes=LIMIT)
        from_python.append((request, py_reply.copy_bytes()))

    for direction, received in (("JS -> Python", receive_in_python(identity, from_js)),
                                ("Python -> JS", receive_in_js(peer, identity, from_python))):
        if received != source:
            raise ValueError(f"{direction} restored different project bytes")
        print(direction, len(received), identity.sha256)
    return peer, identity, from_js, from_python


if __name__ == "__main__":
    exchange(*sys.argv[1:])
