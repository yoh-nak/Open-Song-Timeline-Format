// Host-side phone previews, independent cold renders and stale-state checks.
import assert from "node:assert/strict";
import {auditionEdits} from "./audition_edits.mjs";
import {spawn,execFileSync} from "node:child_process";
import {createHash} from "node:crypto";
import {tmpdir} from "node:os";
import {join,resolve} from "node:path";
import {existsSync,mkdtempSync,readFileSync,rmSync,writeFileSync} from "node:fs";
import {fileURLToPath} from "node:url";
import {createInterface} from "node:readline";
import {savePreviewCastState,saveCastState,restoreCastState,joinTransportCast,joinCast,sourceWindow,reopenCast,boundaryRequest,knownStates,receiveCast} from "./cast_receiver.mjs";

const [python,native,audition]=process.argv.slice(2).filter(arg=>!["--smooth-pickup-s","--anchor-pickup-s"].includes(arg));
const path=name=>fileURLToPath(new URL(name,import.meta.url));
const args=["-I","-B","-X","utf8",path("cast_worker.py"),
  "--bank","alto",path("alto.formants.json"),"9275b52f22885dc53b7fe26a5848003f8ccfdb1a2401e81a26036a2ebd646ad1"];
assert.deepEqual(sourceWindow(96000,1,1),{start:0,frames:2});
assert.deepEqual(sourceWindow(44100,147,1),{start:160,frames:1});
assert.deepEqual(sourceWindow(48000,2147483647*48000-1,1),{start:2147483647*48000-1,frames:1});
for (const args of [[32000,0,1],[44100,-1,1],[48000,1.5,1],[96000,0,0],
                    [48000,0,2880001],[96000,2147483647*96000-1,1]])
  assert.throws(()=>sourceWindow(...args),/cast:/);
const anchored=process.argv.find(arg=>["--anchor-pickup-s","--smooth-pickup-s"].includes(arg));
if (anchored) args.push(anchored);
args.push("--pin-profile");
const child=spawn(python,[...args,"--event-plan","--state-reuse"],{windowsHide:true,stdio:["pipe","pipe","inherit"]});
const timeout=setTimeout(()=>child.kill(),native ? 540000 : 360000);
const lines=createInterface({input:child.stdout})[Symbol.asyncIterator]();
const read=async()=>JSON.parse((await lines.next()).value);
const lead="voice.lead", lower="voice.lower", ids=[lead,lower];
const raw=readFileSync(path("mixed.ostf"));
const move={voiceId:lead,left:"a.lead.1",right:"s.lead.2",fromFrame:102000,toFrame:103500};
try {
  const {protocol,routes,eventPlan:format,renderProfile}=await read();
  assert.equal(renderProfile.format,"offline-render-profile/1");
  assert.equal(format,"singing-region-events/1");
  let ticket=0;
  const job=(score=raw,plan={format},start=21000,frames=231480)=>{
    const cast={format:"offline-cast/1",sourceSha256:createHash("sha256").update(score).digest("hex"),
      voices:Object.fromEntries(ids.map(id=>[id,{route:"extended",binding:routes.extended}]))};
    return {protocol,renderProfile:structuredClone(renderProfile),ticket:++ticket,score:score.toString("base64"),cast,start,frames,eventPlan:plan};
  };
  async function send(request,base,refuse=false) {
    const held=base?.packets;
    if (held) {
      request.knownStates=knownStates(held);
      request.patchBases={[lead]:base.reply.voices[lead].requestId};
    }
    child.stdin.write(JSON.stringify(request)+"\n");
    const reply=await read();
    assert.equal(reply.ticket,request.ticket);
    if (refuse) {
      assert.ok(reply.error && !reply.voices);
      console.log("refused",reply.error);
      return reply;
    }
    assert.ok(!reply.error,reply.error);
    const packets=receiveCast(request,reply,ids,undefined,held);
    return {request,reply,held,packets};
  }
  function cold(score) {
    const request=job(score);
    delete request.eventPlan;
    const text=execFileSync(python,args,{input:JSON.stringify(request)+"\n",encoding:"utf8",
      windowsHide:true,maxBuffer:4*1024*1024,timeout:120000});
    return receiveCast(request,JSON.parse(text.trim().split("\n")[1]),ids);
  }
  const event=(take,id)=>take.reply.voices[lead].events.find(e=>e.eventId===id);
  const missing=job();
  delete missing.renderProfile;
  assert.match((await send(missing,null,true)).error,/render profile/);
  const wrong=job();
  wrong.renderProfile.engineSha256="0".repeat(64);
  assert.match((await send(wrong,null,true)).error,/render profile/);
  const first=await send(job());
  const changedReply=structuredClone(first.reply);
  changedReply.renderProfile.settingsId="unknown";
  assert.throws(()=>receiveCast(first.request,changedReply,ids),/render profile/);
  delete changedReply.renderProfile;
  assert.throws(()=>receiveCast(first.request,changedReply,ids),/render profile/);
  assert.equal(event(first,"s.lead").noteOffsetFrames,-3000);
  assert.equal(event(first,"a.lead").curveId,"curve.lead");
  assert.equal(event(first,"s.lead.2").startFrame,102000);
  const moved=await send(job(raw,{format,moves:[move]}),first);
  assert.equal(moved.reply.eventPlan.moves[0].toTick,2790);
  assert.equal(event(moved,"s.lead.2").noteOffsetFrames,-4500);
  if (anchored) {
    const offset=24+2*(108000-first.request.start);
    const a=first.packets.get(lead), b=moved.packets.get(lead);
    assert.ok(a.subarray(offset).equals(b.subarray(offset)),"timing leaked past note attack");
    assert.ok(a.subarray(0,offset-12000).equals(b.subarray(0,offset-12000)));
    assert.ok(!a.subarray(offset-12000,offset).equals(b.subarray(offset-12000,offset)));
    console.log("PASS anchored lead",moved.reply.voices[lead].statePatch.header.endFrame);
  }
  const direct=JSON.parse(raw);
  const phones=direct.tracks[0].clips[0].vocalPerformances[0].phonemeEvents;
  phones[2].duration+=30; phones[3].start+=30; phones[3].duration-=30;
  const encode=()=>Buffer.from(JSON.stringify(direct));
  async function save(take,score,expected) {
    const edits=boundaryRequest(take.request,take.reply,ids,take.held);
    const dir=mkdtempSync(join(tmpdir(),"ostf-boundary-"));
    try {
      const source=join(dir,"source.ostf"), moves=join(dir,"moves.json"), output=join(dir,"edited.ostf");
      function run(bytes,plan) {
        writeFileSync(source,bytes);
        writeFileSync(moves,JSON.stringify(plan));
        return JSON.parse(execFileSync(python,["-I","-B","-X","utf8",path("save_cast_events.py"),
          "--score",source,"--moves",moves,"--output",output],{windowsHide:true,stdio:["ignore","pipe","pipe"]}));
      }
      if (score===raw) {
        assert.throws(()=>run(Buffer.concat([raw,Buffer.from(" ")]),edits),/stale/);
        for (const fields of [{fromFrame:101950},{toFrame:103501},{voiceId:lower}])
          assert.throws(()=>run(raw,{...edits,moves:[{...move,...fields}]}),/boundary/);
        assert.ok(!existsSync(output));
      }
      const receipt=run(score,edits);
      assert.equal(receipt.moves[0].toTick,2790);
      assert.equal(receipt.moves[0].errorFrames,0);
      assert.equal(receipt.sourceSha256,take.request.cast.sourceSha256);
      assert.throws(()=>run(score,edits),/File exists|Errno 17/);
      assert.deepEqual(readFileSync(source),score);
      const preview=savePreviewCastState(take.request,take.reply,ids,take.held);
      const previewPath=join(dir,"preview.json"),previewOut=join(dir,"preview-pcm");
      writeFileSync(previewPath,preview.bytes);
      const greeting={protocol,routes,renderProfile,eventPlan:format};
      const resume=(bytes=score,h=greeting)=>restoreCastState(preview.bytes,preview.sha256,
        bytes,h,take.request.ticket);
      const draft=resume();
      assert.deepEqual(draft.request.eventPlan,take.request.eventPlan);
      assert.ok(!draft.request.patchBases && !draft.request.knownStates);
      assert.throws(()=>resume(readFileSync(output)),/wrong saved score/);
      assert.throws(()=>resume(score,{...greeting,eventPlan:undefined}),/lacks preview/);
      if (!take.held) {
        assert.deepEqual(draft.accept(take.reply),take.packets);
        const wrong=structuredClone(take.reply);
        wrong.eventPlan.moves[0].toTick++;
        assert.throws(()=>draft.accept(wrong),/boundary timing differs/);
      }
      const invalid=JSON.parse(preview.bytes);
      invalid.boundaryMoves.push(invalid.boundaryMoves[0]);
      const bad=Buffer.from(JSON.stringify(invalid));
      assert.throws(()=>restoreCastState(bad,createHash("sha256").update(bad).digest("hex"),
        score,greeting,1),/invalid preview move/);
      execFileSync(process.execPath,[path("restore_cast.mjs"),python,source,previewPath,preview.sha256,
        previewOut,"--event-plan",...args.slice(5).filter(arg=>arg!=="--pin-profile")],
        {windowsHide:true,timeout:140000});
      for (const [i,id] of ids.entries())
        assert.deepEqual(readFileSync(join(previewOut,i+".pcm")),take.packets.get(id));
      assert.deepEqual(readFileSync(source),score);
      console.log("PASS cold preview, original score unchanged",preview.bytes.length,"bytes");
      const archive=join(dir,"preview.ostfp"),bankFree=join(dir,"bank-free");
      const bake=(file,pin)=>execFileSync(process.execPath,[path("bake_preview.mjs"),python,source,
        file,pin,archive,...args.slice(5).filter(arg=>arg!=="--pin-profile")],
        {encoding:"utf8",windowsHide:true,stdio:"pipe",timeout:190000}).trim();
      const wrongTick=JSON.parse(preview.bytes);
      wrongTick.boundaryMoves[0].toTick++;
      const altered=Buffer.from(JSON.stringify(wrongTick)),alteredPath=join(dir,"wrong-tick.json");
      const alteredPin=createHash("sha256").update(altered).digest("hex");
      writeFileSync(alteredPath,altered);
      assert.throws(()=>bake(alteredPath,alteredPin),e=>e.stderr.includes("preview timing mismatch"));
      assert.ok(!existsSync(archive));
      const approved=bake(previewPath,preview.sha256);
      const stored=(file,pin,digest)=>execFileSync(process.execPath,[path("restore_cast.mjs"),
        "--stored",archive,file,pin,bankFree,digest],{windowsHide:true,stdio:"pipe",timeout:45000});
      assert.throws(()=>stored(alteredPath,alteredPin,approved),
        e=>e.stderr.toString().includes("stored edits or render profile mismatch"));
      assert.throws(()=>stored(previewPath,preview.sha256,"0".repeat(64)));
      assert.ok(!existsSync(bankFree));
      stored(previewPath,preview.sha256,approved);
      for (const [i,id] of ids.entries())
        assert.deepEqual(readFileSync(join(bankFree,i+".pcm")),take.packets.get(id));
      assert.deepEqual(readFileSync(source),score);
      console.log("PASS bank-free preview archive, wrong tick and wrong approval refused");
      if (take.request.cast.voices[lower].route==="alto") {
        const absent=join(dir,"unavailable.formants.json");
        const opts=args.slice(5).filter(arg=>arg!=="--pin-profile");
        const zero="0".repeat(64);
        function recall(name,mode,digest,bank,pin=opts[3],ok=true) {
          const out=join(dir,name);
          const run=()=>execFileSync(process.execPath,[path("restore_cast.mjs"),python,source,
            previewPath,preview.sha256,out,mode,archive,digest,"--event-plan",
            ...bank?["--bank","alto",bank,pin]:[],...opts.slice(4)],
            {windowsHide:true,stdio:"pipe",timeout:140000});
          if (!ok) {
            assert.throws(run);
            assert.ok(!existsSync(out));
            return;
          }
          run();
          for (const [i,id] of ids.entries())
            assert.deepEqual(readFileSync(join(out,i+".pcm")),take.packets.get(id));
        }
        recall("automatic","--on-missing-bank",approved,absent);
        recall("hybrid","--hybrid-preview",approved,absent);
        recall("recovered","--hybrid-preview",zero,opts[2]);
        for (const mode of ["--on-missing-bank","--hybrid-preview"]) {
          recall("unapproved",mode,zero,absent,opts[3],false);
          recall("unregistered",mode,approved,null,opts[3],false);
          recall("conflict",mode,approved,absent,zero,false);
        }
        console.log("PASS preview automatic, hybrid, full recovery and 6 refusals");
      }
      const saved=readFileSync(output);
      assert.deepEqual(saved,expected);
      assert.equal(receipt.resultSha256,job(saved).cast.sourceSha256);
      const worker=spawn(python,args,{windowsHide:true,stdio:["pipe","pipe","inherit"]});
      const stop=setTimeout(()=>worker.kill(),120000);
      try {
        const stream=createInterface({input:worker.stdout})[Symbol.asyncIterator]();
        const next=async()=>JSON.parse((await stream.next()).value);
        const hello=await next();
        const reopen=(r=receipt,b=saved,h=hello)=>reopenCast(take,ids,r,b,h,1);
        assert.throws(()=>reopen({...receipt,sourceSha256:receipt.resultSha256}),/stale boundary/);
        assert.throws(()=>reopen(receipt,score),/stale boundary/);
        const wrong=structuredClone(receipt);
        wrong.moves[0].toTick++;
        assert.throws(()=>reopen(wrong),/stale boundary/);
        const route=take.request.cast.voices[lower].route;
        const changed=structuredClone(hello);
        changed.routes[route].singer.version="unavailable";
        assert.throws(()=>reopen(receipt,saved,changed),/changed route/);
        delete changed.routes[route];
        assert.throws(()=>reopen(receipt,saved,changed),/missing/);
        const legacy=structuredClone(hello);
        delete legacy.renderProfile;
        assert.throws(()=>reopen(receipt,saved,legacy),/render profile/);
        const request=reopen();
        assert.deepEqual(request.renderProfile,take.request.renderProfile);
        if (score===raw) {
          // A second worker advertises identical voice bindings with a different clock.
          const otherArgs=args.filter(arg=>arg!==anchored);
          otherArgs.push(anchored==="--smooth-pickup-s" ? "--anchor-pickup-s" : "--smooth-pickup-s");
          const [other,rejected]=execFileSync(python,otherArgs,{input:JSON.stringify(request)+"\n",
            windowsHide:true,timeout:30000,encoding:"utf8"}).trim().split("\n").map(x=>JSON.parse(x));
          assert.deepEqual(other.routes,hello.routes);
          assert.notEqual(other.renderProfile.settingsId,hello.renderProfile.settingsId);
          assert.throws(()=>reopen(receipt,saved,other),/render profile/);
          assert.match(rejected.error,/render profile/);
          assert.ok(!rejected.voices);
          console.log("PASS cross-worker profile refusal",hello.renderProfile.settingsId,other.renderProfile.settingsId);
        }
        assert.deepEqual(request.cast.voices,take.request.cast.voices);
        assert.notEqual(request.cast.voices[lower].binding,take.request.cast.voices[lower].binding);
        assert.deepEqual(Object.keys(request).sort(),["cast","frames","protocol","renderProfile","score","start","ticket"]);
        worker.stdin.write(JSON.stringify(request)+"\n");
        const reply=await next();
        const whole=receiveCast(request,reply,ids);
        assert.deepEqual(whole,take.packets);
        const order=[lower,lead];
        const state=saveCastState(request,reply,order);
        const statePath=join(dir,"take.json"),rendered=join(dir,"restored");
        writeFileSync(statePath,state.bytes);
        const reopenState=(pin=state.sha256,bytes=saved,h=hello)=>
          restoreCastState(state.bytes,pin,bytes,h,request.ticket);
        assert.throws(()=>reopenState("0".repeat(64)),/unapproved state/);
        assert.throws(()=>reopenState(state.sha256,score),/wrong saved score/);
        assert.throws(()=>reopenState(state.sha256,saved,legacy),/render profile/);
        assert.throws(()=>reopenState(state.sha256,saved,changed),/changed route/);
        assert.throws(()=>saveCastState(take.request,take.reply,ids,take.held),/pending moves/);
        const corrupt=structuredClone(reply);
        const data=Buffer.from(corrupt.voices[lower].state,"base64");
        data[24]^=1;
        corrupt.voices[lower].state=data.toString("base64");
        assert.throws(()=>reopenState().accept(corrupt),/regenerated audio differs/);
        execFileSync(process.execPath,[path("restore_cast.mjs"),python,output,statePath,state.sha256,rendered,
          ...args.slice(5).filter(arg=>arg!=="--pin-profile")],{windowsHide:true,timeout:140000});
        assert.deepEqual(JSON.parse(readFileSync(join(rendered,"voices.json"))),order);
        for (const [i,id] of order.entries())
          assert.deepEqual(readFileSync(join(rendered,i+".pcm")),whole.get(id));
        console.log("PASS fresh host",route,state.bytes.length,"bytes");
        if (native) {
          // Start one sample into the edited /s/ and cross the vowel attack.
          const part={...request,ticket:2,start:103501,frames:5000};
          worker.stdin.write(JSON.stringify(part)+"\n");
          const region=receiveCast(part,await next(),ids);
          for (const [id,label] of [[lead,"lead"],[lower,"lower"]]) {
            const begin=24+2*(part.start-request.start);
            assert.deepEqual(region.get(id).subarray(24),whole.get(id).subarray(begin,begin+2*part.frames));
            writeFileSync(join(dir,"whole-"+label),whole.get(id));
            writeFileSync(join(dir,"region-"+label),region.get(id));
          }
          execFileSync(resolve(native,"host.exe"),[resolve(native,"voice.clap"),"--seek",dir],
            {windowsHide:true,stdio:"inherit",timeout:30000});
          let ticket=part.ticket;
          for (const [hz,first,count] of [[44100,95092,4594],[48000,103501,5000],[96000,207002,10000]]) {
            const window=sourceWindow(hz,first,count);
            assert.deepEqual(window,{start:103501,frames:hz===48000 ? 5000 : 5001});
            const job={...request,ticket:++ticket,...window};
            worker.stdin.write(JSON.stringify(job)+"\n");
            const reference=receiveCast(job,await next(),ids);
            const parts=[];
            for (const [offset,length] of [[0,257],[257,1],[258,count-258]]) {
              const start=first+offset;
              const req={...request,ticket:++ticket,...sourceWindow(hz,start,length)};
              worker.stdin.write(JSON.stringify(req)+"\n");
              parts.push({first:start,count:length,request:req,reply:await next()});
            }
            const combine=items=>joinTransportCast(items,ids,hz,first,count);
            const packets=combine(parts);
            assert.deepEqual(packets,reference);
            assert.throws(()=>combine(parts.slice(0,2)),/incomplete transport/);
            assert.throws(()=>combine([parts[0],parts[2]]),/discontinuous transport/);
            assert.throws(()=>combine([{...parts[0],count:256},...parts.slice(1)]),/transport/);
            if (hz!==48000) {
              assert.throws(()=>joinCast(parts,ids,window.start,window.frames),/discontinuous window/);
              for (const id of ids) {
                const bad=structuredClone(parts);
                const voice=bad[1].reply.voices[id];
                const bytes=Buffer.from(voice.state,"base64");
                bytes[24]^=1;
                voice.state=bytes.toString("base64");
                assert.throws(()=>combine(bad),/conflicting interpolation sample/);
              }
            } else assert.deepEqual(joinCast(parts,ids,window.start,window.frames),reference);
            writeFileSync(join(dir,"window.txt"),[hz,first,count].join(" "));
            for (const [id,label] of [[lead,"lead"],[lower,"lower"]])
              writeFileSync(join(dir,"region-"+label),packets.get(id));
            execFileSync(resolve(native,"host.exe"),[resolve(native,"voice.clap"),"--seek-rate",dir],
              {windowsHide:true,stdio:"inherit",timeout:30000});
          }
        }
        assert.throws(()=>receiveCast(request,{...take.reply,ticket:1},ids),/wrong score/);
        console.log("reopened",route,receipt.resultSha256);
      } finally {
        worker.stdin.end();
        clearTimeout(stop);
      }
    } finally { rmSync(dir,{recursive:true,force:true}); }
  }
  assert.throws(()=>boundaryRequest(first.request,first.reply,ids),/no boundary/);
  await save(moved,raw,Buffer.from(raw.toString().replace('"duration": 840','"duration": 870')
    .replace('"start": 1800','"start": 1830').replace(/("start": 1830,\s*"duration": )120/,(_,prefix)=>prefix+"90")));
  phones[4].symbol="e";
  const vowel=await send(job(encode()),moved);
  assert.equal(event(vowel,"a.lead.2").requestedIPA,"e");
  // A manually substituted vowel has no matching language-tagged inventory yet.
  assert.equal(event(vowel,"a.lead.2").language,null);
  assert.equal(event(first,"a.lead.2").language,"es");
  assert.deepEqual(vowel.reply.eventPlan.lyricUnits,first.reply.eventPlan.lyricUnits);
  assert.deepEqual(vowel.packets,cold(encode()));
  for (const take of [moved,vowel]) {
    const stem=take.reply.voices[lead];
    assert.notDeepEqual(take.packets.get(lead),take.held.get(lead));
    assert.deepEqual(take.packets.get(lower),first.packets.get(lower));
    assert.equal(take.reply.voices[lower].stateSha256,knownStates(first.packets)[lower]);
    assert.equal(stem.reuse.mode,"partial");
    const h=stem.statePatch.header;
    console.log("verified",stem.reuse.mode,h.startFrame,h.endFrame);
  }
  direct.lyrics.units[2].phonetics.push({alphabet:"ipa",language:"es",symbols:["s","e"]});
  if (audition) auditionEdits(native,audition,[first,moved,vowel]);
  const tagged=await send(job(encode()),vowel);
  assert.equal(event(tagged,"a.lead.2").language,"es");
  assert.deepEqual(tagged.packets,vowel.packets);
  const slice=await send(job(raw,{format,moves:[move]},103501,5000));
  assert.equal(event(slice,"s.lead.2").frameCount,4499);
  assert.equal(event(slice,"a.lead.2").offsetFrames,4499);
  for (const id of ids) assert.deepEqual(slice.packets.get(id).subarray(24),
    moved.packets.get(id).subarray(24+2*(103501-21000),24+2*(108501-21000)));
  const pitch=await send(job(raw,{format},25000,1200));
  const seg=event(pitch,"a.lead").scorePitchSegments[0];
  assert.equal(seg.startFrame,25000);
  assert.equal(seg.endFrame,26200);
  assert.ok(seg.firstCents<seg.lastCents);
  for (const mutate of [r=>r.eventPlan.moves[0].actualFrame++,
      r=>r.voices[lead].events[0].offsetFrames++,r=>r.eventPlan.lyricUnits[0].text="wrong",
      r=>r.voices[lead].events[0].eventId="a.lower",
      r=>r.voices[lead].events[0].requestedIPA="a",
      r=>r.voices[lead].events[0].noteMidi++,
      r=>delete r.eventPlan,r=>r.voices[lead].events[0].scorePitchSegments.push({})]) {
    const copy=structuredClone(moved.reply);
    mutate(copy);
    assert.throws(()=>receiveCast(moved.request,copy,ids,undefined,moved.held),/event plan/);
  }
  for (const fields of [{fromFrame:101950},{toFrame:103501},{voiceId:lower}])
    await send(job(raw,{format,moves:[{...move,...fields}]}),null,true);
  phones[4].symbol="ɬ";
  const unsupported=await send(job(encode()),null,true);
  assert.ok(unsupported.diagnostics.some(x=>x.voiceId===lead && x.eventId==="a.lead.2"));
  assert.deepEqual((await send(job())).packets,first.packets);
  const xs=JSON.parse(raw);
  Object.assign(xs.tracks[0].clips[0].vocalPerformances[0].phonemeEvents[1],
                {alphabet:"xsampa",symbol:"M"});
  const converted=await send(job(Buffer.from(JSON.stringify(xs))));
  assert.equal(event(converted,"a.lead").symbol,"M");
  assert.equal(event(converted,"a.lead").alphabet,"xsampa");
  assert.equal(event(converted,"a.lead").requestedIPA,"ɯ");
  assert.deepEqual(converted.packets,first.packets);
  // Edit a phone in its original notation. Preserve whitespace, escapes and a
  // nested opaque number whose spelling would be lost on a JSON round trip.
  xs.tracks[0].clips[0].vocalPerformances[0].phonemeEvents[3].alphabet="xsampa";
  const spelling=()=>Buffer.from(" "+JSON.stringify(xs).replace('"title":"Five',
    '"extra":0.1234567890123456789, "title":"\\u0046ive'));
  const before=spelling();
  const bankJob=job(before,{format,moves:[move]});
  bankJob.cast.voices[lower]={route:"alto",binding:routes.alto};
  const xsMoved=await send(bankJob);
  assert.deepEqual(xsMoved.packets.get(lead),moved.packets.get(lead));
  assert.notDeepEqual(xsMoved.packets.get(lower),moved.packets.get(lower));
  const row=xs.tracks[0].clips[0].vocalPerformances[0].phonemeEvents;
  row[2].duration+=30; row[3].start+=30; row[3].duration-=30;
  await save(xsMoved,before,spelling());
  console.log("PASS save, reopen, move, IPA, cold parity, lower unchanged, pickup, pitch, slice, X-SAMPA M/s, refusals, undo");
} finally {
  child.stdin.end();
  clearTimeout(timeout);
}
