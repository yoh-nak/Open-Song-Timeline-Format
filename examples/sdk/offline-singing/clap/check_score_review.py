"""Run with sdk/python/src on PYTHONPATH. Use an OSTF fixture and DC markers only."""
from hashlib import sha256
from pathlib import Path
import json
import struct
import sys
from tempfile import TemporaryDirectory
from unittest.mock import patch

from receive_windows import LoopTakes


def check_preflight(score, policy, review):
    from negotiate import run

    engine = Path(__file__).resolve().parents[1] / "continuous.py"
    command = [sys.executable, "-B", str(engine), "--singer", "extended"]
    with TemporaryDirectory() as root:
        dest = Path(root) / "unused"
        plans = run(score, dest, command, inspect_only=True, ipa_choices=policy)
        assert not dest.exists()
    expected = [dict(change,voiceId=plan["voiceId"]) for plan in plans
                for change in plan.get("timingChanges", [])]
    actual = [{k:v for k,v in change.items() if k != "sourceFrames"}
              for change in review["timingChanges"]]
    assert actual == expected and actual
    print("PASS engine preflight",len(actual),"timing changes")


def marker_player(rate, start, size, loop_start, loop_end, revision=1):
    lead, lower = "voice.lead", "voice.lower"
    tracks = dict(startFrame=start, frameCount=size, rateHz=rate, format="f32le",
                  stems={v: struct.pack("<f", .25)*size for v in (lead,lower)})
    player = LoopTakes(tracks, revision=0, loop_start=loop_start, loop_end=loop_end)

    def loader(**spec):
        j = int(spec["publication_id"])
        a,b = ((0,100),(100,size))[j]
        patch_bytes = struct.pack("<f", j*.5)*(b-a)
        return [(lead,start+a,start+b)], lambda *args: [(lead,4*a,patch_bytes,0)]

    with patch.object(player,"_edit_loader",loader):
        complete = player.begin_edits(revision=revision, base_revision=0, review_limit=0,
                                      edits=[dict(publication_id=str(j)) for j in range(2)])
        assert all(fn(None,None,None) for fn in complete)

    return player


def check_symbol_span(prepare, frames):
    selector = dict(voiceId="voice.lead",unitId="unit.sa",symbolIndex=1,occurrence=0)
    _, onset, second, third, end = frames
    full = prepare(symbol_span=selector)
    span = full["span"]
    assert (span["startFrame"],span["endFrame"]) == (onset,end)
    assert span["frameCount"] == end-onset and span["symbol"] == "a"
    assert [p["eventId"] for p in span["parts"]] == ["held.0","held.1","held.2"]
    assert [p["noteId"] for p in span["visibleParts"]] == ["lead.0","lead.1","lead.2"]
    assert span["offset"] == onset-frames[0]+11
    for part in reversed(span["visibleParts"]):
        block = full["readSpan"](offset=part["offset"],count=part["frameCount"])
        parent = full["read"](offset=span["offset"]+part["offset"],count=part["frameCount"])
        assert block == parent and "preview" in block
    clipped = prepare(cues=None,symbol_span=selector,start_frame=second-3,frame_count=11)
    row = clipped["span"]
    assert row["parts"] == span["parts"] and clipped["switches"] == ()
    assert (row["visibleStartFrame"],row["visibleEndFrame"]) == (second-3,second+8)
    assert row["visibleParts"] == [dict(noteId="lead.0",eventId="held.0",offset=0,frameCount=3),
                                    dict(noteId="lead.1",eventId="held.1",offset=3,frameCount=8)]
    row["offset"] = 100
    row["frameCount"] = 1000
    block = clipped["readSpan"](offset=3,count=8)
    assert block["startFrame"] == second and "preview" not in block
    assert clipped["readSpan"](offset=0,count=11) == clipped["read"](offset=0,count=11)
    assert block == clipped["read"](offset=3,count=8)
    for off,n in ((0,12),(-1,1),(3,9),(11,1),(0,0),(True,1)):
        try:
            clipped["readSpan"](offset=off,count=n)
        except ValueError:
            continue
        raise AssertionError("span overread")

    period = third-onset
    for visit,(pos,n,offset) in enumerate(((third-2,2,0),(onset,period,2),(onset,7,period+2))):
        loop = prepare(cues=None,symbol_span=dict(selector,occurrence=visit),
                       looped=True,start_frame=third-2,frame_count=period+9)
        row = loop["span"]
        assert (row["visibleStartFrame"],row["frameCount"],row["offset"]) == (pos,n,offset)
        assert loop["readSpan"](offset=0,count=n)["startFrame"] == pos
    for opts in (dict(start_frame=end,frame_count=1),dict(start_frame=onset-1,frame_count=1),
                 dict(symbol_span=dict(selector,occurrence=1)),dict(symbol_span=dict(selector,symbolIndex=2)),
                 dict(symbol_span=dict(selector,occurrence=False)),dict(symbol_span=dict(selector,noteId="lead.0"))):
        try:
            prepare(**{**dict(cues=None,symbol_span=selector),**opts})
        except ValueError:
            continue
        raise AssertionError(opts)
    return full["readSpan"]


def check_pitch(prepare, score, frames, rate):
    _, first, second, third, end = frames
    lead, lower = "voice.lead", "voice.lower"
    selector = dict(voiceId=lead,unitId="unit.sa",symbolIndex=1,occurrence=0)
    args = dict(cues=None,symbol_span=selector,voice_ids=[lead,lower])
    read = prepare(**args)["readSpan"]
    block = read(offset=second-first-3,count=11,include_pitch=True)
    enriched = read(offset=second-first-3,count=11,include_lyrics=True)
    lyric = enriched.pop("lyrics")[lead]
    assert enriched == block
    assert [(r["noteId"],r["eventId"],r["offset"],r["frameCount"]) for r in lyric["selectedPhonemes"]] == [
        ("lead.0","held.0",0,3),("lead.1","held.1",3,8)]
    assert len(lyric["units"]) == 1
    data = block.pop("pitch")
    assert block == read(offset=second-first-3,count=11)
    assert [(p["noteId"],p["midi"],p["offset"],p["points"][0]["cents"]) for p in data[lead]] == [
        ("lead.0",62,0,0),("lead.1",65,3,50)]
    assert all(p["curveId"] is None and p["points"][0]["cents"] == 0 for p in data[lower])
    assert data[lower]
    assert data[lead][0]["points"][-1]["frame"] == second-1
    assert read(offset=third-first,count=1,include_pitch=True)["pitch"][lead][0]["points"] == [
        dict(frame=third,cents=-25)]
    try:
        read(offset=0,count=1,include_pitch=1)
    except ValueError:
        pass
    else:
        raise AssertionError("invalid pitch option")

    doc = json.loads(score)
    curves = doc["tracks"][0]["clips"][0]["vocalPerformances"][0]["pitchCurves"]
    curves[0].update(interpolation="linear", points=[dict(at=0,value=0),dict(at=960,value=100)])
    curves[1]["points"].append(dict(at=1440,value=-20))
    def changed(**opts):
        raw = json.dumps(doc).encode()
        return prepare(score=raw,source_sha256=sha256(raw).hexdigest(),**args,**opts)["readSpan"]

    tempo = rate*3//4
    step = rate*7//4
    clip = changed(start_frame=tempo-13,frame_count=step-tempo+27)
    pitch = clip(offset=0,count=step-tempo+27,include_pitch=True)["pitch"][lead]
    line, stairs = pitch
    assert line["curveId"] == "curve.0" and line["interpolation"] == "linear"
    assert [p["frame"] for p in line["points"]] == [tempo-13,tempo,second-1]
    assert line["points"][1]["cents"] == 50
    assert stairs["interpolation"] == "step" and stairs["points"] == [
        dict(frame=second,cents=50),dict(frame=step,cents=-20),dict(frame=step+13,cents=-20)]
    for pos in (step,step-1,second,second-1,tempo+1,tempo,tempo-1,tempo-13):
        sample = clip(offset=pos-tempo+13,count=1,include_pitch=True)["pitch"][lead][0]["points"]
        if pos < tempo:
            cents = 50*(pos-first)/(tempo-first)
        elif pos < second:
            cents = 50+50*(pos-tempo)/(second-tempo)
        else:
            cents = 50 if pos < step else -20
        assert sample == [dict(frame=pos,cents=cents)]
    selector["occurrence"] = 1
    loop = changed(looped=True,start_frame=third-1,frame_count=third-first+1)
    assert loop(offset=tempo-first,count=1,include_pitch=True)["pitch"][lead][0]["points"] == [
        dict(frame=tempo,cents=50)]
    selector["occurrence"] = 0
    curves.append(dict(curves[0],id="another"))
    from ostf_sdk import SdkError
    try:
        changed()
    except SdkError as exc:
        assert "pitchCurves/targetNoteId" in str(exc)
    else:
        raise AssertionError("duplicate pitch curve")
    print("PASS pitch",rate,tempo,step)


def check_loop_pitch(rate, score, gate):
    # A marker step coincides with the MIDI 62 -> 65 boundary. The loop spans both notes.
    left, right = gate-3, gate+4
    pin = sha256(score).hexdigest()
    def prepare(start, count, looped=True, bounds=(left,right)):
        player = marker_player(rate,gate-100,200,*bounds)
        cue = dict(voiceId="voice.lead",kind="note",id="lead.1",edge="start",occurrence=0,length=2)
        result = player.prepare_score_review(score=score,source_sha256=pin,revision=1,rate_hz=rate,
                                             start_frame=start,frame_count=count,looped=looped,cues=[cue])
        return player,result["read"]

    for start,looped in ((gate-6,True),(gate+2,True),(right,True),(gate-6,False)):
        player,read = prepare(start,47,looped)
        frames = []
        cursor = start
        for _ in range(48):
            if looped and cursor == right:
                cursor = left
            frames.append(cursor)
            cursor += 1
        for offset,count in ((0,47),(12,1),(7,29),(2,14),(39,8),(0,3)):
            block = read(offset=offset,count=count,include_pitch=True)
            runs = block.pop("pitchRuns")
            assert block == read(offset=offset,count=count)
            assert block["nextFrame"] == frames[offset+count]
            assert 1 <= len(runs) <= 3
            json.dumps(runs,allow_nan=False)
            pos = 0
            for run in runs:
                assert run["offset"] == pos
                assert list(run["pitch"]) == ["voice.lead","voice.lower"]
                for _ in range(run["repeatCount"]):
                    for i in range(run["frameCount"]):
                        f = frames[offset+pos+i]
                        assert run["startFrame"]+i == f
                        part, = [p for p in run["pitch"]["voice.lead"] if p["startFrame"] <= f < p["endFrame"]]
                        assert part["offset"] == part["startFrame"]-run["startFrame"]
                        assert part["midi"] == (62 if f < gate else 65)
                        assert part["points"][0]["cents"] == (0 if f < gate else 50)
                        x, = struct.unpack_from("<f",block["held"]["voice.lead"],4*(pos+i))
                        assert (x > 0) == (f >= gate)
                    pos += run["frameCount"]
            assert pos == count
        assert player.resolve_review(revision=1,approve=False)
        assert read(offset=0,count=1,include_pitch=True) is None

    _,read = prepare(gate,8192,bounds=(gate,gate+1))
    run, = read(offset=0,count=8192,include_lyrics=True)["pitchRuns"]
    assert run["lyrics"]["voice.lead"]["phonemes"][0]["noteId"] == "lead.1"
    assert (run["frameCount"],run["repeatCount"]) == (1,8192)
    # Linear bend split at the tempo change, including a seek into a later cycle.
    doc = json.loads(score)
    curve = doc["tracks"][0]["clips"][0]["vocalPerformances"][0]["pitchCurves"][0]
    curve.update(interpolation="linear",points=[dict(at=0,value=0),dict(at=960,value=100)])
    raw = json.dumps(doc).encode()
    tempo = rate*3//4
    player = marker_player(rate,tempo-100,200,tempo-4,tempo+5)
    selected = dict(kind="note",voiceId="voice.lead",id="lead.0",edge="start",occurrence=0,length=3)
    # The first gate is in the one-time lead-in.
    plan = player.prepare_score_review(score=raw,source_sha256=sha256(raw).hexdigest(),
                                        revision=1,rate_hz=rate,start_frame=rate//2,
                                        frame_count=tempo-rate//2+60,looped=True,cues=[selected])
    read = plan["read"]
    offset = tempo-rate//2+9
    block = read(offset=offset,count=23,include_pitch=True)
    assert block["startFrame"] == tempo
    assert [r["repeatCount"] for r in block["pitchRuns"]] == [1,2]
    for run in block["pitchRuns"]:
        part, = run["pitch"]["voice.lead"]
        for pt in part["points"]:
            delta = pt["frame"]-tempo
            expected = 50+50*delta/(rate//4 if delta < 0 else rate//2)
            assert abs(pt["cents"]-expected) < 1e-10
    import receive_windows
    project = receive_windows._pitch_window
    def expire(*args):
        result = project(*args)
        player.resolve_review(revision=1,approve=True)
        return result
    with patch.object(receive_windows,"_pitch_window",side_effect=expire):
        assert read(offset=offset,count=1,include_pitch=True) is None
    print("PASS loop pitch",rate,"marker, 8192 wraps, linear bend, approval race")


def check_melisma(rate):
    root = Path(__file__).resolve().parents[1]
    score = (root / "melisma.ostf").read_bytes()
    policy = (root / "melisma.json").read_bytes()
    frames = [round(rate*7/16), rate//2, rate*5//4, rate*9//4, rate*13//4]
    start = frames[0]-11
    size = frames[-1]-start+8
    player = marker_player(rate, start, size, frames[1], frames[3])
    def cue(note, index=1):
        return dict(kind="selectedSymbol",voiceId="voice.lead",unitId="unit.sa",
                    noteId=f"lead.{note}",symbolIndex=index,edge="start",occurrence=0,length=5)

    cues = [cue(0,0),cue(0),cue(1),cue(2)]
    def prepare(data=policy, **opts):
        args = dict(score=score,source_sha256=sha256(score).hexdigest(),revision=1,rate_hz=rate,
                    ipa_choices=data,ipa_choices_sha256=sha256(data).hexdigest(),cues=cues,
                    start_frame=start,frame_count=size,voice_ids=["voice.lead"])
        return player.prepare_score_review(**{**args,**opts})

    result = prepare()
    assert result["switches"] == tuple((f-start,5) for f in frames[:-1])
    rows = result["resolvedSymbols"]
    assert [r["eventId"] for r in rows] == ["attack","held.0","held.1","held.2"]
    assert [r["symbol"] for r in rows] == ["s","a","a","a"]
    assert [r["noteId"] for r in rows] == [c["noteId"] for c in cues]
    for i,row in enumerate(rows):
        assert row["cueIndex"] == i and row["symbolIndex"] == cues[i]["symbolIndex"]
        assert (row["startFrame"],row["endFrame"]) == tuple(frames[i:i+2])
        block = result["read"](offset=frames[i]-start,count=5)
        assert block["startFrame"] == frames[i]
        sides = ("active","held") if i%2 == 0 else ("held","active")
        buf = block["preview"]["voice.lead"]
        assert buf[:4] == block[sides[0]]["voice.lead"][:4]
        assert buf[-4:] == block[sides[1]]["voice.lead"][-4:]
    if rate == 48000 and "--preflight" in sys.argv:
        check_preflight(score,policy,result)

    # A new plugin export may regenerate event IDs without changing the assignment.
    config = json.loads(policy)
    timing = config["choices"][0]["timing"]
    timing["eventIds"][2] = "renamed"
    renamed = prepare(json.dumps(config).encode())
    assert renamed["resolvedSymbols"][2]["eventId"] == "renamed"
    assert renamed["switches"] == result["switches"]
    mixed = prepare(cues=[dict(kind="note",voiceId="voice.lead",id="lead.0",edge="start",
                                occurrence=0,length=5),dict(cue(1),edge="end")])
    assert mixed["resolvedSymbols"][0]["cueIndex"] == 1
    assert mixed["switches"][1] == (frames[3]-start,5)
    loop = prepare(start_frame=frames[3]-7,looped=True,cues=[dict(cue(0),occurrence=1)])
    assert loop["switches"] == ((7+frames[3]-frames[1],5),)
    for bad in (cue(1,0),cue(3),cue(1,True),cue(1,-1),dict(cue(1),unitId="wrong"),
                dict(cue(1),voiceId="voice.lower"),dict(cue(1),id="held.1")):
        try:
            prepare(cues=[bad])
        except ValueError as exc:
            assert "review symbol" in str(exc)
        else:
            raise AssertionError(bad)
    timing["noteIds"][2] = "lead.0"
    try:
        prepare(json.dumps(config).encode())
    except ValueError as exc:
        assert "continuation" in str(exc)
    else:
        raise AssertionError("invalid ownership accepted")
    check_loop_pitch(rate, score, frames[2])
    check_pitch(prepare, score, frames, rate)
    read_span = check_symbol_span(prepare, frames)
    assert player.resolve_review(revision=1,approve=True)
    assert read_span(offset=0,count=1) is None
    print("PASS melisma cues and spans",rate,frames)


def check_origins(root, rate, caps, pins):
    lead, lower = "voice.lead", "voice.lower"
    score = (root/"variants.ostf").read_bytes()
    timing = (root/"timing.json").read_bytes()
    onset, boundary, end = rate//2, round(rate*9/16), rate*5//4
    pre = round(rate*7/16)

    def inspect(raw, policy, voice, gate, event):
        player = marker_player(rate,gate-100,200,gate-2,gate+3)
        limits = {voice:dict(singerBinding=pins[voice],ipaByLanguage={"ja":["e"]})}
        cue = dict(voiceId=voice,kind="selectedPhoneme",id=event,edge="start",occurrence=0,length=2)
        plan = player.prepare_score_review(score=raw,source_sha256=sha256(raw).hexdigest(),
            ipa_choices=policy,ipa_choices_sha256=sha256(policy).hexdigest(),revision=1,rate_hz=rate,
            start_frame=pre,frame_count=gate-pre+11,looped=True,cues=[cue],voice_ids=[voice],
            singer_caps={voice:caps[voice]},singer_bindings={voice:pins[voice]},language_policies=limits)
        report = plan["singerReview"][voice]
        issue, = [i for i in report["phonemeIssues"] if i["unitId"] == "unit.sa"]
        assert all(e["sourceEventId"] is None for e in issue["events"])
        def read(delta,count):
            block = plan["read"](offset=gate-pre+delta,count=count,include_issues=True)
            json.dumps(block["pitchRuns"],allow_nan=False)
            for run in block["pitchRuns"]:
                assert run["offers"][voice]["unit.sa"] == dict(
                    language="ja",selectionId=None,alternatives=[],noAlternativeReason="explicit-timing")
            return [run["issues"][voice] for run in block["pitchRuns"]]
        return read

    split = inspect(score,timing,lower,boundary,"lower.first.vowel")
    rows, = split(-1,3)
    assert [r["eventId"] for r in rows] == ["lower.first.s","lower.first.vowel"]
    for row in rows:
        assert row["sourceEventId"] is None
        assert (row["text"],row["pronunciation"]) == ("す","ス")
        src, = row["sourceOverlaps"]
        assert (src["eventId"],src["symbol"],src["noteId"]) == ("a.lower","ɯ","lower.a")
        assert (src["startFrame"],src["endFrame"]) == (onset,end)
        assert (src["offset"],src["frameCount"]) == (row["offset"],row["frameCount"])
    assert [(r["startTick"],r["endTick"]) for r in rows] == [(960,1080),(1080,1920)]

    doc = json.loads(score)
    doc["lyrics"]["units"][0]["phonetics"].append(dict(alphabet="ipa",language="ja",symbols=["ɯ"]))
    row = dict(voiceId=lead,unitId="unit.sa",language="ja",symbols=["ɯ"],
               eventIds=["s.lead","a.lead"],sourceSymbols=["s","ɯ"],
               timing=dict(sourceTicks=[840,960,1920],ticks=[840,1920],eventIds=["alt.u"]))
    policy = json.dumps(dict(format="ipa-choice/2",choices=[row])).encode()
    merged = inspect(json.dumps(doc).encode(),policy,lead,onset,"alt.u")
    def positions(issue):
        assert issue["eventId"] == "alt.u" and issue["sourceEventId"] is None
        return [(s["eventId"],s["offset"],s["frameCount"]) for s in issue["sourceOverlaps"]]
    before = merged(-2,2)[0][0]
    assert positions(before) == [("s.lead",0,2),("a.lead",None,0)]
    before["sourceOverlaps"][0]["symbol"] = "changed"
    after = merged(0,2)[0][0]
    assert positions(after) == [("s.lead",None,0),("a.lead",0,2)]
    assert after["sourceOverlaps"][0]["symbol"] == "s"
    runs = merged(-1,9)
    assert [positions(r[0]) for r in runs] == [
        [("s.lead",0,1),("a.lead",1,3)],[("s.lead",0,2),("a.lead",2,3)]]
    print("PASS diagnostic origins",rate,"split, merge, clipped source and loop")


def check_issues(root, rate, args, caps, pins):
    lead,lower = "voice.lead","voice.lower"
    gate = rate*13//4
    player = marker_player(rate,gate-100,200,gate-3,gate+4)
    score = (root/"variants.ostf").read_bytes()
    cue = dict(voiceId=lower,kind="note",id="lower.3",edge="start",occurrence=0,length=2)
    opts = dict(score=score,source_sha256=sha256(score).hexdigest(),revision=1,rate_hz=rate,
                start_frame=gate-6,frame_count=28,looped=True,cues=[cue])
    plain = player.prepare_score_review(**opts,**args)
    try:
        plain["read"](offset=0,count=1,include_issues=True)
    except ValueError as exc:
        assert "require singer" in str(exc)
    else:
        raise AssertionError("unverified inventory reported as clean")
    limits = {v:dict(singerBinding=pins[v],ipaByLanguage={"zh":["a"],"es":["s","u"]}) for v in pins}
    plan = player.prepare_score_review(**opts,**args,singer_caps=caps,singer_bindings=pins,
                                       language_policies=limits)
    read = plan["read"]
    plan["singerReview"][lower]["unsupported"].clear()
    block = read(offset=0,count=28,include_lyrics=True,include_issues=True)
    runs = block.pop("pitchRuns")
    assert block == read(offset=0,count=28)
    assert [r["repeatCount"] for r in runs] == [1,2,1]
    seen = []
    for run in runs:
        for voice in (lead,lower):
            rows = [e for e in run["issues"][voice] if e["unitId"] == "u.3"]
            assert len(rows) == 1
            event, = rows
            assert event["startFrame"] == gate and event["endFrame"] == rate*17//4
            assert event["sourceEventId"] == event["eventId"]
            assert event["sourceOverlaps"][0]["eventId"] == event["sourceEventId"]
            assert event["checkedSymbol"] == "y" and event["language"] == "zh"
            assert event["codes"] == (["unsupported-phoneme"] if voice == lower else []) + [
                "unsupported-language-phoneme"]
            phone, = [p for p in run["lyrics"][voice]["selectedPhonemes"] if p["eventId"] == event["eventId"]]
            assert all(phone[k] == event[k] for k in ("offset","frameCount","noteId"))
        for i in range(run["repeatCount"]):
            seen.append((run["offset"]+i*run["frameCount"]+event["offset"],event["frameCount"]))
    assert seen == [(6,4),(13,4),(20,4),(27,1)]
    rows = read(offset=7,count=2,include_issues=True)["pitchRuns"][0]["issues"][lower]
    assert len(rows) == 1 and rows[0]["offset"] == 0 and rows[0]["frameCount"] == 2
    rows[0]["codes"].clear()
    assert len(read(offset=7,count=1,include_issues=True)["pitchRuns"][0]["issues"][lower][0]["codes"]) == 2

    raw = (root/"melisma.ostf").read_bytes()
    policy = (root/"melisma.json").read_bytes()
    gate = rate*5//4
    player = marker_player(rate,gate-100,200,gate-4,gate+4)
    plan = player.prepare_score_review(score=raw,source_sha256=sha256(raw).hexdigest(),revision=1,
        rate_hz=rate,start_frame=gate-2,frame_count=5,voice_ids=[lead],
        ipa_choices=policy,ipa_choices_sha256=sha256(policy).hexdigest(),
        symbol_span=dict(voiceId=lead,unitId="unit.sa",symbolIndex=1,occurrence=0),
        singer_caps={lead:caps[lead]},singer_bindings={lead:pins[lead]},
        language_policies={lead:dict(singerBinding=pins[lead],ipaByLanguage={"ja":["s"]})})
    rows = plan["readSpan"](offset=1,count=3,include_issues=True)["issues"][lead]
    assert [(e["eventId"],e["offset"],e["frameCount"]) for e in rows] == [
        ("held.0",0,1),("held.1",1,2)]
    assert [r["sourceOverlaps"][0]["eventId"] for r in rows] == ["vowel.0","vowel.1"]
    check_origins(root,rate,caps,pins)
    print("PASS clipped diagnostics",rate,seen)


def check_offers(root, rate, commands, caps, pins):
    from negotiate import run
    from ostf_sdk._singing_preflight import _SelectionError

    lead, lower = "voice.lead", "voice.lower"
    score = (root/"melisma.ostf").read_bytes()
    config = json.loads((root/"melisma.json").read_bytes())
    config["choices"][0]["symbols"] = ["s","ɑ"]
    policy = json.dumps(config).encode()
    gate = rate*5//4
    player = marker_player(rate,gate-100,200,gate-2,gate+3)
    args = dict(score=score,source_sha256=sha256(score).hexdigest(),revision=1,rate_hz=rate,
                start_frame=gate-4,frame_count=15,looped=True,voice_ids=[lead],
                ipa_choices=policy,ipa_choices_sha256=sha256(policy).hexdigest(),
                symbol_span=dict(voiceId=lead,unitId="unit.sa",symbolIndex=1,occurrence=0),
                singer_caps={lead:caps[lower]},singer_bindings={lead:pins[lower]})
    plan = player.prepare_score_review(**args)
    group, = plan["singerReview"][lead]["phonemeIssues"]
    selection_id = group["selectionId"]
    group["alternatives"].clear()
    span = plan["readSpan"](offset=3,count=2,include_issues=True,include_lyrics=True)
    assert len(span["issues"][lead]) == 2
    assert list(span["offers"][lead]) == ["unit.sa"]
    offer = span["offers"][lead]["unit.sa"]
    assert offer == dict(language="ja",selectionId=selection_id,
                         alternatives=[["s","a"]],noAlternativeReason=None)
    assert [e["symbol"] for e in span["lyrics"][lead]["selectedPhonemes"]] == ["ɑ","ɑ"]
    row = dict(voiceId=lead,unitId="unit.sa",selectionId=selection_id,symbols=["s","a"])
    confirmed = plan["prepareSelection"](selections=[row])
    projected = player.prepare_score_review(**{**args,
        "singer_caps":{v:caps[lower] for v in (lead,lower)},
        "singer_bindings":{v:pins[lower] for v in (lead,lower)},
        "selection_payload":confirmed,"selection_sha256":sha256(confirmed).hexdigest()})
    assert projected["span"]["symbol"] == "a"
    impact = projected["selectionImpact"]
    assert impact[lower]["mode"] == "unchanged" and not impact[lower]["changedPhonemes"]
    assert impact[lead]["mode"] == "full" and not impact[lead]["blocked"]
    assert [r["eventId"] for r in impact[lead]["changedPhonemes"]] == ["held.0","held.1","held.2"]
    assert projected["timingChanges"] == [dict(plan["timingChanges"][0],selectedSymbols=["s","a"])]
    after = projected["readSpan"](offset=3,count=2,include_issues=True,include_lyrics=True)
    assert [e["symbol"] for e in after["lyrics"][lead]["selectedPhonemes"]] == ["a","a"]
    assert after["issues"][lead] == [] and after["offers"][lead] == {}
    assert after["lyrics"][lead]["phonemes"] == span["lyrics"][lead]["phonemes"]
    assert all(after[k] == span[k] for k in ("pitch","active","held"))
    assert after["selectionRendered"] is False
    offer["alternatives"][0][0] = "mutated"
    runs = plan["read"](offset=0,count=15,include_issues=True)["pitchRuns"]
    assert all(r["offers"][lead]["unit.sa"]["alternatives"] == [["s","a"]] for r in runs)
    assert all(r["offers"][lead]["unit.sa"]["selectionId"] == selection_id for r in runs)
    limits = {lead:dict(singerBinding=pins[lower],ipaByLanguage={"ja":["s"]})}
    restricted = player.prepare_score_review(**args,language_policies=limits)
    refused = restricted["readSpan"](offset=0,count=1,include_issues=True)["offers"][lead]["unit.sa"]
    assert refused == dict(language="ja",selectionId=None,alternatives=[],noAlternativeReason="language-inventory")
    if rate == 48000:
        row = dict(voiceId=lead,unitId="unit.sa",selectionId=selection_id,
                   symbols=runs[0]["offers"][lead]["unit.sa"]["alternatives"][0])
        with TemporaryDirectory() as tmp:
            dest = Path(tmp)/"unused"
            def inspect(command):
                selection = json.dumps(dict(format="offline-selection/1",selections=[row])).encode()
                identity = pins[lower if command == commands[lower] else lead]
                return run(score,dest,command,ipa_choices=policy,inspect_only=True,apply_ipa=selection,
                           singer_bindings={lead:identity,lower:identity})
            from receive_windows import inspect_saved_selection
            live = inspect(commands[lower])
            payload = plan["prepareSelection"](selections=[row])
            saved = inspect_saved_selection(
                score=score,source_sha256=sha256(score).hexdigest(),
                ipa_choices=policy,ipa_choices_sha256=sha256(policy).hexdigest(),
                payload=payload,payload_sha256=sha256(payload).hexdigest(),
                singer_bindings={v:pins[lower] for v in (lead,lower)},
                singer_caps={v:caps[lower] for v in (lead,lower)})
            assert saved["status"] == "current" and saved["blockedVoices"] == []
            assert saved["voices"] == live
            revised = live[0]
            assert not revised["unsupported"]
            assert revised["timingChanges"] == [dict(group["timingChange"],selectedSymbols=["s","a"])]
            try:
                inspect(commands[lead])
            except _SelectionError:
                pass
            else:
                raise AssertionError("stale singer selection accepted")
            assert not dest.exists()
    assert player.resolve_review(revision=1,approve=False)
    assert plan["readSpan"](offset=0,count=1,include_issues=True) is None
    print("PASS authored offers",rate,"whole unit, loop, detached, restricted and expired")


def check_recovery(params, rows, caps, pins, reduced, changed):
    from receive_windows import recover_saved_selection, inspect_saved_selection

    lead, lower = "voice.lead", "voice.lower"
    inventories = {lead:reduced,lower:caps[lower]}
    key = {k:rows[1][k] for k in ("voiceId","unitId","selectionId")}

    def recover(replacements, retirements=(), **changes):
        sources = {**params, "singer_caps":inventories, **changes}
        with patch("negotiate.exchange",side_effect=AssertionError("unexpected engine launch")):
            result = recover_saved_selection(**sources,replacements=replacements,retirements=retirements)
        data = result["payload"]
        if data is not None:
            check = inspect_saved_selection(**{**sources,"payload":data,"payload_sha256":sha256(data).hexdigest()})
            assert result["report"] == check and check["status"] == "current"
        return result

    voice, = [v for v in changed["recovery"]["voices"] if v["voiceId"] == lead]
    issue, = [r for r in voice["phonemeIssues"] if r["unitId"] == "u.3"]
    assert issue["alternatives"] == [["i"]]
    new = dict(voiceId=lead,unitId="u.3",selectionId=issue["selectionId"],symbols=["i"])
    changed["recovery"]["reusableSelections"].clear()
    picked = recover([new])
    assert picked["reusedSelections"] == rows[:1] and not picked["retiredSelections"]
    assert json.loads(picked["payload"])["selections"] == [rows[0],new]
    gate = 156000
    player = marker_player(48000,gate-100,200,gate-3,gate+4)
    settings = {k:v for k,v in params.items() if k not in ("payload","payload_sha256")}
    settings.update(revision=1,rate_hz=48000,start_frame=gate-2,frame_count=15,looped=True,
                    cues=[dict(voiceId=lower,kind="note",id="lower.3",edge="start",occurrence=0,length=2)],
                    singer_caps=inventories,selection_payload=picked["payload"],
                    selection_sha256=picked["report"]["payloadSha256"])
    projected = player.prepare_score_review(**settings)
    assert projected["appliedAlternatives"] == [rows[0],new]
    block = projected["read"](offset=0,count=15,include_lyrics=True,include_issues=True)
    for run in block["pitchRuns"]:
        for v in (lead,lower):
            selected = [e for e in run["lyrics"][v]["selectedPhonemes"] if e["unitId"]=="u.3"]
            expected = ["i"] if run["startFrame"] + run["frameCount"] > gate else []
            assert [e["symbol"] for e in selected] == expected
            assert all(e["unitId"] != "u.3" for e in run["issues"][v])
    solo = player.prepare_score_review(**settings, voice_ids=[lower])
    assert list(solo["singerReview"]) == [lower]
    assert solo["appliedAlternatives"] == [rows[0],new]
    solo_block = solo["read"](offset=2,count=1,include_lyrics=True)
    assert list(solo_block["pitchRuns"][0]["lyrics"]) == [lower]
    for bad in (dict(selection_sha256="bad"),dict(selection_payload=None),
                dict(voice_ids=[lower],singer_caps=params["singer_caps"]),
                dict(voice_ids=[lower],singer_caps={lower:caps[lower]})):
        try:
            player.prepare_score_review(**{**settings,**bad})
        except ValueError:
            continue
        raise AssertionError("invalid or stale selection accepted during projection")

    assert set(picked["report"]["blockedVoices"]) == {lead,lower}

    switched = dict(singer_caps=caps,singer_bindings=pins)
    fewer = recover([], [key], **switched)
    assert fewer["retiredSelections"] == rows[1:] and fewer["reusedSelections"] == rows[:1]
    assert json.loads(fewer["payload"])["selections"] == rows[:1]
    both = {v:caps[lead] for v in (lead,lower)}
    retired = [{k:row[k] for k in key} for row in rows]
    empty = recover([],retired,singer_caps=both,singer_bindings={v:pins[lead] for v in both})
    assert empty["payload"] is None and empty["report"]["payloadSha256"] is None
    assert empty["report"]["status"] == "no-selection" and not empty["report"]["blockedVoices"]
    assert empty["retiredSelections"] == rows
    mixed = recover([new],retired[:1],singer_caps={lead:reduced,lower:caps[lead]},
                    singer_bindings={lead:pins[lower],lower:pins[lead]})
    assert mixed["retiredSelections"] == rows[:1] and not mixed["reusedSelections"]
    assert json.loads(mixed["payload"])["selections"] == [new]
    assert mixed["report"]["blockedVoices"] == [lead]

    bad = [([],[],{}),([new,new],[],{}),([new,rows[0]],[],{}),([rows[1]],[],{}),
           ([dict(new,symbols=["a"])],[],{}),([], [key],{}),([new],[],switched),
           ([],[dict(key,selectionId="stale")],switched),([new],[],dict(payload_sha256="bad")),
           ([],[],dict(singer_caps=params["singer_caps"]))]
    for replacements, retirements, kwargs in bad:
        try:
            recover(replacements,retirements,**kwargs)
        except ValueError:
            continue
        raise AssertionError("invalid recovery accepted")
    assert recover([new])["payload"] == picked["payload"]
    print("PASS recovery: one replaced, one retired, all retired,",len(bad),"refusals")


def check_saved_batch(score, args, payload, rows, caps, pins, live):
    from copy import deepcopy
    from receive_windows import inspect_saved_selection

    lead, lower = "voice.lead", "voice.lower"
    bindings = {v:pins[lower] for v in (lead,lower)}
    inventories = {v:caps[lower] for v in (lead,lower)}
    params = dict(**args,score=score,source_sha256=sha256(score).hexdigest(),
                  payload=payload,payload_sha256=sha256(payload).hexdigest(),
                  singer_caps=inventories,singer_bindings=bindings)

    def inspect(**changes):
        with patch("negotiate.exchange",side_effect=AssertionError("unexpected engine launch")):
            result = inspect_saved_selection(**{**params,**changes})
        json.dumps(result,allow_nan=False)
        return result

    current = inspect()
    assert current["status"] == "current" and current["voices"] == live
    assert set(current["blockedVoices"]) == {lead,lower}  # u.4 is still unsupported
    assert current["payloadSha256"] == sha256(payload).hexdigest()
    current["voices"][0]["capabilities"]["supportedIPA"].clear()
    assert inspect()["voices"] == live

    changed = inspect(singer_caps=caps,singer_bindings=pins)
    assert changed["status"] == "conflict" and "voices" not in changed
    assert changed["conflicts"] == [dict(voiceId=lead,unitId="u.3",reason="no-current-issue")]
    assert changed["recovery"]["reusableSelections"] == rows[:1]
    reduced = deepcopy(caps[lower])
    reduced["supportedIPA"].remove("a")
    changed = inspect(singer_caps={lead:reduced,lower:caps[lower]})
    assert changed["conflicts"] == [dict(voiceId=lead,unitId="u.3",reason="selection-changed")]
    assert changed["recovery"]["reusableSelections"] == rows[:1]

    check_recovery(params,rows,caps,pins,reduced,changed)
    doc = json.loads(score)
    doc["song"]["title"] += " (revision)"
    updated = json.dumps(doc).encode()
    changed = inspect(score=updated,source_sha256=sha256(updated).hexdigest())
    assert changed["status"] == "conflict" and not changed["recovery"]["reusableSelections"]
    assert {item["voiceId"] for item in changed["conflicts"]} == {lead,lower}

    limits = {v:dict(singerBinding=pins[lower],ipaByLanguage={"zh":["a","i"]}) for v in bindings}
    # Losing English also changes the ranked choice on u.1 and invalidates both requests.
    assert inspect(language_policies=limits)["status"] == "conflict"
    for limit in limits.values():
        limit["ipaByLanguage"]["en"] = ["a"]
    restricted = inspect(language_policies=limits)
    assert restricted["status"] == "current" and all(v["languageIssues"] for v in restricted["voices"])
    limits[lead]["ipaByLanguage"]["zh"] = ["i"]
    assert inspect(language_policies=limits)["status"] == "conflict"
    for invalid in (dict(score=updated),dict(payload=payload+b" "),dict(ipa_choices_sha256="stale"),
                    dict(singer_caps={lead:caps[lower]}),dict(singer_bindings=pins),
                    dict(payload=b"{}",payload_sha256=sha256(b"{}").hexdigest())):
        try:
            inspect(**invalid)
        except ValueError:
            continue
        raise AssertionError("invalid saved inputs accepted")
    assert inspect()["voices"] == live
    print("PASS saved selections, changed singer, inventory, policy, score, stale pins")


def check_batch(root, rate, args, commands, caps, pins):
    from copy import deepcopy
    from negotiate import run
    from ostf_sdk._singing_preflight import _SelectionError
    import receive_windows

    lead, lower = "voice.lead", "voice.lower"
    voices = [lower, lead]
    doc = json.loads((root/"variants.ostf").read_bytes())
    unit = next(u for u in doc["lyrics"]["units"] if u["id"] == "u.3")
    unit["phonetics"].extend(dict(alphabet="ipa",language="zh",symbols=[s]) for s in ("a","i"))
    score = json.dumps(doc).encode()
    gate = rate*13//4
    player = marker_player(rate,gate-100,200,gate-3,gate+4)
    cue = dict(voiceId=lower,kind="note",id="lower.3",edge="start",occurrence=0,length=2)
    bindings = {v:pins[lower] for v in voices}
    plan = player.prepare_score_review(**args,score=score,source_sha256=sha256(score).hexdigest(),
            revision=1,rate_hz=rate,start_frame=gate-2,frame_count=15,looped=True,cues=[cue],
            voice_ids=voices,singer_caps={v:caps[lower] for v in voices},singer_bindings=bindings)
    read = plan["read"]
    confirm = plan["prepareSelection"]
    before = read(offset=0,count=15,include_issues=True,include_lyrics=True)
    offers = before["pitchRuns"][0]["offers"]
    rows = [dict(voiceId=v,unitId="u.3",selectionId=offers[v]["u.3"]["selectionId"],symbols=[symbol])
            for v,symbol in zip(voices,("i","a"))]
    assert rows[0]["selectionId"] != rows[1]["selectionId"]
    with patch("negotiate.exchange",side_effect=AssertionError("unexpected engine call")):
        payload = confirm(selections=rows)
    assert json.loads(payload) == dict(format="offline-selection/1",selections=rows)
    def project(data, previous=None, inventory=None, host=player, revision=1, **extra):
        engines = {v:inventory or caps[lower] for v in voices}
        if inventory is not None:
            engines[lead] = deepcopy(inventory)
            engines[lead]["timing"]["tailFrames"] = 160
        return host.prepare_score_review(**args,score=score,source_sha256=sha256(score).hexdigest(),
            revision=revision,rate_hz=rate,start_frame=gate-2,frame_count=15,looped=True,cues=[cue],
            voice_ids=voices,singer_caps=engines,singer_bindings=bindings,
            selection_payload=data,selection_sha256=sha256(data).hexdigest() if data else None,
            previous_selection_payload=previous,
            previous_selection_sha256=sha256(previous).hexdigest() if previous else None,**extra)
    first = confirm(selections=rows[:1])
    partial = project(first)
    delta = project(payload,first)["selectionImpact"]
    assert delta[lower]["mode"] == "unchanged" and delta[lower]["render"] is None
    assert delta[lower]["requestId"] == partial["selectionImpact"][lower]["requestId"]
    assert delta[lead]["mode"] == "full" and delta[lead]["blocked"]
    assert delta[lead]["render"] == dict(startFrame=21000,frameCount=231000)
    assert delta[lead]["replace"] == dict(startFrame=21000,frameCount=231480)
    assert delta[lead]["engineRateHz"] == 48000 and delta[lead]["hostRateHz"] == rate
    change, = delta[lead]["changedPhonemes"]
    assert (change["before"],change["after"],change["startFrame"],change["endFrame"]) == (
        "y","a",gate,rate*17//4)
    revert = project(None,first)["selectionImpact"]
    assert revert[lead]["mode"] == "unchanged"
    restored, = revert[lower]["changedPhonemes"]
    assert (restored["before"],restored["after"]) == ("i","y")
    assert all(r["mode"] == "unchanged" for r in project(payload,payload)["selectionImpact"].values())

    # A synthetic inventory exercises the SDK's independent-phoneme range contract.
    independent = deepcopy(caps[lower])
    independent["engineId"] = "fixture-independent/1"
    independent["range"] = dict(mode="independent-phonemes/1",tailHistoryFrames=480)
    independent["supportedIPA"].append("ɛ")
    base = project(None,inventory=independent)
    offer = base["read"](offset=2,count=1,include_issues=True)["pitchRuns"][0]["offers"][lower]["u.3"]
    window_data = base["prepareSelection"](selections=[dict(rows[0],selectionId=offer["selectionId"])])
    win = project(window_data,inventory=independent)["selectionImpact"][lower]
    assert win["mode"] == "window" and not win["blocked"]
    assert win["render"] == dict(startFrame=108000,frameCount=144000)
    assert win["replace"] == dict(startFrame=154560,frameCount=49440)
    try:
        project(payload,window_data)
    except _SelectionError:
        pass
    else:
        raise AssertionError("stale prior selection accepted")
    print("PASS impact",rate,"unchanged, full, revert, independent window")

    # Reverse file order. Bind each DC stem to its exact prior request and state.
    import wave
    import base64
    from reuse import receipt, previous_by_voice, render
    from ostf_sdk._singing_checkpoints import _stateful

    def check_receipts(inventory, mode):
        review = project(None,inventory=inventory)
        offered = review["read"](offset=2,count=1,include_issues=True)["pitchRuns"][0]["offers"]
        prior_rows = [dict(row,selectionId=offered[row["voiceId"]]["u.3"]["selectionId"])
                      for row in rows]
        confirm_pair = review["prepareSelection"]
        prior_data = confirm_pair(selections=prior_rows)
        current = review["prepareSelection"](selections=[dict(prior_rows[0],symbols=["a"]),prior_rows[1]])
        with patch.object(receive_windows,"_selection_impact",wraps=receive_windows._selection_impact) as spy:
            project(current,prior_data,inventory)
        jobs = [call.args[0] for call in reversed(spy.call_args_list)]
        updated = {call.args[1]["voice"]["id"]:call.args[1] for call in spy.call_args_list}

        def markers(job, value):
            shape = job["pcm"]
            data = bytearray(2*(shape["frameCount"]+job["capabilities"]["timing"]["tailFrames"]))
            struct.pack_into("<h",data,2*(156000-shape["startFrame"]),value)
            struct.pack_into("<h",data,-2,11)
            if job["voice"]["id"] == lower:
                struct.pack_into("<h",data,-2*320,-13)
            return bytes(data)
        with TemporaryDirectory() as tmp:
            folder = Path(tmp)
            for i, job in enumerate(jobs):
                engine = job["capabilities"]
                size = job["pcm"]["frameCount"] + engine["timing"]["tailFrames"]
                pcm = markers(job,i+1)
                points = ([dict(eventId=e["id"],frame=e["startFrame"],state="AQ==")
                           for e in job["phonemes"]] if _stateful(job) else None)
                report = dict(requestId=job["requestId"],voiceId=job["voice"]["id"],
                              endPitch=job.get("endPitch"),engineId=engine["engineId"],
                              outputPcm=dict(job["pcm"],frameCount=size),checkpoints=points,
                              renderSha256=receipt(job,pcm,points))
                (folder/f"{i}.request.json").write_bytes(json.dumps(job).encode())
                (folder/f"{i}.report.json").write_bytes(json.dumps(report).encode())
                with wave.open(str(folder/f"{i}.wav"),"wb") as f:
                    f.setparams((1,2,48000,size,"NONE","NONE"))
                    f.writeframes(pcm)
            def checked(before):
                return project(current,before,inventory,previous_render_dir=folder)["selectionImpact"]
            verified = checked(prior_data)
            assert all(r["priorVerified"] and not r["blocked"] for r in verified.values())
            assert verified[lead]["mode"] == "unchanged"
            result = verified[lower]
            print("verified",rate,result["mode"],result["render"],result["replace"])
            assert result["mode"] == mode
            assert result["render"] == dict(startFrame=108000,frameCount=144000)
            assert result["replace"] == dict(startFrame=154560,frameCount=97920 if mode=="resume" else 49440)
            saved = previous_by_voice(folder)
            calls = []
            def exchange(command, context):
                calls.append(context["voice"]["id"])
                assert calls == [lower]
                return marker_response(context,7)

            def marker_response(context,value):
                caps = context["capabilities"]
                settings = caps["timing"]
                data = bytes(2*settings["latencyFrames"]) + markers(context,value)
                return dict(protocol=context["protocol"],requestId=context["requestId"],voiceId=context["voice"]["id"],
                            engineId=caps["engineId"],supportedIPA=caps["supportedIPA"],timing=settings,
                            pcm=context["pcm"],audio=base64.b64encode(data).decode(),diagnostics=[],
                            endPitch=context.get("endPitch"),checkpoints=[
                                dict(eventId=e["id"],frame=e["startFrame"],state="AQ==")
                                for e in context["phonemes"]])
            _, same, untouched = render(None,updated[lead],saved[lead],exchange)
            assert same["mode"] == "reused" and untouched == saved[lead][1] and not calls
            _, applied, placed = render(None,updated[lower],saved[lower],exchange)
            assert applied["mode"] == "partial" and placed == markers(updated[lower],7)
            assert all(applied["contextPcm"][k] == v for k,v in result["render"].items())
            left = result["replace"]["startFrame"]
            assert applied["replacedFrames"] == [left,left+result["replace"]["frameCount"]]
            if mode == "resume":
                assert applied["verifiedOverlapFrames"] == 46560
            print("PASS splice",rate,mode,calls)
            assert "renderSelection" not in project(current,prior_data,inventory)
            host = marker_player(rate,gate-100,200,gate-3,gate+4)
            review = project(current,prior_data,inventory,host=host,previous_render_dir=folder)
            stage = review["renderSelection"]
            pinned = deepcopy(review["selectionImpact"])
            review["selectionImpact"].clear()
            baseline = review["read"](offset=0,count=15)
            if mode == "resume":
                for fault, reason in [("state","engine did not restore checkpoint"),
                                      ("prefix","checkpoint overlap differs")]:
                    calls.clear()
                    def faulty(voice, context):
                        answer = exchange(voice, context)
                        if fault == "state":
                            context["resume"]["state"] = "Ag=="
                            answer["checkpoints"][0]["state"] = "Ag=="
                        else:
                            raw = bytearray(base64.b64decode(answer["audio"]))
                            offset = answer["timing"]["latencyFrames"] + left-context["pcm"]["startFrame"]
                            raw[2*(offset-1)] ^= 1
                            answer["audio"] = base64.b64encode(raw).decode()
                        return answer
                    try:
                        stage(exchange=faulty)
                    except ValueError as exc:
                        assert reason in str(exc), exc
                    else:
                        raise AssertionError(reason)
                    assert review["read"](offset=0,count=15) == baseline
                path = folder/"0.report.json"
                original = path.read_bytes()
                stale = json.loads(original)
                stale["checkpoints"][0]["state"] = "Ag=="
                path.write_bytes(json.dumps(stale).encode())
                try:
                    checked(prior_data)
                except ValueError as exc:
                    assert "stale singing PCM" in str(exc)
                else:
                    raise AssertionError("stale state accepted")
                path.write_bytes(original)
            calls.clear()
            result = stage(exchange=exchange)
            assert result["selectionSha256"] == sha256(current).hexdigest()
            assert result["revision"] == 1 and result["sourceSha256"] == sha256(score).hexdigest()
            assert set(result["stems"]) == set(voices) and calls == [lower]
            assert result["stems"][lead]["pcm"] == untouched
            assert result["stems"][lower]["pcm"] == placed
            assert review["read"](offset=0,count=15) == baseline
            if "--node-selection" in sys.argv:
                import subprocess
                calls.clear()
                packet = stage(exchange=exchange,patches=True)
                assert calls == [lower]
                expected = dict(revision=1,sourceSha256=sha256(score).hexdigest(),
                                selectionSha256=sha256(current).hexdigest(),selectionImpact=pinned,
                                afterSha256={v:sha256(result["stems"][v]["pcm"]).hexdigest() for v in voices})
                entrances = {job["voice"]["id"]:dict(phone=job["phonemes"][0],note=job["notes"][0])
                             for job in jobs}
                fixture = dict(expected=expected,packet=packet,entrances=entrances,
                               prior={v:saved[v][1] for v in voices},
                               target={v:result["stems"][v]["pcm"] for v in voices})
                both = confirm_pair(selections=[dict(prior_rows[0],symbols=["a"]),
                                                   dict(prior_rows[1],symbols=["i"])])
                paired = project(both,prior_data,inventory,previous_render_dir=folder)
                values = {lead:-17, lower:19}
                fixture["pairedPacket"] = paired["renderSelection"](
                    exchange=lambda voice,ctx:marker_response(ctx,values[voice]),patches=True)
                fixture["pairedExpected"] = dict(expected,selectionSha256=sha256(both).hexdigest(),
                    selectionImpact=paired["selectionImpact"],afterSha256={
                        v:sha256(markers(updated[v],values[v])).hexdigest() for v in voices})
                # Feed the adopted receipt back through the real planner to undo this edit.
                adopted = folder/"adopted"
                adopted.mkdir()
                for index, voice in enumerate(voices):
                    stem = result["stems"][voice]
                    for field in ("request","report"):
                        (adopted/f"{index}.{field}.json").write_bytes(json.dumps(stem[field]).encode())
                    with wave.open(str(adopted/f"{index}.wav"),"wb") as f:
                        f.setparams((1,2,48000,len(stem["pcm"])//2,"NONE","NONE"))
                        f.writeframes(stem["pcm"])
                undo_host = marker_player(rate,gate-100,200,gate-3,gate+4,revision=5)
                undo = project(prior_data,current,inventory,host=undo_host,revision=5,previous_render_dir=adopted)
                def restore(voice, context):
                    reply = exchange(voice,context)
                    value, = struct.unpack_from("<h",saved[lower][1],2*(156000-21000))
                    data = bytes(2*context["capabilities"]["timing"]["latencyFrames"]) + markers(context,value)
                    return dict(reply,audio=base64.b64encode(data).decode())
                calls.clear()
                fixture["undoPacket"] = undo["renderSelection"](exchange=restore,patches=True)
                assert calls == [lower]
                fixture["undoExpected"] = dict(expected,revision=5,selectionSha256=sha256(prior_data).hexdigest(),
                    selectionImpact=undo["selectionImpact"],afterSha256={v:sha256(saved[v][1]).hexdigest() for v in voices})
                encoded = json.dumps(fixture,default=lambda b:base64.b64encode(b).decode()).encode()
                check = ["node",Path(__file__).with_name("check_selection.mjs")]
                if "--selection-clap" in sys.argv:
                    native = Path(sys.argv[sys.argv.index("--selection-clap")+1]).resolve()
                    with TemporaryDirectory() as work:
                        regions = [Path(work)/name for name in ("tail","onset","end","entrances")]
                        for region in regions:
                            region.mkdir()
                        subprocess.run([*check,work,*regions],input=encoded,check=True)
                        for region in (work,*regions):
                            subprocess.run([native/"host.exe",native/"voice.clap","--compare-f32",region],check=True)
                else:
                    subprocess.run(check,input=encoded,check=True)
            calls.clear()
            def expire(voice, context):
                assert host.resolve_review(revision=1,approve=False)
                return exchange(voice, context)
            assert stage(exchange=expire) is None and calls == [lower]
            assert stage(exchange=exchange) is None and calls == [lower]
            print("PASS staged cast",rate,mode)

            for before,reason in [(current,"prior render request mismatch"),(prior_data,"stale singing PCM")]:
                if before == prior_data:
                    path = folder/"0.wav"
                    path.write_bytes(path.read_bytes()[:-1]+b"X")
                try:
                    checked(before)
                except ValueError as exc:
                    assert reason in str(exc), exc
                else:
                    raise AssertionError(reason)
    check_receipts(independent,"window")
    stateful = deepcopy(independent)
    stateful.update(engineId="fixture-state/1",range=dict(mode="bounded-lookahead/1",stateFormat="test/1"))
    check_receipts(stateful,"resume")

    remaining = partial["read"](offset=2,count=1,include_issues=True)["pitchRuns"][0]
    assert not remaining["issues"][lower] and remaining["offers"][lead] == offers[lead]
    partial["appliedAlternatives"][0]["symbols"].clear()
    assert partial["prepareSelection"](selections=rows[1:]) == payload
    updated = project(payload)
    after = updated["read"](offset=0,count=15,include_issues=True,include_lyrics=True)
    assert after["selectionSha256"] == sha256(payload).hexdigest() and not after["selectionRendered"]
    assert all(after[k] == before[k] for k in ("active","held","preview","activeGain","heldGain"))
    for a,b in zip(before["pitchRuns"],after["pitchRuns"],strict=True):
        assert a["pitch"] == b["pitch"]
        for v,symbol in ((lead,"a"),(lower,"i")):
            old, new = a["lyrics"][v], b["lyrics"][v]
            assert old["units"] == new["units"] and old["phonemes"] == new["phonemes"]
            assert [e for e in new["selectedPhonemes"] if e["unitId"] == "u.3"] == [
                dict(e,symbol=symbol,language="zh") for e in old["selectedPhonemes"] if e["unitId"] == "u.3"]
    print("PASS selection projection",rate,"loop PCM, remaining offers, two voices")
    assert read(offset=0,count=15,include_issues=True,include_lyrics=True) == before
    plan["singerReview"][lead]["phonemeIssues"].clear()
    offers[lead]["u.3"]["alternatives"].append(["o"])
    for bad,reason in [(dict(rows[1],selectionId=rows[0]["selectionId"]),"selection-changed"),
                       (dict(rows[1],symbols=["o"]),"symbols-unavailable"),
                       (dict(rows[1],unitId="missing"),"no-current-issue")]:
        try:
            confirm(selections=[rows[0],bad])
        except _SelectionError as exc:
            assert exc.report["conflicts"][0]["reason"] == reason
            recovery = exc.report["recovery"]
            assert recovery["reusableSelections"] == rows[:1]
            for voice in recovery["voices"]:
                for issue in voice["phonemeIssues"]:
                    issue["alternatives"].clear()
        else:
            raise AssertionError("partial selection accepted")
    for bad in ([],[rows[0],rows[0]], [dict(rows[0],extra=True)], [dict(rows[0],symbols=["x"*65536])]):
        try:
            confirm(selections=bad)
        except ValueError:
            pass
        else:
            raise AssertionError("invalid batch accepted")
    try:
        confirm(selections=[dict(rows[0],symbols=["o"]),dict(rows[1],selectionId="expired")])
    except _SelectionError as exc:
        assert [item["reason"] for item in exc.report["conflicts"]] == [
            "symbols-unavailable","selection-changed"]
        assert exc.report["recovery"]["reusableSelections"] == []
    else:
        raise AssertionError("conflicts accepted")
    assert confirm(selections=deepcopy(rows)) == payload
    if rate == 48000:
        with TemporaryDirectory() as tmp:
            dest = Path(tmp)/"unused"
            plans = run(score,dest,commands[lower],inspect_only=True,apply_ipa=payload,
                        ipa_choices=args["ipa_choices"],singer_bindings=bindings)
            for result in plans:
                applied, = result["appliedAlternatives"]
                assert applied == next(row for row in rows if row["voiceId"] == result["voiceId"])
                assert all(r["unitId"] != "u.3" for r in result.get("phonemeIssues",[]))
            assert not dest.exists()
        check_saved_batch(score,args,payload,rows,caps,pins,plans)
    validate = receive_windows._confirmed_selections
    def expire(*params):
        try:
            return validate(*params)
        finally:
            assert player.resolve_review(revision=1,approve=False)
    with patch.object(receive_windows,"_confirmed_selections",side_effect=expire):
        pending = rows if rate != 96000 else [dict(rows[0],selectionId="expired")]
        assert confirm(selections=pending) is None
    assert confirm(selections=rows) is None
    print("PASS batch",rate,"two voices, conflict recovery, expiry")


def check_singers(prepare, data, offset, rate):
    from negotiate import run, exchange, _VERSION
    from copy import deepcopy

    root = Path(__file__).resolve().parents[1]
    lead, lower = "voice.lead", "voice.lower"
    policy = json.loads(data)
    policy["choices"].append(dict(policy["choices"][0],voiceId=lower,eventIds=["a.lower.1"]))
    raw = json.dumps(policy).encode()
    args = dict(ipa_choices=raw,ipa_choices_sha256=sha256(raw).hexdigest())
    commands = {v:[sys.executable,"-B",str(root/"continuous.py"),"--singer",s,"--singer-binding"]
                for v,s in [(lead,"extended"),(lower,"compact-unrounded")]}
    caps = {v:exchange(cmd,dict(protocol=_VERSION,operation="capabilities")) for v,cmd in commands.items()}
    pins = {v:deepcopy(c["singerBinding"]) for v,c in caps.items()}

    def review(inventories=caps,bindings=pins,**opts):
        with patch("negotiate.exchange",side_effect=AssertionError("unexpected engine contact")):
            return prepare(**args,singer_caps=inventories,singer_bindings=bindings,**opts)

    def events(plan):
        run, = plan["read"](offset=offset,count=1,include_lyrics=True)["pitchRuns"]
        return {v:row["selectedPhonemes"][0] for v,row in run["lyrics"].items()}

    plan = review()
    report = plan["singerReview"]
    json.dumps(report,allow_nan=False)
    chosen = events(plan)
    assert plan["read"](offset=offset,count=1,include_issues=True)["pitchRuns"][0]["issues"] == {
        lead:[],lower:[]}
    check_issues(root,rate,args,caps,pins)
    check_offers(root,rate,commands,caps,pins)
    check_batch(root,rate,args,commands,caps,pins)
    assert [(chosen[v]["symbol"],chosen[v]["candidateRank"]) for v in (lead,lower)] == [("ɑ",1),("a",2)]
    assert plan["read"](offset=offset,count=1,include_issues=True)["pitchRuns"][0]["offers"] == {
        lead:{},lower:{}}
    assert report[lower]["candidates"][0]["candidates"][0]["missingIPA"] == ["ɑ"]
    assert report[lower]["blocked"] and report[lower]["phonemeIssues"]
    assert not report[lead]["blocked"]
    assert report[lead]["diagnosticRateHz"] == 48000 and chosen[lead]["startFrame"] == rate*5//4
    if rate == 48000:
        with TemporaryDirectory() as temp:
            plans = run((root/"variants.ostf").read_bytes(),Path(temp)/"unused",commands[lead],
                        routes={lower:commands[lower]},inspect_only=True,ipa_choices=raw,singer_bindings=pins)
        for actual in plans:
            voice = actual["voiceId"]
            assert report[voice]["candidates"] == actual["ipaCandidates"]
            assert report[voice]["unsupported"] == actual["unsupported"]
            decision, = [r for r in actual["ipaDecisions"] if r["unitId"] == "u.1"]
            assert chosen[voice]["symbol"] == decision["requested"]

    swapped = review({lead:caps[lower],lower:caps[lead]}, {lead:pins[lower],lower:pins[lead]})
    assert [events(swapped)[v]["candidateRank"] for v in (lead,lower)] == [2,1]
    languages = {v:dict(singerBinding=pins[v],ipaByLanguage={"en":["a"]}) for v in pins}
    assert events(review(language_policies=languages))[lead]["candidateRank"] == 2
    languages[lead]["ipaByLanguage"] = {"en":["s"]}
    blocked = review(language_policies=languages)
    event = events(blocked)[lead]
    assert not event["pendingSinger"] and event["candidateRank"] is None and event["symbol"] is None
    assert blocked["singerReview"][lead]["unresolvedUnits"] == ["u.1"]
    issue, = blocked["read"](offset=offset,count=1,include_issues=True)["pitchRuns"][0]["issues"][lead]
    assert "no-compatible-candidate" in issue["codes"]
    for invalid in (dict(inventories={lead:caps[lead]}),dict(bindings={lead:pins[lower],lower:pins[lead]}),
                    dict(language_policies={lead:languages[lead]})):
        try:
            review(**invalid)
        except ValueError:
            continue
        raise AssertionError("invalid singer review accepted")
    # Both parts of the syllable must use the same rank even when only the onset is read.
    doc = json.loads((root/"variants.ostf").read_bytes())
    unit = next(u for u in doc["lyrics"]["units"] if u["id"] == "u.2")
    unit["phonetics"].append(dict(alphabet="ipa",language="ja",symbols=["s","u"]))
    score = json.dumps(doc).encode()
    sequence = dict(voiceId=lead,unitId="u.2",language="ja",eventIds=["s.lead.2","a.lead.2"],
                    sourceSymbols=["s","u"],candidates=[["s","ɯ"],["s","u"]])
    policy = json.dumps(dict(format="ipa-choice/5",choices=[sequence])).encode()
    gate = rate*9//4
    cue = dict(kind="note",voiceId=lead,id="lead.2",edge="start",occurrence=0,length=2)
    for allowed,rank,vowel in [(["s","u"],2,"u"),(["s","ɯ"],1,"ɯ"),(["s"],None,None)]:
        limits = {lead:dict(singerBinding=pins[lead],ipaByLanguage={"ja":allowed})}
        pair = prepare(score=score,source_sha256=sha256(score).hexdigest(),
                       ipa_choices=policy,ipa_choices_sha256=sha256(policy).hexdigest(),
                       start_frame=gate-1,frame_count=3,cues=[cue],voice_ids=[lead],
                       singer_caps={lead:caps[lead]},singer_bindings={lead:pins[lead]},
                       language_policies=limits)
        parts = []
        for i in (0,1):
            run, = pair["read"](offset=i,count=1,include_lyrics=True)["pitchRuns"]
            part, = run["lyrics"][lead]["selectedPhonemes"]
            parts.append((part["candidateRank"],part["symbol"]))
        assert parts == [(rank,"s" if rank else None),(rank,vowel)]
    caps[lead]["supportedIPA"].clear()
    report[lead]["candidates"].clear()
    assert events(plan) == chosen
    print("PASS ranked singers",rate,"swap, restricted language, blocked and detached")


def check_lyrics(prepare, original, split, merged, start, pre, onset, boundary, end, rate):
    lead,lower = "voice.lead","voice.lower"
    def window(plan, frame, count):
        block = plan["read"](offset=frame-start,count=count,include_lyrics=True)
        runs = block.pop("pitchRuns")
        assert block == plan["read"](offset=frame-start,count=count)
        json.dumps(runs,allow_nan=False)
        run, = runs
        return run

    first = window(original,pre-1,3)
    assert first["pitch"][lead] == [] and first["lyrics"][lower]["units"] == []
    row = first["lyrics"][lead]
    unit, = row["units"]
    assert (unit["text"],unit["pronunciation"]) == ("す","ス")
    assert row["phonemes"] == row["selectedPhonemes"]
    event, = row["phonemes"]
    assert (event["eventId"],event["symbol"],event["noteId"]) == ("s.lead","s","lead.a")
    assert (event["startFrame"],event["endFrame"],event["offset"],event["frameCount"]) == (pre,onset,1,2)
    assert event["language"] is None and event["alphabet"] == "ipa"
    unit["phonetics"].clear()
    assert window(original,pre,1)["lyrics"][lead]["units"][0]["phonetics"]

    run = window(split,boundary-2,5)
    row = run["lyrics"][lower]
    assert [e["eventId"] for e in row["phonemes"]] == ["a.lower"]
    assert [(e["symbol"],e["language"],e["offset"],e["frameCount"]) for e in row["selectedPhonemes"]] == [
        ("s","ja",0,2),("ɯ","ja",2,3)]
    assert row["selectedPhonemes"][1]["noteId"] == run["pitch"][lower][0]["noteId"]
    row = window(merged,onset-1,2)["lyrics"][lead]
    assert [e["eventId"] for e in row["phonemes"]] == ["s.lead","a.lead"]
    assert [e["eventId"] for e in row["selectedPhonemes"]] == ["alt.u"]

    policy = (Path(__file__).resolve().parents[1]/"choices.json").read_bytes()
    def with_policy(raw):
        return prepare(ipa_choices=raw,ipa_choices_sha256=sha256(raw).hexdigest())
    row = window(with_policy(policy),end,1)["lyrics"]
    assert row[lead]["phonemes"][0]["symbol"] == "ɑ"
    assert [(row[v]["selectedPhonemes"][0]["language"],row[v]["selectedPhonemes"][0]["symbol"])
            for v in (lead,lower)] == [("es","a"),("en","ɑ")]
    ranked = json.loads(policy)["choices"][0]
    ranked.update(language="en",candidates=[["ɑ"],["a"]])
    data = json.dumps(dict(format="ipa-choice/5",choices=[ranked])).encode()
    event, = window(with_policy(data),end,1)["lyrics"][lead]["selectedPhonemes"]
    assert event["pendingSinger"] and event["symbol"] is None
    if "--preflight" in sys.argv:
        check_singers(prepare,data,end-start,rate)
    try:
        original["read"](offset=0,count=1,include_lyrics=1)
    except ValueError:
        pass
    else:
        raise AssertionError("invalid lyrics flag")
    print("PASS lyrics",rate,"lead-in, split, merge, es/en, pending singer")


def verify(rate):
    score = (Path(__file__).resolve().parents[1] / "variants.ostf").read_bytes()
    # 960 PPQ. First /s/ at tick 840, note at 960, 120 -> 60 BPM at 1440.
    pre = round(rate*7/16)
    onset = rate//2
    end = rate*5//4
    start = pre-17
    size = end-start+64
    pin = sha256(score).hexdigest()
    lead, lower = "voice.lead", "voice.lower"
    loop_end = onset+100
    player = marker_player(rate, start, size, pre, loop_end)

    phone = dict(voiceId=lead,kind="phoneme",id="s.lead",edge="start",occurrence=0,length=5)
    note = dict(voiceId=lower,kind="note",id="lower.a",edge="start",occurrence=0,length=5)
    tail = dict(note,edge="end")
    params = dict(score=score,source_sha256=pin,revision=1,rate_hz=rate,
                  start_frame=start,frame_count=size,cues=[phone,note,tail])
    def prepare(**opts):
        return player.prepare_score_review(**{**params,**opts})

    result = prepare()
    assert result["switches"] == ((17,5),(onset-start,5),(end-start,5))
    assert result["sourceSha256"] == pin
    for j,(offset,count) in enumerate(result["switches"]):
        block = result["read"](offset=offset,count=count)
        assert block["startFrame"] == (pre,onset,end)[j]
        for v in (lead,lower):
            x,y = [struct.unpack("<5f",block[k][v]) for k in ("active","held")]
            if j%2:
                x,y = y,x
            expected = b"".join(struct.pack("<f",((4-i)*x[i]+i*y[i])/4) for i in range(5))
            assert block["preview"][v] == expected and x != y

    # With fractional BPM, rounding to 48 kHz first misses the edge at both other rates.
    changed = json.loads(score)
    changed["timeline"]["tempoChanges"][0]["bpm"] = 119.01
    raw = json.dumps(changed).encode()
    direct = {44100:19454, 48000:21175, 96000:42349}[rate]
    fractional = prepare(score=raw,source_sha256=sha256(raw).hexdigest(),cues=[phone])
    assert fractional["switches"] == ((direct-start,5),)
    if rate != 48000:
        assert direct != round(21175*rate/48000)

    period = loop_end-pre
    loop = prepare(looped=True,start_frame=onset+1,frame_count=2*period+16,
                   cues=[phone,note,dict(phone,occurrence=1)])
    assert loop["switches"] == ((99,5),(period-1,5),(period+99,5))
    assert loop["read"](offset=99,count=1)["startFrame"] == pre
    assert prepare(looped=True,start_frame=loop_end,cues=[phone])["switches"] == ((0,5),)
    assert prepare(cues=[dict(phone,edge="end")])["switches"] == ((onset-start,5),)
    bad = [dict(score=score+b" "),dict(voice_ids=[lower]),dict(cues=[dict(phone,id="missing")]),
           dict(cues=[dict(phone,voiceId=lower)]),dict(cues=[dict(note,occurrence=True)]),
           dict(cues=[dict(note,occurrence=1)]),dict(cues=[tail],looped=True),
           dict(cues=[note,dict(phone,edge="end")]),dict(cues=[tail,phone]),
           dict(start_frame=onset),dict(cues=[dict(phone,edge="middle")])]
    for opts in bad:
        try:
            prepare(**opts)
        except ValueError:
            continue
        raise AssertionError(opts)
    # Authored and selected IDs can coexist in one review without aliasing.
    assert "timingChanges" not in result
    policy = (Path(__file__).resolve().parents[1] / "timing.json").read_bytes()
    mapped = dict(ipa_choices=policy,ipa_choices_sha256=sha256(policy).hexdigest())
    vowel = dict(phone,kind="selectedPhoneme",voiceId=lower,id="lower.first.vowel")
    original = dict(phone,voiceId=lower,id="a.lower")
    split = prepare(**mapped,cues=[dict(phone,kind="selectedPhoneme"),original,vowel,tail])
    boundary = round(rate*9/16)
    assert split["ipaChoicesSha256"] == mapped["ipa_choices_sha256"]
    assert split["switches"] == tuple((pos-start,5) for pos in (pre,onset,boundary,end))
    first, third = split["timingChanges"]
    assert first["sourceEventIds"] == ["a.lower"] and first["sourceFrames"] == [onset,end]
    assert first["eventIds"] == ["lower.first.s","lower.first.vowel"]
    assert first["frames"] == [onset,boundary,end] and first["voiceId"] == lower
    assert third["frames"] == [round(rate*9/4),round(rate*37/16),round(rate*13/4)]
    block = split["read"](offset=boundary-start,count=5)
    assert block["startFrame"] == boundary
    assert block["preview"][lower][:4] == block["active"][lower][:4]
    assert block["preview"][lower][-4:] == block["held"][lower][-4:]
    assert prepare(**mapped,cues=[dict(vowel,id="lower.first.s",edge="end")],
                   voice_ids=[lower])["switches"] == ((boundary-start,5),)
    again = prepare(**mapped,cues=[dict(vowel,id="lower.first.s",occurrence=1)],
                    looped=True,start_frame=pre,frame_count=period*2+8)
    assert again["switches"] == ((period+onset-pre,5),)

    doc = json.loads(score)
    doc["lyrics"]["units"][0]["phonetics"].append(dict(alphabet="ipa",language="ja",symbols=["ɯ"]))
    source = json.dumps(doc).encode()
    row = dict(voiceId=lead,unitId="unit.sa",language="ja",symbols=["ɯ"],
               eventIds=["s.lead","a.lead"],sourceSymbols=["s","ɯ"],
               timing=dict(sourceTicks=[840,960,1920],ticks=[840,1920],eventIds=["alt.u"]))
    spec = json.dumps(dict(format="ipa-choice/2",choices=[row])).encode()
    merge = dict(score=source,source_sha256=sha256(source).hexdigest(),
                 ipa_choices=spec,ipa_choices_sha256=sha256(spec).hexdigest())
    merged_phone = dict(phone,id="alt.u",kind="selectedPhoneme")
    merged = prepare(**merge,cues=[merged_phone,dict(phone,edge="end"),dict(merged_phone,edge="end")])
    audit, = merged["timingChanges"]
    assert audit["sourceFrames"] == [pre,onset,end] and audit["frames"] == [pre,end]
    assert audit["sourceEventIds"] == ["s.lead","a.lead"] and audit["eventIds"] == ["alt.u"]
    assert merged["switches"] == ((17,5),(onset-start,5),(end-start,5))
    if rate == 48000 and "--preflight" in sys.argv:
        check_preflight(score,policy,split)
        check_preflight(source,spec,merged)
    check_lyrics(prepare,result,split,merged,start,pre,onset,boundary,end,rate)
    row["timing"]["sourceTicks"][1] += 1
    stale = json.dumps(dict(format="ipa-choice/2",choices=[row])).encode()
    invalid = [dict(cues=[vowel]),dict(ipa_choices=policy),dict(ipa_choices_sha256=pin),
               dict(mapped,ipa_choices=policy+b" "),dict(mapped,cues=[dict(original,kind="selectedPhoneme")]),
               dict(mapped,cues=[dict(vowel,kind="phoneme")]),dict(mapped,cues=[vowel],looped=True),
               dict(merge,cues=[dict(phone,kind="selectedPhoneme")]),
               dict(merge,ipa_choices=stale,ipa_choices_sha256=sha256(stale).hexdigest())]
    for opts in invalid:
        try:
            prepare(**opts)
        except ValueError as exc:
            assert any(term in str(exc) for term in ("unknown review edge","stale","unreachable","timing")), exc
        else:
            raise AssertionError("invalid IPA cue accepted")
    print("PASS IPA review",rate,first["frames"],audit["frames"],len(invalid),"refusals")
    assert player.resolve_review(revision=1,approve=False)
    assert prepare() is None and result["read"](offset=0,count=1) is None
    print("PASS score review",rate,pre,onset,end,len(bad),"refusals")


if __name__ == "__main__":
    if "--selection-clap" in sys.argv and "--node-selection" not in sys.argv:
        raise SystemExit("--selection-clap requires --node-selection")
    if "--node-selection" in sys.argv and "--preflight" not in sys.argv:
        raise SystemExit("--node-selection requires --preflight")
    if "--preflight" in sys.argv:
        sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
        sys.path.insert(1,str(Path(__file__).resolve().parents[2]/"phoneme-window"))
    for hz in (44100,48000,96000):
        verify(hz)
        check_melisma(hz)
