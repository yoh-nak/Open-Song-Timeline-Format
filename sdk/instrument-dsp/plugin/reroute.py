"""Control-thread example for OSTF Synth CLAP setup 1. Keep processing stopped."""
import recall


def valid(routes):
    return (isinstance(routes, dict) and 0 < len(routes) <= 16
            and all(isinstance(k, str) and k.strip() and type(c) is int and 0 <= c < 16
                    for k, c in routes.items())
            and len(set(routes.values())) == len(routes))


def prepare(data, current, proposed):
    """Return a new revision-1 record. Never patch unknown plug-in state."""
    reason = recall.inspect_record(data)
    if reason != "ok":
        return reason, None
    if (not valid(current) or not valid(proposed) or current.keys() != proposed.keys()
            or set(current.values()) != set(proposed.values())):
        return "routes", None
    body = bytearray(data[:-4])
    for track, channel in current.items():
        src = 32 + 6 * channel
        dst = 32 + 6 * proposed[track]
        body[dst:dst+6] = data[src:src+6]
    return "ok", recall.seal(body)


def reroute(state, plugin, current, proposed):
    """Call after stop and deactivate. Commit the returned map only on success."""
    if not plugin:
        return "missing", current
    if not state:
        return "unsupported", current
    original = recall.save(state, plugin)
    if original is None:
        return "save", current
    reason, candidate = prepare(original, current, proposed)
    if reason != "ok":
        return reason, current
    result = recall.restore(state, plugin, candidate)
    if result == "ok":
        return "ok", proposed.copy()
    if recall.restore(state, plugin, original) != "ok":
        return "rollback", None
    return result, current


if __name__ == "__main__":
    from pathlib import Path

    original = Path("setup.bin").read_bytes()
    current = {f"track-{i:02}": i for i in range(16)}
    proposed = {key: (channel + 5) % 16 for key, channel in current.items()}
    result, candidate = prepare(original, current, proposed)
    if result != "ok":
        raise SystemExit(result)
    Path("rotated.bin").write_bytes(candidate)
