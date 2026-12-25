"""Rank reproduced local timing observations without counting repeated saves."""
import json

import route_history as history


def observations(audit):
    for song in audit["results"]:
        for check in song["windows"]:
            location = dict(file=song["file"], sha256=song["sha256"], window=check["window"])
            for failure in check["failures"]:
                yield (failure["step"]["feature"], failure["phase"], failure["code"]), dict(
                    **location, inputSha256=failure["step"]["inputSha256"])
            for finding in check["findings"]:
                step = finding["firstDivergence"]
                delta = step["evaluation"]
                example = dict(**location, difference=delta, hint=finding["candidate"]["hint"])
                target = finding["candidate"].get("regressionTarget")
                if target:
                    example["target"] = target
                yield (step["feature"], "difference", delta["field"]), example


def witness(example):
    # An exception or count discrepancy has no reliable note identity.
    target = example.get("target", {})
    return example["sha256"], target.get("clipId"), target.get("noteId")


def order_queue(queue):
    queue.sort(key=lambda g: (g["phase"] == "difference", -g["distinctScores"],
                              -g.get("distinctFirstEvents", g.get("distinctFirstNotes", 0)), g["feature"],
                              g["phase"], g["issue"], g["variant"]))
    for position, group in enumerate(queue, 1):
        group["priority"] = position


def rank(records):
    groups = {}
    resolved = {}
    for name, (key, report) in sorted(records.items()):
        baseline, candidate = history.EXPERIMENTS[name]
        if report["decision"] == "review":
            for kind, example in observations(report["baseline"]):
                resolved[(baseline, kind, history.encode(example))] = key
        for side, variant in (("candidate", candidate), ("baseline", baseline)):
            for kind, example in observations(report[side]):
                if side == "baseline" and kind[1] == "difference":
                    continue
                group = groups.setdefault((side, variant, kind), {})
                group.setdefault(witness(example), (key, example))

    queues = {"candidate": [], "baseline": []}
    for (side, variant, kind), evidence in groups.items():
        feature, phase, issue = kind
        songs = len({w[0] for w in evidence})
        examples = []
        for key, example in evidence.values():
            entry = dict(record=key, **example)
            control = resolved.get((variant, kind, history.encode(example)))
            if control:
                entry["recoveryRecord"] = control
            examples.append(entry)
        queues[side].append(dict(variant=variant, feature=feature, phase=phase, issue=issue,
                                 distinctScores=songs, recurrent=songs > 1,
                                 distinctFirstNotes=sum(w[2] is not None for w in evidence),
                                 examples=examples))
    for queue in queues.values():
        order_queue(queue)
    return dict(candidateReview=queues["candidate"], baselineFailures=queues["baseline"])


def summarize(directory=history.STORE):
    context = history.identity()
    current = history.encode(context)
    records, measured, excluded = {}, {}, []
    for path in sorted(directory.glob("*.json")):
        key = path.stem
        try:
            item = history.read(key, directory)
            name = item["experiment"]
            stored_context = history.encode(item["context"])
            stored_report = history.encode(item["report"])
        except (ValueError, KeyError, TypeError, OSError, RecursionError):
            excluded.append(dict(id=key, reason="unreadable"))
            continue
        if stored_context != current:
            excluded.append(dict(id=key, reason="stale"))
            continue
        # Replay once per registered experiment, then compare every stored report.
        if name not in measured:
            measured[name] = history.run(name, context)
        if history.encode(measured[name]) != stored_report:
            excluded.append(dict(id=key, reason="not-reproduced"))
        elif name in records:
            excluded.append(dict(id=key, reason="duplicate"))
        else:
            records[name] = (key, measured[name])
    if history.encode(history.identity()) != current:
        raise ValueError("context changed during ranking")
    return dict(contract="local-route-priorities/1", clock="song-tick-notes-960ppq/1",
                contextSha256=history.cr.digest(current), reviewOnly=True,
                reproduced={name: key for name, (key, _) in sorted(records.items())},
                missing=sorted(set(history.EXPERIMENTS) - records.keys()),
                excluded=excluded, **rank(records))


if __name__ == "__main__":
    result = summarize()
    print(json.dumps(result, indent=2))
    raise SystemExit(1 if result["missing"] or any(
        row["reason"] in ("unreadable", "not-reproduced") for row in result["excluded"]
    ) else 0)
