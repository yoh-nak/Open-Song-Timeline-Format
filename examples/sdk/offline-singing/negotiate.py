"""Route voices to trusted process commands. No command is read from a score."""
import argparse
from itertools import zip_longest
import json
import re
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


class SingerBindingError(ValueError):
    """A routing error that a host can display before rendering any voice."""

    def __init__(self, code, voice=None, component="singer"):
        self.report = dict(code=code, voiceId=voice, component=component)
        super().__init__(f"{voice or 'cast'}: {code} ({component})")

    def __reduce__(self):
        return type(self), (self.report["code"], self.report["voiceId"], self.report["component"])


class SingerLanguageError(ValueError):
    """A host-declared language inventory rejected one or more final IPA events."""

    def __init__(self, issues, voices=None):
        self.issues = issues
        self.voices = voices or []
        super().__init__(f"{len(issues)} events outside the singer language inventory")

    def __reduce__(self):
        return type(self), (self.issues, self.voices)


def _language_limits(policies, bindings, voices):
    if bindings is None or not isinstance(policies, dict) or set(policies) != voices:
        raise SingerBindingError("language-policy-voice-set-mismatch")
    limits = {}
    for voice, policy in policies.items():
        if (not isinstance(policy, dict) or set(policy) != {"singerBinding", "ipaByLanguage"}
                or policy["singerBinding"] != bindings[voice]):
            raise SingerBindingError("language-policy-binding-mismatch", voice)
        rows = policy["ipaByLanguage"]
        if (not isinstance(rows, dict) or not rows
                or any(not isinstance(tag, str) or not tag.strip()
                       or not isinstance(tokens, list) or not tokens
                       or not all(isinstance(t, str) and t.strip() for t in tokens)
                       or len(set(tokens)) != len(tokens) for tag, tokens in rows.items())):
            raise SingerBindingError("invalid-language-inventory", voice)
        limits[voice] = {tag: set(tokens) for tag, tokens in rows.items()}
    return limits


def _language_issues(events, inventory, voice, binding):
    issues = []
    for event in events:
        language = event["language"]
        if event["alphabet"] != "ipa":
            code = "unsupported-notation"
        elif not language:
            code = "unresolved-language"
        elif language not in inventory:
            code = "unsupported-language"
        elif event["requested"] not in inventory[language]:
            code = "unsupported-language-phoneme"
        else:
            continue
        issues.append(dict(event, voiceId=voice, code=code, singerBinding=binding))
    return issues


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


def _validated_stems(plan, results):
    audio = []
    for stem, (job, _, pcm) in zip(plan["stems"], results, strict=True):
        if (job["requestId"] != stem["requestId"] or len(pcm) != 2 * stem["frameCount"]
                or stem["frameCount"] > plan["pcm"]["frameCount"]):
            raise ValueError("mix stem does not match planned request or length")
        audio.append(pcm)
    return audio


def _mix_pcm(plan, results):
    # _place has already removed latency. Keep constant gain after a shorter tail ends.
    streams = [struct.iter_unpack("<h", pcm) for pcm in _validated_stems(plan, results)]
    data = bytearray(plan["pcm"]["frameCount"] * 2)
    for i, samples in enumerate(zip_longest(*streams, fillvalue=(0,))):
        struct.pack_into("<h", data, i * 2, sum(s[0] for s in samples) // plan["divisor"])
    return data


def _plan_voice(request, caps, choices, rules, expansions, project, hold_end_pitch, limits):
    # Validate the advertised format and inventory before consulting any rule.
    projected = request
    details = {}
    inventory = None
    if project:
        _prepare(request, caps)
        candidates = []
        inventory = limits[request["voice"]["id"]] if limits is not None else None
        projected, audit = _map_phones(request, caps, rules, choices, candidates,
                                       language_inventory=inventory)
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
    voice = job["voice"]["id"]
    if inventory is not None:
        issues = _language_issues(details["ipaDecisions"], inventory, voice, caps["singerBinding"])
        if issues:
            details["languageIssues"] = issues
    if job["unsupported"] or "languageIssues" in details:
        details["phonemeIssues"] = _phoneme_issues(
            request, job, choices, expansions.get(voice, []), language_inventory=inventory,
            language_issues=details.get("languageIssues", ()))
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


def _check_singer(voice, expected, caps):
    """Compare host-pinned identities before any synthesis or receipt reuse."""
    fields = ("singer", "model", "voicebank")
    if (not isinstance(expected, dict) or set(expected) != {"format", *fields}
            or expected["format"] != "offline-singer/1"):
        raise SingerBindingError("invalid-singer-binding", voice)
    for key in fields:
        item = expected[key]
        if item is None and key != "singer":
            continue
        if (not isinstance(item, dict) or set(item) != {"id", "version", "sha256"}
                or any(not isinstance(item[k], str) or not item[k].strip() for k in item)
                or not re.fullmatch("[0-9a-f]{64}", item["sha256"])):
            raise SingerBindingError("invalid-singer-identity", voice, key)
    actual = caps.get("singerBinding")
    if not isinstance(actual, dict) or actual.keys() != expected.keys() or actual["format"] != expected["format"]:
        raise SingerBindingError("incompatible-singer-binding", voice)
    for key in fields:
        if actual[key] != expected[key]:
            raise SingerBindingError("singer-identity-mismatch", voice, key)


def run(source, dest, default, routes=None, strict=False, inspect_only=False, reuse=None, ipa_map=None,
        ipa_choices=None, holds=(), mix=False, start_frame=None, voice_ends=False, hold_end_pitch=False,
        voice_choices=None, apply_ipa=None, pitch_plan=False, singer_bindings=None,
        language_policies=None, _selection_source_sha256=None, _before_render=None, _choice_alias=None, _stored_caps=None):
    requests, expansions = _project_score(source, holds, start_frame, voice_ends)
    routes = routes or {}
    voice_ids = {r["voice"]["id"] for r in requests}
    if len(voice_ids) != len(requests):
        raise ValueError("duplicate current voice ID")
    if set(routes) - voice_ids:
        raise ValueError("unknown voice route")
    if singer_bindings is not None and (not isinstance(singer_bindings, dict)
                                        or set(singer_bindings) != voice_ids):
        raise SingerBindingError("singer-voice-set-mismatch")
    rules = _read_map(ipa_map) if ipa_map is not None else {}
    if voice_choices is not None and ipa_choices is not None:
        raise ValueError("choose either a shared IPA policy or per-voice policies")
    if voice_choices is not None:
        candidates = requests
        if _choice_alias is not None:
            # A recalled X-SAMPA variant has a one-to-one IPA spelling for
            # choice validation only. Do not add it to a shared lyric unit.
            candidates = []
            for request in requests:
                voice = request["voice"]["id"]
                units = []
                for unit in request["units"]:
                    variant = _choice_alias.get((voice, unit["id"]))
                    if variant is not None:
                        unit = dict(unit, phonetics=[*unit["phonetics"], variant])
                    units.append(unit)
                candidates.append(dict(request, units=units))
        choices = _voice_choices(candidates, voice_choices, expansions)
    else:
        choices = _choices(requests, ipa_choices, expansions) if ipa_choices is not None else {}
    limits = (_language_limits(language_policies, singer_bindings, voice_ids)
              if language_policies is not None else None)
    project = limits is not None or ipa_map is not None or ipa_choices is not None or bool(voice_choices)
    decisions = []
    engines = {}
    jobs = []
    if _stored_caps is not None and (not inspect_only or not singer_bindings
                                     or set(_stored_caps) - voice_ids or set(_stored_caps) & set(routes)):
        raise ValueError("stored capabilities require disjoint inspection routes")
    for request in requests:
        voice = request["voice"]["id"]
        if _stored_caps is not None and voice in _stored_caps:
            # Rebuild the archived request without launching a substitute engine.
            command, caps = (), _stored_caps[voice]
        else:
            command = tuple(routes.get(voice, default))
            if not command or not all(isinstance(s, str) and s for s in command):
                raise ValueError("expected executable and arguments")
            if command not in engines:
                engines[command] = exchange(command, dict(protocol=_VERSION, operation="capabilities"))
            caps = engines[command]
        if singer_bindings is not None:
            voice = request["voice"]["id"]
            _check_singer(voice, singer_bindings[voice], caps)
        job, details = _plan_voice(request, caps, choices, rules, expansions, project, hold_end_pitch, limits)
        decisions.append(details)
        jobs.append((command, job))
    # A notation host can project distinct authored files to the same IPA job.
    # Bind confirmations to its original bytes without invalidating equivalent PCM.
    if _selection_source_sha256 is not None:
        import hashlib
        for details in decisions:
            for issue in details.get("phonemeIssues", []):
                if "selectionId" in issue:
                    identity = _wire([_selection_source_sha256, issue["selectionId"]])
                    issue["selectionId"] = hashlib.sha256(identity).hexdigest()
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
                                       expansions, True, hold_end_pitch, limits)
            # Remaining IDs must still refer to the unmodified preflight on the next call.
            remaining = [issue for issue in decisions[i]["phonemeIssues"]
                         if (voice, issue["unitId"]) not in accepted]
            if remaining:
                details["phonemeIssues"] = remaining
            details["appliedAlternatives"] = applied
            jobs[i] = command, job
            decisions[i] = details
    if singer_bindings is not None:
        for (_, job), details in zip(jobs, decisions, strict=True):
            details["singerBinding"] = job["capabilities"]["singerBinding"]
    if pitch_plan:
        for (_, job), details in zip(jobs, decisions, strict=True):
            details["pitchPlan"] = _pitch_plan(job)
    mix_plan = _mix_plan(jobs, voice_ends) if mix else None
    blocked = strict and any(job["unsupported"] for _, job in jobs)
    rejected = [issue for details in decisions for issue in details.get("languageIssues", ())]
    if not (blocked or rejected):
        for _, job in jobs:
            caps = job["capabilities"]
            if "trillMinimumFrames" not in caps:
                continue
            minimum = caps["trillMinimumFrames"]
            if type(minimum) is not int or minimum <= 0:
                raise ValueError("invalid trillMinimumFrames")
            for phone in job["phonemes"]:
                if (phone["alphabet"] == "ipa" and phone["symbol"] == "r"
                        and phone["endFrame"]-phone["startFrame"] < minimum):
                    raise ValueError(f'{job["voice"]["id"]}/{phone["id"]}: trill needs {minimum} frames')
    if _before_render is not None and not (blocked or rejected):
        # Inspect the actual negotiated requests before cache access or synthesis.
        _before_render([job for _, job in jobs], decisions, mix_plan)
    if inspect_only or blocked or rejected:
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
        if rejected:
            raise SingerLanguageError(rejected, plans)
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
            if len(previous[1]) == len(placed):
                report["pcmDifference"]=_pcm_difference(previous[1],placed,job["pcm"]["startFrame"])
            else:
                report["previousFrameCount"] = len(previous[1])//2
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
