"""Check that immediate gain edits and Undo leave a different plug-in format untouched."""

from argparse import ArgumentParser
from contextlib import ExitStack
from pathlib import Path

from au_parameter_checkpoint_adapter import CheckpointGain
from check_au_parameter_tree import SOURCE_PCM, running_instances
from check_native_parameter import audio_gain, open_native
from check_parameter_pipe import run_connection
from immediate_parameter_replay import replay_immediate_gain
from plugin_parameter_host import ReferenceParameterClient, ReferencePluginSession


NATIVE_LEFT = (1.0, -0.5, 0.25, 0.0)
CLAP_RIGHT = (-1.0, 0.5, -0.25, 0.0)


def expected_pcm(channels, percent):
    return [[sample * audio_gain(percent) for sample in channel] for channel in channels]


def check_pair(backends, render, source, *, pipe):
    original = {key: backend.capture_state() for key, backend in backends.items()}
    baseline = {key: render[key]() for key in backends}
    confirmations = []
    session = ReferencePluginSession("mixed-format", backends, lambda _: True, lambda *_: True)
    initial = {
        key: next(row["value"] for row in session.catalog(key)["parameters"] if row["id"] == backend.parameter_id)
        for key, backend in backends.items()
    }
    for key in backends:
        assert baseline[key] == expected_pcm(source[key], initial[key]), key

    def observe(target, value):
        assert render[target]() == expected_pcm(source[target], value), (target, value)
        peer, = backends.keys() - {target}
        assert render[peer]() == baseline[peer], (peer, value)
        assert backends[peer].capture_state() == original[peer], peer

    if pipe:
        def review(operation, target):
            # The child has observed the Apply reply before it requests Undo.
            observe(target, initial[target] if operation == "apply" else 25)

        run_connection(session, "common", confirmations, review=review)
    else:
        def confirm(operation, target, _proposal):
            confirmations.append((operation, target))
            return True

        client = ReferenceParameterClient(session, lambda _: True, lambda *_: True, confirm)
        try:
            assert {entry["instanceId"]: entry["plugin"]["format"] for entry in client.list_instances()} == {
                key: backend.format for key, backend in backends.items()
            }
            for target, peer in (("lead", "backing"), ("backing", "lead")):
                replay_immediate_gain(client, target, peer, backends[target].parameter_id,
                                      lambda value: observe(target, value))
        finally:
            client.close()
    assert confirmations == [(action, key) for key in backends for action in ("apply", "undo")], confirmations
    for key, backend in backends.items():
        assert render[key]() == baseline[key] and backend.capture_state() == original[key], key


def main():
    parser = ArgumentParser(description=__doc__)
    lead = parser.add_mutually_exclusive_group(required=True)
    lead.add_argument("--au", type=Path, metavar="PROBE")
    lead.add_argument("--vst3", nargs=2, metavar=("PROBE", "MODULE"))
    parser.add_argument("--clap", nargs=2, required=True, metavar=("PROBE", "MODULE"))
    parser.add_argument("--pipe", action="store_true", help="run the client in a separate Python process")
    args = parser.parse_args()
    with ExitStack() as stack:
        clap = stack.enter_context(open_native(args.clap, clap=True))
        if args.au:
            lead_backend = stack.enter_context(
                running_instances(args.au.resolve(strict=True), adapter=CheckpointGain)
            )["mix"]

            def render_lead():
                return [lead_backend.render()]

            lead_source = SOURCE_PCM
        else:
            lead_backend = stack.enter_context(open_native(args.vst3, clap=False))
            render_lead = lead_backend.render_pcm
            lead_source = NATIVE_LEFT
        check_pair({"lead": lead_backend, "backing": clap},
                   {"lead": render_lead, "backing": clap.render_pcm},
                   {"lead": (lead_source,), "backing": (NATIVE_LEFT, CLAP_RIGHT)}, pipe=args.pipe)
    client = "JSON pipe" if args.pipe else "in-process"
    print(f"{lead_backend.format} and CLAP ({client}): Apply and Undo matched native PCM and preserved the peer state.")


if __name__ == "__main__":
    main()
