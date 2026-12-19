"""Audit the ten matched /i/ pairs produced by check_release_rates.py."""
import base64
import cmath
import json
import math
from pathlib import Path
import sys

from check_release_rates import pitch_error, rise
from duet_preview import read_stem


def phase_pitch(x, center, hz):
    """Expected-note demodulation using two 32 ms Blackman windows."""
    half = 768
    hop = 192
    omega = math.tau*hz/48000
    assert center >= half+hop and center+half+hop <= len(x)

    def component(at):
        def window(i):
            t = math.pi*i/half
            return .42+.5*math.cos(t)+.08*math.cos(2*t)

        return sum(x[at+i]*window(i)*cmath.exp(-1j*omega*(at+i))
                   for i in range(-half, half))
    a, b = component(center-hop), component(center+hop)
    if not a or not b:
        raise ValueError("missing fundamental")
    shift = cmath.phase(b*a.conjugate())*48000/(math.tau*2*hop)
    return 1200*math.log2(1+shift/hz)


def correlation(x, center, hz):
    period = round(48000/hz)

    def at(lag):
        left = center-720-lag//2
        u, v = x[left:left+1440], x[left+lag:left+lag+1440]
        energy = sum(a*a for a in u)*sum(b*b for b in v)
        return sum(a*b for a, b in zip(u, v))/math.sqrt(energy) if energy else 0.
    return max(at(lag) for lag in range(period-12, period+13))



def calibrate(fade):
    errors = [[], []]
    for midi in (50, 62):
        hz = 440*2**((midi-69)/12)
        for cents in (-24, 0, 15):
            w = math.tau*hz*2**(cents/1200)/48000
            for phase in range(4):
                def sample(i):
                    t = i*w+phase*math.pi/2
                    gain = 10**(-i/4800)*min(1, (6240-i)/864)**2 if fade else 1.
                    return round(15000*gain*(math.sin(t)+.6*math.sin(2*t)+.3*math.sin(3*t)))
                x = [sample(i) if i < 6240 or not fade else 0 for i in range(6720)]
                for j in range(672, 4513, 480):
                    errors[0].append(abs(pitch_error(x, j, midi)-cents))
                    errors[1].append(abs(phase_pitch(x, j+720, hz)-cents))
    return list(map(max, errors))


def measure(x, ms, midi):
    hz = 440*2**((midi-69)/12)
    centers = [(ms-t)*48 for t in range(101, 20, -10)]
    periodicity = [correlation(x, c, hz) for c in centers]
    if min(periodicity) < .9:
        raise ValueError("weak periodicity in release fixture")
    lag = [pitch_error(x, c-720, midi) for c in centers]
    phase = [phase_pitch(x, c, hz) for c in centers]
    return dict(lag=lag, phase=phase, periodicity=periodicity, rise=[rise(lag), rise(phase)])


def verify(folder, output):
    rows = json.loads((folder/"results.json").read_bytes())["pcm"]
    assert len(rows) == 10
    controls = dict(steady=calibrate(False), fading=calibrate(True))
    print(controls, flush=True)
    assert max(controls["steady"]) < .25
    assert max(controls["fading"]) < 6.1
    results, cards = [], []
    for row in rows:
        ms, rate, voice = row["ms"], row["rate"], row["voice"]
        name = f"{row['profile']}-{voice}-{ms}-{rate}.wav"
        path = folder/name
        x = read_stem(path)
        n = ms*48+480
        assert len(x) == 2*n+24000 and not any(x[n:-n])
        a, b = [measure(y, ms, 50 if voice else 62) for y in (x[:n], x[-n:])]
        delta = [v-u for u, v in zip(a["rise"], b["rise"])]
        split = delta[0]*delta[1] < 0
        print(ms, a["rise"], b["rise"], split, flush=True)
        results.append(dict(wav=name, prior=a, current=b, opposite=split))
        data = base64.b64encode(path.read_bytes()).decode("ascii")
        cards.append(f'<section><strong>{ms} ms · {rate} Hz · MIDI {50 if voice else 62}</strong>'
                     f'<p>周期 / Lag　{a["rise"][0]:.2f} → {b["rise"][0]:.2f} ct<br>'
                     f'位相 / Phase　{a["rise"][1]:.2f} → {b["rise"][1]:.2f} ct</p>'
                     f'{"判定が逆 / Opposite trends" if split else ""}'
                     f'<audio controls preload="none" src="data:audio/wav;base64,{data}"></audio></section>')
    assert results[0]["prior"] == results[0]["current"]
    output.mkdir(parents=True, exist_ok=False)
    (output/"audit.json").write_text(json.dumps(dict(maxErrorCents=controls, pcm=results),
                                              indent=2, allow_nan=False), encoding="utf-8")
    page = """<!doctype html><meta charset="utf-8"><title>OSTF · /i/</title>
<style>body{font:17px system-ui;margin:4%;background:#f4f6fa;color:#163648}
main{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:1rem}
section{background:white;padding:1rem;border-radius:1rem}audio{display:block;width:100%;margin-top:1rem}
</style><h1>OSTF · /i/ 語尾の比較</h1>
<p>旧版の再現 → 0.5 秒 → 新版　/　Prior reconstruction → 0.5 s → current · RMS matched</p>
<p>推定音程の最大上昇幅（自然さの採点ではありません） / Maximum estimated rise, in cents.
No listening scores.</p><main>"""
    (output/"listen.html").write_text(page+"".join(cards)+"</main>", encoding="utf-8")


if __name__ == "__main__":
    verify(Path(sys.argv[1]), Path(sys.argv[2]))
