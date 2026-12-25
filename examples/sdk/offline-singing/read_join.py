"""Independent offline host. Consume a pinned join and emit planar float32 LE."""
from hashlib import sha256
import json
from pathlib import Path
from struct import iter_unpack, pack
import sys


def require(ok, message):
    if not ok:
        raise ValueError(message)


def read(path, limit=1048576):
    with path.open("rb") as stream:
        data = stream.read(limit + 1)
    require(len(data) <= limit, "input too large")
    return data


def load(directory, digest, hz, first, count):
    raw = read(directory / "join.json")
    require(sha256(raw).hexdigest() == digest, "join digest mismatch")
    doc = json.loads(raw)
    require(doc["format"] == "offline-cast-join/1" and hz in (44100, 48000, 96000)
            and first >= 0 and count > 0 and first + count <= 2147483647 * hz
            and doc["transport"] == dict(rateHz=hz, startFrame=first, frameCount=count),
            "wrong transport")
    begin = first * 48000 // hz
    end = ((first + count - 1) * 48000 + hz - 1) // hz + 1
    frames = end - begin
    voices = doc["voices"]
    require(isinstance(voices, list) and voices and end <= 2147483647 * 48000 and frames <= 2880000
            and frames * len(voices) <= 11520000 and doc["rateHz"] == 48000
            and doc["startFrame"] == begin and doc["frameCount"] == frames,
            "wrong source window")
    ids = [v["voiceId"] for v in voices]
    require(all(isinstance(v, str) and v for v in ids) and len(set(ids)) == len(ids)
            and json.loads(read(directory / "voices.json")) == ids, "wrong voice order")
    packets = []
    header = pack("<8sIIQ", b"OSTFPCM1", 48000, frames, begin)
    for i, voice in enumerate(voices):
        size = 24 + frames * 2
        data = read(directory / f"{i}.pcm", size)
        require(len(data) == size and data.startswith(header)
                and sha256(data).hexdigest() == voice["packetSha256"], "wrong voice packet")
        packets.append(data)
    return ids, begin, packets


def blocks(data, begin, hz, first, count, block=512):
    """Keep phase relative to the song origin, even across non-aligned seeks."""
    require(block > 0, "invalid block size")
    for pos in range(first, first + count, block):
        size = min(block, first + count - pos)
        offset, phase = divmod(pos * 48000, hz)
        index = offset - begin
        last = ((pos + size - 1) * 48000 + hz - 1) // hz - begin
        samples = [v for v, in iter_unpack("<h", data[24 + index*2:26 + last*2])]
        out = []
        for _ in range(size):
            k, rem = divmod(phase, hz)
            value = samples[k] * (hz - rem)
            if rem:
                value += samples[k + 1] * rem
            out.append(value / (32768 * hz))
            phase += 48000
        yield pack(f"<{size}f", *out)


def main(directory, digest, rate, start, length, destination):
    hz, first, count = map(int, (rate, start, length))
    ids, begin, packets = load(Path(directory), digest, hz, first, count)
    target = Path(destination)
    target.mkdir()
    outputs = []
    for i, data in enumerate(packets):
        name = f"{i}.f32le"
        signature = sha256()
        with (target / name).open("xb") as stream:
            for chunk in blocks(data, begin, hz, first, count):
                stream.write(chunk)
                signature.update(chunk)
        outputs.append(dict(voiceId=ids[i], file=name, sha256=signature.hexdigest()))
    result = dict(joinSha256=digest, rateHz=hz, startFrame=first, frameCount=count, voices=outputs)
    with (target / "playback.json").open("x", encoding="utf8") as stream:
        json.dump(result, stream, separators=(",", ":"))


if __name__ == "__main__":
    if len(sys.argv) != 7:
        sys.exit("expected JOIN_DIR JOIN_SHA256 RATE FIRST COUNT NEW_DIR")
    try:
        main(*sys.argv[1:])
    except (ValueError, TypeError, KeyError, OSError) as exc:
        sys.exit(f"playback: {exc}")
