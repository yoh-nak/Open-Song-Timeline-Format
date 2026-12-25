"""Verify independent recasting against the full mix and actual render calls."""
from contextlib import redirect_stderr
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from check_legato import source_bytes
from ostf_sdk import _singing as engine
import refresh


def check_cli():
    # Exercise argument routing up to the host boundary without writing audio.
    with TemporaryDirectory() as tmp:
        target = Path(tmp) / "take"
        args = ["refresh.py", str(target), str(Path(__file__).with_name("voices.ostf")),
                "--tracks", "lead", "lower", "--singer", "bright"]
        override = ["--track-singer", "lower", "warm"]
        for bad in (override * 2, ["--track-singer", "other", "warm"],
                    ["--track-singer", "lead", "unknown"]):
            with patch("sys.argv", args + bad), redirect_stderr(StringIO()) as errors:
                try:
                    refresh.main()
                except SystemExit as error:
                    assert error.code == 2 and "--track-singer" in errors.getvalue()
                else:
                    raise AssertionError("bad assignment accepted")
                assert not target.exists()
        with patch("sys.argv", args + override), patch.object(
                refresh.PreviewSession, "render", side_effect=InterruptedError) as render:
            try:
                refresh.main()
            except InterruptedError:
                assert render.call_args.args[1] == {"lead": "bright", "lower": "warm"}
            else:
                raise AssertionError("missing host call")
    print("PASS CLI singer routing and three invalid assignments")


def check():
    raw = source_bytes()
    host = refresh.PreviewSession()
    cast = {"lead": "warm", "lower": "bright"}
    opts = dict(breath={t: dict(durationMs=180, amount=.9) for t in cast},
                dynamics={t: dict(attackDb=3, releaseDb=6) for t in cast},
                vibrato={t: dict(rateHz=5.5, depthCents=25) for t in cast},
                vowel_level={t: .5 for t in cast})
    plan = dict(engine._plan(raw, list(cast), vowel_level=opts["vowel_level"]),
                independentAttacks=True, previewBreath=opts["breath"],
                previewDynamics=opts["dynamics"], previewVibrato=opts["vibrato"])

    def compare(expected):
        prior = host._voices.copy()
        with patch.object(refresh, "_render_mix", wraps=engine._render_mix) as render:
            pcm, report = host.render(raw, cast, **opts)
        calls = {t: [] for t in cast}
        for call in render.call_args_list:
            voice, _, start, count = call.args
            track, = {row["track"] for row in voice["events"]}
            calls[track].append(dict(startFrame=start, frameCount=count))
        assert calls == report["voiceWindows"]
        assert {t for t in calls if calls[t]} == expected
        for t in cast.keys() - expected:
            assert host._voices[t] is prior[t]
        assert pcm == engine._render(plan, cast)
        print(cast, {t: sum(w["frameCount"] for w in rows) for t, rows in calls.items()})
        return pcm

    original = compare(set(cast))
    cast["lower"] = "warm"
    changed = compare({"lower"})
    assert changed != original and compare(set()) == changed
    cast["lower"] = "bright"
    assert compare({"lower"}) == original
    cast["lead"] = "bright"
    assert compare({"lead"}) != original
    cast["lead"] = "warm"
    assert compare({"lead"}) == original

    # Simulate a failure after one voice was refreshed. Neither the earlier
    # voice nor the completed mix may leak into the next successful call.
    cast.update(lead="bright", lower="warm")
    def fail_second(voice, *args):
        if voice["events"][0]["track"] == "lower":
            raise RuntimeError("interrupted")
        return engine._render_mix(voice, *args)

    with patch.object(refresh, "_render_mix", side_effect=fail_second) as render:
        try:
            host.render(raw, cast, **opts)
        except RuntimeError as error:
            assert str(error) == "interrupted" and render.call_count >= 2
        else:
            raise AssertionError("interruption expected")
    cast.update(lead="warm", lower="bright")
    assert compare(set()) == original
    cast["lower"] = "warm"
    assert compare({"lower"}) == changed
    print("PASS isolated recast, no-op, undo, rollback and full PCM parity")


if __name__ == "__main__":
    check_cli()
    check()
