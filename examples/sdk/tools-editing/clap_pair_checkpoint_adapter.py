# SPDX-License-Identifier: MIT
"""Bind two isolated instances of the same CLAP module to one saved channel."""
from argparse import ArgumentParser
from pathlib import Path

from native_parameter_checkpoint_adapter import parse_checkpoint_arguments
from vst3_pair_checkpoint_adapter import serve_pair


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("clap", type=Path, nargs=2, metavar="CLAP_PROBE_OR_MODULE")
    args = parse_checkpoint_arguments(parser)
    serve_pair(args, args.clap, clap=True)
