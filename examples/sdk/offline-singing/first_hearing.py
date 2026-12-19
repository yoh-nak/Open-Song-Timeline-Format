"""Two counterbalanced, one-phrase-per-trial transcription forms."""
import base64
import hashlib
import io
import json
from pathlib import Path
import random
import secrets
import struct
import sys
import unicodedata
import wave

from check_join import rms
from check_palatal_flow import samples
from check_wave_release import song
from negotiate import run
from reuse import previous
from wind_song import encode, supported_lead

# Four Japanese morae and three Spanish syllables in either order.
PHRASES = [
    ("かぜのね", "ka ze no ne", "mi ca sa", "mi ka sa"),
    ("きみのて", "ki mi no te", "te mi ro", "te mi ɾo"),
    ("はなのめ", "ha na no me", "se no ta", "se no ta"),
    ("そらから", "so ɾa ka ɾa", "te to ca", "te to ka"),
    ("ほのかな", "ho no ka na", "mi ma pa", "mi ma pa"),
    ("なみまに", "na mi ma ni", "ca mi no", "ka mi no"),
    ("とりのめ", "to ɾi no me", "me pe sa", "me pe sa"),
    ("やまかぜ", "ja ma ka ze", "me mi ra", "me mi ɾa"),
]


def score(index):
    ja, kana, es, ipa = PHRASES[index]
    jp = [("ja", char, sound) for char, sound in zip(ja, kana.split(), strict=True)]
    sp = [("es", text, sound) for text, sound in zip(es.split(), ipa.split(), strict=True)]
    spanish = es.replace(" ", "")
    if es.split()[0] in ("mi", "te", "me", "se"):
        spanish = es.split()[0]+" "+"".join(es.split()[1:])
    text = ja+"、"+spanish if index < 4 else spanish+"、"+ja
    units = jp+sp if index < 4 else sp+jp
    data = json.loads(song())
    lyrics = data["lyrics"]
    data["song"]["title"] = lyrics["phrases"][0]["text"] = text
    for unit, (lang, word, sound) in zip(lyrics["units"], units, strict=True):
        reading = chr(ord(word)+96) if lang == "ja" else word
        unit.update(text=word, pronunciation=reading,
                    phonetics=[dict(language=lang, alphabet="ipa", symbols=list(sound))])
    for track in data["tracks"]:
        phones = track["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
        for event, symbol in zip(phones, "".join(item[2] for item in units), strict=True):
            event["symbol"] = symbol
    return encode(data)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def audio(x, target):
    output = io.BytesIO()
    scale = target/rms(x)
    y = [round(v*scale) for v in x]
    if max(map(abs, y)) >= 32767 or abs(rms(y)-target) >= 1:
        raise ValueError("bad matched clip")
    with wave.open(output, "wb") as stream:
        stream.setparams((1, 2, 48000, 0, "NONE", "NONE"))
        stream.writeframes(struct.pack(f"<{len(y)}h", *y))
    return output.getvalue()


def command(profile):
    return supported_lead(profile)+["--nasal-slide", "--nasal-register", "--rest-dynamics",
                                    "--s-inflection", "--final-breath", "--breath-release",
                                    "--friction-clock", "--s-flow", "--z-balance",
                                    "--s-release", "--s-onset-level", "--air-onset-level",
                                    "--s-tract-bridge", "--s-rise-control"]


def generate(root, seed=None, *, contour=False):
    template = Path(__file__).with_name("first-hearing.html").read_text(encoding="utf8")
    root.mkdir(parents=True, exist_ok=False)
    seed = secrets.randbits(63) if seed is None else seed
    rng = random.Random(seed)
    profiles = ("compact", "extended")
    renders = {}
    for i in range(len(PHRASES)):
        data = score(i)
        (root/f"{i}.ostf").write_bytes(data)
        for profile in profiles:
            folder = root/f"{i}-{profile}"
            cmd = command(profile)+(["--phrase-contour"] if contour else [])
            run(data, folder, cmd, strict=True)
            job, pcm, _ = previous(folder, 0)
            if job["unsupported"] or job["pcm"]["startFrame"] != 21600 or len(pcm) != 2*65280:
                raise ValueError("incomplete phrase")
            renders[i, profile] = samples(pcm)
        print("rendered", i+1, flush=True)
    target = min(map(rms, renders.values()))
    picks = set(rng.sample(range(4), 2)+rng.sample(range(4, 8), 2))
    order = list(range(8))
    rng.shuffle(order)
    key = dict(seed=seed, rms=target, forms={})
    for form in ("A", "B"):
        rows = key["forms"][form] = []
        public = []
        for i in order:
            profile = profiles[(i in picks) ^ (form == "B")]
            clip = audio(renders[i, profile], target)
            rows.append(dict(sha256=digest(clip), index=i, profile=profile, scoreSha256=digest(score(i))))
            public.append(dict(sha256=digest(clip), wav=base64.b64encode(clip).decode("ascii")))
        (root/f"{form}.html").write_text(template.replace("__TRIALS__", json.dumps(public)), encoding="utf8")
    (root/"key.json").write_bytes(encode(key))


def normalize(text):
    # Literal comparison only. Retain accents and avoid guessing kanji readings.
    text = unicodedata.normalize("NFKC", text).casefold()
    return "".join(chr(ord(c)-96) if "ァ" <= c <= "ヶ" else c for c in text
                   if not c.isspace() and not unicodedata.category(c).startswith("P"))


def summarize(root, answers):
    key = json.loads((root/"key.json").read_bytes())
    fields = {"sha256", "plays", "locked", "first", "repeat"}
    if (not isinstance(answers, list) or len(answers) != 8
            or any(not isinstance(a, dict) or set(a) != fields for a in answers)):
        raise ValueError("expected eight trials")
    for form, trials in key["forms"].items():
        if [r["sha256"] for r in trials] == [a.get("sha256") for a in answers]:
            break
    else:
        raise ValueError("unknown audio or trial order")
    rows = []
    for trial, answer in zip(trials, answers, strict=True):
        i, profile = trial["index"], trial["profile"]
        data = (root/f"{i}.ostf").read_bytes()
        job, pcm, _ = previous(root/f"{i}-{profile}", 0)
        if (digest(data) != trial["scoreSha256"] or digest(data) != job["sourceSha256"]
                or digest(audio(samples(pcm), key["rms"])) != trial["sha256"]):
            raise ValueError("source mismatch")
        expected = json.loads(data)["song"]["title"]
        plays = answer["plays"]
        if type(plays) is not int or plays < 0 or type(answer["locked"]) is not bool:
            raise ValueError("invalid playback state")
        if (not answer["locked"] and plays > 1) or (answer["locked"] and not plays):
            raise ValueError("inconsistent first play")
        row = dict(profile=profile, expected=expected, plays=plays)
        for field, eligible in (("first", answer["locked"]), ("repeat", plays >= 2)):
            value = answer[field]
            if value is not None and (not isinstance(value, str) or not eligible):
                raise ValueError("invalid transcription")
            row[field] = value
            row[field+"Match"] = normalize(value) == normalize(expected) if value and value.strip() else None
        rows.append(row)
    counts = {}
    for field in ("firstMatch", "repeatMatch"):
        values = [r[field] for r in rows if r[field] is not None]
        counts[field] = dict(answered=len(values), exact=sum(values), unanswered=8-len(values))
    return dict(form=form, counts=counts, trials=rows)


if __name__ == "__main__":
    if len(sys.argv) == 2:
        generate(Path(sys.argv[1]))
    elif len(sys.argv) == 3 and sys.argv[1] == "--phrase-contour":
        generate(Path(sys.argv[2]), contour=True)
    elif len(sys.argv) == 3:
        sys.stdout.buffer.write(encode(summarize(Path(sys.argv[1]), json.loads(Path(sys.argv[2]).read_bytes()))))
    else:
        raise SystemExit("first_hearing.py [--phrase-contour] NEW_FOLDER | FOLDER ANSWERS.json")
