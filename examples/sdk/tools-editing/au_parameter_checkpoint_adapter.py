"""Expose live AUv3 fixture PCM and OSTFP state to the checkpoint checker."""

from argparse import ArgumentParser
from pathlib import Path

from native_parameter_checkpoint_adapter import parse_checkpoint_arguments, serve
from check_au_parameter_tree import AudioUnitParameterTree, LEAD, running_instances


class CheckpointGain(AudioUnitParameterTree):
    def snapshot(self):
        result = super().snapshot()
        for parameter in result["parameters"]:
            if parameter["id"] == LEAD:
                parameter["semantic"] = {"id": "gain.linearMultiplier", "source": "adapter"}
        return result


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("probe", type=Path)
    args = parse_checkpoint_arguments(parser)
    with running_instances(args.probe.resolve(strict=True), adapter=CheckpointGain) as devices:
        instances = {"lead": devices["mix"], "backing": devices["copy"]}
        serve(instances, args.checkpoint, args.reopen, lambda: {key: device.render() for key, device in instances.items()},
              direct_ostfp=args.direct_ostfp, recover_publication=args.recover_publication,
              export_ostfp=args.export_ostfp, observation_export=args.export_ostfp_observation)
