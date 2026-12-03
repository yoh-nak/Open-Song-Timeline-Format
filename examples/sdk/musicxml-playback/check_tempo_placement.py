"""Compare the read-only MusicXML report with an independently authored Core fixture."""

import json
from fractions import Fraction
from pathlib import Path

from ostf_sdk import read_core_note_window

from check import check
from read_initial_tempo import read_initial_tempo


def main():
    directory = Path(__file__).parent
    xml = (directory / "two-endings.musicxml").read_bytes()
    xml = xml.replace(b'<sound tempo="135"/>', b'<sound tempo="108.125"/>', 1)
    source = read_initial_tempo(xml)

    core_bytes = (directory / "tempo-placement.ostf").read_bytes()
    core = json.loads(core_bytes, parse_float=Fraction)
    tempo_change, = core["timeline"]["tempoChanges"]
    mark, = core["notation"]["marks"]
    measure, = core["notation"]["measures"]
    printed = source["printedMark"]

    check(source["selectedFrom"], "sound", "explicit source provenance")
    check(source["quarterBpmFromPrintedMark"], "135", "derived value stays separate")
    check(tempo_change, {"at": source["sourceTick"], "bpm": Fraction(source["selectedQuarterBpm"])},
          "playback tempo at the source origin")
    check(measure["label"], source["location"]["measure"], "written source measure")
    check(mark["anchor"], {"measureId": measure["id"], "offsetQuarter": {"numerator": 0, "denominator": 1}},
          "written tempo at the start of the measure")
    check(mark["tempo"], {**printed, "perMinute": Fraction(printed["perMinute"])}, "printed tempo retained")

    notes = read_core_note_window(core_bytes, 0, 960, 65536, 2000)
    check([note.id for note in notes], ["first-note"], "Core reader opens the authored example")
    print("MusicXML tempo placement: exact Core BPM, notation anchor and printed mark passed.")


if __name__ == "__main__":
    main()
