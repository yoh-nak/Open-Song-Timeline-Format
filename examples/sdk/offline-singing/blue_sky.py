"""Render a two-part Japanese phrase with explicit IPA and three tempo segments."""
import json
from pathlib import Path
import sys

from negotiate import run

HERE = Path(__file__).resolve().parent
TEXT = "ぱたぱたとはねをひろげてあおいそらへ"
KANA = "パタパタトハネオヒロゲテアオイソラエ"
IPA = "pa ta pa ta to ha ne o hi ɾo ɡe te a o i so ɾa e".split()
STARTS = (0, 240, 480, 720, 960, 1920, 2400, 2640, 2880, 3120, 3360, 3600,
          4320, 4560, 4800, 5040, 5520, 5760)
LEAD = (62, 65, 64, 65, 69, 67, 69, 70, 69, 67, 65, 64, 65, 67, 69, 72, 69, 62)
LOWER = (53, 57, 55, 57, 62, 58, 60, 62, 60, 58, 57, 55, 57, 58, 60, 65, 60, 53)
BASE = ["--glottal", "--legato", "--soft-s", "--soft-onset", "--sibilant", "--aspirate",
        "--bilabial-p", "--alveolar-t", "--velar-g", "--tap-r", "--nasal-n",
        "--vibrato", "--phrase-dynamics", "--soft-ending", "--vowel-entry"]
OPTIONS = ["--tap-smooth", "--nasal-blend", "--rest-entry", "--breath-variation",
           "--syllable-slide", "--vowel-blend", "--short-vowels", "--vowel-level",
           "--brief-overlap", "--vowel-core", "--quick-voicing", "--air-level", "--release-bridge"]


def engine(profile, connected=True):
    return [sys.executable, str(HERE / "continuous.py"), "--singer", profile]+BASE+(
        OPTIONS if connected else [])


def score():
    # Use the bundled two-track container, replacing all lyric and note bindings.
    song = json.loads((HERE / "mixed.ostf").read_bytes())
    song["song"]["title"] = "あおいそらへ"
    song["timeline"]["tempoChanges"] = [dict(at=0, bpm=120), dict(at=2400, bpm=100),
                                         dict(at=5760, bpm=80)]
    lyrics = song["lyrics"]
    phrase = lyrics["phrases"][0]
    phrase["text"] = TEXT
    lyrics["units"] = [dict(id=f"sky.u{i}", phraseId=phrase["id"], text=text, pronunciation=kana,
                            phonetics=[dict(alphabet="ipa", language="ja", symbols=list(ipa))])
                       for i, (text, kana, ipa) in enumerate(zip(TEXT, KANA, IPA, strict=True))]
    lyrics["alignments"] = []
    for track, pitches in zip(song["tracks"], (LEAD, LOWER), strict=True):
        clip = track["clips"][0]
        clip.update(start=960, duration=6720, notes=[])
        perf = clip["vocalPerformances"][0]
        perf["phonemeEvents"] = []
        prefix = track["id"]
        for i, (at, midi, ipa) in enumerate(zip(STARTS, pitches, IPA, strict=True)):
            key = f"{prefix}.n{i}"
            end = (STARTS+(6720,))[i+1] - (240 if i in (4, 11) else 0)
            lyrics["alignments"].append(dict(id=f"link.{key}", voiceId=perf["voiceId"],
                                             unitIds=[f"sky.u{i}"], noteIds=[key]))
            clip["notes"].append(dict(id=key, start=at, duration=end-at, pitch=midi))
            advance = 0 if len(ipa) == 1 else (160 if 1 <= i <= 4 else 96)
            events = perf["phonemeEvents"]
            if advance and i and i not in (5, 12):
                events[-1]["duration"] -= advance
            for j, symbol in enumerate(ipa):
                consonant = j == 0 and advance
                events.append(dict(id=f"{key}.p{j}", unitId=f"sky.u{i}", noteId=key, alphabet="ipa",
                                   symbol=symbol, start=at-advance if consonant else at,
                                   duration=advance if consonant else end-at))
        perf["pitchCurves"] = [dict(id=f"{prefix}.bend", targetNoteId=f"{prefix}.n4",
                                    unit="cents", interpolation="linear",
                                    points=[dict(at=960, value=0), dict(at=1560, value=25),
                                            dict(at=1680, value=0)])]
    return json.dumps(song, ensure_ascii=False, indent=2).encode()


def duet(folder, connected=True, prior=None, source=None):
    return run(score() if source is None else source, folder, engine("compact-wide", connected),
               routes={"voice.lead": engine("extended", connected)}, strict=True, mix=True, reuse=prior)


if __name__ == "__main__":
    root = Path(sys.argv[1])
    root.mkdir(parents=True, exist_ok=False)
    (root / "blue-sky.ostf").write_bytes(score())
    duet(root / "duet")
