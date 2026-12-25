"""Render a standalone OSTF preview and a separate interchange copy."""
import argparse
from fractions import Fraction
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


def midi_tempos(timeline):
    result = []
    for change in timeline["tempoChanges"]:
        exact = 60000000 / Fraction(str(change["bpm"]))
        micros = round(exact)
        if not 60000 <= micros <= 0xffffff:
            raise ValueError(f"tempo outside SMF range at tick {change['at']}")
        result.append(dict(at=change["at"], microsecondsPerQuarter=micros, rounded=micros != exact))
    return result


def midi(score, plan, tracks):
    timeline = score["timeline"]
    tempos = midi_tempos(timeline)
    meter = timeline["meterChanges"]
    if len(meter) != 1 or meter[0]["at"] or meter[0]["denominator"] not in (1, 2, 4, 8, 16, 32):
        raise ValueError("MIDI demo requires one simple meter")
    den = meter[0]["denominator"].bit_length() - 1
    conductor = bytearray()
    last = 0
    for i, tempo in enumerate(tempos):
        conductor += vlq(tempo["at"] - last) + b"\xff\x51\x03"
        conductor += tempo["microsecondsPerQuarter"].to_bytes(3, "big")
        if i == 0:
            conductor += b"\0\xff\x58\x04" + bytes([meter[0]["numerator"], den, 24, 8])
        last = tempo["at"]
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


def vowel_links(options):
    return [(track, left, right, float(ms)) for track, left, right, ms in options]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("output", type=Path)
    parser.add_argument("--score", type=Path, default=Path(__file__).with_name("voices.ostf"))
    parser.add_argument("--tracks", nargs="+", default=["lead", "upper", "lower"])
    parser.add_argument("--timed-ipa", action="store_true",
                        help="use explicit voice-local IPA events and cents curves")
    parser.add_argument("--vowel-level", nargs=2, action="append", default=[],
                        metavar=("TRACK", "AMOUNT"), help="balance vowel RMS, 0–1 per track")
    parser.add_argument("--nasal-link", nargs=3, action="append", default=[],
                        metavar=("TRACK", "LEFT", "RIGHT"), help="carry a vowel into adjacent m/n")
    parser.add_argument("--vowel-link", nargs=4, action="append", default=[],
                        metavar=("TRACK", "LEFT", "RIGHT", "MS"),
                        help="join adjacent vowel boundaries over 5–120 ms total")
    parser.add_argument("--frames", nargs=2, type=int, metavar=("START", "COUNT"),
                        help="render a PCM window on the 24000 Hz song clock")
    parser.add_argument("--vibrato", nargs=3, action="append", default=[],
                        metavar=("TRACK", "HZ", "CENTS"),
                        help="one setting per rendered track, 3–8 Hz, peak depth 0–60 cents")
    parser.add_argument("--dynamics", nargs=3, action="append", default=[],
                        metavar=("TRACK", "ATTACK_DB", "RELEASE_DB"),
                        help="phrase start and end attenuation in dB, each 0–12")
    parser.add_argument("--breath", nargs=3, action="append", default=[],
                        metavar=("TRACK", "MS", "AMOUNT"),
                        help="phrase-final breath, 20–400 ms and mix 0–1")
    parser.add_argument("--independent-attacks", action="store_true",
                        help="restart oscillator and noise at separate attacks, preserving legato")
    args = parser.parse_args()
    source = args.score.read_bytes()
    try:
        levels = {track:float(value) for track,value in args.vowel_level}
        if len(levels) != len(args.vowel_level):
            parser.error("duplicate --vowel-level track")
        plan = _plan(source, args.tracks, vowel_links=vowel_links(args.vowel_link),
                     timed_ipa=args.timed_ipa, vowel_level=levels, nasal_links=args.nasal_link)
    except ValueError as error:
        parser.error(str(error))
    if args.frames is not None:
        start, count = args.frames
        if start < 0 or count < 1 or start + count > plan["frames"]:
            parser.error("--frames requires a nonempty window within the song")
        plan["pcmWindow"] = dict(startFrame=start, frameCount=count)
    if args.independent_attacks:
        plan["independentAttacks"] = True
    for track, hz, cents in args.vibrato:
        controls = plan.setdefault("previewVibrato", {})
        if track not in args.tracks or track in controls:
            parser.error("--vibrato requires a unique selected track")
        try:
            rate, depth = float(hz), float(cents)
        except ValueError:
            parser.error("--vibrato requires numeric Hz and cents")
        if not 3 <= rate <= 8 or not 0 <= depth <= 60:
            parser.error("--vibrato requires 3–8 Hz and 0–60 cents")
        controls[track] = dict(rateHz=rate, depthCents=depth)
    for track, attack, release in args.dynamics:
        controls = plan.setdefault("previewDynamics", {})
        if track not in args.tracks or track in controls:
            parser.error("--dynamics requires a unique selected track")
        try:
            a, r = float(attack), float(release)
        except ValueError:
            parser.error("--dynamics requires numeric attenuation in dB")
        if not 0 <= a <= 12 or not 0 <= r <= 12:
            parser.error("--dynamics requires 0–12 dB attenuation")
        controls[track] = dict(attackDb=a, releaseDb=r)
    for track, ms, amount in args.breath:
        controls = plan.setdefault("previewBreath", {})
        if track not in args.tracks or track in controls:
            parser.error("--breath requires a unique selected track")
        try:
            duration, mix = float(ms), float(amount)
        except ValueError:
            parser.error("--breath requires numeric duration and amount")
        if not 20 <= duration <= 400 or not 0 <= mix <= 1:
            parser.error("--breath requires 20–400 ms and amount 0–1")
        controls[track] = dict(durationMs=duration, amount=mix)
    score = json.loads(source)
    try:
        sequence = midi(score, plan, args.tracks)
    except ValueError as error:
        parser.error(str(error))
    plan["midiTempoMap"] = midi_tempos(score["timeline"])
    plan["sha256"] = hashlib.sha256(source).hexdigest()
    plan["midiOmissions"] = ["phonetics", "pronunciation", "language", "alignment IDs",
                             "timbre", "expression", "trailing silence", "other score data"]
    if args.timed_ipa:
        plan["midiOmissions"].extend(["phoneme event timing", "pitch curves"])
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
            wav.setparams((1, 2, plan["rate"], len(pcm), "NONE", "NONE"))
            wav.writeframes(pcm.tobytes())


if __name__ == "__main__":
    main()
