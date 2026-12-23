"""CC0 study: replace beat 2 with an eighth note and an eighth rest."""
from io import BytesIO
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from check_rest import HERE, Canvas, PdfReader, PdfWriter, sources, capture, bridge, review, scan, Image
from ostf_sdk.core import read_core_note_window


def page(rest_first=False, damage=None, shift=0, scale=1, *, down=False, dy=0,
         gap=10, repeat=False, boundary=False, overlay_only=False, spacing=22,
         first_dx=0, head_steps=1):
    buf = BytesIO()
    c = Canvas(buf,pagesize=(640,160),invariant=1)
    c.setFillGray(1)
    c.rect(172,44,70,70,fill=1,stroke=0)
    c.setFillGray(0)
    c.setLineWidth(.7)
    for y in range(60,101,10):
        c.line(172,y,242,y)
    second = 192+spacing if boundary else 224
    first = 192+first_dx
    x,r = (second,first) if rest_first else (first,second)
    c.saveState()
    if down:
        c.translate(0,160)
        c.scale(1,-1)
    y = 60+5*head_steps
    c.ellipse(x-6,y-4,x+6,y+4,fill=1,stroke=0)
    c.setLineWidth(1.5)
    stem = x-5.5 if down else x+5.5
    if damage != "stem":
        c.line(stem,y,stem,94)
    if damage!="flag":
        c.setLineWidth(2.6)
        c.bezier(stem,94,stem+2.5*scale,92,stem+10.5*scale,89,stem+6.5*scale,81)
    c.restoreState()
    if damage == "opposed":
        other = x+5.5 if down else x-5.5
        c.saveState()
        if not down:
            c.translate(0,160)
            c.scale(1,-1)
        c.setLineWidth(2.6)
        c.bezier(other,94,other+2.5,92,other+10.5,89,other+6.5,81)
        c.restoreState()
    rests = [(r+shift,dy)]
    if damage == "two":
        rests = [(r-6,dy),(r+6,dy)]
    elif damage in ("stacked","below"):
        rests.append((r+shift,dy+(gap if damage=="stacked" else -gap)))
    for r,height in rests:
        c.saveState()
        c.translate(0,height)
        if damage not in ("dot","blank"):
            c.circle(r-2.6,86.4,2.3,fill=1,stroke=0)
        if damage not in ("slash","blank"):
            c.setLineWidth(1.7)
            c.bezier(r-2.5,85,r,84,r+3,87,r+4,88.5)
            c.line(r+4,88.5,r-3,71)
        c.restoreState()
    if damage == "hook":
        c.setFillGray(1)
        c.rect(248,74,16,4,fill=1,stroke=0)
    c.save()
    p = PdfReader(HERE/"study.pdf").pages[0]
    overlay = PdfReader(buf).pages[0]
    if overlay_only:
        return overlay
    if boundary:
        from pypdf import Transformation
        overlay.cropbox.lower_left = (174,44)
        overlay.cropbox.upper_right = (223,114)
        p.merge_transformed_page(overlay, Transformation().translate(128,0))
        following = page(rest_first, None if damage in ("stem","flag") else damage,
                         down=down, overlay_only=True)
        following.cropbox.lower_left = (174,44)
        following.cropbox.upper_right = (232,114)
        p.merge_transformed_page(following, Transformation().translate(192,0))
    else:
        p.merge_page(overlay)
    if repeat:
        from pypdf import Transformation
        overlay.cropbox.lower_left = (180,44)
        overlay.cropbox.upper_right = (242,114)
        p.merge_transformed_page(overlay, Transformation().translate(64,0))
    w = PdfWriter()
    w.add_page(p)
    out = BytesIO()
    w.write(out)
    return out.getvalue()


def check(*, down=False, dy=0):
    from ostf_sdk.core import read_core_note_window
    outputs = {}
    for rest_first in (False,True):
        edits = {"key":"0","m1.measure":"complete","m2.measure":"complete",
                 "m1.voice":"single","m2.voice":"single","m1.beam":"none",
                 "m2.beam":"none","m1.repeat":"none","m2.repeat":"none"}
        variants = [(0,1),(-5,.8),(5,.8),(-5,1.2),(5,1.2)]
        if down or dy:
            variants = [(0,1)]
        cases = [(dx,width,fault) for dx,width in variants
                 for fault in (None,"flag","dot","slash","blank","two")]
        if down or dy:
            cases.append((0,1,"stem"))
        elif rest_first:
            cases.append((5,1.2,"hook"))
        for shift,scale,damage in cases:
            for source,kind in sources(page(rest_first,damage,shift,scale,down=down,dy=dy)):
                result = capture(source,kind,mixed=True)
                req = result["request"]
                raw = bridge.dump(result).encode()
                first,_ = review.review(req,raw)
                fixes = dict(resultSha256=first["resultSha256"],edits=edits)
                report,data = review.review(req,raw,fixes)
                beat = result["cells"][1]
                if damage == "hook":
                    assert beat["choices"] and not data
                    assert any(d["id"]=="m1b3" and d["box"]==result["cells"][2]["box"]
                               for d in report["diagnostics"])
                    continue
                if damage:
                    assert not data and not beat["choices"], (rest_first,damage,kind,beat)
                    assert any(d["id"]=="m1b2" and d["box"]==beat["box"] for d in report["diagnostics"])
                    continue
                assert data and report["canStage"],report["diagnostics"]
                assert not capture(source,kind,long_rests=True)["cells"][1]["choices"]
                assert outputs.setdefault(rest_first,data)==data
                notes = read_core_note_window(data,0,3840,100000,10000)
                start = 720 if rest_first else 480
                assert len(notes)==7 and (notes[1].start_tick,notes[1].end_tick,notes[1].pitch)==(start,start+240,76 if down else 66)
                assert notes[2].start_tick==1440 and notes[1].id==("m1b2.2" if rest_first else "m1b2.1")
                pair = beat["choices"][0]
                for invalid in ([],pair["notes"][:1],[{"kind":"rest"}]*2):
                    bad = dict(fixes,edits={**edits,"m1b2":dict(kind="mixedEighths",notes=invalid)})
                    try:
                        review.review(req,raw,bad)
                    except ValueError:
                        continue
                    raise AssertionError("invalid mixed group accepted")
                swapped = dict(fixes,edits={**edits,"m1b2":dict(pair,notes=pair["notes"][::-1])})
                _,changed = review.review(req,raw,swapped)
                assert changed != data and outputs.setdefault(not rest_first,changed)==changed
                blocked,empty = review.review(req,raw,dict(fixes,edits={**edits,"m1.beam":"pair-b2"}))
                assert empty is None and blocked["diagnostics"][0]["code"]=="beam.rhythm-conflict"
                if kind=="electronic-pdf":
                    with TemporaryDirectory() as tmp:
                        pdf,res,change,approval = [Path(tmp)/n for n in ("study.pdf","raw","fix","review")]
                        pdf.write_bytes(source)
                        res.write_bytes(raw)
                        change.write_bytes(bridge.dump(fixes).encode())
                        cli = [sys.executable,"-B",review.__file__,"--mixed-eighths"]
                        args = [pdf,kind,"2",res,change]
                        approval.write_bytes(subprocess.check_output([*cli,"correct",*args]))
                        assert subprocess.check_output([*cli,"stage",*args,approval]) == data
                        change.write_bytes(bridge.dump(swapped).encode())
                        stale = subprocess.run([*cli,"stage",*args,approval],capture_output=True)
                        assert stale.returncode and not stale.stdout
                print(kind,start,report["candidate"]["candidateSha256"],flush=True)
    return outputs


if __name__=="__main__":
    for down in (True,False):
        baseline = check(down=down)
        for dy in (-5,5):
            shifted = check(down=down,dy=dy)
            assert shifted == baseline
    print("60 mixed beats and 333 blocked readings")
