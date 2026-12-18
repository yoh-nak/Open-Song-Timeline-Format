"""Render a standalone OSTF preview and a separate interchange copy."""
import argparse
import hashlib
import json
from pathlib import Path
import struct
import sys
import wave

from ostf_sdk._singing import _plan, _render


def vlq(number):
    if not 0 <= number < 2**28:
        raise ValueError("MIDI delta or length out of range")
    data = [number & 127]
    while number > 127:
        number >>= 7
        data.insert(0, 128 | (number & 127))
    return bytes(data)


def midi(score, plan, tracks):
    timeline = score["timeline"]
    tempo = round(60000000 / timeline["tempoChanges"][0]["bpm"])
    meter = timeline["meterChanges"]
    if len(meter) != 1 or meter[0]["at"] or meter[0]["denominator"] not in (1, 2, 4, 8, 16, 32):
        raise ValueError("MIDI demo requires one simple meter")
    den = meter[0]["denominator"].bit_length() - 1
    conductor = b"\0\xff\x51\x03" + tempo.to_bytes(3, "big")
    conductor += b"\0\xff\x58\x04" + bytes([meter[0]["numerator"], den, 24, 8])
    chunks = [conductor]
    for channel, track in enumerate(tracks):
        name = track.encode()
        data = bytearray(b"\0\xff\x03" + vlq(len(name)) + name)
        last = 0
        for row in plan["events"]:
            if row["track"] != track:
                continue
            data += vlq(row["beginTick"] - last)
            if not row["continuation"]:
                lyric = row["text"].encode()
                data += b"\xff\x05" + vlq(len(lyric)) + lyric + b"\0"
            data += bytes([144 + channel, row["pitch"], 88])
            data += vlq(row["endTick"] - row["beginTick"])
            data += bytes([128 + channel, row["pitch"], 0])
            last = row["endTick"]
        chunks.append(data)
    result = bytearray(struct.pack(">4sIHHH", b"MThd", 6, 1, len(chunks), score["ppq"]))
    for chunk in chunks:
        result += b"MTrk" + struct.pack(">I", len(chunk) + 4) + chunk + b"\0\xff\x2f\0"
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("output", type=Path)
    parser.add_argument("--score", type=Path, default=Path(__file__).with_name("voices.ostf"))
    parser.add_argument("--tracks", nargs="+", default=["lead", "upper", "lower"])
    args = parser.parse_args()
    source = args.score.read_bytes()
    plan = _plan(source, args.tracks)
    sequence = midi(json.loads(source), plan, args.tracks)
    plan["sha256"] = hashlib.sha256(source).hexdigest()
    plan["midiOmissions"] = ["phonetics", "pronunciation", "language", "alignment IDs",
                             "timbre", "expression", "trailing silence", "other score data"]
    dest = args.output
    dest.mkdir(parents=True, exist_ok=False)
    (dest / "source.ostf").write_bytes(source)
    (dest / "voices.mid").write_bytes(sequence)
    (dest / "plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=2), encoding="utf8")
    for singer in ("warm", "bright"):
        pcm = _render(plan, dict.fromkeys(args.tracks, singer))
        if sys.byteorder == "big":
            pcm.byteswap()
        with wave.open(str(dest / (singer + ".wav")), "wb") as wav:
            wav.setparams((1, 2, plan["rate"], 0, "NONE", "NONE"))
            wav.writeframes(pcm.tobytes())


if __name__ == "__main__":
    main()
