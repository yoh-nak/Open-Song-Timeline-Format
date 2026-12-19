"""Host-rendered whole-note accents over the unchanged offline-singing/0.2 transport."""
import argparse
import hashlib
import json
import math
from pathlib import Path
import re
import struct
import wave

from negotiate import _mix_pcm, _mix_plan, run
from ostf_sdk import validate_core_vocal_references
from ostf_sdk._offline_singing import _project_score
from ostf_sdk._singing_transport import _wire
from reuse import previous


def digest(data):
    return hashlib.sha256(data).hexdigest()


def project(source):
    """Separate explicit accents from the dry engine view, preserving the source bytes."""
    validate_core_vocal_references(source, 1048576)
    data = json.loads(source)
    intents = {}
    seen = set()
    for track in data["tracks"]:
        for clip in track.get("clips", []):
            for perf in clip.get("vocalPerformances", []):
                key = (track["id"], clip["id"], perf["id"], perf["voiceId"])
                if "techniques" not in perf:
                    continue
                items = perf.pop("techniques")
                if not isinstance(items, list) or key in intents:
                    raise ValueError("invalid technique collection")
                targets = intents[key] = {}
                for item in items:
                    if (not isinstance(item, dict) or set(item) != {
                            "id", "kind", "start", "duration", "intensity", "targetNoteId"}
                            or item["kind"] != "accent" or type(item["intensity"]) not in (float, int)
                            or not 0 <= item["intensity"] <= 1 or type(item["start"]) is not int
                            or type(item["duration"]) is not int or item["duration"] <= 0
                            or not isinstance(item["id"], str)
                            or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._:-]{0,127}", item["id"])
                            or not isinstance(item["targetNoteId"], str)):
                        raise ValueError("expected a targeted accent with explicit intensity")
                    if item["id"] in seen or item["targetNoteId"] in targets:
                        raise ValueError("duplicate accent ID or target")
                    seen.add(item["id"])
                    targets[item["targetNoteId"]] = item
    dry = _wire(data)
    requests, _ = _project_score(dry)
    plan = {}
    for request in requests:
        voice = request["voice"]
        key = (voice["trackId"], request["clipId"], request["performanceId"], voice["id"])
        targets = intents.pop(key, {})
        rows = plan[voice["id"]] = []
        for note in request["notes"]:
            item = targets.pop(note["id"], None)
            if item is None:
                continue
            if (item["start"]+request["clipStartTick"] != note["startTick"]
                    or item["duration"] != note["endTick"]-note["startTick"]
                    or any(c["targetNoteId"] == note["id"] for c in request["pitchCurves"])):
                raise ValueError("accent requires one whole note without a curve")
            phones = [e for e in request["phonemes"] if e["resolvedNoteId"] == note["id"]
                      and e["endFrame"] > note["startFrame"]]
            if (len(phones) != 1 or phones[0]["startFrame"] != note["startFrame"]
                    or phones[0]["endFrame"] > note["endFrame"] or phones[0]["alphabet"] != "ipa"
                    or phones[0].get("namespace") is not None or phones[0]["symbol"] not in set("aeiouɯ")
                    or phones[0]["endFrame"]-phones[0]["startFrame"] < 1440):
                raise ValueError("accent requires one timed vowel of at least 30 ms")
            e = phones[0]
            rows.append(dict(technique=item, eventId=e["id"], startFrame=e["startFrame"],
                             endFrame=e["endFrame"]))
        if targets:
            raise ValueError("unresolved accent target")
    if intents:
        raise ValueError("unresolved accent performance")
    return dry, plan


def envelope(length):
    """Scale the accent's shoulders with the vowel, leaving the release dry."""
    guard = 240
    # The original 5 + 180 ms envelope fits before a 260 ms release at
    # 445 ms. Gradually lengthen it until a vowel reaches 865 ms.
    t = min(1., max(0., (length-21360)/20160))
    depth = t*t*(3-2*t)
    span = min(8640+round(11520*depth), length-2*guard)
    peak_at = min(2160+round(1680*depth), span//3)
    weights = []
    for i in range(span):
        t = i/peak_at if i <= peak_at else (span-1-i)/(span-1-peak_at)
        weights.append(t*t*(3-2*t))
    return guard, peak_at, weights


def apply(pcm, origin, rows):
    audio = bytearray(pcm)
    for row in rows:
        start = row["startFrame"]-origin
        length = row["endFrame"]-row["startFrame"]
        guard, peak_at, weights = envelope(length)
        span = len(weights)
        offset = 2*(start+guard)
        x = struct.unpack_from(f"<{span}h", pcm, offset)
        if not any(x):
            raise ValueError("silent accent target")
        # A loud sample on a quiet shoulder needs less headroom than one
        # at the crest. Reduce the entire envelope, never clip a peak.
        requested = 2.5*row["technique"]["intensity"]
        gain = requested
        for sample, weight in zip(x, weights):
            if weight and sample:
                # Round-to-nearest s16 leaves just under half a count of
                # margin. A full-scale sample near zero weight can stay exact.
                limit = (32767 if sample > 0 else 32768)+.49
                gain = min(gain, 20*math.log10(limit/abs(sample))/weight)
        first = row["startFrame"]+guard
        row.update(gainDb=gain, headroomLimited=gain < requested, gainStartFrame=first,
                   gainPeakFrame=first+peak_at, gainEndFrame=first+span)
        for i, (sample, weight) in enumerate(zip(x, weights)):
            value = round(sample*10**(gain*weight/20))
            struct.pack_into("<h", audio, offset+2*i, value)
    return bytes(audio)


def save(path, pcm):
    with wave.open(str(path), "wb") as stream:
        stream.setparams((1, 2, 48000, 0, "NONE", "NONE"))
        stream.writeframes(pcm)


def sing(source, dest, default, routes=None, reuse=None):
    dry, plan = project(source)
    dest.mkdir(parents=True, exist_ok=False)
    reports = run(dry, dest/"dry", default, routes, strict=True, reuse=reuse)
    results = []
    for i, report in enumerate(reports):
        job, pcm, _ = previous(dest/"dry", i)
        rows = plan[job["voice"]["id"]]
        wet = apply(pcm, job["pcm"]["startFrame"], rows)
        save(dest/f"{i}.wav", wet)
        results.append((job, report, wet))
    layout = _mix_plan([(None, j) for j, _, _ in results])
    mix = _mix_pcm(layout, results)
    save(dest/"mix.wav", mix)
    audit = dict(sourceSha256=digest(source), drySourceSha256=digest(dry), accents=plan,
                 pcm=layout["pcm"],
                 voices=[j["voice"]["id"] for j, _, _ in results],
                 stemPcmSha256=[digest(x) for _, _, x in results], mixPcmSha256=digest(mix))
    (dest/"accents.json").write_bytes(_wire(audit))
    return reports


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reuse", type=Path, help="previous dry/ directory")
    parser.add_argument("score", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("engine", nargs=argparse.REMAINDER)
    args = parser.parse_args()
    if not args.engine:
        parser.error("supply a trusted offline-singing/0.2 engine command")
    sing(args.score.read_bytes(), args.output, args.engine, reuse=args.reuse)
