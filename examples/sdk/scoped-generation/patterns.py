# SPDX-License-Identifier: MIT
"""Optional local patterns for the staged reference host. No wire changes."""
from scoped import end, require, single


def adjacent(track, edge, left):
    if track.get("enabled") is False:
        return None
    pitches = [n["pitch"] for c in track["clips"] if c.get("enabled") is not False
               for n in c["notes"] if n.get("enabled") is not False
               and (c["start"] + (end(n) if left else n["start"]) == edge
                    or c["start"] + n["start"] < edge < c["start"] + end(n))]
    return pitches[0] if len(pitches) == 1 else None


def nearest(tones, target, preferred):
    return min(range(3), key=lambda i: (abs(tones[i]-target), i != preferred, i))


def perform(role, settings, layout, score, chords, windows):
    pattern = {"melody": "motif-v1", "bass": "root-approach-v1", "rhythm": "backbeat-v1"}[role]
    require(settings["pattern"] == pattern, "unsupported part pattern")
    allowed = {"seed", "pattern"}
    if role == "melody":
        allowed |= {"motif", "variation", "ending"}
        motif = settings.get("motif", [0, 1, 2, 1])
        require(isinstance(motif, list) and 2 <= len(motif) <= 8
                and all(type(x) is int and 0 <= x < 3 for x in motif), "invalid triad motif")
        variation = settings.get("variation", "answer")
        require(variation in ("repeat", "answer"), "unknown variation")
        ending = settings.get("ending", "motif")
        require(ending in ("motif", "root"), "unknown ending")
        track = single((t for t in score["tracks"] if t["id"] == layout["roles"][role]["track"]), "track")
        previous = adjacent(track, windows[0][0], True)
        following = adjacent(track, windows[-1][1], False)
    require(settings.keys() <= allowed, "unexpected pattern setting")
    # Start a local motif at the edit boundary without inventing a section ending.
    boundaries = {max(s["start"], windows[0][0]) for s in layout["sections"]}
    changes = {c["start"] for c in chords}
    rows = []
    section = -1
    for i, (at, stop, spans, roots) in enumerate(windows):
        if at in boundaries:
            section += 1
            bar = 0
        require(section >= 0, "missing section start")
        count = len(spans)
        if role == "rhythm":
            # Kick at the downbeat, snare on the backbeat, hat on the other pulses.
            indices = [0 if j == 0 else 1 if j % 2 else 2 for j in range(count)]
        else:
            base = 60 if role == "melody" else 36
            triads = []
            for j, (offset, _) in enumerate(spans):
                chord = single((c for c in chords if c["start"] <= at+offset < end(c)), "ambiguous chord")
                require(chord["intervals"] in ([0,3,6], [0,3,7], [0,4,7], [0,4,8]), "triad required")
                triads.append([base + roots[j] + interval for interval in chord["intervals"]])
            if role == "bass":
                indices = []
                for j, (offset, _) in enumerate(spans):
                    if not j or at+offset in changes:
                        index = 0
                    elif j+1 < count and at+spans[j+1][0] in changes:
                        index = nearest(triads[j], triads[j+1][0], 2)
                    elif j+1 == count and i+1 < len(windows) and stop in changes:
                        index = nearest(triads[j], base + windows[i+1][3][0], 2)
                    else:
                        index = 2 if j % 2 else 0
                    indices.append(index)
            else:
                indices = [motif[j % len(motif)] for j in range(count)]
                if previous is not None and bar == 0:
                    indices[0] = nearest(triads[0], previous, indices[0])
                if following is not None and i+1 == len(windows):
                    indices[-1] = nearest(triads[-1], following, indices[-1])
                elif ending == "root" and i+1 == len(windows):
                    indices[-1] = 0
                # Vary the interior attacks in the answer. Prefer a different tone
                # from both neighbors, then a smaller leap and a seeded tie break.
                if variation == "answer" and (section + bar//2) % 2 and count >= 3:
                    def cost(change):
                        j, tone = change
                        pitch = triads[j][tone]
                        jumps = [abs(pitch-triads[k][indices[k]]) for k in (j-1, j+1)]
                        return jumps.count(0), max(jumps), sum(jumps), (j+tone+settings["seed"]) % 3
                    choices = ((j, t) for j in range(1, count-1) for t in range(3) if t != indices[j])
                    j, tone = min(choices, key=cost)
                    if cost((j,tone))[0] and count == 4 and indices[1] != indices[2]:
                        # A closing three-tone arch may need both inner notes swapped.
                        swapped = [indices[0], indices[2], indices[1], indices[3]]
                        pitches = [triads[k][x] for k, x in enumerate(swapped)]
                        if all(a != b for a, b in zip(pitches, pitches[1:])):
                            indices = swapped
                        else:
                            indices[j] = tone
                    else:
                        indices[j] = tone
                previous = triads[-1][indices[-1]]
        rows.append(dict(start=at, velocity=80+(settings["seed"]+i) % 24, indices=indices))
        bar += 1
    return rows
