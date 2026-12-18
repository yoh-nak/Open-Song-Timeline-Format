"""Small standalone formant engine for the causal checkpoint example."""
import base64
import json
import math
import struct
import sys

RATE = 48000
VOWELS = {"a": (770, 1230, 2650), "i": (300, 2250, 3050), "u": (330, 860, 2300),
          "e": (490, 1960, 2800), "o": (500, 940, 2490), "ɯ": (350, 1300, 2350)}
STATE = struct.Struct("<9dI")
CAPS = dict(protocol="offline-singing/0.2", operation="capabilities", engineId="continuous-formants/1",
            supportedIPA=[*VOWELS, "s"], formats=[dict(rateHz=RATE, channels=1, format="s16le")],
            timing=dict(latencyFrames=0, lookaheadFrames=0, tailFrames=480),
            range=dict(mode="causal-checkpoints/1", stateFormat="formant-state-le/1"))


def coefficients(symbol):
    result = []
    for frequency, width in zip(VOWELS.get(symbol, VOWELS["a"]), (115, 155, 200)):
        radius = math.exp(-math.pi * width / RATE)
        angle = math.tau * frequency / RATE
        result.append((2 * radius * math.cos(angle), radius**2, (1-radius)*math.sin(angle)))
    return result


def render(job):
    shape = job["pcm"]
    origin = shape["startFrame"]
    end = origin + shape["frameCount"]
    tail = CAPS["timing"]["tailFrames"]
    audio = bytearray(2 * (shape["frameCount"] + tail))
    notes = {n["id"]: n for n in job["notes"]}
    curves = {c["targetNoteId"]: c for c in job["pitchCurves"]}
    diagnostics, checkpoints = [], []
    initial = STATE.pack(*([0.0]*9), 1977)
    state = initial
    if "resume" in job:
        resume = job["resume"]
        if resume["frame"] != origin or resume["eventId"] != job["phonemes"][0]["id"]:
            raise ValueError("wrong resume point")
        state = base64.b64decode(resume["state"], validate=True)
    previous = origin
    for event in job["phonemes"]:
        start, stop = event["startFrame"], event["endFrame"]
        if start > previous:
            state = initial
        previous = stop
        phase, gain, noise, y1, y2, z1, z2, w1, w2, seed = STATE.unpack(state)
        checkpoints.append(dict(eventId=event["id"], frame=start, state=base64.b64encode(state).decode()))
        symbol = event["symbol"]
        if event["alphabet"] != "ipa" or symbol not in CAPS["supportedIPA"]:
            diagnostics.append(dict(eventId=event["id"], code="unsupported-phoneme", action="silence",
                                    symbol=symbol, alphabet=event["alphabet"]))
            state = initial
            continue
        note = notes[event["resolvedNoteId"]]
        curve = curves.get(note["id"])
        index = 0
        (a, b, c), (d, e, f), (g, h, k) = coefficients(symbol)
        for frame in range(start, stop + (tail if stop == end else 0)):
            cents = 0
            if curve and note["startFrame"] <= frame < note["endFrame"]:
                points = curve["points"]
                while index+1 < len(points) and points[index+1]["frame"] <= frame:
                    index += 1
                p = points[index]
                cents = p["value"]
                if curve["interpolation"] == "linear" and index+1 < len(points) and frame > p["frame"]:
                    q = points[index+1]
                    cents += (q["value"] - cents) * (frame-p["frame"]) / (q["frame"]-p["frame"])
            hz = 440 * 2 ** ((note["midi"] - 69 + cents / 100) / 12)
            step = hz / RATE
            phase = (phase + step) % 1
            gain += ((0 if symbol == "s" or frame >= end else 1) - gain) * .012
            # A sawtooth source drives three resonances. Keep filter
            # history and oscillator phase across adjacent events, even at note changes.
            saw = 2*phase - 1
            if phase < step:
                saw += (1 - phase/step)**2
            elif phase > 1 - step:
                saw -= (1 + (phase-1)/step)**2
            pulse = saw * gain if frame < end else 0
            y1, y2 = a*y1 - b*y2 + c*pulse, y1
            z1, z2 = d*z1 - e*z2 + f*pulse, z1
            w1, w2 = g*w1 - h*w2 + k*pulse, w1
            sample = 3.4 * (y1 + .7*z1 + .4*w1)
            if symbol == "s" and frame < end:
                seed = (1664525*seed + 1013904223) & 0xffffffff
                white = seed / 2**31 - 1
                sample += .12 * (white-noise) * min(1, (frame-start+1)/96, (stop-frame)/96)
                noise = white
            fade = min(1, (end+tail-1-frame)/tail)
            struct.pack_into("<h", audio, 2*(frame-origin), round(24000*math.tanh(sample)*fade))
        state = STATE.pack(phase, gain, noise, y1, y2, z1, z2, w1, w2, seed)
    return dict(protocol=CAPS["protocol"], engineId=CAPS["engineId"], timing=CAPS["timing"],
                supportedIPA=CAPS["supportedIPA"], voiceId=job["voice"]["id"], requestId=job["requestId"],
                pcm=shape, audio=base64.b64encode(audio).decode(), diagnostics=diagnostics,
                checkpoints=checkpoints)


if __name__ == "__main__":
    job = json.load(sys.stdin)
    if job["protocol"] != CAPS["protocol"]:
        raise ValueError("protocol")
    if job["operation"] == "capabilities":
        print(json.dumps(CAPS))
    elif job["operation"] == "render" and job["capabilities"] == CAPS:
        print(json.dumps(render(job)))
    else:
        raise ValueError("unsupported operation or capabilities")
