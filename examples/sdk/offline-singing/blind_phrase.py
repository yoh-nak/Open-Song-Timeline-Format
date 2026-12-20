"""Two-language listening study with paired, level-matched offline renders."""
import hashlib
import json
from pathlib import Path
import random
import secrets
import struct
import sys
import wave

from blue_sky import score
from check_join import rms
from check_palatal_flow import samples
from negotiate import run
from reuse import previous
from wind_song import connected_singer, encode, lead_choices, supported_lead

TEXT = "ああ、ひゅうとそらへとびたい。Toca para Ana"
WORDS = "あ あ ひゅ う と そ ら へ と び た い To ca pa ra A na".split()
READINGS = "ア ア ヒュ ウ ト ソ ラ エ ト ビ タ イ to ka pa ra a na".split()
IPA = "a a çɯ ɯ to so ɾa e to bi ta i to ka pa ɾa a na".split()
MELODY = (64, 67, 65, 69, 67, 64, 65, 67, 69, 67, 65, 64, 69, 67, 65, 64, 62, 60)
HARMONY = (55, 60, 57, 60, 59, 55, 57, 59, 60, 59, 57, 55, 60, 59, 57, 55, 53, 52)
RECENT = {"--settle-entry", "--linked-palatal", "--t-burst-balance"}


def song():
    data = json.loads(score())
    lyrics = data["lyrics"]
    data["song"]["title"] = lyrics["phrases"][0]["text"] = TEXT
    for i, unit in enumerate(lyrics["units"]):
        lang = "ja" if i < 12 else "es"
        phones = [dict(alphabet="ipa", language=lang, symbols=list(IPA[i]))]
        if "ɯ" in IPA[i]:
            phones.append(dict(alphabet="ipa", language=lang, symbols=list(IPA[i].replace("ɯ", "u"))))
        unit.update(text=WORDS[i], pronunciation=READINGS[i], phonetics=phones)
    for track, pitches in zip(data["tracks"], (MELODY, HARMONY), strict=True):
        clip = track["clips"][0]
        events = clip["vocalPerformances"][0]["phonemeEvents"] = []
        for i, (note, midi, phones) in enumerate(zip(clip["notes"], pitches, IPA, strict=True)):
            note["pitch"] = midi
            at = note["start"]
            advance = 96 if len(phones) == 2 else 0
            if advance and i not in (5, 12):
                events[-1]["duration"] -= advance
            for j, symbol in enumerate(phones):
                consonant = advance and j == 0
                events.append(dict(id=f"{note['id']}.p{j}", unitId=lyrics["units"][i]["id"],
                                   noteId=note["id"], alphabet="ipa", symbol=symbol,
                                   start=at-advance if consonant else at,
                                   duration=advance if consonant else note["duration"]))
    return encode(data)


def command(profile, voice, revised):
    cmd = (supported_lead(profile)+["--nasal-slide"] if voice == "lead"
           else connected_singer(profile))+["--bilabial-b"]
    if not revised:
        return [arg for arg in cmd if arg not in RECENT]
    # These are the two explicitly held pairs in this score. The Spanish
    # adjacent /a/ syllables belong to separate words and stay separate.
    for n, p in ((0, 0), (2, 1)):
        cmd.extend(["--carry-vowel", f"{voice}.n{n}.p{p}", f"{voice}.n{n+1}.p0"])
    cmd.extend(["--reattack", f"{voice}.n16.p0", "--reentry-slide"])
    if voice == "lower":
        cmd.append("--low-carry")
    return cmd


def render_pair(data, folder, profile, revised, prior=None):
    return run(data, folder, command("compact-wide", "lower", revised),
               routes={"voice.lead": command(profile, "lead", revised)},
               voice_choices={"voice.lead": lead_choices(data)}, strict=True, mix=True, reuse=prior)


def render_all(root):
    data = song()
    (root / "ana.ostf").write_bytes(data)
    for mode in ("base", "revised"):
        prior = None
        for profile in ("extended", "compact"):
            dest = root / f"{profile}-{mode}"
            reports = render_pair(data, dest, profile, mode == "revised", prior)
            print(dest.name, [r["mode"] for r in reports], flush=True)
            if prior:
                assert [r["mode"] for r in reports] == ["full", "reused"]
                assert previous(dest, 1) == previous(prior, 1)
            prior = dest

def take(folder, part):
    if part == "duet":
        with wave.open(str(folder / "mix.wav"), "rb") as stream:
            assert stream.getparams()[:4] == (1, 2, 48000, 209280)
            return samples(stream.readframes(209280))
    return samples(previous(folder, int(part == "lower"))[1])


def blind(root, seed, *, cases=None, reader=take, controls=frozenset()):
    # Only the original default trial uses an alias for the lower stem.
    legacy = cases is None
    rng = random.Random(seed)
    cases = list(cases) if cases is not None else [
        ("extended", "lead"), ("compact", "lead"),
        ("extended", "lower"), ("extended", "duet")]
    if not cases or len(cases) % 2:
        raise ValueError("balanced listening requires an even number of pairs")
    rng.shuffle(cases)
    if len(controls) % 2 or any(cases.count(case) != 1 for case in controls):
        raise ValueError("controls must be an even subset of the trials")
    swaps = [False, True] * ((len(cases)-len(controls))//2)
    rng.shuffle(swaps)
    if controls:
        null_swaps = [False, True] * (len(controls)//2)
        rng.shuffle(null_swaps)
        active_swaps = swaps
        swaps = [null_swaps.pop() if case in controls else active_swaps.pop() for case in cases]
    folder = root / "listen"
    folder.mkdir()
    key, sheet = [], []
    for number, ((profile, part), swap) in enumerate(zip(cases, swaps), 1):
        modes = ["base", "revised"]
        if swap:
            modes.reverse()
        pair = [reader(root / f"{profile}-{mode}", part) for mode in modes]
        target = min(map(rms, pair))
        clips = []
        for x in pair:
            scale = target/rms(x)
            y = [round(v*scale) for v in x]
            assert abs(rms(y)-target) < 1 and max(map(abs, y)) < 32767
            clips.append(struct.pack(f"<{len(y)}h", *y))
        control = (profile, part) in controls
        if (clips[0] == clips[1]) != control or (control and pair[0] != pair[1]):
            raise ValueError("unexpected identical or different comparison clips")
        name = f"{number:02}.wav"
        with wave.open(str(folder / name), "wb") as out:
            out.setparams((1, 2, 48000, 0, "NONE", "NONE"))
            out.writeframes(clips[0]+bytes(48000)+clips[1])
        digest = hashlib.sha256((folder / name).read_bytes()).hexdigest()
        key.append(dict(file=name, wavSha256=digest, profile="compact-wide" if legacy and part == "lower" else profile,
                        part=part, order=modes, rms=target,
                        pcmSha256=[hashlib.sha256(c).hexdigest() for c in clips]))
        sheet.append(dict(file=name, wavSha256=digest, heardA=None, heardB=None, naturalnessA=None,
                          naturalnessB=None, preference=None, notes=None))
    (folder / "responses.json").write_bytes(encode(sheet))
    (root / "key.json").write_bytes(encode(dict(seed=seed, pairs=key)))


def generate(root, seed=None):
    render_all(root)
    blind(root, secrets.randbits(63) if seed is None else seed)


if __name__ == "__main__":
    dest = Path(sys.argv[1])
    dest.mkdir(parents=True, exist_ok=False)
    generate(dest, int(sys.argv[2]) if len(sys.argv) > 2 else None)
