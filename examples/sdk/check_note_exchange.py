# SPDX-License-Identifier: MIT
"""Run DAWproject alone or add trusted singing suffixes and converter options."""

import argparse
from io import BytesIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from note_exchange import convert, from_core, identity, read_daw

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
        report = convert(SCORE, destination, options)
        back = convert(destination, restored)
        assert back["sourceSha256"] == report["outputSha256"]
        assert back["notes"] == report["notes"] == 24 and back["tracks"] == 3
        source = from_core(data, singing)
        result = from_core(restored.read_bytes(), singing)
        assert identity(result, singing) == identity(source, singing)
        assert SCORE.read_bytes() == data
        assert result["durationTicks"] == source["durationTicks"] == 3840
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
        print(f"PASS {ext}: 3 tracks, 24 notes, 96 BPM, 4/4, generated names {back['generatedTrackNames']}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("suffixes", nargs="*")
    parser.add_argument("--options", type=json.loads, default={})
    args = parser.parse_args()
    replay("dawproject", {})
    for suffix in args.suffixes:
        replay(suffix, args.options.get(suffix, {}))
