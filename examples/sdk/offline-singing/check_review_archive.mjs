// Two processes: an equipped host and a recipient without the alto bank.
import assert from "node:assert/strict";
import {openReceiver,openRecoveringReceiver} from "./queue_session.mjs";
import {createRecoveryRunner} from "./clap/paired_worker.mjs";
import {createCastRecovery,openStoredCast} from "./play_stored_cast.mjs";
import {once} from "node:events";
import {createInterface} from "node:readline";
import {execFile,execFileSync,spawn,spawnSync} from "node:child_process";
import {createHash} from "node:crypto";
import {existsSync,mkdtempSync,readFileSync,renameSync,rmSync,writeFileSync} from "node:fs";
import {tmpdir} from "node:os";
import {join} from "node:path";
import {fileURLToPath} from "node:url";
import {createSharedSingerWorker,joinTransportReceipts,createReviewedSeekPlayer,restoreCastState,prepareReviewedCast,receiveCast,savePreviewCastState,saveReviewedCastState} from "./cast_receiver.mjs";

const python=process.argv[2],file=name=>fileURLToPath(new URL(name,import.meta.url));
const hash=bytes=>createHash("sha256").update(bytes).digest("hex");
const source=file("mixed.ostf"),raw=readFileSync(source),bank=file("alto.formants.json");
const pin=hash(readFileSync(bank)),lead="voice.lead",lower="voice.lower",ids=[lower,lead];
const opts=["--preflight","--event-plan","--smooth-pickup-s"];
const bankRecast=process.argv.includes("--recast-bank-only");
const recastOnly=bankRecast || process.argv.includes("--recast-only");
const timeoutLaunch=process.argv.includes("--bank-startup-timeout-only");
const cancelLaunch=timeoutLaunch || process.argv.includes("--cancel-bank-launch-only");
const launchLoss=cancelLaunch || process.argv.includes("--bank-launch-loss-only");
const bankConflict=process.argv.includes("--bank-conflict-only");
const distinct=bankConflict || launchLoss || process.argv.includes("--distinct-banks-only");
const dual=distinct || process.argv.includes("--shared-bank-routes-only");
const dir=mkdtempSync(join(tmpdir(),"ostf-reviewed-"));
try {
const secondBank=distinct || bankRecast ? join(dir,"second.json"):bank;
if (distinct || bankRecast) {
  const second=JSON.parse(readFileSync(bank));
  second.singer.id="second.demo";
  second.voicebank.id="local.formants.second";
  second.vowelsHz["ɯ"]=[355,1300,2320];
  if (bankRecast) second.vowelsHz["ɑ"]=[650,1240,2420];
  writeFileSync(secondBank,JSON.stringify(second));
}
const secondPin=hash(readFileSync(secondBank));
const registration=["--bank","alto",bank,pin,...(dual || bankRecast?["--bank","second",secondBank,secondPin]:[])];
const run=jobs=>execFileSync(python,["-I","-B",file("cast_worker.py"),"--pin-profile",...opts,...registration],
  {input:jobs.map(j=>JSON.stringify(j)+"\n").join(""),encoding:"utf8",windowsHide:true,timeout:120000,maxBuffer:8000000})
  .trim().split("\n").map(line=>JSON.parse(line));
const [hello]=run([]);
const voices={[lead]:dual?{route:"second",binding:hello.routes.second}:{route:"extended",binding:hello.routes.extended},
  [lower]:{route:"alto",binding:hello.routes.alto}};
const languagePolicies=Object.fromEntries(ids.map(id=>[id,{singerBinding:voices[id].binding,
  ipaByLanguage:{ja:["s","ɯ"],en:["ɑ"],es:["s","i"],zh:["y"],fr:["ɛ"]}}]));
const base={protocol:hello.protocol,preflight:hello.preflight,renderProfile:hello.renderProfile,
  score:raw.toString("base64"),cast:{format:"offline-cast/1",sourceSha256:hash(raw),voices},languagePolicies};
const jobs=[{...base,ticket:1,eventPlan:{format:hello.eventPlan,moves:[
  {voiceId:lead,left:"a.lead.1",right:"s.lead.2",fromFrame:102000,toFrame:103500}]}},
  {...base,ticket:2},{...base,ticket:3,eventPlan:{format:hello.eventPlan}}];
const timeoutQueue=process.argv.includes("--timeout-queue-only");
const timeoutLoop=timeoutQueue || process.argv.includes("--timeout-loop-only");
const timeoutSeek=timeoutLoop || process.argv.includes("--timeout-seek-only");
const timeoutPlayback=timeoutSeek || process.argv.includes("--timeout-playback-only");
const sharedFallback=timeoutPlayback || dual || process.argv.includes("--shared-fallback-only");
const pitch=(sharedFallback && !bankConflict) || process.argv.includes("--pitch");
if (pitch) {
  jobs.length=1;
  jobs[0].eventPlan.pitchEdit={version:2,sourceSha256:hash(raw),points:[
    {clipId:"clip.lead",voiceId:lead,noteId:"lead.a",curveId:"curve.lead",at:0,expectedCents:0,cents:-32},
    {clipId:"clip.lower",voiceId:lower,noteId:"lower.a",curveId:"curve.lower",at:480,expectedCents:100,cents:-20}
  ]};
}
const native=timeoutSeek ? process.argv[process.argv.indexOf(timeoutQueue?"--timeout-queue-only":timeoutLoop?"--timeout-loop-only":"--timeout-seek-only")+1] : !sharedFallback && pitch && process.argv[process.argv.indexOf("--pitch")+1];
function checkClap(dir,reference,packets,hz,first,count,external=null) {
  if (native) {
    for (const id of ids) {
      if (external) writeFileSync(join(dir,id.slice(6)+".f32le"),external.get(id));
      writeFileSync(join(dir,"whole-"+id.slice(6)),reference.get(id));
      writeFileSync(join(dir,"region-"+id.slice(6)),packets.get(id));
    }
    writeFileSync(join(dir,"window.txt"),[hz,first,count].join(" "));
    execFileSync(join(native,"host.exe"),[join(native,"voice.clap"),external?"--compare-f32":"--seek-rate",dir],
      {windowsHide:true,timeout:30000,stdio:"inherit"});
  }
}

// Keep one worker and one startup greeting through both changes in availability.
async function checkBankChanges(handle,dir,project,approved,state) {
  const path=join(dir,"moving.json"),away=path+".away";
  writeFileSync(path,readFileSync(bank));
  const child=spawn(python,["-I","-B",file("cast_worker.py"),"--pin-profile",...opts,
    "--bank","alto",path,pin,"--hybrid","--reuse-hybrid","--fallback",project,approved],
    {windowsHide:true,stdio:["pipe","pipe","inherit"]});
  const done=once(child,"close"),timer=setTimeout(()=>child.kill(),180000);
  const lines=createInterface({input:child.stdout})[Symbol.asyncIterator]();
  const read=async()=>JSON.parse((await lines.next()).value);
  try {
    const greeting=await read();
    assert.ok(greeting.routes.alto);
    assert.deepEqual(greeting.hybridPreview,{format:"registered-bank-recall/1",projectSha256:approved,bankRoutes:["alto"]});
    const wrong=structuredClone(greeting);
    wrong.hybridPreview.projectSha256="0".repeat(64);
    assert.throws(()=>handle.prepareSeek(raw,wrong,1,48000,102000,3000),/registration/);
    const fake=structuredClone(greeting);
    fake.hybridPreview.bankRoutes.push("extended");
    assert.throws(()=>handle.prepareSeek(raw,fake,1,48000,102000,3000),/registration/);
    const legacy=structuredClone(greeting);
    delete legacy.hybridPreview;
    assert.equal(handle.prepareSeek(raw,legacy,1,48000,102000,3000).request.previewSha256,undefined);
    let ticket=0;
    async function seek(stored,hz=48000,first=102000,count=3000) {
      const plan=handle.prepareSeek(raw,greeting,++ticket,hz,first,count);
      assert.ok(plan.request.previewSha256);
      child.stdin.write(JSON.stringify(plan.request)+"\n");
      const answer=await read();
      if (stored===null) {
        assert.ok(answer.error && !answer.voices && !answer.storedProjectSha256);
        assert.throws(()=>plan.accept(answer));
        return;
      }
      assert.ok(!answer.error,answer.error);
      const packets=plan.accept(answer);
      assert.deepEqual(packets,handle.read(hz,first,count).packets);
      assert.equal(answer.storedProjectSha256,stored?approved:undefined);
      assert.equal(answer.voices[lower].reuse.mode==="stored",stored);
      assert.notEqual(answer.voices[lead].reuse.mode,"stored");
      if (stored) {
        const forged=structuredClone(answer);
        forged.missingBanks.push(lead);
        forged.voices[lead].reuse.mode="stored";
        assert.throws(()=>plan.accept(forged),/unregistered bank substitution/);
      }
      return packets;
    }
    const live=await seek(false);
    renameSync(path,away);
    assert.deepEqual(await seek(true),live);
    await seek(true,96000,203999,9600);
    writeFileSync(path,Buffer.concat([readFileSync(away),Buffer.from(" ")]));
    await seek(null);
    writeFileSync(path,readFileSync(away));
    assert.deepEqual(await seek(false),live);
    renameSync(path,path+".offline");
    await seek(true,44100,32000,2000);
    async function transition(hz,first,counts,restore) {
      const recorded=[],initial=ticket;
      const total=counts.reduce((a,b)=>a+b);
      const expected=handle.read(hz,first,total);
      const packets=await handle.renderWindows(raw,greeting,hz,first,counts,{
        nextTicket:()=>++ticket,isCurrent:()=>true,retryOnBankLoss:true,
        async exchange(request) {
          if (recorded.length===1) {
            if (restore) writeFileSync(path,readFileSync(away));
            else renameSync(path,path+".again");
          }
          child.stdin.write(JSON.stringify(request)+"\n");
          const reply=await read();
          assert.ok(!reply.error,reply.error);
          recorded.push({request,reply});
          return reply;
        }
      });
      assert.equal(recorded.length,counts.length+1);
      assert.deepEqual(packets,expected.packets);
      assert.deepEqual(recorded.map(x=>x.reply.voices[lower].reuse.mode==="stored"),
        [restore,...counts.map(()=>!restore)]);
      const whole=handle.read(48000,handle.firstFrame,handle.endFrame-handle.firstFrame);
      checkClap(dir,whole.packets,packets,hz,first,total);
      const retry=recorded.at(-1).request;
      assert.deepEqual([retry.start,retry.frames],[expected.start,expected.frames]);
      assert.deepEqual(retry.eventPlan,recorded[0].request.eventPlan);
      // Replay the same verified session to isolate receiver failures.
      function replay(change,allow=true) {
        let n=initial;
        return handle.renderWindows(raw,greeting,hz,first,counts,{
          nextTicket:()=>++n,isCurrent:()=>true,retryOnBankLoss:allow,
          exchange(request) {
            const row=recorded[n-initial-1];
            assert.deepEqual(request,row.request);
            const copy=structuredClone(row.reply);
            if (n===ticket) change(copy);
            return copy;
          }
        });
      }
      await assert.rejects(replay(r=>r.eventPlan.pitchEdit.points[0].pointFrame++),/pitch timing/);
      await assert.rejects(replay(r=>r.eventPlan.moves[0].toTick++),/boundary timing/);
      await assert.rejects(replay(r=>{
        const bytes=Buffer.from(r.voices[lower].state,"base64");
        bytes[24]^=1;
        r.voices[lower].state=bytes.toString("base64");
      }),/audio differs/);
      if (!restore) {
        await assert.rejects(replay(()=>{},false),/changed audio source/);
        let n=initial+1;
        const stable=await handle.renderWindows(raw,greeting,hz,first+counts[0],counts.slice(1),{
          nextTicket:()=>++n,isCurrent:()=>true,
          exchange:()=>recorded[n-initial-1].reply
        });
        assert.equal(n,ticket-1);
        assert.deepEqual(stable,handle.read(hz,first+counts[0],total-counts[0]).packets);
        let current=true;
        await assert.rejects(handle.renderWindows(raw,greeting,hz,first,counts,{
          nextTicket:()=>initial+1,isCurrent:()=>current,
          exchange:()=>{current=false;return recorded[0].reply;}
        }),/superseded/);
        console.log("PASS /5 stable join without retry and superseded request refused");
      }
      console.log("PASS /5",restore?"recovery":"loss",hz,counts,"one retry",retry.start,retry.frames);
    }
    await transition(96000,203999,[3000,6600],true);
    await transition(44100,93300,[1200,1000,1000],false);
    // The same PID and startup greeting survive both bank losses. The DAW
    // explicitly authorizes the archive again after returning to local audio.
    const player=createReviewedSeekPlayer();
    const modes=[];
    const exchange=async job=>{
      child.stdin.write(JSON.stringify(job)+"\n");
      const answer=await read();
      modes.push([!!job.previewSha256,answer.voices?.[lower].reuse.mode??"error"]);
      return answer;
    };
    const local={hello:greeting,exchange};
    const hybrid={...local,archive:{handle,approved}};
    player.connect(state.bytes,state.sha256,raw,greeting,exchange);
    const play=async (candidate=undefined)=>{
      player.select(102000,3000);
      const {packets,receipt}=await player.dispatchWithReceipt(++ticket,30000,candidate);
      assert.equal(receipt.ticket,ticket);
      assert.equal(receipt.stateSha256,state.sha256);
      assert.equal(receipt.sourceSha256,hash(raw));
      assert.deepEqual([receipt.rateHz,receipt.startFrame,receipt.frameCount],[48000,102000,3000]);
      assert.deepEqual(receipt.voices.map(v=>v.voiceId),ids);
      assert.equal(receipt.voices[0].mode,modes.at(-1)[1]);
      assert.equal(receipt.storedProjectSha256,receipt.voices[0].mode==="stored"?approved:null);
      assert.notEqual(receipt.voices[1].mode,"stored");
      for (const v of receipt.voices) {
        assert.equal(v.packetSha256,hash(packets.get(v.voiceId)));
        assert.deepEqual(v.binding,voices[v.voiceId].binding);
        assert.equal(v.route,voices[v.voiceId].route);
        assert.ok(v.requestId);
      }
      receipt.voices[0].binding.singer.version="edited by host";
      console.log("PASS receipt",receipt.ticket,receipt.voices.map(v=>v.mode));
      return packets;
    };
    try {
      assert.ok(!existsSync(path));
      await assert.rejects(play());
      assert.deepEqual(modes,[[false,"error"]]);
      await assert.rejects(play({...hybrid,archive:{handle,approved:"0".repeat(64)}}),
        /unverified recovery archive/);
      assert.equal(modes.length,1);
      assert.deepEqual(await play(hybrid),live);
      assert.deepEqual(modes.at(-1),[true,"stored"]);
      writeFileSync(path,readFileSync(away));
      assert.deepEqual(await play(local),live);
      // The same live worker already synthesized this exact interval.
      // It revalidates the bank before consulting its region cache.
      assert.deepEqual(modes.at(-1),[false,"reused"]);
      renameSync(path,path+".second-loss");
      await assert.rejects(play());
      assert.deepEqual(modes.at(-1),[false,"error"]);
      writeFileSync(path,Buffer.concat([readFileSync(away),Buffer.from(" ")]));
      await assert.rejects(play(hybrid));
      assert.deepEqual(modes.at(-1),[true,"error"]);
      renameSync(path,path+".changed");
      await assert.rejects(play());
      assert.deepEqual(modes.at(-1),[false,"error"]);
      assert.deepEqual(await play(hybrid),live);
      assert.deepEqual(modes.at(-1),[true,"stored"]);
      assert.deepEqual(await play(),live);
      assert.deepEqual(modes.at(-1),[true,"stored"]);
      assert.equal(modes.length,8);
      console.log("PASS same worker explicit archive-local-archive, changed bank rejected, both stems exact");
    } finally {
      player.close();
    }
    child.stdin.end();
    assert.equal((await done)[0],0);
    console.log("PASS /5 one worker live-loss-seek-mismatch-recovery-loss, no substituted built-in");
  } finally {
    clearTimeout(timer);
    if (child.exitCode===null) child.kill();
    await done;
  }
}

// Pause the test worker after PCM calculation but before its file recheck.
function heldWorker(args,action) {
  const child=spawn(python,["-I","-B",file("check_exit_worker.py"),
    "--hold-before-commit","--pin-profile",...opts,...args],
    {windowsHide:true,stdio:["pipe","pipe","pipe"]});
  const lines=createInterface({input:child.stderr});
  lines.on("line",line=>{
    if (line!=="region ready") return;
    action();
    child.stdin.write("resume\n");
  });
  return child;
}

const [, ...reports]=run(jobs);
const takes=jobs.map((job,i)=>prepareReviewedCast(job,reports[i],ids,i+4,pitch?35000:103501,5000));
const [, ...answers]=run(takes.map(t=>t.request));
const node=(script,args)=>execFileSync(process.execPath,[file(script),...args],
  {windowsHide:true,timeout:200000,encoding:"utf8",stdio:"pipe"}).trim();
  const archives=[];
  for (const [i,take] of takes.entries()) {
    const expected=take.accept(answers[i]);
    const state=saveReviewedCastState(take.request,answers[i],ids);
    const statePath=join(dir,i+".json"),project=join(dir,i+".ostfp");
    const bake=bytes=>{
      writeFileSync(statePath,bytes);
      return node("bake_preview.mjs",[python,source,statePath,hash(bytes),project,"--smooth-pickup-s",...registration]);
    };
    if (!i) {
      const changed=JSON.parse(state.bytes);
      changed.languagePolicies[lead].ipaByLanguage.es.push("e");
      assert.throws(()=>bake(Buffer.from(JSON.stringify(changed))),e=>e.stderr.includes("stale cast review"));
      assert.ok(!existsSync(project));
    }
    if (pitch) {
      const changed=JSON.parse(state.bytes);
      changed.pitchReceipt.points[1].pointFrame++;
      assert.throws(()=>bake(Buffer.from(JSON.stringify(changed))),e=>e.stderr.includes("pitch receipt mismatch"));
      assert.ok(!existsSync(project));
      const plain=structuredClone(take.request);
      delete plain.eventPlan.pitchEdit;
      delete plain.castReview;
      delete plain.languagePolicies;
      const [,answer]=run([plain]);
      const original=receiveCast(plain,answer,ids);
      for (const id of ids) assert.notDeepEqual(original.get(id),expected.get(id));
    }
    const approved=bake(state.bytes);
    assert.equal(hash(readFileSync(project)),approved);
    if (bankConflict) {
      const session=createCastRecovery(state.bytes,state.sha256,raw,
        openStoredCast(state.bytes,state.sha256,project,approved),approved);
      const host=createRecoveryRunner(session);
      const paths=ids.map((id,n)=>join(dir,"host-"+n+".json"));
      const originals=[bank,secondBank].map(path=>readFileSync(path));
      const selected=ids.flatMap((id,n)=>["--bank",voices[id].route,paths[n],hash(originals[n])]);
      const setMissing=missing=>{
        for (const [n,id] of ids.entries()) {
          const path=paths[n];
          if (!missing.includes(id)) writeFileSync(path,originals[n]);
          else if (existsSync(path)) renameSync(path,join(dir,"lost-"+n+"-"+(++serial)+".json"));
        }
      };
      let serial=0;
      const launch=()=>spawn(python,["-I","-B",file("cast_worker.py"),"--pin-profile",...opts,...selected],
        {windowsHide:true,stdio:["pipe","pipe","pipe"]});
      const policy={onMissingBank:"stored"};
      const rows=missing=>ids.filter(id=>missing.includes(id)).map(voiceId=>({
        voiceId,route:voices[voiceId].route,status:"missing-bank"}));
      const check=mode=>{
        const group=session.read(48000,take.request.start,take.request.frames);
        assert.equal(group.mode,mode);
        assert.deepEqual(group.packets,expected);
      };
      setMissing([]);
      assert.deepEqual(await host.run(1,launch,policy),{mode:"local",ticket:1});
      const attempt=(ticket,reported,observed)=>host.run(ticket,
        ()=>heldWorker(selected,()=>setMissing(reported)),{...policy,
          retry:{ticket:ticket+1,launch:()=>{setMissing(observed);return launch();}}});
      let ticket=2;
      for (const [reported,observed] of [[[lower],[lead]],[[lead],ids],[ids,[lower]]]) {
        setMissing([]);
        await assert.rejects(attempt(ticket,reported,observed),error=>{
          assert.equal(error.code,"OSTF_BANK_CONFIRMATION_CONFLICT");
          assert.deepEqual(error.confirmation,{
            reported:{phase:"response",ticket,voices:rows(reported),active:"local"},
            observed:{phase:"hello",ticket:ticket+1,voices:rows(observed),active:"local"}
          });
          assert.deepEqual(error.recovery,error.confirmation.observed);
          assert.ok(error.report.canCheckArchive);
          return true;
        });
        check("local");
        ticket+=2;
      }
      setMissing([]);
      assert.deepEqual(await attempt(8,ids,ids),{mode:"stored",ticket:9,missing:rows(ids)});
      check("stored");
      setMissing([]);
      assert.deepEqual(await attempt(10,[lower],[]),{mode:"local",ticket:11});
      check("local");
      // The spare can also lose a different file after a valid greeting.
      await assert.rejects(host.run(12,()=>heldWorker(selected,()=>setMissing([lead])),{
        ...policy,retry:{ticket:13,launch:()=>{
          setMissing([]);
          return heldWorker(selected,()=>setMissing([lower]));
        }}
      }),error=>{
        assert.equal(error.code,"OSTF_BANK_CONFIRMATION_CONFLICT");
        assert.deepEqual(error.confirmation,{
          reported:{phase:"response",ticket:12,voices:rows([lead]),active:"local"},
          observed:{phase:"response",ticket:13,voices:rows([lower]),active:"local"}
        });
        assert.deepEqual(error.diagnostics,[{code:"missing-bank",voiceId:lower}]);
        return true;
      });
      check("local");
      console.log("PASS",JSON.parse(state.bytes).format,"two file banks, four conflicting reports, exact dual loss and fresh local retry");
      break;
    }
    if (recastOnly) {
      const handle=openStoredCast(state.bytes,state.sha256,project,approved);
      const session=createCastRecovery(state.bytes,state.sha256,raw,handle,approved);
      const runner=createRecoveryRunner(session);
      const selection=bankRecast ? {route:"second",binding:hello.routes.second} : voices[lead];
      const change={voiceId:lower,current:voices[lower],selection,
        policy:{...languagePolicies[lead],singerBinding:selection.binding}};
      const selected=bankRecast ? ["--bank","second",secondBank,secondPin] : [];
      const launches=[];
      const launch=()=>{
        const child=spawn(python,["-I","-B",file("cast_worker.py"),"--pin-profile",...opts,...selected],
          {windowsHide:true,stdio:["pipe","pipe","pipe"]});
        launches.push(child);
        return child;
      };
      const first=take.request.start+100;
      const original=session.read(48000,first,257);
      assert.throws(()=>session.exportRecast(),/no settled recast/);
      await assert.rejects(runner.run(10,launch,{change}),/render ticket/);
      await assert.rejects(runner.run(10,launch,{change,renderTicket:11,
        retry:{ticket:11,renderTicket:12,launch}}),/render ticket/);
      await assert.rejects(runner.run(10,launch,{change:{...change,policy:languagePolicies[lower]},
        renderTicket:11}),/language policy/);
      assert.equal(launches.length,0);
      const blocked=structuredClone(change);
      blocked.policy.ipaByLanguage={ja:["x"]};
      await assert.rejects(runner.run(10,launch,{change:blocked,renderTicket:11}),e=>{
        assert.match(e.message,/unsupported singer/);
        assert.match(JSON.stringify(e.checks),/unsupported-language/);
        return true;
      });
      assert.deepEqual(session.read(48000,first,257),original);
      const sent=[];
      const send=job=>{
        sent.push(job);
        return run([job])[1];
      };
      await assert.rejects(session.recover(hello,12,job=>{
        const report=send(job);
        if (pitch) report.pitchEdit.points[1].pointFrame++;
        else report.moves[0].fromTick++;
        return report;
      },{change,renderTicket:13}),/changed edit timing/);
      assert.equal(sent.length,1);
      assert.deepEqual(sent[0].eventPlan,jobs[i].eventPlan);
      assert.ok(!sent[0].castReview && !sent[0].previewSha256);
      let stalled;
      const holdReview=()=>{
        stalled=spawn(process.execPath,["-e",
          "console.log(process.argv[1]);process.stdin.resume()",JSON.stringify(hello)],
          {windowsHide:true,stdio:["pipe","pipe","pipe"]});
        return stalled;
      };
      await assert.rejects(runner.run(14,holdReview,{change,renderTicket:15,timeoutMs:60}),
        {phase:"preflight",ticket:14,code:"OSTF_RECOVERY_TIMEOUT"});
      assert.equal(stalled.killed,true);
      assert.deepEqual(session.read(48000,first,257),original);
      let resume;
      const delayed=session.recover(hello,16,()=>new Promise(resolve=>{resume=resolve;}),
        {change,renderTicket:17});
      session.useStored();
      assert.equal(await delayed,false);
      resume(null);
      assert.equal(await runner.run(18,holdReview,{change,renderTicket:19,timeoutMs:60,
        retry:{ticket:20,renderTicket:21,launch,timeoutMs:90000}}),true);
      assert.equal(stalled.killed,true);
      const current=session.read(48000,first,257);
      assert.equal(current.mode,"local");
      assert.deepEqual(current.packets.get(lead),original.packets.get(lead));
      assert.notDeepEqual(current.packets.get(lower),original.packets.get(lower));
      assert.deepEqual(session.activeChange(),change);
      const exported=session.exportRecast();
      const data=JSON.parse(exported.bytes),previous=JSON.parse(state.bytes);
      assert.notEqual(exported.sha256,state.sha256);
      assert.equal(hash(exported.bytes),exported.sha256);
      assert.deepEqual(data.cast.voices[lower],change.selection);
      assert.deepEqual(data.languagePolicies[lower],change.policy);
      assert.notDeepEqual(data.castReview,previous.castReview);
      for (const field of ["format","start","frames","voiceOrder","pitchEdit","pitchReceipt","boundaryMoves"])
        assert.deepEqual(data[field],previous[field]);
      const replacement=join(dir,"replacement.json"),archive=join(dir,"replacement.ostfp");
      writeFileSync(replacement,exported.bytes,{flag:"wx"});
      exported.bytes.fill(0);
      assert.deepEqual(session.exportRecast().bytes,readFileSync(replacement));
      const digest=node("bake_preview.mjs",[python,source,replacement,exported.sha256,archive,"--smooth-pickup-s",...selected]);
      assert.notEqual(digest,approved);
      const accepted=session.read(48000,data.start,data.frames).packets;
      for (const stored of [true,false]) {
        const out=join(dir,stored?"replacement-stored":"replacement-local");
        node("restore_cast.mjs",stored
          ? ["--stored",archive,replacement,exported.sha256,out,digest]
          : [python,source,replacement,exported.sha256,out,...opts,...selected]);
        for (const [n,id] of ids.entries())
          assert.deepEqual(readFileSync(join(out,n+".pcm")),accepted.get(id));
      }
      for (const [path,bytes,d] of [[project,session.exportRecast(),approved],[archive,state,digest]])
        assert.throws(()=>openStoredCast(bytes.bytes,bytes.sha256,path,d));
      if (bankRecast) {
        await assert.rejects(runner.run(22,launch,{onMissingBank:"stored"}),/invalid stored recovery policy/);
        assert.deepEqual(session.activeChange(),change);
        const fresh=readFileSync(replacement);
        const recipient=createCastRecovery(fresh,exported.sha256,raw,
          openStoredCast(fresh,exported.sha256,archive,digest),digest);
        const host=createRecoveryRunner(recipient);
        const policy={onMissingBank:"stored"};
        const unavailable=join(dir,"detached.json");
        const missing=ticket=>({mode:"stored",ticket,missing:[
          {voiceId:lower,route:"second",status:"missing-bank"}]});
        const check=mode=>{
          const got=recipient.read(48000,data.start,data.frames);
          assert.equal(got.mode,mode);
          assert.deepEqual(got.packets,accepted);
          // Compare the actual source samples on either side of a DAW block
          // boundary, including the interpolation tail. No device resampling.
          for (const rate of [44100,96000]) {
            const at=Math.ceil((data.start+997)*rate/48000);
            for (const pos of [at,at+257]) {
              const block=recipient.read(rate,pos,257);
              assert.equal(block.mode,mode);
              assert.equal(block.start,Math.floor(pos*48000/rate));
              for (const id of ids) {
                const packet=block.packets.get(id);
                assert.equal(packet.readBigUInt64LE(16),BigInt(block.start));
                const offset=24+2*(block.start-data.start);
                assert.deepEqual(packet.subarray(24),accepted.get(id).subarray(offset,offset+2*block.frames));
              }
            }
          }
        };
        renameSync(secondBank,unavailable);
        assert.deepEqual(await host.run(1,launch,policy),missing(1));
        check("stored");
        renameSync(unavailable,secondBank);
        assert.deepEqual(await host.run(2,launch,policy),{mode:"local",ticket:2});
        check("local");
        const wrong=structuredClone(hello);
        delete wrong.routes.second;
        const never=()=>assert.fail("unexpected score dispatch");
        await assert.rejects(recipient.recover(wrong,3,never,policy),
          e=>e.recovery.voices[0].status==="unregistered");
        wrong.missingBankPins={second:pin};
        await assert.rejects(recipient.recover(wrong,4,never,policy),
          e=>e.recovery.voices[0].status==="binding-mismatch");
        check("local");
        // A transport must not impersonate the receiver's missing-bank check.
        const forged=Object.assign(Error("transport failure"),{report:{canCheckArchive:true},
          recovery:{voices:missing(5).missing}});
        await assert.rejects(recipient.recover(hello,5,()=>{throw forged;},policy),e=>e===forged);
        check("local");
        let late;
        const suspended=recipient.recover(()=>new Promise(resolve=>{late=resolve;}),6,never,
          {...policy,startupTimeoutMs:30000});
        renameSync(secondBank,unavailable);
        assert.deepEqual(await host.run(7,launch,policy),missing(7));
        assert.deepEqual(await suspended,{mode:"superseded"});
        late(hello);
        check("stored");
        renameSync(unavailable,secondBank);
        assert.deepEqual(await host.run(8,launch,policy),{mode:"local",ticket:8});
        check("local");
        let gates=0,confirmations=0;
        const confirm=()=>{ confirmations++;return launch(); };
        const retry=ticket=>({...policy,retry:{ticket,launch:confirm}});
        function held(action) {
          return ()=>{
            const child=heldWorker(selected,()=>{gates++;action();});
            launches.push(child);
            return child;
          };
        }
        const remove=()=>renameSync(secondBank,unavailable);
        const restore=()=>renameSync(unavailable,secondBank);
        await assert.rejects(host.run(9,held(remove),policy),
          e=>e.recovery?.phase==="response" && e.recovery.voices[0].status==="missing-bank");
        check("local");
        restore();
        await assert.rejects(host.run(10,held(()=>{
          remove();
          writeFileSync(secondBank,readFileSync(bank));
        }),retry(11)),e=>e.recovery?.voices[0].fields[0]==="voicebank.sha256");
        assert.equal(confirmations,0);
        check("local");
        renameSync(secondBank,join(dir,"wrong-bank.json"));
        restore();
        assert.deepEqual(await host.run(12,held(remove),retry(13)),missing(13));
        assert.equal(confirmations,1);
        assert.equal(gates,3);
        check("stored");
        restore();
        assert.deepEqual(await host.run(14,launch,policy),{mode:"local",ticket:14});
        check("local");
        console.log("PASS post-render loss held cache, no spare retains local, digest change refused, fresh confirmation and return");
        assert.equal(hash(readFileSync(archive)),digest);
        console.log("PASS replacement bank stored/local twice, exact 2 x 5000 and 44.1/96 kHz seeks, stale pin, forged loss and unknown route refused");
      }
      const wait=session.recover(hello,22,()=>new Promise(()=>{}));
      assert.throws(()=>session.exportRecast(),/no settled recast/);
      session.useStored();
      assert.equal(await wait,false);
      assert.throws(()=>session.exportRecast(),/no settled recast/);
      assert.equal(hash(readFileSync(archive)),digest);
      console.log("PASS recast export",data.format,"stored + cold local 2 x 5000 frames, crossed approvals refused");
      assert.equal(launches.length,bankRecast?11:2);
      assert.ok(launches.every(c=>c.exitCode!==null || c.signalCode!==null));
      session.useStored();
      assert.deepEqual(session.read(48000,first,257),original);
      assert.equal(hash(readFileSync(project)),approved);
      console.log("PASS reviewed recast",JSON.parse(state.bytes).format,"language refusal, timing guard, preflight cancel/timeout, spare, stable lead, rollback");
      break;
    }
    function receipt(out,hybrid=false) {
      const info=JSON.parse(readFileSync(join(out,"receipt.json")));
      const data=JSON.parse(state.bytes);
      assert.equal(info.format,"offline-cast-receipt/1");
      assert.equal(info.ticket,hybrid?1:null);
      assert.equal(info.sourceSha256,hash(raw));
      assert.equal(info.stateSha256,state.sha256);
      assert.equal(info.writtenStateSha256,null);
      assert.equal(info.storedProjectSha256,approved);
      assert.equal(info.rateHz,48000);
      assert.equal(existsSync(join(out,"state.json")),false);
      assert.deepEqual(info.voices.map(v=>v.voiceId),ids);
      for (const [n,id] of ids.entries()) {
        const packet=readFileSync(join(out,n+".pcm"));
        assert.equal(packet.readBigUInt64LE(16),BigInt(info.startFrame));
        assert.equal(packet.readUInt32LE(12),info.frameCount);
        assert.equal(packet.length,24+2*info.frameCount);
        assert.deepEqual(info.voices[n],{voiceId:id,...data.cast.voices[id],
          requestId:data.requestIds[id],packetSha256:hash(packet),
          mode:hybrid && id===lead?"full":"stored"});
      }
      return info;
    }
    const restored=join(dir,"stored"+i);
    node("restore_cast.mjs",["--with-receipt","--stored",project,statePath,state.sha256,restored,approved]);
    const storedInfo=receipt(restored);
    const compare=out=>{
      assert.deepEqual(JSON.parse(readFileSync(join(out,"voices.json"))),ids);
      for (const [n,id] of ids.entries())
        assert.deepEqual(readFileSync(join(out,n+".pcm")),expected.get(id));
    };
    compare(restored);
    const missing=["--bank","alto",join(dir,"absent.json"),pin,
      ...(dual?["--bank","second",join(dir,"absent2.json"),secondPin]:[])];
    if (pitch) {
      const handle=openStoredCast(state.bytes,state.sha256,project,approved);
      assert.deepEqual(handle.saved(),expected);
      if (timeoutPlayback) {
        const child=spawn(python,["-I","-B",file("check_exit_worker.py"),"--pin-profile",...opts,
          ...registration,"--exit-on-render","--stall-render"],{windowsHide:true,stdio:["pipe","pipe","inherit"]});
        const lines=createInterface({input:child.stdout})[Symbol.asyncIterator]();
        const done=once(child,"close"),timer=setTimeout(()=>child.kill(),90000);
        const selected={request:take.request,reply:answers[i]};
        const change={voiceId:lower,current:voices[lower],selection:voices[lead],policy:languagePolicies[lead]};
        const archive={handle,approved};
        const written=[];
        let hub;
        try {
          const greeting=JSON.parse((await lines.next()).value);
          assert.deepEqual(greeting,hello);
          hub=createSharedSingerWorker(greeting,async (request,signal)=>{
            written.push(request.ticket);
            signal.addEventListener("abort",()=>child.kill(),{once:true});
            child.stdin.write(JSON.stringify(request)+"\n");
            const line=await lines.next();
            if (line.done) throw Error("worker lost");
            return JSON.parse(line.value);
          },10,{preflightMs:30000,renderMs:5000});
          const main=hub.editor(),queued=hub.editor();
          const [playback]=await Promise.all([
            main.runWithFallback(selected,ids,change,archive),
            assert.rejects(queued.runWithFallback(selected,ids,change,archive),
              {code:"OSTF_SINGER_TIMEOUT",ticket:13,phase:"render"})
          ]);
          assert.deepEqual(written,[11,12,13]);
          assert.deepEqual(playback.timeout,{phase:"render",ticket:13,timeoutMs:5000});
          assert.deepEqual([playback.mode,playback.rateHz,playback.start,playback.frames],
            ["stored",48000,35000,5000]);
          assert.equal(playback.stateSha256,state.sha256);
          assert.equal(playback.storedProjectSha256,approved);
          assert.deepEqual(playback.cast,selected.request.cast);
          assert.notDeepEqual(playback.cast.voices[lower],change.selection);
          assert.deepEqual(playback.packets,expected);
          assert.ok(playback.isCurrent());
          await done;
          assert.ok(child.killed);
          let lastBlock,queue;
          if (timeoutSeek) {
            assert.ok(native,"expected native CLAP directory");
            const {firstFrame,endFrame}=playback;
            assert.deepEqual([firstFrame,endFrame],[handle.firstFrame,handle.endFrame]);
            const full=prepareReviewedCast(jobs[0],reports[0],ids,15,firstFrame,endFrame-firstFrame);
            const [,cold]=run([full.request]);
            const reference=full.accept(cold);
            for (const [hz,first,count] of [[96000,203999,9600],[44100,32001,2000],
                [48000,102000,3000],[48000,firstFrame,3000],[48000,endFrame-1,1],[96000,71999,6]]) {
              const block=playback.readTransport(hz,first,count);
              assert.deepEqual([block.rateHz,block.first,block.count],[hz,first,count]);
              assert.equal(block.source.rateHz,48000);
              assert.ok(block.isCurrent());
              checkClap(dir,reference,block.source.packets,hz,first,count,block.pcmF32LE);
              if (count>1) {
                const cut=Math.floor(count/2)-1;
                const left=playback.readTransport(hz,first,cut);
                const right=playback.readTransport(hz,first+cut,count-cut);
                for (const id of ids) assert.deepEqual(
                  Buffer.concat([left.pcmF32LE.get(id),right.pcmF32LE.get(id)]),block.pcmF32LE.get(id));
              }
              lastBlock=block;
            }
            if (timeoutLoop) {
              const {timeline,ppq}=JSON.parse(raw);
              assert.deepEqual(timeline.tempoChanges,[{at:0,bpm:120},{at:1440,bpm:60}]);
              for (const hz of [44100,48000,96000]) {
                const tempoFrame=1440*60*hz/(ppq*120);
                const left=tempoFrame-721,right=tempoFrame+816,length=right-left;
                const cycle=playback.readTransport(hz,left,length);
                checkClap(dir,reference,cycle.source.packets,hz,left,length,cycle.pcmF32LE);
                const start=right-17,count=17+length*3+99;
                const block=playback.readLoop(hz,start,count,left,right);
                assert.deepEqual([block.wraps,block.nextFrame],[4,left+99]);
                const chunks=[];
                let cursor=start,total=0;
                for (const size of [1,16,257,512,1,1537,count-2324]) {
                  const part=playback.readLoop(hz,cursor,size,left,right);
                  chunks.push(part);
                  cursor=part.nextFrame;
                  total+=part.wraps;
                }
                assert.deepEqual([cursor,total],[block.nextFrame,block.wraps]);
                for (const id of ids) {
                  const pcm=cycle.pcmF32LE.get(id);
                  const expected=Buffer.concat([pcm.subarray(-68),pcm,pcm,pcm,pcm.subarray(0,396)]);
                  assert.deepEqual(block.pcmF32LE.get(id),expected);
                  assert.deepEqual(Buffer.concat(chunks.map(piece=>piece.pcmF32LE.get(id))),expected);
                }
                assert.throws(()=>playback.readLoop(hz,right,1,left,right),/invalid transport loop/);
                lastBlock=block;
              }
              const single=playback.readLoop(48000,endFrame-1,513,endFrame-1,endFrame);
              assert.deepEqual([single.wraps,single.nextFrame],[513,endFrame-1]);
              for (const id of ids) assert.deepEqual(single.pcmF32LE.get(id),
                Buffer.alloc(513*4,playback.readTransport(48000,endFrame-1,1).pcmF32LE.get(id)));
              assert.throws(()=>playback.readLoop(96000,72000,1,71999,2*endFrame),/outside stored loop/);
              assert.throws(()=>playback.readLoop(48000,35000,0,35000,36000),/invalid transport loop/);
              console.log("PASS 3 rates x 2 voices, 120 to 60 BPM, 4 wraps, 7 chunks, 513 single-frame wraps");
            }
            if (timeoutQueue) {
              queue=playback.createQueue();
              const peer=playback.createQueue();
              assert.throws(()=>queue.enqueue(1),/seek before/);
              peer.seek(48000,35000);
              peer.enqueue(257);
              const independent=peer.take(48000,35000,257);
              queue.seek(48000,36799,35279,36816);
              assert.equal(queue.enqueue(17),35279);
              queue.enqueue(512);
              const first=queue.take(48000,36799,17);
              assert.equal(first.wraps,1);
              assert.throws(()=>queue.seek(48000,36816,35279,36816),/invalid transport loop/);
              assert.ok(first.isCurrent());
              assert.throws(()=>queue.take(48000,35280,512),/unexpected transport/);
              assert.deepEqual(queue.take(48000,35279,512).pcmF32LE,
                playback.readTransport(48000,35279,512).pcmF32LE);
              queue.enqueue(257);
              queue.seek(48000,36799,35900,36805);
              assert.ok(!first.isCurrent());
              assert.throws(()=>queue.take(48000,35791,257),/empty transport/);
              assert.equal(queue.enqueue(17),35911);
              const routes=[...playback.readTransport(48000,36799,1).pcmF32LE.keys()];
              for (const [phase,exitCode] of [["exit",73],["partial",74],["stage",75]]) {
                for (const mode of ["recover","seek","twice","close","commitLoss"]) {
                  if (phase==="exit" && mode==="commitLoss") continue;
                  const transport=playback.createQueue(),workers=[];
                  transport.seek(48000,36799,35900,36805);
                  transport.enqueue(17);
                  transport.enqueue(512);
                  const publisher=openRecoveringReceiver(python,routes,(exe,voices)=>{
                    const fault=!workers.length || mode==="twice" ? phase : mode==="commitLoss" ? "exit" : null;
                    const child=openReceiver(exe,voices,fault?file("check_queue_"+fault+".py"):undefined);
                    workers.push(child);
                    if (workers.length===1) child.stopped.then(()=>{
                      if (mode==="seek") transport.seek(48000,36799,35900,36805);
                      if (mode==="close") publisher.close();
                    });
                    return child;
                  });
                  try {
                    const result=publisher.publish(transport,48000,36799,17);
                    await assert.rejects(publisher.publish(transport,48000,36799,17),/unavailable/);
                    if (mode==="recover") {
                      const {block,active,recovered}=await result;
                      assert.ok(recovered && block.isCurrent());
                      assert.equal(block.nextFrame,35911);
                      assert.deepEqual(await workers[1].current(),active);
                      const expected=playback.readLoop(48000,36799,17,35900,36805);
                      assert.deepEqual(active.planes,routes.map(id=>hash(expected.pcmF32LE.get(id))));
                      const next=await publisher.publish(transport,48000,35911,512);
                      assert.ok(!next.recovered);
                      assert.deepEqual(next.active.planes,routes.map(id=>
                        hash(playback.readTransport(48000,35911,512).pcmF32LE.get(id))));
                    } else {
                      await assert.rejects(result,/stale publication|disconnected|unavailable/);
                      if (mode==="twice") {
                        assert.equal(await workers[1].stopped,exitCode);
                        if (phase!=="exit") assert.equal(transport.take(48000,36799,17).nextFrame,35911);
                      }
                      if (mode==="commitLoss") assert.equal(await workers[1].stopped,73);
                      await assert.rejects(publisher.publish(transport,48000,35911,512),/unavailable/);
                    }
                    assert.equal(await workers[0].stopped,exitCode);
                    assert.equal(workers.length,["recover","twice","commitLoss"].includes(mode)?2:1);
                    console.log("PASS receiver loss",phase,mode,workers.length);
                  } finally {
                    publisher.close();
                    transport.close();
                  }
                }
              }
              const receiver=openReceiver(python,routes);
              const session=playback.createQueue();
              const select=()=>{
                session.seek(48000,36799,35900,36805);
                session.enqueue(17);
              };
              const stage=()=>receiver.stage(session,48000,36799,17);
              try {
                select();
                const a=await stage();
                assert.equal(await receiver.current(),null);
                const expectedActive={token:a.ticket.token,id:a.block.receipt.id,
                  planes:routes.map(id=>hash(a.block.pcmF32LE.get(id)))};
                assert.deepEqual(await receiver.commit(a),expectedActive);
                await assert.rejects(receiver.commit(a),/rejected/);
                session.enqueue(512);
                session.enqueue(1);
                const b=await receiver.stage(session,48000,35911,512);
                assert.deepEqual(await receiver.current(),expectedActive);
                await assert.rejects(receiver.stage(session,48000,b.block.nextFrame,1),/rejected/);
                await assert.rejects(receiver.discard(a),/rejected/);
                assert.deepEqual(await receiver.discard(b),expectedActive);
                await assert.rejects(receiver.commit(b),/rejected/);
                const c=await receiver.stage(session,48000,b.block.nextFrame,1);
                const current=await receiver.commit(c);
                assert.equal(current.id,c.block.receipt.id);
                assert.deepEqual(current.planes,routes.map(id=>hash(c.block.pcmF32LE.get(id))));
                select();
                const stale=await stage();
                select();
                await assert.rejects(receiver.commit(stale),/stale block/);
                assert.equal(await receiver.current(),null);
                const switching=await stage();
                const committing=receiver.commit(switching);
                select();
                await assert.rejects(committing,/stale block/);
                assert.equal(await receiver.current(),null);
                const preparing=stage();
                select();
                await assert.rejects(preparing,/stale queue receipt/);
                const final=await stage();
                await receiver.clear();
                await assert.rejects(receiver.commit(final),/rejected/);
                assert.equal(await receiver.current(),null);
                console.log("PASS persistent two-voice stage, commit, discard, busy retry, replay, seek during stage and commit, clear");
              } finally {
                receiver.close();
                session.close();
              }
              const probe=(packet,voices=routes)=>new Promise((resolve,reject)=>{
                const worker=execFile(python,["-I","-B",file("receive_queued.py"),...voices],
                  {windowsHide:true,timeout:10000},(error,stdout)=>{
                    if (error) return reject(error);
                    try { resolve(JSON.parse(stdout)); } catch (e) { reject(e); }
                  });
                worker.stdin.on("error",reject);
                worker.stdin.end(packet);
              });
              const send=prepare=>queue.deliver(48000,36799,17,prepare);
              await assert.rejects(send(p=>probe(p,[...routes].reverse())),/routing/);
              await assert.rejects(send(p=>probe(p.subarray(0,-1))),/invalid PCM/);
              await assert.rejects(send(p=>{
                p.writeFloatLE(NaN,p.length-4);
                return probe(p);
              }),/invalid PCM/);
              await assert.rejects(send(p=>{
                p[p.length-1]^=1;
                return probe(p);
              }),/invalid queue receipt/);
              let oldReceipt;
              const inFlight=send(async p=>oldReceipt=await probe(p));
              assert.throws(()=>queue.take(48000,36799,17),/in progress/);
              await assert.rejects(send(probe),/in progress/);
              queue.seek(48000,36799,35900,36805);
              queue.enqueue(17);
              await assert.rejects(inFlight,/stale queue receipt/);
              await assert.rejects(send(()=>oldReceipt),/invalid queue receipt/);
              const replaced=await send(probe);
              assert.ok(replaced.isCurrent());
              assert.throws(()=>queue.take(48000,36799,17),/empty/);
              console.log("PASS queued-voices/1 two voices, bad routing, truncation, NaN, corruption, busy, stale, replay and retry");
              for (const id of ids) {
                const end=playback.readTransport(48000,36799,6).pcmF32LE.get(id);
                const start=playback.readTransport(48000,35900,11).pcmF32LE.get(id);
                assert.deepEqual(replaced.pcmF32LE.get(id),Buffer.concat([end,start]));
              }
              queue.seek(48000,36799,35279,36816);
              assert.ok(!first.isCurrent() && !replaced.isCurrent());
              queue.seek(44100,32001);
              for (let i=0;i<64;i++) queue.enqueue(1);
              assert.throws(()=>queue.enqueue(1),/queue limit/);
              assert.equal(queue.take(44100,32001,1).nextFrame,32002);
              assert.equal(queue.enqueue(1),32066);
              queue.seek(96000,71999);
              assert.throws(()=>queue.enqueue(5760001),/queue limit/);
              assert.equal(queue.enqueue(512),72511);
              assert.throws(()=>queue.take(48000,71999,512),/unexpected transport/);
              lastBlock=await queue.deliver(96000,71999,512,probe);
              const window=playback.readTransport(96000,71999,512);
              checkClap(dir,reference,window.source.packets,96000,71999,512,lastBlock.pcmF32LE);
              assert.ok(independent.isCurrent() && lastBlock.isCurrent());
              peer.close();
              assert.ok(!independent.isCurrent() && lastBlock.isCurrent());
              assert.throws(()=>peer.enqueue(1),/closed transport/);
              queue.enqueue(257);
              console.log("PASS 2 queues, same-position loop replacement, rate switch, bounded read-ahead and isolated close");
            }
            assert.throws(()=>playback.readTransport(96000,2*endFrame-1,1),/outside/);
            assert.throws(()=>playback.readTransport(48000,endFrame,1),/outside/);
            assert.throws(()=>playback.readTransport(32000,35000,1),/interval/);
            assert.deepEqual(written,[11,12,13]);
            console.log("PASS timeout transport 6 CLAP windows, 2 voices, split F32 parity, edge refusals");
          }
          await hub.reconnect(hello,job=>run([job])[1]);
          if (lastBlock) {
            assert.equal(lastBlock.isCurrent(),false);
            if (queue) assert.throws(()=>queue.take(96000,72511,257),/stale stored transport/);
            assert.throws(()=>playback.readLoop(48000,35000,10,35000,36000),/stale stored transport/);
            assert.throws(()=>playback.readTransport(48000,35000,1),/stale stored transport/);
          }
          assert.equal(playback.isCurrent(),false);
          const live=await main.runWithFallback(selected,ids,change,archive);
          assert.equal(live.mode,"live");
          assert.deepEqual(live.request.cast.voices[lower],change.selection);
          assert.deepEqual(live.packets.get(lead),expected.get(lead));
          assert.notDeepEqual(live.packets.get(lower),expected.get(lower));
        } finally {
          if (child.exitCode===null && child.signalCode===null) child.kill();
          await done;
          clearTimeout(timer);
          await hub?.close();
        }
        for (const bad of [{handle,approved:"0".repeat(64)},{handle:{saved:()=>expected},approved}]) {
          const broken=createSharedSingerWorker(hello,job=>job.preflight?run([job])[1]:new Promise(()=>{}),
            20,{preflightMs:30000,renderMs:20});
          await assert.rejects(broken.editor().runWithFallback(selected,ids,change,bad),
            error=>/unverified timeout archive/.test(error.message) && error.cause.code==="OSTF_SINGER_TIMEOUT");
          await broken.close();
        }
        console.log("PASS render timeout 13, queued 14 rejected, saved /5 cast and 5000 frames exact, two false approvals refused, live switch after reconnect");
        continue;
      }
      if (sharedFallback) {
        const degraded=JSON.parse(execFileSync(python,["-I","-B",file("cast_worker.py"),
          "--pin-profile",...opts,...missing],{input:"",encoding:"utf8",windowsHide:true,timeout:120000}));
        let writes=0;
        const lost=async()=>{
          writes++;
          throw Object.assign(Error("fixture worker lost"),{code:"OSTF_WORKER_EXIT"});
        };
        const hub=createSharedSingerWorker(hello,lost);
        const editor=hub.editor();
        const change={voiceId:lower,current:voices[lower],selection:{route:"extended",binding:hello.routes.extended},
          policy:{...languagePolicies[lead],singerBinding:hello.routes.extended}};
        const attempt=()=>editor.run({request:take.request,reply:answers[i]},ids,change);
        const inspect=(worker,archive)=>hub.fallback(worker,state.bytes,state.sha256,raw,archive);
        await assert.rejects(inspect(degraded),/failed open/);
        await assert.rejects(attempt(),{code:"OSTF_WORKER_EXIT"});
        const info=await inspect(degraded);
        const uses=(dual?ids:[lower]).map(voiceId=>({voiceId,route:voices[voiceId].route,
          singer:voices[voiceId].binding.singer}));
        assert.deepEqual(info,{mode:"missing",missing:uses.map(row=>({...row,voicebank:hello.routes[row.route].voicebank}))});
        const recovery=hub.bankRecovery(degraded,state.bytes,state.sha256,raw);
        assert.deepEqual(recovery.banks,distinct ? uses.map(row=>({
          voicebank:hello.routes[row.route].voicebank,uses:[row]})) : [{voicebank:hello.routes.alto.voicebank,uses}]);
        recovery.banks[0].uses.length=0;
        assert.throws(()=>recovery.registrations(new Map()),/one location/);
        const selected=path=>new Map([[pin,path],...(distinct?[[secondPin,secondBank]]:[])]);
        assert.throws(()=>recovery.registrations(selected("relative.json")),/absolute bank/);
        assert.throws(()=>recovery.registrations(selected(source)),/digest mismatch|invalid formant bank size/);
        const moved=join(dir,"relocated.json");
        writeFileSync(moved,readFileSync(bank));
        const locations=selected(moved);
        if (dual) {
          const partial=structuredClone(degraded);
          delete partial.missingBankPins.second;
          partial.routes.second=hello.routes.second;
          const remaining=hub.bankRecovery(partial,state.bytes,state.sha256,raw);
          assert.deepEqual(remaining.banks[0].uses,[uses[0]]);
          assert.deepEqual(remaining.registrations(new Map([[pin,moved]])),["--bank","alto",moved,pin]);
          writeFileSync(moved,Buffer.concat([readFileSync(bank),Buffer.from(" ")]));
          assert.throws(()=>recovery.registrations(locations),/digest mismatch/);
          writeFileSync(moved,readFileSync(bank));
        }
        let args=recovery.registrations(locations);
        assert.deepEqual(args,uses.flatMap(({route})=>distinct && route==="second"
          ? ["--bank",route,secondBank,secondPin]:["--bank",route,moved,pin]));
        if (distinct) {
          const first=recovery.stage(new Map([[secondPin,secondBank]]));
          assert.equal(first.ready,false);
          assert.deepEqual(first.args,["--bank","second",secondBank,secondPin]);
          assert.deepEqual(first.remaining,[{voicebank:hello.routes.alto.voicebank,uses:[uses[0]]}]);
          const partial=JSON.parse(execFileSync(python,["-I","-B",file("cast_worker.py"),
            "--pin-profile",...opts,...missing.slice(0,4),...first.args],
            {input:"",encoding:"utf8",windowsHide:true,timeout:120000}));
          const saved=await inspect(partial,{handle,approved});
          assert.deepEqual(saved.packets,expected);
          assert.deepEqual(saved.missing,info.missing.slice(0,1));
          await assert.rejects(hub.reconnect(partial,()=>{}),/incompatible replacement/);
          first.args.fill("mutated");
          first.remaining.length=0;
          assert.throws(()=>recovery.stage(new Map([[pin,secondBank],[secondPin,moved]])),/digest mismatch/);
          assert.throws(()=>recovery.stage(new Map([["unknown",bank]])),/unknown bank/);
          const original=readFileSync(secondBank);
          writeFileSync(secondBank,Buffer.concat([original,Buffer.from(" ")]));
          assert.throws(()=>recovery.stage(new Map([[pin,moved]])),/digest mismatch/);
          writeFileSync(secondBank,original);
          const complete=recovery.stage(new Map([[pin,moved]]));
          assert.deepEqual(complete,{ready:true,remaining:[],args});
          args=complete.args;
          assert.ok(saved.isCurrent());
          console.log("PASS two distinct banks 2->1->0, partial OSTFP exact, swapped and changed paths rejected");
        }
        const relocated=jobs=>execFileSync(python,["-I","-B",file("cast_worker.py"),"--pin-profile",...opts,...args],
          {input:jobs.map(j=>JSON.stringify(j)+"\n").join(""),encoding:"utf8",windowsHide:true,timeout:120000})
          .trim().split("\n").map(line=>JSON.parse(line));
        const wrong=structuredClone(degraded);
        wrong.missingBankPins.alto="0".repeat(64);
        await assert.rejects(inspect(wrong,{handle,approved}),/expected missing saved bank/);
        const changed=structuredClone(degraded);
        if (dual) changed.missingBankPins.second="1".repeat(64);
        else changed.routes.extended.singer.version="other";
        await assert.rejects(inspect(changed,{handle,approved}),/expected missing saved bank/);
        await assert.rejects(inspect(degraded,{handle,approved:"0".repeat(64)}),/unverified singer archive/);
        await assert.rejects(inspect(degraded,{handle:{saved:()=>expected},approved}),/unverified singer archive/);
        const playback=await inspect(degraded,{handle,approved});
        assert.deepEqual([playback.mode,playback.rateHz,playback.start,playback.frames],
          ["stored",48000,35000,5000]);
        assert.deepEqual(playback.packets,expected);
        assert.ok(playback.isCurrent());
        assert.deepEqual(playback.readTransport(48000,35000,5000).source.packets,expected);
        await assert.rejects(attempt(),{code:"OSTF_WORKER_EXIT"});
        assert.equal(writes,1);
        let offline=false;
        let liveWorker;
        if (launchLoss) {
          let retired=0;
          const startWorker=async registrations=>{
            const child=spawn(python,["-I","-B",file("cast_worker.py"),"--pin-profile",...opts,...registrations],
              {windowsHide:true,stdio:["pipe","pipe","inherit"]});
            const lines=createInterface({input:child.stdout})[Symbol.asyncIterator]();
            const done=once(child,"close"),timer=setTimeout(()=>child.kill(),120000);
            const read=async()=>JSON.parse((await lines.next()).value);
            const close=async()=>{
              child.stdin.end();
              const [code]=await done;
              clearTimeout(timer);
              assert.equal(code,0);
              retired++;
            };
            try {
              return {hello:await read(),close,exchange:async job=>{
                if (offline) return lost();
                child.stdin.write(JSON.stringify(job)+"\n");
                return read();
              }};
            } catch (error) { await close(); throw error; }
          };
          let refused=0;
          await assert.rejects(recovery.launch(async()=>({
            hello:wrong,exchange:()=>assert.fail("invalid worker used"),close:async()=>{refused++;}
          })),/expected missing saved bank/);
          assert.equal(refused,1);
          assert.ok(playback.isCurrent());
          const unavailable=join(dir,"bank-away.json");
          const failed=await recovery.launch(selected=>{
            assert.deepEqual(selected,args);
            renameSync(secondBank,unavailable);
            return startWorker(selected);
          });
          assert.deepEqual(failed,{mode:"missing",remaining:[{voicebank:hello.routes.second.voicebank,uses:[uses[1]]}]});
          assert.equal(retired,1);
          assert.ok(playback.isCurrent());
          assert.deepEqual(handle.saved(),expected);
          await assert.rejects(recovery.launch(startWorker),/incomplete bank launch/);
          const restored=recovery.stage(new Map([[secondPin,unavailable]]));
          assert.ok(restored.ready);
          assert.deepEqual(restored.args.slice(0,4),["--bank","alto",moved,pin]);
          restored.args.fill("mutated");
          const stale=recovery.launch(async selected=>{
            const worker=await startWorker(selected);
            recovery.stage(new Map([[secondPin,unavailable]]));
            return worker;
          });
          await assert.rejects(stale,/stale bank launch/);
          assert.equal(retired,2);
          if (cancelLaunch) {
            let signal,release,ready;
            const gate=new Promise(resolve=>{release=resolve;});
            const opened=new Promise(resolve=>{ready=resolve;});
            const pending=recovery.launch(async (args,stop)=>{
              signal=stop;
              const worker=await startWorker(args);
              ready();
              await gate;
              return worker;
            });
            await Promise.race([opened,pending]);
            assert.throws(()=>recovery.stage(new Map([[pin,unavailable]])),/digest mismatch/);
            assert.equal(signal.aborted,false);
            let cleaned=false;
            const drained=recovery.cancel().then(()=>{cleaned=true;});
            assert.ok(signal.aborted);
            await Promise.resolve();
            assert.equal(cleaned,false);
            assert.ok(playback.isCurrent());
            release();
            await assert.rejects(pending,/stale bank launch/);
            await drained;
            assert.equal(retired,3);
            const cooperative=recovery.launch((args,stop)=>new Promise((_,reject)=>{
              stop.addEventListener("abort",()=>reject(stop.reason),{once:true});
            }));
            const rejected=assert.rejects(cooperative,{name:"AbortError"});
            recovery.stage(new Map([[secondPin,unavailable]]));
            await rejected;
            assert.deepEqual(handle.saved(),expected);
            console.log("PASS cancel drained delayed worker, valid stage aborted cooperative startup, invalid stage kept it");
          }
          if (timeoutLaunch) {
            const timed=async (open,ms=20)=>{
              let result;
              await assert.rejects(recovery.launch(open,ms),error=>{
                result=error;
                return error.code==="OSTF_BANK_STARTUP_TIMEOUT" && error.name==="TimeoutError" &&
                  error.timeoutMs===ms;
              });
              assert.ok(playback.isCurrent());
              assert.deepEqual(handle.saved(),expected);
              return result;
            };
            for (const ms of [0,NaN,1.5,2147483648])
              await assert.rejects(recovery.launch(()=>assert.fail("invalid deadline launched"),ms),/invalid bank startup/);
            const child=spawn(python,["-I","-B",file("check_stalled_cast.py"),"--hold-greeting"],
              {windowsHide:true,stdio:["pipe","pipe","pipe"]});
            const done=once(child,"close"),safety=setTimeout(()=>child.kill(),30000);
            try {
              const [marker]=await once(child.stderr,"data");
              assert.match(marker.toString(),/holding greeting/);
              const stalled=await timed(async (args,signal)=>{
                signal.addEventListener("abort",()=>child.kill(),{once:true});
                await done;
                signal.throwIfAborted();
                throw Error("unexpected greeting");
              },50);
              assert.equal((await stalled.cleanup).status,"rejected");
              assert.ok(child.killed);
            } finally {
              if (child.exitCode===null && child.signalCode===null) child.kill();
              await done;
              clearTimeout(safety);
            }
            let release;
            const late=await timed(()=>new Promise(resolve=>{release=resolve;}));
            await recovery.cancel();
            const lateWorker=await startWorker(recovery.registrations(new Map([[pin,moved],[secondPin,unavailable]])));
            release(lateWorker);
            assert.deepEqual(await late.cleanup,{status:"closed"});
            const problem=Error("late close failed");
            const broken=await timed(()=>new Promise(resolve=>{release=resolve;}));
            release({close:async()=>{throw problem;}});
            assert.deepEqual(await broken.cleanup,{status:"close-failed",error:problem});
            await timed(()=>new Promise(()=>{}));
            await recovery.cancel();
            assert.ok(recovery.isCurrent());
            console.log("PASS stalled CPython killed, late greeting closed, cleanup failure reported, never-settling launcher detached");
          }
          let competing,winningSignal;
          if (cancelLaunch) {
            const other=hub.bankRecovery(degraded,state.bytes,state.sha256,raw);
            other.stage(new Map([[pin,moved],[secondPin,unavailable]]));
            competing=assert.rejects(other.launch((args,signal)=>new Promise((_,reject)=>{
              signal.addEventListener("abort",()=>reject(signal.reason),{once:true});
            })),{name:"AbortError"});
          }
          const result=await recovery.launch((paths,signal)=>{
            winningSignal=signal;
            return startWorker(paths);
          });
          assert.equal(result.mode,"connected");
          liveWorker=result.worker;
          await competing;
          await recovery.cancel();
          assert.equal(winningSignal.aborted,false);
          console.log("PASS second bank vanished at launch, stored PCM retained, retired",retired,"single path restored");
        } else await hub.reconnect(relocated([])[0],job=>offline ? lost() : relocated([job])[1]);
        assert.equal(recovery.isCurrent(),false);
        assert.throws(()=>recovery.registrations(locations),/stale bank recovery/);
        assert.throws(()=>recovery.stage(locations),/stale bank recovery/);
        assert.equal(playback.isCurrent(),false);
        try {
          const live=await attempt();
          assert.deepEqual(live.packets.get(lead),expected.get(lead));
          assert.notDeepEqual(live.packets.get(lower),expected.get(lower));
          offline=true;
          await assert.rejects(attempt(),{code:"OSTF_WORKER_EXIT"});
        } finally { await liveWorker?.close(); }
        await hub.reconnect(hello,lost);
        await assert.rejects(attempt(),{code:"OSTF_WORKER_EXIT"});
        assert.equal(playback.isCurrent(),false);
        const current=await inspect(degraded,{handle,approved});
        assert.ok(current.isCurrent());
        if (cancelLaunch) {
          const retry=hub.bankRecovery(degraded,state.bytes,state.sha256,raw);
          retry.stage(new Map([[pin,moved],[secondPin,join(dir,"bank-away.json")]]));
          let barrier;
          const problem=Error("fixture cleanup failure");
          const unfinished=retry.launch(async (paths,signal)=>{
            barrier=hub.close();
            assert.equal(hub.close(),barrier);
            assert.ok(signal.aborted);
            return {hello,exchange:lost,close:async()=>{throw problem;}};
          });
          await Promise.all([assert.rejects(unfinished,error=>error===problem),
            assert.rejects(barrier,error=>error instanceof AggregateError && error.errors[0]===problem)]);
          console.log("PASS reentrant hub close reported cleanup failure");
        } else await hub.close();
        assert.equal(current.isCurrent(),false);
        if (dual && !distinct) console.log("PASS 2 missing routes, 1 verified location, both registrations restored");
        console.log("PASS shared /5 missing alto, verified OSTFP 35000+5000, wrong pin and version refused, live switch recovered");
        continue;
      }
      await checkBankChanges(handle,dir,project,approved,state);
      const {firstFrame,endFrame}=handle;
      const full=prepareReviewedCast(jobs[0],reports[0],ids,7,firstFrame,endFrame-firstFrame);
      const [,cold]=run([full.request]);
      const reference=full.accept(cold);
      const windows=[[48000,102000,3000],[44100,32000,2000],[96000,71999,6],[96000,203999,9600],
        [48000,firstFrame,3000],[48000,endFrame-1,1],[48000,102000,3000]];
      const hybridRun=jobs=>execFileSync(python,["-I","-B",file("cast_worker.py"),"--pin-profile",
        ...opts,...missing,"--hybrid","--reuse-hybrid","--fallback",project,approved],
        {input:jobs.map(job=>JSON.stringify(job)+"\n").join(""),encoding:"utf8",windowsHide:true,
          maxBuffer:8000000,timeout:180000}).trim().split("\n").map(line=>JSON.parse(line));
      const [helloMissing]=hybridRun([]);
      const player=createReviewedSeekPlayer();
      const exit=async()=>{throw Object.assign(Error("transport exit"),{code:"OSTF_WORKER_EXIT"});};
      let sends=0;
      const connect=(archive,send,greeting=helloMissing)=>{
        player.connect(state.bytes,state.sha256,raw,hello,exit,(_,inspect)=>{
          assert.equal(inspect(greeting).canCheckArchive,true);
          return {hello:greeting,archive,exchange:send,ticket:2};
        });
      };
      const seek=(ticket,start=102000,count=3000)=>{
        player.select(start,count);
        return player.dispatch(ticket);
      };
      const archive={handle,approved};
      const unexpected=()=>{++sends;throw Error("unexpected send");};
      for (const wrong of [undefined,{handle:{...handle},approved},{handle,approved:"0".repeat(64)}]) {
        connect(wrong,unexpected);
        await assert.rejects(seek(1),/unverified recovery archive|missing or changed route/);
      }
      const unrelated=structuredClone(helloMissing);
      unrelated.hybridPreview.projectSha256="0".repeat(64);
      connect(archive,unexpected,unrelated);
      await assert.rejects(seek(1),/unverified recovery archive/);
      connect(archive,unexpected);
      await assert.rejects(seek(1,endFrame,1),/outside stored window/);
      assert.equal(sends,0);
      const exchange=async job=>{
        ++sends;
        const [live,answer]=hybridRun([job]);
        assert.deepEqual(live,helloMissing);
        assert.equal(answer.voices[lower].reuse.mode,"stored");
        assert.equal(answer.voices[lead].reuse.mode,"full");
        return answer;
      };
      connect(archive,exchange);
      assert.deepEqual(await seek(1),handle.read(48000,102000,3000).packets);
      assert.deepEqual(await seek(3,35900,201),handle.read(48000,35900,201).packets);
      assert.equal(sends,2);
      const promote=(ticket,exchange,localHello=hello)=>{
        player.select(102000,3000);
        return player.dispatch(ticket,undefined,{hello:localHello,exchange});
      };
      const restored=handle.read(48000,102000,3000).packets;
      await assert.rejects(promote(4,unexpected,helloMissing),/missing or changed route/);
      let localSends=0;
      const local=job=>{
        ++localSends;
        assert.ok(!("previewSha256" in job) && !("castBytes" in job));
        const [current,answer]=run([job]);
        assert.deepEqual(current,hello);
        assert.ok(!answer.error && !answer.storedProjectSha256,answer.error);
        for (const id of ids) assert.equal(answer.voices[id].reuse.mode,"full");
        return answer;
      };
      await assert.rejects(promote(5,job=>{
        const answer=local(job);
        const data=Buffer.from(answer.voices[lower].state,"base64");
        data[24]^=1;
        answer.voices[lower].state=data.toString("base64");
        return answer;
      }),/local handoff differs/);
      assert.deepEqual(await seek(6),restored);
      let complete;
      const pending=promote(7,job=>{
        const answer=local(job);
        return new Promise(resolve=>{complete=()=>resolve(answer);});
      });
      player.select(35900,201);
      complete();
      assert.equal(await pending,null);
      assert.deepEqual(await player.dispatch(8),handle.read(48000,35900,201).packets);
      assert.equal(sends,4);
      assert.deepEqual(await promote(9,local),restored);
      assert.deepEqual(await seek(10,35900,201),handle.read(48000,35900,201).packets);
      assert.equal(localSends,4);
      assert.equal(sends,4);
      await assert.rejects(promote(11,unexpected),/requires archive recovery/);
      player.close();
      console.log("PASS /5 hybrid to local: missing bank, altered PCM and late handoff kept hybrid, two local cuts exact");
      console.log("PASS /5 recovery: missing lower bank stored, lead live, two seeks and five refusals");
      const plans=windows.map((window,i)=>handle.prepareSeek(raw,helloMissing,i+1,...window));
      const [, ...replies]=hybridRun(plans.map(p=>p.request));
      for (const [index,[hz,first,count]] of windows.entries()) {
        const {start,frames,packets:stored}=handle.read(hz,first,count);
        const reply=replies[index];
        const packets=plans[index].accept(reply);
        assert.deepEqual(packets,stored);
        assert.equal(reply.voices[lead].reuse.mode,index?"reused":"full");
        assert.equal(reply.voices[lower].reuse.mode,"stored");
        assert.equal(start,Math.floor(first*48000/hz));
        assert.equal(start+frames,Math.ceil((first+count-1)*48000/hz)+1);
        assert.deepEqual([...packets.keys()],ids);
        checkClap(dir,reference,packets,hz,first,count);
        for (const [id,p] of packets) {
          assert.equal(p.readBigUInt64LE(16),BigInt(start));
          assert.equal(p.readUInt32LE(12),frames);
          const offset=24+2*(start-firstFrame);
          assert.deepEqual(p.subarray(24),reference.get(id).subarray(offset,offset+2*frames));
          p.fill(0);
        }
      }
      assert.deepEqual(handle.saved(),expected);
      assert.throws(()=>handle.read(48000,endFrame,1),/outside/);
      assert.throws(()=>handle.read(96000,2*endFrame-1,1),/outside/);
      assert.throws(()=>handle.read(48000,0,0),/interval/);
      if (firstFrame) assert.throws(()=>handle.read(48000,firstFrame-1,1),/outside/);
      const out=join(dir,"seek");
      node("restore_cast.mjs",["--with-receipt","--stored-seek",project,statePath,state.sha256,out,approved,"48000","102000","3000"]);
      const storedCut=receipt(out);
      assert.deepEqual(storedCut.transport,{rateHz:48000,startFrame:102000,frameCount:3000});
      assert.ok(!Object.hasOwn(storedInfo,"transport"));
      const cd=join(dir,"stored-44100");
      node("restore_cast.mjs",["--with-receipt","--stored-seek",project,statePath,state.sha256,cd,approved,"44100","32000","2000"]);
      const cdCut=receipt(cd);
      assert.deepEqual(cdCut.transport,{rateHz:44100,startFrame:32000,frameCount:2000});
      assert.deepEqual([cdCut.startFrame,cdCut.frameCount],[34829,2178]);
      const moved=handle.read(48000,102000,3000);
      ids.forEach((id,n)=>assert.deepEqual(readFileSync(join(out,n+".pcm")),moved.packets.get(id)));
      for (const id of ids) {
        const wrong=structuredClone(replies[0]);
        const pcm=Buffer.from(wrong.voices[id].state,"base64");
        pcm[24]^=1;
        wrong.voices[id].state=pcm.toString("base64");
        assert.throws(()=>plans[0].accept(wrong),/audio differs/);
      }
      assert.throws(()=>plans[0].accept(replies.at(-1)),/stale ticket/);
      assert.throws(()=>handle.prepareSeek(raw,helloMissing,9,48000,endFrame,1),/outside/);
      const cli=join(dir,"hybrid-seek");
      node("restore_cast.mjs",["--with-receipt",python,source,statePath,state.sha256,cli,"--hybrid-seek",
        project,approved,"48000","102000","3000",...opts,...missing]);
      ids.forEach((id,n)=>assert.deepEqual(readFileSync(join(cli,n+".pcm")),moved.packets.get(id)));
      const hybridCut=receipt(cli,true);
      assert.deepEqual(hybridCut.transport,storedCut.transport);
      assert.deepEqual(hybridCut.voices.map(v=>v.packetSha256),storedCut.voices.map(v=>v.packetSha256));
      const rateOut=join(dir,"hybrid-96");
      node("restore_cast.mjs",["--with-receipt",python,source,statePath,state.sha256,rateOut,"--hybrid-seek",
        project,approved,"96000","71999","6",...opts,...missing]);
      const transport=receipt(rateOut,true);
      assert.deepEqual(transport.transport,{rateHz:96000,startFrame:71999,frameCount:6});
      assert.deepEqual([transport.startFrame,transport.frameCount],[35999,4]);
      const cut=handle.read(96000,71999,6);
      ids.forEach((id,n)=>assert.deepEqual(readFileSync(join(rateOut,n+".pcm")),cut.packets.get(id)));
      console.log("PASS stored and hybrid JSON cuts; 96 kHz request maps to 48 kHz [35999,36003)");
      // Simulate a host that retained only accepted receipt files and PCM.
      const parts=(hz,first,counts,hybrid=false)=>{
        let at=first;
        return counts.map((count,index)=>{
          const target=join(dir,"part-"+hz+"-"+hybrid+"-"+index);
          const interval=[hz,at,count].map(String);
          const args=hybrid
            ? [python,source,statePath,state.sha256,target,"--hybrid-seek",project,approved,...interval,...opts,...missing]
            : ["--stored-seek",project,statePath,state.sha256,target,approved,...interval];
          node("restore_cast.mjs",["--with-receipt",...args]);
          at+=count;
          const receipt=JSON.parse(readFileSync(join(target,"receipt.json")));
          const order=JSON.parse(readFileSync(join(target,"voices.json")));
          const packets=new Map(order.map((id,n)=>[id,readFileSync(join(target,n+".pcm"))]));
          return {receipt,packets,target};
        });
      };
      function joinDirs(rows,hz,first,count,label,refuse=null,approval=approved) {
        const output=join(dir,"joined-"+label);
        const args=["--join-receipts",statePath,state.sha256,String(hz),String(first),String(count),
          output,...(approval?["--archive",project,approval]:[]),...rows.map(row=>row.target)];
        if (refuse) {
          assert.throws(()=>node("restore_cast.mjs",args),e=>refuse.test(e.stderr));
          assert.ok(!existsSync(output));
          return;
        }
        const digest=node("restore_cast.mjs",args);
        const data=readFileSync(join(output,"join.json"));
        assert.equal(hash(data),digest);
        const summary=JSON.parse(data);
        assert.equal(summary.format,"offline-cast-join/1");
        assert.deepEqual(summary.transport,{rateHz:hz,startFrame:first,frameCount:count});
        assert.equal(summary.stateSha256,state.sha256);
        assert.equal(summary.storedProjectSha256,approved);
        assert.equal(summary.sourceSha256,hash(raw));
        assert.deepEqual(summary.parts,rows.map(({target,receipt:r})=>({
          receiptSha256:hash(readFileSync(join(target,"receipt.json"))),
          ticket:r.ticket,transport:r.transport,modes:r.voices.map(v=>v.mode)})));
        assert.deepEqual(JSON.parse(readFileSync(join(output,"voices.json"))),ids);
        const region=handle.read(hz,first,count);
        assert.deepEqual([summary.rateHz,summary.startFrame,summary.frameCount],[48000,region.start,region.frames]);
        ids.forEach((id,n)=>{
          const packet=readFileSync(join(output,n+".pcm"));
          assert.deepEqual(packet,region.packets.get(id));
          assert.equal(summary.voices[n].voiceId,id);
          assert.equal(summary.voices[n].packetSha256,hash(packet));
        });
        const rendered=join(dir,"float-"+label);
        execFileSync(python,["-I","-B",file("read_join.py"),output,digest,String(hz),
          String(first),String(count),rendered],{windowsHide:true});
        const playback=JSON.parse(readFileSync(join(rendered,"playback.json")));
        assert.equal(playback.joinSha256,digest);
        assert.deepEqual([playback.rateHz,playback.startFrame,playback.frameCount],[hz,first,count]);
        assert.deepEqual(playback.voices.map(v=>v.voiceId),ids);
        ids.forEach((id,n)=>{
          const packet=region.packets.get(id);
          const pcm=readFileSync(join(rendered,n+".f32le"));
          assert.equal(pcm.length,count*4);
          assert.equal(playback.voices[n].sha256,hash(pcm));
          const sample=i=>packet.readInt16LE(24+2*(i-region.start));
          for (let j=0;j<count;j++) {
            const tick=(first+j)*48000,i=Math.floor(tick/hz),r=tick%hz;
            const ref=(sample(i)*(hz-r)+(r?sample(i+1)*r:0))/(32768*hz);
            assert.equal(pcm.readFloatLE(j*4),Math.fround(ref));
          }
        });
        if (native) {
          const external=new Map(playback.voices.map((v,n)=>[v.voiceId,readFileSync(join(rendered,n+".f32le"))]));
          const joined=new Map(ids.map((id,n)=>[id,readFileSync(join(output,n+".pcm"))]));
          checkClap(dir,reference,joined,hz,first,count,external);
        }
        console.log("PASS pinned float playback",label,hz,first,count);
      }
      const combine=(rows,hz=96000,first=71999,count=6,approval=approved)=>
        joinTransportReceipts(rows,state.bytes,state.sha256,hz,first,count,approval);
      for (const [hz,first,counts] of [[44100,32000,[1234,766]],[48000,102000,[999,2001]],
                                      [96000,71999,[1,1,4]]]) {
        const count=counts.reduce((a,b)=>a+b);
        const rows=parts(hz,first,counts);
        joinDirs(rows,hz,first,count,"stored-"+hz);
        assert.deepEqual(combine(rows,hz,first,count),handle.read(hz,first,count).packets);
        if (hz!==96000) continue;
        const [a,b,c]=rows;
        assert.equal(b.receipt.frameCount,1);
        assert.throws(()=>combine([a,c]),/discontinuous/);
        assert.throws(()=>combine([a,b,b,c]),/discontinuous/);
        assert.throws(()=>combine([a,b]),/incomplete/);
        assert.throws(()=>combine(rows,hz,first,count,"0".repeat(64)),/unapproved/);
        const bad={receipt:structuredClone(b.receipt),packets:new Map(b.packets)};
        bad.receipt.voices[0].binding.singer.version+=".other";
        assert.throws(()=>combine([a,bad,c]),/changed receipt voice/);
        bad.receipt=structuredClone(b.receipt);
        bad.receipt.stateSha256="0".repeat(64);
        assert.throws(()=>combine([a,bad,c]),/wrong receipt snapshot/);
        bad.receipt=structuredClone(b.receipt);
        const conflict=Buffer.from(b.packets.get(lower));
        conflict[24]^=1;
        bad.packets.set(lower,conflict);
        assert.throws(()=>combine([a,bad,c]),/wrong receipt packet/);
        bad.receipt.voices[0].packetSha256=hash(conflict);
        assert.throws(()=>combine([a,bad,c]),/conflicting interpolation sample/);
        const mixed=parts(hz,first,[1,5],true);
        assert.deepEqual(combine(mixed),cut.packets);
        assert.throws(()=>combine([a,mixed[1]]),/changed audio source/);
        joinDirs(mixed,hz,first,count,"hybrid");
        joinDirs([a,c],hz,first,count,"gap",/discontinuous/);
        joinDirs([a,mixed[1]],hz,first,count,"switch",/changed audio source/);
        joinDirs(rows,hz,first,count,"unpinned",/unapproved receipt archive/,null);
        writeFileSync(join(b.target,"voices.json"),JSON.stringify([...ids].reverse()));
        joinDirs(rows,hz,first,count,"order",/wrong directory voice order/);
        writeFileSync(join(b.target,"voices.json"),JSON.stringify(ids));
        // Even an internally consistent changed packet and receipt must
        // disagree with the separately approved archive at the first sample.
        const altered=Buffer.from(a.packets.get(lower));
        altered[24]^=1;
        const rewritten=structuredClone(a.receipt);
        rewritten.voices[0].packetSha256=hash(altered);
        writeFileSync(join(a.target,"0.pcm"),altered);
        writeFileSync(join(a.target,"receipt.json"),JSON.stringify(rewritten));
        joinDirs(rows,hz,first,count,"rewritten",/differ from approved archive/);
        console.log("PASS CLI joins: four exact directories, five refusals before output");
      }
      console.log("PASS receipt joins: stored 44.1/48/96, hybrid 96, shared single sample, nine refusals");
      console.log("PASS 7 hybrid seeks, 6 live reuses, stored alto, altered PCM and stale ticket refused");
      console.log("PASS offline seeks vs cold pair",firstFrame,endFrame,"44.1/48/96 kHz, CLI",native?"and CLAP":"");
    }
    if (pitch) {
      const other=JSON.parse(state.bytes);
      other.pitchEdit.points[0].cents++;
      other.pitchReceipt.points[0].cents++;
      const bytes=Buffer.from(JSON.stringify(other));
      const state2=join(dir,"other.json"),out=join(dir,"other");
      writeFileSync(state2,bytes);
      assert.throws(()=>node("restore_cast.mjs",["--stored",project,state2,hash(bytes),out,approved]),
        e=>e.stderr.includes("stored edits or render profile mismatch"));
      assert.ok(!existsSync(out));
      console.log("PASS /5 rejected different pitch state for the same score and cast");
    }
    const restore=(out,archive,digest,bankPin)=>node("restore_cast.mjs",
      ["--with-receipt",python,source,statePath,state.sha256,out,"--on-missing-bank",archive,digest,...opts,
       "--bank","alto",join(dir,"absent.json"),bankPin]);
    const auto=join(dir,"auto"+i);
    restore(auto,project,approved,pin);
    compare(auto);
    assert.deepEqual(receipt(auto),storedInfo);
    const refused=join(dir,"refused");
    const hybrid=join(dir,"hybrid"+i);
    const hybridArgs=[file("restore_cast.mjs"),"--with-receipt",python,source,statePath,state.sha256,hybrid,
      "--hybrid-preview",project,approved,...opts,...missing];
    const result=spawnSync(process.execPath,hybridArgs,{encoding:"utf8",windowsHide:true,timeout:120000});
    assert.equal(result.status,0,result.stderr);
    assert.deepEqual(JSON.parse(result.stderr.trim().split("\n").at(-1)).sources,
      {[lead]:"full",[lower]:"stored"});
    compare(hybrid);
    const hybridInfo=receipt(hybrid,true);
    assert.deepEqual(hybridInfo.voices.map(v=>v.packetSha256),storedInfo.voices.map(v=>v.packetSha256));
    console.log("PASS stored, missing bank and hybrid JSON receipts",i);
    if (i===0) {
      const cmd=["-I","-B",file("cast_worker.py"),"--pin-profile",...opts,...missing,
        "--hybrid","--reuse-hybrid","--fallback",project,approved];
      const invoke=jobs=>execFileSync(python,cmd,{input:jobs.map(j=>JSON.stringify(j)+"\n").join(""),
        encoding:"utf8",windowsHide:true,timeout:120000}).trim().split("\n").map(x=>JSON.parse(x));
      const [greeting]=invoke([]);
      const load=ticket=>restoreCastState(state.bytes,state.sha256,raw,greeting,ticket,approved);
      const first=load(1),second=load(2);
      const changed=structuredClone(load(3).request);
      changed.languagePolicies[lead].ipaByLanguage.es.push("e");
      const wrongState={...load(4).request,previewSha256:"0".repeat(64)};
      // Keep the outer selection consistent with a stale negotiation digest.
      // The worker must rebuild the actual jobs even on a warm cache hit.
      const stale=load(5).request;
      const reviewSha256="1".repeat(64);
      const binding={cast:stale.cast,renderProfile:stale.renderProfile,eventPlan:stale.eventPlan,
        languagePolicies:stale.languagePolicies,reviewSha256};
      const sorted=(_,v)=>v && typeof v==="object" && !Array.isArray(v)
        ? Object.fromEntries(Object.keys(v).sort().map(k=>[k,v[k]])) : v;
      stale.castReview={reviewSha256,bindingSha256:hash(JSON.stringify(binding,sorted))};
      const [,a,b,denied,bad,staleReply]=invoke([first.request,second.request,changed,wrongState,stale]);
      assert.equal(staleReply.error,"stale hybrid render review");
      assert.ok(!staleReply.voices);
      if (pitch) {
        const wrong=structuredClone(a);
        wrong.eventPlan.pitchEdit.points[1].pointFrame++;
        assert.throws(()=>first.accept(wrong),/pitch timing/);
        console.log("PASS /5 changed both voices, refused altered archived and hybrid pitch timing");
      }
      assert.deepEqual(first.accept(a),expected);
      assert.deepEqual(second.accept(b),expected);
      assert.equal(b.voices[lead].reuse.mode,"reused");
      assert.equal(b.voices[lower].reuse.mode,"stored");
      assert.match(denied.error,/stale cast review/);
      assert.match(bad.error,/unconfirmed/);
      assert.ok(!denied.voices && !bad.voices);
      for (const mutate of [r=>r.previewSha256="0".repeat(64),r=>delete r.languagePolicies,
           r=>r.voices[lead].reuse.mode="stored",r=>r.eventPlan.moves[0].toTick++]) {
        const wrong=structuredClone(a);
        mutate(wrong);
        assert.throws(()=>first.accept(wrong),/cast:/);
      }
      console.log("PASS hybrid reviewed repeat, policy and state refusals, four altered replies");
    }
    if (!i) {
      assert.throws(()=>restore(refused,project,"0".repeat(64),pin));
      assert.throws(()=>restore(refused,project,approved,"0".repeat(64)));
    } else {
      const previous=archives[i-1];
      if (i===2) assert.deepEqual(previous.expected,expected);
      assert.throws(()=>restore(refused,previous.project,previous.approved,pin),
        e=>e.stderr.includes("stored edits or render profile mismatch"));
    }
    assert.ok(!existsSync(refused));
    archives.push({project,approved,expected});
    console.log("PASS reviewed archive",i,"explicit, missing-bank and hybrid, 2 x 5000 frames");
  }
  if (!pitch && !recastOnly && !bankConflict) {
    // The earlier format uses the same CLI but has no language review.
    const legacy={...takes[0].request,ticket:7};
    delete legacy.castReview;
    delete legacy.languagePolicies;
    const [,reply]=run([legacy]);
    const expected=receiveCast(legacy,reply,ids);
    const old=savePreviewCastState(legacy,reply,ids);
    const statePath=join(dir,"legacy.json"),project=join(dir,"legacy.ostfp"),out=join(dir,"legacy");
    writeFileSync(statePath,old.bytes);
    const approved=node("bake_preview.mjs",[python,source,statePath,old.sha256,project,
      "--smooth-pickup-s",...registration]);
    assert.throws(()=>node("restore_cast.mjs",["--stored",project,join(dir,"0.json"),
      hash(readFileSync(join(dir,"0.json"))),out,approved]),
      e=>e.stderr.includes("stored edits or render profile mismatch"));
    assert.ok(!existsSync(out));
    node("restore_cast.mjs",["--stored",project,statePath,old.sha256,out,approved]);
    for (const [n,id] of ids.entries())
      assert.deepEqual(readFileSync(join(out,n+".pcm")),expected.get(id));
    const hybridOld=join(dir,"old-hybrid");
    node("restore_cast.mjs",[python,source,statePath,old.sha256,hybridOld,"--hybrid-preview",
      project,approved,...opts,"--bank","alto",join(dir,"absent.json"),pin]);
    for (const [n,id] of ids.entries())
      assert.deepEqual(readFileSync(join(hybridOld,n+".pcm")),expected.get(id));
    assert.deepEqual(readFileSync(source),raw);
    console.log("PASS /3 remains readable but cannot stand in for /4");
  }
} finally {
  rmSync(dir,{recursive:true,force:true});
}
