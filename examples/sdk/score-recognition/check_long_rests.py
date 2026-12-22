"""Derived CC0 study: two sounded beats, a half rest and a whole rest."""
from io import BytesIO
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from check_rest import HERE, Canvas, PdfReader, PdfWriter, sources, capture, bridge, review
from ostf_sdk.core import read_core_note_window


def page(mode="clean"):
    buf = BytesIO()
    c = Canvas(buf,pagesize=(640,160),invariant=1)
    c.setFillGray(1)
    c.rect(226,40,384,85,fill=1,stroke=0)
    c.setFillGray(0)
    c.setLineWidth(.7)
    for y in range(60,101,10):
        c.line(226,y,610,y)
    c.line(352,60,352,100)
    if mode != "blank":
        c.rect(281,85 if mode=="swap" else 80,14,2 if mode=="thin" else 5,fill=1,stroke=0)
        c.rect(473,80 if mode=="swap" else 85,14,2 if mode=="thin" else 5,fill=1,stroke=0)
    if mode=="extra":
        for x in (260,430):
            c.rect(x,72,3,9,fill=1,stroke=0)
    if mode=="note":
        for x in (256,384):
            c.ellipse(x-6,61,x+6,69,fill=1,stroke=0)
            c.setLineWidth(1.5)
            c.line(x+5.5,65,x+5.5,94)
    c.save()
    original = PdfReader(HERE/"study.pdf").pages[0]
    original.merge_page(PdfReader(buf).pages[0])
    writer = PdfWriter()
    writer.add_page(original)
    out = BytesIO()
    writer.write(out)
    return out.getvalue()


def check():
    outputs = set()
    for mode in ("clean","blank","thin","swap","extra","note"):
        for source,kind in sources(page(mode)):
            result = capture(source,kind,long_rests=True)
            req = result["request"]
            raw = bridge.dump(result).encode()
            first,_ = review.review(req,raw)
            edits = {"key":"0","m1.measure":"complete","m2.measure":"complete",
                     "m1.voice":"single","m2.voice":"single","m1.beam":"none",
                     "m2.beam":"none","m1.repeat":"none","m2.repeat":"none"}
            fixes = dict(resultSha256=first["resultSha256"],edits=edits)
            report,data = review.review(req,raw,fixes)
            if mode != "clean":
                assert not data and not report["canStage"], (kind,mode)
                assert any(d["code"]=="event.unread" for d in report["diagnostics"])
                if mode=="note":
                    for i in (2,4):
                        assert result["cells"][i]["choices"][0]["kind"]=="note"
                continue
            assert data, (kind,report["diagnostics"])
            outputs.add(data)
            for i,cell in enumerate(result["cells"][2:],2):
                assert cell["choices"] == [dict(kind="longRest",value="half" if i<4 else "whole",
                                                 startBeat=3 if i<4 else 1)]
                assert cell["box"] == result["cells"][2 if i<4 else 4]["box"]
            notes = read_core_note_window(data,0,3840,100000,10000)
            assert [(n.start_tick,n.end_tick,n.pitch) for n in notes] == [(0,480,66),(480,960,66)]
            assert bridge.parse(data)["timeline"]["duration"] == 3840
            for key in ("m1b4","m2b1"):
                bad = dict(fixes,edits={**edits,key:result["cells"][0]["choices"][0]})
                rejected,empty = review.review(req,raw,bad)
                assert not empty and any(d["code"]=="event.rest-conflict" and d["id"]==key
                                         for d in rejected["diagnostics"])
            # A valid half rest may also start on beat one, or replace
            # a whole rest with two independently confirmed half rests.
            halves = {f"m2b{i}":dict(kind="longRest",value="half",startBeat=1 if i<3 else 3)
                      for i in range(1,5)}
            replaced,same = review.review(req,raw,dict(fixes,edits={**edits,**halves}))
            assert same == data and replaced != report
            for value,beat in [("half",2),("whole",3),("whole",True),("unknown",1)]:
                invalid = dict(kind="longRest",value=value,startBeat=beat)
                try:
                    review.review(req,raw,dict(fixes,edits={**edits,"m1b3":invalid}))
                except ValueError:
                    continue
                raise AssertionError("invalid rest accepted")
            assert not capture(source,kind)["cells"][2]["choices"]
            if kind=="electronic-pdf":
                with TemporaryDirectory() as tmp:
                    pdf,res,change,approval = [Path(tmp)/n for n in ("study.pdf","raw","fix","review")]
                    pdf.write_bytes(source)
                    res.write_bytes(raw)
                    change.write_bytes(bridge.dump(fixes).encode())
                    cli = [sys.executable,"-B",review.__file__,"--long-rests"]
                    args = [pdf,kind,"2",res,change]
                    approval.write_bytes(subprocess.check_output([*cli,"correct",*args]))
                    assert subprocess.check_output([*cli,"stage",*args,approval]) == data
                    change.write_bytes(bridge.dump(dict(fixes,edits={**edits,**halves})).encode())
                    stale = subprocess.run([*cli,"stage",*args,approval],capture_output=True)
                    assert stale.returncode and not stale.stdout
                    change.write_bytes(bridge.dump(bad).encode())
                    failed = subprocess.run([*cli,"stage",*args,approval],capture_output=True)
                    assert failed.returncode and not failed.stdout
            print(kind,report["candidate"]["candidateSha256"],flush=True)
        print(mode,"passed",flush=True)
    assert len(outputs)==1


if __name__ == "__main__":
    check()
