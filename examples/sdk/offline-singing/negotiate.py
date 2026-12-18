"""Route voices to trusted process commands. No command is read from a score."""
import argparse
import json
from pathlib import Path
import subprocess
import sys
import wave

from ostf_sdk._offline_singing import _project_score
from ostf_sdk._singing_mapping import _choices, _map_phones, _read_map
from ostf_sdk._singing_transport import _VERSION, _prepare, _wire
from reuse import previous, render


def exchange(command, message):
    result = subprocess.run(command, input=_wire(message), stdout=subprocess.PIPE, check=True, timeout=30)
    return json.loads(result.stdout)


def run(source, dest, default, routes=None, strict=False, inspect_only=False, reuse=None, ipa_map=None,
        ipa_choices=None, holds=()):
    requests, expansions = _project_score(source, holds)
    routes = routes or {}
    if set(routes) - {r["voice"]["id"] for r in requests}:
        raise ValueError("unknown voice route")
    rules = _read_map(ipa_map) if ipa_map is not None else {}
    choices = _choices(requests, ipa_choices, expansions) if ipa_choices is not None else {}
    project = ipa_map is not None or ipa_choices is not None
    decisions = []
    engines = {}
    jobs = []
    for request in requests:
        command = tuple(routes.get(request["voice"]["id"], default))
        if not command or not all(isinstance(s, str) and s for s in command):
            raise ValueError("expected executable and arguments")
        if command not in engines:
            engines[command] = exchange(command, dict(protocol=_VERSION, operation="capabilities"))
        caps = engines[command]
        # Validate the advertised format and inventory before consulting any rule.
        job = _prepare(request, caps, strict and not project)
        if project:
            projected, audit = _map_phones(request, caps, rules, choices)
            details = {"ipaDecisions": audit}
            changes = [choice.audit for (voice, _), choice in choices.items()
                       if voice == request["voice"]["id"] and choice.audit]
            if changes:
                details["timingChanges"] = changes
            decisions.append(details)
            job = _prepare(projected, caps, strict)
        jobs.append((command, job))
    if inspect_only:
        plans = [dict(voiceId=j["voice"]["id"], capabilities=j["capabilities"],
                      unsupported=j["unsupported"]) for _, j in jobs]
        for plan, audit in zip(plans, decisions):
            plan.update(audit)
        for plan in plans:
            if plan["voiceId"] in expansions:
                plan["holdExpansions"] = expansions[plan["voiceId"]]
        return plans
    prior = [previous(reuse, i) if reuse else None for i in range(len(jobs))]
    results = [render(cmd, job, old, exchange) for (cmd, job), old in zip(jobs, prior)]
    dest.mkdir(parents=True, exist_ok=False)
    for index, (job, report, placed) in enumerate(results):
        if project:
            report.update(decisions[index])
        if report["voiceId"] in expansions:
            report["holdExpansions"] = expansions[report["voiceId"]]
        for name, data in (("request", job), ("report", report)):
            (dest / f"{index}.{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False),
                                                       encoding="utf8")
        with wave.open(str(dest / f"{index}.wav"), "wb") as stream:
            stream.setparams((1, 2, report["outputPcm"]["rateHz"], 0, "NONE", "NONE"))
            stream.writeframes(placed)
    return [report for _, report, _ in results]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--hold", action="append", nargs=2, default=[], metavar=("VOICE", "EVENT"),
                        help="expand one unassigned IPA vowel across its aligned notes")
    parser.add_argument("--ipa-choices", type=Path, help="select authored IPA per voice and unit")
    parser.add_argument("--ipa-map", type=Path, help="trusted ipa-map/1 rules for this render")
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
    mapping = args.ipa_map.read_bytes() if args.ipa_map is not None else None
    choices = args.ipa_choices.read_bytes() if args.ipa_choices is not None else None
    print(json.dumps(run(args.score.read_bytes(), args.output, default, routes, args.strict,
                         args.inspect, args.reuse, mapping, choices, args.hold), indent=2))
