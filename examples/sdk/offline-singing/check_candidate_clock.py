"""Compare edited host jobs against independent rational tick-to-frame positions."""
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from check_stored_ticks import frame
from make_transfer import _fixture_ppq

HERE = Path(__file__).resolve().parent
LOWER, LEAD = "voice.lower", "voice.lead"


def check_receipt(out, source, answer, pin, written, first, count):
    """Independent file consumer: compare the worker selection, headers and payload digests."""
    receipt = json.loads((out/"receipt.json").read_bytes())
    order = json.loads((out/"voices.json").read_bytes())
    assert order == [LOWER, LEAD]
    expected = []
    for index, voice in enumerate(order):
        raw = (out/f"{index}.pcm").read_bytes()
        assert raw[:8] == b"OSTFPCM1" and len(raw) == 24+2*count
        assert int.from_bytes(raw[8:12], "little") == 48000
        assert int.from_bytes(raw[12:16], "little") == count
        assert int.from_bytes(raw[16:24], "little") == first
        result = answer["voices"][voice]
        expected.append(dict(voiceId=voice, **result["selection"], mode=result["reuse"]["mode"],
                             requestId=result["requestId"], packetSha256=sha256(raw).hexdigest()))
    assert receipt == dict(format="offline-cast-receipt/1", ticket=answer["ticket"],
                           sourceSha256=sha256(source.read_bytes()).hexdigest(), stateSha256=pin,
                           writtenStateSha256=written, storedProjectSha256=None, rateHz=48000,
                           startFrame=first, frameCount=count, voices=expected)
    if written is None:
        assert not (out/"state.json").exists()
    else:
        assert sha256((out/"state.json").read_bytes()).hexdigest() == written


def check_pair(root, save, host, worker, greeting, selection):
    # Give each voice a separate /s/ pickup on the same Spanish syllable.
    score = json.loads((HERE/"mixed.ostf").read_bytes())
    events = {v["voiceId"]: v["phonemeEvents"] for t in score["tracks"]
              for c in t.get("clips", []) for v in c.get("vocalPerformances", [])}
    events[LOWER][1]["duration"] = 840
    events[LOWER].insert(2, dict(events[LEAD][3], id="s.lower.2"))
    source = save("pair.ostf", score)
    digest = sha256(source.read_bytes()).hexdigest()
    moves = [dict(voiceId="voice."+name, left="a."+name+".1", right="s."+name+".2",
                  fromFrame=102000, targetFrame=target, choice="exact", toFrame=target)
             for name, target in [("lead", 103500), ("lower", 100500)]]

    def prepare(selected):
        plan = save("pair.json", dict(format="offline-boundary-selection/1",
                    sourceSha256=digest, moves=selected))
        args = [source, greeting, selection, "1", "--event-plan", plan]
        return args, host("--first-preflight", *args)

    def render(name, selected, start=99000, count=6000, omit=()):
        args, sent = prepare(selected)
        _, (review,) = worker(sent)
        assert [m["actualFrame"] for m in review["moves"]] == [m["toFrame"] for m in selected]
        window = [*args, save("pair.sent", sent), save("pair.review", review), "2", str(start), str(count)]
        job = host("--first-render", *window)
        _, (answer,) = worker(job)
        accept = [*window, save("pair.job", job)]
        for voice, event in omit:
            malformed = json.loads(json.dumps(answer))
            phones = malformed["voices"][voice]["events"]
            phones.remove(next(e for e in phones if e["eventId"] == event))
            out = root / "partial"
            host("--with-receipt", "--first-accept", *accept, save("partial.json", malformed), out,
                 refuse="invalid event plan")
            assert not out.exists()
        out = root / name
        pin = host("--with-receipt", "--first-accept", *accept, save("pair.reply", answer), out).decode().strip()
        check_receipt(out, source, answer, pin, pin, start, count)
        data = [(out/f"{i}.pcm").read_bytes() for i in range(2)]
        assert all(len(p)==24+2*count and int.from_bytes(p[16:24],"little")==start for p in data)
        if len(selected) == 2:
            restored = root / (name + "-recall")
            host(sys.executable, source, out/"state.json", pin, restored, "--preflight", "--event-plan")
            assert [(restored/f"{i}.pcm").read_bytes() for i in range(2)] == data
            print("PASS fresh two-voice recall", start, count, flush=True)
        return [p[24:] for p in data]

    lead, lower = moves
    # A stale second edit must not leave the first one in the live worker.
    _, invalid = prepare([lead, dict(lower, fromFrame=101950)])
    _, retry = prepare([lower])
    retry = dict(json.loads(retry), ticket=2)
    _, (recovered,) = worker(invalid + json.dumps(retry).encode() + b"\n", rejected_first=True)
    _, (fresh,) = worker(json.dumps(retry).encode() + b"\n")
    assert recovered == fresh and len(recovered["moves"]) == 1
    print("PASS stale second edit, same worker retry equals cold preflight", flush=True)
    single_lead = render("lead", [lead])
    single_lower = render("lower", [lower])
    pair = render("both", moves, omit=[(LOWER, lower["left"]), (LEAD, lead["right"])])
    assert pair == [single_lower[0], single_lead[1]]
    assert all(a != b for a,b in zip(single_lower, single_lead))
    assert render("reverse", moves[::-1], 100500, 3000,
                  [(LOWER, lower["right"]), (LEAD, lead["left"])]) == [p[3000:9000] for p in pair]
    # Reuse one 3000-frame review in a single worker, including positions
    # outside the saved packet. Compare against the independent longer take.
    state = root/"reverse"/"state.json"
    pin = sha256(state.read_bytes()).hexdigest()
    base = [source, state, pin, greeting]
    windows = [(103499, 3), (99000, 6000), (100499, 3), (100500, 3000), (103499, 3)]
    params = [[*base, str(i), str(first), str(count)]
              for i, (first, count) in enumerate(windows, 3)]
    jobs = [host("--prepare-seek", *args) for args in params]
    _, replies = worker(b"".join(jobs))
    exchange = save("seek.exchange", dict(jobs=[json.loads(job) for job in jobs], replies=replies))
    subprocess.run(["node", HERE/"check_reviewed_seek.mjs", state, pin, source, greeting, exchange],
                   check=True, timeout=40)
    for i, (args, job, reply, (first, count)) in enumerate(zip(params, jobs, replies, windows, strict=True)):
        out = root/f"seek-{i}"
        sent = save("seek.job", job)
        answer = save("seek.reply", reply)
        if i == 0:
            host("--accept-seek", *params[1], sent, answer, out, refuse="sent request differs")
            bad = json.loads(json.dumps(reply))
            bad["eventPlan"]["moves"][1]["toTick"] += 1
            host("--with-receipt", "--accept-seek", *args, sent, save("bad.seek", bad), out,
                 refuse="regenerated boundary timing differs")
            assert not out.exists()
        new_pin = host("--with-receipt", "--accept-seek", *args, sent, answer, out).decode().strip()
        check_receipt(out, source, reply, pin, new_pin, first, count)
        assert sha256((out/"state.json").read_bytes()).hexdigest() == new_pin
        offset = 2*(first-99000)
        for v in range(2):
            packet = (out/f"{v}.pcm").read_bytes()
            assert int.from_bytes(packet[16:24], "little") == first
            assert packet[24:] == pair[v][offset:offset+2*count]
        if i == 1:
            again = root/"recalled-seek"
            host(sys.executable, source, out/"state.json", new_pin, again, "--preflight", "--event-plan")
            for v in range(2):
                assert (again/f"{v}.pcm").read_bytes() == (out/f"{v}.pcm").read_bytes()
    # Window 3 requests the saved interval exactly, so its job can also
    # serve as the unmodified recall input with the same ticket.
    recall = [*base, params[3][4]]
    original = host("--prepare-request", *recall)
    assert json.loads(original) == json.loads(jobs[3])
    files = [save("recall.sent", original), save("recall.reply", replies[3])]
    out = root/"receipt-recall"
    assert not host("--with-receipt", "--accept-reply", *recall, *files, out)
    check_receipt(out, source, replies[3], pin, None, *windows[3])
    legacy = root/"legacy-recall"
    assert not host("--accept-reply", *recall, *files, legacy)
    assert not (legacy/"receipt.json").exists()
    for name in ("0.pcm", "1.pcm", "voices.json"):
        assert (out/name).read_bytes() == (legacy/name).read_bytes()
    host("--with-receipt", "--prepare-request", *recall, refuse="requires an acceptance command")
    print("PASS independent JSON receipts: 4 takes, 5 seeks, 1 recall, legacy output exact", flush=True)
    # Independent process consumer. Split a 96 kHz selection at a lower
    # pickup and compare the two 48 kHz files against the cold longer take.
    requests = [[*base, str(ticket), "96000", str(first), str(count)]
                for ticket,first,count in [(8,198001,2999),(9,201000,8999)]]
    lines = [host("--prepare-transport", *args) for args in requests]
    _, responses = worker(b"".join(lines))
    folders = []
    for i, (args, line, response) in enumerate(zip(requests, lines, responses, strict=True)):
        output = root/f"transport {i}"
        job = save("transport.job", line)
        reply = save("transport.reply", response)
        if not i:
            host("--accept-transport", *requests[1], job, reply, output, refuse="sent request differs")
            assert not output.exists()
        written = host("--accept-transport", *args, job, reply, output).decode().strip()
        row = json.loads((output/"receipt.json").read_bytes())
        assert row["stateSha256"] == pin and row["writtenStateSha256"] == written
        assert row["transport"] == dict(rateHz=96000,startFrame=int(args[-2]),frameCount=int(args[-1]))
        folders.append(output)
    dest = root/"joined local"
    join = ["--join-receipts",state,pin,"96000","198001","11998",dest]
    host(*join,*reversed(folders),refuse="discontinuous transport")
    assert not dest.exists()
    digest_out = host(*join,*folders).decode().strip()
    manifest = (dest/"join.json").read_bytes()
    assert sha256(manifest).hexdigest() == digest_out
    joined = json.loads(manifest)
    assert [p["ticket"] for p in joined["parts"]] == [8,9]
    assert joined["storedProjectSha256"] is None
    assert [joined["startFrame"],joined["frameCount"]] == [99000,6000]
    for i in range(2):
        pcm = (dest/f"{i}.pcm").read_bytes()
        assert pcm == (root/"both"/f"{i}.pcm").read_bytes()
        assert joined["voices"][i]["packetSha256"] == sha256(pcm).hexdigest()
    from struct import unpack
    play = [sys.executable, "-I", "-B", HERE/"read_join.py", dest, digest_out,
            "96000", "198001", "11998", root/"float local"]
    subprocess.run(play, check=True)
    playback = json.loads((play[-1]/"playback.json").read_bytes())
    assert [v["voiceId"] for v in playback["voices"]] == [LOWER, LEAD]
    for i in range(2):
        samples = unpack("<6000h", (root/"both"/f"{i}.pcm").read_bytes()[24:])
        rendered = unpack("<11998f", (play[-1]/f"{i}.f32le").read_bytes())
        assert rendered[::2] == tuple((a+b)/65536 for a,b in zip(samples,samples[1:]))
        assert rendered[1::2] == tuple(b/32768 for b in samples[1:])

    def refuse_playback(reason, index=None, value=None):
        cmd = play.copy()
        cmd[-1] = root/"unexpected float"
        if index is not None:
            cmd[index] = value
        failed = subprocess.run(cmd, capture_output=True)
        assert failed.returncode and reason.encode() in failed.stderr and not cmd[-1].exists()

    refuse_playback("join digest mismatch", 5, "0"*64)
    refuse_playback("wrong transport", 7, "198000")
    order = (dest/"voices.json").read_bytes()
    (dest/"voices.json").write_bytes(json.dumps([LEAD, LOWER]).encode())
    refuse_playback("wrong voice order")
    (dest/"voices.json").write_bytes(order)
    second = (dest/"1.pcm").read_bytes()
    (dest/"1.pcm").write_bytes(second[:-1] + bytes([second[-1]^1]))
    refuse_playback("wrong voice packet")
    (dest/"1.pcm").write_bytes(second)
    print("PASS pinned playback 2 x 11998 float32 and four refusals", flush=True)
    print("PASS external local transport and join, 96 kHz to 2 x 6000 exact", flush=True)
    for bad in ("0", "2880001"):
        host("--prepare-seek", *base, "10", "1", bad,
             refuse="invalid transport interval" if bad=="0" else "worker limits")
    assert sha256(state.read_bytes()).hexdigest() == pin
    print("PASS five reviewed seeks, two stems, new state recall and mismatched timing refused", flush=True)
    assert sha256(source.read_bytes()).hexdigest() == digest
    print("PASS two independent pickups, 2x6000, reversed 2x3000 cut and four omissions", flush=True)


def check(root):
    def save(name, obj):
        path = root / name
        path.write_bytes(obj if isinstance(obj, bytes) else json.dumps(obj).encode())
        return path

    def host(*args, refuse=None):
        result = subprocess.run(["node", HERE/"restore_cast.mjs", *args],
                                capture_output=True, timeout=40)
        if refuse:
            assert result.returncode and not result.stdout and refuse.encode() in result.stderr, result.stderr
        else:
            assert result.returncode == 0, result.stderr
        return result.stdout

    def worker(jobs=b"", *, rejected_first=False):
        data = subprocess.check_output([sys.executable, "-I", "-B", "-X", "utf8",
            HERE/"cast_worker.py", "--pin-profile", "--event-plan", "--preflight"],
            input=jobs, timeout=150)
        hello, *answers = map(json.loads, data.splitlines())
        if rejected_first:
            failed, *answers = answers
            assert failed["error"] == "missing or stale frame boundary", failed
            assert not ({"voices", "moves", "reviewSha256", "eventPlan"} & failed.keys())
        assert all("error" not in r for r in answers), answers
        return hello, answers

    hello, _ = worker()
    routes = ["extended", "compact-wide"]
    inventory = dict(ja=["s","ɯ"], en=["ɑ"], es=["s","i"], zh=["y"], fr=["ɛ"])
    policies = [dict(singerBinding=hello["routes"][r], ipaByLanguage=inventory) for r in routes]
    selection = save("routes.json", [[LOWER,routes[0]],[LEAD,routes[0]]])
    greeting = save("hello.json", hello)
    check_pair(root, save, host, worker, greeting, selection)
    library = save("library.json", policies)
    choices = save("choices.json", routes)
    # At 120 BPM and PPQ 960000 a tick lasts 1/40 frame.
    # Both half-frame ties around frame 1 belong to even frames.
    dense = json.loads((HERE/"mixed.ostf").read_bytes())
    _fixture_ppq(dense, 960000)
    path = save("dense.ostf", dense)
    batch = [str(i) for i in range(256)]
    rows = json.loads(host("--boundary-options", path, *batch))["results"]
    assert [r["targetFrame"] for r in rows] == list(range(256))
    assert [(r["exact"]["firstTick"], r["exact"]["lastTick"]) for r in rows[:3]] == [
        (0, 20), (21, 59), (60, 100)]
    host("--boundary-options", path, *batch, "256", refuse="1 to 256")
    host("--boundary-options", path, refuse="1 to 256")
    host("--boundary-options", path, "9007199254740992", refuse="outside timeline")
    print("PASS half-frame ties and batch limits", flush=True)
    for scale in (1, 1000):
        score = json.loads((HERE/"mixed.ostf").read_bytes())
        score["timeline"]["tempoChanges"] = [dict(at=t,bpm=b) for t,b in
            [(0,128),(1111,97.5),(1440,83.25),(2832,123.456),(3840,101.1)]]
        _fixture_ppq(score, 960*scale)
        source = save("source.ostf", score)
        clock = lambda tick: frame(tick*scale,score)
        # Independent rational clock. Walk adjacent ticks around known
        # anchors, including ties, tempo changes and both timeline ends.
        last = score["timeline"]["duration"]
        queries = []
        for t in (0, 1, 1111, 1440, 2760, 2790, 2832, 3840, 7680):
            for delta in (-1, 0, 1):
                target = clock(t)+delta
                if 0 <= target <= frame(last,score):
                    queries.append((target,t*scale))
        report = json.loads(host("--boundary-options",source,*(str(q) for q,_ in queries)))
        assert report["sourceSha256"]==sha256(source.read_bytes()).hexdigest()
        assert report["rateHz"]==48000 and report["ppq"]==score["ppq"]
        for (target,anchor),row in zip(queries,report["results"],strict=True):
            def span(tick):
                if not 0 <= tick <= last:
                    return None
                value = frame(tick,score)
                left = right = tick
                while left and frame(left-1,score)==value:
                    left-=1
                while right<last and frame(right+1,score)==value:
                    right+=1
                return dict(frame=value,deltaFrames=value-target,firstTick=left,lastTick=right)
            tick = anchor
            while tick and frame(tick-1,score)>=target:
                tick-=1
            while tick<last and frame(tick,score)<target:
                tick+=1
            exact = span(tick) if frame(tick,score)==target else None
            status = "off-grid" if exact is None else (
                "unique" if exact["firstTick"]==exact["lastTick"] else "ambiguous")
            assert row==dict(targetFrame=target,status=status,exact=exact,earlier=span(tick-1),
                             later=span(exact["lastTick"]+1 if exact else tick)), row
            if anchor==2790*scale and target==clock(2790)+(1 if scale==1 else 0):
                print("boundary",row,flush=True)
        for value in ("-1","0.5",str(frame(last,score)+1)):
            host("--boundary-options",source,"0",value,
                 refuse="outside timeline" if value.isdigit() else "invalid boundary frame")
        print("PASS rational boundary queries",len(queries),flush=True)
        point = dict(voiceId=LOWER,clipId="clip.lower",noteId="lower.a",curveId="curve.lower",
                     at=480*scale,expectedCents=100,cents=-20)
        pitch = dict(version=2,sourceSha256=sha256(source.read_bytes()).hexdigest(),points=[point])
        move = dict(voiceId=LEAD,left="a.lead.1",right="s.lead.2",fromFrame=clock(2760),toFrame=clock(2790))
        plan = dict(format=hello["eventPlan"],pitchEdit=pitch,moves=[move])
        path = save("plan.json",plan)
        base = [source,greeting,selection,"1","--singer-policies",library,"--event-plan",path]
        batch = [*base,LOWER,choices]
        if scale==1000:
            assert frame(2790*scale+1,score)==clock(2790)
            save("plan.json", dict(format="offline-boundary-selection/1",
                sourceSha256=report["sourceSha256"],
                moves=[dict(move, targetFrame=move["toFrame"], choice="exact")]))
            host("--first-preflight", *base, refuse="ambiguous boundary tick")
            save("plan.json", plan)
            host("--first-candidates",*batch,refuse="ambiguous boundary tick")
            host("--first-preflight",*base,refuse="ambiguous boundary tick")
            del plan["moves"]
        else:
            save("plan.json",dict(plan,moves=[dict(move,toFrame=clock(2790)+1)]))
            host("--first-candidates",*batch,refuse="no exact tick")
            # The host explicitly selects the earlier candidate for the batch.
            options = json.loads(host("--boundary-options", source, str(clock(2790)+1)))["results"][0]
            assert options["status"] == "off-grid"
            move["toFrame"] = options["earlier"]["frame"]
            # A move-only selection must have its own freshness guard even
            # when changing a later tempo leaves the selected frame intact.
            choice = dict(move, targetFrame=clock(2790)+1, choice="earlier")
            bound = dict(format="offline-boundary-selection/1",
                         sourceSha256=report["sourceSha256"], moves=[choice])
            save("plan.json", bound)
            changed = json.loads(source.read_bytes())
            changed["timeline"]["tempoChanges"][-1]["bpm"] = 99
            assert frame(2790, changed) == move["toFrame"]
            stale = save("changed.ostf", changed)
            for mode, args in [("--first-preflight", base), ("--first-candidates", batch)]:
                host(mode, stale, *args[1:], refuse="stale boundary selection")
            # A stale plan must fail before reading any archived receipt or
            # creating output, including when revisiting a reviewed take.
            missing = root / "unused.json"
            for mode, tail in [
                ("--first-compare", [LOWER, choices, missing, missing]),
                ("--first-check", [missing, missing]),
                ("--first-render", [missing, missing, "2", "0", "100"]),
                ("--first-accept", [missing, missing, "2", "0", "100", missing, missing, root/"stale"])]:
                host(mode, stale, *base[1:], *tail, refuse="stale boundary selection")
            assert not (root/"stale").exists()
            direct = json.loads(host("--first-preflight", *base))
            assert direct["eventPlan"] == dict(format=hello["eventPlan"], moves=[move])
            exact = dict(choice, targetFrame=move["toFrame"], choice="exact")
            save("plan.json", dict(bound, moves=[exact]))
            assert json.loads(host("--first-preflight", *base)) == direct
            for patch, reason in [
                (dict(choice="later"), "choice mismatch"),
                (dict(choice="exact"), "choice mismatch"),
                (dict(choice="earlier", targetFrame=0), "choice mismatch"),
                (dict(choice="nearest"), "invalid boundary choice"),
                (dict(toTick=2791), "invalid boundary choice")]:
                save("plan.json", dict(bound, moves=[choice, dict(choice, **patch)]))
                host("--first-candidates", *batch, refuse=reason)
            plan = dict(bound, pitchEdit=pitch)
            print("PASS bound selection, stale tempo and invalid choices", flush=True)
        save("plan.json",plan)
        jobs = host("--first-candidates",*batch)
        current, reports = worker(jobs)
        assert current==hello and len(reports)==2
        sent = save("sent.jsonl",jobs)
        replies = save("reports.jsonl",b"".join(json.dumps(r).encode()+b"\n" for r in reports))
        results = json.loads(host("--first-compare",*batch,sent,replies))["results"]
        for row in results:
            assert row["supported"]
            timing = row["timing"]
            assert timing["pitchEdit"]["points"][0]["pointFrame"]==clock(1440)
            if scale==1:
                assert timing["moves"][0]["toTick"]==2790
                assert timing["moves"][0]["actualFrame"]==clock(2790)
        first, count = clock(1440)-1000, 54000
        def audition(name, args, job, review):
            request = save("request.json",job)
            report = save("report.json",review)
            window = [*args,request,report,str(review["ticket"]+2),str(first),str(count)]
            render = host("--first-render",*window)
            _, (answer,) = worker(render)
            out = root / name
            host("--first-accept",*window,save("job.json",render),save("reply.json",answer),out)
            packets = [(out/f"{i}.pcm").read_bytes() for i in range(2)]
            assert all(len(b)==24+2*count and int.from_bytes(b[16:24],"little")==first for b in packets)
            assert packets[0]!=packets[1]
            return packets

        selected = jobs.splitlines()[0]
        packets = audition(str(scale),base,selected,reports[0])
        # /5 includes pitch receipts and singer language policies. The pitch
        # point is 1000 frames into the original take at both resolutions.
        state = root / str(scale) / "state.json"
        pin = sha256(state.read_bytes()).hexdigest()
        args = [source, state, pin, greeting, "11", str(first+900), "201"]
        seek = host("--prepare-seek", *args)
        assert json.loads(seek)["languagePolicies"] == json.loads(selected)["languagePolicies"]
        _, (result,) = worker(seek)
        dest = root / f"pitch-cut-{scale}"
        sent = save("seek.json", seek)
        wrong = json.loads(json.dumps(result))
        wrong["eventPlan"]["pitchEdit"]["points"][0]["pointFrame"] += 1
        host("--accept-seek", *args, sent, save("wrong.json", wrong), dest,
             refuse="pitch")
        assert not dest.exists()
        host("--accept-seek", *args, sent, save("result.json", result), dest)
        for i, original in enumerate(packets):
            assert (dest/f"{i}.pcm").read_bytes()[24:] == original[24+1800:24+2202]
        print("PASS pitch seek 201 frames", score["ppq"], flush=True)
        forged = json.loads(json.dumps(reports[0]))
        forged["pitchEdit"]["points"][0]["pointFrame"]+=1
        host("--first-check",*base,save("sent.json",selected),save("bad.json",forged),
             refuse="differs from score clock")
        if scale==1:
            pitch_only = [*base]
            pitch_only[3]="4"
            save("plan.json",dict(format=hello["eventPlan"],pitchEdit=pitch))
            job = host("--first-preflight",*pitch_only)
            _, (review,) = worker(job)
            baseline = audition("pitch",pitch_only,job,review)
            assert packets[0]==baseline[0] and packets[1]!=baseline[1]
            # Choose the later neighbor separately, with a fresh preflight.
            later = options["later"]
            assert later["firstTick"] == later["lastTick"] == 2791
            save("plan.json", dict(plan, moves=[dict(choice, choice="later", toFrame=later["frame"])]))
            alternate = [*base]
            alternate[3] = "7"
            job = host("--first-preflight", *alternate)
            _, (review,) = worker(job)
            assert review["moves"][0]["toTick"] == 2791
            assert review["moves"][0]["actualFrame"] == later["frame"]
            other = audition("later", alternate, job, review)
            assert other[0] == packets[0] and other[1] != packets[1]
            print("PASS selected neighbors", move["toFrame"], later["frame"], flush=True)
        else:
            assert baseline==packets
        print("PASS",score["ppq"],clock(1440),clock(2760),clock(2790),flush=True)


def check_playback_phase():
    """Fractional offsets at both ends and the upper transport clock limit."""
    from struct import pack
    from read_join import blocks

    for hz in (44100, 48000, 96000):
        for count in (1, 1031):
            for first in (0, 1, 2147483647 * hz - count):
                begin = first * 48000 // hz
                end = ((first + count - 1) * 48000 + hz - 1) // hz + 1
                samples = [(-32768, 32767, -1, 0)[i % 4] for i in range(end - begin)]
                packet = pack("<8sIIQ", b"OSTFPCM1", 48000, len(samples), begin)
                packet += pack(f"<{len(samples)}h", *samples)
                expected = []
                for at in range(first, first + count):
                    k, r = divmod(at * 48000, hz)
                    left = samples[k - begin]
                    right = samples[k - begin + 1] if r else left
                    expected.append((left * (hz - r) + right * r) / (32768 * hz))
                for size in (1, 257, 512):
                    pcm = b"".join(blocks(packet, begin, hz, first, count, size))
                    assert pcm == pack(f"<{count}f", *expected)
    print("PASS 18 playback windows x 3 block sizes", flush=True)


if __name__=="__main__":
    check_playback_phase()
    with TemporaryDirectory() as folder:
        check(Path(folder))
