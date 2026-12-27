"""Compare the flat beat-based note clips and WAVs of two trusted test archives."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from xml.etree import ElementTree as ET
from zipfile import ZipFile


def projection(path):
    with ZipFile(path) as archive:
        root = ET.fromstring(archive.read("project.xml"))
        wavs = Counter(sha256(archive.read(info)).hexdigest() for info in archive.infolist()
                       if info.filename.lower().endswith(".wav"))
    notes = Counter()
    lanes = root.findall("Arrangement/Lanes/Lanes")
    for i, lane in enumerate(lanes):
        for clip in lane.findall("Clips/Clip"):
            start = Fraction(clip.get("time", "0"))
            for note in clip.findall("Notes/Note"):
                def scaled(key, scale):
                    return round(Fraction(note.attrib[key]) * scale) if key in note.attrib else None
                notes[i, round((start + Fraction(note.attrib["time"])) * 960),
                      scaled("duration", 960), int(note.attrib["key"]), note.get("channel"),
                      scaled("vel", 127), scaled("rel", 127), clip.get("enable")] += 1
    if not notes or notes.total() != len(list(root.iter("Note"))):
        raise ValueError("Expected flat, nonempty note clips")
    return len(lanes), notes, wavs


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("before")
    parser.add_argument("after")
    args = parser.parse_args()
    left = projection(args.before)
    right = projection(args.after)
    if left != right:
        raise SystemExit("Different lane count, note events or WAV bytes")
    print("Matched lanes, notes, WAVs", left[0], left[1].total(), left[2].total())
