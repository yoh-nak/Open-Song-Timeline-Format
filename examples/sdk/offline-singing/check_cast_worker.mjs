// Independent host. No SDK imports and no plug-in framework required.
import { joinCast, knownStates, receiveCast } from "./cast_receiver.mjs";
import assert from "node:assert/strict";
import { spawn, execFileSync } from "node:child_process";
import { createHash } from "node:crypto";
import { tmpdir } from "node:os";
import { resolve, join } from "node:path";
import { readFileSync, writeFileSync, mkdtempSync, rmSync } from "node:fs";
import { createInterface } from "node:readline";
import { fileURLToPath } from "node:url";
import { isDeepStrictEqual } from "node:util";

const path = name => fileURLToPath(new URL(name,import.meta.url));
const digest = bytes => createHash("sha256").update(bytes).digest("hex");
const protocol = "offline-cast-worker/1";
const [python,native] = process.argv.slice(2);
const child = spawn(python,["-I","-B","-X","utf8",path("cast_worker.py"),"--state-reuse",
  "--bank","alto",path("alto.formants.json"),"9275b52f22885dc53b7fe26a5848003f8ccfdb1a2401e81a26036a2ebd646ad1"],
  {windowsHide:true,stdio:["pipe","pipe","inherit"]});
const lines = createInterface({input:child.stdout})[Symbol.asyncIterator]();
const timeout = setTimeout(()=>child.kill(),240000);
const lineBytes = new WeakMap();
const read = async () => {
  const {value,done} = await lines.next();
  assert.ok(!done,"worker exited");
  const data = JSON.parse(value);
  lineBytes.set(data,Buffer.byteLength(value));
  assert.equal(data.protocol,protocol);
  return data;
};
try {
  const {routes,stateReuse,statePatch,patchRanges} = await read();
  assert.equal(patchRanges,"s16le-ranges/1");
  assert.equal(statePatch,"stem-patch/1");
  assert.equal(stateReuse,"ostfpcm1-sha256/1");
  const score = readFileSync(path("mixed.ostf"));
  const lead = "voice.lead", lower = "voice.lower";
  const select = route => ({route,binding:routes[route]});
  let ticket = 0;
  const request = (a,b) => ({protocol,ticket:++ticket,score:score.toString("base64"),
    start:21000,frames:231480,cast:{format:"offline-cast/1",sourceSha256:digest(score),
      voices:{[lead]:select(a),[lower]:select(b)}}});
  async function send(msg, modes, windows) {
    child.stdin.write(JSON.stringify(msg)+"\n");
    const result = await read();
    if (!modes) {
      assert.ok(result.error && !result.voices);
      return result;
    }
    assert.equal(result.ticket,msg.ticket);
    assert.ok(!result.error,result.error);
    assert.equal(result.sourceSha256,msg.cast.sourceSha256);
    assert.deepEqual(Object.keys(result.voices).sort(),[lead,lower]);
    const packets = [];
    for (const key of [lead,lower]) {
      const stem = result.voices[key];
      assert.deepEqual(stem.selection,msg.cast.voices[key]);
      assert.ok(stem.requestId);
      const raw = Buffer.from(stem.state,"base64");
      assert.equal(raw.toString("base64"),stem.state);
      assert.equal(raw.toString("ascii",0,8),"OSTFPCM1");
      assert.equal(raw.readUInt32LE(8),48000);
      assert.equal(raw.readUInt32LE(12),msg.frames);
      assert.equal(raw.readBigUInt64LE(16),BigInt(msg.start));
      assert.equal(raw.length,24+2*msg.frames);
      packets.push(raw);
    }
    const actual = [lead,lower].map(k=>result.voices[k].reuse.mode);
    console.log(msg.ticket,actual);
    assert.deepEqual(actual,modes);
    windows?.push({request:msg,reply:result});
    return packets;
  }
  const ids = [lead,lower];
  const hold = packets => new Map(ids.map((id,i)=>[id,packets[i]]));
  async function delta(msg,held,transmitted) {
    msg.knownStates = knownStates(held);
    child.stdin.write(JSON.stringify(msg)+"\n");
    const reply = await read();
    const packets = receiveCast(msg,reply,ids,undefined,held);
    assert.deepEqual(ids.filter(id=>Object.hasOwn(reply.voices[id],"state")),transmitted);
    console.log("state transfer",msg.ticket,transmitted,lineBytes.get(reply));
    return {request:msg,reply,held,packets};
  }
  const a = await send(request("extended","extended"),["full","full"]);
  const lowerChange = await delta(request("extended","alto"),hold(a),[lower]);
  const b = [...lowerChange.packets.values()];
  assert.deepEqual(b,await send(request("extended","alto"),["reused","reused"]));
  assert.deepEqual(a[0],b[0]);
  assert.notDeepEqual(a[1],b[1]);
  const stale = request("extended","alto");
  stale.cast.sourceSha256="0".repeat(64);
  assert.match((await send(stale)).error,/stale/);
  assert.match((await send(stale)).error,/ticket/);
  const wrong = request("extended","alto");
  wrong.cast.voices[lower].binding=routes.extended;
  await send(wrong);
  const missing = request("extended","alto");
  missing.cast.voices[lower].route="absent";
  await send(missing);
  const leadChange = await delta(request("compact-wide","alto"),hold(b),[lead]);
  const c = [...leadChange.packets.values()];
  const unchanged = await delta(request("compact-wide","alto"),hold(c),[]);
  assert.deepEqual([...unchanged.packets.values()],c);
  const baseline = [];
  assert.deepEqual(await send(request("compact-wide","alto"),["reused","reused"],baseline),c);
  console.log("full reply",lineBytes.get(baseline[0].reply));
  assert.deepEqual(joinCast([unchanged],ids,21000,231480),hold(c));
  const validate = (msg,reply,held) => receiveCast(msg,reply,ids,undefined,held);
  const {request:msg,reply,held} = unchanged;
  const corrupt = new Map(held);
  corrupt.set(lower,Buffer.from(c[1]));
  corrupt.get(lower)[24]^=1;
  assert.throws(()=>validate(msg,reply,corrupt),/stale held/);
  assert.throws(()=>validate(msg,reply,new Map()),/missing held/);
  assert.throws(()=>validate(msg,reply,hold([c[1],c[0]])),/stale held/);
  assert.throws(()=>validate({...msg,knownStates:{}},reply,held),/unexpected packet/);
  assert.throws(()=>validate({...msg,start:msg.start+1},reply,held),/wrong packet/);
  const both = structuredClone(reply);
  both.voices[lead].state = c[0].toString("base64");
  assert.throws(()=>validate(msg,both,held),/unexpected packet/);
  const badRef = structuredClone(reply);
  badRef.voices[lead].stateSha256 = "0".repeat(64);
  assert.throws(()=>validate(msg,badRef,held),/unexpected packet/);
  for (const pins of [{unknown:digest(c[0])},{[lead]:"bad"},null]) {
    const failed = await send({...request("compact-wide","alto"),knownStates:pins});
    assert.match(failed.error,/knownStates/);
  }
  console.log("PASS 7 receiver and 3 worker reference refusals");
  assert.notDeepEqual(c[0],b[0]);
  assert.deepEqual(c[1],b[1]);
  const refused = request("compact-wide","alto");
  const unsupported = JSON.parse(score);
  const event = unsupported.tracks[0].clips[0].vocalPerformances[0].phonemeEvents[0];
  event.symbol = "ɬ";
  const raw = Buffer.from(JSON.stringify(unsupported));
  refused.score = raw.toString("base64");
  refused.cast.sourceSha256 = digest(raw);
  const failure = await send(refused);
  console.log("unsupported",failure.error,JSON.stringify(failure.diagnostics).slice(0,330));
  assert.ok(failure.diagnostics.some(x=>x.voiceId===lead && x.eventId===event.id));
  const again = await send(request("compact-wide","alto"),["reused","reused"]);
  assert.ok(isDeepStrictEqual(c,again));
  const pieces = [];
  const cut = 87001;
  for (const [start,end] of [[21000,cut],[cut,252480]]) {
    await send({...request("compact-wide","alto"),start,frames:end-start},["reused","reused"],pieces);
  }
  const assemble = (parts,frames=231480) => joinCast(parts,[lead,lower],21000,frames);
  const joined = [...assemble(pieces).values()];
  assert.deepEqual(joined,c);
  assert.throws(()=>assemble(pieces.slice(0,1)),/incomplete/);
  assert.throws(()=>assemble(pieces,231479),/discontinuous/);
  assert.throws(()=>assemble([...pieces].reverse()),/discontinuous/);
  for (const delta of [-1,1]) {
    const parts = structuredClone(pieces);
    parts[1].request.start+=delta;
    for (const stem of Object.values(parts[1].reply.voices)) {
      const packet = Buffer.from(stem.state,"base64");
      packet.writeBigUInt64LE(BigInt(cut+delta),16);
      stem.state = packet.toString("base64");
    }
    assert.throws(()=>assemble(parts,231481),/discontinuous/);
  }
  const staleParts = structuredClone(pieces);
  staleParts[1].request.ticket = staleParts[1].reply.ticket = pieces[0].request.ticket;
  assert.throws(()=>assemble(staleParts),/stale/);
  const changedParts = structuredClone(pieces);
  changedParts[1].reply.voices[lower].requestId+="x";
  assert.throws(()=>assemble(changedParts),/changed render identity/);
  const recast = structuredClone(pieces);
  recast[1].request.cast.voices[lead] = recast[1].reply.voices[lead].selection = select("extended");
  assert.throws(()=>assemble(recast),/one synthesis snapshot/);
  console.log("PASS joined cast, 2 voices, 8 refusals");
  if (native) {
    const dir = mkdtempSync(join(tmpdir(),"ostf-cast-"));
    try {
      for (const [i,name] of ["lead","lower"].entries()) {
        writeFileSync(join(dir,"old-"+name),a[i]);
        writeFileSync(join(dir,"new-"+name),joined[i]);
      }
      const play = (name,bytes) => {
        const input = join(dir,name), output = input+".f32";
        writeFileSync(input,bytes);
        execFileSync(resolve(native,"host.exe"),[resolve(native,"voice.clap"),input,output],
          {windowsHide:true});
        return readFileSync(output);
      };
      const whole = play("whole",c[0]);
      assert.deepEqual(play("joined",joined[0]),whole);
      const split = pieces.map(({reply},i)=>play("piece"+i,Buffer.from(reply.voices[lead].state,"base64")));
      let offset = 0;
      for (const hz of [48000,44100,96000]) {
        let error = 0;
        for (let i=offset; i<offset+6*hz*4; i+=4)
          error = Math.max(error,Math.abs(whole.readFloatLE(i)-split[0].readFloatLE(i)-split[1].readFloatLE(i)));
        console.log("host Hz, separate max error, joined max error",hz,error,0);
        assert.equal(error===0,hz===48000);
        offset += (6*hz+257+514+17+240)*4;
      }
      assert.equal(offset,whole.length);
      if (process.argv[4]==="--fade") {
        execFileSync(resolve(native,"host.exe"),[resolve(native,"voice.clap"),"--fade",dir],
          {windowsHide:true,stdio:"inherit"});
        const audio = readFileSync(join(dir,"comparison.f32"));
        assert.equal(audio.length,96000*16);
        const pair = [Buffer.alloc(96000*4),Buffer.alloc(96000*4)];
        for (let i=0;i<96000;i++) for (let v=0;v<2;v++) {
          const hard = audio.readFloatLE(i*16+4*v), smooth = audio.readFloatLE(i*16+8+4*v);
          if (i<48000 || i>=48479) assert.equal(hard,smooth);
          for (const [j,value] of [hard,smooth].entries()) {
            assert.ok(Number.isFinite(value));
            pair[j].writeInt16LE(Math.round(value*32768),4*i+2*v);
          }
        }
        if (process.argv[5]) for (const [j,name] of ["abrupt","fade"].entries()) {
          const wav = Buffer.alloc(44);
          wav.write("RIFF"); wav.writeUInt32LE(36+pair[j].length,4); wav.write("WAVEfmt ",8);
          wav.writeUInt32LE(16,16); wav.writeUInt16LE(1,20); wav.writeUInt16LE(2,22);
          wav.writeUInt32LE(48000,24); wav.writeUInt32LE(192000,28);
          wav.writeUInt16LE(4,32); wav.writeUInt16LE(16,34); wav.write("data",36);
          wav.writeUInt32LE(pair[j].length,40);
          writeFileSync(join(process.argv[5],name+".wav"),Buffer.concat([wav,pair[j]]),{flag:"wx"});
        }
      }
      execFileSync(resolve(native,"host.exe"),[resolve(native,"voice.clap"),"--group",dir],
        {windowsHide:true,stdio:"inherit"});
    } finally { rmSync(dir,{recursive:true,force:true}); }
  }
  const edit = request("compact-wide","alto");
  const doc = JSON.parse(score);
  doc.tracks[0].clips[0].notes.at(-1).pitch+=2;
  const changed = Buffer.from(JSON.stringify(doc));
  edit.score=changed.toString("base64");
  edit.cast.sourceSha256=digest(changed);
  const changedTake = await delta(edit,hold(c),[lead]);
  const d = [...changedTake.packets.values()];
  assert.equal(changedTake.reply.voices[lead].reuse.mode,"partial");
  assert.deepEqual(d,await send({...edit,ticket:++ticket,knownStates:{}},["reused","reused"]));
  assert.notDeepEqual(d[0],c[0]);
  assert.deepEqual(d[1],c[1]);
  // Restore the original pitch, then repeat the identical edit with span delivery.
  const undo = request("compact-wide","alto");
  undo.patchBases = {[lead]:"wrong-base"};
  const original = await delta(undo,hold(d),[lead]);
  assert.deepEqual([...original.packets.values()],c);
  const patched = await delta({...edit,ticket:++ticket,patchBases:{
    [lead]:original.reply.voices[lead].requestId}},hold(c),[]);
  const patch = patched.reply.voices[lead].statePatch;
  assert.equal(patch.header.format,"stem-patch/1");
  assert.equal(patched.reply.voices[lower].stateSha256,digest(c[1]));
  assert.deepEqual([...patched.packets.values()],d);
  assert.deepEqual(joinCast([patched],ids,21000,231480),hold(d));
  assert.ok(lineBytes.get(patched.reply)<lineBytes.get(changedTake.reply));
  const start = patch.header.startFrame, end = patch.header.endFrame;
  const at = frame=>24+2*(frame-21000);
  assert.ok(start>21000 && end<=252480);
  for (const frame of [start,end-1])
    assert.notEqual(c[0].readInt16LE(at(frame)),d[0].readInt16LE(at(frame)));
  assert.deepEqual(c[0].subarray(0,at(start)),d[0].subarray(0,at(start)));
  assert.deepEqual(c[0].subarray(at(end)),d[0].subarray(at(end)));
  console.log("patch frames",start,end,"PCM bytes",Buffer.from(patch.pcm,"base64").length);
  for (const mutate of [
    p=>p.header.voiceId=lower,p=>p.header.beforeId+="x",p=>p.header.afterId+="x",
    p=>p.header.startFrame--,p=>p.header.endFrame++,p=>p.header.origin++,
    p=>p.packetSha256="0".repeat(64),p=>p.header.afterSha256="0".repeat(64),
    p=>p.pcm=p.pcm.slice(4),p=>p.pcm="!!!!"+p.pcm.slice(4),
    (p,v)=>v.stateSha256=digest(c[0]),(p,v)=>v.state=""
  ]) {
    const copy = structuredClone(patched.reply);
    mutate(copy.voices[lead].statePatch,copy.voices[lead]);
    assert.throws(()=>validate(patched.request,copy,patched.held));
  }
  assert.throws(()=>validate(patched.request,patched.reply,hold(d)),/stale patch base/);
  assert.throws(()=>validate({...patched.request,patchBases:{}},patched.reply,patched.held),/unexpected stem/);
  assert.deepEqual([...patched.held.values()],c);
  const bad = {...edit,ticket:++ticket,patchBases:{unknown:"x"}};
  assert.match((await send(bad)).error,/patchBases/);
  console.log("PASS patch, stale base fallback, 14 receiver and 1 worker refusals");
  // Separate process, no region cache and no host-held packets.
  const cold = execFileSync(python,["-I","-B","-X","utf8",path("cast_worker.py"),
    "--bank","alto",path("alto.formants.json"),edit.cast.voices[lower].binding.voicebank.sha256],
    {input:JSON.stringify({...edit,knownStates:undefined})+"\n",encoding:"utf8",
     windowsHide:true,timeout:120000,maxBuffer:4*1024*1024});
  const fresh = JSON.parse(cold.trim().split("\n")[1]);
  assert.deepEqual(ids.map(id=>fresh.voices[id].reuse.mode),["full","full"]);
  const coldPackets = receiveCast({...edit,knownStates:undefined},fresh,ids);
  assert.deepEqual(patched.packets,coldPackets);
  if (native) {
    const folder = mkdtempSync(join(tmpdir(),"ostf-patch-"));
    try {
      const play = (name,packet) => {
        const input=join(folder,name), output=input+".f32";
        writeFileSync(input,packet);
        execFileSync(resolve(native,"host.exe"),[resolve(native,"voice.clap"),input,output],
                     {windowsHide:true,timeout:30000});
        return readFileSync(output);
      };
      const played=play("patched",patched.packets.get(lead));
      assert.equal(played.length,4*1131684);
      assert.deepEqual(played,play("fresh",coldPackets.get(lead)));
      console.log("PASS restored lead vs cold CLAP, 1131684 samples");
    } finally { rmSync(folder,{recursive:true,force:true}); }
  }
  const window = {...edit,ticket:++ticket,start:35000,frames:9600};
  const slices = await send(window,["reused","reused"]);
  const moved = await delta({...window,ticket:++ticket,start:35001},hold(slices),ids);
  assert.equal(moved.packets.get(lead).readBigUInt64LE(16),35001n);
  for (const [i,packet] of slices.entries()) {
    const offset=24+2*(window.start-edit.start);
    assert.deepEqual(packet.subarray(24),d[i].subarray(offset,offset+2*window.frames));
  }
  // Two separated edits around a rest and a tempo change. Keep the middle
  // from the original take only if every reconstructed byte is verified.
  const rest = JSON.parse(score);
  const clip = rest.tracks[0].clips[0];
  clip.notes[1].duration=360;
  clip.vocalPerformances[0].phonemeEvents[2].duration=360;
  function restRequest() {
    const msg=request("compact-wide","alto");
    const bytes=Buffer.from(JSON.stringify(rest));
    msg.score=bytes.toString("base64");
    msg.cast.sourceSha256=digest(bytes);
    return msg;
  }
  const startJob=restRequest();
  const restBase=await delta(startJob,new Map(),ids);
  clip.notes[0].pitch+=2;
  clip.notes.at(-1).pitch+=2;
  const patchBases={[lead]:restBase.reply.voices[lead].requestId};
  const dense=await delta({...restRequest(),patchBases},restBase.packets,[]);
  assert.ok(!Object.hasOwn(dense.reply.voices[lead].statePatch,"ranges"));
  const reset=await delta({...startJob,ticket:++ticket},new Map(),ids);
  assert.deepEqual(reset.packets,restBase.packets);
  const sparse=await delta({...restRequest(),patchBases,patchRanges},reset.packets,[]);
  const packed=sparse.reply.voices[lead].statePatch;
  assert.deepEqual(packed.ranges,[[24003,78000],[204000,252442]]);
  assert.equal(Buffer.from(packed.pcm,"base64").length,204878);
  assert.deepEqual(sparse.packets,dense.packets);
  assert.deepEqual(joinCast([sparse],ids,21000,231480),dense.packets);
  assert.ok(lineBytes.get(sparse.reply)<lineBytes.get(dense.reply));
  const direct=restRequest();
  const independent=execFileSync(python,["-I","-B","-X","utf8",path("cast_worker.py"),
    "--bank","alto",path("alto.formants.json"),direct.cast.voices[lower].binding.voicebank.sha256],
    {input:JSON.stringify(direct)+"\n",encoding:"utf8",windowsHide:true,timeout:120000,maxBuffer:4*1024*1024});
  const rendered=JSON.parse(independent.trim().split("\n")[1]);
  assert.deepEqual(ids.map(id=>rendered.voices[id].reuse.mode),["full","full"]);
  assert.deepEqual(sparse.packets,receiveCast(direct,rendered,ids));
  const retained=reset.packets.get(lead).subarray(at(78000),at(204000));
  assert.ok(retained.some(x=>x!==0));
  assert.deepEqual(retained,sparse.packets.get(lead).subarray(at(78000),at(204000)));
  for (const change of [
    p=>p.ranges.reverse(),p=>p.ranges[0][0]++,p=>p.ranges[1][1]--,
    p=>p.ranges[1][0]=77999,p=>p.ranges[1][0]=78000,p=>p.ranges[1][0]+=0.5,
    p=>p.ranges[0][1]++,p=>p.ranges[0][1]--,p=>p.ranges.length=1,
    p=>p.ranges=Array(65).fill([1,2]),p=>p.ranges=null,p=>delete p.ranges,
    p=>p.header.endFrame=Number.MAX_SAFE_INTEGER,
    p=>{p.ranges[0][1]++;p.ranges[1][0]++;}
  ]) {
    const copy=structuredClone(sparse.reply);
    change(copy.voices[lead].statePatch);
    assert.throws(()=>validate(sparse.request,copy,sparse.held));
  }
  assert.throws(()=>validate({...sparse.request,patchRanges:undefined},sparse.reply,sparse.held),/invalid patch ranges/);
  for (const fields of [{patchRanges},{patchRanges:"bad",knownStates:knownStates(reset.packets),patchBases}]) {
    const invalid=await send({...restRequest(),...fields});
    assert.match(invalid.error,/patchRanges/);
  }
  assert.deepEqual(reset.packets,restBase.packets);
  console.log("PASS two edits dense/sparse",lineBytes.get(dense.reply),lineBytes.get(sparse.reply),
              "cold parity, 126000 retained frames, 15 receiver + 2 worker refusals");
  console.log("PASS independent cast switches, 5 refusals, note edit and mid-song region");
} finally {
  child.stdin.end();
  clearTimeout(timeout);
}
