"""Exercise the vowel-only duet preview on JA/ES harmony and unison."""
import json
from pathlib import Path
import sys
from unittest.mock import patch

from check_low_air_flow import TRIAL, encode, phrase, sing
from check_long_breath import db
from check_palatal_flow import compare
from duet_preview import preview, read_stem, save, vowel_mask
from reuse import previous


def unison(vowel):
    score = json.loads(phrase(vowel))
    lead, lower = (track["clips"][0]["notes"] for track in score["tracks"])
    for a, b in zip(lead, lower, strict=True):
        b["pitch"] = a["pitch"]
    return encode(score)


def prepare(root):
    for label, data, prior in (("harmony", phrase("i"), None),
                               ("before", unison("a"), None),
                               ("partial", unison("i"), root / "before"),
                               ("unison", unison("i"), None)):
        (root / f"{label}.ostf").write_bytes(data)
        reports = sing(data, root / label, "extended", True, prior, trial=TRIAL)
        print(label, [r["mode"] for r in reports], flush=True)
        if prior:
            assert all(r["mode"] == "partial" for r in reports)


def controls():
    phone = dict(alphabet="ipa", symbol="a", startFrame=100, endFrame=120)
    job = dict(pcm=dict(startFrame=100, frameCount=20), capabilities=dict(supportedIPA=["a"]),
               phonemes=[phone])
    for change in (dict(symbol="u"), dict(symbol="ɾ"), dict(namespace="private"), dict(alphabet="x")):
        other = dict(phone, startFrame=104, endFrame=110, **change)
        for phones in ([phone, other], [other, phone]):
            mask = vowel_mask(dict(job, phonemes=phones), 22)
            assert mask == bytes([1]*4+[0]*6+[1]*10+[0]*2)
    n = 48000
    a = [16000]*n
    b = [16000]*12000+[-12000]*12000+[16000]*24000
    a[18000] = b[18000] = 32000
    a[9000] = b[9000] = -32768
    allow = bytes([1])*n
    veto = bytearray(allow)
    veto[8000:10000] = bytes(2000)
    for masks in ((allow, veto), (veto, allow)):
        y = preview(a, b, masks=masks)
        assert y[8000:10000] == a[8000:10000]
        assert y[18000] == 32767 and min(y) == -32768
        assert y[-10560:] == a[-10560:]
    assert preview(a, a, masks=(allow, allow)) == a


def verify(root):
    controls()
    rows = {}
    for label in ("harmony", "unison"):
        folder = root / label
        dry = read_stem(folder / "mix.wav")
        old = save(folder)
        new = save(folder, vowels_only=True)
        assert len(new) == len(dry) == 209280 and tuple(new) != dry
        for i in (0, 1):
            job, _, _ = previous(folder, i)
            assert job["pcm"]["startFrame"] == 24000
            allowed = set()
            for p in job["phonemes"]:
                a, b = p["startFrame"]-24000, p["endFrame"]-24000
                if p["symbol"] in ("a", "i", "ɯ", "e", "o"):
                    allowed.update(range(a, b))
                else:
                    assert tuple(new[a:b]) == dry[a:b]
            assert all(a == b or k in allowed for k, (a, b) in enumerate(zip(dry, new)))
        assert tuple(new[-11040:]) == dry[-11040:]
        tap = [db(x, 142200, 3600) for x in (dry, old, new)]
        assert tap[1] < tap[0]-.8 and tap[0] == tap[2]
        rows[label] = dict(tap=tap, changed=sum(a != b for a, b in zip(dry, new)))
        compare(root / f"{label}-comparison.wav", (old, new))
    job, pcm, states = previous(folder, 0)
    with patch("reuse.previous", return_value=(dict(job, requestId="stale"), pcm, states)):
        try:
            save(folder, vowels_only=True)
        except ValueError as exc:
            assert "mix plan" in str(exc)
        else:
            raise AssertionError("mismatched request accepted")
    assert save(root / "partial", vowels_only=True) == new
    assert (root / "partial/vowels.wav").read_bytes() == (root / "unison/vowels.wav").read_bytes()
    (root / "results.json").write_bytes(encode(rows))
    print(rows)


if __name__ == "__main__":
    root = Path(sys.argv[1])
    root.mkdir(parents=True, exist_ok=False)
    prepare(root)
    verify(root)
