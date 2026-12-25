"""Singer changes, ordered IPA choices and strict preflight with a warm cache."""
import json
import math
import struct
import wave
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from unittest.mock import patch

from check_language_limits import example, render, negotiate
from check_voice_policies import base, journal, voice_policies, lead
from check_bound_singer import cast


def setup(singer, allowed):
    source, choices = voice_policies(base, journal, {lead: [4]})
    policy = json.loads(choices[lead])
    # Authorizes both variants explicitly, in order, for the final French unit.
    policy["choices"][0]["candidates"].insert(0, ["ɛ"])
    opts = cast(singer)
    limits = example()["language_policies"]
    limits[lead] = dict(singerBinding=opts["singer_bindings"][lead],
                        ipaByLanguage=dict(limits[lead]["ipaByLanguage"], fr=allowed))
    return source, dict(opts, language_policies=limits, voice_choices={lead: json.dumps(policy).encode()})


def check_unit(root):
    source, policies = voice_policies(base, journal, {lead: [0, 5]})
    opts = example()
    opts["language_policies"][lead]["ipaByLanguage"]["ja"] = ["s", "o"]
    reports, audit = render(source, root/"unit", **opts, voice_choices=policies, inspect_only=True)
    rows = audit["selections"]
    assert [(row["selected"], row["candidateRank"]) for row in rows] == [("s", 2), ("o", 2)]
    assert reports[0]["ipaCandidates"][0]["candidates"][0]["missingLanguageIPA"] == ["a"]
    assert reports[1]["ipaDecisions"][0]["requested"] == "ɯ"
    print("single rank for consonant and vowel PASS")


def check_saved(root):
    edit, same = [json.loads((root/n/"0.report.json").read_bytes()) for n in ("edit", "same")]
    assert edit["ipaCandidates"][0]["candidates"][1]["missingLanguageIPA"] == []
    assert same["ipaCandidates"][0]["candidates"][1]["missingLanguageIPA"] == ["e"]
    for f in ("0.wav", "1.wav", "mix.wav"):
        assert (root/"same"/f).read_bytes() == (root/"edit"/f).read_bytes()
    print("cached WAV with updated candidate report PASS")


def compare_vowels(root):
    # Extract the same note with 30 ms of preceding context and the release.
    for name, label in (("switch", "e"), ("edit", "open-e")):
        with wave.open(str(root/name/"0.wav"), "rb") as stream:
            assert stream.getparams()[:4] == (1, 2, 48000, 231480)
            stream.setpos(202560 - 21000)
            samples = struct.unpack("<49920h", stream.readframes(49920))
        gain = 2200 / math.sqrt(sum(x*x for x in samples)/len(samples))
        with wave.open(str(root/(label+"-matched.wav")), "wb") as stream:
            stream.setparams((1, 2, 48000, 0, "NONE", "NONE"))
            stream.writeframes(struct.pack("<49920h", *(round(x*gain) for x in samples)))


def check(root):
    check_unit(root)

    def take(name, singer, allowed, prior=None, inspect=False):
        source, opts = setup(singer, allowed)
        reports, audit = render(source, root/name, **opts, inspect_only=inspect,
                                reuse=root/prior if prior else None)
        assert not audit["diagnostics"] and not audit.get("approximations")
        assert len(audit["selections"]) == 1
        selected = audit["selections"][0]
        assert selected["voiceId"] == lead and selected["language"] == "fr"
        assert selected["selected"] == ("ɛ" if "ɛ" in allowed else "e")
        assert selected["candidateRank"] == (1 if "ɛ" in allowed else 2)
        options = reports[0]["ipaCandidates"][0]["candidates"]
        assert [c["missingIPA"] for c in options] == [[], []]
        assert [c["missingLanguageIPA"] for c in options] == [
            [] if v in allowed else [v] for v in ("ɛ", "e")]
        if not inspect:
            modes = [r["mode"] for r in reports]
            print(name, modes, flush=True)
            return modes

    take("preflight", "compact-wide", ["e"], inspect=True)
    assert take("base", "extended", ["ɛ","e"]) == ["full","full"]
    assert take("switch", "compact-wide", ["e"], "base") == ["full","reused"]
    assert take("edit", "compact-wide", ["ɛ","e"], "switch") == ["partial","reused"]
    assert take("same", "compact-wide", ["ɛ"], "edit") == ["reused","reused"]
    check_saved(root)
    with patch.object(negotiate, "render", side_effect=AssertionError("cache reached")):
        try:
            take("blocked", "compact-wide", ["i"], "same")
        except negotiate.SingerLanguageError as exc:
            assert [(i["voiceId"], i["eventId"], i["code"]) for i in exc.issues] == [
                (lead, "a.lead.4", "unsupported-language-phoneme")]
            assert not (root/"blocked").exists()
        else:
            raise AssertionError("blocked choice entered cache")
    for name, allowed in (("switch", ["e"]), ("edit", ["ɛ","e"])):
        take(name+"-full", "compact-wide", allowed)
        for f in ("0.wav","1.wav","mix.wav"):
            assert (root/name/f).read_bytes() == (root/(name+"-full")/f).read_bytes()
        assert (root/name/"1.wav").read_bytes() == (root/"base/1.wav").read_bytes()
    jobs = [json.loads((root/n/"0.request.json").read_bytes()) for n in ("switch","edit")]
    assert [j["phonemes"][-1].pop("symbol") for j in jobs] == ["e","ɛ"]
    for key in ("phonemes","pcm","notes","pitchCurves","alignments","units"):
        assert jobs[0][key] == jobs[1][key]
    assert (root/"switch/0.wav").read_bytes() != (root/"edit/0.wav").read_bytes()
    compare_vowels(root)
    print("ranked language cache PASS")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        check(Path(sys.argv[1]).resolve())
    else:
        with TemporaryDirectory() as tmp:
            check(Path(tmp))
