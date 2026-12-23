# SPDX-License-Identifier: MIT
"""Replay a stored provider bass with a local melody. No network or model required."""
from base64 import b64encode
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from ensemble_infill import example
from retry_part import call, new_part
from test_staged import USE

PROVIDER = dict(id="fixture.ai", version="2", model="offline-example", allowedUses=[USE])


def mixed_inputs():
    source, q, session, results = example()
    local = results["ab"]["selected"]
    settings = session.candidate(local["bass"])["request"]["input"]["settings"]
    settings.update(seed=7, prompt="Use the fifth")

    def response(wire):
        request = json.loads(wire)["input"]
        return [dict(start=w["start"], velocity=88, indices=[2]*len(w["spans"]))
                for w in request["windows"]]

    bass = session.offer("bass", settings, provider=PROVIDER, generate=response)
    mixed = dict(local, bass=bass["id"])
    expected = session.preflight_parts(source,q["revision"],USE,
                                       {role:mixed[role] for role in q["parts"]})
    selections = dict(local=local, mixed=mixed)
    records = {cid:session.export_record(cid).decode("ascii")
               for ids in selections.values() for cid in ids.values()}
    return dict(source=b64encode(source).decode(),context=q,selections=selections,records=records), expected


def reopen(path, data):
    saved = call(path,"save",data=data)
    replacement = new_part(path,saved,"mixed","melody",4)
    staged = call(path,"stage-part",USE,saved["version"],"mixed","melody",data=replacement)
    review = call(path,"recall",USE,staged["version"],"variation","0","mixed")
    origins = call(path,"origins",USE,"recalled")
    diff = call(path,"compare",USE,"current","recalled")
    applied = call(path,"apply",USE,review["version"],"recalled",diff["right"])
    undone = call(path,"undo",USE,applied["version"])
    return origins, diff, applied, undone


if __name__ == "__main__":
    with TemporaryDirectory() as folder:
        data, expected = mixed_inputs()
        origins, diff, applied, undone = reopen(Path(folder)/"mixed.sqlite",data)
        for role in data["context"]["parts"]:
            item = origins["stages"][role]
            print(role, item["provider"], item["seed"], item["useSource"])
        print("Exact result", applied["sha256"] == expected["resultSha256"])
        print("Exact Undo", undone["score"] == data["source"])
