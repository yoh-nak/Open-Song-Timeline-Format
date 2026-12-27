# SPDX-License-Identifier: MIT
"""Save and reopen example host-owned audition routes using the OSTFP extension SDK."""

from collections.abc import Mapping
from pathlib import Path
import json
import re

from ostf_sdk import (
    ByteSequence, OstfpLimits, SdkError, add_candidate_production_host_extension,
    inspect_ostfp_production_host_extension, replace_candidate_production_host_extension,
)


NAMESPACE = "org.example.lane-audition"
VERSION = "1"
ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,79}", re.ASCII)
LIMITS = OstfpLimits(4_000_000, 64, 4_000_000)


def check_id(value):
    if not isinstance(value, str) or not ID.fullmatch(value):
        raise ValueError("Expected a stable logical ID.")
    return value


def check_routes(payload):
    if not isinstance(payload, dict) or payload.keys() != {"routes"}:
        raise ValueError("Expected the v1 routes object.")
    rows = payload["routes"]
    if not isinstance(rows, list) or len(rows) > 64:
        raise ValueError("Expected at most 64 lanes.")
    routes = {}
    for row in rows:
        if not isinstance(row, dict) or row.keys() != {"laneId", "instrument", "effects"}:
            raise ValueError("Expected a lane ID, instrument and ordered effects.")
        lane = check_id(row["laneId"])
        instrument = check_id(row["instrument"])
        effects = row["effects"]
        if not isinstance(effects, list) or len(effects) > 16:
            raise ValueError("Expected at most 16 effect slots.")
        chain = (instrument, *(check_id(effect) for effect in effects))
        if lane in routes:
            raise ValueError("Duplicate lane ID.")
        routes[lane] = chain
    return routes


def prepare_routes(payload, lanes, inventory: Mapping[str, str]):
    """Resolve logical IDs against a host registry without opening a device."""
    result = {}
    for lane, chain in check_routes(payload).items():
        if lane not in lanes:
            result[lane] = {"status": "unknown-lane"}
            continue
        roles = ("instrument", *("effect" for _ in chain[1:]))
        problems = tuple((index, slot, "missing" if slot not in inventory else "role-mismatch")
                         for index, (slot, role) in enumerate(zip(chain, roles))
                         if inventory.get(slot) != role)
        result[lane] = {"status": "blocked", "problems": problems} if problems else {
            "status": "resolved", "chain": chain,
        }
    return result


def save_routes(reviewed, current, payload, limits=LIMITS):
    check_routes(payload)
    base = ByteSequence.capture(reviewed, limits.max_archive_bytes).identify()
    old = inspect_ostfp_production_host_extension(reviewed, limits, NAMESPACE, VERSION, candidate=True)
    write = replace_candidate_production_host_extension if old else add_candidate_production_host_extension
    wire = json.dumps(payload, separators=(",", ":")).encode("utf-8")
    return write(current, base, limits, NAMESPACE, VERSION, wire).copy_bytes()


def verify():
    source = Path(__file__).with_name("portable-gain-production-only.ostfp").read_bytes()
    from ostf_sdk import inspect_native_ostfp_candidate

    def open_project(raw):
        return inspect_native_ostfp_candidate(raw, LIMITS)

    def recall(raw):
        result = inspect_ostfp_production_host_extension(raw, LIMITS, NAMESPACE, VERSION, candidate=True)
        assert result.original.copy_bytes() == raw
        return result.data

    payload = {"routes": [
        {"laneId": "harmony.chords", "instrument": "chord.keys", "effects": ["filter", "delay"]},
        {"laneId": "harmony.scales", "instrument": "scale.keys", "effects": ["gain"]},
    ]}
    lanes = {"harmony.chords", "harmony.scales"}
    inventory = {"chord.keys": "instrument", "scale.keys": "instrument",
                 "filter": "effect", "delay": "effect", "gain": "effect"}
    first = save_routes(source, source, payload)
    assert recall(first) == payload
    plan = prepare_routes(recall(first), lanes, inventory)
    assert plan["harmony.chords"]["chain"] == ("chord.keys", "filter", "delay")
    assert plan["harmony.scales"]["chain"] == ("scale.keys", "gain")

    for missing in ("delay", "chord.keys"):
        incomplete = {key: kind for key, kind in inventory.items() if key != missing}
        blocked = prepare_routes(recall(first), lanes, incomplete)
        assert blocked["harmony.chords"]["status"] == "blocked"
        assert blocked["harmony.scales"] == plan["harmony.scales"]
        assert prepare_routes(recall(first), lanes, inventory) == plan
    assert prepare_routes(recall(first), {"harmony.scales"}, inventory)["harmony.chords"] == {
        "status": "unknown-lane"}
    assert prepare_routes(recall(first), lanes, {**inventory, "filter": "instrument"})["harmony.chords"] == {
        "status": "blocked", "problems": ((1, "filter", "role-mismatch"),)}

    payload["routes"][0]["effects"].reverse()
    second = save_routes(first, first, payload)
    assert prepare_routes(recall(second), lanes, inventory)["harmony.chords"]["chain"] == (
        "chord.keys", "delay", "filter")
    assert prepare_routes(recall(first), lanes, inventory) == plan
    assert inspect_ostfp_production_host_extension(second, LIMITS, NAMESPACE, "2", candidate=True) is None

    original = open_project(source)
    for raw in (first, second):
        reopened = open_project(raw)
        assert reopened.score.original.copy_bytes() == original.score.original.copy_bytes()
        assert reopened.member_paths == original.member_paths
        for path in reopened.member_paths:
            if path not in {"manifest.json", "production.json"}:
                assert reopened.read_member(path).copy_bytes() == original.read_member(path).copy_bytes()
        manifest = json.loads(reopened.read_member("manifest.json").copy_bytes())
        entry, = (entry for entry in manifest["documents"] if entry["path"] == "production.json")
        assert entry["sha256"] == reopened.read_member(entry["path"]).identify().sha256

    try:
        save_routes(first, second, payload)
    except SdkError as error:
        assert error.diagnostic.code == "SDK.STALE_ARTIFACT"
    else:
        raise AssertionError("A stale write was accepted.")
    for bad in ({"routes": [payload["routes"][0]] * 2},
                {"routes": [{**payload["routes"][0], "instrument": "C:/plug-ins/keys.dll"}]}):
        try:
            save_routes(second, second, bad)
        except ValueError:
            pass
        else:
            raise AssertionError("An invalid route was accepted.")
    print("PASS two lane routes, FX order, missing and wrong-role devices, exact Score/assets, stale write.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions are required.")
    verify()
