import subprocess,sys,json
from pathlib import Path

def receive(root):
    ranges=root/"ranges.json"
    ranges.write_text(json.dumps(dict(unit="tick",ppq=960,ranges=[[840,2880],[2880,3840],[3840,5760]])),encoding="ascii")
    subprocess.run(["node",Path(__file__).with_name("stored_ranges.mjs"),root/"after.ostfp",
                    (root/"pin.txt").read_text(),"compact","extended","allow-approximation",
                    ranges,root/"received","--require-fresh",sys.executable],check=True)
    for i,(start,end) in enumerate([(19688,87491),(87491,110819),(110819,167792)]):
        r=json.loads((root/"received"/str(i)/"selection.json").read_bytes())
        assert r["route"]=="resynthesized" and r["pcm"]["startFrame"]==start and r["pcm"]["frameCount"]==end-start


if __name__=="__main__":
    receive(Path(sys.argv[1]))
