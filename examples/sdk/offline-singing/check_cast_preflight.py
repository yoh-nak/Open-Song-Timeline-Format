"""Count actual engine operations, then run the separate Node host."""
import base64
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import cast_worker as worker
import negotiate
from xsampa_host import TABLE


def check_stem_scope():
    from cast_fallback import HybridCache, _stem_scope
    from reuse import receipt

    cache = HybridCache()
    lead = {"voice": {"id": "lead"}, "requestId": "original"}
    lower = {"voice": {"id": "lower"}, "requestId": "second"}
    scope = _stem_scope("archive", "score", "cast", "edits", {"lead": ["engine"]}, "review")
    both = _stem_scope(*scope[:4], {"lead": ["engine"], "lower": ["bank"]}, "review")
    def result(job):
        return job, {"renderSha256": receipt(job, b"pcm")}, b"pcm"

    cache.commit(scope, [result(lead)])
    assert set(cache.matching(both, [lead, lower])) == {"lead"}
    for index in range(5):
        changed = list(both)
        changed[index] = "other"
        assert cache.matching(tuple(changed), [lead]) == {}
    assert cache.matching(_stem_scope(*scope[:4], {"lead": ["other"]}, "review"), [lead]) == {}
    assert cache.matching(both, [dict(lead, requestId="changed")]) == {}
    cache.commit(both, [result(lead), result(lower)])
    cache.commit(scope, [result(lead)])
    cache.commit(scope, [result(lead)])
    assert set(cache.read(scope)) == {"lead"}
    assert set(cache.matching(scope, [lead, lower])) == {"lead"}
    assert set(cache.matching(both, [lead, lower])) == {"lead", "lower"}
    other = _stem_scope(*scope[:4], {"lead": ["engine"], "lower": ["other"]}, "review")
    assert set(cache.matching(other, [lead, lower])) == {"lead"}
    assert not cache.matching(both, [dict(lower, requestId="changed")])
    cache.commit(("other", *scope[1:]), [result(lead)])
    cache.commit(scope, [result(lead)])
    assert not cache.matching(both, [lower])
    cache.commit(both, [result(lead), result(lower)])
    cache.commit(scope, [result(lead)])
    cache.clear()
    assert not cache.matching(both, [lower])
    cache.commit((*scope[:4], None, scope[-1]), [result(lead)])
    assert cache.matching((*both[:4], None, both[-1]), [lead]) == {}
    # Evict every voice of a shared registration, even when one was
    # offline and the host has since changed its proposed assignment.
    middle = {"voice": {"id": "middle"}, "requestId": "third"}
    trio = _stem_scope(*scope[:4], {"lead": ["engine"], "lower": ["bank"],
                                   "middle": ["bank"]}, "review")
    aliases = {"lead": {"route": "main"}, "lower": {"route": "shared"},
               "middle": {"route": "shared"}}
    jobs = [lead, lower, middle]
    cache.commit(trio, list(map(result, jobs)), aliases)
    cache.commit(both, [result(lead), result(lower)], aliases)
    cache.bundle = object()
    aliases["middle"]["route"] = "main"
    aliases["lead"]["route"] = "shared"
    cache.discard_alias("shared")
    assert cache.bundle is None
    assert set(cache.matching(trio, jobs)) == {"lead"}
    cache.commit(both, [result(lead), result(lower)])
    cache.discard_alias("shared")
    assert not cache.matching(both, jobs)
    print("PASS committed aliases, shared active and absent eviction, unknown provenance cleared", flush=True)
    print("PASS cross-mode scope, command, job and unreviewed exclusions", flush=True)


def check_project_errors(root):
    from io import BytesIO

    class ShortReads(BytesIO):
        def readinto(self, target):
            assert 0 < len(target) <= 65536
            return super().readinto(target[:8191])

    for size in (0, 1, 65535, 65536, 65537, 4_000_000):
        data = bytes(range(256)) * (size // 256) + bytes(range(size % 256))
        assert worker._project_digest(ShortReads(data)) == sha256(data).hexdigest()
    over = ShortReads(bytes(4_100_000))
    try:
        worker._project_digest(over)
    except worker.StoredProjectError as exc:
        assert exc.code == "stored-project-too-large"
        assert over.tell() == 4_000_001
    else:
        raise AssertionError("accepted oversized stream")
    print("PASS short reads, 64 KiB boundaries, exact cap and one-byte overrun", flush=True)

    project = root / "test.ostfp"
    request = dict(approved="0"*64, score="score", cast="cast", edits="edits", start=0, end=1)
    cache = worker.HybridCache()

    def refused(code):
        try:
            worker.read_bundle(project, request, cache)
        except worker.StoredProjectError as exc:
            assert exc.code == code and str(project) not in str(exc), exc
        else:
            raise AssertionError("accepted invalid stored project")

    # Cold reader failure and a cached read must agree about lost bytes.
    for warm in (False, True):
        if warm:
            cache.bundle = (tuple(request[k] for k in ("approved", "score", "cast", "edits")),
                            b"unused", b"unused")
        refused("stored-project-missing")
        with patch.object(Path, "open", side_effect=PermissionError("private path")):
            refused("stored-project-unavailable")
        project.write_bytes(b"x" * 4_000_001)
        refused("stored-project-too-large")
        project.write_bytes(b"wrong")
        refused("stored-project-digest-mismatch")
        project.rename(root / ("warm.bin" if warm else "cold.bin"))
    cache.clear()
    request["approved"] = sha256(b"invalid zip").hexdigest()
    project.write_bytes(b"invalid zip")
    refused("stored-project-rejected")
    print("PASS stored project diagnostics on cold and cached paths", flush=True)


def check(root):
    check_stem_scope()
    check_project_errors(root)
    bank = json.loads((HERE/"alto.formants.json").read_bytes())
    del bank["vowelsHz"]["ɑ"]
    bank["voicebank"]["id"] = "test.limited"
    path = root/"limited.json"
    path.write_bytes(json.dumps(bank).encode())
    pin = sha256(path.read_bytes()).hexdigest()
    routes = worker.registry([("limited", path, pin)])
    score = (HERE/"mixed.ostf").read_bytes()
    with patch.object(negotiate, "exchange", wraps=negotiate.exchange) as engine:
        for i, route in enumerate(("extended", "limited"), 1):
            binding = routes[route][1] if route == "extended" else routes[route].binding
            cast = dict(format="offline-cast/1", sourceSha256=sha256(score).hexdigest(),
                        voices={"voice.lead": dict(route=route, binding=binding),
                                "voice.lower": dict(route="extended", binding=routes["extended"][1])})
            job = dict(protocol=worker.PROTOCOL, ticket=i, preflight=worker.PREFLIGHT,
                       score=base64.b64encode(score).decode(), cast=cast)
            profile = worker.render_profile(False, False)
            reply = worker.render_group(job, routes, None, preflight=True, profile=profile)
            if i == 1:
                selected = dict(job, castReview=reply["castReview"], start=103501, frames=5000)
                del selected["preflight"]
            else:
                assert "castReview" not in reply
            assert reply["supported"] == (i == 1) and "voices" not in reply
        ops = [call.args[1]["operation"] for call in engine.call_args_list]
        assert ops == ["capabilities"]*3, ops
        print("PASS 3 capability calls, 0 render calls", flush=True)
    cache = worker.RegionCache()
    expected = worker.render_group(selected, routes, cache, preflight=True, profile=profile)
    assert "eventPlan" not in expected and expected["castReview"] == selected["castReview"]
    changed_source = dict(selected, score=base64.b64encode(score+b" ").decode(),
                          cast=dict(selected["cast"], sourceSha256=sha256(score+b" ").hexdigest()))
    with patch.object(negotiate, "exchange", side_effect=AssertionError("unexpected engine call")):
        for request, current in [(changed_source, profile), (selected, worker.render_profile(True, False))]:
            try:
                worker.render_group(request, routes, cache, preflight=True, profile=current)
            except ValueError as exc:
                assert "stale cast review" in str(exc), exc
            else:
                raise AssertionError("accepted changed score or nasal profile")
    print("PASS changed score and nasal profile refused before negotiation", flush=True)
    exchange = negotiate.exchange
    operations = []

    def changed(command, request):
        operations.append(request["operation"])
        assert request["operation"] == "capabilities"
        return dict(exchange(command, request), engineId="changed-engine/1")

    with patch.object(negotiate, "exchange", changed), patch.object(
            cache, "_read", side_effect=AssertionError("used stale cache")):
        try:
            worker.render_group(selected, routes, cache, preflight=True, profile=profile)
        except ValueError as exc:
            assert "stale render review" in str(exc), exc
        else:
            raise AssertionError("accepted changed negotiation")
    assert operations == ["capabilities"]
    print("PASS no event output, changed capabilities refused before cache and render", flush=True)
    subprocess.run(["node", str(HERE/"check_cast_preflight.mjs"), sys.executable,
                    str(path), pin, json.dumps(TABLE)], check=True, timeout=420)


if __name__ == "__main__":
    with TemporaryDirectory() as tmp:
        check(Path(tmp))
