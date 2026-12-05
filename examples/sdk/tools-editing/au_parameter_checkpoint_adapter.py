"""Expose live AUv3 fixture PCM and SQLite-backed OSTFP state to the checkpoint checker."""

from argparse import ArgumentParser
from pathlib import Path

from check_au_parameter_tree import AudioUnitParameterTree, LEAD, running_instances
from native_parameter_checkpoint_adapter import serve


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
    parser.add_argument("--checkpoint", type=Path, required=True)
    parser.add_argument("--reopen", action="store_true")
    args = parser.parse_args()
    with running_instances(args.probe.resolve(strict=True), adapter=CheckpointGain) as devices:
        instances = {"lead": devices["mix"], "backing": devices["copy"]}
        serve(instances, args.checkpoint, args.reopen, lambda: {key: device.render() for key, device in instances.items()})
