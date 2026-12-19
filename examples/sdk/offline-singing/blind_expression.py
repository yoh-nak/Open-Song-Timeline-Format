"""Prepare anonymous, local listening trials. Keep key.json with the evaluator."""
import hashlib
import json
from pathlib import Path
import secrets
import sys
import wave

from blind_phrase import blind, encode
from blind_turn import page
from check_falling_n import FLAGS
from check_final_breath import OPTIONS
from check_fricative_sh import pair
from check_join import rms
from check_mapping import COMPACT, EXTENDED
from check_palatal_flow import samples
from check_repeated_s import BASE, song as repeated
from check_wave_release import song as wave_song
from negotiate import run
from reuse import previous
from wind_song import supported_lead

PROFILES = {"compact": COMPACT, "extended": EXTENDED}
SCORES = {"brief-s": "kasa", "s-inflection": "repeated", "falling-n": "wave", "final-breath": "wave"}
CASES = [(profile, feature) for feature in SCORES for profile in PROFILES]


def command(profile, feature):
    singer = PROFILES[profile]
    if feature == "brief-s":
        return supported_lead(profile)+["--z-balance"]
    if feature == "s-inflection":
        return singer+BASE+["--friction-clock", "--s-flow", "--rest-dynamics"]
    if feature == "falling-n":
        return singer+FLAGS
    return singer+OPTIONS


def take(folder, feature):
    return samples(previous(folder/feature, 0)[1])


def generate(root, seed=None):
    root.mkdir(parents=True, exist_ok=False)
    scores = {"kasa": pair("s", 12), "repeated": repeated(), "wave": wave_song()}
    for label, score in scores.items():
        (root/(label+".ostf")).write_bytes(score)
    lengths = {}
    for profile, feature in CASES:
        source = scores[SCORES[feature]]
        base = command(profile, feature)
        jobs = []
        for mode, flags in (("base", []), ("revised", ["--"+feature])):
            folder = root/f"{profile}-{mode}"/feature
            folder.parent.mkdir(exist_ok=True)
            run(source, folder, base+flags, strict=True)
            job, pcm, _ = previous(folder, 0)
            jobs.append(job)
        for field in ("sourceSha256", "units", "notes", "phonemes", "pitchCurves", "pcm", "tempos"):
            if jobs[0][field] != jobs[1][field]:
                raise ValueError("different comparison inputs")
        if len(take(root/f"{profile}-base", feature)) != len(pcm)//2:
            raise ValueError("different clip lengths")
        lengths[profile, feature] = len(pcm)//2
        print(profile, feature, len(pcm)//2, flush=True)
    blind(root, secrets.randbits(63) if seed is None else seed, cases=CASES, reader=take)
    key = json.loads((root/"key.json").read_bytes())
    for row in key["pairs"]:
        row["frames"] = lengths[row["profile"], row["part"]]
        row["score"] = SCORES[row["part"]]+".ostf"
        row["scoreSha256"] = hashlib.sha256((root/row["score"]).read_bytes()).hexdigest()
    (root/"key.json").write_bytes(encode(key))
    page(root, CASES, frames={row["file"]: row["frames"] for row in key["pairs"]})


def summarize(root, answers, *, cases=CASES, scores=SCORES, reader=take, controls=frozenset()):
    """Unblind only named, matched files. Missing fields stay separate from votes."""
    pairs = json.loads((root/"key.json").read_bytes())["pairs"]
    if (not isinstance(answers, list) or len(answers) != len(cases) or len(pairs) != len(cases)
            or sorted((r["profile"], r["part"]) for r in pairs) != sorted(cases)):
        raise ValueError("unexpected trial set")
    fields = {"file", "wavSha256", "heardA", "heardB", "naturalnessA", "naturalnessB", "preference", "notes"}
    if any(not isinstance(r, dict) or set(r) != fields or not isinstance(r["file"], str)
           or (r["notes"] is not None and not isinstance(r["notes"], str)) for r in answers):
        raise ValueError("invalid response fields")
    by_file = {r["file"]: r for r in answers}
    if len(by_file) != len(cases):
        raise ValueError("duplicate response")
    votes = dict(base=0, revised=0, tie=0, unanswered=0)
    rows, differences, nulls = [], [], []
    for i, item in enumerate(pairs, 1):
        name = f"{i:02}.wav"
        answer = by_file.get(name)
        path = root/"listen"/name
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        if (item["file"] != name or answer is None or item["wavSha256"] != digest
                or answer.get("wavSha256") != digest or sorted(item["order"]) != ["base", "revised"]):
            raise ValueError("response or key does not match audio")
        feature = item["part"]
        score = scores[feature]+".ostf"
        control = (item["profile"], feature) in controls
        if (item["pcmSha256"][0] == item["pcmSha256"][1]) != control:
            raise ValueError("comparison does not match control status")
        if item["score"] != score or hashlib.sha256((root/score).read_bytes()).hexdigest() != item["scoreSha256"]:
            raise ValueError("score changed")
        row = dict(file=name, profile=item["profile"], feature=feature)
        with wave.open(str(path), "rb") as stream:
            n = item["frames"]
            if stream.getparams()[:4] != (1, 2, 48000, 2*n+24000):
                raise ValueError("invalid comparison format")
            for k, (side, mode) in enumerate(zip("AB", item["order"], strict=True)):
                if k and stream.readframes(24000) != bytes(48000):
                    raise ValueError("missing silence")
                clip = stream.readframes(n)
                if hashlib.sha256(clip).hexdigest() != item["pcmSha256"][k]:
                    raise ValueError("clip changed")
                # Verify each hidden label against the original matched render.
                raw = reader(root/f"{item['profile']}-{mode}", feature)
                scale = item["rms"]/rms(raw)
                if samples(clip) != tuple(round(v*scale) for v in raw):
                    raise ValueError("incorrect comparison order")
                rating, heard = answer["naturalness"+side], answer["heard"+side]
                if rating is not None and (type(rating) is not int or not 1 <= rating <= 5):
                    raise ValueError("naturalness must be 1–5 or null")
                if heard is not None and not isinstance(heard, str):
                    raise ValueError("expected transcription text")
                row[mode] = dict(naturalness=rating, heard=heard)
        pick = answer["preference"]
        if pick not in (None, "A", "B", "tie"):
            raise ValueError("unknown preference")
        row["notes"] = answer["notes"]
        if control:
            # Identical audio has no treatment effect. Keep the listener's
            # original side labels separate from preference and rating totals.
            nulls.append(dict(answer))
            continue
        row["preference"] = item["order"]["AB".index(pick)] if pick in ("A", "B") else pick
        votes[row["preference"] or "unanswered"] += 1
        a, b = (row[m]["naturalness"] for m in ("base", "revised"))
        if a is not None and b is not None:
            differences.append(b-a)
        rows.append(row)
    counts = {m: sum(bool((r[m]["heard"] or "").strip()) for r in rows) for m in ("base", "revised")}
    result = dict(preferences=votes, transcriptions=counts, pairedRatings=len(differences),
                  meanPairedDifference=sum(differences)/len(differences) if differences else None, trials=rows)
    if controls:
        result["controls"] = nulls
    return result


if __name__ == "__main__":
    if len(sys.argv) == 2:
        generate(Path(sys.argv[1]))
    elif len(sys.argv) == 3:
        result = summarize(Path(sys.argv[1]), json.loads(Path(sys.argv[2]).read_bytes()))
        sys.stdout.buffer.write(encode(result))
    else:
        raise SystemExit("blind_expression.py NEW_FOLDER | FOLDER RESPONSES.json")
