"""Check that immediate gain edits and Undo leave a different plug-in format untouched."""

from argparse import ArgumentParser
from contextlib import ExitStack
from pathlib import Path

from check_au_parameter_tree import SOURCE_PCM, running_instances
from check_native_parameter import audio_gain, open_native
from immediate_parameter_replay import replay_immediate_gain
from plugin_parameter_host import ReferenceParameterClient, ReferencePluginSession


NATIVE_LEFT = (1.0, -0.5, 0.25, 0.0)
CLAP_RIGHT = (-1.0, 0.5, -0.25, 0.0)


def expected_pcm(channels, percent):
    return [[sample * audio_gain(percent) for sample in channel] for channel in channels]


def check_pair(backends, render, source):
    original = {key: backend.capture_state() for key, backend in backends.items()}
    baseline = {key: render[key]() for key in backends}
    confirmations = []

    def confirm(operation, target, _proposal):
        confirmations.append((operation, target))
        return True

    session = ReferencePluginSession("mixed-format", backends, lambda _: True, lambda *_: True)
    client = ReferenceParameterClient(session, lambda _: True, lambda *_: True, confirm)
    try:
        assert {entry["instanceId"]: entry["plugin"]["format"] for entry in client.list_instances()} == {
            key: backend.format for key, backend in backends.items()
        }
        for target, peer in (("lead", "backing"), ("backing", "lead")):
            parameter_id = backends[target].parameter_id
            before = next(row["value"] for row in client.read_catalog(target)["parameters"]
                          if row["id"] == parameter_id)
            assert baseline[target] == expected_pcm(source[target], before)

            def observe(value):
                assert render[target]() == expected_pcm(source[target], value), (target, value)
                assert render[peer]() == baseline[peer], (peer, value)
                assert backends[peer].capture_state() == original[peer], peer

            replay_immediate_gain(client, target, peer, parameter_id, observe)
            assert backends[target].capture_state() == original[target], target
        assert confirmations == [
            ("apply", "lead"), ("undo", "lead"), ("apply", "backing"), ("undo", "backing"),
        ], confirmations
    finally:
        client.close()


def main():
    parser = ArgumentParser(description=__doc__)
    lead = parser.add_mutually_exclusive_group(required=True)
    lead.add_argument("--au", type=Path, metavar="PROBE")
    lead.add_argument("--vst3", nargs=2, metavar=("PROBE", "MODULE"))
    parser.add_argument("--clap", nargs=2, required=True, metavar=("PROBE", "MODULE"))
    args = parser.parse_args()
    with ExitStack() as stack:
        clap = stack.enter_context(open_native(args.clap, clap=True))
        if args.au:
            lead_backend = stack.enter_context(running_instances(args.au.resolve(strict=True)))["mix"]

            def render_lead():
                return [lead_backend.render()]

            lead_source = SOURCE_PCM
        else:
            lead_backend = stack.enter_context(open_native(args.vst3, clap=False))
            render_lead = lead_backend.render_pcm
            lead_source = NATIVE_LEFT
        check_pair({"lead": lead_backend, "backing": clap},
                   {"lead": render_lead, "backing": clap.render_pcm},
                   {"lead": (lead_source,), "backing": (NATIVE_LEFT, CLAP_RIGHT)})
    print(f"{lead_backend.format} and CLAP: Apply and Undo matched native PCM and preserved the peer state.")


if __name__ == "__main__":
    main()
