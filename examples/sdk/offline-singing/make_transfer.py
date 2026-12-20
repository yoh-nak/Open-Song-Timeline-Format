"""Build a two-voice exchange fixture with one or two confirmed casts."""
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


def build(path, mixed=False, tempo_onset=False, fractional=False):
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
    return package(path, encode(score), mixed)


def package(path, source, mixed, prior=None, reports=None):
    assets = []
    files = {"score.ostf": source}

    def add(key, name, data, purpose, media):
        files[name] = data
        assets.append(dict(id=key, path=name, purpose=purpose, mediaType=media,
                           sizeBytes=len(data), sha256=digest(data)))

    if mixed:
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
                    title="Two voices with a rest", documents=[], bindings=[], assets=assets,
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
    if sys.argv[2:] not in ([], ["--mixed"], ["--mixed", "--tempo-onset"], ["--mixed", "--fractional"]):
        raise SystemExit("make_transfer.py OUTPUT.ostfp [--mixed [--tempo-onset | --fractional]]")
    print(build(Path(sys.argv[1]), mixed=bool(sys.argv[2:]), tempo_onset="--tempo-onset" in sys.argv,
                fractional="--fractional" in sys.argv))
