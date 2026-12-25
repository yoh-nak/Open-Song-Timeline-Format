// Run with Node. Every subprocess here is a private test fixture.
import assert from "node:assert/strict";
import {spawn} from "node:child_process";
import {openPairedWorker,openRecoveryWorker,openWindowWorker,renderWindowGroup} from "./clap/paired_worker.mjs";

const pair=()=>[{ticket:1},{ticket:2}];
function fixture(body) {
  const source='console.log("{}"); process.stdin.once("data",()=>{'+body+'}); process.stdin.resume();';
  return spawn(process.execPath,["-e",source],{windowsHide:true,stdio:["pipe","pipe","pipe"]});
}
for (const fault of ["exit","wrong","timeout","close","normal"]) {
  const child=fixture(fault==="exit"?"process.exit(23)":fault==="wrong"?
    'console.log(JSON.stringify({ticket:1,protocol:"wrong"}))':fault==="normal"?
    'console.log(JSON.stringify({ticket:1,protocol:"window"}))':"");
  const worker=await openWindowWorker(child,fault==="timeout"?1000:5000);
  const req={ticket:1,protocol:"window"};
  await assert.rejects(worker.exchange(req),/unissued/);
  assert.equal(worker.nextTicket(),1);
  const pending=worker.exchange(req);
  req.protocol="changed";
  await assert.rejects(worker.exchange(req),/unavailable/);
  if (fault==="normal") {
    assert.equal((await pending).protocol,"window");
    await assert.rejects(worker.exchange(req),/stale/);
  } else if (fault==="close") {
    const aborted=assert.rejects(pending,{name:"AbortError"});
    await worker.close();
    await aborted;
  } else if (fault==="wrong") await assert.rejects(pending,/mismatched window protocol/);
  else await assert.rejects(pending,error=>error.code==="OSTF_TRANSPORT_LOST" &&
    (fault==="exit" || (error.phase==="window" && error.reason==="timeout")));
  const ended=worker.close();
  assert.equal(worker.close(),ended);
  await ended;
  assert.throws(worker.nextTicket,/closed window worker/);
  assert.ok(child.exitCode!==null || child.signalCode!==null);
}
console.log("PASS persistent window transport exit, timeout, protocol, cancellation and ticket ownership");

// Fault injection for dedicated transport workers. A late reply scheduled
// beyond the timeout must not reach the next connection.
for (const fault of ["default","twice","late","wrong-ticket","cancel","invalid"]) {
  const launched=[], received=[], stop=new AbortController();
  const reader={async renderWindowsWithReceipts(score,hello,rate,first,counts,host) {
    if (fault==="invalid") throw Error("cast: wrong hybrid preview registration");
    if (fault==="cancel") setTimeout(()=>stop.abort(),25);
    const reply=await host.exchange({ticket:host.nextTicket()});
    received.push(reply.ticket);
    return {reply};
  }};
  const result=renderWindowGroup(reader,Buffer.from("test"),()=>{
    const body=fault==="wrong-ticket"?'console.log(\'{"ticket":4}\')':
      fault==="late" && launched.length?'console.log(\'{"ticket":2}\')':
      'setTimeout(()=>console.log(\'{"ticket":1}\'),10000)';
    const proc=fixture(body);
    launched.push(proc);
    return proc;
  },48000,0,[128],{timeoutMs:1000,reconnect:fault!=="default",signal:stop.signal});
  if (fault==="late") {
    const value=await result;
    assert.deepEqual(value.recovery,{reason:"timeout",phase:"window",lastTicket:1});
    assert.deepEqual(received,[2]);
  } else {
    const expected=fault==="wrong-ticket"?/unexpected worker ticket/:
      fault==="invalid"?/wrong hybrid preview registration/:
      fault==="cancel"?{name:"AbortError"}:{code:"OSTF_TRANSPORT_LOST",phase:"window"};
    await assert.rejects(result,expected);
    assert.deepEqual(received,[]);
  }
  assert.equal(launched.length,["twice","late"].includes(fault)?2:1);
  assert.ok(launched.every(proc=>proc.stdio.every(pipe=>pipe.destroyed)));
}
console.log("PASS window retry limit, timeout, late reply, bad ticket, cancellation and registration refusal");

for (const storedVoiceIds of [[],["typo"]]) {
  const reader={async renderWindowsWithReceipts(score,hello,rate,first,counts,host) {
    hello.missingBankPins={bank:"missing"};
    await host.exchange({ticket:host.nextTicket(),cast:{voices:{lead:{route:"bank"}}}});
    assert.fail("unexpected dispatch");
  }};
  await assert.rejects(renderWindowGroup(reader,Buffer.from("test"),
    ()=>fixture("process.exit(23)"),48000,0,[128],{storedVoiceIds,timeoutMs:3000}),
    storedVoiceIds.length ? /unknown stored voice/ : /stored voice not permitted/);
}
// A bank may vanish after the replacement worker announces availability.
// Simulate the verified receipt from the archive handle to exercise the
// independent publication guard, even when both greetings are identical.
for (const storedVoiceIds of [null,"lead",["lead","lead"],[""],[1],Array(1)])
  await assert.rejects(renderWindowGroup({renderWindowsWithReceipts(){}},Buffer.from("test"),
    ()=>assert.fail("invalid list launched worker"),48000,0,[128],{storedVoiceIds}),
    /invalid stored voice list/);
for (const [retryOnBankLoss,storedVoiceIds] of [[false,undefined],[true,undefined],[true,[]],[true,["lead"]]]) {
  let launches=0;
  const reader={async renderWindowsWithReceipts(score,hello,rate,first,counts,host) {
    const ticket=host.nextTicket();
    await host.exchange({ticket,cast:{voices:{lead:{route:"bank"}}}});
    return {windows:[{receipt:{voices:[{voiceId:"lead",route:"bank",mode:"stored"}]}}]};
  }};
  const operation=renderWindowGroup(reader,Buffer.from("test"),()=>fixture(
    ++launches===1?"process.exit(23)":'console.log(JSON.stringify({ticket:2}))'),
    48000,0,[128],{timeoutMs:3000,reconnect:true,retryOnBankLoss,storedVoiceIds});
  if (storedVoiceIds?.length===0) await assert.rejects(operation,error=>{
    assert.deepEqual(error.diagnostics,[{code:"stored-voice-denied",voiceId:"lead",route:"bank"}]);
    return true;
  });
  else if (retryOnBankLoss) assert.equal((await operation).recovery.lastTicket,1);
  else await assert.rejects(operation,/bank loss on reconnect/);
  assert.equal(launches,2);
}
console.log("PASS post-greeting loss requires explicit fallback on reconnect");

// The recovery session reads one packet at a time, even across a review.
for (const action of ["cancel","reject","close"]) {
  const proc=fixture(action==="reject"?'console.log(JSON.stringify({ticket:1}));':"");
  const controller=new AbortController();
  const client=await openRecoveryWorker({
    async recover(hello,ticket,send) {
      assert.deepEqual(hello,{});
      const result=await send({ticket},controller.signal);
      assert.equal(result.ticket,ticket);
      throw Error("invalid rendered group");
    }
  },proc,3000);
  const pending=client.run(1);
  const refused=assert.rejects(pending,action==="reject"?/invalid rendered group/:{name:"AbortError"});
  if (action==="cancel") controller.abort();
  if (action==="close") await client.close();
  await refused;
  await client.close();
  await assert.rejects(client.run(2),/unavailable/);
  assert.ok(proc.stdio.every(stream=>stream.destroyed));
}
console.log("PASS persistent worker cancellation, receiver rejection and close during render");
// Even with the opt-in, a malformed rejection or an unconfirmed voice must
// retire the stream. Default policy also retires a clean rejection.
for (const fault of ["extra-pcm","wrong-code","unconfirmed","default"]) {
  const rejection={protocol:"offline-cast-worker/1",ticket:1,error:"digest",
    diagnostics:[{code:fault==="wrong-code"?"missing-bank":"bank-digest-mismatch",voiceId:"lead"}]};
  if (fault==="extra-pcm") rejection.voices={};
  const proc=fixture("console.log(JSON.stringify("+JSON.stringify(rejection)+"));");
  const client=await openRecoveryWorker({
    async recover(hello,ticket,send) {
      await send({ticket,protocol:rejection.protocol});
      const error=Error("digest");
      if (fault!=="unconfirmed") error.recovery={phase:"response",ticket,voices:[{status:"binding-mismatch"}]};
      throw error;
    }
  },proc,3000);
  await assert.rejects(client.run(1,{keepOnBankMismatch:"yes"}),/invalid persistent/);
  await assert.rejects(client.run(1,fault==="default"?{}:{keepOnBankMismatch:true}),/digest/);
  assert.ok(proc.stdio.every(stream=>stream.destroyed));
  await assert.rejects(client.run(2),/unavailable/);
}
console.log("PASS persistent bank mismatch default close, malformed and unconfirmed rejections closed");
for (const fault of ["default","unknown","mixed","wrong-ticket","wrong-phase","unverified"]) {
  const blocked={protocol:"offline-cast-worker/1",preflight:"offline-cast-preflight/1",
    supported:false,ticket:1};
  if (fault==="mixed") blocked.voices={};
  const proc=fixture("console.log(JSON.stringify("+JSON.stringify(blocked)+"));");
  const client=await openRecoveryWorker({
    async recover(hello,ticket,send) {
      await send({ticket,protocol:blocked.protocol,preflight:blocked.preflight});
      const error=Error("blocked");
      if (fault!=="unverified") {
        error.recovery={phase:fault==="wrong-phase"?"response":"preflight",
          ticket:fault==="wrong-ticket"?2:1,voices:[{voiceId:"lead",status:"pronunciation-blocked"}]};
        error.checks={lead:{diagnostics:[{code:fault==="unknown"?"unknown":"unsupported-phoneme"}]}};
      }
      throw error;
    }
  },proc,3000);
  await assert.rejects(client.run(1,{keepOnPronunciationBlock:1}),/invalid persistent/);
  await assert.rejects(client.run(1,{keepOnPronunciationBlock:fault!=="default"}),/blocked/);
  assert.ok(proc.stdio.every(stream=>stream.destroyed));
  await assert.rejects(client.run(2),/unavailable/);
}
console.log("PASS default, unknown, mixed, stale and unverified preflight refusals closed");
const worker=await openPairedWorker(fixture(String.raw`
  const data=Buffer.from('{"ticket":1,"text":"歌"}\n{"ticket":2}\n');
  const i=data.indexOf("歌")+1;
  process.stdout.write(data.subarray(0,i));
  setTimeout(()=>process.stdout.write(data.subarray(i)),20);
`));
try {
  await assert.rejects(worker.exchange(pair().reverse()),/ordered/);
  const requests=pair();
  const pending=worker.exchange(requests);
  requests[1].ticket=99;
  await assert.rejects(worker.exchange(pair()),/unavailable/);
  assert.deepEqual(await pending,[{ticket:1,text:"歌"},{ticket:2}]);
} finally { assert.equal((await worker.close()).code,0); }

for (const [body,reason] of [
  ['console.log(JSON.stringify({ticket:2}));',/unexpected worker ticket/],
  ['console.log("bad");',SyntaxError],
  ['process.stdout.write(Buffer.from([255,10]));',TypeError],
  ['console.log(JSON.stringify({ticket:1}));process.stdout.end("{",()=>process.exit(1));',
    {code:"OSTF_TRANSPORT_LOST"}],
  ['process.stdout.write("x".repeat(8*1024*1024+1));',/oversized worker reply/]
]) {
  const child=await openPairedWorker(fixture(body));
  try {
    await assert.rejects(child.exchange(pair()),reason);
    await assert.rejects(child.exchange(pair()),/unavailable/);
  } finally { await child.close(); }
}
// The shorter timer starts only after a complete matching first ticket.
// Bytes from a partial second JSON line must not refresh the pair deadline.
const partial='console.log(JSON.stringify({ticket:1}));setInterval(()=>process.stdout.write(" "),20);';
for (const [body,second,phase,received,pendingTickets] of [
  ["",100,"pair",0,[1,2]],
  [partial,100,"second-reply",1,[2]],
  [partial,5000,"pair",1,[2]]
]) {
  const child=await openPairedWorker(fixture(body),2000);
  try {
    for (const limit of [0,-1,0.5,2147483648,null])
      await assert.rejects(child.exchange(pair(),limit),/invalid second reply timeout/);
    await assert.rejects(child.exchange(pair(),second),{code:"OSTF_TRANSPORT_LOST",
      reason:"timeout",phase,received,pendingTickets,limitMs:phase==="pair"?2000:second});
    await assert.rejects(child.exchange(pair()),/unavailable/);
  } finally { await child.close(); }
}
const silent=spawn(process.execPath,["-e","process.stdin.resume()"],{windowsHide:true,stdio:["pipe","pipe","pipe"]});
await assert.rejects(openPairedWorker(silent,200),{reason:"timeout",phase:"hello",received:0,pendingTickets:[]});
const closing=await openPairedWorker(
  spawn(process.execPath,["-e",'console.log("{}");setInterval(()=>{},1000)'],{windowsHide:true,stdio:["pipe","pipe","pipe"]}),2000);
await assert.rejects(closing.close(),{reason:"timeout",phase:"close",received:0,pendingTickets:[]});
console.log("PASS greeting, pair 0/2 and 1/2, partial second reply, close deadlines, invalid timeout refused");
for (const kind of ["pre","during","invalid","limit"]) {
  const child=spawn(process.execPath,["-e","process.stdin.resume()"],{windowsHide:true,stdio:["pipe","pipe","pipe"]});
  let closed=false;
  child.once("close",()=>{closed=true;});
  const ctrl=new AbortController();
  if (kind==="pre") ctrl.abort();
  const starting=openPairedWorker(child,kind==="limit"?0:5000,kind==="invalid"?{}:ctrl.signal);
  if (kind==="during") ctrl.abort();
  await assert.rejects(starting,kind==="limit"?/invalid worker timeout/:kind==="invalid"?/invalid startup signal/:
    {name:"AbortError",received:0,pendingTickets:[]});
  assert.ok(closed && child.killed);
}
const greeting=new AbortController();
const opened=await openPairedWorker(fixture('console.log(JSON.stringify({ticket:1}));console.log(JSON.stringify({ticket:2}));'),
  undefined,greeting.signal);
try {
  greeting.abort();
  assert.deepEqual(await opened.exchange(pair()),pair());
} finally { assert.equal((await opened.close()).code,0); }
console.log("PASS pre/during greeting abort, invalid launch cleanup, late startup abort ignored");

const before=new AbortController();
before.abort();
const reusable=await openPairedWorker(fixture('console.log(JSON.stringify({ticket:1}));console.log(JSON.stringify({ticket:2}));'));
try {
  for (const bad of [{signal:true},{onFirstReply:42},{other:true},null])
    await assert.rejects(reusable.exchange(pair(),undefined,bad),/invalid worker controls/);
  await assert.rejects(reusable.exchange(pair(),undefined,{signal:before.signal}),
    {name:"AbortError",received:0,pendingTickets:[1,2]});
  const later=new AbortController();
  let calls=0;
  const output=await reusable.exchange(pair(),undefined,{signal:later.signal,onFirstReply(info) {
    assert.deepEqual(info,{received:1,pendingTickets:[2]});
    info.pendingTickets.length=0;
    calls++;
  }});
  later.abort(); // No effect after successful delivery.
  assert.equal(calls,1);
  assert.deepEqual(output,pair());
} finally { assert.equal((await reusable.close()).code,0); }

for (const received of [0,1]) {
  const source='console.log(JSON.stringify({ticket:1}));console.log(JSON.stringify({ticket:2}));';
  const proc=fixture(received?source:"");
  const child=await openPairedWorker(proc,3000);
  const cancel=new AbortController();
  const pending=child.exchange(pair(),1000,{signal:cancel.signal,onFirstReply:()=>cancel.abort()});
  if (!received) cancel.abort();
  await assert.rejects(pending,{name:"AbortError",received,pendingTickets:received?[2]:[1,2]});
  await assert.rejects(child.exchange(pair()),/unavailable/);
  await child.close();
  assert.ok(proc.stdio.every(stream=>stream.destroyed));
}
console.log("PASS pre-dispatch abort and reuse, progress snapshot, cancel 0/2 and buffered 1/2, late abort ignored");
const idle=await openPairedWorker(fixture(""));
const cancelled=assert.rejects(idle.exchange(pair()),{name:"AbortError"});
await idle.close();
await cancelled;
console.log("PASS UTF-8 split, request snapshot, exclusivity, ticket order, malformed JSON/UTF-8, EOF, size, cancellation");
