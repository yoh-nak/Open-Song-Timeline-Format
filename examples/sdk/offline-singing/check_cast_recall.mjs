// Independent consumer. Archive pins are passed separately by the fixture owner.
import assert from "node:assert/strict";
import { sourceWindow, prepareTransportCast, joinTransportCast, receiveCast, joinCast, prepareCast, knownStates } from "./cast_receiver.mjs";
import { spawn, execFileSync } from "node:child_process";
import { once } from "node:events";
import { readFileSync, writeFileSync, renameSync } from "node:fs";
import { join } from "node:path";
import { createInterface } from "node:readline";
import { fileURLToPath } from "node:url";
import { createHash } from "node:crypto";

const [python,root,approved,mixPin,bankPin,native] = process.argv.slice(2);
const file = name => fileURLToPath(new URL(name,import.meta.url));
const bank = join(root,"host.formants.json");
const score = readFileSync(file("mixed.ostf"));
const saved = readFileSync(join(root,"cast.json"));
const cast = JSON.parse(saved);
const protocol = "offline-cast-worker/1";
const base = {protocol,score:score.toString("base64"),cast,castBytes:saved.toString("base64"),
  start:21000,frames:231480};
const keys = ["voice.lead","voice.lower"];
const group = ["--fallback",join(root,"group.ostfp"),approved];

const requests = new WeakMap();
const windowOf = reply => ({request:requests.get(reply),reply});
const left = {start:21000,frames:66001};
const right = {start:87001,frames:165479};
const assemble = (parts,pin) => joinCast(parts,keys,base.start,base.frames,pin);
function verifyJoin(parts,full) {
  const joined = assemble(parts,approved);
  assert.deepEqual(joined,receiveCast(requests.get(full),full,keys,approved));
  assert.throws(()=>assemble(parts),/unapproved/);
  assert.throws(()=>assemble(parts,"0".repeat(64)),/unapproved/);
  if (native) {
    // The standalone CLAP probe emits the same transport script at three rates.
    const play = (label,state) => {
      const path = join(root,label);
      writeFileSync(path,state);
      execFileSync(join(native,"host.exe"),[join(native,"voice.clap"),path,path+".f32"],
                   {windowsHide:true,timeout:30000});
      return readFileSync(path+".f32");
    };
    const count = [48000,44100,96000].reduce((n,hz)=>n+6*hz+257+514+17+240,0);
    for (const [id,state] of joined) {
      const actual = play("join-"+id,state);
      assert.equal(actual.length,count*4);
      assert.deepEqual(actual,play("live-"+id,Buffer.from(live.voices[id].state,"base64")));
    }
    console.log("PASS joined vs live CLAP at 48/44.1/96 kHz",count*joined.size,"samples");
  }
  return joined;
}

async function session(args, test) {
  const proc = spawn(python,["-I","-B","-X","utf8",file("cast_worker.py"),...args],
    {windowsHide:true,stdio:["pipe","pipe","inherit"]});
  const closed = once(proc,"close");
  const lines = createInterface({input:proc.stdout})[Symbol.asyncIterator]();
  const timer = setTimeout(()=>proc.kill(),90000);
  let ticket = 0;
  try {
    assert.equal(JSON.parse((await lines.next()).value).protocol,protocol);
    await test(async (changes={},reject=false) => {
      const msg = {...base,...changes,ticket:++ticket};
      proc.stdin.write(JSON.stringify(msg)+"\n");
      const reply = JSON.parse((await lines.next()).value);
      assert.equal(reply.protocol,protocol);
      assert.equal(reply.ticket,ticket);
      if (reject) {
        assert.ok(reply.error && !reply.voices,"unexpected playback");
        return;
      }
      assert.ok(!reply.error,reply.error);
      assert.equal(reply.sourceSha256,cast.sourceSha256);
      assert.deepEqual(Object.keys(reply.voices).sort(),keys);
      for (const id of keys) {
        const stem = reply.voices[id];
        assert.deepEqual(stem.selection,msg.cast.voices[id]);
        const b = Buffer.from(stem.state,"base64");
        assert.equal(b.toString("ascii",0,8),"OSTFPCM1");
        assert.equal(b.readUInt32LE(8),48000);
        assert.equal(b.readUInt32LE(12),msg.frames);
        assert.equal(b.readBigUInt64LE(16),BigInt(msg.start));
        assert.equal(b.length,24+2*msg.frames);
      }
      receiveCast(msg,reply,keys,approved);
      requests.set(reply,msg);
      return reply;
    });
  } finally {
    proc.stdin.end();
    const [code] = await closed;
    clearTimeout(timer);
    assert.equal(code,0);
  }
}

let live,prior;
function stored(reply,start=21000,frames=231480,liveVoice=null,mode="full") {
  assert.equal(reply.storedProjectSha256,approved);
  for (const id of keys) {
    const voice = reply.voices[id];
    assert.equal(voice.reuse.mode,id===liveVoice?mode:"stored");
    assert.equal(voice.requestId,live.voices[id].requestId);
    const from = 24+2*(start-21000);
    assert.deepEqual(Buffer.from(voice.state,"base64").subarray(24),
      Buffer.from(live.voices[id].state,"base64").subarray(from,from+2*frames));
  }
}

await session([...group,"--bank","alto",bank,bankPin],async send=>{
  live = await send();
  for (const id of keys) assert.equal(live.voices[id].reuse.mode,"full");
  const bytes = readFileSync(bank);
  writeFileSync(bank,Buffer.concat([bytes,Buffer.from(" ")]));
  await send({},true); // present but digest differs: no fallback
  renameSync(bank,bank+".changed");
  const absent = await send();
  assert.deepEqual(absent.missingBanks,["voice.lower"]);
  stored(absent);
  writeFileSync(bank,bytes);
  const back = await send();
  assert.ok(!back.storedProjectSha256);
  for (const id of keys) {
    // BankDigestMismatch evicts only the failed alias, even if the bank
    // subsequently goes missing before the approved file returns.
    assert.equal(back.voices[id].reuse.mode,id==="voice.lower"?"full":"reused",id);
    assert.equal(back.voices[id].state,live.voices[id].state);
  }
  const again=await send();
  for (const id of keys) {
    assert.equal(again.voices[id].reuse.mode,"reused",id);
    assert.equal(again.voices[id].state,live.voices[id].state);
  }
  if (native) {
    const other=structuredClone(cast);
    other.voices[keys[1]]=structuredClone(other.voices[keys[0]]);
    prior=await send({cast:other,castBytes:Buffer.from(JSON.stringify(other)).toString("base64")});
    assert.equal(prior.voices[keys[0]].state,live.voices[keys[0]].state);
    assert.notEqual(prior.voices[keys[1]].state,live.voices[keys[1]].state);
  }
});
const empty = join(root,"not-installed.json");
await session([...group,"--bank","alto",empty,bankPin],async send=>{
  const initial = await send();
  await send({knownStates:{}},true); // opt-in field disabled on this worker
  console.log("PASS legacy worker rejected unnegotiated references");
  assert.deepEqual(initial.missingBanks,["voice.lower"]);
  stored(initial);
  writeFileSync(empty,readFileSync(bank));
  const restored = await send();
  assert.ok(!restored.storedProjectSha256);
  for (const id of keys) {
    assert.equal(restored.voices[id].reuse.mode,"full");
    assert.equal(restored.voices[id].state,live.voices[id].state);
  }
});
await session([...group,"--bank","alto",join(root,"absent.json"),"0".repeat(64)],send=>send({},true));
await session(group,async send=>{
  const absent = await send();
  assert.deepEqual(absent.unregistered,["voice.lower"]);
  stored(absent);
  verifyJoin([windowOf(await send(left)),windowOf(await send(right))],absent);
  console.log("PASS stored join, 2 voices, missing and wrong approval refused");
  stored(await send({start:35000,frames:9600}),35000,9600);
  await send({start:20999},true);
  const other = structuredClone(cast);
  other.voices["voice.lower"].route="other";
  await send({cast:other},true);
  await send({cast:other,castBytes:Buffer.from(JSON.stringify(other)).toString("base64")},true);
  const edited = Buffer.concat([score,Buffer.from(" ")]);
  const updated = {...cast,sourceSha256:createHash("sha256").update(edited).digest("hex")};
  await send({score:edited.toString("base64"),cast:updated,
    castBytes:Buffer.from(JSON.stringify(updated)).toString("base64")},true);
});
const recovered = join(root,"hybrid.formants.json");
await session([...group,"--state-reuse","--hybrid","--reuse-hybrid","--bank","alto",recovered,bankPin],async send=>{
  const pair = await send();
  assert.deepEqual(pair.missingBanks,["voice.lower"]);
  stored(pair,21000,231480,"voice.lead");
  const slice = await send({start:35000,frames:9600});
  stored(slice,35000,9600,"voice.lead","reused");
  const retained = receiveCast(requests.get(pair),pair,keys,approved);
  const explicit = await send({knownStates:knownStates(retained)});
  stored(explicit,21000,231480,"voice.lead","reused");
  const forged = structuredClone(explicit);
  delete forged.voices[keys[0]].state;
  forged.voices[keys[0]].stateSha256 = knownStates(retained)[keys[0]];
  assert.throws(()=>receiveCast(requests.get(explicit),forged,keys,approved,retained),/unexpected packet/);
  console.log("PASS hybrid sent both packets and refused a substituted reference");
  await send({start:20999},true);
  const parts = [windowOf(await send(left)),windowOf(await send(right))];
  const joined = verifyJoin(parts,pair);
  const switched = structuredClone(parts);
  switched[1].reply.voices["voice.lead"].reuse.mode = "stored";
  assert.throws(()=>assemble(switched,approved),/changed audio source/);
  const moved = structuredClone(parts);
  moved[1].reply.unregistered = moved[1].reply.missingBanks;
  moved[1].reply.missingBanks = [];
  assert.throws(()=>assemble(moved,approved),/changed audio source/);
  const transport=[];
  const piece=async (hz,first,count)=>({first,count,...windowOf(await send(sourceWindow(hz,first,count)))});
  for (const [hz,first,count] of [[44100,95092,4594],[48000,103501,5000],[96000,207002,10000]]) {
    const a=await piece(hz,first,257);
    const b=await piece(hz,first+257,count-257);
    const stable=await prepareTransportCast([a,b],keys,hz,first,count,approved,{
      isCurrent:()=>true,nextTicket:()=>assert.fail("stable preview retried")
    });
    assert.deepEqual(stable,joinTransportCast([a,b],keys,hz,first,count,approved));
    assert.deepEqual(a.reply.missingBanks,[keys[1]]);
    transport.push({hz,first,count,a,stable});
  }
  writeFileSync(recovered,readFileSync(bank));
  const restoredRight = windowOf(await send(right));
  assert.equal(restoredRight.reply.voices[keys[1]].state,parts[1].reply.voices[keys[1]].state);
  assert.throws(()=>assemble([parts[0],restoredRight],approved),/changed audio source/);
  console.log("PASS hybrid join, 2 voices, 5 refusals including actual bank recovery");
  const crossing = [parts[0],restoredRight];
  let current = true, calls = 0, fresh;
  const ticket = restoredRight.request.ticket+1;
  const host = {
    isCurrent:()=>current, nextTicket:()=>ticket,
    async exchange(request) {
      calls++;
      assert.deepEqual(request,{...base,ticket});
      fresh = await send(request);
      assert.deepEqual(requests.get(fresh),request);
      return fresh;
    }
  };
  const prepare = (windows,options={}) =>
    prepareCast(windows,keys,base.start,base.frames,approved,{...host,...options});
  assert.deepEqual(await prepare(parts),joined);
  await assert.rejects(prepare(switched),/changed audio source/);
  await assert.rejects(prepare(crossing,{nextTicket:()=>ticket-1}),/stale retry/);
  await assert.rejects(prepare(crossing,{isCurrent:()=>false}),/superseded/);
  const discontinuous = structuredClone(crossing);
  discontinuous[1].reply.voices[keys[1]].requestId+="x";
  await assert.rejects(prepare(discontinuous),/changed render identity/);
  assert.equal(calls,0);
  const restored = await prepare(crossing);
  assert.equal(calls,1);
  assert.deepEqual(restored,joined);
  for (const id of keys) {
    assert.equal(fresh.voices[id].reuse.mode,"reused");
    assert.equal(fresh.voices[id].state,live.voices[id].state);
  }
  let attempts = 0;
  const fail = async (response,reason) => {
    const before = attempts;
    await assert.rejects(prepare(crossing,{exchange:async()=>{ attempts++; return response(); }}),reason);
    assert.equal(attempts,before+1);
  };
  await fail(()=>({...pair,ticket}),/unstable recovery/);
  await fail(()=>({...fresh,ticket:ticket-1}),/stale ticket/);
  await fail(()=>{const bad=structuredClone(fresh);bad.voices[keys[1]].requestId+="x";return bad;},/unstable/);
  await fail(()=>{const bad=structuredClone(fresh);bad.voices[keys[1]].state="";return bad;},/wrong size/);
  await fail(()=>{current=false;return fresh;},/superseded/);
  assert.deepEqual(joined,receiveCast(requests.get(pair),pair,keys,approved));
  console.log("PASS automatic recovery, zero stable retries, one full request, 9 refusals");
  const expected = requests.get(pair);
  for (const mutate of [
    x=>x.ticket++, x=>x.sourceSha256="bad", x=>x.storedProjectSha256="0".repeat(64),
    x=>x.voices["voice.lower"].reuse.mode="full", x=>x.voices["voice.lead"].selection.route="alto",
    x=>x.voices["voice.lower"].state=slice.voices["voice.lower"].state,
    x=>delete x.voices["voice.lower"], x=>x.unregistered.push("voice.lower")
  ]) {
    const copy = structuredClone(pair);
    mutate(copy);
    assert.throws(()=>receiveCast(expected,copy,keys,approved),/cast:/);
  }
  assert.throws(()=>receiveCast(expected,pair,keys),/unapproved/);
  assert.throws(()=>receiveCast(expected,pair,[keys[0],keys[0]],approved),/voice set/);
  assert.deepEqual([...receiveCast(expected,pair,[...keys].reverse(),approved).keys()],[...keys].reverse());
  console.log("PASS 10 receiver refusals and reversed routing");
  if (native) {
    for (const [name,msg,reply] of [["whole",expected,pair],
         ["region",{...base,ticket:2,start:35000,frames:9600},slice],
         ["restored",requests.get(fresh),fresh]]) {
      const packets = name==="whole" ? joined : name==="restored" ? restored : receiveCast(msg,reply,keys,approved);
      for (const [id,bytes] of packets) writeFileSync(join(root,name+"-"+id.slice(6)),bytes);
    }
    execFileSync(join(native,"host.exe"),[join(native,"voice.clap"),"--recall",root],
                 {stdio:"inherit",windowsHide:true,timeout:30000});
  }
  function checkHandoff(ready,hz,first,count,extent) {
    for (const [id,region] of ready) {
      const offset=24+2*(extent.start-base.start);
      for (const [name,source] of [["prior",prior],["live",live]]) {
        const packet=Buffer.from(region);
        const pcm=Buffer.from(source.voices[id].state,"base64");
        assert.equal(pcm.copy(packet,24,offset,offset+2*extent.frames),2*extent.frames);
        writeFileSync(join(root,name+"-"+id.slice(6)),packet);
      }
      if (id===keys[1]) {
        // Prove that the comparison singer differs after the 480-frame fade.
        const other=Buffer.from(prior.voices[id].state,"base64");
        assert.notDeepEqual(other.subarray(offset+2*2480,offset+2*2600),
                            region.subarray(24+2*2480,24+2*2600));
      }
      writeFileSync(join(root,"region-"+id.slice(6)),region);
    }
    writeFileSync(join(root,"window.txt"),[hz,first,count].join(" "));
    execFileSync(join(native,"host.exe"),[join(native,"voice.clap"),"--recall-rate",root],
                 {stdio:"inherit",windowsHide:true,timeout:30000});
  }
  for (const {hz,first,count,a,stable} of transport) {
    const b=await piece(hz,first+257,count-257);
    const pieces=[a,b];
    const extent=sourceWindow(hz,first,count);
    const next=b.request.ticket+1;
    let retries=0;
    const client={
      isCurrent:()=>true,nextTicket:()=>next,
      async exchange(request) {
        assert.equal(++retries,1);
        assert.deepEqual(request,{...base,...extent,ticket:next});
        const reply=await send(request);
        assert.deepEqual(requests.get(reply),request);
        return reply;
      }
    };
    const prepareRate=(items,options={},pin=approved)=>
      prepareTransportCast(items,keys,hz,first,count,pin,{...client,...options});
    assert.throws(()=>joinTransportCast(pieces,keys,hz,first,count,approved),/changed audio source/);
    await assert.rejects(prepareRate(pieces,{},"0".repeat(64)),/unapproved/);
    await assert.rejects(prepareRate([a,{...b,first:b.first+1}]),/discontinuous transport/);
    await assert.rejects(prepareRate(pieces,{isCurrent:()=>false}),/superseded/);
    assert.equal(retries,0);
    const ready=await prepareRate(pieces);
    assert.equal(retries,1);
    assert.deepEqual(ready,stable);
    for (const [id,bytes] of ready) {
      const offset=24+2*(extent.start-base.start);
      assert.deepEqual(bytes.subarray(24),restored.get(id).subarray(offset,offset+2*extent.frames));
    }
    if (native) checkHandoff(ready,hz,first,count,extent);
    console.log("PASS recovered transport",hz,count,extent.frames,retries);
  }
  // Keep the registration and its independent pin, but lose the actual bank.
  for (const item of transport) {
    item.local=await piece(item.hz,item.first,257);
    assert.ok(!Object.hasOwn(item.local.reply,"storedProjectSha256"));
  }
  renameSync(recovered,recovered+".offline");
  for (const {hz,first,count,local,stable} of transport) {
    const tail=await piece(hz,first+257,count-257);
    assert.deepEqual(tail.reply.missingBanks,[keys[1]]);
    const extent=sourceWindow(hz,first,count);
    const ticket=tail.request.ticket+1;
    let calls=0,answer;
    const client={
      retryOnBankLoss:true,isCurrent:()=>true,nextTicket:()=>ticket,
      async exchange(request) {
        assert.equal(++calls,1);
        assert.deepEqual(request,{...base,...extent,ticket});
        answer=await send(request);
        return answer;
      }
    };
    const retry=(extra={},pin=approved,items=[local,tail])=>
      prepareTransportCast(items,keys,hz,first,count,pin,{...client,...extra});
    await assert.rejects(retry({retryOnBankLoss:false}),/changed audio source/);
    await assert.rejects(retry({},"0".repeat(64)),/unapproved/);
    const unknown=structuredClone(tail);
    unknown.reply.unregistered=unknown.reply.missingBanks;
    unknown.reply.missingBanks=[];
    await assert.rejects(retry({},approved,[local,unknown]),/changed audio source/);
    assert.equal(calls,0);
    const ready=await retry();
    assert.equal(calls,1);
    assert.deepEqual(ready,stable);
    assert.equal(answer.storedProjectSha256,approved);
    assert.equal(answer.voices[keys[1]].reuse.mode,"stored");
    assert.notEqual(answer.voices[keys[0]].reuse.mode,"stored");
    for (const mutate of [
      r=>{r.unregistered=r.missingBanks;r.missingBanks=[];},
      r=>{r.voices[keys[0]].reuse.mode="stored";},
      r=>{delete r.storedProjectSha256;delete r.missingBanks;delete r.unregistered;
          r.voices[keys[1]].reuse.mode="full";}
    ]) {
      const bad=structuredClone(answer);
      mutate(bad);
      await assert.rejects(retry({exchange:async()=>bad}),/unstable recovery/);
    }
    if (native) checkHandoff(ready,hz,first,count,extent);
    console.log("PASS bank loss",hz,extent.frames,calls);
  }
});
await session(["--hybrid","--fallback",group[1],"0".repeat(64)],send=>send({},true));
console.log("PASS hybrid lead synthesis, stored lower, full and seek, invalid range and approval");
for (const args of [[],["--fallback",group[1],"0".repeat(64)],
                    ["--fallback",join(root,"mix.ostfp"),mixPin]]) {
  await session(args,send=>send({},true));
}
console.log("PASS live, missing file, restored file, absent route, 9600-frame slice, cold start and recovery, 9 refusals");
