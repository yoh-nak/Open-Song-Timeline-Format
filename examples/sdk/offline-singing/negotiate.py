"""Route voices to trusted process commands. No command is read from a score."""
import argparse
from itertools import zip_longest
import json
import struct
from pathlib import Path
import subprocess
import sys
import wave

from ostf_sdk._offline_singing import _project_score
from ostf_sdk._singing_mapping import _choices, _map_phones, _read_map, _voice_choices
from ostf_sdk._singing_preflight import _SelectionError, _phoneme_issues, _resolve_selections
from ostf_sdk._singing_transport import _VERSION, _end_pitch_request, _prepare, _wire
from reuse import previous_by_voice, render, validate_bodies


class UnsupportedPhonemes(ValueError):
    """Strict rendering was blocked after every voice had been checked."""

    def __init__(self, plans, source_hash):
        blocked = [p for p in plans if p["unsupported"]]
        self.report = dict(format="offline-preflight/1", code="unsupported-phoneme",
                           sourceSha256=source_hash, blockedVoiceCount=len(blocked),
                           unsupportedEventCount=sum(len(p["unsupported"]) for p in blocked),
                           voices=plans)
        super().__init__("unsupported phonemes: " + ", ".join(
            f'{p["voiceId"]} ({len(p["unsupported"])})' for p in blocked))

    def __reduce__(self):
        # ProcessPoolExecutor must reconstruct this exception from the
        # preflight plans, not from ValueError's formatted message.
        return type(self), (self.report["voices"], self.report["sourceSha256"])


def exchange(command, message):
    result = subprocess.run(command, input=_wire(message), stdout=subprocess.PIPE, check=True, timeout=30)
    return json.loads(result.stdout)


def _output_pcm(job):
    body = job["pcm"]
    return dict(body, frameCount=body["frameCount"] + job["capabilities"]["timing"]["tailFrames"])


def _mix_plan(jobs, voice_ends=False):
    """Take the latest actual stem end, including that stem's own tail."""
    validate_bodies([job for _, job in jobs], voice_ends)
    body = jobs[0][1]["pcm"]
    stems = []
    for i, (_, job) in enumerate(jobs):
        caps = job["capabilities"]
        length = _output_pcm(job)["frameCount"]
        stems.append(dict(file=f"{i}.wav", voiceId=job["voice"]["id"], requestId=job["requestId"],
                          engineId=caps["engineId"], frameCount=length, timing=caps["timing"]))
        if voice_ends:
            stems[-1]["bodyFrameCount"] = job["pcm"]["frameCount"]
    output = dict(body, frameCount=max(s["frameCount"] for s in stems))
    version = "offline-mix/2" if voice_ends else "offline-mix/1"
    return dict(format=version, file="mix.wav", pcm=output,
                bodyFrameCount=max(job["pcm"]["frameCount"] for _, job in jobs),
                sourceSha256=jobs[0][1]["sourceSha256"], divisor=len(stems), stems=stems)


def _mix_pcm(plan, results):
    # _place has already removed latency. Keep constant gain after a shorter tail ends.
    streams = []
    for stem, (job, _, pcm) in zip(plan["stems"], results, strict=True):
        if job["requestId"] != stem["requestId"] or len(pcm) != 2 * stem["frameCount"]:
            raise ValueError("mix stem does not match planned request or length")
        streams.append(struct.iter_unpack("<h", pcm))
    data = bytearray(plan["pcm"]["frameCount"] * 2)
    for i, samples in enumerate(zip_longest(*streams, fillvalue=(0,))):
        struct.pack_into("<h", data, i * 2, sum(s[0] for s in samples) // plan["divisor"])
    return data


def _plan_voice(request, caps, choices, rules, expansions, project, hold_end_pitch):
    # Validate the advertised format and inventory before consulting any rule.
    projected = request
    details = {}
    if project:
        _prepare(request, caps)
        candidates = []
        projected, audit = _map_phones(request, caps, rules, choices, candidates)
        details = {"ipaDecisions": audit}
        if candidates:
            details["ipaCandidates"] = candidates
        changes = [choice.audit for (voice, _), choice in choices.items()
                   if voice == request["voice"]["id"] and choice.audit]
        if changes:
            details["timingChanges"] = changes
    if hold_end_pitch:
        projected = _end_pitch_request(projected)
    job = _prepare(projected, caps)
    if job["unsupported"]:
        details["phonemeIssues"] = _phoneme_issues(
            request, job, choices, expansions.get(job["voice"]["id"], []))
    return job, details


def _pitch_plan(job):
    """Report in-note pitch targets, independent of voicing, latency and release."""
    curves = {}
    for curve in job["pitchCurves"]:
        key = curve["targetNoteId"]
        if key in curves:
            raise ValueError("pitch plan requires a single curve per note: " + key)
        curves[key] = curve
    notes = []
    for note in job["notes"]:
        curve = curves.get(note["id"])
        points = curve["points"] if curve else []
        start, end = note["startFrame"], note["endFrame"]
        edges = [start] + [p["frame"] for p in points if start < p["frame"] < end] + [end]
        index = 0
        segments = []
        for left, right in zip(edges, edges[1:]):
            while index + 1 < len(points) and points[index + 1]["frame"] <= left:
                index += 1
            first = last = points[index]["value"] if points else 0
            if (curve and curve["interpolation"] == "linear" and index + 1 < len(points)
                    and left >= points[index]["frame"]):
                p, q = points[index:index + 2]
                slope = (q["value"] - p["value"]) / (q["frame"] - p["frame"])
                first = p["value"] + slope * (left - p["frame"])
                last = p["value"] + slope * (right - 1 - p["frame"])
            segments.append(dict(startFrame=left, endFrame=right, firstCents=first, lastCents=last))
        notes.append(dict(note, curveId=curve["id"] if curve else None, segments=segments))
    phones = [dict(eventId=e["id"], unitId=e["unit_id"], noteId=e["resolvedNoteId"],
                   alphabet=e["alphabet"], symbol=e["symbol"],
                   startFrame=e["startFrame"], endFrame=e["endFrame"]) for e in job["phonemes"]]
    return dict(format="offline-pitch-plan/1", notes=notes, pitchCurves=job["pitchCurves"], phonemes=phones)


def _pcm_difference(before, after, origin):
    """Compare aligned mono s16le frames, including the release tail."""
    if len(before)!=len(after) or len(after)%2:
        raise ValueError("unaligned PCM comparison")
    if before==after:
        return dict(startFrame=None,endFrame=None,changedFrameCount=0)
    first=last=None
    count=0
    for frame,(a,b) in enumerate(zip(memoryview(before).cast("h"),memoryview(after).cast("h")),origin):
        if a!=b:
            if first is None:
                first=frame
            last=frame
            count+=1
    return dict(startFrame=first,endFrame=last+1,changedFrameCount=count)


def run(source, dest, default, routes=None, strict=False, inspect_only=False, reuse=None, ipa_map=None,
        ipa_choices=None, holds=(), mix=False, start_frame=None, voice_ends=False, hold_end_pitch=False,
        voice_choices=None, apply_ipa=None, pitch_plan=False):
    requests, expansions = _project_score(source, holds, start_frame, voice_ends)
    routes = routes or {}
    voice_ids = {r["voice"]["id"] for r in requests}
    if len(voice_ids) != len(requests):
        raise ValueError("duplicate current voice ID")
    if set(routes) - voice_ids:
        raise ValueError("unknown voice route")
    rules = _read_map(ipa_map) if ipa_map is not None else {}
    if voice_choices is not None and ipa_choices is not None:
        raise ValueError("choose either a shared IPA policy or per-voice policies")
    if voice_choices is not None:
        choices = _voice_choices(requests, voice_choices, expansions)
    else:
        choices = _choices(requests, ipa_choices, expansions) if ipa_choices is not None else {}
    project = ipa_map is not None or ipa_choices is not None or bool(voice_choices)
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
        job, details = _plan_voice(request, caps, choices, rules, expansions, project, hold_end_pitch)
        decisions.append(details)
        jobs.append((command, job))
    if apply_ipa is not None:
        overrides, accepted = _resolve_selections(apply_ipa, requests, expansions, decisions, jobs)
        choices.update(overrides)
        for i, request in enumerate(requests):
            voice = request["voice"]["id"]
            applied = [item for (v, _), item in accepted.items() if v == voice]
            if not applied:
                continue
            command, original = jobs[i]
            job, details = _plan_voice(request, original["capabilities"], choices, rules,
                                       expansions, True, hold_end_pitch)
            # Remaining IDs must still refer to the unmodified preflight on the next call.
            remaining = [issue for issue in decisions[i]["phonemeIssues"]
                         if (voice, issue["unitId"]) not in accepted]
            if remaining:
                details["phonemeIssues"] = remaining
            details["appliedAlternatives"] = applied
            jobs[i] = command, job
            decisions[i] = details
    if pitch_plan:
        for (_, job), details in zip(jobs, decisions, strict=True):
            details["pitchPlan"] = _pitch_plan(job)
    mix_plan = _mix_plan(jobs, voice_ends) if mix else None
    blocked = strict and any(job["unsupported"] for _, job in jobs)
    if inspect_only or blocked:
        plans = [dict(voiceId=j["voice"]["id"], trackId=j["voice"]["trackId"], clipId=j["clipId"],
                      ppq=j["ppq"], capabilities=j["capabilities"], pcm=j["pcm"],
                      outputPcm=_output_pcm(j), unsupported=j["unsupported"]) for _, j in jobs]
        for plan, audit in zip(plans, decisions):
            plan.update(audit)
        for plan, (_, job) in zip(plans, jobs, strict=True):
            if "endPitch" in job:
                plan["endPitch"] = job["endPitch"]
            if mix:
                plan["mixPcm"] = mix_plan["pcm"]
            if plan["voiceId"] in expansions:
                plan["holdExpansions"] = expansions[plan["voiceId"]]
        if blocked:
            raise UnsupportedPhonemes(plans, jobs[0][1]["sourceSha256"])
        return plans
    prior = previous_by_voice(reuse) if reuse else {}
    results = [render(cmd, job, prior.get(job["voice"]["id"]), exchange) for cmd, job in jobs]
    if mix:
        mixed = _mix_pcm(mix_plan, results)
    dest.mkdir(parents=True, exist_ok=False)
    for index, (job, report, placed) in enumerate(results):
        report.update(decisions[index])
        # Only the host can compare against the locally verified prior receipt.
        report.pop("pcmDifference",None)
        if report["mode"] in ("partial","reused"):
            previous=prior[job["voice"]["id"]]
            report["pcmDifference"]=_pcm_difference(previous[1],placed,job["pcm"]["startFrame"])
        if report["voiceId"] in expansions:
            report["holdExpansions"] = expansions[report["voiceId"]]
        for name, data in (("request", job), ("report", report)):
            (dest / f"{index}.{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False),
                                                       encoding="utf8")
        with wave.open(str(dest / f"{index}.wav"), "wb") as stream:
            stream.setparams((1, 2, report["outputPcm"]["rateHz"], 0, "NONE", "NONE"))
            stream.writeframes(placed)
    if mix:
        with wave.open(str(dest / mix_plan["file"]), "wb") as stream:
            stream.setparams((1, 2, mix_plan["pcm"]["rateHz"], 0, "NONE", "NONE"))
            stream.writeframes(mixed)
        (dest / "mix.json").write_text(json.dumps(mix_plan, indent=2), encoding="utf8")
    return [report for _, report, _ in results]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--hold-end-pitch", action="store_true",
                        help="keep the last in-note pitch through a phoneme crossing the note end")
    parser.add_argument("--voice-ends", action="store_true",
                        help="end each voice at its last note or phoneme before appending its own tail")
    parser.add_argument("--start-frame", type=int, help="absolute 48 kHz WAV origin at or before all notes and phones")
    parser.add_argument("--hold", action="append", nargs=2, default=[], metavar=("VOICE", "EVENT"),
                        help="expand one unassigned IPA vowel across its aligned notes")
    policies = parser.add_mutually_exclusive_group()
    policies.add_argument("--ipa-choices", type=Path, help="select authored IPA per voice and unit")
    policies.add_argument("--voice-choices", action="append", nargs=2, metavar=("VOICE", "FILE"),
                          help="bind an ipa-choice/5 file to one voice, repeat for other voices")
    parser.add_argument("--apply-ipa", type=Path, help="apply explicit offline-selection/1 choices after rechecking")
    parser.add_argument("--ipa-map", type=Path, help="trusted ipa-map/1 rules for this render")
    parser.add_argument("--strict", action="store_true")
    parser.add_argument("--reuse", type=Path, help="prior 0.2 render directory, matched by voice ID")
    parser.add_argument("--mix", action="store_true", help="write aligned mix.wav and mix.json")
    parser.add_argument("--pitch-plan", action="store_true", help="report in-note pitch segments and phoneme frames")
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
    per_voice = {}
    for voice, path in args.voice_choices or []:
        if voice in per_voice:
            parser.error("supply at most one IPA policy per voice")
        per_voice[voice] = Path(path).read_bytes()
    choices = args.ipa_choices.read_bytes() if args.ipa_choices is not None else None
    try:
        result = run(args.score.read_bytes(), args.output, default, routes, args.strict,
                     args.inspect, args.reuse, mapping, choices, args.hold, args.mix, args.start_frame,
                     args.voice_ends, args.hold_end_pitch, per_voice or None,
                     args.apply_ipa.read_bytes() if args.apply_ipa is not None else None, args.pitch_plan)
    except _SelectionError as exc:
        print(json.dumps(exc.report))
        sys.exit(3)
    except UnsupportedPhonemes as exc:
        print(json.dumps(exc.report, indent=2))
        sys.exit(2)
    print(json.dumps(result, indent=2))
