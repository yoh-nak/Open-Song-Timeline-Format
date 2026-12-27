"""Check editable timing, PCM24 prints, gains, and preservation of an untouched shared source."""
from io import BytesIO
import json
import wave
from xml.etree import ElementTree as ET
from zipfile import ZipFile, ZipInfo

from check_production_daw import EXPORT, IMPORT, LEGACY, fixture, verify, worker


def print_request(route):
    return dict(route, options=dict(route.get("options", {}), renderRegions=True))


def source(policy="followRate"):
    def edit(session):
        first, second = session["audioRegions"]
        first.update(playbackMode="fit", pitchPolicy=policy, sourceFrameCount=6000)
        second.update(mute=False)
    return fixture(edit)


def gain(package, db=-6, *, mute=False):
    with ZipFile(BytesIO(package)) as z:
        parts = {n: z.read(n) for n in z.namelist()}
    m = json.loads(parts["manifest.json"])
    doc = m["documents"][0]
    session = json.loads(parts[doc["path"]])
    session["audioRegions"][1]["gainDb"] = db
    if mute:
        for region in session["audioRegions"]:
            region["mute"] = True
    parts[doc["path"]] = json.dumps(session).encode()
    from hashlib import sha256
    doc["sha256"] = sha256(parts[doc["path"]]).hexdigest()
    parts["manifest.json"] = json.dumps(m).encode()
    buf = BytesIO()
    with ZipFile(buf, "w") as z:
        for key, data in parts.items():
            z.writestr(ZipInfo(key), data)
    return buf.getvalue()


def samples(data):
    with ZipFile(BytesIO(data)) as z:
        root = ET.fromstring(z.read("project.xml"))
        for c in root.iter("Clip"):
            f = c.find("Audio/File")
            if f is None:
                continue
            assert not any(attr in c.attrib for attr in ("fadeInTime", "fadeOutTime"))
            assert float(c.get("playStart", 0)) == 0
            with wave.open(BytesIO(z.read(f.get("path")))) as w:
                assert w.getparams()[:3] == (1, 3, 24000)
                raw = w.readframes(w.getnframes())
                yield [int.from_bytes(raw[i:i+3], "little", signed=True) for i in range(0, len(raw), 3)]


def check(policy="followRate"):
    src = source(policy)
    info, daw = worker.prepare(EXPORT, src)
    assert info["report"]["editableFitRegions"] == 1
    for target, route in (("ostfp@1.2.0", LEGACY), ("ostfp@2.0.0", EXPORT)):
        _, package = worker.prepare(dict(IMPORT, target=target), daw)
        verify(src, package)
        with ZipFile(BytesIO(package)) as z:
            assert json.loads(z.read("session.json"))["audioRegions"][0]["pitchPolicy"] == policy
        _, reopened = worker.prepare(route, package)
        _, back = worker.prepare(IMPORT, reopened)
        verify(src, back)
        info, printed = worker.prepare(print_request(route), gain(package))
        blocks = list(samples(printed))
        assert [len(s) for s in blocks] == [12000, 14400]
        assert [r["frames"] for r in info["report"]["renderedRegions"]] == [12000, 14400]
        assert blocks[1][6000] == round(-1500 * 256 * 10**(-6/20))
        if policy == "followRate":
            assert blocks[0][4000] == 500 * 256
        # Mute is reversible. These bytes are unsuitable for redacting audio.
        _, muted = worker.prepare(print_request(route), gain(package, mute=True))
        with ZipFile(BytesIO(muted)) as z:
            root = ET.fromstring(z.read("project.xml"))
            assert [c.get("enable") for c in root.iter("Clip")
                    if c.find("Audio") is not None] == ["false", "false"]
        assert list(samples(muted)) == blocks
        request = print_request(route)
        request["options"]["silenceMutedPrints"] = True
        info, silent = worker.prepare(request, gain(package, mute=True))
        assert [r["silenced"] for r in info["report"]["renderedRegions"]] == [True, True]
        assert sum(w["code"] == "MUTED_REGION_SILENCED" for w in info["warnings"]) == 2
        assert list(samples(silent)) == [[0] * 12000, [0] * 14400]
        with ZipFile(BytesIO(silent)) as z:
            root = ET.fromstring(z.read("project.xml"))
            assert [c.get("enable") for c in root.iter("Clip")
                    if c.find("Audio") is not None] == ["false", "false"]
            assert len([n for n in z.namelist() if n.endswith(".wav")]) == 2
        _, audible = worker.prepare(request, gain(package))
        assert audible == printed
        _, flat = worker.prepare(IMPORT, printed)
        with ZipFile(BytesIO(flat)) as z:
            rows = json.loads(z.read("session.json"))["audioRegions"]
            assert all(r["playbackMode"] == "native" and r["gainDb"] == 0 and
                       not r.get("fadeInTicks") and not r.get("fadeOutTicks") for r in rows)
    print("Two editions matched", policy, "and native gain")


if __name__ == "__main__":
    from ostf_sdk._clip_warp import backend
    check()
    if backend() is not None:
        check("preserve")
