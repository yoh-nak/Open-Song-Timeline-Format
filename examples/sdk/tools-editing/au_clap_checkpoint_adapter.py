"""Expose an AUv3 and a CLAP fixture in one saved OSTFP reference session."""

from argparse import ArgumentParser
from pathlib import Path

from au_parameter_checkpoint_adapter import CheckpointGain
from check_au_parameter_tree import running_instances
from check_native_parameter import open_native
from native_parameter_checkpoint_adapter import parse_checkpoint_arguments, serve


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("au_probe", type=Path)
    parser.add_argument("clap", nargs=2, metavar=("CLAP_PROBE", "CLAP_MODULE"))
    args = parse_checkpoint_arguments(parser)
    with (running_instances(args.au_probe.resolve(strict=True), adapter=CheckpointGain) as audio_units,
          open_native(args.clap, clap=True) as clap):
        au = audio_units["mix"]
        serve({"lead": au, "backing": clap}, args.checkpoint, args.reopen,
              lambda: {"lead": [au.render()], "backing": clap.render_pcm()},
              direct_ostfp=args.direct_ostfp, recover_publication=args.recover_publication,
              export_ostfp=args.export_ostfp, observation_export=args.export_ostfp_observation)
