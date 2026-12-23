# SPDX-License-Identifier: MIT
"""Run DAWproject alone or add trusted singing suffixes and converter options."""

import argparse
from io import BytesIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from note_exchange import convert, from_core, identity, read_daw, to_core

SCORE = Path(__file__).parent / "singing" / "voices.ostf"


def refused(call, message):
    try:
        call()
    except (ValueError, FileExistsError) as error:
        if message not in str(error):
            raise
    else:
        raise AssertionError("expected rejection")


def replay(ext, options):
    singing = ext != "dawproject"
    data = SCORE.read_bytes()
    with TemporaryDirectory() as directory:
        folder = Path(directory)
        destination = folder / ("song." + ext)
        restored = folder / "restored.ostf"
        original = SCORE
        if ext in ("ust", "vsq"):
            voice = from_core(data, True)
            if ext == "ust":
                refused(lambda: convert(original, destination), "one voice")
                assert not destination.exists()
                voice["tracks"] = voice["tracks"][:1]
            incompatible = folder / "mixed.ostf"
            incompatible.write_bytes(to_core(voice, True))
            refused(lambda: convert(incompatible, destination), "shift_jis")
            assert not destination.exists()
            # A separate kana fixture. The converter must never substitute lyrics.
            for track in voice["tracks"]:
                for note, syllable in zip(track["notes"], "あいうえおかきく", strict=True):
                    note["lyric"] = syllable
            data = to_core(voice, True)
            original = folder / "solo.ostf"
            original.write_bytes(data)
        report = convert(original, destination, options)
        back = convert(destination, restored)
        assert back["sourceSha256"] == report["outputSha256"]
        assert back["notes"] == report["notes"] == (8 if ext == "ust" else 24)
        assert back["tracks"] == (1 if ext == "ust" else 3)
        assert back["projectionChecked"] and report["projectionChecked"]
        assert back["reportVersion"] == report["reportVersion"] == 1
        source = from_core(data, singing)
        result = from_core(restored.read_bytes(), singing)
        assert identity(result, singing) == identity(source, singing)
        assert original.read_bytes() == data
        assert result["durationTicks"] == source["durationTicks"] == 3840
        refused(lambda: convert(original, destination, options), "exists")
        assert original.read_bytes() == data
        if not singing:
            assert result["title"] == source["title"]
            before = restored.read_bytes()
            refused(lambda: convert(destination, restored), "")
            assert restored.read_bytes() == before
            with ZipFile(destination) as archive:
                xml = archive.read("project.xml")
                meta = archive.read("metadata.xml")
            for old, new, message in [
                (b'<Track ', b'<Track mute="true" ', "unique loaded"),
                (b'playStart="0"', b'playStart="1"', "full-length"),
                (b'time="0.0"', b'time="0.001"', "480 PPQ"),
                (b'channel="0"', b'channel="1"', "channel"),
                (b'<Note ', b'<Note mute="true" ', "note data"),
                (b'<Project ', b'<!DOCTYPE Project><Project ', "bounded"),
                (b'track="track-2"', b'track="track-1"', "track reference"),
            ]:
                assert old in xml
                output = BytesIO()
                with ZipFile(output, "w") as archive:
                    archive.writestr("project.xml", xml.replace(old, new, 1))
                    archive.writestr("metadata.xml", meta)
                refused(lambda: read_daw(output.getvalue()), message)
        print(f"PASS {ext}: {back['tracks']} tracks, {back['notes']} notes, 96 BPM, 4/4, generated names {back['generatedTrackNames']}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("suffixes", nargs="*")
    parser.add_argument("--options", type=json.loads, default={})
    args = parser.parse_args()
    replay("dawproject", {})
    for suffix in args.suffixes:
        replay(suffix, args.options.get(suffix, {}))
