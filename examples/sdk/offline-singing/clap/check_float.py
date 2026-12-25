"""Compare native CLAP buffers with independent absolute-frame playback."""
from hashlib import sha256
import json
from pathlib import Path
from struct import pack
import subprocess
import sys
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from read_join import blocks, load


def compare(native, root, hz, first, count):
    start = first * 48000 // hz
    end = ((first + count - 1) * 48000 + hz - 1) // hz + 1
    (root / "window.txt").write_text(f"{hz} {first} {count}", encoding="ascii")
    for v, name in enumerate(("lead", "lower")):
        values = [(-32768, 32767, -11, 0, 101)[(i+v) % 5] for i in range(end-start)]
        packet = pack("<8sIIQ", b"OSTFPCM1", 48000, len(values), start)
        packet += pack(f"<{len(values)}h", *values)
        for prefix in ("whole-", "region-"):
            (root / (prefix + name)).write_bytes(packet)
        (root / (name + ".f32le")).write_bytes(b"".join(blocks(packet, start, hz, first, count)))
    cmd = [native/"host.exe", native/"voice.clap", "--compare-f32", root]
    subprocess.run(cmd, check=True)
    return cmd


if __name__ == "__main__":
    with TemporaryDirectory() as folder:
        root = Path(folder)
        for rate in (44100, 48000, 96000):
            # Last fractional 96 kHz frame would require a sample past the source limit.
            latest = 2147483647 * rate - 1031 - (rate == 96000)
            for position in (1, 3600 * rate + 1, latest):
                print(rate, position, flush=True)
                cmd = compare(Path(sys.argv[1]).resolve(), root, rate, position, 1031)
        path = root / "lower.f32le"
        path.write_bytes(path.read_bytes()[:-4] + pack("<f", 2.0))
        bad = subprocess.run(cmd, capture_output=True)
        assert bad.returncode and b"expected[size_t(pos+j)]" in bad.stderr
        print("PASS changed last lower sample rejected")
        # Host time fits, but linear interpolation needs a nonexistent right neighbor.
        first = 2147483647 * 96000 - 1
        raw = json.dumps(dict(format="offline-cast-join/1", rateHz=48000, voices=[{}],
                              startFrame=first//2, frameCount=2,
                              transport=dict(rateHz=96000, startFrame=first, frameCount=1))).encode()
        (root / "join.json").write_bytes(raw)
        try:
            load(root, sha256(raw).hexdigest(), 96000, first, 1)
        except ValueError as exc:
            assert str(exc) == "wrong source window"
        else:
            raise AssertionError("out-of-range interpolation accepted")
        print("PASS unavailable 96 kHz neighbor rejected")
