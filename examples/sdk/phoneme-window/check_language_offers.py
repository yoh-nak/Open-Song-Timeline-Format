"""Host-confirmed language alternatives. Synthetic symbols test routing only."""
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from unittest.mock import patch

from check_bound_singer import cast
from check_language_limits import example, render, negotiate, HOST


def fixture():
    score = json.loads((HOST/"mixed.ostf").read_bytes())
    for track in score["tracks"]:
        for event in track["clips"][0]["vocalPerformances"][0]["phonemeEvents"]:
            if event["symbol"] == "ɯ":
                event.update(alphabet="xsampa", symbol="M")
    units = score["lyrics"]["units"]
    for vowel in ("a", "o"):
        units[0]["phonetics"].append(dict(alphabet="ipa", language="ja", symbols=["s", vowel]))
    for vowel in ("e", "a"):
        units[-1]["phonetics"].append(dict(alphabet="ipa", language="fr", symbols=[vowel]))
    opts = example()
    inventory = opts["language_policies"]["voice.lead"]["ipaByLanguage"]
    inventory.update(ja=["s", "a"], fr=["e"])
    return json.dumps(score, ensure_ascii=False).encode(), opts


def select(rows):
    return json.dumps(dict(format="offline-selection/1", selections=rows)).encode()


def check(root):
    source, opts = fixture()
    out = root/"dry"
    with patch.object(negotiate, "render", side_effect=AssertionError("render before acceptance")):
        def blocked(config, selections=None):
            try:
                render(source, out, apply_ipa=selections, **config)
            except negotiate.SingerLanguageError as exc:
                assert not out.exists()
                return exc
            raise AssertionError("expected language restriction")

        error = blocked(opts)
        issues = error.voices[0]["phonemeIssues"]
        assert [g["alternatives"] for g in issues] == [[["s", "a"]], [["e"]]]
        assert error.notation["diagnostics"][0]["inputSymbol"] == "M"
        assert "phonemeIssues" not in error.voices[1]
        rows = [dict(voiceId="voice.lead", unitId=g["unitId"], selectionId=g["selectionId"],
                     symbols=seq) for g, seq in zip(issues, [["s", "a"], ["e"]], strict=True)]
        compact = deepcopy(opts)
        compact.update(cast("compact"))
        compact["language_policies"]["voice.lead"]["singerBinding"] = compact["singer_bindings"]["voice.lead"]
        combined = blocked(compact).voices[0]["phonemeIssues"]
        assert [(g["unitId"], g["alternatives"]) for g in combined] == [
            ("unit.sa", [["s", "a"]]), ("u.1", []), ("u.3", []), ("u.4", [["e"]])]
        from xsampa_host import prepare
        equivalent, _ = prepare(source)
        assert equivalent != source and prepare(equivalent)[0] == equivalent
        try:
            render(equivalent, out, apply_ipa=select(rows), **opts)
        except negotiate._SelectionError as exc:
            assert len(exc.report["conflicts"]) == 2
            assert not exc.report["recovery"]["reusableSelections"] and not out.exists()
        else:
            raise AssertionError("old source confirmation accepted")
        partial = blocked(opts, select(rows[:1]))
        assert [g["unitId"] for g in partial.voices[0]["phonemeIssues"]] == ["u.4"]
        changed = deepcopy(opts)
        tags = changed["language_policies"]["voice.lead"]["ipaByLanguage"]
        tags["ja"] = ["s", "o"]
        try:
            render(source, out, apply_ipa=select(rows), **changed)
        except negotiate._SelectionError as exc:
            assert exc.report["conflicts"] == [dict(voiceId="voice.lead", unitId="unit.sa",
                                                     reason="selection-changed")]
            recovery = exc.report["recovery"]
            assert recovery["notationSourceSha256"] == sha256(source).hexdigest()
            assert recovery["sourceSha256"] == sha256(equivalent).hexdigest()
            assert exc.notation["selectionSha256"] == sha256(select(rows)).hexdigest()
            assert recovery["reusableSelections"] == rows[1:]
            current = recovery["voices"][0]["phonemeIssues"][0]
            assert current["alternatives"] == [["s", "o"]]
            assert not out.exists()
        else:
            raise AssertionError("stale confirmation accepted")
        tags["ja"] = ["s"]
        empty = blocked(changed).voices[0]["phonemeIssues"][0]
        assert empty["noAlternativeReason"] == "language-inventory"
        assert not empty["alternatives"] and "selectionId" not in empty
        print("filtered, partial, stale and empty preflight PASS", flush=True)

    selected = select(rows)
    reports, audit = render(source, root/"accepted", apply_ipa=selected, **opts)
    assert audit["selectionSha256"] == sha256(selected).hexdigest()
    assert reports[0]["appliedAlternatives"] == rows and not audit["diagnostics"]
    render(source, root/"baseline", **example())
    for i in (0, 1):
        before, after = [json.loads((root/name/f"{i}.request.json").read_bytes())
                         for name in ("baseline", "accepted")]
        for k in ("units", "notes", "pitchCurves", "pcm", "alignments"):
            assert before[k] == after[k]
        changes = []
        for a, b in zip(before["phonemes"], after["phonemes"], strict=True):
            if a != b:
                changes.append((a["id"], a.pop("symbol"), b.pop("symbol")))
                assert a == b
        assert changes == ([("a.lead", "ɯ", "a"), ("a.lead.4", "ɛ", "e")] if i == 0 else [])
        identical = (root/"baseline"/f"{i}.wav").read_bytes() == (root/"accepted"/f"{i}.wav").read_bytes()
        assert identical == (i == 1)
    assert (root/"baseline/mix.wav").read_bytes() != (root/"accepted/mix.wav").read_bytes()
    print("two confirmed alternatives, preserved clocks and lower WAV PASS")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        check(Path(sys.argv[1]).resolve())
    else:
        with TemporaryDirectory() as tmp:
            check(Path(tmp))
