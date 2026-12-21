"""Optional vowel leveling and a separate phrase contour for Blue Morning."""
import math
from pathlib import Path
import struct
import sys

from blue_morning import encode, pair, previous_by_voice, rms, save, soften, song


def groups(job):
    group = []
    for phone in job["phonemes"]:
        if group and phone["startFrame"] - group[-1]["endFrame"] >= 5760:
            yield group
            group = []
        group.append(phone)
    if group:
        yield group


def ease(t):
    return .5-.5*math.cos(math.pi*min(1, max(0, t)))


def protect(samples, shaped, center):
    """Keep the local balance when an imposed contour makes the join less even."""
    def difference(data):
        left = rms(data[center-1440:center])
        right = rms(data[center:center+1440])
        return abs(20*math.log10(left/right)) if left and right else None

    before, after = difference(samples), difference(shaped)
    if before is None or after is None or after <= before:
        return
    # Match the two central windows with one attenuation. Ease back over 60 ms.
    a,b = center-4320,center+4320
    local = slice(center-1440,center+1440)
    scale = min(1, rms(shaped[local])/rms(samples[local]))
    for k in range(a,b):
        w = ease(min(k-a,b-1-k)/2880)
        shaped[k] = round((1-w)*shaped[k]+w*scale*samples[k])


def contour(job, raw):
    soft, releases = soften(job, raw)
    ends = {row["phone"]: row["startFrame"] for row in releases}
    samples = struct.unpack(f"<{len(raw)//2}h", soft)
    level, arc = list(samples), list(samples)
    origin = job["pcm"]["startFrame"]
    report = []
    for group in groups(job):
        start = group[0]["startFrame"]-origin
        stop = group[-1]["endFrame"]-origin
        spans = []
        for p in group:
            if (p["alphabet"] != "ipa" or p.get("namespace") is not None
                    or p["symbol"] not in ("a","e","i","o","u","ɯ")):
                continue
            a = p["startFrame"]-origin
            b = ends.get(p["id"], p["endFrame"])-origin
            if b-a < 9600:
                continue
            # Estimate the vowel body without including its attack or release.
            center = (a+b)//2
            body = rms(samples[center-2400:center+2400])
            if body > 0:
                spans.append((a,b,body,p["id"]))
        if len(spans) < 2:
            continue
        floor = sorted(row[2] for row in spans)[(len(spans)-1)//4]
        gains = [max(-4.5, min(0, 12*math.log10(floor/body))) for _,_,body,_ in spans]
        for i,(a,b,body,phone) in enumerate(spans):
            left = i > 0 and spans[i-1][1] == a
            right = i+1 < len(spans) and spans[i+1][0] == b
            report.append(dict(phone=phone, startFrame=a+origin, endFrame=b+origin,
                               bodyRms=body, gainDb=gains[i]))
            for k in range(a,b):
                # Center each 40 ms gain transition on the actual phoneme boundary.
                db = gains[i]
                if left and k-a < 960:
                    db += (gains[i-1]-db)*(1-ease((k-a+960)/1920))
                if right and b-k <= 960:
                    db += (gains[i+1]-db)*ease((k-b+960)/1920)
                gate = (1 if left else ease((k-a)/3840)) * (1 if right else ease((b-1-k)/3840))
                # A 1.5 dB rise toward the middle of the phrase, without peak boost.
                expression = -1.5*math.cos(math.pi*(k-start)/(stop-start))**2
                level[k] = round(samples[k]*10**(db*gate/20))
                arc[k] = round(samples[k]*10**((db+expression)*gate/20))
        for left, right in zip(spans,spans[1:]):
            if left[1] == right[0]:
                protect(samples,arc,right[0])
    return report, (soft, struct.pack(f"<{len(level)}h",*level), struct.pack(f"<{len(arc)}h",*arc))


def render(takes):
    changes = {}
    pairs = [[],[],[]]
    for key in ("voice.lead","voice.lower"):
        job, raw, _ = takes[key]
        changes[key], stems = contour(job,raw)
        for dest, data in zip(pairs,stems,strict=True):
            dest.append((job,data,None))
    mixes = {name: pair(*voices,focused=True)[2]
             for name,voices in zip(("soft","level","arc"),pairs,strict=True)}
    # Two balanced stems can still reinforce or cancel differently at a shared join.
    shared = set.intersection(*({r["startFrame"] for l,r in zip(rows,rows[1:])
                                 if l["endFrame"] == r["startFrame"]}
                                for rows in changes.values()))
    for frame in sorted(shared):
        protect(mixes["soft"], mixes["arc"], frame-takes["voice.lead"][0]["pcm"]["startFrame"])
    return changes, mixes


def audition(root, dest):
    dest.mkdir(parents=True)
    for label in ("original","reverse"):
        folder = root / label
        if (folder/"paired.ostf").read_bytes() != song():
            raise ValueError("unexpected duet")
        takes = previous_by_voice(folder/"edit")
        changes, mixes = render(takes)
        job = takes["voice.lead"][0]
        target = dest / label
        target.mkdir()
        report = dict(sourceSha256=job["sourceSha256"], startFrame=job["pcm"]["startFrame"],
                      frameCount=len(mixes["arc"]), voices=changes, gains={})
        files = {}
        for name, mix in mixes.items():
            gain = 2048/rms(mix)
            report["gains"][name] = gain
            files[name] = [round(v*gain) for v in mix]
            save(target/(name+".wav"),files[name])
        save(target/"compare.wav",files["soft"]+[0]*24000+files["arc"])
        (target/"arc.json").write_bytes(encode(report))


if __name__ == "__main__":
    audition(Path(sys.argv[1]), Path(sys.argv[2]))
