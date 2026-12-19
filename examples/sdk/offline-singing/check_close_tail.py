"""Render four phrase-final vowels across three registers and both singer profiles."""
from concurrent.futures import ProcessPoolExecutor
import json
import math
from pathlib import Path
import sys

from check_smooth_cadence import CADENCE, compare, db, encode, previous, read_stem, samples, take
from check_stop_routes import phrase
from check_stop_ending import suffix
from check_pulse_phase import pulse_positions
from check_wave_release import song

BASE = CADENCE+["--close-support", "--final-breath"]
ON = BASE+["--close-tail"]
WORDS = {"i": ("なみまに", "na mi ma ni"), "o": ("そのもの", "so no mo no"),
         "e": ("なみのね", "na mi no ne"), "ɯ": ("なみやむ", "na mi ja mɯ")}


def line(vowel, midi):
    data = json.loads(phrase(True))
    lyrics = data["lyrics"]
    if vowel == "u":
        units = json.loads(song())["lyrics"]["units"][:4]
        words = [(u["text"], u["pronunciation"], "ja", "".join(u["phonetics"][0]["symbols"])) for u in units]
        words += [("mi", "mi", "es", "mi"), ("me", "me", "es", "me"), ("nú", "nu", "es", "nu")]
        title = "なみのね、mi menú"
    else:
        kana, ipa = WORDS[vowel]
        words = [(s, s, "es", s) for s in ("mi", "ma", "no")]
        words += [(c, chr(ord(c)+96), "ja", p) for c, p in zip(kana, ipa.split(), strict=True)]
        title = "mi mano、"+kana
    data["song"]["title"] = lyrics["phrases"][0]["text"] = title
    for unit, (word, reading, lang, sound) in zip(lyrics["units"], words, strict=True):
        unit.update(text=word, pronunciation=reading,
                    phonetics=[dict(language=lang, alphabet="ipa", symbols=list(sound))])
    data["timeline"]["tempoChanges"].append(dict(at=2880, bpm=75))
    for track in data["tracks"]:
        clip = track["clips"][0]
        clip["duration"] = 2880
        clip["notes"][-1].update(pitch=midi, duration=960)
        clip["notes"][-2]["pitch"] = midi-2
        events = clip["vocalPerformances"][0]["phonemeEvents"]
        events[-1]["duration"] = 960
        for event, symbol in zip(events, "".join(w[3] for w in words), strict=True):
            event["symbol"] = symbol
    return encode(data)


def prepare(args):
    root, vowel, midi = args
    folder = root/f"{vowel}-{midi}"
    folder.mkdir()
    source = line(vowel, midi)
    (folder/"song.ostf").write_bytes(source)
    off = take(source, folder/"off", BASE, False)
    on = take(source, folder/"on", ON, False, folder/"off")
    assert off == on == ["full", "full"]


def generate(root):
    root.mkdir(parents=True, exist_ok=False)
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(prepare, [(root, vowel, midi) for midi in (74, 50, 62) for vowel in "iueo"]))


def component(x, hz):
    """Amplitude projection at the expected terminal fundamental, in dBFS."""
    angle = math.tau*hz/48000
    c = sum(v*math.cos(angle*i) for i, v in enumerate(x))
    s = sum(v*math.sin(angle*i) for i, v in enumerate(x))
    return 20*math.log10(math.hypot(c, s)*2/len(x)/32768)


def verify(root):
    for midi in (74, 50, 62):
        for vowel in "iueo":
            folder = root/f"{vowel}-{midi}"
            for v, singer in enumerate(("extended", "compact")):
                old, raw, points = previous(folder/"off", v)
                job, pcm, states = previous(folder/"on", v)
                assert job["capabilities"]["closeTail"] and job["requestId"] != old["requestId"]
                assert points == states
                assert all(old[k] == job[k] for k in ("notes", "phonemes", "pitchCurves", "pcm"))
                assert job["phonemes"][-1]["symbol"] == vowel and job["notes"][-1]["midi"] == midi
                if midi != 74 or vowel not in "iu":
                    assert raw == pcm
                    continue
                dry, wet = samples(raw), samples(pcm)
                b = job["pcm"]["frameCount"]
                assert len(wet) == len(dry) == b+480
                assert dry[:b-1440] == wet[:b-1440] and wet[-1] == 0
                assert max(map(abs, wet[b:])) < 128
                start = points[-1]["frame"]-job["pcm"]["startFrame"]
                pos = []
                for request, sound in ((old, raw), (job, pcm)):
                    part = suffix(request, points[-1], len(points)-1)
                    pos.append(pulse_positions(part, sound[2*start:], singer))
                assert pos[0] == pos[1]
                hz = 440*2**((midi-69-.24)/12)
                gain = component(wet[b-960:b], hz)-component(dry[b-960:b], hz)
                assert 3 < gain < 5
                for width in (240, 480, 960):
                    falls = [db(x[b-2*width:b-width])-db(x[b-width:b]) for x in (dry, wet)]
                    print(vowel, singer, width, [round(d, 2) for d in falls], flush=True)
                    assert 0 < falls[1] < falls[0]
                target = folder/f"{singer}.wav"
                compare(target, (dry, wet))
                pair = read_stem(target)
                assert abs(db(pair[:len(dry)])-db(pair[-len(wet):])) < .001


def edited(root):
    data = json.loads(line("i", 74))
    # The original note's consonant starts 32760 frames into a 33888-frame lookahead.
    notes = data["tracks"][0]["clips"][0]["notes"]
    notes[-1]["pitch"] += 1
    modes = take(encode(data), root/"early", ON, False, root/"i-74"/"on")
    assert modes == ["full", "reused"]
    notes[-1]["pitch"] -= 1
    data["timeline"]["tempoChanges"][0]["bpm"] = 110
    take(encode(data), root/"longer", ON, False)
    notes[-1]["pitch"] += 1
    source = encode(data)
    modes = take(source, root/"resumed", ON, False, root/"longer")
    assert modes == ["partial", "reused"]
    take(source, root/"fresh", ON, False)
    for voice in (0, 1):
        assert previous(root/"resumed", voice) == previous(root/"fresh", voice)
    assert (root/"resumed/mix.wav").read_bytes() == (root/"fresh/mix.wav").read_bytes()


if __name__ == "__main__":
    directory = Path(sys.argv[1])
    generate(directory)
    verify(directory)
    edited(directory)
