"""Compare whole phrases containing two different /s/ lengths."""
import json
from pathlib import Path
import sys

from upper_s import apply, connected_mix, encode, mixes, phrase, previous_by_voice, rms, save, synthesize


def varied(first, second):
    song = json.loads(phrase(65, "oae"))
    events = song["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
    for i, ticks in ((8, first), (9, second)):
        vowel, = [p for p in events if p["id"] == f"v.lead.{i-1}"]
        consonant, = [p for p in events if p["id"] == f"s.lead.{i}"]
        delta = ticks - consonant["duration"]
        consonant.update(start=consonant["start"]-delta, duration=ticks)
        vowel["duration"] -= delta
    return encode(song)


def cases(root):
    for first, second in ((16,32), (32,16), (8,24), (24,8)):
        for cast in ("original", "reverse"):
            yield root / f"{first}-{second}" / cast, varied(first, second), cast


def generate(root):
    root.mkdir(parents=True)
    for folder, source, cast in cases(root):
        folder.parent.mkdir(parents=True, exist_ok=True)
        synthesize(folder, reverse=cast == "reverse", source=source)


def previous(job, rows, clips):
    # The former host only supported exactly 300 frames.
    out = clips["dual"].copy()
    for row in rows:
        a = row["startFrame"] - job["pcm"]["startFrame"]
        if row["endFrame"]-row["startFrame"] == 300:
            out[a:a+300] = clips["upper"][a:a+300]
    return out


def audition(root, dest):
    dest.mkdir(parents=True)
    for folder, source, cast in cases(root):
        if (folder / "paired.ostf").read_bytes() != source:
            raise ValueError("unexpected duration pair")
        takes = previous_by_voice(folder / "edit")
        job = takes["voice.lead"][0]
        for db, spans, audio in mixes(takes, source, connect=connected_mix):
            target = dest / folder.relative_to(root) / str(db)
            target.mkdir(parents=True)
            details, clips = apply(job, spans, audio)
            clips["previous"] = previous(job, details, clips)
            report = dict(sourceSha256=job["sourceSha256"], startFrame=job["pcm"]["startFrame"],
                          frameCount=len(clips["upper"]), lowerDb=db, gains={}, rows=details)
            reel = []
            for name in ("previous", "upper"):
                mix = clips[name]
                gain = 2048 / rms(mix)
                report["gains"][name] = gain
                pcm = [round(v * gain) for v in mix]
                save(target / (name + ".wav"), pcm)
                if reel:
                    reel.extend([0] * 24000)
                reel.extend(pcm)
            save(target / "compare.wav", reel)
            (target / "varied.json").write_bytes(encode(report))
        print(folder.parts[-2:], flush=True)


if __name__ == "__main__":
    root = Path(sys.argv[1])
    generate(root)
    audition(root, Path(sys.argv[2]))
