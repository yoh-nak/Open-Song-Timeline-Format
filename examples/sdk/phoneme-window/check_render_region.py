"""Run after check_lip_join.py. No DAW or installed voicebank required."""
from pathlib import Path
import sys
from unittest.mock import patch
from check_lip_join import HOST, previous
import render_region as host


def check(root):
    folder = root/"extended"
    cmd = [sys.executable, "-B", str(HOST/"continuous.py"), "--singer", "extended"]
    opts = "--glottal --bilabial --brief-lip --phrase-dynamics --vowel-entry --rest-entry --phrase-air --lip-join"
    routes = {"voice.lead":cmd+opts.split(), "voice.lower":cmd}
    expected = [previous(folder,i) for i in range(2)]
    pin = expected[0][0]["sourceSha256"]
    def refuse(message, *args):
        try:
            host.render_region(folder,*args)
        except ValueError as error:
            assert message in str(error),error
        else:
            raise AssertionError(message)
    with patch.object(host,"exchange",side_effect=AssertionError):
        for a,b in ((True,3),(23000,23000),(23001,23000),(23000,23000.5),(22999,24000),(252480,252481)):
            refuse("frame interval" if type(a)!=int or type(b)!=int or b<=a else "outside",pin,routes,a,b)
        refuse("route",pin,{},107125,107800)
        refuse("source","0"*64,routes,107125,107800)
    refuse("capabilities",pin,dict.fromkeys(routes,cmd),107125,107800)
    for a,b in ((107125,107800),(107999,108001),(252000,252480),(23000,23001)):
        result = host.render_region(folder,pin,routes,a,b)
        assert result["pcm"] == dict(expected[0][0]["pcm"],startFrame=a,frameCount=b-a)
        for job,pcm,_ in expected:
            stem = result["stems"][job["voice"]["id"]]
            assert stem["audio"] == pcm[2*(a-23000):2*(b-23000)]
            assert len(stem["audio"]) == 2*(b-a)
        print(a,b,[v["renderStartFrame"] for v in result["stems"].values()],flush=True)
        if a==107125:
            assert result["stems"]["voice.lead"]["renderStartFrame"]==107000
    exchange = host.exchange
    def corrupt(command,job):
        answer = exchange(command,job)
        if job["operation"]=="render":
            import base64
            buf = bytearray(base64.b64decode(answer["audio"]))
            buf[-1] ^= 1
            answer["audio"] = base64.b64encode(buf).decode()
        return answer
    with patch.object(host,"exchange",corrupt):
        refuse("differs",pin,routes,107125,107800)
    print("PASS",flush=True)


if __name__=="__main__":
    check(Path(sys.argv[1]))
