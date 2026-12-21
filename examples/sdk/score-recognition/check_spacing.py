"""Check the same rhythm at two different printed spacings and stem lengths."""
from check_downward import downward
from check_rhythm import variant, scan, run_case, capture, bridge, review


def check():
    for make, pitches in [(variant,(66,67)), (downward,(76,74))]:
        reference = run_case(make(),"electronic-pdf",pitches)[0]
        for spacing in (26,38):
            for extension in (-2.5,2.5):
                pdf = make(spacing=spacing,extension=extension,rise=5)
                for source,kind in [(pdf,"electronic-pdf"),(scan(pdf),"scan-png")]:
                    data,raw,_,_ = run_case(source,kind,pitches)
                    assert data == reference
                    box = bridge.parse(raw)["cells"][1]["box"]
                    assert abs(box[2]*640-(192+spacing+8)) < 1
            for mode in ("broken","double","stem","signed"):
                pdf = make(mode=mode,spacing=spacing,extension=2.5,rise=5)
                for source,kind in [(pdf,"electronic-pdf"),(scan(pdf),"scan-png")]:
                    result = capture(source,kind,pairs=True)
                    assert not result["cells"][1]["choices"], (make,spacing,mode,kind)
                    report,data = review.review(result["request"],bridge.dump(result).encode())
                    assert data is None and any(d["id"]=="m1b2" for d in report["diagnostics"])
    print("16 spacing and stem variants matched, 32 damaged or unsupported readings blocked")


if __name__ == "__main__":
    check()
