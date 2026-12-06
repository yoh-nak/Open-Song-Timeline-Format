"""Expose native mono VST3 and stereo CLAP fixture PCM for external checkpoint replay."""

from argparse import ArgumentParser
from pathlib import Path

from check_native_parameter import open_native
from native_parameter_checkpoint_adapter import serve


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("vst3", type=Path, nargs=2, metavar="VST3_PROBE_OR_MODULE")
    parser.add_argument("clap", type=Path, nargs=2, metavar="CLAP_PROBE_OR_MODULE")
    parser.add_argument("--checkpoint", type=Path, required=True)
    parser.add_argument("--reopen", action="store_true")
    parser.add_argument("--direct-ostfp", action="store_true")
    parser.add_argument("--recover-publication", action="store_true",
                        help="Finish an interrupted direct OSTFP publication before reopening")
    args = parser.parse_args()
    if args.recover_publication and not (args.direct_ostfp and args.reopen):
        parser.error("--recover-publication requires --direct-ostfp and --reopen")
    with open_native(args.vst3, clap=False) as vst3, open_native(args.clap, clap=True) as clap:
        instances = {"lead": vst3, "backing": clap}
        serve(instances, args.checkpoint, args.reopen,
              lambda: {key: device.render_pcm() for key, device in instances.items()},
              direct_ostfp=args.direct_ostfp, recover_publication=args.recover_publication)
