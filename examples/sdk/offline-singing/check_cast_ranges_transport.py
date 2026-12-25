"""Synthetic boundaries for the optional s16le-ranges/1 worker transport."""
from base64 import b64decode
from hashlib import sha256
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cast_worker import encode_voice, packet_patch


def check():
    origin = 21000
    frames = 12000
    old = bytes(frames*2)
    before = encode_voice(old, origin, frames)
    prior = (dict(requestId="old", pcm=dict(startFrame=origin)), old, None)
    for positions, count in [([1,65],1), ([1,66],2), ([0,frames-1],2),
                             (range(0,10000,100),64), (range(frames),0)]:
        new = bytearray(old)
        for i in positions:
            new[i*2+1] = 1
        packet = encode_voice(bytes(new), origin, frames)
        patch = packet_patch(prior, packet, "v", origin, frames, "old",
                             sha256(before).hexdigest(), "new", True)
        if not count:
            assert patch is None
            continue
        h = patch["header"]
        runs = patch.get("ranges", [[h["startFrame"],h["endFrame"]]])
        assert len(runs)==count
        data = b64decode(patch["pcm"], validate=True)
        restored = bytearray(old)
        for a,b in runs:
            n = 2*(b-a)
            restored[2*(a-origin):2*(b-origin)] = data[:n]
            data = data[n:]
        assert not data and restored==new
    print("PASS 63/64-frame gaps, both endpoints, 64-span cap and full fallback")


if __name__ == "__main__":
    check()
