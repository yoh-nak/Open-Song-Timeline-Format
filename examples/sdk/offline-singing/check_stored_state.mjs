// Fixture issuer and two independent consumers. The playback process gets no singer.
import assert from "node:assert/strict";
import {execFileSync,spawn} from "node:child_process";
import {once} from "node:events";
import {createRecoveryRunner} from "./clap/paired_worker.mjs";
import {createInterface} from "node:readline";
import {createHash} from "node:crypto";
import {existsSync,readFileSync,writeFileSync,renameSync} from "node:fs";
import {join} from "node:path";
import {fileURLToPath} from "node:url";
import {sourceWindow,inspectCastState,saveCastState,saveArchiveCastState,restoreCastState,receiveCast} from "./cast_receiver.mjs";
import {playStoredCast,assessCastRecall,createCastRecovery} from "./play_stored_cast.mjs";

const [python,root,approved,mixPin,bankPin,...flags]=process.argv.slice(2);
const native=flags.at(-2)==="--clap-dir" ? flags.splice(-2)[1] : null;
const file=name=>fileURLToPath(new URL(name,import.meta.url));
const bank=join(root,"host.formants.json"),project=join(root,"group.ostfp");
const score=readFileSync(file("mixed.ostf")),saved=readFileSync(join(root,"cast.json"));
const ids=["voice.lower","voice.lead"],options=["--bank","alto",bank,bankPin,...flags];
const worker=["-I","-B",file("cast_worker.py"),"--pin-profile",...options];
const run=input=>execFileSync(python,worker,{input,encoding:"utf8",windowsHide:true,
  maxBuffer:4000000,timeout:120000}).trim().split("\n").map(line=>JSON.parse(line));
const [hello]=run("");
const jobs=[[21000,231480],[103501,5001]].map(([start,frames],i)=>({
  protocol:hello.protocol,ticket:i+1,score:score.toString("base64"),cast:JSON.parse(saved),
  castBytes:saved.toString("base64"),renderProfile:hello.renderProfile,start,frames}));
// A different lower singer makes a stuck pre-switch player observable in CLAP.
const inputs=[...jobs];
if (native) {
  const other=structuredClone(jobs[1]);
  other.ticket=3;
  other.cast.voices["voice.lower"]=structuredClone(other.cast.voices["voice.lead"]);
  other.castBytes=Buffer.from(JSON.stringify(other.cast)).toString("base64");
  inputs.push(other);
}
const [,full,region,otherReply]=run(inputs.map(job=>JSON.stringify(job)+"\n").join(""));
const prior=native ? receiveCast(inputs[2],otherReply,ids) : null;
const local=saveCastState(jobs[0],full,ids);
assert.throws(()=>playStoredCast(local.bytes,local.sha256,project,approved),/missing archive/);
assert.deepEqual(restoreCastState(local.bytes,local.sha256,score,hello,1).accept(full),
  receiveCast(jobs[0],full,ids));
const state=saveArchiveCastState(jobs[0],full,ids);
if (flags.length) {
  assert.equal(hello.renderProfile.settingsId,"pickup-smooth.nasals-linked/1");
  // Keep request IDs, PCM, score and cast unchanged. Only the advertised profile differs.
  for (const change of [{settingsId:"pickup-anchored.nasals-linked/1"},{engineSha256:"0".repeat(64)}]) {
    const wrong=JSON.parse(state.bytes);
    Object.assign(wrong.renderProfile,change);
    const bytes=Buffer.from(JSON.stringify(wrong));
    assert.throws(()=>playStoredCast(bytes,createHash("sha256").update(bytes).digest("hex"),project,approved),
      e=>e.stderr?.toString().includes("stored edits or render profile mismatch"));
  }
  console.log("PASS independent engine and clock mismatch refusals");
}
const statePath=join(root,"take.json");
writeFileSync(statePath,state.bytes);
const fresh=(name,args)=>{
  const out=join(root,name);
  execFileSync(process.execPath,[file("restore_cast.mjs"),...args(out)],{timeout:150000,windowsHide:true});
  assert.deepEqual(JSON.parse(readFileSync(join(out,"voices.json"))),ids);
  for (const [i,id] of ids.entries())
    assert.deepEqual(readFileSync(join(out,i+".pcm")),Buffer.from(full.voices[id].state,"base64"));
};
const inspect=h=>inspectCastState(state.bytes,state.sha256,score,h);
assert.deepEqual(inspect(hello).voices.map(v=>v.status),["available","available"]);
assert.ok(inspect(hello).local && !inspect(hello).canCheckArchive);
const stale=structuredClone(hello);
stale.routes.alto.voicebank.version="different";
assert.deepEqual(inspect(stale).voices[0].fields,["voicebank.version"]);
assert.ok(!inspect(stale).canCheckArchive);
assert.throws(()=>restoreCastState(state.bytes,state.sha256,score,stale,1),
  e=>e.report.voices[0].status==="binding-mismatch");
const viaHost=(out,pin,opts)=>[python,file("mixed.ostf"),statePath,state.sha256,out,
  "--on-missing-bank",project,pin,...opts];
const zero="0".repeat(64);
// An invalid archive approval must not affect a completely local restore.
fresh("live",out=>viaHost(out,zero,options));
renameSync(bank,bank+".offline");
if (flags.length) {
  const fallback=["--fallback",project,approved,"--hybrid","--reuse-hybrid"];
  // Same local score and cast, but no alias or a different local pickup clock.
  for (const [opts,reason] of [[flags,/requires registered banks/],
      [options.map(x=>x==="--smooth-pickup-s"?"--anchor-pickup-s":x),/unconfirmed/]]) {
    const cmd=[...worker.slice(0,4),...opts,...fallback];
    const invoke=input=>execFileSync(python,cmd,{input,encoding:"utf8",windowsHide:true,timeout:30000});
    const greeting=JSON.parse(invoke(""));
    const request={...jobs[1],renderProfile:greeting.renderProfile};
    const [,answer]=invoke(JSON.stringify(request)+"\n").trim().split("\n").map(x=>JSON.parse(x));
    assert.match(answer.error,reason);
    assert.ok(!answer.voices);
  }
  const child=spawn(python,[...worker,...fallback],{windowsHide:true,stdio:["pipe","pipe","inherit"]});
  const closed=once(child,"close"),timer=setTimeout(()=>child.kill(),120000);
  const lines=createInterface({input:child.stdout})[Symbol.asyncIterator]();
  const read=async()=>JSON.parse((await lines.next()).value);
  try {
    assert.deepEqual((await read()).renderProfile,hello.renderProfile);
    let ticket=0;
    const check=async(index,modes)=>{
      const job={...jobs[index],ticket:++ticket};
      child.stdin.write(JSON.stringify(job)+"\n");
      const reply=await read();
      assert.ok(!reply.error,reply.error);
      assert.deepEqual(ids.map(id=>reply.voices[id].reuse.mode),modes);
      assert.equal(reply.storedProjectSha256,modes.includes("stored")?approved:undefined);
      if (modes.includes("stored")) {
        const bad={...reply,unregistered:reply.missingBanks,missingBanks:[]};
        assert.throws(()=>receiveCast(job,bad,ids,approved),/unregistered profiled fallback/);
      }
      const packets=receiveCast(job,reply,ids,approved);
      assert.deepEqual(packets,receiveCast(jobs[index],index?region:full,ids));
      return packets;
    };
    const whole=await check(0,["stored","full"]);
    const seek=await check(1,["stored","reused"]);
    renameSync(bank+".offline",bank);
    const recovered=await check(1,["full","full"]);
    renameSync(bank,bank+".offline");
    const lost=await check(1,["stored","full"]);
    if (native) {
      for (const [hz,first,count] of [[44100,95092,4594],[48000,103501,5000],[96000,207002,10000]]) {
        const {start,frames}=sourceWindow(hz,first,count);
        assert.equal(start,jobs[1].start);
        assert.ok(frames<=jobs[1].frames);
        function stage(name,packets) {
          for (const [id,bytes] of packets) {
            const out=Buffer.from(name==="whole"?bytes:bytes.subarray(0,24+2*frames));
            if (name!=="whole") out.writeUInt32LE(frames,12);
            writeFileSync(join(root,name+"-"+id.slice(6)),out);
          }
        }
        stage("whole",whole);
        stage("prior",prior);
        stage("live",recovered);
        writeFileSync(join(root,"window.txt"),[hz,first,count].join(" "));
        for (const [label,packets] of [["seek",seek],["loss",lost]]) {
          stage("region",packets);
          console.log("Checking CLAP profiled",label,hz,first,count);
          execFileSync(join(native,"host.exe"),[join(native,"voice.clap"),"--recall-rate",root],
            {stdio:"inherit",windowsHide:true,timeout:30000});
        }
      }
    }
    console.log("PASS profiled hybrid, seek, recovery, loss, clock and registration refusals");
  } finally {
    child.stdin.end();
    const [code]=await closed;
    clearTimeout(timer);
    assert.equal(code,0);
  }
}
const [absent]=run("");
assert.deepEqual(absent.missingBankPins,{alto:bankPin});
assert.deepEqual(inspect(absent).voices.map(v=>v.status),["missing-bank","available"]);
assert.ok(!inspect(absent).local && inspect(absent).canCheckArchive);
// Keep manual playback, resource availability and automatic fallback independent.
const assess=(worker,path=project,digest=approved)=>
  assessCastRecall(state.bytes,state.sha256,score,worker,path,digest);
const both=assess(hello);
assert.ok(both.resources.ready && both.playback.ready && !both.automaticFallback);
assert.deepEqual(both.handle.saved(),receiveCast(jobs[0],full,ids));
const lost=assess(absent);
assert.ok(!lost.resources.ready && lost.playback.ready && lost.automaticFallback);
assert.deepEqual(lost.resources.voices.map(v=>v.status),["missing-bank","available"]);
assert.deepEqual(lost.handle.saved(),both.handle.saved());
const different=assess(stale);
assert.deepEqual(different.resources.voices[0].fields,["voicebank.version"]);
assert.ok(!different.resources.ready && different.playback.ready && !different.automaticFallback);
const offline=assess(null);
assert.equal(offline.resources.status,"no-worker");
assert.ok(offline.playback.ready && !offline.automaticFallback);
const profile=assess({...hello,renderProfile:{...hello.renderProfile,settingsId:"changed"}});
assert.equal(profile.resources.status,"profile-mismatch");
assert.ok(profile.playback.ready && !profile.automaticFallback);
const badArchive=assess(hello,project,zero);
assert.ok(badArchive.resources.ready && !badArchive.playback.ready && !badArchive.handle);
assert.equal(badArchive.playback.status,"rejected");
const mixOnly=assess(absent,join(root,"mix.ostfp"),mixPin);
assert.ok(!mixOnly.resources.ready && !mixOnly.playback.ready && !mixOnly.automaticFallback);
assert.equal(assess(hello,null,null).playback.status,"not-provided");
assert.equal(assess(hello,project,null).playback.status,"incomplete");
assert.throws(()=>assessCastRecall(state.bytes,state.sha256,Buffer.from("{}"),hello,project,approved),
              /wrong saved score/);
assert.throws(()=>assessCastRecall(state.bytes,zero,score,hello,project,approved));
assert.ok(!inspectCastState(local.bytes,local.sha256,score,absent).canCheckArchive);
const unregistered=structuredClone(absent);
delete unregistered.missingBankPins;
assert.equal(inspect(unregistered).voices[0].status,"unregistered");
assert.ok(!inspect(unregistered).canCheckArchive);
const conflict=structuredClone(absent);
conflict.missingBankPins.alto=zero;
assert.equal(inspect(conflict).voices[0].status,"binding-mismatch");
assert.ok(!inspect(conflict).canCheckArchive);
for (const worker of [unregistered,conflict]) {
  const check=assess(worker);
  assert.ok(!check.resources.ready && check.playback.ready && !check.automaticFallback);
  assert.deepEqual(check.handle.saved(),both.handle.saved());
}
console.log("PASS 11 recall combinations and 2 shared identity rejections");
// Restore a real registered bank, acquire a fresh local group and deliver
// its completion at a controlled point between two host reads.
const session=createCastRecovery(state.bytes,state.sha256,score,lost.handle,approved);
assert.throws(()=>createCastRecovery(state.bytes,state.sha256,score,lost.handle,zero));
assert.throws(()=>createCastRecovery(state.bytes,state.sha256,Buffer.from("{}"),lost.handle,approved));
const read=(mode,rate,first,count)=>{
  const actual=session.read(rate,first,count);
  assert.deepEqual(actual,{mode,...lost.handle.read(rate,first,count)});
  return actual.packets;
};
function deliver(job) {
  assert.equal(job.previewSha256,undefined);
  return {...regenerated,ticket:job.ticket};
}
let release;
let before, restored, regenerated;
renameSync(bank+".offline",bank);
const recoveryChild=spawn(python,worker,{windowsHide:true,stdio:["pipe","pipe","inherit"]});
const closedRecovery=once(recoveryChild,"close");
const recoveryTimer=setTimeout(()=>recoveryChild.kill(),120000);
const replies=createInterface({input:recoveryChild.stdout})[Symbol.asyncIterator]();
try {
  restored=JSON.parse((await replies.next()).value);
  let sent=false;
  const pending=session.recover(restored,1,async job=>{
    assert.equal(job.previewSha256,undefined);
    recoveryChild.stdin.end(JSON.stringify(job)+"\n");
    sent=true;
    regenerated=JSON.parse((await replies.next()).value);
    return regenerated;
  });
  assert.ok(sent);
  before=read("stored",48000,103501,257);
  assert.equal(await pending,true);
  assert.ok(ids.every(id=>regenerated.voices[id].reuse.mode==="full"));
  assert.equal((await closedRecovery)[0],0);
} finally {
  clearTimeout(recoveryTimer);
  if (recoveryChild.exitCode===null) recoveryChild.kill();
  await closedRecovery;
  renameSync(bank,bank+".offline");
}
const after=read("local",48000,103758,257);
for (const id of ids) {
  const whole=lost.handle.read(48000,103501,514).packets.get(id);
  assert.deepEqual(Buffer.concat([before.get(id).subarray(24),after.get(id).subarray(24)]),whole.subarray(24));
  after.get(id).fill(0);
}
read("local",48000,103758,257);
for (const rate of [44100,48000,96000]) read("local",rate,101777,513);
assert.throws(()=>session.read(48000,20999,2),/outside saved/);
session.useStored();
await assert.rejects(session.recover(stale,2,deliver),/missing or changed/);
await assert.rejects(session.recover(restored,3,job=>{
  const bad=structuredClone(deliver(job));
  const v=bad.voices[ids[1]];
  const data=Buffer.from(v.state,"base64");
  data[30]^=1;
  v.state=data.toString("base64");
  return bad;
}));
read("stored",48000,103758,257);
const late=session.recover(restored,4,job=>new Promise(resolve=>{release=()=>resolve(deliver(job));}));
session.useStored();
release();
assert.equal(await late,false);
read("stored",48000,103758,257);
const slow=session.recover(restored,5,()=>new Promise((_,reject)=>{release=()=>reject(Error("late"));}));
assert.equal(await session.recover(restored,6,deliver),true);
release();
assert.equal(await slow,false);
await assert.rejects(session.recover(restored,6,deliver),/invalid recovery/);
read("local",44100,101777,513);
session.useStored();
read("stored",44100,101777,513);
console.log("PASS stored/local recovery, 2x257 contiguous frames, 3 seek rates, rollback and stale completions");
// Use controlled transport stalls. A late success must not be adopted even
// when a host transport ignores AbortSignal and never closes its promise.
let lateSuccess, firstSignal, retrySignal;
const stall=(job,signal)=>new Promise(resolve=>{
  firstSignal=signal;
  lateSuccess=()=>resolve(deliver(job));
});
const timeoutMs=15;
const deadline=ticket=>error=>error.name==="TimeoutError" &&
  error.code==="OSTF_RECOVERY_TIMEOUT" && error.ticket===ticket && error.timeoutMs===timeoutMs;
for (const ms of [0,-1,1.5,2147483648])
  await assert.rejects(session.recover(restored,7,deliver,{timeoutMs:ms}),/invalid recovery timeout/);
for (const ms of [null,0,-1,1.5,2147483648])
  await assert.rejects(session.recover(restored,7,deliver,{timeoutMs,
    retry:{hello:restored,ticket:8,timeoutMs:ms,exchange:deliver}}),/invalid recovery timeout/);
await assert.rejects(session.recover(restored,7,stall,{timeoutMs}),deadline(7));
assert.ok(firstSignal.aborted && deadline(7)(firstSignal.reason));
lateSuccess();
await Promise.resolve();
read("stored",48000,103758,257);
const retry={hello:restored,ticket:9,exchange:(job,signal)=>{
  assert.equal(job.ticket,9);
  assert.ok(firstSignal.aborted && !signal.aborted);
  retrySignal=signal;
  return deliver(job);
}};
const attempt=session.recover(restored,8,stall,{timeoutMs,retry});
read("stored",48000,103758,257);
assert.equal(await attempt,true);
lateSuccess();
assert.ok(!retrySignal.aborted);
read("local",48000,103758,257);
await assert.rejects(session.recover(restored,9,deliver),/invalid recovery request/);
let secondSignal;
await assert.rejects(session.recover(restored,10,stall,{timeoutMs,
  retry:{hello:restored,ticket:11,exchange:(_job,signal)=>{
    secondSignal=signal;
    return new Promise(()=>{});
  }}}),deadline(11));
assert.ok(firstSignal.aborted && secondSignal.aborted);
read("local",48000,103758,257);
session.useStored();
let unexpected=0;
const never=()=>{unexpected++;throw Error("unexpected retry");};
await assert.rejects(session.recover(restored,12,stall,{timeoutMs,
  retry:{hello:stale,ticket:13,exchange:never}}),/missing or changed/);
await assert.rejects(session.recover(restored,14,()=>({}),{timeoutMs,
  retry:{hello:restored,ticket:15,exchange:never}}));
await assert.rejects(session.recover(restored,15,stall,{timeoutMs,
  retry:{hello:restored,ticket:16,timeoutMs:25,exchange:stall}}),
  error=>error.code==="OSTF_RECOVERY_TIMEOUT" && error.ticket===16 && error.timeoutMs===25);
const hang=session.recover(restored,17,stall);
session.useStored();
assert.equal(await hang,false);
assert.ok(firstSignal.aborted);
const replaced=session.recover(restored,18,stall,{timeoutMs,
  retry:{hello:restored,ticket:19,exchange:never}});
assert.equal(await session.recover(restored,20,deliver),true);
assert.equal(await replaced,false);
assert.ok(firstSignal.aborted);
assert.equal(unexpected,0);
read("local",48000,103758,257);
console.log("PASS recovery deadlines, one bounded retry, double timeout, invalid response, cancellation and late success");
// Use two independent, single-request workers. Both receive the same saved
// audition. Hold delivery of the primary response until the spare commits.
async function checkDualRecovery() {
  const pair=createCastRecovery(state.bytes,state.sha256,score,lost.handle,approved);
  const clients=[];
  function connect(args=worker) {
    const proc=spawn(python,args,{windowsHide:true,stdio:["pipe","pipe","inherit"]});
    const timer=setTimeout(()=>proc.kill(),120000);
    const closed=once(proc,"close").finally(()=>clearTimeout(timer));
    const lines=createInterface({input:proc.stdout})[Symbol.asyncIterator]();
    const next=async()=>JSON.parse((await lines.next()).value);
    const client={proc,closed,next,send(job) {
      assert.equal(job.previewSha256,undefined);
      proc.stdin.end(JSON.stringify(job)+"\n");
      return next();
    }};
    clients.push(client);
    return client;
  }
  renameSync(bank+".offline",bank);
  let releasePrimary;
  const gate=new Promise(resolve=>{releasePrimary=resolve;});
  try {
    const a=connect(), b=connect();
    const [firstHello,secondHello]=await Promise.all([a.next(),b.next()]);
    assert.notEqual(a.proc.pid,b.proc.pid);
    let signalA, signalB, completedA, replyB;
    const primary=async (job,signal)=>{
      signalA=signal;
      assert.equal(job.ticket,21);
      completedA=a.send(job);
      const reply=await completedA;
      await gate;
      return reply;
    };
    const retry={hello:secondHello,ticket:22,timeoutMs:90000,exchange:async (job,signal)=>{
      assert.ok(signalA.aborted && signalA.reason.code==="OSTF_RECOVERY_TIMEOUT");
      assert.equal(signalA.reason.timeoutMs,15);
      assert.equal(job.ticket,22);
      signalB=signal;
      const current=pair.read(48000,103501,257);
      assert.deepEqual(current,{mode:"stored",...lost.handle.read(48000,103501,257)});
      replyB=await b.send(job);
      return replyB;
    }};
    const pending=pair.recover(firstHello,21,primary,{timeoutMs:15,retry});
    assert.equal(await pending,true);
    assert.equal(signalB.aborted,false);
    assert.deepEqual(pair.read(48000,103758,257),{mode:"local",...lost.handle.read(48000,103758,257)});
    const replyA=await completedA;
    for (const [ticket,reply] of [[21,replyA],[22,replyB]]) {
      assert.equal(reply.ticket,ticket);
      assert.ok(ids.every(id=>reply.voices[id].reuse.mode==="full"));
      const plan=restoreCastState(state.bytes,state.sha256,score,restored,ticket);
      assert.deepEqual(plan.accept(reply),lost.handle.saved());
    }
    // Make a late mutation observable even though both groups are identical.
    pair.useStored();
    releasePrimary();
    await new Promise(resolve=>setImmediate(resolve));
    assert.deepEqual(pair.read(48000,103758,257),{mode:"stored",...lost.handle.read(48000,103758,257)});
    assert.deepEqual(await Promise.all(clients.map(c=>c.closed)),[[0,null],[0,null]]);
    console.log("PASS 2 Python processes, held primary, spare full render, both groups exact, late primary ignored");
    // A real process with an open pipe but no hello. Only start the Python
    // spare after the host's startup timer has aborted the silent connection.
    let silent, spare, reason, sent=0;
    const launch=signal=>{
      silent=connect(["-I","-B","-c","import sys; sys.stdin.buffer.read()"]);
      signal.addEventListener("abort",()=>{
        reason=signal.reason;
        silent.proc.kill();
      },{once:true});
      return silent.next();
    };
    const onSpare=signal=>{
      assert.ok(signal && !signal.aborted);
      assert.equal(reason.code,"OSTF_RECOVERY_STARTUP_TIMEOUT");
      assert.equal(reason.phase,"startup");
      assert.equal(reason.ticket,23);
      assert.equal(reason.timeoutMs,25);
      spare=connect();
      return spare.next();
    };
    const stalled=pair.recover(launch,23,never,{startupTimeoutMs:25,timeoutMs:90000,
      retry:{hello:onSpare,startupTimeoutMs:30000,ticket:24,exchange:job=>{
        assert.equal(job.ticket,24);
        sent++;
        return spare.send(job);
      }}});
    assert.ok(!spare);
    assert.deepEqual(pair.read(48000,103501,257),{mode:"stored",...lost.handle.read(48000,103501,257)});
    assert.equal(await stalled,true);
    assert.equal(sent,1);
    assert.equal(unexpected,0);
    assert.equal((await silent.closed)[1],"SIGTERM");
    assert.deepEqual(await spare.closed,[0,null]);
    assert.deepEqual(pair.read(48000,103758,257),{mode:"local",...lost.handle.read(48000,103758,257)});
    let unlock;
    const delayed=()=>new Promise(resolve=>{unlock=resolve;});
    await assert.rejects(pair.recover(delayed,25,never),/missing recovery startup timeout/);
    await assert.rejects(pair.recover(delayed,25,never,{startupTimeoutMs:15}),
      error=>error.code==="OSTF_RECOVERY_STARTUP_TIMEOUT" && error.ticket===25);
    unlock(restored);
    await new Promise(resolve=>setImmediate(resolve));
    assert.equal(unexpected,0);
    assert.equal(pair.read(48000,103758,257).mode,"local");
    const stopped=pair.recover(delayed,26,never,{startupTimeoutMs:30000});
    pair.useStored();
    assert.equal(await stopped,false);
    unlock(restored);
    await assert.rejects(pair.recover(()=>stale,27,never,{startupTimeoutMs:1000,timeoutMs:1000,
      retry:{hello:restored,ticket:28,exchange:never}}),/missing or changed/);
    assert.equal(unexpected,0);
    assert.equal(pair.read(48000,103758,257).mode,"stored");
    console.log("PASS silent Python startup terminated, lazy spare, late hello, cancellation and binding rejection");
    // Each replacement must release its child and pipes before another starts.
    let live=0, peak=0, opened=0, closed=0;
    function owned(program,args) {
      const child=spawn(program,args,{windowsHide:true,stdio:["pipe","pipe","pipe"]});
      opened++;
      peak=Math.max(peak,++live);
      child.once("close",()=>{live--;closed++;});
      return child;
    }
    const managed=createRecoveryRunner(pair,3000);
    const silentChild=()=>owned(process.execPath,["-e","process.stdin.resume()"]);
    const fullChild=()=>owned(python,worker);
    const blocked=()=>owned(process.execPath,["-e",
      "console.log(process.argv[1]);process.stdin.resume()",JSON.stringify(restored)]);
    const runLimits={startupTimeoutMs:30000,timeoutMs:90000};
    for (let ticket=30;ticket<33;ticket++) {
      await assert.rejects(managed.run(ticket,silentChild,{...runLimits,startupTimeoutMs:30}),
        {code:"OSTF_RECOVERY_STARTUP_TIMEOUT",ticket,startupStage:"hello"});
      assert.equal(live,0);
    }
    await assert.rejects(managed.run(33,blocked,{...runLimits,timeoutMs:40}),
      {code:"OSTF_RECOVERY_TIMEOUT"});
    assert.equal(live,0);
    const wrong=()=>owned(process.execPath,["-e",
      "console.log(process.argv[1]);process.stdin.resume()",JSON.stringify(stale)]);
    await assert.rejects(managed.run(34,wrong,runLimits),/missing or changed/);
    assert.equal(live,0);
    // A matching ticket alone cannot authorize adoption before clean exit.
    const failedExit=()=>owned(process.execPath,["-e",
      'console.log(process.argv[1]);process.stdin.once("data",()=>console.log(JSON.stringify({ticket:35})));process.stdin.resume();process.exitCode=7',
      JSON.stringify(restored)]);
    await assert.rejects(managed.run(35,failedExit,runLimits),/worker exit failed/);
    assert.equal(live,0);
    assert.equal(pair.read(48000,103501,257).mode,"stored");
    let started;
    const dispatched=new Promise(resolve=>{started=resolve;});
    const interrupt=managed.run(36,()=>{
      const child=owned(process.execPath,["-e",
        'console.log(process.argv[1]);process.stdin.once("data",()=>console.error("received"));process.stdin.resume()',
        JSON.stringify(restored)]);
      child.stderr.once("data",started);
      return child;
    },runLimits);
    await dispatched;
    const replacement=managed.run(37,silentChild,{startupTimeoutMs:50,timeoutMs:90000,
      retry:{ticket:38,launch:fullChild,startupTimeoutMs:30000}});
    assert.equal(await interrupt,false);
    assert.equal(pair.read(48000,103501,257).mode,"stored");
    assert.equal(await replacement,true);
    assert.deepEqual(pair.read(48000,103758,257),{mode:"local",...lost.handle.read(48000,103758,257)});
    assert.deepEqual({opened,closed,peak,live},{opened:9,closed:9,peak:1,live:0});
    console.log("PASS 9 managed children, peak 1, zero live after replacement, timeout and mismatch");
    // Hold a real process open after stdin EOF. Cancelled waiters must settle
    // before the IPC release, without freeing the retiring process's slot.
    pair.useStored();
    let holding,ready,unwanted=0;
    const atEOF=new Promise(resolve=>{ready=resolve;});
    const retiring=managed.run(39,()=>{
      holding=spawn(process.execPath,["-e",`
        console.log(process.argv[1]);
        process.stdin.once("data",()=>console.log(JSON.stringify({ticket:39})));
        process.stdin.once("end",()=>process.send("closing"));
        process.once("message",()=>process.disconnect());
        process.stdin.resume();
      `,JSON.stringify(restored)],{windowsHide:true,stdio:["pipe","pipe","pipe","ipc"]});
      holding.once("message",ready);
      return holding;
    },runLimits);
    const forbidden=()=>{unwanted++;throw Error("retired launch");};
    try {
      assert.equal(await Promise.race([atEOF,retiring]),"closing");
      await assert.rejects(managed.run(40,forbidden,{startupTimeoutMs:30,
        retry:{ticket:41,launch:forbidden,startupTimeoutMs:30}}),
        {code:"OSTF_RECOVERY_STARTUP_TIMEOUT",ticket:41,startupStage:"queue"});
      const burst=Array.from({length:32},(_,i)=>managed.run(42+i,forbidden));
      pair.useStored();
      assert.deepEqual(await Promise.all(burst),Array(32).fill(false));
      assert.equal(holding.exitCode,null);
      assert.equal(holding.connected,true);
      assert.equal(unwanted,0);
      assert.deepEqual(pair.read(48000,103501,257),{mode:"stored",...lost.handle.read(48000,103501,257)});
      const latest=managed.run(74,()=>{
        assert.equal(holding.exitCode,0);
        return fullChild();
      });
      await new Promise(resolve=>setImmediate(resolve));
      assert.equal(opened,9);
      holding.send("release");
      assert.equal(await retiring,false);
      assert.equal(await latest,true);
      assert.deepEqual(pair.read(48000,103758,257),{mode:"local",...lost.handle.read(48000,103758,257)});
      assert.equal(unwanted,0);
      assert.equal(closed,10);
      console.log("PASS queued primary + spare expired, 32 retired, 0 stale launches, latest 2 voices exact");
    } finally {
      if (holding?.connected) holding.disconnect();
      await retiring;
    }
    const missing=structuredClone(restored);
    delete missing.routes.alto;
    missing.missingBankPins={alto:bankPin};
    const issue={voiceId:"voice.lower",route:"alto",status:"missing-bank"};
    const mismatch=field=>({...issue,status:"binding-mismatch",fields:[field]});
    let calls=0;
    const rejectSend=()=>{calls++;throw Error("unexpected dispatch");};
    const refused=(ticket,phase,expected,active)=>error=>{
      assert.deepEqual(error.recovery,{ticket,phase,voices:[expected],active});
      if (phase==="hello") assert.ok(error.report);
      else assert.ok(error.diagnostics);
      return true;
    };
    await assert.rejects(pair.recover(missing,75,rejectSend),refused(75,"hello",issue,"local"));
    await assert.rejects(pair.recover(stale,76,rejectSend),
      refused(76,"hello",mismatch("voicebank.version"),"local"));
    for (const [ticket,part] of [[77,"singer"],[78,"model"]]) {
      const changed=structuredClone(restored);
      if (part==="model") {
        assert.equal(changed.routes.alto.model,null);
        changed.routes.alto.model={id:"other",version:"1",sha256:zero};
      } else changed.routes.alto.singer.id="other";
      await assert.rejects(pair.recover(changed,ticket,rejectSend),
        refused(ticket,"hello",mismatch(part==="model"?"model":"singer.id"),"local"));
    }
    assert.equal(calls,0);
    assert.equal(pair.read(48000,103501,257).mode,"local");
    pair.useStored();
    const original=readFileSync(bank);
    for (const ticket of [79,80]) {
      const client=connect();
      const greeting=await client.next();
      try {
        if (ticket===79) renameSync(bank,bank+".offline");
        else writeFileSync(bank,Buffer.concat([original,Buffer.from(" ")]));
        await assert.rejects(pair.recover(greeting,ticket,job=>client.send(job),
          {timeoutMs:30000,retry:{ticket:ticket+100,hello:restored,exchange:rejectSend}}),
          refused(ticket,"response",ticket===79?issue:mismatch("voicebank.sha256"),"stored"));
        assert.deepEqual(await client.closed,[0,null]);
      } finally {
        if (ticket===79) renameSync(bank+".offline",bank);
        else writeFileSync(bank,original);
      }
      assert.deepEqual(pair.read(48000,103501,257),{mode:"stored",...lost.handle.read(48000,103501,257)});
    }
    assert.equal(calls,0);
    for (const [ticket,diagnostics] of [[81,[{code:"missing-bank",voiceId:"unknown"}]],
      [82,[issue,issue].map(v=>({voiceId:v.voiceId,code:"missing-bank"}))]]) {
      await assert.rejects(pair.recover(restored,ticket,job=>({
        protocol:job.protocol,ticket,error:"invalid report",diagnostics})),
        error=>!error.recovery && error.message==="invalid report");
    }
    console.log("PASS resource errors: singer/model/bank before dispatch, loss and digest drift after hello, no substitution");
    const bare=()=>owned(python,[...worker.slice(0,4),...flags]);
    await assert.rejects(managed.run(83,bare),
      refused(83,"hello",{...issue,status:"unregistered"},"stored"));
    const voices=jobs[0].cast.voices;
    const change={voiceId:ids[0],current:voices[ids[0]],selection:voices[ids[1]]};
    await assert.rejects(pair.recover(restored,84,rejectSend,{change:{...change,current:change.selection}}),
      /stale archive recast/);
    assert.equal(calls,0);
    let captured;
    const direct=connect([...worker.slice(0,4),...flags]);
    const greeting=await direct.next();
    await assert.rejects(pair.recover(greeting,85,async job=>{
      assert.ok(!job.castBytes && !job.previewSha256 && !job.knownStates);
      captured=await direct.send(job);
      const bad=structuredClone(captured);
      bad.voices[ids[1]].requestId="wrong";
      return bad;
    },{change}),/changed unrelated voice/);
    assert.deepEqual(await direct.closed,[0,null]);
    assert.equal(pair.activeChange(),null);
    assert.equal(pair.read(48000,103501,257).mode,"stored");
    const openedBefore=opened;
    await assert.rejects(managed.run(86,bare,{change:{...change,policy:{}}}),/stale archive recast/);
    assert.equal(opened,openedBefore);
    await assert.rejects(pair.recover(greeting,86,job=>{
      const bad=structuredClone(captured);
      bad.ticket=job.ticket;
      const pcm=Buffer.from(bad.voices[ids[1]].state,"base64");
      pcm[pcm.length-1]^=1;
      bad.voices[ids[1]].state=pcm.toString("base64");
      return bad;
    },{change}),/changed unrelated voice/);
    const copy=structuredClone(change);
    const pendingChange=managed.run(87,silentChild,{change:copy,startupTimeoutMs:40,
      retry:{ticket:88,launch:bare,startupTimeoutMs:30000}});
    copy.selection.route="mutated";
    assert.equal(await pendingChange,true);
    const active=pair.activeChange();
    assert.deepEqual(active,change);
    active.selection.route="mutated";
    assert.deepEqual(pair.activeChange(),change);
    const window=pair.read(48000,103501,257);
    const before=lost.handle.read(48000,103501,257);
    assert.equal(window.mode,"local");
    assert.deepEqual(window.packets.get(ids[1]),before.packets.get(ids[1]));
    assert.notDeepEqual(window.packets.get(ids[0]),before.packets.get(ids[0]));
    for (const id of ids) {
      const raw=Buffer.from(captured.voices[id].state,"base64");
      const offset=24+2*(103501-jobs[0].start);
      assert.deepEqual(window.packets.get(id).subarray(24),raw.subarray(offset,offset+514));
    }
    const exported=pair.exportRecast();
    const newState=join(root,"recast.json"),archive=join(root,"recast.ostfp");
    const data=JSON.parse(exported.bytes);
    assert.equal(data.format,"offline-cast-state/2");
    assert.notEqual(data.castSha256,JSON.parse(state.bytes).castSha256);
    const command=(script,...args)=>execFileSync(process.execPath,[file(script),...args],
      {timeout:200000,encoding:"utf8",windowsHide:true,stdio:"pipe"}).trim();
    const bake=pin=>command("bake_preview.mjs",python,file("mixed.ostf"),newState,pin,archive,...flags);
    const changed=Buffer.from(JSON.stringify({...data,castSha256:zero}));
    writeFileSync(newState,changed);
    assert.throws(()=>bake(createHash("sha256").update(changed).digest("hex")),
      e=>e.stderr.includes("original cast bytes required"));
    assert.ok(!existsSync(archive));
    writeFileSync(newState,exported.bytes);
    const digest=bake(exported.sha256);
    assert.notEqual(digest,approved);
    for (const stored of [true,false]) {
      const out=join(root,stored?"recast-replay":"recast-live");
      const args=stored ? ["--stored",archive,newState,exported.sha256,out,digest]
        : [python,file("mixed.ostf"),newState,exported.sha256,out,...flags];
      command("restore_cast.mjs",...args);
      for (const [n,id] of ids.entries())
        assert.deepEqual(readFileSync(join(out,n+".pcm")),Buffer.from(captured.voices[id].state,"base64"));
    }
    console.log("PASS /2 recast export, original cast pin checked, cold local and stored 2 x 231480 frames");
    await assert.rejects(managed.run(89,bare,{change}),/stale archive recast/);
    await assert.rejects(managed.run(90,bare),
      refused(90,"hello",{...issue,status:"unregistered"},"local"));
    assert.deepEqual(pair.read(48000,103501,257),window);
    assert.deepEqual(pair.activeChange(),change);
    assert.deepEqual(pair.exportRecast(),exported);
    pair.useStored();
    assert.equal(pair.activeChange(),null);
    assert.deepEqual(pair.read(48000,103501,257),{mode:"stored",...before});
    console.log("PASS explicit lower recast after failed recall, lead stable, 257 frames exact, archive restored");
  } finally {
    releasePrimary();
    for (const {proc} of clients) if (proc.exitCode===null) proc.kill();
    await Promise.allSettled(clients.map(c=>c.closed));
    renameSync(bank,bank+".offline");
  }
}
await checkDualRecovery();



fresh("automatic",out=>viaHost(out,approved,options));
for (const [label,pin,opts] of [["bad-pin",zero,options],["unknown",approved,flags],
                                 ["wrong-bank",approved,["--bank","alto",bank,zero,...flags]]]) {
  const out=join(root,label);
  assert.throws(()=>execFileSync(process.execPath,[file("restore_cast.mjs"),...viaHost(out,pin,opts)],
    {windowsHide:true,timeout:30000,stdio:"pipe"}));
  assert.ok(!existsSync(out));
}
console.log("PASS local first, missing bank only, no output for wrong approval, route or bank");
fresh("stored",out=>["--stored",project,statePath,state.sha256,out,approved]);
const slice=saveArchiveCastState(jobs[1],region,ids);
assert.deepEqual(playStoredCast(slice.bytes,slice.sha256,project,approved),receiveCast(jobs[1],region,ids));
assert.throws(()=>playStoredCast(state.bytes,state.sha256,project,"0".repeat(64)));
assert.throws(()=>playStoredCast(state.bytes,state.sha256,join(root,"mix.ostfp"),mixPin));
for (const key of ["requestIds","packetSha256"]) {
  const wrong=JSON.parse(state.bytes);
  wrong[key][ids[0]]="0".repeat(64);
  const bytes=Buffer.from(JSON.stringify(wrong));
  assert.throws(()=>playStoredCast(bytes,createHash("sha256").update(bytes).digest("hex"),project,approved),
    /wrong stored render identity|stored audio differs/);
}
console.log("PASS fresh synthesis and bank-free OSTFP replay, 231480+5001 frames, reversed order, 5 refusals");
