"""Run beside ostf_synth.dll and OSTFSynth.clap, without Python -O."""
import math
import ctypes as c
from automation import dll, render
import recall


def check(play, program):
    # Compare selective holds with explicit note-off timing. Same-frame order matters.
    setup = [(0, 192, program, 0), (0, 191, 10, 127), (0, 176, 10, 0)]
    on = (0, 144, 60, 100)
    down = (127, 176, 66, 64)
    off = (256, 128, 60, 0)
    up = (4096, 176, 66, 63)
    later = [(127, 144, 60, 95), (127, 159, 67, 90)]
    ends = [(511, 144, 60, 0), (512, 143, 67, 0)]
    def run(events):
        return play(setup + sorted(events, key=lambda e: e[0]))
    regular = run([on, off])
    held = run([on, (4096, 128, 60, 0)])
    assert held != regular
    assert run([on, down, off, up]) == held
    assert run([on, down, (256, 176, 123, 0), up]) == held
    assert run([on, down, off, (300, 176, 120, 0)]) == run([on, (300, 176, 120, 0)])
    assert run([on, down, off, (300, 176, 120, 0)]) != held
    # Only the first voice is latched. Note-offs select the oldest down voice.
    actual = [on, down] + later + [(128, 176, 66, 127), off] + ends + [up]
    # An explicit reference uses the same second note-off timing by holding
    # the first voice with CC66 and omitting the repeated high controller.
    assert run(actual) == run([on, down] + later + [off] + ends + [up])
    assert run(actual) != run([on] + later + [down, off] + ends + [up])
    assert run([on, off, (256, 176, 66, 127), up]) == regular
    assert run([on, (256, 176, 66, 127), off, up]) == held
    assert run([on, down, off, (300, 176, 64, 127),
                (512, 176, 66, 0), (4096, 176, 64, 0)]) == held
    assert run([on, (100, 176, 64, 127), off, (300, 176, 66, 127),
                (4096, 176, 64, 0)]) == held
    assert run([on, down, off, (300, 176, 64, 127),
                (512, 176, 64, 0), up]) == held
    assert run([on, down, off, (300, 191, 66, 0), up]) == held
    other = [(0, 159, 67, 95), (256, 143, 67, 0)]
    assert run(other + [down, up]) == run(other)
    assert run([on, down, off]) != regular
    assert run([on, off]) == regular


def clap_check(api, plugin):
    state = recall.at(api.extension(plugin, b'clap.state'), recall.State)
    defaults = recall.save(state, plugin)
    assert api.activate(plugin, 48000, 1, 128)
    try:
        assert api.start(plugin)
        try:
            def play(events):
                api.reset(plugin)
                return recall.render(api, plugin, events)
            for engine in range(4):
                check(play, engine)
            before = recall.save(state, plugin)
            play([(0, 144, 60, 100), (1, 176, 66, 127), (2, 128, 60, 0)])
            assert recall.save(state, plugin) == before
            assert recall.load(state, plugin, defaults)
            assert not any(recall.render(api, plugin, []))
        finally:
            api.stop(plugin)
    finally:
        api.deactivate(plugin)
    print("CLAP 48 kHz: selective hold and transient state OK")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run without -O")
    table = (c.c_float*1024)(*(math.sin(math.tau*i/1024) for i in range(1024)))
    for rate in (32000, 44100, 48000, 96000):
        s = dll.ostf_synth_create(rate, 32)
        assert s
        try:
            for engine in range(4):
                assert not dll.ostf_synth_patch(s, 0, engine, engine, table if engine == 2 else None)
                check(lambda events: render(s, events, 8192, 128), engine)
        finally:
            dll.ostf_synth_destroy(s)
        print(rate, "Hz: C11 CC66 four engines OK")
    recall.main(clap_check)
