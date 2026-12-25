"""Check nasal transition energy directly on the engine's 512-point tables."""
import math
from unittest.mock import patch
from ostf_sdk import _singing as engine


class TablesReady(Exception):
    pass


def capture(singer, vowel, nasal, pitch, delta, level):
    events = [dict(track="t", start=0, end=2400, phones=[vowel], pitch=pitch),
              dict(track="t", start=2400, end=4800, phones=[nasal, "a"], pitch=pitch+delta,
                   joinPrevious=True, nasalLink=True, joinHalfFrames=576)]
    plan = dict(events=events, frames=4800, previewVowelLevel={"t": level})
    with patch.object(engine, "_vibrato_spans", side_effect=TablesReady), \
            patch.object(engine, "_join_balance", wraps=engine._join_balance) as trace:
        try:
            engine._render_frames(plan, {"t": singer}, 2300, 100)
        except TablesReady:
            pass
        if not level:
            trace.assert_not_called()
            return
        trace.assert_called_once()
        return trace.call_args.args


def check():
    capture("warm", "i", "n", 65, -1, 0)
    for nasal in ("m", "n"):
        before, after = [], []
        for singer in ("warm", "bright"):
            for vowel in ("ɯ", "i", "a"):
                for delta in (0, -1, 2, 7):
                    bands, targets, amount = capture(singer, vowel, nasal, 65, delta, 1)
                    bounds = engine._join_balance(bands, targets, amount)
                    # Parseval gives an independent norm from the unmixed harmonics.
                    for step, table in enumerate(bands):
                        ratio = step/len(bounds)
                        hz = 440*2**((65+delta*ratio-69)/12)
                        def norm(phone):
                            weights = engine._spectrum(phone, hz, singer)
                            return math.sqrt(len(table)*sum(w*w for w in weights)/2)
                        closed = norm((nasal, "a", 0.))*engine._SONORANTS[nasal][2]
                        if step == len(bounds):
                            assert math.isclose(engine._cycle_norm(table), closed)
                        elif step:
                            # Recover the actual scaled source from its first harmonic.
                            first = 2*sum(y*math.sin(math.tau*i/len(table))
                                          for i,y in enumerate(table))/len(table)
                            end = engine._spectrum((nasal,"a",0.),hz,singer)[0]*engine._SONORANTS[nasal][2]
                            scale = (first-ratio*end)/engine._spectrum(vowel,hz,singer)[0]
                            assert math.isclose(targets[step], scale*norm(vowel)+ratio*closed)
                    for j, segment in enumerate(bounds):
                        for t in (0., .25, .5, .75, 1.):
                            mixed = [(1-t)*x+t*y for x,y in zip(bands[j],bands[j+1])]
                            actual = engine._cycle_norm(mixed)
                            desired = (1-t)*segment[3]+t*segment[4]
                            gain = engine._join_gain(segment,t)
                            assert 1-1e-12 <= gain <= 10**.1 + 1e-12
                            assert max(map(abs,mixed))*gain <= 1+1e-12
                            if j+t in (0,len(bounds)):
                                assert abs(gain-1) < 1e-12
                            before.append(20*math.log10(actual/desired))
                            after.append(20*math.log10(actual*gain/desired))
                            assert abs(after[-1]) <= abs(before[-1])+1e-10
        assert min(after) > min(before) + .1
        print(nasal, len(before), "worst dB", round(min(before),4), round(min(after),4))


if __name__ == "__main__":
    check()
