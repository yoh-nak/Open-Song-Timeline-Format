"""Compare explicit kʲ with k, including vowel-only resumes and a singer change."""
import base64
import json
import math
from pathlib import Path
import struct
import sys
import tempfile

from check_legato import matched
from check_mapping import COMPACT
from check_melisma import pitch
from check_nasal_n import amplitude
from check_velar_k import VELAR, koko, voice
from check_voice_choices import encode
from continuous import EXTENDED, render
from negotiate import UnsupportedPhonemes, run
from reuse import previous

PALATAL = VELAR + ["--palatal-k"]


def pair(front):
    score = json.loads(koko(120))
    text = "きゃ" if front else "か"
    symbol = "kʲ" if front else "k"
    score["song"]["title"] = score["lyrics"]["phrases"][0]["text"] = "か"+text
    for unit, kana, onset in zip(score["lyrics"]["units"], ("か", text), ("k", symbol), strict=True):
        unit.update(text=kana, pronunciation="キャ" if kana == "きゃ" else "カ")
        unit["phonetics"][0]["symbols"] = [onset, "a"]
    events = score["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
    for event, phone in zip(events, ("k", "a", symbol, "a"), strict=True):
        event["symbol"] = phone
    return encode(score)


def front_ratio(samples, start):
    # Relative energy around the sixth and seventh harmonics vs second and third.
    x = samples[start+480:start+1440]
    def energy(indices):
        return sum(amplitude(x, 349.23*i)**2 for i in indices)
    return 10*math.log10(energy((6, 7))/energy((2, 3)))


def verify(root):
    plain, front = pair(False), pair(True)
    for label, data in (("kaka", plain), ("kakya", front)):
        (root / (label+".ostf")).write_bytes(data)

    def save(label, data, engine=PALATAL, prior=None):
        return run(data, root / label, VELAR, routes={"voice.lead": engine}, strict=True, mix=True,
                   reuse=root / prior if prior else None)

    try:
        save("blocked", front, VELAR)
    except UnsupportedPhonemes as exc:
        assert exc.report["unsupportedEventCount"] == 1
        assert exc.report["voices"][0]["unsupported"][0]["symbol"] == "kʲ"
    else:
        raise AssertionError("plain k accepted kʲ")
    save("legacy", plain, VELAR)
    save("kaka", plain)
    assert previous(root / "legacy", 0)[1] == previous(root / "kaka", 0)[1]
    modes = save("kakya", front, prior="kaka")
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    save("fresh", front)
    for i in (0, 1):
        assert previous(root / "kakya", i) == previous(root / "fresh", i)
    assert (root / "kakya/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    old, new = matched(root, ("kaka", "kakya")).values()
    job, pcm, states = previous(root / "kakya", 0)
    assert [e["symbol"] for e in job["phonemes"]] == ["k", "a", "kʲ", "a"]
    assert [e["startFrame"] for e in job["phonemes"]] == [21000, 24000, 72000, 78000]
    split = 78000-job["pcm"]["startFrame"]
    assert old[:split-1536] == new[:split-1536]
    values = [front_ratio(x, split) for x in (old, new)]
    hz = [pitch(x, split+4800) for x in (old, new)]
    print("Early high/low dB", values, "settled Hz", hz, flush=True)
    assert values[1] > values[0]+6 and all(abs(f-349.23) < .5 for f in hz)
    contour = [pitch(new, split+48*t-424, 720) for t in range(15, 86, 5)]
    print("Peak onset error Hz", max(abs(f-349.23) for f in contour), flush=True)
    assert all(abs(f-349.23) < 1.5 for f in contour)
    shape = dict(job["pcm"], startFrame=78000, frameCount=job["pcm"]["frameCount"]-split)
    suffix = dict(job, resume=states[-1], pcm=shape, phonemes=job["phonemes"][-1:])
    answer = render(suffix, job["capabilities"], EXTENDED)
    assert base64.b64decode(answer["audio"]) == pcm[2*split:]
    save("compact", front, COMPACT + ["--glottal", "--velar-k", "--palatal-k"])
    compact, alt, _ = previous(root / "compact", 0)
    assert compact["pcm"] == job["pcm"] and not compact["unsupported"]
    assert abs(pitch(struct.unpack(f"<{len(alt)//2}h", alt), split+4800)-349.23) < .5
    (root / "measurements.json").write_bytes(encode(dict(earlyDb=values, settledHz=hz, onsetHz=contour)))
    score = json.loads(voice())
    score["lyrics"]["units"][0]["phonetics"][0]["symbols"][0] = "kʲ"
    score["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"][0]["symbol"] = "kʲ"
    data = encode(score)
    (root / "voice.ostf").write_bytes(data)
    save("ki", voice())
    save("voice", data)
    a, b = matched(root, ("ki", "voice")).values()
    assert a[1500:3000] != b[1500:3000]
    assert a[133464:135000] == b[133464:135000]
    assert previous(root / "ki", 1)[1] == previous(root / "voice", 1)[1]
    print("Strict diagnostic, legacy k, compact pitch, vowel resume and exact partial mix verified")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
