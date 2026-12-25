"""Bake a test-only approved ensemble, then run the separate receiving host."""
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cast_worker import OFFLINE, registry
from cast_fallback import deliver

PIN = "9275b52f22885dc53b7fe26a5848003f8ccfdb1a2401e81a26036a2ebd646ad1"


def check_hybrid(source, cast, saved, routes, project, approved):
    from base64 import b64encode, b64decode
    from unittest.mock import patch
    from zipfile import ZipFile
    import negotiate
    from cast_worker import PROTOCOL, render_group
    from xsampa_host import RegionCache

    def encoded(data):
        return b64encode(data).decode("ascii")

    msg = dict(protocol=PROTOCOL, ticket=1, score=encoded(source), cast=cast,
               castBytes=encoded(saved), start=35000, frames=9600)
    keys = sorted(cast["voices"])
    with ZipFile(project) as archive:
        expected = {key: archive.read(f"assets/stem.{i}.wav")[44+28000:44+47200]
                    for i, key in enumerate(keys)}
    for alias, active in [("extended", keys[0]), ("alto", keys[1]), (None, None)]:
        available = {alias: routes[alias]} if alias else {}
        with patch("negotiate.exchange", wraps=negotiate.exchange) as calls:
            reply = render_group(msg, available, RegionCache(), (str(project), approved), hybrid=True)
        rendered = [call.args[1]["voice"]["id"] for call in calls.call_args_list
                    if call.args[1]["operation"] == "render"]
        assert rendered == ([active] if active else [])
        for key in keys:
            stem = reply["voices"][key]
            assert stem["reuse"]["mode"] == ("full" if key == active else "stored")
            assert b64decode(stem["state"], validate=True)[24:] == expected[key]
    print("PASS both live directions and no engines, isolated PCM and render counts", flush=True)


    from cast_fallback import HybridCache
    cache = HybridCache()
    fallback = (str(project), approved)

    def seek(available, start, expected_calls, modes):
        with patch("negotiate.exchange", wraps=negotiate.exchange) as calls:
            reply = render_group(dict(msg, start=start), available, RegionCache(), fallback,
                                 hybrid=True, hybrid_cache=cache)
        operations = [call.args[1]["operation"] for call in calls.call_args_list]
        assert operations.count("render") == expected_calls, operations
        assert operations.count("capabilities") == len(available), operations
        assert [reply["voices"][key]["reuse"]["mode"] for key in keys] == modes
        with ZipFile(project) as archive:
            offset = 44 + 2*(start-21000)
            for i, key in enumerate(keys):
                raw = archive.read(f"assets/stem.{i}.wav")
                packet = b64decode(reply["voices"][key]["state"], validate=True)
                assert packet[24:] == raw[offset:offset+19200]

    lead = {"extended":routes["extended"]}
    lower = {"alto":routes["alto"]}
    seek(lead, 35000, 1, ["full", "stored"])
    seek(lead, 65000, 0, ["reused", "stored"])
    # Prove that an unchanged file name and byte count cannot bypass approval.
    original = project.read_bytes()
    def reject_hit(request, reason):
        with patch("subprocess.run", side_effect=AssertionError("unexpected child process")):
            try:
                render_group(request, lead, RegionCache(), fallback, hybrid=True, hybrid_cache=cache)
            except ValueError as exc:
                assert reason in str(exc), exc
            else:
                raise AssertionError("unsafe bundle reuse")
    try:
        project.write_bytes(original[:-1] + bytes([original[-1] ^ 1]))
        reject_hit(msg, "unconfirmed")
    finally:
        project.write_bytes(original)
    verified = cache.bundle
    identity, metadata, digest, tracks = verified
    changed = tracks[0][:-1] + bytes([tracks[0][-1] ^ 1])
    for raw, audio in ((metadata+b" ", tracks), (metadata, (changed, *tracks[1:])),
                       (metadata, tracks[::-1]), (metadata, tracks[:-1])):
        cache.bundle = (identity, raw, digest, audio)
        reject_hit(msg, "stale verified bundle")
    cache.bundle = verified
    reject_hit(dict(msg,start=20999), "unconfirmed")
    reject_hit(dict(msg,start=242881), "unconfirmed")
    print("PASS same-size archive change, corrupt cached bundle, both range boundaries", flush=True)
    # Same file path and warm live cache, but the external approval must still match.
    with patch("negotiate.exchange", side_effect=AssertionError("unverified project")):
        try:
            render_group(msg, lead, RegionCache(), (str(project),"0"*64),
                         hybrid=True, hybrid_cache=cache)
        except ValueError as exc:
            assert "unconfirmed" in str(exc)
        else:
            raise AssertionError("reused without approval")
    seek(lead, 21000, 0, ["reused", "stored"])
    seek(lower, 35000, 1, ["stored", "full"])
    seek(lower, 65000, 0, ["stored", "reused"])
    seek({}, 35000, 0, ["stored", "stored"])
    seek(lower, 35000, 1, ["stored", "full"])
    item, _ = cache.entries._entries[keys[1]]
    cache.entries._entries[keys[1]] = item, "0"*64
    try:
        render_group(msg, lower, RegionCache(), fallback, hybrid=True, hybrid_cache=cache)
    except ValueError as exc:
        assert "stale region cache" in str(exc)
    else:
        raise AssertionError("corrupt receipt accepted")
    print("PASS hybrid seeks 1/0/0/1/0/0/1, approval and cached receipt rejection", flush=True)


def check(root):
    bank = root/"host.formants.json"
    bank.write_bytes((OFFLINE/"alto.formants.json").read_bytes())
    routes = registry([("alto", bank, PIN)])
    source = (OFFLINE/"mixed.ostf").read_bytes()
    cast = dict(format="offline-cast/1", sourceSha256=sha256(source).hexdigest(),
                voices={"voice.lead": dict(route="extended", binding=routes["extended"][1]),
                        "voice.lower": dict(route="alto", binding=routes["alto"].binding)})
    saved = json.dumps(cast, indent=2, sort_keys=True).encode()
    (root/"cast.json").write_bytes(saved)
    profiled = sys.argv[1:2] == ["--profiled-state"]
    if profiled and len(sys.argv) > 3:
        raise ValueError("expected --profiled-state [CLAP_DIRECTORY]")
    flags = ["--smooth-pickup-s", "--nasal-links"] if profiled else []
    if profiled:
        approved = subprocess.check_output([sys.executable, "-I", "-B", str(OFFLINE/"bake_cast.py"),
            str(OFFLINE/"mixed.ostf"), str(root/"cast.json"), str(root/"group.ostfp"),
            "--bank", "alto", str(bank), PIN, *flags], text=True).strip()
    else:
        approved = deliver(root/"group.ostfp", source, saved, routes, include_stems=True)
    if profiled:
        # Simulate drift outside the requested interval, before publishing a cache entry.
        from base64 import b64encode
        from unittest.mock import patch
        from cast_worker import PROTOCOL, render_group, render_profile
        from cast_fallback import HybridCache, _hybrid
        from xsampa_host import RegionCache

        def drift(*args, **kwargs):
            result = _hybrid(*args, **kwargs)
            audio = result["liveStems"]["voice.lead"]
            result["liveStems"]["voice.lead"] = bytes([audio[0] ^ 1]) + audio[1:]
            return result

        cache = HybridCache()
        msg = dict(protocol=PROTOCOL, ticket=1, score=b64encode(source).decode(), cast=cast,
                   castBytes=b64encode(saved).decode(), start=103501, frames=5001)
        with patch("cast_worker._hybrid", drift):
            try:
                render_group(msg, {"extended": routes["extended"]}, RegionCache(),
                             (root/"group.ostfp", approved), {"alto": (root/"missing", PIN)},
                             hybrid=True, hybrid_cache=cache, nasal_links=True,
                             anchor_pickup_s="smooth", profile=render_profile(True, "smooth"))
            except ValueError as exc:
                assert "differs from approved PCM" in str(exc), exc
                assert cache.bundle is None
            else:
                raise AssertionError("accepted changed PCM outside the seek")
        print("PASS off-window PCM drift rejected before cache commit", flush=True)
    state_only = profiled or sys.argv[1:] == ["--stored-state"]
    if not state_only:
        check_hybrid(source, cast, saved, routes, root/"group.ostfp", approved)
    mix = deliver(root/"mix.ostfp", source, saved, routes)
    if profiled and len(sys.argv) == 3:
        flags.extend(["--clap-dir", str(Path(sys.argv[2]).resolve())])
    if state_only:
        subprocess.run(["node", str(OFFLINE/"check_stored_state.mjs"), sys.executable,
                        str(root), approved, mix, PIN, *flags], check=True, timeout=300)
        return
    subprocess.run(["node", str(OFFLINE/"check_cast_recall.mjs"), sys.executable,
                    str(root), approved, mix, PIN, *[str(Path(x).resolve()) for x in sys.argv[1:]]],
                   check=True, timeout=240)


if __name__ == "__main__":
    with TemporaryDirectory() as tmp:
        check(Path(tmp))
