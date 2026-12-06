"""Expose native mono VST3 and stereo CLAP fixture PCM for external checkpoint replay."""

from argparse import ArgumentParser
from pathlib import Path

from check_native_parameter import open_native
from native_parameter_checkpoint_adapter import parse_checkpoint_arguments, serve


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("vst3", type=Path, nargs=2, metavar="VST3_PROBE_OR_MODULE")
    parser.add_argument("clap", type=Path, nargs=2, metavar="CLAP_PROBE_OR_MODULE")
    args = parse_checkpoint_arguments(parser)
    with open_native(args.vst3, clap=False) as vst3, open_native(args.clap, clap=True) as clap:
        instances = {"lead": vst3, "backing": clap}
        serve(instances, args.checkpoint, args.reopen,
              lambda: {key: device.render_pcm() for key, device in instances.items()},
              direct_ostfp=args.direct_ostfp, recover_publication=args.recover_publication,
              export_ostfp=args.export_ostfp, observation_export=args.export_ostfp_observation)
