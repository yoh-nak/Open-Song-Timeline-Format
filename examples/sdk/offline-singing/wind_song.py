"""Two languages in one melody, with an explicit policy for a limited singer."""
import json
from pathlib import Path
import argparse

from blue_sky import engine, score
from negotiate import run

TITLE = "ひゅうひゅうと かぜがうたうよ Oh, tu es ma musique"
WORDS = "ひゅ う ひゅ う と か ぜ が う た う よ Oh tu es ma mu sique".split()
READINGS = "ヒュ ウ ヒュ ウ ト カ ゼ ガ ウ タ ウ ヨ oh tu es ma mu sique".split()
IPA = "çɯ ɯ çɯ ɯ to ka ze ɡa ɯ ta ɯ jo o ty ɛ ma my zik".split()
# Deliberate lossy choices for this phrase, never a general translation rule.
SUBSTITUTES = {("ja", "ɯ"): "u", ("fr", "y"): "u", ("fr", "ɛ"): "e"}


def encode(value):
    return json.dumps(value, ensure_ascii=False, indent=2).encode()


def wind():
    song = json.loads(score())
    lyrics = song["lyrics"]
    song["song"]["title"] = lyrics["phrases"][0]["text"] = TITLE
    for i, (unit, text, reading, phones) in enumerate(zip(
            lyrics["units"], WORDS, READINGS, IPA, strict=True)):
        language = "ja" if i < 12 else "fr"
        unit.update(text=text, pronunciation=reading)
        unit["phonetics"] = [dict(alphabet="ipa", language=language, symbols=list(phones))]
        alt = [SUBSTITUTES.get((language, p), p) for p in phones]
        if alt != list(phones):
            unit["phonetics"].append(dict(alphabet="ipa", language=language, symbols=alt))
    for track in song["tracks"]:
        clip = track["clips"][0]
        perf = clip["vocalPerformances"][0]
        events = perf["phonemeEvents"] = []
        for i, (note, symbols) in enumerate(zip(clip["notes"], IPA, strict=True)):
            at = note["start"]
            end = at+note["duration"]
            # The final k closes the held i within the last note.
            advance = 96 if len(symbols) > 1 else 0
            if advance and i and i not in (5, 12):
                events[-1]["duration"] -= advance
            edges = ([at-advance] if advance else []) + [at] + ([end-96] if len(symbols) == 3 else []) + [end]
            for j, symbol in enumerate(symbols):
                events.append(dict(id=f"{note['id']}.p{j}", unitId=lyrics["units"][i]["id"],
                                   noteId=note["id"], alphabet="ipa", symbol=symbol,
                                   start=edges[j], duration=edges[j+1]-edges[j]))
    return encode(song)


def lead_choices(source):
    return voice_choices(source, 0)


def voice_choices(source, track):
    song = json.loads(source)
    perf = song["tracks"][track]["clips"][0]["vocalPerformances"][0]
    choices = []
    for unit in song["lyrics"]["units"]:
        phones = unit["phonetics"]
        if len(phones) == 1:
            continue
        ids = [e["id"] for e in perf["phonemeEvents"] if e["unitId"] == unit["id"]]
        choices.append(dict(voiceId=perf["voiceId"], unitId=unit["id"], language=phones[0]["language"],
                            eventIds=ids, sourceSymbols=phones[0]["symbols"],
                            candidates=[p["symbols"] for p in phones]))
    return encode(dict(format="ipa-choice/5", choices=choices))


def singer(profile):
    return engine(profile)+["--palatal-h", "--palatal-opening", "--palatal-flow", "--linked-palatal", "--velar-k",
                            "--nasal-m", "--fricative-z", "--z-blend", "--glide-j", "--glide-balance"]


BREATH = ["--short-rest", "--rest-dynamics", "--breath-release", "--gradual-release"]


def connected_singer(profile):
    return singer(profile)+["--z-slide", "--settle-entry", "--t-burst-balance"]+BREATH


def supported_lead(profile):
    # The high melody loses /m/ energy. The lower line already carries it.
    return connected_singer(profile)+["--nasal-closure", "--nasal-support", "--nasal-balance"]


def wind_sustains(source):
    """Explicit performance choices for the two written ひゅう pairs in this song."""
    score = json.loads(source)
    result = {}
    for track in score["tracks"]:
        perf = track["clips"][0]["vocalPerformances"][0]
        events = {e["id"]: e for e in perf["phonemeEvents"]}
        voice = perf["voiceId"]
        flags = result[voice] = []
        for n in (0, 2):
            # Check the authored phones before substitutions can merge distinct vowels.
            stem = voice.removeprefix("voice.")
            left = events.get(f"{stem}.n{n}.p1")
            right = events.get(f"{stem}.n{n+1}.p0")
            if (left and right and left["symbol"] == right["symbol"] == "ɯ"
                    and left["alphabet"] == right["alphabet"] == "ipa"
                    and left.get("namespace") is None and right.get("namespace") is None
                    and left["start"]+left["duration"] == right["start"]):
                flags.extend(["--carry-vowel", left["id"], right["id"]])
    return result


def sing(source, folder, lead, prior=None, choices=True, inspect=False, *, sustain=False):
    flags = wind_sustains(source) if sustain else {}
    melody = supported_lead(lead)+["--nasal-slide"]+flags.get("voice.lead", [])
    lower = connected_singer("compact-wide")+flags.get("voice.lower", [])
    if flags.get("voice.lower"):
        lower.append("--low-carry")
    return run(source, folder, lower, routes={"voice.lead": melody},
               voice_choices={"voice.lead": lead_choices(source)} if choices else None,
               strict=True, mix=True, reuse=prior, inspect_only=inspect)


def demo(root, *, sustain=False):
    source = wind()
    (root / "wind.ostf").write_bytes(source)
    (root / "lead.json").write_bytes(lead_choices(source))
    native = sing(source, root / "before", "extended", sustain=sustain)
    limited = sing(source, root / "after", "compact", root / "before", sustain=sustain)
    wide = sing(source, root / "wide", "compact-wide", root / "after", sustain=sustain)
    # Preserve the authored and rendered phones even when the engine reports
    # a selected alternative as native to its own inventory.
    changes = {}
    for label, reports in (("before", native), ("after", limited), ("wide", wide)):
        changes[label] = [d for d in reports[0]["ipaDecisions"] if d["source"] != d["requested"]]
    (root / "substitutions.json").write_bytes(encode(changes))
    return native, limited, wide


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("folder", type=Path)
    parser.add_argument("--sustain", action="store_true", help="connect both opening long vowels")
    args = parser.parse_args()
    root = args.folder
    root.mkdir(parents=True, exist_ok=False)
    demo(root, sustain=args.sustain)
