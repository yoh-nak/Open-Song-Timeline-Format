"""Run from the build directory beside OSTFSynth.clap without -O."""
import ctypes as c
import recall
from reroute import prepare, reroute


def render(api, plugin, events):
    assert api.activate(plugin, 48000, 1, 127)
    try:
        assert api.start(plugin)
        try:
            return recall.render(api, plugin, sorted(events, key=lambda e: e[0]))
        finally:
            api.stop(plugin)
    finally:
        api.deactivate(plugin)


def notes(routes):
    # Track order is fixed even if the destination map was serialized in another order.
    events = []
    for i, key in enumerate(sorted(routes)):
        ch = routes[key]
        events.extend([(256+31*i, 144+ch, 48+i, 90+i), (3000+17*i, 128+ch, 48+i, 0)])
    return events


def faults(state, plugin, current, proposed, original):
    # Simulate a failed load, a successful load of the wrong setup, and failed recovery.
    wrong = prepare(original, {"a": 0, "b": 15}, {"a": 15, "b": 0})[1]
    for expected in ("apply", "verify", "rollback"):
        calls = []

        def fake_load(ptr, stream):
            calls.append(1)
            if len(calls) == 2 and expected != "rollback":
                return state.load(ptr, stream)
            buf = c.create_string_buffer(132)
            while recall.at(stream, recall.Stream).transfer(stream, buf, 132):
                pass
            if len(calls) == 1 and expected != "apply":
                return recall.load(state, ptr, wrong)
            return False
        stub = recall.State(state.save, recall.F(recall.B, recall.P, recall.P)(fake_load))
        reason, routes = reroute(stub, plugin, current, proposed)
        assert reason == expected and len(calls) == 2
        assert routes == (None if expected == "rollback" else current)
        if expected == "rollback":
            assert recall.save(state, plugin) == wrong
            assert recall.restore(state, plugin, original) == "ok"
        assert recall.save(state, plugin) == original


def check(api, plugin):
    state = recall.at(api.extension(plugin, b"clap.state"), recall.State)
    current = {f"track-{i:02}": i for i in range(16)}
    proposed = {k: (v+5) % 16 for k, v in reversed(list(current.items()))}
    setup = []
    for ch in range(16):
        setup.append((0, 192+ch, ch % 4, 0))
        for cc, value in [(7, 100+ch), (10, 8*ch), (11, 120-ch), (74, 45+ch), (72, 20+ch)]:
            setup.append((0, 176+ch, cc, value))
    render(api, plugin, setup)
    original = recall.save(state, plugin)
    assert recall.inspect_record(original) == "ok"
    baseline = render(api, plugin, notes(current))
    assert any(baseline)
    assert render(api, plugin, notes(proposed)) != baseline
    reason, partial = prepare(original, {"a": 0, "b": 15}, {"a": 15, "b": 0})
    assert reason == "ok" and partial[38:122] == original[38:122]
    assert partial[32:38] == original[122:128] and partial[122:128] == original[32:38]
    for bad in [dict(current, **{"track-00": v}) for v in (1, -1, 16, False)] + [
            {}, {"other": 0}, dict(list(current.items())[1:])]:
        assert reroute(state, plugin, current, bad) == ("routes", current)
        assert recall.save(state, plugin) == original
    assert reroute(state, plugin, {"a": 0, "b": 1}, {"a": 0, "b": 2})[0] == "routes"
    assert reroute(state, plugin, {"a": 0}, {"b": 0})[0] == "routes"
    assert recall.save(state, plugin) == original
    assert prepare(original[:-1], current, proposed) == ("corrupt", None)
    assert reroute(None, None, current, proposed)[0] == "missing"
    assert reroute(None, plugin, current, proposed)[0] == "unsupported"
    failed = recall.State(recall.F(recall.B, recall.P, recall.P)(lambda *_: False), state.load)
    assert reroute(failed, plugin, current, proposed) == ("save", current)
    faults(state, plugin, current, proposed, original)
    # Leave a bent voice held across note-off immediately before stopping.
    held = render(api, plugin, [(0, 144, 60, 100), (1, 176, 66, 127),
                               (2, 176, 64, 127), (3, 224, 0, 80), (4, 128, 60, 0)])
    assert any(held[30000:32768])
    result, active = reroute(state, plugin, current, proposed)
    assert result == "ok" and active == proposed and active is not proposed
    migrated = recall.save(state, plugin)
    for key, src in current.items():
        dst = active[key]
        assert migrated[32+6*dst:38+6*dst] == original[32+6*src:38+6*src]
    assert render(api, plugin, notes(active)) == baseline
    assert reroute(state, plugin, active, current) == ("ok", current)
    assert recall.save(state, plugin) == original
    assert render(api, plugin, notes(current)) == baseline
    print("16 tracks, 96 values, 8192 stereo frames exact after rotation and inverse")
    print("Unmigrated control differs, subset swap, invalid routes and recovery checks OK")


if __name__ == "__main__":
    recall.main(check)
