"""Create a new mixed transfer candidate after a note or shared single-vowel edit."""
import argparse
import json
from pathlib import Path

from make_transfer import HERE, digest, encode, package
from ostf_sdk import OstfpLimits, open_project
from ostf_sdk._offline_singing import _requests
from ostf_sdk._singing_transport import _wire


def read_prior(path, pin):
    data = path.read_bytes()
    if digest(data) != pin:
        raise ValueError("unconfirmed project")
    project = open_project(data, OstfpLimits(max_archive_bytes=2_000_000, max_expanded_bytes=2_000_000,
                                            max_members=8))

    def read(name):
        return project.read_member(name).copy_bytes()

    manifest = json.loads(read("manifest.json"))
    source = read("score.ostf")
    t = json.loads(read("assets/transfer.json"))
    if (manifest["projectId"] != "singing-transfer" or manifest["documents"] or manifest["bindings"]
            or project.score_path != "score.ostf" or t["profile"] != "singing-transfer/2"
            or t["scoreSha256"] != digest(source) or t["model"] is not None or t["voicebank"] is not None
            or t["engine"] != dict(id="continuous", version="1", sha256=digest((HERE/"continuous.py").read_bytes()))):
        raise ValueError("expected the mixed reference package and matching engine")
    assets = {a["id"]: a for a in manifest["assets"]}
    prior = {}
    requests = _requests(source)
    if [j["voice"]["id"] for j in requests] != ["voice.lead", "voice.lower"]:
        raise ValueError("unexpected voices")
    for j, saved in zip(requests, t["voices"], strict=True):
        if _wire(j) != _wire(saved["request"]):
            raise ValueError("stale source request")
        for singer, r in zip(("extended", "compact"), saved["renders"], strict=True):
            key = j["voice"]["id"] + "." + singer
            a = assets[key]
            if (r["assetId"] != key or a["purpose"] != "audioSource" or a["mediaType"] != "audio/wav"
                    or a["path"] != f"assets/{key}.wav"):
                raise ValueError("wrong audio binding")
            prior[key] = j, r, read(a["path"])
    if set(assets) != set(prior) | {"transfer"} or assets["transfer"]["path"] != "assets/transfer.json":
        raise ValueError("unexpected assets")
    return json.loads(source), prior


def edit(score, pitch=None, vowel=None):
    clips = [track["clips"][0] for track in score["tracks"]]
    if pitch:
        note_id, midi = pitch
        note, = [n for c in clips for n in c["notes"] if n["id"] == note_id]
        if not 0 <= int(midi) <= 127:
            raise ValueError("MIDI pitch out of range")
        note["pitch"] = int(midi)
    if vowel:
        unit_id, text, pronunciation, symbol = vowel
        lyrics = score["lyrics"]
        unit, = [u for u in lyrics["units"] if u["id"] == unit_id]
        phones, = unit["phonetics"]
        old, = phones["symbols"]
        if (phones["alphabet"] != "ipa" or symbol not in ("a","i","u","e","o")
                or not text.strip() or not pronunciation.strip()):
            raise ValueError("expected a shared single vowel and explicit reading")
        phrase, = [p for p in lyrics["phrases"] if p["id"] == unit["phraseId"]]
        units = [u for u in lyrics["units"] if u["phraseId"] == phrase["id"]]
        if phrase["text"] != " ".join(u["text"] for u in units):
            raise ValueError("unsupported phrase layout")
        for c in clips:
            event, = [e for e in c["vocalPerformances"][0]["phonemeEvents"] if e["unitId"] == unit_id]
            if event["symbol"] != old or event["alphabet"] != "ipa" or event.get("namespace") is not None:
                raise ValueError("ambiguous timed vowel")
            event["symbol"] = symbol
        unit.update(text=text, pronunciation=pronunciation)
        phones["symbols"] = [symbol]
        phrase["text"] = " ".join(u["text"] for u in units)
    return encode(score)


def update(path, pin, output, pitch=None, vowel=None):
    if not pitch and not vowel:
        raise ValueError("specify an edit")
    score, prior = read_prior(path, pin)
    source = edit(score, pitch, vowel)
    reports = {}
    new_pin = package(output, source, True, prior, reports)
    return dict(sha256=new_pin, renders=reports)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path)
    parser.add_argument("pin")
    parser.add_argument("output", type=Path)
    parser.add_argument("--pitch", nargs=2, metavar=("NOTE_ID","MIDI"))
    parser.add_argument("--vowel", nargs=4, metavar=("UNIT_ID","TEXT","READING","IPA"))
    print(json.dumps(update(**vars(parser.parse_args()))))
