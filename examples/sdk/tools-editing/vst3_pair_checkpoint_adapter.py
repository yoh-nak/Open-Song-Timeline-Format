"""Expose two instances of one VST3 product on a shared saved Production channel."""

from argparse import ArgumentParser
from pathlib import Path

from check_native_parameter import open_native
from native_parameter_checkpoint_adapter import parse_checkpoint_arguments, serve
from native_plugin_state_package import DeviceBinding


def serve_pair(args, paths, *, clap):
    with open_native(paths, clap=clap) as lead, open_native(paths, clap=clap) as backing:
        instances = {"lead": lead, "backing": backing}
        bindings = {role: DeviceBinding("shared-channel", f"{role}-effect") for role in instances}
        serve(instances, args.checkpoint, args.reopen,
              lambda: {role: device.render_pcm() for role, device in instances.items()},
              direct_ostfp=args.direct_ostfp, recover_publication=args.recover_publication,
              export_ostfp=args.export_ostfp, observation_export=args.export_ostfp_observation, bindings=bindings)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("vst3", type=Path, nargs=2, metavar="VST3_PROBE_OR_MODULE")
    args = parse_checkpoint_arguments(parser)
    serve_pair(args, args.vst3, clap=False)
