# SPDX-License-Identifier: MIT
"""Create reproducible native and external preset-map inputs without loading either renderer."""

from argparse import ArgumentParser
from importlib import import_module
import json
from pathlib import Path

maps = import_module("check-instrument-preset-map")
native = import_module("check-instrument-preset-transfer")


def build(source_archive):
    project = maps.inspect_edition_ostfp(source_archive, maps.patch.LIMITS)
    score = project.score.original
    source = {"scoreSha256": score.identify().sha256, "planId": "excerpt", "visitId": "entry",
              "trackId": "lead", "clipId": "lead-clip", "eventId": "select-program"}
    # CLAP reference sine instrument's version-1 state, exported at gain 0.5.
    state = bytes.fromhex("50445350010000000000003f")
    font = maps.files.receiver.test_soundfont(**maps.files.DESTINATION)
    external, _ = maps.files.receiver.authorize_soundfont(source_archive, font)
    native_archive = native.package(score.copy_bytes(), state)
    data = {"source.ostfp": source_archive, "instrument.sf2": font}
    for name, archive, renderer, binding, asset in (
        ("native", native_archive, ("clap", native.PLUGIN_ID),
         {"kind": "bound-state", "channelId": "lead-channel", "deviceId": "instrument",
          "assetId": "instrument-state", "sha256": maps.patch.digest(state)}, None),
        ("external", external, maps.files.RENDERER,
         {"kind": "external-bank-program", "assetId": maps.files.ASSET,
          "sha256": maps.patch.digest(font), **maps.files.DESTINATION}, font),
    ):
        mapping = {"format": "OSTF-Instrument-Preset-Map", "draft": 1, "source": source,
                   "destination": {"archiveSha256": maps.patch.digest(archive),
                                   "renderer": dict(zip(("kind", "id"), renderer)), "binding": binding}}
        receipt = maps.preflight(source_archive, archive, mapping, renderer, asset)
        if receipt["status"] != "prepared":
            raise ValueError(f"The fixture must prepare successfully: {receipt}")
        data[f"{name}.ostfp"] = archive
        data[f"{name}.map.json"] = encode(mapping)
        data[f"{name}.receipt.json"] = encode(receipt)
    stale = json.loads(data["external.receipt.json"])
    stale["binding"]["program"] = 43
    data["external.stale-receipt.json"] = encode(stale)
    return data


def encode(value):
    return (json.dumps(value, indent=2) + "\n").encode("utf-8")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="explicit.ostfp created by check-midi-entry.py")
    parser.add_argument("output", type=Path, help="New directory for the fixture")
    args = parser.parse_args()
    data = build(maps.files.read_bounded(args.source, maps.patch.LIMITS.max_archive_bytes))
    args.output.mkdir()
    for name, content in data.items():
        (args.output / name).write_bytes(content)


if __name__ == "__main__":
    main()
