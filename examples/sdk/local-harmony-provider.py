# SPDX-License-Identifier: MIT
"""Review a Harmony proposal from the same local worker as the JavaScript example."""

from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor
import json
import os
from pathlib import Path
import subprocess
import sys
from time import monotonic
from uuid import uuid4

from ostf_sdk import HarmonyGenerationRequest, HarmonyProviderResult, generate_harmony, materialize_harmony_candidate


WIRE_LIMIT = 4096
TIMEOUT_SECONDS = 3


def exchange(worker, request):
    payload = json.dumps(request).encode("utf-8")
    if len(payload) > WIRE_LIMIT:
        raise ValueError("Harmony provider request exceeds its byte limit.")
    env = {"SystemRoot": os.environ["SystemRoot"]} if os.name == "nt" and "SystemRoot" in os.environ else {}
    deadline = monotonic() + TIMEOUT_SECONDS
    with ThreadPoolExecutor(max_workers=1) as io, subprocess.Popen(
        [sys.executable, "-I", "-B", worker], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL, env=env,
    ) as child:
        def read_reply():
            with child.stdin:
                child.stdin.write(payload)
            return child.stdout.read(WIRE_LIMIT + 1)

        transfer = io.submit(read_reply)
        try:
            output = transfer.result(timeout=max(0, deadline - monotonic()))
            if len(output) > WIRE_LIMIT:
                raise ValueError("Local Harmony worker exceeded its output limit.")
            if child.wait(timeout=max(0, deadline - monotonic())) != 0:
                raise ValueError("Local Harmony worker failed.")
        except (TimeoutError, subprocess.TimeoutExpired) as error:
            raise ValueError("Local Harmony worker timed out.") from error
        finally:
            if child.poll() is None:
                child.kill()
    return json.loads(output.decode("utf-8"))


def prepare_example(worker, seed=None, *, waltz=False, six_eight=False, meter_context=False, harmonic_minor=False):
    if waltz and six_eight:
        raise ValueError("Choose one meter for the source Score.")

    def provider(context):
        request_id = str(uuid4())
        version = 2 if meter_context else 1
        request_context = {
            "key": context.key, "mode": context.mode or "major", "ending": context.ending, "ppq": context.ppq,
            "startTick": context.start_tick, "ticksPerBar": context.ticks_per_bar,
        }
        if version == 2:
            request_context["meter"] = context.meter
        if context.seed is not None:
            request_context["seed"] = context.seed
        reply = exchange(worker, {"version": version, "operation": "harmony-degrees",
                                  "requestId": request_id, "context": request_context})
        if (not isinstance(reply, dict) or reply.keys() != {"version", "requestId", "result"}
                or type(reply["version"]) not in (int, float) or reply["version"] != version
                or reply["requestId"] != request_id):
            raise ValueError("Unexpected Harmony worker reply.")
        result = reply["result"]
        if (not isinstance(result, dict) or result.keys() != {"engineId", "engineVersion", "degrees"}
                or not isinstance(result["degrees"], list)):
            raise ValueError("Unexpected Harmony worker reply.")
        return HarmonyProviderResult(result["engineId"], result["engineVersion"], tuple(result["degrees"]))

    source = Path(__file__).with_name("empty-score.ostf").read_bytes()
    if waltz or six_eight:
        score = json.loads(source)
        meter = score["timeline"]["meterChanges"][0]
        meter.update(numerator=6 if six_eight else 3, denominator=8 if six_eight else 4)
        source = json.dumps(score, separators=(",", ":")).encode("utf-8")
    request = HarmonyGenerationRequest("review-local", 0, "A" if harmonic_minor else "C", ending="dominant",
                                       mode="harmonic-minor" if harmonic_minor else None, seed=seed)
    limit = 65536
    candidate = generate_harmony(source, request, limit, provider)
    reviewed = materialize_harmony_candidate(source, request, candidate, limit)
    score = json.loads(reviewed.output.copy_bytes())
    result = {"engine": candidate.provider.engine_id, "scoreSha256": reviewed.output.identify().sha256,
              "chords": [{"label": chord["label"], "start": chord["start"]} for chord in score["harmony"]["chords"]]}
    if seed is not None:
        result["seed"] = seed
    if harmonic_minor:
        result["mode"] = request.mode
    if seed is not None or harmonic_minor:
        result["engineVersion"] = candidate.provider.engine_version
    return result


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("worker", type=Path, nargs="?", default=Path(__file__).with_name("local-harmony-worker.py"))
    parser.add_argument("--seed", type=int)
    meter = parser.add_mutually_exclusive_group()
    meter.add_argument("--waltz", action="store_true")
    meter.add_argument("--six-eight", action="store_true")
    parser.add_argument("--meter-context", action="store_true", help="Use wire version 2 with an explicit fixed meter.")
    parser.add_argument("--harmonic-minor", action="store_true")
    options = parser.parse_args()
    print(json.dumps(prepare_example(options.worker, options.seed, waltz=options.waltz,
                                     six_eight=options.six_eight, meter_context=options.meter_context,
                                     harmonic_minor=options.harmonic_minor)))
