"""Reference timing probe. Not a speech model."""
import base64
import json
import math
import struct
import sys


def render(r):
    if r["protocol"] not in ("offline-singing/0.1", "offline-singing/0.2"):
        raise ValueError("protocol")
    shape = r["pcm"]
    audio = bytearray(shape["frameCount"] * 2)
    diagnostics = []
    notes = {n["id"]: n for n in r["notes"]}
    curves = {c["targetNoteId"]: c for c in r["pitchCurves"]}
    for e in r["phonemes"]:
        if e["alphabet"] != "ipa" or e["symbol"] not in ("s", "a"):
            diagnostics.append(dict(code="unsupported-phoneme", action="silence",
                                    eventId=e["id"], alphabet=e["alphabet"], symbol=e["symbol"]))
            continue
        note = notes[e["resolvedNoteId"]]
        curve = curves.get(note["id"])
        phase = 0.
        for frame in range(e["startFrame"], e["endFrame"]):
            cents = 0
            if curve and note["startFrame"] <= frame < note["endFrame"]:
                points = curve["points"]
                cents = points[0]["value"]
                for left, right in zip(points, points[1:]):
                    if frame >= right["frame"]:
                        cents = right["value"]
                    elif frame >= left["frame"] and curve["interpolation"] == "linear":
                        cents = left["value"] + (right["value"] - left["value"]) * (
                            frame - left["frame"]) / (right["frame"] - left["frame"])
                        break
                    else:
                        break
            hz = 440 * 2 ** ((note["midi"] - 69 + cents / 100) / 12)
            phase += math.tau * (3500 if e["symbol"] == "s" else hz) / shape["rateHz"]
            struct.pack_into("<h", audio, 2 * (frame - shape["startFrame"]), round(8500 * math.sin(phase)))
    return dict(protocol=r["protocol"], requestId=r["requestId"], voiceId=r["voice"]["id"],
                supportedIPA=["s", "a"], pcm=shape, diagnostics=diagnostics, audio=base64.b64encode(audio).decode())


if __name__ == "__main__":
    request = json.load(sys.stdin)
    caps = dict(protocol="offline-singing/0.2", operation="capabilities", engineId="tone/1",
                range=dict(mode="independent-phonemes/1", tailHistoryFrames=0),
                supportedIPA=["s", "a"], formats=[dict(rateHz=48000, channels=1, format="s16le")],
                timing=dict(latencyFrames=0, lookaheadFrames=0, tailFrames=0))
    if request["protocol"] == "offline-singing/0.1":
        reply = render(request)
    elif request["protocol"] != caps["protocol"]:
        raise ValueError("unsupported protocol")
    elif request["operation"] == "capabilities":
        reply = caps
    elif request["operation"] == "render" and request["capabilities"] == caps:
        reply = dict(render(request), timing=caps["timing"], engineId=caps["engineId"])
    else:
        raise ValueError("stale negotiation")
    print(json.dumps(reply))
