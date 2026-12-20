"""Check two independent renders in producer/ and consumer/; export listening copies."""
from hashlib import sha256
from math import isfinite, sqrt
from pathlib import Path
from struct import iter_unpack, pack
import wave
import zlib

FIXTURES = Path(__file__).resolve().parent / "handoff"
FRAMES = 72000


def read_audio(path):
    raw = path.read_bytes()
    if len(raw) != FRAMES * 8:
        raise ValueError(f"wrong stereo length: {path}")
    samples = [x for x, in iter_unpack("<f", raw)]
    if any(not isfinite(x) or abs(x) > 1 for x in samples):
        raise ValueError(f"nonfinite or overloaded: {path}")
    for side in range(2):
        if max(map(abs, samples[side::2])) < .01:
            raise ValueError(f"silent channel: {path}")
    print(path, sha256(raw).hexdigest(), "peak", max(map(abs, samples)))
    return samples


def compare(a, b):
    for side in range(2):
        errors = [abs(x-y) for x, y in zip(a[side::2], b[side::2], strict=True)]
        peak = max(errors)
        rms = sqrt(sum(x*x for x in errors)/FRAMES)
        print("LR"[side], "max_abs", peak, "rms_error", rms)
        if peak > 1e-6 or rms > 1e-7:
            raise ValueError("audio mismatch")


def listen(path, samples):
    with wave.open(str(path), "wb") as f:
        f.setparams((2, 2, 48000, FRAMES, "NONE", "not compressed"))
        f.writeframes(b"".join(pack("<h", round(x*32767)) for x in samples))


def main():
    for name in ("keys.state", "keys.events"):
        expected = (FIXTURES/name).read_bytes()
        for folder in ("producer", "consumer"):
            if (Path(folder)/name).read_bytes() != expected:
                raise ValueError(f"fixture mismatch: {folder}/{name}")
    check, body = (FIXTURES/"keys.state").read_bytes().split(b"\n", 1)
    if check != f"{zlib.crc32(body):08x}".encode():
        raise ValueError("state checksum mismatch")
    a = read_audio(Path("producer/original.f32"))
    b = read_audio(Path("consumer/restored.f32"))
    compare(a, b)
    listen("original.wav", a)
    listen("restored.wav", b)


if __name__ == "__main__":
    main()
