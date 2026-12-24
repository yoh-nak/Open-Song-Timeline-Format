# SPDX-License-Identifier: MIT
"""Checked note exchange. Inputs must be trusted. See note-exchange.md."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from ostf_sdk._note_exchange import LIMIT, PPQ, from_core, to_core
from ostf_sdk._vocal_exchange import vocal_file, check_target
from ostf_sdk._dawproject import read_daw, write_bundle
from ostfp_handoff_preview import write_new_handoff_file


def identity(song, singing):
    return (song["tempo"], song["meter"], [[(n["start"], n["end"], n["pitch"],
            n["lyric"] if singing else n["velocity"]) for n in t["notes"]] for t in song["tracks"]])


def bounded(path):
    with path.open("rb") as source:
        data = source.read(LIMIT + 1)
    if len(data) > LIMIT:
        raise ValueError("file exceeds 4 MiB")
    return data


def convert(source, target, options=None):
    exporting = source.suffix.lower() == ".ostf"
    if exporting == (target.suffix.lower() == ".ostf"):
        raise ValueError("use exactly one standalone .ostf file")
    suffix = (target if exporting else source).suffix.lower()
    if suffix not in (".dawproject", ".svp", ".vsqx", ".ustx", ".vpr", ".vsq", ".ust"):
        raise ValueError("expected a tested project extension")
    singing = suffix != ".dawproject"
    if options is not None and not isinstance(options, dict):
        raise ValueError("expected an output options object")
    if options and not (singing and exporting):
        raise ValueError("output options apply only to singing export")
    if target.exists():
        raise FileExistsError("output already exists")
    data = bounded(source)
    with TemporaryDirectory() as folder:
        path = Path(folder) / ("notes" + suffix)
        if exporting:
            song = from_core(data, singing)
            if singing:
                check_target(suffix, song)
                reopened = vocal_file(path, song, options)
                output = bounded(path)
            else:
                output = write_bundle(song)
                reopened = read_daw(output)
        else:
            if singing:
                path.write_bytes(data)
                song = vocal_file(path)
            else:
                song = read_daw(data)
            output = to_core(song, singing)
            reopened = from_core(output, singing)
        if len(output) > LIMIT or identity(song, singing) != identity(reopened, singing):
            raise ValueError("reopened note timing, pitch, lyrics/velocity, tempo or meter changed, or size exceeded")
        if suffix == ".ust" and len(song["tracks"]) != 1:
            raise ValueError("UST requires one voice")
        if bounded(source) != data:
            raise ValueError("source changed during conversion")
        write_new_handoff_file(target, output)
    return dict(reportVersion=1, projectionChecked=True, status="checked-projection", format=suffix, sourceSha256=sha256(data).hexdigest(),
                outputSha256=sha256(output).hexdigest(), tracks=len(song["tracks"]),
                notes=sum(len(t["notes"]) for t in song["tracks"]), ppq=PPQ,
                generatedTrackNames=reopened.get("generated", song.get("generated", [])),
                scope="notes, tempo, meter and " + ("lyrics" if singing else "velocity (missing defaults to 100)"),
                notPreserved=["IDs, clip layout, routing, audio, automation, notation and harmony",
                              "voice, tuning, phonemes, velocity, trailing silence and names" if singing else "lyrics and release velocity"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("target", type=Path)
    parser.add_argument("--allow-projection", required=True, action="store_true",
                        help="Keep only notes, tempo, meter and lyrics (singing) or velocity (DAWproject).")
    parser.add_argument("--output-options", type=json.loads, help="Optional external converter settings as JSON")
    args = parser.parse_args()
    try:
        print(json.dumps(convert(args.source, args.target, args.output_options)))
    except Exception as error:
        parser.exit(1, f"Conversion failed: {error}\n")
