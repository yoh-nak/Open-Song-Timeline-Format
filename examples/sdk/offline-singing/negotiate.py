"""Route voices to trusted process commands. No command is read from a score."""
import argparse
import json
from pathlib import Path
import subprocess
import sys
import wave

from ostf_sdk._offline_singing import _requests
from ostf_sdk._singing_transport import _VERSION, _prepare, _wire
from reuse import previous, render


def exchange(command, message):
    result = subprocess.run(command, input=_wire(message), stdout=subprocess.PIPE, check=True, timeout=30)
    return json.loads(result.stdout)


def run(source, dest, default, routes=None, strict=False, inspect_only=False, reuse=None):
    requests = _requests(source)
    routes = routes or {}
    if set(routes) - {r["voice"]["id"] for r in requests}:
        raise ValueError("unknown voice route")
    engines = {}
    jobs = []
    for request in requests:
        command = tuple(routes.get(request["voice"]["id"], default))
        if not command or not all(isinstance(s, str) and s for s in command):
            raise ValueError("expected executable and arguments")
        if command not in engines:
            engines[command] = exchange(command, dict(protocol=_VERSION, operation="capabilities"))
        jobs.append((command, _prepare(request, engines[command], strict)))
    if inspect_only:
        return [dict(voiceId=j["voice"]["id"], capabilities=j["capabilities"],
                     unsupported=j["unsupported"]) for _, j in jobs]
    prior = [previous(reuse, i) if reuse else None for i in range(len(jobs))]
    results = [render(cmd, job, old, exchange) for (cmd, job), old in zip(jobs, prior)]
    dest.mkdir(parents=True, exist_ok=False)
    for index, (job, report, placed) in enumerate(results):
        for name, data in (("request", job), ("report", report)):
            (dest / f"{index}.{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False),
                                                       encoding="utf8")
        with wave.open(str(dest / f"{index}.wav"), "wb") as stream:
            stream.setparams((1, 2, report["outputPcm"]["rateHz"], 0, "NONE", "NONE"))
            stream.writeframes(placed)
    return [report for _, report, _ in results]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--strict", action="store_true")
    parser.add_argument("--reuse", type=Path, help="prior 0.2 render directory with receipts")
    parser.add_argument("--inspect", action="store_true")
    parser.add_argument("--route", action="append", nargs=2, default=[], metavar=("VOICE", "COMMAND_JSON"))
    parser.add_argument("score", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("engine", nargs=argparse.REMAINDER)
    args = parser.parse_args()
    routes = {}
    for voice, command in args.route:
        argv = json.loads(command)
        if not isinstance(argv, list) or voice in routes:
            parser.error("supply one JSON argument array per voice")
        routes[voice] = argv
    default = args.engine or [sys.executable, str(Path(__file__).with_name("tone.py"))]
    print(json.dumps(run(args.score.read_bytes(), args.output, default, routes, args.strict, args.inspect, args.reuse),
                     indent=2))
