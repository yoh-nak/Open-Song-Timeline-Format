"""Apply authored soft note velocities to trusted offline-singing/0.2 stems."""
import argparse
import json
from pathlib import Path
import struct

from accent_host import digest, save
from negotiate import _mix_pcm, _mix_plan, _plan_voice
from ostf_sdk._offline_singing import _project_score
from ostf_sdk._singing_transport import _wire
from reuse import previous


def soften(job, notes, pcm):
    """Apply up to 12 dB attenuation to single vowels, after engine dynamics."""
    audio = bytearray(pcm)
    rows = []
    origin = job["pcm"]["startFrame"]
    for gate in job["notes"]:
        note = notes[gate["id"]]
        if "velocityDeviation" in note:
            raise ValueError("velocity variation is unsupported")
        if "velocity" not in note:
            continue
        v = note["velocity"]
        if type(v) is not int or not 1 <= v <= 127:
            raise ValueError("expected authored velocity 1..127")
        if v >= 96:
            continue
        phones = [e for e in job["phonemes"] if e["resolvedNoteId"] == gate["id"]
                  and e["endFrame"] > gate["startFrame"]]
        if len(phones) != 1:
            raise ValueError("expected one vowel inside the note gate")
        e = phones[0]
        a, b = e["startFrame"], e["endFrame"]
        if (a != gate["startFrame"] or b > gate["endFrame"] or b-a < 1440
                or e["alphabet"] != "ipa" or e.get("namespace") is not None
                or e["symbol"] not in ("a", "e", "i", "o", "u", "ɯ")):
            raise ValueError("expected an aligned IPA vowel of at least 30 ms")
        gain = (v-96)/8
        for frame in range(a, b):
            t = min(1., (frame-a)/480, (b-1-frame)/480)
            offset = 2*(frame-origin)
            x, = struct.unpack_from("<h", pcm, offset)
            y = round(x*10**(gain*t*t*(3-2*t)/20))
            struct.pack_into("<h", audio, offset, y)
        rows.append(dict(noteId=gate["id"], eventId=e["id"], velocity=v,
                         startFrame=a, endFrame=b, gainDb=gain))
    return bytes(audio), rows


def apply(source, dry, dest):
    """Require the exact unmodified source and standard voice projection."""
    requests, expansions = _project_score(source)
    tracks = {t["id"]: t for t in json.loads(source)["tracks"]}
    results, stems = [], []
    for i, request in enumerate(requests):
        job, pcm, _ = previous(dry, i)
        expected, _ = _plan_voice(request, job["capabilities"], {}, {}, expansions, False, False)
        if _wire(expected) != _wire(job) or job["unsupported"]:
            raise ValueError("dry render does not match the supported source projection")
        clip = tracks[job["voice"]["trackId"]]["clips"][0]
        notes = {n["id"]: n for n in clip["notes"]}
        wet, rows = soften(job, notes, pcm)
        results.append((job, None, wet))
        stems.append(dict(voiceId=job["voice"]["id"], requestId=job["requestId"],
                          dryPcmSha256=digest(pcm), pcmSha256=digest(wet), changes=rows))
    layout = _mix_plan([(None, j) for j, _, _ in results])
    mix = _mix_pcm(layout, results)
    audit = dict(sourceSha256=digest(source), pcm=layout["pcm"], stems=stems,
                 mixPcmSha256=digest(mix))
    dest.mkdir(parents=True, exist_ok=False)
    for i, (_, _, pcm) in enumerate(results):
        save(dest/f"{i}.wav", pcm)
    save(dest/"mix.wav", mix)
    (dest/"velocity.json").write_bytes(_wire(audit))
    return audit


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("score", type=Path)
    parser.add_argument("dry", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    apply(args.score.read_bytes(), args.dry, args.output)
