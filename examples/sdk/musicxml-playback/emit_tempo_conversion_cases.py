"""Emit the opening-tempo reference outcomes for a JavaScript consumer."""

from base64 import b64encode
import json
from pathlib import Path

from ostf_sdk.conversion import preview_musicxml_initial_tempo, stage_musicxml_initial_tempo


def cases():
    directory = Path(__file__).parent
    xml = (directory / "two-endings.musicxml").read_bytes().replace(b'tempo="135"', b'tempo="108.125"', 1)
    annotated = xml.replace(b"</metronome>", b"</metronome><words>Allegro</words>", 1)
    dynamics = xml.replace(b'<sound tempo="108.125"/>', b'<sound tempo="108.125" dynamics="70"/>', 1)
    pedal = xml.replace(b'<sound tempo="108.125"/>', b'<sound tempo="108.125" damper-pedal="yes"/>', 1)
    parentheses = xml.replace(b"<metronome>", b'<metronome parentheses="yes">', 1)
    font = xml.replace(b"<per-minute>", b'<per-minute font-style="italic">', 1)
    defaults = xml.replace(b"<metronome>", b'<metronome parentheses="no" print-object="yes">', 1)
    precise = xml.replace(b'tempo="108.125"', b'tempo="108.12500000000000001"', 1)
    precise = precise.replace(b">90</per-minute>", b">90.12500000000000001</per-minute>", 1)
    base = json.loads((directory / "tempo-placement.ostf").read_bytes())
    base["notation"]["marks"] = []
    valid_base = json.dumps(base, separators=(",", ":")).encode("utf-8")
    base["timeline"]["tempoChanges"] = []
    base = json.dumps(base, separators=(",", ":")).encode("utf-8")
    for label, source, score, allow_omissions in (
        ("opening-tempo", xml, base, False),
        ("same-direction-word", annotated, base, False),
        ("allowed-direction-word", annotated, base, True),
        ("exact-decimal-tempo", precise, base, False),
        ("reuse-saved-playback-tempo", xml, valid_base, False),
        ("same-sound-dynamics", dynamics, base, False),
        ("allowed-sound-pedal", pedal, base, True),
        ("metronome-parentheses", parentheses, base, False),
        ("allowed-metronome-font", font, base, True),
        ("explicit-metronome-defaults", defaults, base, False),
    ):
        location = {"measure_id": "opening-measure", "mark_id": "imported-tempo"}
        preview = preview_musicxml_initial_tempo(source, score, **location)
        result = stage_musicxml_initial_tempo(
            source, score, expected_source_sha256=preview["sourceSha256"],
            expected_base_sha256=preview["baseSha256"], allow_omissions=allow_omissions, **location,
        )
        yield {
            "case": label,
            "status": result.status,
            "sourceBytes": b64encode(source).decode("ascii"),
            "baseBytes": b64encode(score).decode("ascii"),
            "candidateBytes": (b64encode(result.candidate.copy_bytes()).decode("ascii")
                               if result.candidate is not None else None),
            "report": result.report,
            "inspection": {"timing": preview["source"], "diagnostics": preview["diagnostics"]},
            "preview": preview,
        }


if __name__ == "__main__":
    print(json.dumps(list(cases()), ensure_ascii=True, separators=(",", ":")))
