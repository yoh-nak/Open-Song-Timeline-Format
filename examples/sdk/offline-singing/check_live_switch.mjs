// Two real worker processes share a ticket number. Delay delivery at the
// host boundary so process scheduling cannot determine test coverage.
import assert from "node:assert/strict";
import {spawn} from "node:child_process";
import {once} from "node:events";
import {readFileSync} from "node:fs";
import {join} from "node:path";
import {createInterface} from "node:readline";
import {fileURLToPath} from "node:url";
import {createReviewedSeekPlayer,joinTransportReceipts} from "./cast_receiver.mjs";

function launch(python,flags,exitFixture=false) {
  const child=spawn(python,["-I","-B","-X","utf8",
    fileURLToPath(new URL(exitFixture ? "./check_exit_worker.py" : "./cast_worker.py",import.meta.url)),"--pin-profile",...flags],
    {windowsHide:true,stdio:["pipe","pipe","inherit"]});
  const lines=createInterface({input:child.stdout})[Symbol.asyncIterator]();
  const done=once(child,"close");
  const timeout=setTimeout(()=>child.kill(),120000);
  async function read() {
    const line=await lines.next();
    if (line.done) {
      const [code]=await done;
      throw Object.assign(Error("worker exited: "+code),{code:"OSTF_WORKER_EXIT"});
    }
    return JSON.parse(line.value);
  }
  return {pid:child.pid,read,async exchange(job) {
    child.stdin.write(JSON.stringify(job)+"\n");
    return read();
  },async stop() {
    child.stdin.end();
    try { assert.equal((await done)[0],exitFixture ? 23 : 0); }
    finally { clearTimeout(timeout); }
  }};
}

export async function checkLiveSwitch(python,flags,score,first,pin,second,switchedPin) {
  const a=launch(python,flags), b=launch(python,flags);
  const player=createReviewedSeekPlayer();
  let release;
  const gate=new Promise(resolve=>{release=resolve;});
  const state=dir=>readFileSync(join(dir,"state.json"));
  const pcm=(dir,index)=>readFileSync(join(dir,index+".pcm"));
  const play=ticket=>{
    player.select(34000,6000);
    return player.dispatch(ticket);
  };
  try {
    const [oldHello,newHello]=await Promise.all([a.read(),b.read()]);
    assert.notEqual(a.pid,b.pid);
    let oldDelivery;
    player.connect(state(first),pin,score,oldHello,job=>{
      oldDelivery=a.exchange(job);
      return oldDelivery.then(async answer=>{ await gate; return answer; });
    });
    player.select(34000,6000);
    const pending=player.dispatchWithReceipt(1);
    player.connect(state(second),switchedPin,score,newHello,b.exchange);
    const latest=await play(1);
    assert.deepEqual([...latest.values()],[pcm(second,0),pcm(second,1)]);
    assert.deepEqual(latest.get("voice.lead"),pcm(first,1));
    assert.notDeepEqual(latest.get("voice.lower"),pcm(first,0));
    // The retired dispatch must settle even while delivery is held.
    let deadline;
    try {
      assert.equal(await Promise.race([pending,new Promise((_,reject)=>{
        deadline=setTimeout(()=>reject(Error("retired seek still waiting")),2000);
      })]),null);
    } finally {
      clearTimeout(deadline);
      release();
    }
    const oldAnswer=await oldDelivery;
    assert.equal(oldAnswer.ticket,1);
    assert.equal(oldAnswer.error,undefined);
    assert.deepEqual(Buffer.from(oldAnswer.voices["voice.lower"].state,"base64"),pcm(first,0));
    // Two distinct host positions can require exactly the same PCM.
    const replay=createReviewedSeekPlayer();
    replay.connect(state(first),pin,score,oldHello,job=>({...oldAnswer,ticket:job.ticket}));
    let previous;
    for (const [ticket,startFrame,frameCount] of [[1,68000,11999],[2,68001,11998]]) {
      replay.selectTransport(96000,startFrame,frameCount);
      const result=await replay.dispatchWithReceipt(ticket);
      assert.deepEqual(result.receipt.transport,{rateHz:96000,startFrame,frameCount});
      assert.deepEqual([result.receipt.startFrame,result.receipt.frameCount],[34000,6000]);
      if (previous) assert.deepEqual(result.packets,previous);
      previous=result.packets;
    }
    replay.selectTransport(48000,34000,6000);
    assert.throws(()=>replay.selectTransport(32000,34000,6000),/invalid transport/);
    assert.equal(await replay.dispatchWithReceipt(3),null);
    replay.close();
    console.log("PASS two distinct transport positions share one 6000-frame source interval");

    // Retire a pending connection even if loading its replacement fails.
    let fail;
    player.connect(state(first),pin,score,oldHello,()=>new Promise((_,reject)=>{fail=reject;}));
    const obsolete=play(2);
    assert.throws(()=>player.connect(state(second),pin,score,newHello,b.exchange),/unapproved state/);
    fail(Error("retired worker disconnected"));
    assert.equal(await obsolete,null);
    assert.throws(()=>player.select(34000,6000),/no active/);
    // A changed singer version must be diagnosed before sending any job.
    const drift=structuredClone(oldHello);
    drift.routes.alto.singer.version+="-changed";
    assert.throws(()=>player.connect(state(first),pin,score,drift,a.exchange),error=>{
      const issue=error.report.voices.find(v=>v.voiceId==="voice.lower");
      return issue.status==="binding-mismatch" && issue.fields.includes("singer.version");
    });
    assert.throws(()=>player.select(34000,6000),/no active/);
    player.connect(state(second),switchedPin,score,newHello,async()=>oldAnswer);
    await assert.rejects(play(1),/wrong language policy|wrong cast review/);
    await assert.rejects(play(2),/wrong seek response ticket/);
    let unblock;
    player.connect(state(second),switchedPin,score,newHello,()=>new Promise(resolve=>{unblock=resolve;}));
    player.select(34000,6000);
    await assert.rejects(player.dispatch(1,0),/invalid seek timeout/);
    await assert.rejects(player.dispatch(1,20),/seek response timeout/);
    unblock(oldAnswer);
    player.connect(state(second),switchedPin,score,newHello,b.exchange);
    player.select(34000,6000);
    const cancelled=player.dispatchWithReceipt(2);
    player.cancel();
    assert.equal(await cancelled,null);
    assert.deepEqual(await play(3),latest);
    // The fixture exits after parsing a real request. Use the existing B
    // connection as the host-selected replacement with its next free ticket.
    const crashed=launch(python,[],true);
    try {
      const greeting=await crashed.read();
      const take=state(second), input=Buffer.from(score);
      let retries=0;
      player.connect(take,switchedPin,input,greeting,crashed.exchange,async info=>{
        ++retries;
        assert.deepEqual(info,{ticket:1,start:34000,frames:6000});
        return {hello:newHello,exchange:b.exchange,ticket:4};
      });
      take.fill(0);
      input.fill(0);
      assert.deepEqual(await play(1),latest);
      assert.equal(retries,1);
      assert.deepEqual(await play(5),latest);
      assert.equal(retries,1);
    } finally {
      await crashed.stop();
    }
    const exit=async()=>{throw Object.assign(Error("worker exited"),{code:"OSTF_WORKER_EXIT"});};
    const bind=restore=>player.connect(state(second),switchedPin,score,newHello,exit,restore);
    let attempts=0;
    bind(()=>{++attempts;return {hello:newHello,exchange:exit,ticket:2};});
    await assert.rejects(play(1),/worker exited/);
    assert.equal(attempts,1);
    bind(()=>({hello:newHello,exchange:b.exchange,ticket:1}));
    await assert.rejects(play(1),/invalid replacement/);
    const changed=structuredClone(newHello);
    changed.routes.extended.singer.version+=".changed";
    bind(()=>({hello:changed,exchange:b.exchange,ticket:6}));
    await assert.rejects(play(1),/missing or changed route/);
    let resume,started;
    const waiting=new Promise(resolve=>{started=resolve;});
    bind(()=>new Promise(resolve=>{resume=resolve; started();}));
    const stale=play(1);
    await waiting;
    player.select(100500,3);
    assert.equal(await stale,null);
    let resent=false;
    resume({hello:newHello,ticket:6,exchange:()=>{resent=true;}});
    await new Promise(resolve=>setImmediate(resolve));
    assert.equal(resent,false);
    bind(()=>new Promise(()=>{}));
    player.select(34000,6000);
    await assert.rejects(player.dispatch(1,25),/seek response timeout/);
    player.connect(state(second),switchedPin,score,newHello,async()=>({ticket:1,error:"bad input",
      protocol:newHello.protocol,code:"OSTF_WORKER_EXIT"}),()=>{++attempts;});
    await assert.rejects(play(1),/bad input/);
    assert.equal(attempts,1);
    console.log("PASS worker exit 23, one verified retry, continued playback, stale recovery discarded");
    player.close();
    assert.throws(()=>player.connect(state(first),pin,score,oldHello,a.exchange),/invalid seek connection/);
    console.log("PASS two live workers, ticket 1 on both, delayed old bank discarded, timeout, cancel and resume");
  } finally {
    release();
    player.close();
    await Promise.all([a.stop(),b.stop()]);
  }
}

// Recover a /5 take into a different interval, including an external bank.
// Compare both stems to the original long render, independently of reply metadata.
export async function checkEditedRecovery(python,flags,score,dir,pin) {
  const state=readFileSync(join(dir,"state.json")), saved=JSON.parse(state);
  assert.equal(saved.format,"offline-cast-state/5");
  assert.deepEqual([saved.start,saved.frames],[34000,72000]);
  const reference=saved.voiceOrder.map((_,i)=>readFileSync(join(dir,i+".pcm")));
  const failed=launch(python,flags,true), replacement=launch(python,flags);
  const player=createReviewedSeekPlayer();
  try {
    const [hello,next]=await Promise.all([failed.read(),replacement.read()]);
    let original, retries=0, sends=0;
    const send=async job=>{
      ++sends;
      assert.deepEqual(job.languagePolicies,saved.languagePolicies);
      assert.deepEqual(job.eventPlan.pitchEdit,saved.pitchEdit);
      assert.deepEqual(job.cast,saved.cast);
      if (sends===1) assert.deepEqual(job,{...original,ticket:2});
      return replacement.exchange(job);
    };
    player.connect(state,pin,score,hello,job=>{
      original=structuredClone(job);
      const response=failed.exchange(job);
      // Host-side edits to the sent object must not leak into the retry.
      job.eventPlan.pitchEdit.points[0].cents=40;
      job.eventPlan.moves[0].toFrame=102500;
      return response;
    },async (interval,inspect)=>{
      ++retries;
      assert.deepEqual(interval,{ticket:1,start:35000,frames:70000});
      const unavailable=structuredClone(next);
      delete unavailable.routes.alto;
      const report=inspect(unavailable);
      assert.equal(report.local,false);
      assert.equal(report.voices.find(v=>v.voiceId==="voice.lower").status,"unregistered");
      for (const [key,reason] of [["pitchBatch",/pitch capability/],["eventPlan",/preview event plan/],
                                  ["languagePolicies",/preflight capability/]]) {
        const unsupported=structuredClone(next);
        delete unsupported[key];
        assert.throws(()=>inspect(unsupported),reason);
      }
      assert.equal(inspect(next).local,true);
      assert.equal(sends,0);
      return {hello:next,exchange:send,ticket:2};
    });
    // The pitch point and 120 to 60 BPM change coincide at 36000.
    for (const [ticket,start,frames] of [[1,35000,70000],[3,103400,201],[4,35900,201]]) {
      if (ticket===1) player.selectTransport(96000,70001,139998);
      else if (ticket===3) player.selectTransport(48000,start,frames);
      else player.select(start,frames);
      const {packets,receipt}=await player.dispatchWithReceipt(ticket);
      if (ticket===1) assert.deepEqual(receipt.transport,{rateHz:96000,startFrame:70001,frameCount:139998});
      else if (ticket===3) assert.deepEqual(receipt.transport,{rateHz:48000,startFrame:start,frameCount:frames});
      else assert.ok(!Object.hasOwn(receipt,"transport"));
      assert.equal(receipt.ticket,ticket===1?2:ticket);
      assert.equal(receipt.stateSha256,pin);
      assert.equal(receipt.storedProjectSha256,null);
      assert.deepEqual([receipt.startFrame,receipt.frameCount],[start,frames]);
      assert.deepEqual(receipt.voices.map(v=>v.voiceId),saved.voiceOrder);
      assert.ok(receipt.voices.every(v=>v.mode!=="stored"));
      assert.deepEqual([...packets.keys()],saved.voiceOrder);
      for (const [i,id] of saved.voiceOrder.entries()) {
        const pcm=packets.get(id);
        assert.equal(pcm.readBigUInt64LE(16),BigInt(start));
        assert.equal(pcm.readUInt32LE(12),frames);
        const offset=24+2*(start-saved.start);
        assert.deepEqual(pcm.subarray(24),reference[i].subarray(offset,offset+frames*2));
      }
    }
    assert.equal(retries,1);
    assert.equal(sends,3);
    // Split exactly at the tempo change. Both chunks need sample 36000.
    const parts=[];
    for (const [ticket,first,count] of [[5,68001,3999],[6,72000,139999]]) {
      player.selectTransport(96000,first,count);
      parts.push(await player.dispatchWithReceipt(ticket));
    }
    const joined=joinTransportReceipts(parts,state,pin,96000,68001,143998);
    assert.deepEqual([...joined.values()],reference);
    assert.equal(sends,5);
    console.log("PASS player receipts joined across tempo change, two saved packets exact");
    console.log("PASS /5 recovery, 4 incompatible greetings excluded, 2 x (70000 + 201 + 201) exact");
  } finally {
    player.close();
    await Promise.all([failed.stop(),replacement.stop()]);
  }
}
