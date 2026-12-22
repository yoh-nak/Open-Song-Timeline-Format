"""Build a two-voice exchange fixture with one or two confirmed casts."""
import argparse
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from host import run

HERE = Path(__file__).resolve().parent


def digest(data):
    return sha256(data).hexdigest()


def encode(obj):
    return json.dumps(obj, ensure_ascii=False, allow_nan=False, indent=2).encode()


class InexactTicks(ValueError):
    def __init__(self, source, target, issues):
        self.report = dict(sourcePpq=source, targetPpq=target, issues=issues)
        super().__init__(json.dumps(self.report, ensure_ascii=True))


def _fixture_ppq(score, ppq):
    """Scale only the known fixture fields. Never round an authored position."""
    if type(ppq) is not int or not 1 <= ppq <= 960000:
        raise ValueError("expected integer PPQ in [1, 960000]")
    changes, issues = [], []

    def scale(item, field, path, **ids):
        value = Fraction(item[field]*ppq, score["ppq"])
        if value.denominator != 1:
            issues.append(dict(path=f"{path}/{field}", sourceTicks=item[field],
                               targetTicks=str(value), **ids))
        else:
            changes.append((item, field, value.numerator))

    def gates(items, path):
        for i, item in enumerate(items):
            for field in ("start","duration"):
                scale(item,field,f"{path}/{i}")

    timeline = score["timeline"]
    for field in ("duration","barOrigin"):
        scale(timeline,field,"/timeline")
    for name in ("tempoChanges","meterChanges"):
        for i, item in enumerate(timeline[name]):
            scale(item,"at",f"/timeline/{name}/{i}")
    gates(timeline["sections"],"/timeline/sections")
    for name in ("chords","scales"):
        gates(score["harmony"][name],"/harmony/"+name)
    for i, track in enumerate(score["tracks"]):
        path = f"/tracks/{i}/clips"
        gates(track["clips"],path)
        for k, clip in enumerate(track["clips"]):
            gates(clip["notes"],f"{path}/{k}/notes")
            for n, perf in enumerate(clip["vocalPerformances"]):
                base = f"{path}/{k}/vocalPerformances/{n}"
                for e, event in enumerate(perf["phonemeEvents"]):
                    for field in ("start","duration"):
                        scale(event,field,f"{base}/phonemeEvents/{e}",voiceId=perf["voiceId"],
                              eventId=event["id"],unitId=event["unitId"])
                for c, curve in enumerate(perf["pitchCurves"]):
                    for p, point in enumerate(curve["points"]):
                        scale(point,"at",f"{base}/pitchCurves/{c}/points/{p}",
                              voiceId=perf["voiceId"],curveId=curve["id"],noteId=curve["targetNoteId"])
    if issues:
        raise InexactTicks(score["ppq"],ppq,issues)
    for item, field, ticks in changes:
        item[field] = ticks
    score["ppq"] = ppq


def build(path, mixed=False, tempo_onset=False, fractional=False, ppq=960):
    score = json.loads((HERE / ("mixed.ostf" if mixed else "phrase.ostf")).read_bytes())
    if fractional:
        if not mixed or tempo_onset:
            raise ValueError("choose one mixed tempo fixture")
        score["timeline"]["tempoChanges"] = [
            dict(at=t, bpm=bpm) for t, bpm in
            ((0,128), (1111,97.5), (1440,83.25), (2832,123.456), (3840,101.1))]
    if tempo_onset:
        if not mixed:
            raise ValueError("tempo onset requires mixed voices")
        score["timeline"]["tempoChanges"].append(dict(at=2832, bpm=120))
    for track in score["tracks"]:
        clip = track["clips"][0]
        # End the fourth vowel a quarter beat early. Keep the last attack fixed.
        clip["notes"][3]["duration"] -= 240
        clip["vocalPerformances"][0]["phonemeEvents"][-2]["duration"] -= 240
    if not mixed and ppq != 960:
        raise ValueError("alternate PPQ requires --mixed")
    _fixture_ppq(score, ppq)
    return package(path, encode(score), mixed)


def package(path, source, mixed, prior=None, reports=None, *, build_contract=None):
    assets = []
    files = {"score.ostf": source}

    def add(key, name, data, purpose, media):
        files[name] = data
        assets.append(dict(id=key, path=name, purpose=purpose, mediaType=media,
                           sizeBytes=len(data), sha256=digest(data)))

    if build_contract is not None:
        contract = build_contract(source, add)
    elif mixed:
        from singer_variants import variants
        contract = variants(source, add, prior, reports)
    else:
        engine = HERE / "tone.py"
        contract = dict(profile="singing-transfer/1", scoreSha256=digest(source),
                        engine=dict(id="tone", version="1", sha256=digest(engine.read_bytes())),
                        voicebank=None, model=None, voices=[])
        tone_stems(source, engine, add, contract)
    add("transfer", "assets/transfer.json", encode(contract), "other", "application/json")
    manifest = dict(packageFormat="OSTFP", packageVersion="2.0.0", projectId="singing-transfer",
                    title="IPA voices" if build_contract else "Two voices with a rest", documents=[], bindings=[], assets=assets,
                    score=dict(path="score.ostf", format="OSTF", version="6.0.0", sha256=digest(source)))
    # Only clean up files this invocation created. An existing input is never replaced.
    output = path.open("xb")
    try:
        with output, ZipFile(output, "w") as archive:
            archive.writestr("mimetype", b"application/vnd.ostf-project+zip")
            archive.writestr("manifest.json", encode(manifest))
            for name, data in files.items():
                archive.writestr(name, data)
    except OSError:
        path.unlink(missing_ok=True)
        raise
    return digest(path.read_bytes())


def tone_stems(source, engine, add, contract):
    with TemporaryDirectory() as tmp:
        dest = Path(tmp) / "dry"
        results = run(source, dest, [sys.executable, str(engine)])
        for i, (job, report, raw) in enumerate(results):
            if report["diagnostics"]:
                raise ValueError(report["diagnostics"])
            key = job["voice"]["id"]
            data = (dest / f"{i}.wav").read_bytes()
            add(key, f"assets/{key}.wav", data, "audioSource", "audio/wav")
            contract["voices"].append(dict(request=job, assetId=key, wavSha256=digest(data),
                                           pcmSha256=digest(raw), diagnostics=report["diagnostics"]))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("path",type=Path)
    parser.add_argument("--mixed",action="store_true")
    parser.add_argument("--ppq",type=int,default=960)
    tempo = parser.add_mutually_exclusive_group()
    tempo.add_argument("--tempo-onset",action="store_true")
    tempo.add_argument("--fractional",action="store_true")
    try:
        print(build(**vars(parser.parse_args())))
    except ValueError as error:
        parser.error(str(error))
