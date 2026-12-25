"""Exercise a Node reader with a real blocked duet and independently retained host choices."""
from copy import deepcopy
from check_formant_bank import BANK, fixture, selection, render
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

import negotiate


def check(root):
    root.mkdir(parents=True,exist_ok=True)
    source, edits = fixture()
    score = root/"duet.ostf"
    score.open("xb").write(source)
    small = json.loads(BANK.read_bytes())
    for vowel in "ɯɑyɛ":
        del small["vowelsHz"][vowel]
    bank = root/"limited.json"
    raw = json.dumps(small).encode()
    bank.write_bytes(raw)
    options = selection(bank,sha256(raw).hexdigest())
    bindings = deepcopy(options["singer_bindings"])
    edits["boundaries"]["moves"][0].update(left="s.lead",right="a.lead",fromTick=960,toTick=984)

    def read(packet, valid=True):
        result = subprocess.run(["node",str(Path(__file__).with_name("read_issues.mjs")),str(score)],
                                input=json.dumps(packet).encode(),capture_output=True,timeout=15)
        if valid:
            assert result.returncode == 0, result.stderr
            return json.loads(result.stdout)
        assert result.returncode == 2 and result.stderr.startswith(b"Invalid diagnostic:") and not result.stdout

    for name, changes in (("original",{}),("moved",edits)):
        packet = dict(startFrame=12000,bindings=bindings,
                      moves=deepcopy(changes.get("boundaries",{}).get("moves",[])))
        try:
            render(source,root/"denied",**options,**changes,start_frame=12000,pitch_plan=True)
        except negotiate.UnsupportedPhonemes as exc:
            packet.update(audit=exc.notation,report=exc.report)
        else:
            raise AssertionError("missing inventory not reported")
        assert not (root/"denied").exists()
        rows = read(packet)
        assert [(x["language"],x["symbol"],x["ipa"]) for x in rows] == [
            ("ja","M","ɯ"),("en","A","ɑ"),("zh","y","y"),("fr","E","ɛ")]
        assert [(x["startFrame"],x["endFrame"]) for x in rows] == [
            (24600 if changes else 24000,60000),(60000,102000),(156000,204000),(204000,252000)]
        assert rows[0]["sourceFrame"] == 24000 and rows[0]["offsetFrames"] == (12600 if changes else 12000)
        assert all(x["voiceId"]=="voice.lead" for x in rows)
        for suffix,item in (("input",packet),("rows",rows)):
            (root/f"{name}.{suffix}.json").write_bytes(json.dumps(item,ensure_ascii=False,indent=2).encode())
        print(name,len(rows),rows[0]["offsetFrames"],flush=True)

    cases = [
        ("audit/sourceSha256","0"*64),("report/sourceSha256","1"*64),
        ("audit/diagnostics/0/symbol","A"),("audit/diagnostics/0/ipa","u"),
        ("audit/diagnostics/0/voiceId","voice.lower"),("audit/eventLinks/voice.lead/1/startFrame",24601),
        ("report/voices/0/phonemeIssues/0/events/0/endFrame",59999),
        ("report/voices/0/phonemeIssues/0/events/0/noteId","lower.a"),
        ("report/voices/0/phonemeIssues/0/pronunciation","す"),
        ("report/voices/0/phonemeIssues/0/language","en"),
        ("report/voices/0/singerBinding/voicebank/version","2"),
        ("moves/0/toTick",985),("startFrame",0),("audit/diagnostics",[])]
    for path,value in cases:
        changed = deepcopy(packet)
        target = changed
        *keys,last = path.split("/")
        for key in keys:
            target = target[int(key) if key.isdigit() else key]
        assert target[last] != value
        target[last] = value
        read(changed,False)
    # Matching copies are insufficient when both use the wrong clock.
    drift = deepcopy(packet)
    drift["audit"]["eventLinks"]["voice.lead"][1]["endFrame"] += 1
    drift["report"]["voices"][0]["phonemeIssues"][0]["events"][0]["endFrame"] += 1
    read(drift,False)
    print(len(cases)+1,"inconsistent packets rejected")


if __name__ == "__main__":
    if len(sys.argv)==2:
        check(Path(sys.argv[1]))
    else:
        with TemporaryDirectory() as tmp:
            check(Path(tmp))
