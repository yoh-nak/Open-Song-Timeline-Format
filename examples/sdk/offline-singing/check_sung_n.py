"""Measure aligned /n/ on sung Japanese and Spanish syllables."""
import json
from pathlib import Path
from statistics import mean
import sys

from check_join import rms
from check_nasal_focus import step
from check_palatal_flow import samples
from duet_preview import read_stem
from octave_preview import focus, relative_db, save

from check_thirds_fifths import harmony
from first_hearing import command, encode, previous, run

# Keep the two interval patterns, the tempo change and all 14 phone gates.
WORDS = (
    ("たにのね", "ta ni no ne", "ni ca sa", "ni ka sa"),
    ("かにのめ", "ka ni no me", "ni mi ro", "ni mi ɾo"),
    ("なにかな", "na ni ka na", "ni ma pa", "ni ma pa"),
    ("たにまに", "ta ni ma ni", "ni pe sa", "ni pe sa"),
)


def source(index):
    ja, kana, es, ipa = WORDS[index]
    jp = list(zip(["ja"]*4, ja, kana.split(), strict=True))
    sp = list(zip(["es"]*3, es.split(), ipa.split(), strict=True))
    spanish = "ni "+"".join(es.split()[1:])
    units = jp+sp if index < 2 else sp+jp
    title = ja+"、"+spanish if index < 2 else spanish+"、"+ja
    data = json.loads(harmony(index))
    lyrics = data["lyrics"]
    data["song"]["title"] = lyrics["phrases"][0]["text"] = title
    for unit, (lang, text, sound) in zip(lyrics["units"], units, strict=True):
        unit.update(text=text, pronunciation=chr(ord(text)+96) if lang == "ja" else text,
                    phonetics=[dict(language=lang, alphabet="ipa", symbols=list(sound))])
    for track in data["tracks"]:
        phones = track["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
        for phone, symbol in zip(phones, "".join(u[2] for u in units), strict=True):
            phone["symbol"] = symbol
    return encode(data)


def prepare(root):
    root.mkdir(parents=True, exist_ok=False)
    for i in range(len(WORDS)):
        data = source(i)
        (root/f"{i}.ostf").write_bytes(data)
        for name in ("compact", "extended"):
            cmd = command(name)+["--phrase-contour"]
            base = root/f"{i}-{name}"
            run(data, base, cmd, strict=True, mix=True)
            reports = run(data, root/f"{i}-{name}-shift", cmd, strict=True, mix=True, reuse=base,
                          routes={"voice.lower": cmd+["--pulse-phase", str(1/12)]})
            assert [r["mode"] for r in reports] == ["reused", "full"]
            print(i, name, flush=True)


def verify(root):
    rows, total = [], 0
    for i in range(len(WORDS)):
        assert (root/f"{i}.ostf").read_bytes() == source(i)
        for name in ("compact", "extended"):
            label = f"{i}-{name}"
            base, alt, dest = root/label, root/(label+"-shift"), root/(label+"-preview")
            report = save(base, alt, dest, harmony=True, nasal_focus=True)
            folder = alt if report["selected"] else base
            a, b = [previous(folder, k) for k in (0, 1)]
            assert a[0]["pcm"] == b[0]["pcm"] and report["startFrame"] == 21600
            assert [t["bpm"] for t in a[0]["tempos"]] == [120, 100]
            assert {u["phonetics"][0]["language"] for u in a[0]["units"]} == {"ja", "es"}
            x, y = samples(a[1]), samples(b[1])
            u, v = [focus((a[0], b[0]), x, y, nasals=flag)[0] for flag in (False, True)]
            dry, wet = [read_stem(dest/file) for file in ("focused.wav", "nasal.wav")]
            assert len(dry) == len(wet) == 65280
            assert all(t == (m+n)//2 for t, m, n in zip(wet, x, v, strict=True))
            pair = read_stem(dest/"nasal-compare.wav")
            assert len(pair) == 154560 and not any(pair[65280:-65280])
            assert abs(rms(pair[:65280])-rms(pair[-65280:])) < 1
            for k, phone in enumerate(a[0]["phonemes"][::2]):
                if phone["symbol"] != "n":
                    continue
                total += 1
                edge = phone["endFrame"]-21600
                vowel = a[0]["phonemes"][2*k+1]
                end = vowel["endFrame"]-21600
                assert u[edge+576:end] == v[edge+576:end]
                assert u[phone["startFrame"]-21600:edge-1680] == v[phone["startFrame"]-21600:edge-1680]
                changed = u[edge-1680:edge+576] != v[edge-1680:edge+576]
                if (i, name, k) == (2, "compact", 4):
                    assert not changed
                if not changed:
                    continue
                assert vowel["symbol"] == "i"
                row = [step(w, edge, size) for size in (48, 240) for w in (u, v, dry, wet)]
                assert row[1] <= row[0]+.1 and row[3] <= row[2]+.1
                assert row[5] <= row[4] and row[7] <= row[6]
                head = [relative_db(x, w, edge, edge+960) for w in (u, v)]
                assert 0 <= head[1] < head[0]
                rows.append(row+head)
    print("n gates, adjusted, mean steps and head", total, len(rows), list(map(mean, zip(*rows))))
    assert len(rows) == 11


if __name__ == "__main__":
    destination = Path(sys.argv[1])
    prepare(destination)
    verify(destination)
