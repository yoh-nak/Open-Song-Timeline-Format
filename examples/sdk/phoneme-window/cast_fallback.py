"""Bounded offline-cast/1 delivery. Host keeps the approved archive digest separately."""
import base64
from hashlib import sha256
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from cast_routes import MissingRoute, resolve_cast, _partition_cast
from xsampa_host import render, render_score_region


def _encode(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, allow_nan=False,
                      separators=(",", ":")).encode()


def _hash(data):
    return sha256(data).hexdigest()


def _settings(settings):
    if set(settings) - {"start_frame", "boundaries", "pitch_edit"}:
        raise ValueError("unsupported cast edit")
    return _encode(settings)


def deliver(path, source, saved, registry, *, include_stems=False, **settings):
    """Render a fresh mix with the local cast. Return its project digest for review."""
    edits = _settings(settings)
    if type(include_stems) is not bool:
        raise ValueError("expected include_stems boolean")
    options = resolve_cast(source, saved, registry)
    data = _render_archive(source, saved, options, include_stems, edits, settings)
    with path.open("xb") as out:
        out.write(data)
    return _hash(data)


def _render_archive(source, saved, options, include_stems, edits, settings, *, expected_pitch=None):
    stems = []
    with TemporaryDirectory() as tmp:
        dest = Path(tmp)/"take"
        reports, audit = render(source, dest, **options, **settings)
        if not reports or audit["singerBindings"] != options["singer_bindings"]:
            raise ValueError("unconfirmed cast")
        if expected_pitch is not None and _encode(audit.get("pitchEdit")) != _encode(expected_pitch):
            raise ValueError("pitch receipt mismatch")
        plan = json.loads((dest/"mix.json").read_bytes())
        pcm = plan["pcm"]
        if include_stems:
            voices = options["singer_bindings"]
            if not 1 <= len(voices) <= 16 or plan["divisor"] != len(voices):
                raise ValueError("unsupported cast size")
            tracks = {}
            for i, (stem, report) in enumerate(zip(plan["stems"], reports, strict=True)):
                voice = report["voiceId"]
                frames = stem["frameCount"]
                if (voice in tracks or voice not in voices or stem["voiceId"] != voice
                        or report["singerBinding"] != voices[voice]
                        or stem["requestId"] != report["requestId"] or stem["file"] != f"{i}.wav"
                        or not 0 < frames <= pcm["frameCount"]
                        or report["outputPcm"] != dict(pcm, frameCount=frames)):
                    raise ValueError("inconsistent cast stem")
                job = json.loads((dest/f"{i}.request.json").read_bytes())
                if job["voice"]["id"] != voice or job["requestId"] != stem["requestId"]:
                    raise ValueError("inconsistent stem request")
                tracks[voice] = (frames, (dest/f"{i}.wav").read_bytes(), job)
            if tracks.keys() != voices.keys():
                raise ValueError("incomplete cast stems")
            # Use UTF-8 byte order on both hosts, independent of score or JSON key order.
            index = []
            for i, voice in enumerate(sorted(tracks, key=lambda v: v.encode("utf8"))):
                frames, data, job = tracks[voice]
                stems.append((f"stem.{i}", data))
                index.append(dict(voiceId=voice, frameCount=frames, wavSha256=_hash(data),
                                  requestId=job["requestId"], capabilities=job["capabilities"]))
            pcm = dict(pcm, stems=index)
        wav = (dest/"mix.wav").read_bytes()
    assets = []
    files = {"score.ostf": source}
    for key, data in (("cast", saved), ("edits", edits), ("clock", _encode(pcm)), ("mix", wav), *stems):
        audio = key == "mix" or key.startswith("stem.")
        name = "assets/" + key + (".wav" if audio else ".json")
        files[name] = data
        assets.append(dict(id=key, path=name, purpose="audioSource" if audio else "other",
                           mediaType="audio/wav" if audio else "application/json",
                           sizeBytes=len(data), sha256=_hash(data)))
    manifest = dict(packageFormat="OSTFP", packageVersion="2.0.0", projectId="offline-cast",
                    title="Offline cast mix", documents=[], bindings=[], assets=assets,
                    score=dict(path="score.ostf", format="OSTF", version="6.0.0", sha256=_hash(source)))
    from io import BytesIO
    buf = BytesIO()
    with ZipFile(buf, "w") as archive:
        archive.writestr("mimetype", b"application/vnd.ostf-project+zip")
        archive.writestr("manifest.json", _encode(manifest))
        for name, data in files.items():
            archive.writestr(name, data)
    data = buf.getvalue()
    if len(data) > 4_000_000:
        raise ValueError("cast project too large")
    return data


def _stem_scope(approved, score, cast, edits, routes, review):
    return (approved, score, cast, edits, review,
            tuple(sorted((voice, tuple(command)) for voice, command in routes.items())))


class HybridCache:
    """One set of local stems per serial worker. Never stores fallback audio as live."""
    def __init__(self):
        self.clear()

    def clear(self):
        self.scope = None
        self.entries = None
        self.bundle = None
        self.offline_commands = {}
        self.aliases = None

    def discard_alias(self, alias):
        # The failed request can name a different cast. Evict according to
        # the last committed assignments, including temporarily absent banks.
        # Re-read the approved project on the next hybrid request.
        if self.aliases is None or self.entries is None:
            self.clear()
            return
        self.bundle = None
        for voice, registered in self.aliases.items():
            if registered == alias:
                self.entries._entries.pop(voice, None)
                self.offline_commands.pop(voice, None)

    def read(self, scope):
        if self.scope != scope:
            return {}
        return {voice: item for voice, item in self.entries._read().items()
                if voice not in self.offline_commands}

    def matching(self, scope, jobs):
        # A bank may have returned or disappeared. Across route sets, only
        # exact jobs on unchanged commands in the same reviewed take qualify.
        if self.scope is None or self.scope[:-1] != scope[:-1]:
            return {}
        if scope != self.scope and scope[4] is None:
            return {}
        before = {**self.offline_commands, **dict(self.scope[-1])}
        after = dict(scope[-1])
        prior = self.entries._read()
        return {voice: prior[voice] for job in jobs
                if (voice := job["voice"]["id"]) in after and voice in prior
                and before.get(voice) == after[voice] and prior[voice][0] == job}

    def commit(self, scope, results, voices=None):
        from xsampa_host import RegionCache
        candidate = RegionCache()
        candidate._commit(results)
        # Keep at most one locally rendered stem per voice of this reviewed
        # cast, even while its bank is absent. Never promote archive audio.
        # matching() checks the returning command and job before reuse.
        offline = {}
        if self.scope is not None and scope[4] is not None and self.scope[:-1] == scope[:-1]:
            active = dict(scope[-1])
            previous = {**self.offline_commands, **dict(self.scope[-1])}
            for voice, command in previous.items():
                if voice not in active and voice in self.entries._entries:
                    offline[voice] = command
                    candidate._entries[voice] = self.entries._entries[voice]
        aliases = None if voices is None else {v: row["route"] for v, row in voices.items()}
        if aliases is not None and not candidate._entries.keys() <= aliases.keys():
            raise ValueError("missing hybrid cache registration")
        self.aliases = aliases
        self.offline_commands = offline
        self.scope, self.entries = scope, candidate


def _decode_stored(encoded):
    return base64.b64decode(encoded, validate=True)


def _hybrid(source, options, settings, request, bundle, *, isolated=False, cache=None, reviewed_sha256=None):
    """Rebuild all jobs before sending any render command to a local engine."""
    import negotiate
    from reuse import render as synthesize

    rows = {row["voiceId"]: row for row in bundle["stems"]}
    routes = options["routes"]
    if rows.keys() != options["singer_bindings"].keys():
        raise ValueError("stored cast voice mismatch")
    caps = {v: row["capabilities"] for v, row in rows.items() if v not in routes}
    captured = []

    def collect(jobs, decisions, plan):
        if (plan["pcm"]["startFrame"] != bundle["startFrame"]
                or plan["pcm"]["frameCount"] != bundle["frameCount"]
                or plan["divisor"] != len(rows)):
            raise ValueError("stored cast clock mismatch")
        for job, stem in zip(jobs, plan["stems"], strict=True):
            voice = job["voice"]["id"]
            row = rows[voice]
            if (job["requestId"] != row["requestId"] or stem["voiceId"] != voice
                    or stem["frameCount"] != row["frameCount"]):
                raise ValueError(f"stored cast request mismatch for {voice}")
        captured.append((jobs, plan))

    reports, audit = render(source, None, **options, **settings, inspect_only=True, review=True,
                            _capture=collect, _stored_caps=caps)
    if reports is None:
        raise ValueError(audit["diagnostics"])
    if reviewed_sha256 is not None and audit["reviewSha256"] != reviewed_sha256:
        raise ValueError("stale hybrid render review")
    (jobs, plan), = captured
    # The slice is deliberately excluded. The cached audio is always a whole stem.
    scope = _stem_scope(request["approved"], request["score"], request["cast"], request["edits"],
                        routes, reviewed_sha256)
    previous = cache.matching(scope, jobs) if cache is not None else {}
    results, modes = [], {}
    for job in jobs:
        voice = job["voice"]["id"]
        if voice in routes:
            results.append(synthesize(routes[voice], job, previous.get(voice), negotiate.exchange))
            modes[voice] = "live"
        else:
            audio = rows[voice]["audio"]
            results.append((job, None, audio if isolated and isinstance(audio, bytes)
                            else _decode_stored(audio)))
            modes[voice] = "stored"
    if isolated:
        # Retain full validation without computing an unused whole-song mix.
        negotiate._validated_stems(plan, results)
        live = [item for item in results if item[0]["voice"]["id"] in routes]
        extra = {}
        if settings.get("pitch_plan"):
            from xsampa_host import _region_events
            extra = dict(events=_region_events(reports, jobs, audit, request["start"], request["end"]),
                         lyricUnits=audit["lyricUnits"], moves=audit.get("frameEdits", {}).get("moves", []))
            if "pitchEdit" in audit:
                extra["pitchEdit"] = audit["pitchEdit"]
        return dict(**extra, liveStems={job["voice"]["id"]: audio for job, _, audio in live},
                    reuse={job["voice"]["id"]: report["mode"] for job, report, _ in live},
                    scope=scope, results=live)
    mixed = negotiate._mix_pcm(plan, results)
    left = 2*(request["start"]-bundle["startFrame"])
    size = 2*(request["end"]-request["start"])
    return dict(mode="hybrid", voiceModes=modes, startFrame=request["start"], frameCount=size//2,
                mix=bytes(mixed[left:left+size]))


def bounce(source, saved, registry, start, end, *, project, approved, voice_id=None, hybrid=False, cache=None, **settings):
    """Return the mix or one unscaled voice in absolute 48 kHz frames [start,end)."""
    if voice_id is not None and (not isinstance(voice_id, str) or not voice_id.strip()):
        raise ValueError("invalid cast voice")
    edits = _settings(settings)
    if type(start) is not int or type(end) is not int or not 0 <= start < end:
        raise ValueError("invalid cast region")
    if cache is not None and hybrid:
        raise ValueError("cache requires a single render source")
    if type(hybrid) is not bool or (hybrid and voice_id is not None):
        raise ValueError("hybrid is a mix option")
    options, missing, files = _partition_cast(source, saved, registry)
    if missing or files:
        exc = MissingRoute(missing, files)
        combine = hybrid and bool(options["routes"])
        request = dict(approved=approved, score=_hash(source), cast=_hash(saved),
                       edits=_hash(edits), start=start, end=end, voiceId=voice_id, hybrid=combine)
        reader = Path(__file__).with_name("read_cast.mjs")
        reply = subprocess.run(["node", str(reader), str(project)], input=_encode(request),
                               capture_output=True, timeout=30)
        if combine and reply.returncode == 0:
            bundle = json.loads(reply.stdout)
            if any(not {"requestId", "capabilities"} <= row.keys() for row in bundle["stems"]):
                raise ValueError("stored stems lack render identities")
            result = _hybrid(source, options, settings, request, bundle)
            return dict(result, unregistered=missing, missingBanks=files)
        if reply.returncode or len(reply.stdout) != 2*(end-start):
            raise ValueError("unconfirmed or unavailable stored mix") from exc
        audio = dict(mix=reply.stdout) if voice_id is None else dict(voiceId=voice_id, audio=reply.stdout)
        return dict(mode="stored", reason=str(exc), startFrame=start, frameCount=end-start,
                    unregistered=list(exc.unregistered), missingBanks=list(exc.missing_banks),
                    **audio)
    if voice_id is not None and voice_id not in options["singer_bindings"]:
        raise ValueError("unknown cast voice")
    region, audit = render_score_region(source, start=start, end=end, cache=cache, **options, **settings)
    if region is None:
        raise ValueError(audit["diagnostics"])
    reuse = dict(regionReuse=audit["regionReuse"]) if cache is not None else {}
    if voice_id is not None:
        return dict(mode="live", voiceId=voice_id, startFrame=start, frameCount=end-start,
                    audio=region["stems"][voice_id]["audio"], **reuse)
    return dict(mode="live", startFrame=start, frameCount=end-start, mix=region["mix"], **reuse)
