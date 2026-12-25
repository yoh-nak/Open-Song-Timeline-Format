"""Serial JSON-lines control worker. Only the local registry supplies executable paths."""
import argparse
from base64 import b64decode, b64encode
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent / "clap"))
from render_voice import OFFLINE, PINS, bank_route, encode_voice, enable_nasals
from cast_routes import FileBank, MissingRoute, _partition_cast, _unique
import cast_fallback
from cast_fallback import HybridCache, _encode, _hybrid, _stem_scope
from formant_bank import BankDigestMismatch, BankNotFound
from xsampa_host import RegionCache, render_score_region

PROTOCOL = "offline-cast-worker/1"
LIMIT = 4 * 1024 * 1024
PREFLIGHT = "offline-cast-preflight/1"


def cast_review(cast, profile, plan, digest, policies=None):
    # Bind the host selection too. Identical engine jobs can use different aliases.
    payload = dict(cast=cast, renderProfile=profile, eventPlan=plan, reviewSha256=digest)
    if policies is not None:
        payload["languagePolicies"] = policies
    return dict(reviewSha256=digest, bindingSha256=sha256(_encode(payload)).hexdigest())


def inspect_pronunciation(source, cast, options, profile, plan):
    """Inspect the entire candidate cast without rendering PCM or touching caches."""
    from negotiate import SingerLanguageError, UnsupportedPhonemes
    from xsampa_host import render
    try:
        reports, audit = render(source, None, **options, inspect_only=True, review=True, pitch_plan=True)
    except (SingerLanguageError, UnsupportedPhonemes) as exc:
        audit = exc.notation
        reports = exc.voices if isinstance(exc, SingerLanguageError) else exc.report["voices"]
        if isinstance(exc, SingerLanguageError):
            # The negotiation layer reports language rejection first. Retain any
            # independent engine inventory failures in the same candidate.
            from xsampa_host import _trace
            _trace(audit, reports)
    policies = options.get("language_policies")
    links = audit.get("eventLinks", {})
    events = {(voice, e["eventId"]): e for voice, rows in links.items() for e in rows}
    checks = {voice: dict(selection=row, status="unchecked", diagnostics=[],
                          phonemeStatus="unchecked", languageStatus="unchecked" if policies else "not-declared")
              for voice, row in cast["voices"].items()}
    for report in reports or []:
        voice = report["voiceId"]
        checks[voice].update(status="supported", engineId=report["capabilities"]["engineId"],
                             phonemeStatus="blocked" if report["unsupported"] else "supported",
                             languageStatus=("blocked" if report.get("languageIssues") else "supported")
                                            if policies else "not-declared",
                             eventCount=len(links[voice]))
    for issue in audit["diagnostics"]:
        voice = issue["voiceId"]
        event = events.get((voice, issue["eventId"]))
        diagnostic = dict(issue)
        if event:
            for key in ("unitId", "resolvedNoteId", "startFrame", "endFrame"):
                diagnostic[key] = event[key]
        checks[voice]["diagnostics"].append(diagnostic)
        checks[voice]["status"] = "blocked"
    supported = all(row["status"] == "supported" for row in checks.values())
    reply = dict(preflight=PREFLIGHT, sourceSha256=audit["sourceSha256"], rateHz=48000,
                 supported=supported, checks=checks, moves=audit.get("frameEdits", {}).get("moves", []))
    if policies is not None:
        reply["languagePolicies"] = policies
    if "pitchEdit" in audit:
        reply["pitchEdit"] = audit["pitchEdit"]
    if supported and profile:
        reply["castReview"] = cast_review(cast, profile, plan, audit["reviewSha256"], policies)
    return reply


def registry(banks, absent=None):
    routes = {}
    for name, digest in PINS.items():
        binding = dict(format="offline-singer/1", model=None, voicebank=None,
                       singer=dict(id=name, version="1", sha256=digest))
        routes[name] = ([sys.executable, "-B", str(OFFLINE/"continuous.py"), "--glottal",
                         "--shared-boundary-resume", "--singer-binding", "--singer", name], binding)
    for alias, path, digest in banks:
        if not alias.strip() or alias in routes or (absent is not None and alias in absent):
            raise ValueError("duplicate or empty route")
        try:
            routes[alias] = FileBank(path, bank_route(path, digest)[1])
        except BankNotFound:
            if absent is None:
                raise
            absent[alias] = (path, digest)
    return routes


class StoredProjectError(ValueError):
    """Project-wide refusal. No local file path or unapproved digest on the wire."""

    def __init__(self, code):
        super().__init__("unconfirmed or unavailable stored stems")
        self.code = code


def _project_digest(stream):
    # Revalidate every byte on every cache hit, without a second full archive
    # in memory. Probe one extra byte even at exactly the size limit.
    digest = sha256()
    chunk = memoryview(bytearray(64 * 1024))
    remaining = 4_000_000
    while True:
        size = stream.readinto(chunk[:remaining + 1])
        if size == 0:
            return digest.hexdigest()
        if size > remaining:
            raise StoredProjectError("stored-project-too-large")
        digest.update(chunk[:size])
        remaining -= size


def _verify_project(project, approved):
    try:
        with Path(project).open("rb") as stream:
            actual = _project_digest(stream)
    except FileNotFoundError as exc:
        raise StoredProjectError("stored-project-missing") from exc
    except OSError as exc:
        raise StoredProjectError("stored-project-unavailable") from exc
    if actual != approved:
        raise StoredProjectError("stored-project-digest-mismatch")


def _bundle_digest(identity, metadata, tracks):
    # Frame each component separately, including the order of the PCM stems.
    digest = sha256(_encode(identity))
    for item in (metadata, *tracks):
        if not isinstance(item, bytes):
            raise ValueError("stale verified bundle")
        digest.update(len(item).to_bytes(8, "little"))
        digest.update(item)
    return digest.digest()


def read_bundle(project, request, cache):
    """Cache a single immutable verified reader response, never a path-only hit."""
    identity = tuple(request[k] for k in ("approved", "score", "cast", "edits"))
    cached = cache.bundle if cache is not None else None
    if cached is not None and cached[0] == identity:
        # The archive is locally replaceable even when its name and size are unchanged.
        _verify_project(project, request["approved"])
        if (len(cached) != 4 or not isinstance(cached[3], tuple)
                or _bundle_digest(identity, cached[1], cached[3]) != cached[2]):
            raise ValueError("stale verified bundle")
        verified = cached
        # Mutable metadata never crosses requests. Only immutable PCM is shared.
        bundle = json.loads(cached[1], object_pairs_hook=_unique)
        tracks = cached[3]
    else:
        reader = OFFLINE.parent/"phoneme-window"/"read_cast.mjs"
        reply = subprocess.run(["node", str(reader), str(project)], input=json.dumps(request).encode(),
                               capture_output=True, timeout=30)
        if reply.returncode:
            # The independent reader verifies its own byte snapshot. Classify
            # file loss on failure without a second read on successful opens.
            _verify_project(project, request["approved"])
            raise StoredProjectError("stored-project-rejected")
        bundle = json.loads(reply.stdout, object_pairs_hook=_unique)
        tracks = tuple(cast_fallback._decode_stored(row.pop("audio")) for row in bundle["stems"])
        metadata = _encode(bundle)
        verified = (identity, metadata, _bundle_digest(identity, metadata, tracks), tracks)
    for row, pcm in zip(bundle["stems"], tracks, strict=True):
        if len(pcm) != 2 * row["frameCount"]:
            raise ValueError("stored stem length mismatch")
        row["audio"] = pcm
    # The independent reader returns complete stems. Recheck the new slice on every hit.
    origin = bundle["startFrame"]
    if not origin <= request["start"] < request["end"] <= origin + bundle["frameCount"]:
        raise ValueError("unconfirmed or unavailable stored stems")
    return bundle, verified


def stored_group(source, saved, cast, start, frames, fallback, missing, live_options=None, hybrid_cache=None, profile=None, preview=None, review=None):
    # Always verify the complete bundle before any local synthesis.
    project, approved = fallback
    digest = sha256(source).hexdigest()
    request = dict(approved=approved, score=digest, cast=sha256(saved).hexdigest(),
                   edits=sha256(_encode(dict(renderProfile=profile)) if profile else b"{}").hexdigest(),
                   start=start, end=start+frames,
                   voiceId=None, hybrid=True)
    settings = {}
    if preview:
        request["edits"], plan = preview
        settings["pitch_plan"] = True
        if plan and "moves" in plan:
            settings["frame_moves"] = dict(sourceSha256=digest, rateHz=48000, moves=plan["moves"])
    bundle, verified = read_bundle(project, request, hybrid_cache)
    live = {}
    prepared = None
    if live_options is not None:
        if any(not row.get("requestId") or "capabilities" not in row for row in bundle["stems"]):
            raise ValueError("stored stems lack render identities")
        prepared = _hybrid(source, live_options, settings, request, bundle, isolated=True,
                           cache=hybrid_cache, reviewed_sha256=review["reviewSha256"] if review else None)
        live = prepared["liveStems"]
    offset = 2*(start-bundle["startFrame"])
    voices = {}
    for row in bundle["stems"]:
        key = row["voiceId"]
        if not row.get("requestId") or key in voices:
            raise ValueError("missing or duplicate stored identity")
        if key in live:
            audio = live[key]
        else:
            audio = row["audio"]
        if profile and key in live and audio != row["audio"]:
            raise ValueError(f"profiled stem differs from approved PCM for {key}")
        pcm = audio[offset:offset+2*frames].ljust(2*frames, bytes(1))
        packet = encode_voice(pcm, start, frames)
        voices[key] = dict(requestId=row["requestId"], selection=cast["voices"][key],
                           reuse=dict(mode=prepared["reuse"][key] if key in live else "stored"),
                           state=b64encode(packet).decode("ascii"))
    extra = {}
    if preview:
        extra["previewSha256"] = request["edits"]
        if plan:
            for key, voice in voices.items():
                voice["events"] = prepared["events"][key]
            extra["eventPlan"] = dict(format=EVENT_PLAN, rateHz=48000,
                                      lyricUnits=prepared["lyricUnits"], moves=prepared["moves"])
            if "pitchEdit" in prepared:
                extra["eventPlan"]["pitchEdit"] = prepared["pitchEdit"]
        if review:
            extra["castReview"] = review
            if "language_policies" in live_options:
                extra["languagePolicies"] = live_options["language_policies"]
    if voices.keys() != cast["voices"].keys():
        raise ValueError("incomplete stored group")
    if hybrid_cache is not None:
        if prepared is None:
            hybrid_cache.clear()
        else:
            hybrid_cache.commit(prepared["scope"], prepared["results"], cast["voices"])
            hybrid_cache.bundle = verified
    return dict(**extra, sourceSha256=digest, voices=voices, storedProjectSha256=approved,
                unregistered=missing.unregistered, missingBanks=missing.missing_banks)


RANGES = "s16le-ranges/1"
EVENT_PLAN = "singing-region-events/1"


def split_patch(old, new, origin, header, patch):
    """Omit at most 63 large unchanged gaps within one stem-patch/1 span."""
    from heapq import nlargest
    lo, hi = header["startFrame"]-origin, header["endFrame"]-origin
    if hi-lo < 66:
        return patch
    def gaps():
        left = lo
        x, y = memoryview(old).cast("h"), memoryview(new).cast("h")
        for i in range(lo, hi):
            if x[i] != y[i]:
                if i-left >= 64:
                    yield i-left, left, i
                left = i+1
    cuts = sorted((a,b) for _,a,b in nlargest(63, gaps()))
    if not cuts:
        return patch
    spans = []
    data = bytearray()
    for a,b in [*cuts, (hi,hi)]:
        spans.append([origin+lo, origin+a])
        data.extend(new[2*lo:2*a])
        lo = b
    candidate = dict(patch, ranges=spans, pcm=b64encode(data).decode("ascii"))
    return candidate if len(json.dumps(candidate)) < len(json.dumps(patch)) else patch


def packet_patch(previous, packet, key, start, frames, base_id, base_pin, after_id, ranges=False):
    from stem_patch import _stem_span
    if not previous or frames > 32*48000:
        return None
    job, audio, _ = previous
    offset = 2*(start-job["pcm"]["startFrame"])
    if job["requestId"] != base_id or offset < 0 or offset+2*frames > len(audio):
        return None
    old = audio[offset:offset+2*frames]
    if sha256(encode_voice(old, start, frames)).hexdigest() != base_pin:
        return None
    header, payload = _stem_span(key, start, base_id, after_id, old, packet[24:])
    patch = dict(header=header, pcm=b64encode(payload).decode("ascii"),
                 packetSha256=sha256(packet).hexdigest())
    if ranges:
        patch = split_patch(old, packet[24:], start, header, patch)
    # Compare the actual JSON fields using the same encoding as emit().
    if len(json.dumps(dict(statePatch=patch))) >= 4*((len(packet)+2)//3)+len('{"state": ""}'):
        return None
    return patch


class _CastRegionCache(RegionCache):
    """Remember which registrations produced the last committed stems."""

    def __init__(self):
        super().__init__()
        self.aliases = {}

    def publish(self, results, voices):
        aliases = {voice: row["route"] for voice, row in voices.items()}
        self._commit(results)
        self.aliases = aliases

    def discard_alias(self, alias):
        # A failed request may have moved a singer. Use the previous cast.
        for voice, registered in self.aliases.items():
            if registered == alias:
                self._entries.pop(voice, None)


class _PendingRegion(RegionCache):
    """Hold the cache update until file registrations are checked again."""

    def __init__(self, cache, hybrid_cache=None, scope=None):
        self.hybrid_cache = hybrid_cache
        self.scope = scope
        self.prior = cache
        self.results = None

    def _read(self):
        return self.prior._read()

    def _read_for_jobs(self, jobs):
        prior = self._read()
        if self.scope is not None and self.hybrid_cache.scope != self.scope:
            prior.update(self.hybrid_cache.matching(self.scope, jobs))
        return prior

    def _commit(self, results):
        self.results = results


def render_group(msg, routes, cache, fallback=None, absent=None, hybrid=False, hybrid_cache=None,
                 nasal_links=False, state_reuse=False, event_plan=False, anchor_pickup_s=False, profile=None, preflight=False):
    allowed = {"castBytes", "knownStates", "patchBases", "patchRanges"} if state_reuse else {"castBytes"}
    if event_plan:
        allowed.add("eventPlan")
    plan = msg.get("eventPlan")
    if "eventPlan" in msg:
        if (not event_plan or not isinstance(plan, dict) or plan.get("format") != EVENT_PLAN
                or set(plan) - {"format", "moves", "pitchEdit"}):
            raise ValueError("invalid event plan")
        if "moves" in plan and (not isinstance(plan["moves"], list) or not plan["moves"]
                or any(not isinstance(m, dict) or set(m) != {"voiceId","left","right","fromFrame","toFrame"}
                       for m in plan["moves"])):
            raise ValueError("expected shared frame boundaries")
    if plan and "pitchEdit" in plan:
        if (not profile or not isinstance(plan["pitchEdit"], dict)
                or ("previewSha256" in msg and "castReview" not in msg)):
            raise ValueError("pitch edit requires a pinned event plan and reviewed archive recall")
    preview = None
    if "previewSha256" in msg:
        pin = msg["previewSha256"]
        if (not profile or not hybrid or not fallback
                or ("castReview" not in msg and not (plan and plan.get("moves")))
                or not isinstance(pin, str) or len(pin) != 64 or any(c not in "0123456789abcdef" for c in pin)):
            raise ValueError("invalid preview recall")
        preview = (pin, plan)
        allowed.add("previewSha256")
    policies = msg.get("languagePolicies")
    if "languagePolicies" in msg:
        if (not preflight or not profile or not isinstance(policies, dict) or not policies
                or not ("preflight" in msg or "castReview" in msg)):
            raise ValueError("expected pinned language preflight or reviewed local render")
        allowed.add("languagePolicies")
    review = msg.get("castReview")
    if "castReview" in msg:
        digest = review.get("reviewSha256") if isinstance(review, dict) else None
        if (not preflight or not profile or not isinstance(digest, str)
                or len(digest) != 64 or any(c not in "0123456789abcdef" for c in digest)
                or review != cast_review(msg.get("cast"), profile, plan, digest, policies)):
            raise ValueError("missing or stale cast review")
        allowed.add("castReview")
    inspecting = "preflight" in msg
    required = {"protocol", "ticket", "score", "cast"}
    if inspecting:
        if (not preflight or msg["preflight"] != PREFLIGHT or
                set(msg) - {"castBytes", "eventPlan", "languagePolicies"} != required | {"preflight"}):
            raise ValueError("invalid or unavailable cast preflight")
    elif set(msg) - allowed != required | {"start", "frames"}:
        raise ValueError("unexpected fields")
    if not inspecting:
        start, frames = msg["start"], msg["frames"]
        if (type(start) is not int or type(frames) is not int or start < 0
                or not 0 < frames <= 2880000 or start + frames > 2147483647*48000):
            raise ValueError("invalid frame range")
    source = b64decode(msg["score"], validate=True)
    if not source or len(source) > 1048576:
        raise ValueError("invalid score size")
    score = json.loads(source.decode("utf8"), object_pairs_hook=_unique)
    ids = [v["id"] for v in score["lyrics"]["voices"]]
    saved = json.dumps(msg["cast"], ensure_ascii=False, allow_nan=False).encode()
    if "castBytes" in msg:
        # An archive may use different whitespace, Unicode escapes or key order.
        raw = b64decode(msg["castBytes"], validate=True)
        original = json.loads(raw.decode("utf8"), object_pairs_hook=_unique)
        if json.dumps(original, sort_keys=True, allow_nan=False) != json.dumps(msg["cast"], sort_keys=True):
            raise ValueError("cast bytes disagree with selection")
        saved = raw
    if (not ids or len(set(ids)) != len(ids) or set(ids) != set(msg["cast"]["voices"])
            or (not inspecting and len(ids)*frames > 11520000)):
        raise ValueError("invalid or oversized cast")
    known = msg.get("knownStates", {})
    if (not isinstance(known, dict) or not known.keys() <= set(ids)
            or any(not isinstance(pin, str) or len(pin) != 64
                   or any(c not in "0123456789abcdef" for c in pin) for pin in known.values())):
        raise ValueError("invalid knownStates")
    bases = msg.get("patchBases", {})
    if (not isinstance(bases, dict) or not bases.keys() <= known.keys()
            or any(not isinstance(v, str) or not v for v in bases.values())):
        raise ValueError("invalid patchBases")
    if "patchRanges" in msg and (msg["patchRanges"] != RANGES or not bases):
        raise ValueError("invalid patchRanges")
    # A missing local registration is still pinned. Recheck it on each request.
    if absent:
        routes = routes.copy()
        attempted = set()
        for row in msg["cast"]["voices"].values():
            alias = row["route"]
            if alias in absent:
                path, digest = absent[alias]
                if row["binding"]["voicebank"]["sha256"] != digest:
                    raise ValueError("missing bank identity mismatch")
                if alias in attempted:
                    continue
                attempted.add(alias)
                try:
                    routes[alias] = FileBank(path, bank_route(path, digest)[1])
                except BankDigestMismatch as exc:
                    exc.route = row["route"]
                    raise
                except BankNotFound:
                    # This binding can only select an approved stored take.
                    # Keep the unresolved alias out of the live registry.
                    pass
    options, unknown, files = _partition_cast(source, saved, routes)
    configure_routes(options, nasal_links, anchor_pickup_s)
    if policies is not None:
        options["language_policies"] = policies
    if plan and "pitchEdit" in plan:
        options["pitch_edit"] = plan["pitchEdit"]
    if inspecting:
        if unknown or files:
            raise MissingRoute(unknown, files)
        if plan and "moves" in plan:
            options["frame_moves"] = dict(sourceSha256=msg["cast"]["sourceSha256"],
                                          rateHz=48000, moves=plan["moves"])
        return inspect_pronunciation(source, msg["cast"], options, profile, plan)
    if unknown or files:
        if review and not preview:
            raise MissingRoute(unknown, files)
        if plan and not preview:
            raise ValueError("event plan requires all local voices")
        missing = MissingRoute(unknown, files)
        if not fallback:
            raise missing
        if absent:
            lost = [v for v in missing.unregistered if msg["cast"]["voices"][v]["route"] in absent]
            missing = MissingRoute([v for v in missing.unregistered if v not in lost],
                                   [*missing.missing_banks, *lost])
        if profile and missing.unregistered:
            raise ValueError("profiled fallback requires registered banks")
        return stored_group(source, saved, msg["cast"], start, frames, fallback, missing,
                            options if hybrid and (options["routes"] or preview) else None, hybrid_cache, profile, preview, review)
    if review:
        # Preflight always collects pitch decisions, even with no event output.
        options.update(reviewed_sha256=review["reviewSha256"], event_plan=True)
    if plan:
        options["event_plan"] = True
        if "moves" in plan:
            options["frame_moves"] = dict(sourceSha256=msg["cast"]["sourceSha256"],
                                          rateHz=48000, moves=plan["moves"])
    previous = cache._read() if bases and cache is not None and frames <= 32*48000 else {}
    recheck = profile is not None and any(
        isinstance(routes[row["route"]], FileBank) for row in msg["cast"]["voices"].values())
    scope = None
    if hybrid_cache is not None and preview and review:
        scope = _stem_scope(fallback[1], sha256(source).hexdigest(), sha256(saved).hexdigest(),
                            preview[0], options["routes"], review["reviewSha256"])
    pending = (_PendingRegion(cache, hybrid_cache, scope) if cache is not None
               and (recheck or isinstance(cache, _CastRegionCache)) else None)
    result, audit = render_score_region(source, start=start, end=start+frames, cache=pending or cache, **options)
    if result is None:
        return dict(error="unsupported pronunciation", diagnostics=audit.get("diagnostics", []))
    voices = {}
    for key in ids:
        stem = result["stems"][key]
        packet = encode_voice(stem["audio"], start, frames)
        voices[key] = dict(requestId=stem["requestId"], selection=msg["cast"]["voices"][key],
                           reuse=audit["regionReuse"][key])
        if plan:
            voices[key]["events"] = stem["events"]
        # Match the entire freshly resolved packet, including its absolute
        # origin. A cache hit in the engine alone cannot prove a host hit.
        if key in known and known[key] == sha256(packet).hexdigest():
            voices[key]["stateSha256"] = known[key]
        else:
            patch = (packet_patch(previous[key], packet, key, start, frames,
                                  bases[key], known[key], stem["requestId"], "patchRanges" in msg)
                     if key in bases and key in previous else None)
            if patch is not None:
                voices[key]["statePatch"] = patch
            else:
                voices[key]["state"] = b64encode(packet).decode("ascii")
    reply = dict(sourceSha256=sha256(source).hexdigest(), voices=voices)
    if review:
        reply["castReview"] = review
        if policies is not None:
            reply["languagePolicies"] = policies
    if plan:
        reply["eventPlan"] = dict(format=EVENT_PLAN, rateHz=48000, lyricUnits=audit["lyricUnits"],
                                  moves=audit.get("frameEdits", {}).get("moves", []))
        if "pitchEdit" in audit:
            reply["eventPlan"]["pitchEdit"] = audit["pitchEdit"]
    if recheck:
        _, unknown, files = _partition_cast(source, saved, routes)
        if unknown or files:
            raise MissingRoute(unknown, files)
    if pending is not None and pending.results is not None:
        if isinstance(cache, _CastRegionCache):
            cache.publish(pending.results, msg["cast"]["voices"])
        else:
            cache._commit(pending.results)
    if hybrid_cache is not None:
        # Publish only after the final bank check. A later hybrid request
        # must still reopen and verify the archive and compare every stem.
        if scope is not None and pending is not None and pending.results is not None:
            hybrid_cache.commit(scope, pending.results, msg["cast"]["voices"])
            hybrid_cache.bundle = None
        else:
            hybrid_cache.clear()
    return reply


def configure_routes(options, nasal_links, anchor_pickup_s):
    if anchor_pickup_s:
        for command in options["routes"].values():
            if command[:3] != [sys.executable, "-B", str(OFFLINE/"continuous.py")]:
                raise ValueError("pickup anchor requires the reference engine")
            command.append("--smooth-pickup-s" if anchor_pickup_s=="smooth" else "--anchor-pickup-s")
    if nasal_links:
        for command in options["routes"].values():
            enable_nasals(command, curved=nasal_links == "curve")


def render_profile(nasal_links, pickup):
    """Local synthesis identity, independent of transport features and cast."""
    nasal = "curve" if nasal_links == "curve" else "linked" if nasal_links else "default"
    clock = "smooth" if pickup == "smooth" else "anchored" if pickup else "default"
    return dict(format="offline-render-profile/1", engineId="glottal-formants/1",
                engineSha256=sha256((OFFLINE/"continuous.py").read_bytes()).hexdigest(),
                settingsId=f"pickup-{clock}.nasals-{nasal}/1")


def serve(routes, fallback=None, absent=None, hybrid=False, reuse_hybrid=False, nasal_links=False,
          state_reuse=False, event_plan=False, anchor_pickup_s=False, pin_profile=False, preflight=False):
    profile = render_profile(nasal_links, anchor_pickup_s) if pin_profile else None
    hybrid_cache = HybridCache() if reuse_hybrid else None
    cache = _CastRegionCache()
    bindings = {k: v.binding if isinstance(v, FileBank) else v[1] for k,v in routes.items()}
    def emit(**fields):
        print(json.dumps(dict(protocol=PROTOCOL, **fields), allow_nan=False), flush=True)
    missing = {alias: digest for alias, (_, digest) in (absent or {}).items()} if pin_profile else {}
    # A greeting describes startup availability. Only pinned file registrations
    # can transition to stored playback while this worker stays open.
    recall = {}
    if hybrid and profile and fallback and (event_plan or preflight):
        files = sorted(set(missing) | {k for k, v in routes.items() if isinstance(v, FileBank)})
        recall["hybridPreview"] = dict(format="registered-bank-recall/1",
                                       projectSha256=fallback[1], bankRoutes=files)
    emit(routes=bindings, **recall,
         **({"languagePolicies": "ipa-by-language/1"} if preflight and profile else {}),
         **({"preflight": PREFLIGHT} if preflight else {}), **({"missingBankPins": missing} if missing else {}),
         **({"renderProfile": profile} if profile else {}),
         **({"pitchEdit": "clip-point-cents/1", "pitchBatch": "clip-point-cents/2"} if event_plan and profile else {}),
         **({"eventPlan": EVENT_PLAN} if event_plan else {}), **({"stateReuse": "ostfpcm1-sha256/1", "statePatch": "stem-patch/1", "patchRanges": RANGES} if state_reuse else {}))
    last = 0
    while line := sys.stdin.buffer.readline(LIMIT+1):
        if len(line) > LIMIT or not line.endswith(b"\n"):
            emit(error="invalid message framing")
            return 1
        ticket = None
        try:
            msg = json.loads(line.decode("utf8"), object_pairs_hook=_unique)
            if (not isinstance(msg, dict) or msg.get("protocol") != PROTOCOL
                    or type(msg.get("ticket")) is not int or not last < msg["ticket"] < 2**53):
                raise ValueError("invalid protocol or stale ticket")
            ticket = last = msg["ticket"]
            if profile is not None:
                if msg.pop("renderProfile", None) != profile:
                    raise ValueError("missing or changed render profile")
                if render_profile(nasal_links, anchor_pickup_s) != profile:
                    raise ValueError("engine changed since handshake")
            reply = render_group(msg, routes, cache, fallback, absent, hybrid, hybrid_cache,
                                 nasal_links=nasal_links, state_reuse=state_reuse, event_plan=event_plan,
                                 anchor_pickup_s=anchor_pickup_s, profile=profile, preflight=preflight)
            if profile is not None:
                if render_profile(nasal_links, anchor_pickup_s) != profile:
                    raise ValueError("engine changed during render")
                reply["renderProfile"] = profile
        except (ValueError, TypeError, KeyError, IndexError, AttributeError, OverflowError,
                RecursionError, OSError, subprocess.SubprocessError) as exc:
            reply = dict(error=str(exc)[:450] or "invalid request",
                         diagnostics=getattr(exc, "notation", {}).get("diagnostics", []))
            if isinstance(exc, StoredProjectError):
                if hybrid_cache is not None:
                    hybrid_cache.bundle = None
                reply["diagnostics"] = [dict(code=exc.code)]
            if isinstance(exc, MissingRoute) and not exc.unregistered and exc.missing_banks:
                reply["diagnostics"] = [dict(code="missing-bank", voiceId=v) for v in exc.missing_banks]
            if isinstance(exc, BankDigestMismatch) and exc.route is not None:
                cache.discard_alias(exc.route)
                if hybrid_cache is not None:
                    hybrid_cache.discard_alias(exc.route)
                reply["diagnostics"] = [
                    dict(code="bank-digest-mismatch", voiceId=voice)
                    for voice, row in msg["cast"]["voices"].items()
                    if isinstance(row, dict) and row.get("route") == exc.route]
        emit(ticket=ticket, **reply)
    return 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--bank", action="append", nargs=3, default=[],
                        metavar=("ALIAS","PATH","SHA256"))
    parser.add_argument("--fallback", nargs=2, metavar=("OSTFP", "APPROVED_SHA256"))
    parser.add_argument("--hybrid", action="store_true",
                        help="render available voices and recall missing stems only")
    parser.add_argument("--reuse-hybrid", action="store_true",
                        help="reuse verified local voices across hybrid seeks")
    pickup = parser.add_mutually_exclusive_group()
    pickup.add_argument("--smooth-pickup-s", dest="anchor_pickup_s", action="store_const", const="smooth",
                        help="use the local reference engine's gradual pickup clock")
    pickup.add_argument("--anchor-pickup-s", action="store_true",
                        help="use the local engine's long /s/ pickup clock")
    parser.add_argument("--nasal-curve", action="store_true",
                        help="include nasal links and follow pitch across pre-note m/n")
    parser.add_argument("--nasal-links", action="store_true",
                        help="connect timed IPA m/n to neighboring vowels")
    parser.add_argument("--state-reuse", action="store_true",
                        help="allow host-held OSTFPCM1 references for locally rendered voices")
    parser.add_argument("--event-plan", action="store_true",
                        help="allow local timed phone and score pitch previews")
    parser.add_argument("--pin-profile", action="store_true",
                        help="require the advertised local render profile on every request")
    parser.add_argument("--preflight", action="store_true",
                        help="allow full-score pronunciation checks without PCM synthesis")
    args = parser.parse_args()
    if args.nasal_curve and not args.pin_profile:
        parser.error("--nasal-curve requires --pin-profile")
    if args.anchor_pickup_s and args.fallback and not args.pin_profile:
        parser.error("pickup clocks with fallback require --pin-profile")
    if args.reuse_hybrid and not args.hybrid:
        parser.error("--reuse-hybrid requires --hybrid")
    if args.hybrid and not args.fallback:
        parser.error("--hybrid requires --fallback")
    absent = {} if args.fallback or args.pin_profile else None
    sys.exit(serve(registry(args.bank, absent), args.fallback, absent, args.hybrid,
                   args.reuse_hybrid, "curve" if args.nasal_curve else args.nasal_links, args.state_reuse, args.event_plan, args.anchor_pickup_s, args.pin_profile, args.preflight))
