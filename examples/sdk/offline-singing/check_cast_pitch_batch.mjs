// Four authored values, two voices and two interpolation modes, across a tempo change.
import assert from "node:assert/strict";
import {once} from "node:events";
import {createInterface} from "node:readline";
import {execFileSync,spawn} from "node:child_process";
import {createHash} from "node:crypto";
import {mkdtempSync,readFileSync,writeFileSync,existsSync,rmSync,mkdirSync} from "node:fs";
import {join} from "node:path";
import {tmpdir} from "node:os";
import {fileURLToPath} from "node:url";
import {createSharedSingerWorker,createSingerAuditionSession,prepareSingerAudition,saveReviewedCastState,restoreCastState,prepareReviewedCast,receiveCast,scoreEditRequest,reopenScorePreflight} from "./cast_receiver.mjs";
import {capture,wav} from "./audition_edits.mjs";

const [python,native,out]=process.argv.slice(2);
const file=name=>fileURLToPath(new URL(name,import.meta.url));
const chained=process.argv[4]==="--chain-singers-only";
const competing=process.argv[4]==="--competing-singers-only";
const sharedTimeout=process.argv[4]==="--shared-timeout-only";
const renderExit=sharedTimeout || process.argv[4]==="--restart-render-only";
const restartShared=renderExit || process.argv[4]==="--restart-shared-only";
const shared=restartShared || process.argv[4]==="--shared-singers-only";
const heldOnly=shared || competing || chained || process.argv[4]==="--held-singer-only";
const singerOnly=heldOnly || process.argv[4]==="--singer-only";
const guest=file("alto.formants.json");
const banks=singerOnly ? ["--bank","guest",guest,
  createHash("sha256").update(readFileSync(guest)).digest("hex")] : [];
const run=jobs=>execFileSync(python,["-I","-B","-X","utf8",file("cast_worker.py"),
  "--pin-profile","--event-plan","--preflight",...banks,...(heldOnly?["--state-reuse"]:[])],{windowsHide:true,timeout:180000,maxBuffer:8000000,
  input:jobs.map(job=>JSON.stringify(job)+"\n").join(""),encoding:"utf8"}).trim().split("\n").map(x=>JSON.parse(x));
const [hello]=run([]);
assert.equal(hello.pitchBatch,"clip-point-cents/2");
const score=JSON.parse(readFileSync(file("mixed.ostf")));
const curve=(s,i)=>s.tracks[i].clips[0].vocalPerformances[0].pitchCurves[0];
curve(score,0).points.splice(1,0,{at:240,value:10});
const raw=Buffer.from(JSON.stringify(score,null,2)+"\n");
const sourceSha256=createHash("sha256").update(raw).digest("hex");
const ids=["voice.lead","voice.lower"];
const voices=Object.fromEntries(ids.map(id=>[id,{route:"extended",binding:hello.routes.extended}]));
const base={protocol:hello.protocol,renderProfile:hello.renderProfile,score:raw.toString("base64"),
  cast:{format:"offline-cast/1",sourceSha256,voices}};
const point=(part,at,expectedCents,cents)=>({clipId:"clip."+part,voiceId:"voice."+part,
  noteId:part+".a",curveId:"curve."+part,at,expectedCents,cents});
const points=[point("lead",0,0,-32),point("lead",240,10,12),point("lead",960,100,0),
  point("lower",480,100,-20)];
const ask=(ticket,rows)=>({...base,ticket,preflight:hello.preflight,eventPlan:{format:hello.eventPlan,
  pitchEdit:{version:2,sourceSha256,points:rows}}});
if (singerOnly) {
  const job=ask(1,points);
  job.eventPlan.moves=[{voiceId:ids[0],left:"a.lead.1",right:"s.lead.2",fromFrame:102000,toFrame:103500}];
  job.languagePolicies=Object.fromEntries(ids.map(id=>[id,{singerBinding:voices[id].binding,
    ipaByLanguage:{ja:["s","ɯ"],en:["ɑ"],es:["s","i"],zh:["y"],fr:["ɛ"]}}]));
  const [,report]=run([job]);
  assert.ok(report.supported,report.error);
  const first=prepareReviewedCast(job,report,ids,2,21000,90000);
  const [,reply]=run([first.request]);
  const prior=first.accept(reply);
  const take={request:first.request,reply};
  const change={voiceId:ids[0],current:voices[ids[0]],
    selection:{route:"guest",binding:hello.routes.guest},
    policy:{...job.languagePolicies[ids[0]],singerBinding:hello.routes.guest}};
  assert.throws(()=>prepareSingerAudition(take,ids,{...hello,pitchBatch:undefined},3,change),/pitch capability/);
  const trial=prepareSingerAudition(take,ids,hello,3,change);
  const [,review]=run([trial.request]);
  assert.ok(review.supported,review.error);
  assert.deepEqual(review.pitchEdit,report.pitchEdit);
  assert.deepEqual(review.moves,report.moves);
  trial.request.eventPlan.pitchEdit.points.length=0;
  const shiftedPitch=structuredClone(review),shiftedBoundary=structuredClone(review);
  shiftedPitch.pitchEdit.points[1].pointFrame++;
  shiftedBoundary.moves[0].fromTick++;
  for (const changed of [shiftedPitch,shiftedBoundary])
    assert.throws(()=>trial.prepare(changed,4),/singer changed edit timing/);
  const next=trial.prepare(review,4);
  assert.deepEqual(next.request.eventPlan,job.eventPlan);
  const held=new Map(prior);
  const compact=heldOnly ? trial.prepare(review,5,held) : undefined;
  const [,answer,referenced]=run(compact ? [next.request,compact.request] : [next.request]);
  const packets=next.accept(answer);
  assert.notDeepEqual(packets.get(ids[0]),prior.get(ids[0]));
  assert.deepEqual(packets.get(ids[1]),prior.get(ids[1]));
  const wrong=structuredClone(answer);
  const altered=Buffer.from(wrong.voices[ids[1]].state,"base64");
  altered[24+30000]^=1;
  wrong.voices[ids[1]].state=altered.toString("base64");
  assert.throws(()=>next.accept(wrong),/changed unrelated PCM for voice.lower/);
  assert.deepEqual(next.accept(answer),packets);
  const saved=saveReviewedCastState(next.request,answer,ids);
  if (compact) {
    const [lead,lower]=ids;
    assert.ok(!("knownStates" in trial.request) && !("knownStates" in next.request));
    assert.deepEqual(Object.keys(compact.request.knownStates),[lower]);
    assert.equal(referenced.voices[lower].stateSha256,compact.request.knownStates[lower]);
    assert.ok(!("state" in referenced.voices[lower]));
    assert.equal(referenced.voices[lead].state,answer.voices[lead].state);
    assert.deepEqual(compact.accept(referenced),packets);
    assert.deepEqual(saveReviewedCastState(compact.request,referenced,ids,held),saved);
    const unsupported=prepareSingerAudition(take,ids,{...hello,stateReuse:undefined},3,change);
    assert.deepEqual(unsupported.prepare(review,4,held).request,next.request);
    assert.deepEqual(trial.prepare(review,4,new Map([[lead,prior.get(lead)]])).request,next.request);
    held.delete(lower);
    assert.throws(()=>compact.accept(referenced),/missing held packet/);
    held.set(lower,Buffer.from(prior.get(lower)));
    held.get(lower)[24]^=1;
    assert.throws(()=>trial.prepare(review,6,held),/stale held packet/);
    assert.throws(()=>compact.accept(referenced),/stale held packet/);
    held.set(lower,prior.get(lower));
    const spoof=structuredClone(referenced);
    spoof.voices[lower].stateSha256="0".repeat(64);
    assert.throws(()=>compact.accept(spoof),/unexpected packet reference/);
    assert.deepEqual(compact.accept(referenced),packets);
    if (chained) {
      let calls=0;
      const cached=job=>{
        calls++;
        assert.deepEqual(job,compact.request);
        return referenced;
      };
      const accepted=await trial.render(review,()=>5,cached,held);
      assert.equal(accepted.retried,false);
      assert.equal(calls,1);
      const stale=new Map(held);
      await assert.rejects(trial.render(review,()=>5,job=>{
        stale.set(lower,Buffer.alloc(prior.get(lower).length));
        return cached(job);
      },stale),/stale held packet/);
      await assert.rejects(trial.render(review,()=>5,job=>{
        cached(job);
        return spoof;
      },held),/unexpected packet reference/);
      await assert.rejects(trial.render(review,()=>5,job=>{
        held.delete(lower);
        return cached(job);
      },held),/stale singer retry ticket/);
      assert.equal(calls,4);
      const reversed=prepareSingerAudition(take,[lower,lead],hello,3,change);
      const mixed=new Map(prior);
      await assert.rejects(reversed.render(review,()=>5,job=>{
        mixed.delete(lower);
        const bad=structuredClone(cached(job));
        bad.voices[lead].state="";
        return bad;
      },mixed),/wrong size/);
      assert.equal(calls,5);
      held.clear();
      assert.deepEqual(saveReviewedCastState(accepted.request,accepted.reply,ids,accepted.held),saved);
      const reverse=prepareSingerAudition(accepted,ids,hello,6,{
        voiceId:lead,current:change.selection,selection:voices[lead],policy:job.languagePolicies[lead]
      });
      const [,reverseReport]=run([reverse.request]);
      const cache=new Map(accepted.packets),sent=[];
      let ticket=6;
      const back=await reverse.render(reverseReport,()=>++ticket,request=>{
        sent.push(structuredClone(request));
        const [,response]=run([request]);
        if (sent.length===1) {
          assert.equal(response.voices[lower].stateSha256,request.knownStates[lower]);
          cache.delete(lower);
          reverseReport.moves[0].fromTick++;
          request.eventPlan.pitchEdit.points.length=0;
        }
        return response;
      },cache);
      assert.equal(back.retried,true);
      assert.equal(sent.length,2);
      const {knownStates,...resolved}=sent[0];
      assert.deepEqual(Object.keys(knownStates),[lower]);
      assert.deepEqual(sent[1],{...resolved,ticket:8});
      assert.deepEqual(back.packets,prior);
      const restored=saveReviewedCastState(back.request,back.reply,ids,back.held);
      const cold=restoreCastState(restored.bytes,restored.sha256,raw,hello,9);
      const [,replyAgain]=run([cold.request]);
      assert.deepEqual(cold.accept(replyAgain),prior);
      console.log("PASS lead switch and return, evicted lower retried once, drift and stale ticket blocked, cold /5 exact");
    }
    if (shared) {
      const child=spawn(python,["-I","-B","-X","utf8",file("cast_worker.py"),
        "--pin-profile","--event-plan","--preflight",...banks,"--state-reuse"],
        {windowsHide:true,stdio:["pipe","pipe","inherit"]});
      const lines=createInterface({input:child.stdout})[Symbol.asyncIterator]();
      const done=once(child,"close"),timeout=setTimeout(()=>child.kill(),240000);
      const read=async()=>{
        const line=await lines.next();
        assert.ok(!line.done,"shared singer worker exited");
        return JSON.parse(line.value);
      };
      const other={...change,voiceId:lower,current:voices[lower]};
      let hub,release,started,busy=false;
      const gate=new Promise(resolve=>{release=resolve;});
      const active=new Promise(resolve=>{started=resolve;});
      const sent=[];
      try {
        const greeting=await read();
        const exchangeOne=async job=>{
          assert.equal(busy,false);
          busy=true;
          sent.push(job.ticket);
          child.stdin.write(JSON.stringify(job)+"\n");
          if (sent.length===1) {started();await gate;}
          const result=await read();
          busy=false;
          return result;
        };
        let a,b;
        if (restartShared) {
          const lost=spawn(python,["-I","-B","-X","utf8",file("check_exit_worker.py"),
            ...(sharedTimeout?["--stall-render"]:[]),...(renderExit?["--exit-on-render"]:[]),"--pin-profile","--event-plan","--preflight",...banks,"--state-reuse"],
            {windowsHide:true,stdio:["pipe","pipe","inherit"]});
          const pending=createInterface({input:lost.stdout})[Symbol.asyncIterator]();
          const exited=once(lost,"close"),timer=setTimeout(()=>lost.kill(),120000);
          const attempts=[];
          try {
            const original=JSON.parse((await pending.next()).value);
            const deadlines=sharedTimeout ? {preflightMs:30000,renderMs:10000} : undefined;
            const failureCode=sharedTimeout?"OSTF_SINGER_TIMEOUT":"OSTF_WORKER_EXIT";
            let timeoutReason;
            hub=createSharedSingerWorker(original,async (job,signal)=>{
              if (sharedTimeout) signal.addEventListener("abort",()=>{
                timeoutReason=signal.reason;
                lost.kill();
              },{once:true});
              attempts.push(job.ticket);
              lost.stdin.write(JSON.stringify(job)+"\n");
              const line=await pending.next();
              if (renderExit && job.preflight) {
                assert.ok(!line.done);
                const report=JSON.parse(line.value);
                assert.ok(report.supported && report.castReview);
                return report;
              }
              if (renderExit) assert.ok(job.castReview && !job.preflight);
              assert.ok(line.done);
              throw Object.assign(Error("worker exited"),{code:"OSTF_WORKER_EXIT"});
            },renderExit?16:18,deadlines);
            a=hub.editor();
            b=hub.editor();
            await assert.rejects(hub.reconnect(greeting,exchangeOne),/failed open/);
            const failed=[a.run(take,ids,change,prior),b.run(take,ids,other,prior)];
            await Promise.all(failed.map(p=>assert.rejects(p,error=>
              error.code===failureCode && (!sharedTimeout || error===timeoutReason))));
            assert.deepEqual(attempts,renderExit?[17,18,19]:[19]);
            const [exitCode]=await exited;
            if (sharedTimeout) {
              assert.ok(lost.killed);
              assert.deepEqual([timeoutReason.phase,timeoutReason.ticket,timeoutReason.timeoutMs],["render",19,10000]);
            } else assert.equal(exitCode,23);
            const changed=structuredClone(greeting);
            changed.routes.guest.singer.version="other";
            await assert.rejects(hub.reconnect(changed,exchangeOne),/incompatible replacement/);
            await assert.rejects(a.run(take,ids,change,prior),{code:failureCode});
            const reconnect=hub.reconnect(greeting,exchangeOne);
            await assert.rejects(hub.reconnect(greeting,()=>assert.fail("losing reconnect")),/superseded/);
            await reconnect;
            assert.deepEqual(sent,[]);
            console.log("PASS",failureCode,"2 requests rejected, writes",attempts,"changed singer refused, one reconnect, no replay");
          } finally {
            lost.stdin.end();
            await exited;
            clearTimeout(timer);
          }
        } else {
          hub=createSharedSingerWorker(greeting,exchangeOne,20);
          a=hub.editor();
          b=hub.editor();
        }
        const c=hub.editor();
        const first=a.run(take,ids,change,prior);
        await Promise.race([active,first]);
        const skipped=c.run(take,ids,other,prior);
        const second=b.run(take,ids,other,prior);
        await Promise.resolve();
        a.cancel();
        c.close();
        await Promise.all([assert.rejects(first,{name:"AbortError"}),assert.rejects(skipped,{name:"AbortError"})]);
        await assert.rejects(c.run(take,ids,change,prior),/editor closed/);
        assert.deepEqual(sent,[21]);
        const latest=a.run(take,ids,change,prior);
        release();
        const [leadTake,lowerTake]=await Promise.all([latest,second]);
        assert.deepEqual(sent,[21,23,24,25,26]);
        assert.ok(leadTake.isCurrent() && lowerTake.isCurrent());
        assert.deepEqual(leadTake.packets,packets);
        assert.deepEqual(lowerTake.packets.get(lead),prior.get(lead));
        assert.notDeepEqual(lowerTake.packets.get(lower),prior.get(lower));
        a.close();
        assert.ok(!leadTake.isCurrent() && lowerTake.isCurrent());
        await hub.close();
        assert.ok(!lowerTake.isCurrent());
        assert.throws(()=>hub.editor(),/worker closed/);
      } finally {
        release();
        await hub?.close();
        child.stdin.end();
        const [code]=await done;
        clearTimeout(timeout);
        assert.equal(code,0);
      }
      if (sharedTimeout) {
        for (const invalid of [{},{preflightMs:0,renderMs:1},{preflightMs:1,renderMs:2147483648}])
          assert.throws(()=>createSharedSingerWorker(hello,()=>{},0,invalid),/deadlines/);
        let release,started,count=0;
        const ready=new Promise(resolve=>{started=resolve;});
        const blocked=createSharedSingerWorker(hello,()=>{
          count++;
          started();
          return new Promise(resolve=>{release=resolve;});
        },40,{preflightMs:40,renderMs:5000});
        const left=blocked.editor(),right=blocked.editor();
        const cancelled=left.run(take,ids,change,prior);
        await ready;
        const queued=right.run(take,ids,other,prior);
        left.cancel();
        await assert.rejects(cancelled,{name:"AbortError"});
        await assert.rejects(queued,{code:"OSTF_SINGER_TIMEOUT",phase:"preflight",ticket:41});
        assert.equal(count,1);
        await blocked.close();
        release({protocol:hello.protocol,ticket:41});
        console.log("PASS cancelled preflight timed out while draining, late reply ignored, no queued write");
      }
      let writes=0;
      const bad=createSharedSingerWorker(hello,async job=>{
        writes++;
        return {protocol:hello.protocol,ticket:job.ticket+1};
      });
      const broken=[change,other].map(edit=>bad.editor().run(take,ids,edit,prior));
      await Promise.all(broken.map(result=>assert.rejects(result,/reply mismatch/)));
      assert.equal(writes,1);
      await bad.close();
      console.log("PASS one worker, 3 editors, cancelled reply drained, queued write skipped, isolated PCM, mismatched stream stopped");
    }
    if (competing) {
      const session=createSingerAuditionSession(),pending=new Map(prior),sent=[];
      let nextId=10,release,arrived,oldSignal;
      const delayed=new Promise(resolve=>{release=resolve;});
      const waiting=new Promise(resolve=>{arrived=resolve;});
      const allocate=()=>++nextId;
      const old=session.run(take,ids,hello,change,allocate,(request,signal)=>{
        oldSignal=signal;
        sent.push(request);
        const [,response]=run([request]);
        if (request.knownStates) {
          assert.equal(response.voices[lower].stateSha256,request.knownStates[lower]);
          pending.delete(lower);
        }
        if (sent.length===3) {
          assert.ok(!request.knownStates);
          arrived(response);
          return delayed; // transport deliberately ignores cancellation
        }
        return response;
      },pending);
      const oldReply=await Promise.race([waiting,old.then(()=>{throw Error("expected full retry");})]);
      assert.equal(oldReply.voices[lead].state,answer.voices[lead].state);
      await assert.rejects(session.run(take,ids,hello,{...change,current:change.selection},
        allocate,()=>assert.fail("invalid selection dispatched")),/stale singer selection/);
      assert.ok(!oldSignal.aborted);
      const other={...change,voiceId:lower,current:voices[lower]};
      const latest=session.run(take,ids,hello,other,allocate,(request,signal)=>{
        assert.ok(!signal.aborted);
        const [,result]=run([request]);
        if (request.knownStates) assert.deepEqual(Object.keys(request.knownStates),[lead]);
        return result;
      },prior);
      assert.ok(oldSignal.aborted);
      await assert.rejects(old,{name:"AbortError"});
      const winner=await latest;
      release(oldReply);
      await delayed;
      assert.ok(winner.isCurrent());
      assert.equal(winner.retried,false);
      assert.deepEqual(winner.packets.get(lead),prior.get(lead));
      assert.notDeepEqual(winner.packets.get(lower),prior.get(lower));
      const state=saveReviewedCastState(winner.request,winner.reply,ids,winner.held);
      const restored=restoreCastState(state.bytes,state.sha256,raw,hello,allocate());
      const [,result]=run([restored.request]);
      assert.deepEqual(restored.accept(result),winner.packets);
      assert.equal(sent.length,3);
      let dispatches=0;
      const cancelled=session.run(take,ids,hello,change,allocate,()=>{
        dispatches++;
        session.cancel();
        return review;
      });
      await assert.rejects(cancelled,{name:"AbortError"});
      assert.equal(dispatches,1);
      assert.equal(winner.isCurrent(),false);
      console.log("PASS stale full retry aborted, invalid selection preserved pending work, lower won, cold PCM exact, preflight cancelled");
    }
    const bytes=reply=>Buffer.byteLength(JSON.stringify(reply));
    console.log("PASS held lower, fallback, eviction and drift refused, JSON bytes",bytes(answer),bytes(referenced));
  }
  const reopen=restoreCastState(saved.bytes,saved.sha256,raw,hello,6);
  const [,fresh]=run([reopen.request]);
  assert.deepEqual(reopen.accept(fresh),packets);
  console.log("PASS singer /5, 4 points, boundary 103500, 90000 frames, changed lower refused, cold PCM exact");
  process.exit(0);
}
const candidate=ask(1,points);
const invalid=[[],[...points,points[0]],Array(65).fill(points[0]),
  [...points.slice(0,3),{...points[3],expectedCents:10}],
  [point("lead",480,40,12)]];
const [,report,...rejected]=run([candidate,...invalid.map((rows,i)=>ask(i+2,rows))]);
assert.ok(!report.error,report.error);
assert.deepEqual(report.pitchEdit.points.map(p=>p.pointFrame),[24000,30000,60000,36000]);
assert.deepEqual(report.pitchEdit.points.map(p=>p.interpolation),["linear","linear","linear","step"]);
for (const reply of rejected) assert.ok(reply.error && !reply.castReview && !reply.voices);
const original={...base,start:21000,frames:39000,ticket:1};
const take=prepareReviewedCast(candidate,report,ids,2,21000,39000);
const seek=prepareReviewedCast(candidate,report,ids,3,35000,3000);
const [,before,reply,slice]=run([original,take.request,seek.request]);
const a=receiveCast(original,before,ids),b=take.accept(reply),short=seek.accept(slice);
{
  const saved=saveReviewedCastState(take.request,reply,ids);
  assert.equal(JSON.parse(saved.bytes).format,"offline-cast-state/5");
  const restore=(worker=hello,source=raw)=>restoreCastState(saved.bytes,saved.sha256,source,worker,1);
  assert.throws(()=>restore({...hello,pitchBatch:undefined}),/pitch capability/);
  assert.throws(()=>restore(hello,Buffer.concat([raw,Buffer.from(" ")])),/wrong saved score/);
  const reopened=restore();
  assert.deepEqual(reopened.request.eventPlan,take.request.eventPlan);
  const [,fresh]=run([reopened.request]);
  assert.deepEqual(reopened.accept(fresh),b);
  const wrong=structuredClone(fresh);
  const pitch=wrong.eventPlan.pitchEdit;
  (pitch.points?.[0]??pitch).pointFrame++;
  assert.throws(()=>reopened.accept(wrong),/pitch timing/);
  console.log("PASS reviewed pitch recall",pitch.version,reopened.request.frames);
}
for (const id of ids) {
  assert.notDeepEqual(a.get(id),b.get(id));
  assert.deepEqual(short.get(id).subarray(24),b.get(id).subarray(24+28000,24+34000));
}
const swapped=structuredClone(reply);
swapped.eventPlan.pitchEdit.points.reverse();
assert.throws(()=>take.accept(swapped),/pitch point/);
const dir=mkdtempSync(join(tmpdir(),"ostf-pitch-group-"));
try {
  const source=join(dir,"score.ostf"),proposal=join(dir,"edit.json"),output=join(dir,"edited.ostf");
  writeFileSync(source,raw);
  const session=saveReviewedCastState(take.request,reply,ids);
  const stateFile=join(dir,"session.json"),outDir=join(dir,"recalled");
  writeFileSync(stateFile,session.bytes);
  execFileSync(process.execPath,[file("restore_cast.mjs"),python,source,stateFile,session.sha256,outDir,
    "--event-plan","--preflight"],{windowsHide:true,timeout:150000});
  assert.deepEqual(JSON.parse(readFileSync(join(outDir,"voices.json"))),ids);
  ids.forEach((id,i)=>assert.deepEqual(readFileSync(join(outDir,i+".pcm")),b.get(id)));
  assert.deepEqual(readFileSync(source),raw);
  console.log("PASS fresh Node host, original score unchanged");
  const edits=scoreEditRequest(take.request,reply,ids);
  function save(plan) {
    writeFileSync(proposal,JSON.stringify(plan));
    return JSON.parse(execFileSync(python,["-I","-B","-X","utf8",file("save_cast_events.py"),
      "--score",source,"--moves",proposal,"--output",output],{stdio:"pipe",windowsHide:true}));
  }
  for (const rows of invalid) {
    assert.throws(()=>save({...edits,pitchEdit:{...edits.pitchEdit,points:rows}}),/pitch/);
    assert.ok(!existsSync(output));
  }
  const receipt=save(edits),saved=readFileSync(output);
  const expected=structuredClone(score);
  curve(expected,0).points.forEach((p,i)=>p.value=[-32,12,0][i]);
  curve(expected,1).points[1].value=-20;
  assert.deepEqual(saved,Buffer.from(JSON.stringify(expected,null,2)+"\n"));
  assert.deepEqual(readFileSync(source),raw);
  const next=reopenScorePreflight({request:take.request,reply},ids,receipt,saved,hello,1);
  const [,review]=run([next]);
  const fresh=prepareReviewedCast(next,review,ids,2,21000,39000);
  const [,answer]=run([fresh.request]);
  assert.deepEqual(fresh.accept(answer),b);
  console.log("PASS 4 points, 2 voices, 120 to 60 BPM, 3000-frame seek, exact save and 39000-frame cold PCM");
  if (native) {
    const clips=[a,b].map(group=>{
      const [lead,lower]=ids.map(id=>capture(native,dir,group.get(id)));
      const mix=Buffer.alloc(lead.length);
      for (let i=0;i<39000;i++) {
        const gain=Math.min(1,i/479,(38999-i)/479);
        mix.writeInt16LE(Math.round(gain*(lead.readInt16LE(2*i)+lower.readInt16LE(2*i))/2),2*i);
      }
      return mix;
    });
    if (out) {
      mkdirSync(out,{recursive:true});
      writeFileSync(join(out,"pitch-pair.wav"),wav(Buffer.concat([clips[0],Buffer.alloc(33600),clips[1]])),{flag:"wx"});
    }
    console.log("PASS CLAP two voices before and after at 48 kHz");
  }
} finally { rmSync(dir,{recursive:true,force:true}); }
