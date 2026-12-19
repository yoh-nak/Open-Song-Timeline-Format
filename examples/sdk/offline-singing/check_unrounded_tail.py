"""Compare native Japanese /ɯ/ with a host-approved /u/ approximation."""
import sys
from pathlib import Path

from check_close_tail import BASE, ON, compare, db, encode, line, previous, read_stem, samples
from check_phrase_v2 import COMPACT, EXTENDED, capabilities, run
from check_pulse_phase import pulse_positions
from check_stop_ending import suffix
from negotiate import UnsupportedPhonemes

WIDE = COMPACT[:-1]+["compact-unrounded"]


def generate(root):
    root.mkdir(parents=True)
    source = line("ɯ", 74)
    (root/"song.ostf").write_bytes(source)
    try:
        run(source, root/"blocked", COMPACT+ON, {"voice.lead": EXTENDED+ON}, strict=True)
    except UnsupportedPhonemes as exc:
        report = exc.report
        assert report["unsupportedEventCount"] == report["blockedVoiceCount"] == 1
        assert report["voices"][1]["unsupported"][0]["symbol"] == "ɯ"
        (root/"blocked.json").write_bytes(encode(report))
    else:
        raise AssertionError("expected one unsupported Japanese vowel")
    policy = encode(dict(format="ipa-map/1", engines={
        capabilities(COMPACT+ON)["engineId"]: [{"language": "ja", "from": "ɯ", "to": "u"}]}))
    (root/"policy.json").write_bytes(policy)
    prior = None
    for name, lead, lower, flags, mapping, modes in (
            ("off", EXTENDED, WIDE, BASE, None, ["full", "full"]),
            ("on", EXTENDED, WIDE, ON, None, ["full", "full"]),
            ("mapped", EXTENDED, COMPACT, ON, policy, ["reused", "full"]),
            ("swap", COMPACT, EXTENDED, ON, policy, ["full", "full"])):
        reports = run(source, root/name, lower+flags, {"voice.lead": lead+flags},
                      strict=True, mix=True, reuse=prior, ipa_map=mapping)
        assert [r["mode"] for r in reports] == modes
        for r, command in zip(reports, (lead, lower), strict=True):
            if mapping is None:
                assert "ipaDecisions" not in r
                continue
            changes = [(d["language"], d["source"], d["requested"]) for d in r["ipaDecisions"]
                       if d["action"] == "approximation"]
            assert changes == ([("ja", "ɯ", "u")] if command == COMPACT else [])
        prior = root/name
        print(name, modes, flush=True)
    run(source, root/"fresh", COMPACT+ON, {"voice.lead": EXTENDED+ON},
        strict=True, mix=True, ipa_map=policy)
    assert (root/"fresh/mix.wav").read_bytes() == (root/"mapped/mix.wav").read_bytes()


def verify(root):
    for v, profile in enumerate(("extended", "compact-unrounded")):
        before, dry, states = previous(root/"off", v)
        after, wet, points = previous(root/"on", v)
        assert states == points and before["phonemes"] == after["phonemes"]
        assert previous(root/"fresh", v) == previous(root/"mapped", v)
        offset = points[-1]["frame"]-after["pcm"]["startFrame"]
        phases = [pulse_positions(suffix(job, points[-1], len(points)-1), pcm[2*offset:], profile)
                  for job, pcm in ((before, dry), (after, wet))]
        assert phases[0] and phases[0] == phases[1]
        assert after["phonemes"][-1]["symbol"] == "ɯ"
        for name, mapped in (("on", False), ("mapped", v == 1), ("swap", v == 0)):
            job, pcm, _ = previous(root/name, v)
            assert all(job[k] == before[k] for k in ("sourceSha256", "units", "notes", "pitchCurves", "pcm"))
            phones = before["phonemes"]
            assert job["phonemes"] == phones[:-1]+[dict(phones[-1], symbol="u" if mapped else "ɯ")]
            assert len(pcm) == len(dry) and any(pcm[-2880:-960])
        a, b = samples(dry), samples(wet)
        end = after["pcm"]["frameCount"]
        assert a[:end-1440] == b[:end-1440] and len(b) == end+480 and b[-1] == 0
        for width in (240, 480, 960):
            drops = [db(x[end-2*width:end-width])-db(x[end-width:end]) for x in (a, b)]
            print(profile, width, [round(d, 2) for d in drops], flush=True)
            assert 0 < drops[1] < drops[0]
        target = root/f"{profile}.wav"
        compare(target, (a, b))
        pair = read_stem(target)
        assert abs(db(pair[:len(a)])-db(pair[-len(b):])) < .001
    native = samples(previous(root/"on", 1)[1])
    mapped = samples(previous(root/"mapped", 1)[1])
    assert native != mapped
    compare(root/"native-vs-mapped.wav", (native, mapped))


if __name__ == "__main__":
    folder = Path(sys.argv[1])
    generate(folder)
    verify(folder)
