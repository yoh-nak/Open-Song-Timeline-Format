"""Offline example for a host-selected, data-only IPA formant font."""
import hashlib
import json
from pathlib import Path
import re
import sys

from continuous import ANTICIPATE, EXTENDED, render


def distinct(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("duplicate font key")
    return result


def load(path):
    with path.open("rb") as stream:
        raw = stream.read(65537)
    if len(raw) > 65536:
        raise ValueError("oversized voice font")
    data = json.loads(raw.decode("utf8"), object_pairs_hook=distinct)
    keys = ("singerId", "singerVersion", "fontId", "fontVersion")
    if (not isinstance(data, dict) or set(data) != {*keys, "format", "vowelsHz"}
            or data["format"] != "ipa-formants/1"
            or any(not isinstance(data[k], str) or not re.fullmatch(r"[A-Za-z0-9._-]{1,80}", data[k])
                   for k in keys)):
        raise ValueError("invalid voice font identity")
    vowels = data["vowelsHz"]
    if not isinstance(vowels, dict) or not set("aiueo") <= set(vowels) <= set(EXTENDED):
        raise ValueError("unsupported vowel inventory")
    for row in vowels.values():
        if (not isinstance(row, list) or len(row) != 3 or not all(type(v) is int for v in row)
                or not 150 <= row[0] < row[1] < row[2] <= 5500):
            raise ValueError("invalid formant frequencies")
    digest = hashlib.sha256(raw).hexdigest()
    selection = {k:data[k] for k in keys}
    selection["fontSha256"] = digest
    caps = dict(ANTICIPATE, engineId="ipa-formants/1/"+digest,
                voiceSelection=selection, supportedIPA=[*vowels, "s"])
    return caps, vowels


if __name__ == "__main__":
    caps, vowels = load(Path(sys.argv[1]))
    job = json.load(sys.stdin)
    if job["protocol"] != caps["protocol"]:
        raise ValueError("protocol")
    if job["operation"] == "capabilities":
        print(json.dumps(caps))
    elif job["operation"] == "render" and job["capabilities"] == caps:
        print(json.dumps(render(job, caps, vowels)))
    else:
        raise ValueError("voice font or capabilities changed")
