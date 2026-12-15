# SPDX-License-Identifier: MIT
"""Recheck a preset map receipt before auditioning through a reference receiver."""

from argparse import ArgumentParser
from importlib import import_module
import json
from pathlib import Path
from subprocess import SubprocessError
from tempfile import TemporaryDirectory

from ostf_sdk import SdkError

maps = import_module("check-instrument-preset-map")
native = import_module("check-instrument-preset-transfer")


def recheck(archives, mapping, expected, renderer, asset):
    current, checked_asset = maps.prepare_binding(*archives, mapping, renderer, asset)
    if current["status"] != "prepared":
        return current, None
    if json.dumps(current, sort_keys=True) != json.dumps(expected, sort_keys=True):
        raise SdkError("SDK.STALE_ARTIFACT", "The receipt differs from fresh preflight.", pointer="/receipt")
    return current, checked_asset


def main():
    parser = ArgumentParser(description=__doc__)
    for name in ("source", "receiver", "map", "receipt"):
        parser.add_argument(name, type=Path)
    playback = parser.add_mutually_exclusive_group(required=True)
    playback.add_argument("--clap", nargs=2, metavar=("HOST", "MODULE"))
    playback.add_argument("--fluidsynth", type=Path, metavar="LIBRARY")
    parser.add_argument("--asset", type=Path)
    parser.add_argument("--pcm-output", type=Path, help="New file for observed SoundFont channel-major Float32 PCM")
    args = parser.parse_args()
    if args.pcm_output and not args.fluidsynth:
        parser.error("--pcm-output requires --fluidsynth")
    try:
        read = maps.files.read_bounded
        mapping, expected = (json.loads(read(path, maps.MAX_MAP), object_pairs_hook=maps.unique_object)
                             for path in (args.map, args.receipt))
        archives = [read(path, maps.patch.LIMITS.max_archive_bytes) for path in (args.source, args.receiver)]
        asset = read(args.asset, maps.MAX_ASSET) if args.asset is not None else None
        renderer = ("clap", native.PLUGIN_ID) if args.clap else maps.files.RENDERER
        current, checked_asset = recheck(archives, mapping, expected, renderer, asset)
        if checked_asset is None:
            result = current
        elif args.clap and current["binding"]["kind"] == "bound-state":
            rendered, _ = native.run_host(args.clap, "recall", checked_asset)
            if rendered["status"] == "state-refused":
                raise SdkError("REFERENCE.INSTRUMENT_STATE_REFUSED", "The receiver refused the bound state.",
                               pointer="/destination/binding/assetId")
            if rendered["status"] != "render-matched" or rendered["stateHex"] != checked_asset.hex():
                raise AssertionError("The receiver did not recall and render the checked state.")
            result = {"status": "rendered", "receipt": current, "gain": rendered["gain"]}
        elif args.fluidsynth and current["binding"]["kind"] == "external-bank-program":
            with TemporaryDirectory(prefix="ostf-preset-map-") as staging:
                font = Path(staging) / "instrument.sf2"
                font.write_bytes(checked_asset)
                pcm = maps.files.audition(maps.files.receiver.FluidSynth(args.fluidsynth), font, current["binding"])
            if args.pcm_output:
                with args.pcm_output.open("xb") as output:
                    output.write(pcm)
            result = {"status": "rendered", "receipt": current, "pcmSha256": maps.patch.digest(pcm)}
        else:
            raise SdkError("SDK.UNSUPPORTED_FORMAT", "The reference receiver does not handle this binding.",
                           pointer="/destination/binding/kind")
    except SdkError as error:
        result = {"status": "refused", "diagnostic": {"code": error.diagnostic.code, "pointer": error.pointer,
                                                      "cause": error.diagnostic.message}}
    except (AssertionError, OSError, SubprocessError, ValueError) as error:
        result = {"status": "failed", "cause": str(error)}
    print(json.dumps(result, indent=2))
    return int(result["status"] != "rendered")


if __name__ == "__main__":
    raise SystemExit(main())
