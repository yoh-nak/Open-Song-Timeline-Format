"""Compare DAW interval receipts with an independent rational sample clock."""
from fractions import Fraction
import json
from math import ceil, floor
from pathlib import Path
import subprocess


def check():
    rows = []
    for hz in (44100, 48000, 96000):
        for first in (*range(150), 71999, (2**31 - 2)*hz + 1):
            for count in (1, 2, 6, 201, 2000):
                left = floor(Fraction(first * 48000, hz))
                last = ceil(Fraction((first + count - 1) * 48000, hz))
                rows.append([hz, first, count, left, last - left + 1])

    script = """
import assert from "node:assert/strict";
import {readFileSync} from "node:fs";
import {withTransportInterval} from "./cast_receiver.mjs";
const rows=JSON.parse(readFileSync(0, "utf8"));
for (const [rateHz,startFrame,frameCount,first,count] of rows) {
  const pcm=Object.freeze({rateHz:48000,startFrame:first,frameCount:count});
  const args=[rateHz,startFrame,frameCount];
  const receipt=withTransportInterval(pcm,...args);
  assert.deepEqual(receipt,{...pcm,transport:{rateHz,startFrame,frameCount}});
  for (const wrong of [{startFrame:first+1},{frameCount:count+1},{rateHz:96000}])
    assert.throws(()=>withTransportInterval({...pcm,...wrong},...args),/transport differs/);
}
console.log("PASS rational transport receipts",rows.length,"intervals",rows.length*3,"mismatches");
"""
    subprocess.run(["node", "--input-type=module", "-e", script],
                   input=json.dumps(rows).encode(), check=True,
                   cwd=Path(__file__).resolve().parent, timeout=30)


if __name__ == "__main__":
    check()
