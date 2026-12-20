"""Create a new mixed transfer candidate after note, vowel or /s/ onset edits."""
import argparse
from fractions import Fraction
import json
from pathlib import Path

from make_transfer import HERE, digest, encode, package
from ostf_sdk import OstfpLimits, open_project
from ostf_sdk._offline_singing import _clock, _requests
from ostf_sdk._singing_transport import _wire


def read_prior(path, pin):
    data = path.read_bytes()
    if digest(data) != pin:
        raise ValueError("unconfirmed project")
    project = open_project(data, OstfpLimits(max_archive_bytes=2_000_000, max_expanded_bytes=2_000_000,
                                            max_members=8))

    def read(name):
        return project.read_member(name).copy_bytes()

    manifest = json.loads(read("manifest.json"))
    source = read("score.ostf")
    t = json.loads(read("assets/transfer.json"))
    if (manifest["projectId"] != "singing-transfer" or manifest["documents"] or manifest["bindings"]
            or project.score_path != "score.ostf" or t["profile"] != "singing-transfer/2"
            or t["scoreSha256"] != digest(source) or t["model"] is not None or t["voicebank"] is not None
            or t["engine"] != dict(id="continuous", version="1", sha256=digest((HERE/"continuous.py").read_bytes()))):
        raise ValueError("expected the mixed reference package and matching engine")
    assets = {a["id"]: a for a in manifest["assets"]}
    prior = {}
    requests = _requests(source)
    if [j["voice"]["id"] for j in requests] != ["voice.lead", "voice.lower"]:
        raise ValueError("unexpected voices")
    for j, saved in zip(requests, t["voices"], strict=True):
        if _wire(j) != _wire(saved["request"]):
            raise ValueError("stale source request")
        for singer, r in zip(("extended", "compact"), saved["renders"], strict=True):
            key = j["voice"]["id"] + "." + singer
            a = assets[key]
            if (r["assetId"] != key or a["purpose"] != "audioSource" or a["mediaType"] != "audio/wav"
                    or a["path"] != f"assets/{key}.wav"):
                raise ValueError("wrong audio binding")
            prior[key] = j, r, read(a["path"])
    if set(assets) != set(prior) | {"transfer"} or assets["transfer"]["path"] != "assets/transfer.json":
        raise ValueError("unexpected assets")
    return json.loads(source), prior


def advance_for_ms(frame, tick, ms):
    """Invert the absolute frame clock. Prefer the shorter lead on a tie."""
    if not isinstance(ms, (str, int)) or isinstance(ms, bool) or len(str(ms)) > 16:
        raise ValueError("expected milliseconds")
    parts = str(ms).split(".")
    if len(parts) > 2 or not all(p.isascii() and p.isdigit() for p in parts):
        raise ValueError("expected decimal milliseconds")
    target = frame(tick) - Fraction(str(ms))*48
    if not 0 <= target < frame(tick):
        raise ValueError("advance outside score")
    lo, hi = 0, tick
    while lo < hi:
        mid = (lo+hi)//2
        if frame(mid) < target:
            lo = mid+1
        else:
            hi = mid
    start = min((lo, max(0,lo-1)), key=lambda t: abs(frame(t)-target))
    if start == tick:
        raise ValueError("advance rounds to zero ticks")
    return tick-start


def syllable_events(lyrics, clip, unit_id, original, advance, ms, frame, timings):
    perf, = clip["vocalPerformances"]
    link, = [a for a in lyrics["alignments"] if a["voiceId"] == perf["voiceId"]
             and a["unitIds"] == [unit_id]]
    note_id, = link["noteIds"]
    note, = [n for n in clip["notes"] if n["id"] == note_id]
    events = perf["phonemeEvents"]
    group = [e for e in events if e["unitId"] == unit_id]
    if ([e["symbol"] for e in group] not in (original, original[1:])
            or any(e["alphabet"] != "ipa" or e.get("namespace") is not None
                   or e.get("noteId", note_id) != note_id for e in group)
            or group[-1]["start"] != note["start"]):
        raise ValueError("expected aligned /s/ and vowel or vowel-only part")
    if len(group) == 2:
        onset, nucleus = group
        tick = clip["start"] + nucleus["start"]
        if ms is not None:
            advance = advance_for_ms(frame, tick, ms)
        if onset["start"] + onset["duration"] != nucleus["start"]:
            raise ValueError("noncontiguous onset")
        if advance is not None and advance != onset["duration"]:
            # Only share the boundary with an adjacent, explicitly timed vowel.
            i = events.index(onset)
            previous = events[i-1] if i else None
            start = nucleus["start"] - advance
            if (not previous or previous["start"] + previous["duration"] != onset["start"]
                    or previous["alphabet"] != "ipa" or previous.get("namespace") is not None
                    or previous["symbol"] not in ("a","i","u","e","o","ɑ","ɯ","ɛ","y")
                    or start <= previous["start"]):
                raise ValueError("advance requires an adjacent vowel with remaining duration")
            previous["duration"] = start - previous["start"]
            onset.update(start=start, duration=advance)
        if timings is not None:
            start = frame(clip["start"] + onset["start"])
            timings.append(dict(voiceId=perf["voiceId"], eventId=onset["id"], startFrame=start,
                                endFrame=frame(tick), ticks=onset["duration"], frames=frame(tick)-start))
    return group


def edit(score, pitch=None, vowel=None, syllable=None, advance_ticks=None, advance_ms=None, timings=None):
    if vowel and syllable:
        raise ValueError("choose one lyric edit")
    if advance_ticks is not None and (not syllable or type(advance_ticks) is not int or advance_ticks <= 0):
        raise ValueError("positive advance ticks require a syllable")
    if advance_ms is not None and (not syllable or advance_ticks is not None):
        raise ValueError("choose one advance unit for a syllable")
    frame = _clock(score)
    clips = [track["clips"][0] for track in score["tracks"]]
    if pitch:
        note_id, midi = pitch
        note, = [n for c in clips for n in c["notes"] if n["id"] == note_id]
        if not 0 <= int(midi) <= 127:
            raise ValueError("MIDI pitch out of range")
        note["pitch"] = int(midi)
    if vowel or syllable:
        unit_id, text, pronunciation, *symbols = vowel or syllable
        lyrics = score["lyrics"]
        unit, = [u for u in lyrics["units"] if u["id"] == unit_id]
        phones, = unit["phonetics"]
        original = phones["symbols"]
        if syllable and (len(original) != 2 or original[0] != "s" or symbols[:-1] != ["s"]):
            raise ValueError("only /s/ plus a vowel is supported")
        if vowel and (len(original) != 1 or len(symbols) != 1):
            raise ValueError("expected a shared single vowel")
        old, symbol = original[-1], symbols[-1]
        if (phones["alphabet"] != "ipa" or symbol not in ("a","i","u","e","o")
                or not text.strip() or not pronunciation.strip()):
            raise ValueError("expected a shared single vowel and explicit reading")
        phrase, = [p for p in lyrics["phrases"] if p["id"] == unit["phraseId"]]
        units = [u for u in lyrics["units"] if u["phraseId"] == phrase["id"]]
        if phrase["text"] != " ".join(u["text"] for u in units):
            raise ValueError("unsupported phrase layout")
        has_onset = False
        for c in clips:
            if syllable:
                group = syllable_events(lyrics, c, unit_id, original, advance_ticks, advance_ms, frame, timings)
                has_onset |= len(group) == 2
                event = group[-1]
            else:
                event, = [e for e in c["vocalPerformances"][0]["phonemeEvents"] if e["unitId"] == unit_id]
            if event["symbol"] != old or event["alphabet"] != "ipa" or event.get("namespace") is not None:
                raise ValueError("ambiguous timed vowel")
            event["symbol"] = symbol
        if syllable and not has_onset:
            raise ValueError("missing timed onset")
        unit.update(text=text, pronunciation=pronunciation)
        phones["symbols"] = symbols
        phrase["text"] = " ".join(u["text"] for u in units)
    return encode(score)


def update(path, pin, output, pitch=None, vowel=None, syllable=None, advance_ticks=None, advance_ms=None):
    if not pitch and not vowel and not syllable:
        raise ValueError("specify an edit")
    score, prior = read_prior(path, pin)
    timings = []
    source = edit(score, pitch, vowel, syllable, advance_ticks, advance_ms, timings)
    reports = {}
    new_pin = package(output, source, True, prior, reports)
    return dict(sha256=new_pin, renders=reports, **({"onsets":timings} if timings else {}))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path)
    parser.add_argument("pin")
    parser.add_argument("output", type=Path)
    parser.add_argument("--pitch", nargs=2, metavar=("NOTE_ID","MIDI"))
    parser.add_argument("--vowel", nargs=4, metavar=("UNIT_ID","TEXT","READING","IPA"))
    parser.add_argument("--syllable", nargs=5, metavar=("UNIT_ID","TEXT","READING","ONSET","VOWEL"))
    parser.add_argument("--advance-ticks", type=int)
    parser.add_argument("--advance-ms")
    print(json.dumps(update(**vars(parser.parse_args()))))
