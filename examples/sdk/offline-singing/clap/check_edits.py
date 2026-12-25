"""Keep two CLAP instances open across five immutable singing snapshots."""
from contextlib import ExitStack
from hashlib import sha256
import json
from pathlib import Path
import struct
import subprocess
import sys
from unittest.mock import patch

from check import BANK, PIN, FileBank, bank_route, cast, fixture, prepare_request
from cast_routes import resolve_cast
from xsampa_host import RegionCache, render_score_region
import negotiate


def snapshots():
    source, _ = fixture()
    score = json.loads(source)
    lead, lower = [t["clips"][0] for t in score["tracks"]]
    singer = cast("extended")
    alto = bank_route(BANK, PIN)[1]
    full = singer["singer_bindings"]["voice.lower"]
    routes = {"alto": FileBank(BANK, alto), "full": (singer["default"], full)}
    voices = {"voice.lead": dict(route="alto", binding=alto),
              "voice.lower": dict(route="full", binding=full)}
    versions = {}
    for revision in range(1, 6):
        if revision == 2:
            lead["notes"][-1]["pitch"] += 2
        if revision == 3:
            lower["vocalPerformances"][0]["phonemeEvents"][-1]["symbol"] = "a"
        if revision == 4:
            score["lyrics"]["units"][-1]["text"] = "Est"
        raw = json.dumps(score, ensure_ascii=False).encode()
        saved = json.dumps(dict(format="offline-cast/1", sourceSha256=sha256(raw).hexdigest(),
                                voices=voices)).encode()
        versions[revision] = raw, saved, dict(start_frame=12000, project=None, approved=None)
    return versions, routes


def read_request(host):
    ticket, snapshot, start, frames, voice, route = host.stdout.readline().split()
    return dict(ticket=int(ticket), snapshot=int(snapshot), start=int(start),
                frames=int(frames), voice=voice, route=route)


def check(root):
    versions, registry = snapshots()
    cache = RegionCache()
    keys = ("voice.lead", "voice.lower")
    last = {}
    evidence = []
    with ExitStack() as stack:
        hosts = {}
        for key in keys:
            path = root/(key+".edit.state")
            cmd = [str(root/"host.exe"), str(root/"voice.clap"), str(path),
                   str(root/(key+".edit.f32")), key, "edits"]
            host = stack.enter_context(subprocess.Popen(cmd, stdin=subprocess.PIPE,
                                                        stdout=subprocess.PIPE, text=True))
            stack.callback(lambda p=host: p.kill() if p.poll() is None else None)
            hosts[key] = host, path
        for rev, (source, saved, _) in versions.items():
            calls = []
            modes = []
            current = {}
            for key, (host, path) in hosts.items():
                request = read_request(host)
                assert request["snapshot"] == rev and request["voice"] == key
                if rev == 3 and key == keys[0]:
                    # A stale cast cannot replace the prior accepted cache.
                    wrong = dict(versions)
                    wrong[rev] = (source, versions[2][1], versions[rev][2])
                    with patch("negotiate.exchange", side_effect=AssertionError("stale cast")):
                        try:
                            prepare_request(request, wrong, registry, cache=cache)
                        except ValueError as exc:
                            assert "stale cast" in str(exc)
                        else:
                            raise AssertionError("stale assignment accepted")
                with patch("negotiate.exchange", wraps=negotiate.exchange) as trace:
                    ticket, state, info = prepare_request(request, versions, registry, cache=cache)
                calls.extend(c.args[1]["voice"]["id"] for c in trace.call_args_list
                             if c.args[1]["operation"] == "render")
                modes.append([info["regionReuse"][v]["mode"] for v in keys])
                current[key] = state[24:]
                path.write_bytes(state)
                host.stdin.write(str(ticket)+"\n")
                host.stdin.flush()
            print(rev, calls, modes, flush=True)
            assert modes[0] == {1:["full","full"], 2:["partial","reused"],
                                3:["reused","partial"], 4:["partial","partial"],
                                5:["reused","reused"]}[rev]
            assert modes[1] == ["reused","reused"]
            assert calls == [v for v,mode in zip(keys,modes[0]) if mode != "reused"]
            opts = resolve_cast(source, saved, registry)
            fresh, _ = render_score_region(source, start=12000, end=252480, start_frame=12000, **opts)
            for key in keys:
                assert current[key] == fresh["stems"][key]["audio"]
            if rev > 1:
                changed = [v for v in keys if last[v] != current[v]]
                assert changed == {2:[keys[0]], 3:[keys[1]], 4:[], 5:[]}[rev]
            evidence.append(dict(snapshot=rev, renders=calls, modes=modes))
            last = current
        for key, (host, _) in hosts.items():
            host.communicate(timeout=30)
            assert host.returncode == 0
            data = (root/(key+".edit.f32")).read_bytes()
            samples = struct.unpack_from("<240480f", data, 12000*4)
            assert all(x == y/32768 for x,(y,) in zip(samples,struct.iter_unpack("<h",last[key]),strict=True))
    (root/"edits.json").write_text(json.dumps(evidence,indent=2),encoding="utf8")
    print("PASS two persistent instances, five snapshots, fresh PCM and reopened output")


if __name__ == "__main__":
    check(Path(sys.argv[1]).resolve())
