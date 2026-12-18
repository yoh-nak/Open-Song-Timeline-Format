"""Check bounded level correction on high vowel glides and the bilingual duet."""
import base64
import json
from pathlib import Path
import sys
import tempfile

from blind_vowels import PROFILES, VOWELS, command, stimulus
from check_blue_sky import matched_mix
from check_carry_resonance import level_span
from check_long_vowel import connected, contour
from check_mixed_entries import frequency
from check_palatal_flow import compare, samples
from continuous import PROFILES as TRACTS, render
from negotiate import run
from reuse import previous
from wind_song import encode, lead_choices, wind


def check_pair(root, before, after, voice, boundaries):
    old, raw, baseline = previous(root / before, voice)
    job, pcm, states = previous(root / after, voice)
    for key in ("sourceSha256", "notes", "units", "phonemes", "pitchCurves", "pcm"):
        assert old[key] == job[key]
    assert states == baseline
    x, y = samples(raw), samples(pcm)
    assert max(map(abs, y)) < 32767
    origin = job["pcm"]["startFrame"]
    cursor = 0
    spans = []
    for boundary in boundaries:
        edge = boundary-origin
        # Both edges of each 48 ms glide and everything outside are bit identical.
        assert x[cursor:edge-2304+1] == y[cursor:edge-2304+1]
        cursor = edge-1
        spans.append([level_span(z, edge) for z in (x, y)])
    assert x[cursor:] == y[cursor:]
    return spans, job, pcm, states


def verify(root):
    metrics = {}
    for midi in (72, 79):
        source = stimulus(midi)
        (root / f"vowels-{midi}.ostf").write_bytes(source)
        a, b = f"{midi}-detail", f"{midi}-balanced"
        for label, flags in ((a, []), (b, ["--carry-balance"])):
            run(source, root / label, command(PROFILES[1], "lower", "detail")+flags,
                routes={"voice.lead": command(PROFILES[0], "lead", "detail")+flags},
                strict=True, mix=True)
        for i, profile in enumerate(PROFILES):
            edges = [30000+24000*j for j in range(6)]
            spans, job, pcm, states = check_pair(root, a, b, i, edges)
            assert all(new <= old for old, new in spans)
            if midi == 79:
                assert spans[2][0]-spans[2][1] > 1.5
            hz = 440*2**((midi-69)/12)
            origin = job["pcm"]["startFrame"]
            x = samples(pcm)
            errors = [abs(frequency(x, edge-origin+3840, hz)-hz) for edge in edges]
            assert max(errors) < .1
            metrics[f"{profile}/{midi}"] = dict(spanDb=dict(zip(VOWELS, spans)), maxErrorHz=max(errors))
            print(profile, midi, [[round(n, 3) for n in pair] for pair in spans], flush=True)
            for k in (4, 5):
                first = states[k]["frame"]
                offset = first-origin
                shape = dict(job["pcm"], startFrame=first, frameCount=job["pcm"]["frameCount"]-offset)
                part = dict(job, resume=states[k], pcm=shape, phonemes=job["phonemes"][k:])
                result = render(part, job["capabilities"], TRACTS[profile])
                assert base64.b64decode(result["audio"]) == pcm[2*offset:]
                assert result["checkpoints"] == states[k:]

    song = json.loads(wind())
    notes = song["tracks"][0]["clips"][0]["notes"]
    for n, pitch in zip(notes, (72, 79, 79, 72)):
        n["pitch"] = pitch
    data = encode(song)
    (root / "wind-g5.ostf").write_bytes(data)

    def save(label, source=data, prior=None, balanced=True):
        lead = connected("extended", "lead")+["--carry-resonance", "--carry-detail"]
        if balanced:
            lead.append("--carry-balance")
        return run(source, root / label, connected("compact-wide", "lower"),
                   routes={"voice.lead": lead}, strict=True, mix=True,
                   voice_choices={"voice.lead": lead_choices(source)}, reuse=root / prior if prior else None)

    save("before", balanced=False)
    modes = save("after", prior="before")
    assert [r["mode"] for r in modes] == ["full", "reused"]
    assert previous(root / "before", 1) == previous(root / "after", 1)
    spans, _, pcm, _ = check_pair(root, "before", "after", 0, (30000, 42000))
    print("Wind", spans, flush=True)
    assert all(old-new > 1 for old, new in spans)
    metrics["wind"] = spans
    contours = [contour(samples(pcm), edge, 523.25, 783.99) for edge in (8400, 20400)]
    for row in (contours[0], contours[1][::-1]):
        assert all(a < b for a, b in zip(row, row[1:]))
        assert abs(row[0]-523.25) < .5 and abs(row[-1]-783.99) < .5
    metrics["contoursHz"] = contours
    compare(root / "lead-ab.wav", (samples(previous(root / "before", 0)[1]), samples(pcm)))
    matched_mix(root)
    notes[3]["pitch"] = 74
    edited = encode(song)
    modes = save("partial", edited, "after")
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    save("fresh", edited)
    assert previous(root / "partial", 0) == previous(root / "fresh", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    (root / "measurements.json").write_bytes(encode(metrics))


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
