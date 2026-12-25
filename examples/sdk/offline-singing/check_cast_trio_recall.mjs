// Three independent voices. Only the two file registrations may go offline.
import assert from "node:assert/strict";
import {renderReclock,renderReclockParts,renderPublishedWindows,receivePublishedWindows,writePublishedWindows} from "./clap/render_reclock.mjs";
import {createTransitionRecallController,prepareTransitionRecall,editMixParts,editFadeParts,editGainParts,editSingerParts,renderTransition} from "./clap/render_transition.mjs";
import {createRecoveryRunner,openRecoveryWorker,openPairedWorker,openWindowWorker,renderWindowGroup} from "./clap/paired_worker.mjs";
import {bindIncomingReports,bindTransitionReports} from "./clap/playback_reports.mjs";
import {createHash} from "node:crypto";
import {execFileSync,spawn} from "node:child_process";
import {once} from "node:events";
import {existsSync,mkdtempSync,readFileSync,renameSync,rmSync,writeFileSync} from "node:fs";
import {tmpdir} from "node:os";
import {join} from "node:path";
import {createInterface} from "node:readline";
import {fileURLToPath} from "node:url";
import {joinTransportReceipts,prepareReviewedCast,saveReviewedCastState,receiveCast} from "./cast_receiver.mjs";
import {createCastRecovery,openStoredCast,createWindowDestination} from "./play_stored_cast.mjs";

const sharedTiming=process.argv[3]==="--shared-timing-recast-only";
const sharedRecast=sharedTiming || process.argv[3]==="--shared-recast-only";
const sharedRecovery=sharedRecast || process.argv[3]==="--shared-recovery-only";
const interruptRecovery=process.argv[3]==="--interrupt-recovery-only";
const sparseTakes=process.argv[3]==="--sparse-takes-only";
const swapDestination=sparseTakes || process.argv[3]==="--destination-only";
const reconnectBanks=process.argv[3]==="--reconnect-banks-only";
const nativeReclock=process.argv[3]==="--native-reclock-only";
const sourceSwap=process.argv[3]==="--source-swap-only";
const independentBanks=nativeReclock || sourceSwap || process.argv[3]==="--independent-banks-only";
const python=process.argv[2],native=sharedRecovery || independentBanks || reconnectBanks || swapDestination || interruptRecovery ? undefined : process.argv[3];
const file=name=>fileURLToPath(new URL(name,import.meta.url));
const hash=data=>createHash("sha256").update(data).digest("hex");
const lower="voice.lower",middle="voice.middle",lead="voice.lead";
const ids=[middle,lead,lower];
const score=JSON.parse(readFileSync(file("mixed.ostf")));
score.song.title="Five languages, three voices";
const copy=row=>JSON.parse(JSON.stringify(row).replaceAll("lower","middle"));
const track=copy(score.tracks.find(t=>t.id==="lower"));
for (const note of track.clips[0].notes) note.pitch+=4;
score.tracks.push(track);
score.lyrics.voices.push(copy(score.lyrics.voices.find(v=>v.id===lower)));
score.lyrics.alignments.push(...score.lyrics.alignments.filter(a=>a.voiceId===lower).map(copy));
const stalled=process.argv[4]==="--worker-timeout-only";
const cancelPair=process.argv[4]==="--worker-cancel-only";
const terminated=cancelPair || stalled || process.argv[4]==="--worker-exit-only";
const retry=terminated || process.argv[4]==="--combined-retry-only";
const partialSinger=process.argv[4]==="--singer-pairs-only";
const recoverSinger=process.argv[4]==="--singer-recovery-only";
const replaceStartup=process.argv[4]==="--replace-startup-only";
const historyRecovery=process.argv[4]==="--history-recovery-only";
const competingLoss=process.argv[4]==="--competing-loss-only";
const historyLoss=competingLoss || process.argv[4]==="--history-loss-only";
const historyMissing=historyLoss || process.argv[4]==="--history-missing-only";
const sameRevision=process.argv[4]==="--same-revision-only";
const historyOverlap=sameRevision || process.argv[4]==="--history-overlap-only";
const closeBanks=process.argv[4]==="--close-banks-only";
const competingBanks=closeBanks || process.argv[4]==="--competing-banks-only";
const refreshBanks=process.argv[4]==="--refresh-banks-only";
const stagedBanks=competingBanks || refreshBanks || process.argv[4]==="--staged-banks-only";
const singerEdits=stagedBanks || historyOverlap || historyMissing || historyRecovery || replaceStartup || recoverSinger || partialSinger || process.argv[4]==="--singer-edits-only";
const singerOnly=singerEdits || process.argv[4]==="--latest-singer-only";
const latestOnly=process.argv[4]==="--latest-only";
const combined=latestOnly || retry || process.argv[4]==="--combined-only";
const batch=singerOnly || combined || process.argv[4]==="--boundaries-only";
if (batch) {
  const phones=track.clips[0].vocalPerformances[0].phonemeEvents;
  const vowel=phones[0];
  phones.splice(0,1,{...vowel,duration:420},
    {...vowel,id:"s.middle.inner",symbol:"s",start:420,duration:120},
    {...vowel,id:"a.middle.tail",start:540,duration:420});
}
const raw=Buffer.from(JSON.stringify(score)),sourceSha256=hash(raw);
// One private worker per launch. The host cleans up a failed greeting and
// transfers ownership only after it has read a valid JSON line.
async function launchBankWorker(args) {
  const child=spawn(python,args,{windowsHide:true,stdio:["pipe","pipe","pipe"]});
  const done=once(child,"close"),timer=setTimeout(()=>child.kill(),90000);
  const lines=createInterface({input:child.stdout})[Symbol.asyncIterator]();
  let errors="";
  child.stderr.on("data",chunk=>{ errors=(errors+chunk).slice(-4096); });
  async function readReply() {
    const row=await lines.next();
    if (row.done) {
      await done;
      throw Error(errors || "worker closed before reply");
    }
    return JSON.parse(row.value);
  }
  async function close() {
    child.stdin.end();
    try { assert.equal((await done)[0],0); }
    finally { clearTimeout(timer); }
  }
  try {
    const hello=await readReply();
    return {hello,close,async exchange(requests) {
      child.stdin.write(requests.map(q=>JSON.stringify(q)+"\n").join(""));
      return [await readReply(),await readReply()];
    }};
  } catch (error) {
    if (child.exitCode===null) child.kill();
    clearTimeout(timer);
    await done;
    throw error;
  }
}

// Verify an independently pinned transfer, including one-frame edge cuts.
async function checkJoinedBus(where,bound,request,start,count,at,end,expected) {
  const root=mkdtempSync(join(where,"parts-"));
  const full={...request,first:start,frames:count};
  const render=job=>renderTransition(native,bound.beforeDir,bound.afterDir,job);
  const whole=render(full);
  assert.deepEqual(whole.pcm,expected);
  const offsets=[0,at,at+1,Math.floor((at+end)/2),end,end+1,count];
  const splitDir=join(root,"split"),requestFile=join(root,"full.json");
  writeFileSync(requestFile,JSON.stringify(full));
  const send=(dir,cuts)=>execFileSync(process.execPath,[file("clap/render_transition.mjs"),"--split",
    native,bound.beforeDir,bound.afterDir,requestFile,dir,...cuts.map(String)],
    {encoding:"utf8",windowsHide:true,stdio:"pipe",timeout:60000});
  const pinned=JSON.parse(send(splitDir,offsets.slice(1,-1).map(t=>start+t)));
  assert.equal(pinned.length,6);
  const parts=pinned.map((pin,i)=>{
    const raw=readFileSync(join(splitDir,i+".json"));
    assert.equal(hash(raw),pin);
    const receipt=JSON.parse(raw);
    assert.equal(receipt.first,start+offsets[i]);
    assert.equal(receipt.frames,offsets[i+1]-offsets[i]);
    return {receipt,pcm:readFileSync(join(splitDir,i+".f32le"))};
  });
  const state=side=>join(side,"state.json");
  const run=(name,rows,job=full,reason=null,alterPins=pins=>pins,
             directory=root,approved=null,reference=whole,beforeDir=bound.beforeDir,afterDir=bound.afterDir)=>{
    const pins=approved??rows.map(({pcm,receipt},i)=>{
      const raw=JSON.stringify(receipt)+"\n";
      writeFileSync(join(root,i+".json"),raw);
      writeFileSync(join(root,i+".f32le"),pcm);
      return hash(raw);
    });
    const spec=join(root,"request.json"),list=join(root,"pins.json"),out=join(root,name+".wav");
    writeFileSync(spec,JSON.stringify(job));
    writeFileSync(list,JSON.stringify(alterPins(pins)));
    const invoke=()=>execFileSync(python,["-I","-B","-X","utf8",file("clap/receive_transition.py"),
      "--join",state(beforeDir),state(afterDir),spec,directory,list,out],
      {encoding:"utf8",windowsHide:true,stdio:"pipe",timeout:30000});
    if (reason) {
      assert.throws(invoke,e=>e.status===1 && reason.test(e.stderr));
      assert.ok(!existsSync(out));
      return;
    }
    const result=JSON.parse(invoke()),wav=readFileSync(out);
    assert.deepEqual(result,{rateHz:job.rateHz,voiceId:middle,first:start,frames:count,
      pcmSha256:reference.receipt.pcmSha256,partCount:6});
    assert.equal(wav.readUInt32LE(24),job.rateHz);
    assert.equal(wav.readUInt32LE(46),count);
    assert.equal(wav.readUInt32LE(54),4*count);
    assert.deepEqual(wav.subarray(58),reference.pcm);
  };
  run("complete",null,full,null,p=>p,splitDir,pinned);
  const edited=structuredClone(full);
  edited.gains[lead][1][1]=0.5; // affects (0,511), including slices with no point inside
  const clean=render(edited);
  assert.notDeepEqual(clean.pcm,whole.pcm);
  const editedPath=join(root,"edit.json"),oldPins=join(root,"original-pins.json");
  const editDirectory=join(root,"edited");
  writeFileSync(editedPath,JSON.stringify(edited));
  writeFileSync(oldPins,JSON.stringify(pinned));
  const editPins=JSON.parse(execFileSync(process.execPath,[file("clap/render_transition.mjs"),
    "--edit-gains",native,bound.beforeDir,bound.afterDir,requestFile,editedPath,splitDir,oldPins,editDirectory],
    {encoding:"utf8",windowsHide:true,stdio:"pipe",timeout:60000}));
  const decisions=JSON.parse(readFileSync(join(editDirectory,"reuse.json")));
  const expectedModes=offsets.slice(0,-1).map(t=>t<511?"render":"reuse");
  assert.deepEqual(decisions.map(d=>d.mode),expectedModes);
  for (const [i,d] of decisions.entries()) {
    assert.equal(d.first,start+offsets[i]);
    assert.equal(d.frames,offsets[i+1]-offsets[i]);
    if (d.mode==="reuse") {
      assert.deepEqual(readFileSync(join(editDirectory,i+".f32le")),parts[i].pcm);
      assert.notEqual(editPins[i],pinned[i]);
    }
  }
  run("edited",null,edited,null,p=>p,editDirectory,editPins,clean);
  if (full.voiceOrder[0]===lead) {
    const before=bound.alternateDir,after=bound.afterDir;
    const replaced={...edited,beforeSha256:bound.alternate.sha256};
    const final={...replaced,length48:193};
    const stage=join(root,"stage"),chain=join(root,"chain"),batch=join(root,"batch");
    const stagePins=editSingerParts(native,bound.beforeDir,after,before,after,edited,replaced,
      editDirectory,editPins,stage);
    const chainPins=editFadeParts(native,before,after,replaced,final,stage,stagePins,chain);
    const finalPath=join(root,"final.json");
    writeFileSync(finalPath,JSON.stringify(final));
    const batchPins=JSON.parse(execFileSync(process.execPath,[file("clap/render_transition.mjs"),
      "--edit-mix",native,bound.beforeDir,after,before,after,requestFile,finalPath,splitDir,oldPins,batch],
      {encoding:"utf8",windowsHide:true,stdio:"pipe",timeout:60000}));
    assert.deepEqual(batchPins,chainPins);
    const reused=dir=>JSON.parse(readFileSync(join(dir,"reuse.json")))
      .flatMap(({mode},i)=>mode==="reuse"?[i]:[]);
    assert.deepEqual(reused(stage),[4,5]);
    assert.deepEqual(reused(chain),[0,1,4,5]);
    assert.deepEqual(reused(batch),[4,5]);
    const fresh=renderTransition(native,before,after,final);
    run("chain",null,final,null,p=>p,chain,chainPins,fresh,before,after);
    run("batch",null,final,null,p=>p,batch,batchPins,fresh,before,after);
    // Restore only from archived bus parts and state metadata. No voice packets
    // or native host are passed into the independent receiver.
    const historyDir=join(root,"history");
    const archive=mkdtempSync(historyDir);
    const save=(name,bytes)=>{
      const path=join(archive,name);
      writeFileSync(path,bytes);
      return path;
    };
    const firstState=save("a.json",readFileSync(state(bound.beforeDir)));
    const lastState=save("c.json",readFileSync(state(before)));
    const secondState=save("b.json",readFileSync(state(after)));
    const revisions=[full,edited,final].map((job,i)=>({
      requestSha256:hash(JSON.stringify(job)),pins:[pinned,editPins,batchPins][i],
      pcmSha256:[whole,clean,fresh][i].receipt.pcmSha256
    }));
    const history={format:"offline-mix-history/1",sourceSha256,revisions};
    const manifest=save("history.json",JSON.stringify(history));
    const pin=hash(readFileSync(manifest));
    const requests=[requestFile,editedPath,finalPath],dirs=[splitDir,editDirectory,batch];
    const restore=(name,action,index,target,reason=null,options={})=>{
      const out=join(archive,name+".wav");
      const invoke=()=>execFileSync(python,["-I","-B","-X","utf8",file("clap/receive_transition.py"),
        action,options.path??manifest,options.pin??pin,String(index),
        options.current??revisions[index].requestSha256,target===2?lastState:firstState,secondState,
        options.request??requests[target],options.parts??dirs[target],out],
        {encoding:"utf8",windowsHide:true,stdio:"pipe",timeout:30000});
      if (reason) {
        assert.throws(invoke,e=>e.status===1 && reason.test(e.stderr));
        assert.ok(!existsSync(out));
        return;
      }
      const result=JSON.parse(invoke());
      const revision=options.revision??revisions[target];
      assert.deepEqual(result,{index:target,requestSha256:revision.requestSha256,historySha256:options.pin??pin,
        first:start,frames:count,voiceId:middle,rateHz:full.rateHz,partCount:6,pcmSha256:revision.pcmSha256});
      if (options.pcm) assert.deepEqual(readFileSync(out).subarray(58),options.pcm);
      else assert.deepEqual(readFileSync(out),readFileSync(join(root,["complete","edited","batch"][target]+".wav")));
      return result.index;
    };
    let cursor=2;
    for (const target of [1,0,1,2]) {
      const action=target<cursor?"--undo":"--redo";
      cursor=restore(action+target,action,cursor,target);
    }
    if (full.rateHz===48000 && full.voiceOrder.length===2) {
      restore("bottom","--undo",0,0,/history boundary/);
      restore("top","--redo",2,2,/history boundary/);
      restore("stale","--undo",2,1,/stale cursor/,{current:revisions[0].requestSha256});
      restore("foreign","--undo",2,1,/digest mismatch/,{pin:hash(readFileSync(oldPins))});
      restore("wrong-job","--undo",2,1,/digest mismatch/,{request:requestFile});
      restore("wrong-parts","--undo",2,1,/digest mismatch/,{parts:splitDir});
      for (const kind of ["score","audio"]) {
        const invalid=structuredClone(history);
        if (kind==="score") invalid.sourceSha256="0".repeat(64);
        else invalid.revisions[1].pcmSha256=revisions[0].pcmSha256;
        const path=save(kind+".json",JSON.stringify(invalid));
        restore(kind,"--undo",2,1,kind==="score"?/history score/:/history audio/,{path,pin:hash(readFileSync(path))});
      }
    }
    // Return to the gain edit and choose a different fade for the new singer.
    cursor=restore("fork-base","--undo",cursor,1);
    const newJob=save("replacement.json",JSON.stringify(replaced));
    const newPins=save("replacement-pins.json",JSON.stringify(stagePins));
    const newSha=hash(readFileSync(newJob)),listSha=hash(readFileSync(newPins));
    const fork=join(archive,"fork.json");
    const branch=(dest,opts={})=>execFileSync(python,["-I","-B","-X","utf8",file("clap/receive_transition.py"),
      "--branch",manifest,pin,String(cursor),opts.current??revisions[cursor].requestSha256,
      lastState,secondState,newJob,opts.job??newSha,opts.parts??stage,newPins,opts.list??listSha,dest],
      {encoding:"utf8",windowsHide:true,stdio:"pipe",timeout:30000});
    const head=JSON.parse(branch(fork)),forkPin=hash(readFileSync(fork));
    const cold=renderTransition(native,before,after,replaced);
    assert.notDeepEqual(cold.pcm,fresh.pcm);
    const selected={requestSha256:newSha,pins:stagePins,pcmSha256:cold.receipt.pcmSha256};
    assert.deepEqual(head,{index:2,requestSha256:newSha,historySha256:forkPin,
      pcmSha256:selected.pcmSha256,discarded:1});
    assert.deepEqual(JSON.parse(readFileSync(fork)),{...history,revisions:[...revisions.slice(0,2),selected]});
    const active={path:fork,pin:forkPin};
    cursor=restore("fork-undo","--undo",head.index,1,null,{...active,current:newSha});
    restore("retired","--redo",cursor,2,/digest mismatch/,active);
    restore("retired-history","--redo",cursor,2,/digest mismatch/,{pin:forkPin});
    restore("fork-redo","--redo",cursor,2,null,{...active,request:newJob,parts:stage,
      revision:selected,pcm:cold.pcm});
    const reopenPath=join(archive,"reopened.wav");
    const placement=JSON.parse(execFileSync(python,["-I","-B","-X","utf8",file("clap/receive_transition.py"),
      "--reopen",fork,forkPin,"2",newSha,lastState,secondState,newJob,stage,reopenPath],
      {encoding:"utf8",windowsHide:true,stdio:"pipe",timeout:30000}));
    assert.deepEqual(readFileSync(reopenPath).subarray(58),cold.pcm);
    const prepareLocal=(hello,receipt=placement)=>prepareTransitionRecall(readFileSync(newJob),receipt,
      readFileSync(lastState),readFileSync(secondState),raw,hello,21);
    const missing=structuredClone(bound.hello);
    delete missing.routes.alto;
    const offline=prepareLocal(missing);
    assert.equal(offline.mode,"stored");
    assert.equal(offline.requests,undefined);
    assert.equal(offline.diagnostics.after.voices.find(v=>v.voiceId===middle).status,"unregistered");
    const changedModel=structuredClone(bound.hello);
    changedModel.routes.extended.model={...changedModel.routes.extended.model,version:"unmatched"};
    assert.equal(prepareLocal(changedModel).mode,"stored");
    const controller=createTransitionRecallController(readFileSync(newJob),placement,
      readFileSync(lastState),readFileSync(secondState),raw);
    const pending=controller.connect(bound.hello,1);
    const bank=bound.banks.get(lower),saved=bank+".saved";
    const wrong=bound.banks.get(middle);
    controller.disconnect();
    renameSync(bank,saved);
    try {
      const [absent]=bound.exchange();
      const unavailable=controller.connect(absent,3);
      assert.equal(unavailable.mode,"stored");
      assert.equal(unavailable.requests,undefined);
      assert.deepEqual(unavailable.diagnostics.after.voices.filter(v=>v.status==="missing-bank")
        .map(v=>v.voiceId).sort(),[lower,middle]);
      assert.throws(()=>pending.accept(native,[]),/stale recall/);
      assert.deepEqual(readFileSync(reopenPath).subarray(58),cold.pcm);
      renameSync(wrong,bank);
      try {
        assert.throws(()=>bound.exchange(),e=>e.status===1 && /voicebank digest mismatch/.test(e.stderr));
        assert.equal(controller.mode,"stored");
        assert.deepEqual(readFileSync(reopenPath).subarray(58),cold.pcm);
      } finally { renameSync(bank,wrong); }
    } finally { renameSync(saved,bank); }
    const [reconnected]=bound.exchange();
    assert.throws(()=>controller.connect(reconnected,3),/fresh recall tickets/);
    const recall=controller.connect(reconnected,21);
    assert.equal(recall.mode,"pending");
    const [, ...replies]=bound.exchange(recall.requests);
    const session=recall.accept(native,replies);
    assert.equal(session.mode,"editable");
    assert.deepEqual(session.pcm,cold.pcm);
    assert.deepEqual(session.render({length48:final.length48}).pcm,fresh.pcm);
    assert.equal(controller.mode,"editable");
    assert.throws(()=>recall.accept(native,replies),/stale recall/);
    controller.disconnect();
    assert.throws(()=>session.render({}),/stale edit session/);
    assert.equal(controller.mode,"stored");
    assert.throws(()=>prepareLocal(bound.hello).accept(native,replies.slice().reverse()));
    assert.throws(()=>prepareLocal(bound.hello,{...placement,pcmSha256:fresh.receipt.pcmSha256})
      .accept(native,replies),/reopened mix differs/);
    assert.deepEqual(readFileSync(reopenPath).subarray(58),cold.pcm);
    if (full.rateHz===48000) {
      const slot=full.voiceOrder.length-2;
      const worker=spawn(python,["-I","-B","-X","utf8",file("check_cast_interruption.py"),
        String(31+slot),...bound.registration],{windowsHide:true,stdio:["pipe","pipe","inherit"]});
      const done=once(worker,"close"),timer=setTimeout(()=>worker.kill(),180000);
      const lines=createInterface({input:worker.stdout})[Symbol.asyncIterator]();
      const read=async()=>JSON.parse((await lines.next()).value);
      const exchange=async attempt=>{
        worker.stdin.write(attempt.requests.map(q=>JSON.stringify(q)+"\n").join(""));
        return [await read(),await read()];
      };
      try {
        const hello=await read(),attempt=controller.connect(hello,31);
        const partial=await exchange(attempt);
        assert.ok(partial[1-slot].voices);
        assert.ok(partial[slot].error);
        const fallback=attempt.acceptOrKeep(join(root,"no-host"),partial);
        assert.equal(fallback.mode,"stored");
        assert.equal(fallback.side,slot?"after":"before");
        assert.deepEqual(fallback.voiceIds.sort(),slot?[lower,middle]:[lower]);
        assert.equal(controller.mode,"stored");
        assert.deepEqual(readFileSync(reopenPath).subarray(58),cold.pcm);
        for (const ticket of [33,35]) {
          const checkSwap=controller.connect(hello,ticket);
          const responses=await exchange(checkSwap);
          const bad=ticket===35?1:slot;
          if (ticket===35) assert.equal(responses[0].diagnostics[0].code,"missing-bank");
          else assert.ok(responses[1-bad].voices);
          assert.equal(responses[bad].voices,undefined);
          assert.match(responses[bad].error,/voicebank digest mismatch/);
          const affected=bad?[lower,middle]:[lower];
          assert.deepEqual(responses[bad].diagnostics.map(d=>d.voiceId).sort(),affected);
          assert.ok(responses[bad].diagnostics.every(d=>d.code==="bank-digest-mismatch"));
          assert.throws(()=>checkSwap.acceptOrKeep(join(root,"no-host"),responses),error=>{
            assert.equal(error.missingBank,undefined);
            assert.equal(error.bankMismatch.side,bad?"after":"before");
            assert.deepEqual(error.bankMismatch.voiceIds.sort(),affected);
            return true;
          });
          assert.equal(controller.mode,"stored");
          assert.deepEqual(readFileSync(reopenPath).subarray(58),cold.pcm);
        }
        const retry=controller.connect(hello,37);
        assert.throws(()=>attempt.acceptOrKeep(native,partial),/stale recall/);
        assert.equal(controller.mode,"pending");
        const recovered=retry.acceptOrKeep(native,await exchange(retry));
        assert.equal(recovered.mode,"editable");
        assert.deepEqual(recovered.pcm,cold.pcm);
        assert.deepEqual(recovered.render({length48:final.length48}).pcm,fresh.pcm);
        // Reopen the original mid → alto pair. The lower harmony uses alto
        // on both sides, even when only lead and middle are being monitored.
        const originalWav=join(archive,"original.wav");
        const originalPlacement=JSON.parse(execFileSync(python,["-I","-B","-X","utf8",
          file("clap/receive_transition.py"),"--reopen",manifest,pin,"0",revisions[0].requestSha256,
          firstState,secondState,requestFile,splitDir,originalWav],
          {encoding:"utf8",windowsHide:true,stdio:"pipe",timeout:30000}));
        const pair=createTransitionRecallController(readFileSync(requestFile),originalPlacement,
          readFileSync(firstState),readFileSync(secondState),raw);
        const expectedBanks=[
          {voicebank:hello.routes.mid.voicebank,uses:[{side:"before",voiceId:middle,route:"mid"}]},
          {voicebank:hello.routes.alto.voicebank,uses:[
            {side:"before",voiceId:lower,route:"alto"},{side:"after",voiceId:lower,route:"alto"},
            {side:"after",voiceId:middle,route:"alto"}]}
        ];
        const moved=join(archive,"移動先 alto.json"),movedMid=join(archive,"移動先 mid.json");
        renameSync(bank,moved);
        try {
          renameSync(wrong,movedMid);
          try {
            const startup=pair.connect(bound.exchange()[0],1);
            assert.equal(startup.mode,"stored");
            assert.deepEqual(startup.missingBanks,expectedBanks);
            const oldArgs=bound.registration.slice();
            const altoPin=hello.routes.alto.voicebank.sha256,midPin=hello.routes.mid.voicebank.sha256;
            const choose=(paths,args=bound.registration)=>pair.remapBanks(args,new Map(paths));
            assert.throws(()=>choose([[altoPin,moved],[midPin,moved]]),/relocated bank digest mismatch/);
            assert.throws(()=>choose([[altoPin,"relative.json"]]),/absolute host bank path/);
            assert.throws(()=>choose([["0".repeat(64),moved]]),/unknown bank selection/);
            const stale=oldArgs.slice();
            stale[3]=midPin;
            assert.throws(()=>choose([[altoPin,moved]],stale),/registration differs/);
            assert.deepEqual(bound.registration,oldArgs);
            const firstArgs=choose([[altoPin,moved]]);
            const one=pair.connect(bound.exchange([],firstArgs)[0],3);
            assert.equal(one.mode,"stored");
            assert.deepEqual(one.missingBanks,expectedBanks.slice(0,1));
            const bothArgs=choose([[midPin,movedMid]],firstArgs);
            const locations=new Map([[altoPin,moved],[midPin,movedMid]]);
            const restart=(ticket,launch)=>pair.reconnectBanks(oldArgs,locations,ticket,native,launch);
            const parked=moved+".held";
            // The selection has already passed its host digest check when the
            // launcher runs. Change the files before starting the real worker.
            await assert.rejects(restart(5,async args=>{
              renameSync(moved,parked);
              try {
                renameSync(movedMid,moved);
                try { return await bound.launch(args); }
                finally { renameSync(moved,movedMid); }
              } finally { renameSync(parked,moved); }
            }),/voicebank digest mismatch/);
            assert.equal(pair.mode,"stored");
            const lost=await restart(7,async args=>{
              renameSync(moved,parked);
              try { return await bound.launch(args); }
              finally { renameSync(parked,moved); }
            });
            assert.equal(lost.mode,"stored");
            assert.deepEqual(lost.missingBanks,[expectedBanks[1]]);
            assert.deepEqual(readFileSync(originalWav).subarray(58),whole.pcm);
            let release,closed=0,submitted=0;
            const delay=new Promise(resolve=>{release=resolve;});
            const late=restart(9,async args=>{
              await delay;
              const worker=await bound.launch(args);
              return {hello:worker.hello,async close(){ await worker.close(); closed++; },
                exchange(){ submitted++; throw Error("stale submission"); }};
            });
            const remixed=await restart(11,args=>{
              assert.deepEqual(args,bothArgs);
              return bound.launch(args);
            });
            release();
            await assert.rejects(late,/stale bank launch/);
            assert.equal(closed,1);
            assert.equal(submitted,0);
            assert.equal(pair.mode,"editable");
            await assert.rejects(restart(9,bound.launch),/fresh recall tickets/);
            assert.equal(pair.mode,"editable");
            assert.deepEqual(remixed.pcm,whole.pcm);
            assert.deepEqual(remixed.render({gains:edited.gains}).pcm,clean.pcm);
            const selectNew=(pcm=cold.pcm)=>pair.selectRevision(readFileSync(newJob),placement,
              readFileSync(lastState),readFileSync(secondState),pcm);
            const selectOriginal=()=>pair.selectRevision(readFileSync(requestFile),originalPlacement,
              readFileSync(firstState),readFileSync(secondState),whole.pcm);
            assert.throws(()=>selectNew(whole.pcm),/wrong revision PCM/);
            assert.equal(pair.mode,"editable");
            assert.throws(()=>pair.selectRevision(readFileSync(requestFile),placement,
              readFileSync(lastState),readFileSync(secondState),cold.pcm),/wrong reopened request/);
            assert.deepEqual(remixed.render({}).pcm,whole.pcm);
            // Change the singer after dispatch and while closing the old worker.
            // The original worker finishes normally but its audio must never win.
            for (const [ticket,phase] of [[13,"exchange"],[17,"close"]]) {
              let entered,resume,closes=0;
              const reached=new Promise(resolve=>{entered=resolve;});
              const gate=new Promise(resolve=>{resume=resolve;});
              const old=restart(ticket,async args=>{
                const child=await bound.launch(args);
                return {hello:child.hello,async exchange(requests) {
                  const replies=child.exchange(requests);
                  if (phase==="exchange") entered();
                  const result=await replies;
                  if (phase==="exchange") await gate;
                  return result;
                },async close() {
                  closes++;
                  const done=child.close();
                  if (phase==="close") entered();
                  await done;
                  if (phase==="close") await gate;
                }};
              });
              await Promise.race([reached,old]);
              assert.equal(pair.mode,"pending");
              selectNew(readFileSync(reopenPath).subarray(58));
              assert.equal(pair.mode,"stored");
              assert.throws(()=>remixed.render({}),/stale edit session/);
              const latest=await pair.reconnectBanks(bothArgs,new Map([[altoPin,moved]]),
                ticket+2,native,bound.launch);
              resume();
              await assert.rejects(old,e=>e.code==="OSTF_STALE_RECALL");
              assert.equal(closes,1);
              assert.equal(pair.mode,"editable");
              assert.deepEqual(latest.pcm,cold.pcm);
              assert.deepEqual(latest.render({length48:final.length48}).pcm,fresh.pcm);
              selectOriginal();
              assert.throws(()=>latest.render({}),/stale edit session/);
            }
            assert.deepEqual(bound.registration,oldArgs);
            assert.equal(hash(readFileSync(requestFile)),revisions[0].requestSha256);
            assert.equal(hash(readFileSync(firstState)),full.beforeSha256);
            assert.equal(hash(readFileSync(secondState)),full.afterSha256);
            assert.equal(hash(raw),sourceSha256);
            assert.deepEqual(readFileSync(originalWav).subarray(58),whole.pcm);
          } finally { renameSync(movedMid,wrong); }
        } finally { renameSync(moved,bank); }
        for (const number of [39,41]) {
          const probe=pair.connect(hello,number);
          const results=await exchange(probe);
          const unavailable=probe.acceptOrKeep(join(root,"no-host"),results);
          assert.equal(unavailable.mode,"stored");
          assert.equal(unavailable.side,"before");
          assert.deepEqual(unavailable.missingBanks,number===39?expectedBanks:expectedBanks.slice(0,1));
          assert.deepEqual(readFileSync(originalWav).subarray(58),whole.pcm);
        }
        const ready=pair.connect(hello,43);
        const live=ready.acceptOrKeep(native,await exchange(ready));
        assert.equal(live.mode,"editable");
        assert.deepEqual(live.pcm,whole.pcm);
        assert.deepEqual(live.render({gains:edited.gains}).pcm,clean.pcm);
        worker.stdin.end();
        assert.equal((await done)[0],0);
      } finally {
        clearTimeout(timer);
        if (worker.exitCode===null) worker.kill();
        await done;
      }
    }
    assert.equal(hash(readFileSync(manifest)),pin);
    if (full.rateHz===48000 && full.voiceOrder.length===2) {
      const invalid=join(archive,"invalid.json");
      for (const opts of [{current:newSha},{job:pin},{list:pin},{parts:batch}]) {
        assert.throws(()=>branch(invalid,opts),e=>e.status===1 && /stale cursor|digest mismatch/.test(e.stderr));
        assert.ok(!existsSync(invalid));
      }
      assert.throws(()=>branch(fork),e=>e.status===1 && /File exists/.test(e.stderr));
      assert.equal(hash(readFileSync(fork)),forkPin);
    }
    // The final part has identical audio but its receipt must bind the new fade.
    assert.deepEqual(readFileSync(join(stage,"5.f32le")),readFileSync(join(chain,"5.f32le")));
    assert.notEqual(stagePins[5],chainPins[5]);
    run("expired",null,final,/digest mismatch/,p=>[...p.slice(0,5),stagePins[5]],chain,chainPins,fresh,before,after);
    const bad=join(root,"stale-stage");
    assert.throws(()=>editFadeParts(native,before,after,replaced,final,stage,
      [...stagePins.slice(0,5),editPins[5]],bad),/unapproved receipt/);
    assert.ok(!existsSync(bad));
    assert.throws(()=>editMixParts(native,bound.beforeDir,after,before,after,full,
      {...final,block:17},splitDir,pinned,bad),/routing or transport/);
    assert.ok(!existsSync(bad));
    for (const [name,delta,lengthDelta] of [["earlier",-1,0],["later",1,0],["shorter",0,-64]]) {
      const job={...full,start48:full.start48+delta,length48:full.length48+lengthDelta};
      const reference=render(job);
      assert.notDeepEqual(reference.pcm,whole.pcm);
      const dir=join(root,name),path=join(root,name+".json");
      writeFileSync(path,JSON.stringify(job));
      const updated=JSON.parse(execFileSync(process.execPath,[file("clap/render_transition.mjs"),
        "--edit-fade",native,bound.beforeDir,bound.afterDir,requestFile,path,splitDir,oldPins,dir],
        {encoding:"utf8",windowsHide:true,stdio:"pipe",timeout:60000}));
      const modes=JSON.parse(readFileSync(join(dir,"reuse.json"))).map(row=>row.mode);
      // One 48 kHz frame spans two host samples at 96 kHz.
      const twice=full.rateHz===96000;
      // At 44.1 kHz floor(36001 * 147/160) is exactly the new start (33075).
      const affected=delta<0 ? (twice?[0,1,2,3]:full.rateHz===44100?[2,3]:[1,2,3]) :
                     delta>0 ? (twice?[2,3,4,5]:[2,3,4]) : [2,3];
      assert.deepEqual(modes,pinned.map((_,i)=>affected.includes(i)?"render":"reuse"),name+" "+full.rateHz+" "+modes);
      run(name,null,job,null,p=>p,dir,updated,reference);
    }
    if (full.rateHz===48000 && full.voiceOrder.length===2) {
      const edit=(job,dir)=>editFadeParts(join(root,"missing"),bound.beforeDir,bound.afterDir,
        full,job,splitDir,pinned,join(root,dir));
      assert.deepEqual(edit(full,"same-fade"),pinned);
      assert.throws(()=>edit({...full,length48:1},"bad-length"),/fade outside/);
      assert.throws(()=>edit({...full,start48:33999},"bad-start"),/fade outside/);
      assert.throws(()=>edit(edited,"bad-context"),/only fade edits/);
    }
    for (const outgoing of [false,true]) {
      const name=outgoing?"outgoing":"incoming";
      const before=outgoing?bound.alternateDir:bound.beforeDir;
      const after=outgoing?bound.afterDir:bound.alternateDir;
      const job={...full,[outgoing?"beforeSha256":"afterSha256"]:bound.alternate.sha256};
      const reference=renderTransition(native,before,after,job);
      assert.notDeepEqual(reference.pcm,whole.pcm);
      const dir=join(root,name),path=join(root,name+".json");
      writeFileSync(path,JSON.stringify(job));
      const updated=JSON.parse(execFileSync(process.execPath,[file("clap/render_transition.mjs"),
        "--edit-singer",native,bound.beforeDir,bound.afterDir,before,after,requestFile,path,splitDir,oldPins,dir],
        {encoding:"utf8",windowsHide:true,stdio:"pipe",timeout:60000}));
      const modes=JSON.parse(readFileSync(join(dir,"reuse.json"))).map(row=>row.mode);
      assert.deepEqual(modes,outgoing?["render","render","render","render","reuse","reuse"]:
        ["reuse","reuse","render","render","render","render"],name+" "+full.rateHz+" "+modes);
      run(name,null,job,null,p=>p,dir,updated,reference,before,after);
      assert.throws(()=>editSingerParts(native,bound.beforeDir,bound.afterDir,before,after,
        full,{...job,gains:edited.gains},splitDir,pinned,join(root,"bad")),/only singer edits/);
    }
  }
  if (full.rateHz===96000 && full.voiceOrder.length===2 && full.voiceOrder[0]===lead) {
    const offline=join(root,"no-native-host");
    const again=join(root,"again");
    const equivalent=structuredClone(edited);
    equivalent.gains[lead][1][1]+=1e-10;
    const unchanged=editGainParts(offline,bound.beforeDir,bound.afterDir,edited,equivalent,
      editDirectory,editPins,again);
    assert.deepEqual(unchanged,editPins);
    assert.ok(JSON.parse(readFileSync(join(again,"reuse.json"))).every(d=>d.mode==="reuse"));
    const refused=join(root,"unexpected-edit");
    const reject=(old,next,pins,reason)=>{
      assert.throws(()=>editGainParts(offline,bound.beforeDir,bound.afterDir,old,next,
        splitDir,pins,refused),reason);
      assert.ok(!existsSync(refused));
    };
    reject(full,{...edited,start48:edited.start48+1},pinned,/only gain edits/);
    reject(full,{...edited,voiceOrder:full.voiceOrder.slice().reverse()},pinned,/only gain edits/);
    reject(edited,full,pinned,/previous plan/);
    reject(full,edited,pinned.slice(0,-1),/incomplete/);
    reject(full,edited,pinned.slice().reverse(),/unapproved/);
    const tail=join(splitDir,"5.f32le"),corrupt=Buffer.from(parts[5].pcm);
    corrupt[0]^=1;
    writeFileSync(tail,corrupt);
    reject(full,edited,pinned,/previous plan or audio/);
    writeFileSync(tail,parts[5].pcm);
  }

  if (full.rateHz!==96000 || full.voiceOrder.length!==2 || full.voiceOrder[0]!==lead) return;
  const invalid=join(root,"invalid");
  for (const cuts of [[start],[start+count],[start+2,start+1],[start+1,start+1],
                      Array.from({length:64},(_,i)=>start+i+1)]) {
    assert.throws(()=>send(invalid,cuts),e=>e.status===1 && /invalid split/.test(e.stderr));
    assert.ok(!existsSync(invalid));
  }
  run("gap",[parts[0],...parts.slice(2)],full,/noncontiguous/);
  run("duplicate",[...parts.slice(0,2),...parts.slice(1)],full,/noncontiguous/);
  run("reversed",parts.slice().reverse(),full,/noncontiguous/);
  run("missing-end",parts.slice(0,-1),full,/incomplete/);
  run("overrun",parts,{...full,frames:count-1},/range/);
  run("bad-pin",parts,full,/digest mismatch/,pins=>pins.reverse());
  run("limit",parts,full,/1 to 64/,pins=>Array(65).fill(pins[0]));
  const modified=Buffer.from(parts[5].pcm);
  modified[0]^=1;
  run("tampered",[...parts.slice(0,5),{...parts[5],pcm:modified}],full,/PCM length or digest/);
  for (const [name,patch] of [["gain",{gains:{...full.gains,[middle]:[[0,0]]}}],
                              ["fade",{start48:full.start48+1}],["block",{block:127}]]) {
    const rows=parts.slice();
    rows[3]=render({...full,first:parts[3].receipt.first,frames:parts[3].receipt.frames,...patch});
    run(name,rows,full,/does not match/);
  }
}

// Build gain lanes by stable ID before placing them in native player order.
async function checkGainBus(where,order,packets,replacement=null,bound=null) {
  const fadeStart=36001,fadeLength=257,slot=order.indexOf(middle);
  const transition=[slot,fadeStart,fadeLength];
  const writeFade=fields=>writeFileSync(join(where,"transition.txt"),fields.join(" ")+"\n");
  if (replacement) writeFade(transition);
  for (const hz of [44100,48000,96000]) {
    const start=Math.floor((replacement?35700:35000)*hz/48000)+1,count=1537;
    let distinctBlend=false;
    const curves=new Map([
      [lead,[[0,1],[257,0],[511,0],[512,0.75],[1024,1]]],
      [middle,[[37,0],[549,1],[1061,0.5]]],
      [lower,[[127,0.25],[255,1],[767,0],[1023,0.5]]]
    ]);
    const lanes=order.map(id=>curves.get(id));
    const expected=Buffer.alloc(4*count);
    for (let j=0;j<count;j++) {
      let sum=0;
      for (const id of order) {
        const packet=packets.get(id),origin=Number(packet.readBigUInt64LE(16));
        const tick=(start+j)*48000,index=Math.floor(tick/hz)-origin,rem=tick%hz;
        const sample=k=>packet.readInt16LE(24+2*k);
        let value=Math.fround((sample(index)*(hz-rem)+sample(index+1)*rem)/(hz*32768));
        if (replacement && id===middle) {
          const read=k=>replacement.readInt16LE(24+2*k);
          const next=Math.fround((read(index)*(hz-rem)+read(index+1)*rem)/(hz*32768));
          const u=(tick-fadeStart*hz)/((fadeLength-1)*hz);
          if (u>=1) value=next;
          else if (u>0) {
            const mixed=Math.fround(value+u*u*(3-2*u)*Math.fround(next-value));
            if (mixed!==value && mixed!==next) distinctBlend=true;
            value=mixed;
          }
        }
        const lane=curves.get(id);
        let gain=lane[0][1];
        for (let k=1;k<lane.length;k++) {
          const [a,x]=lane[k-1],[b,y]=lane[k];
          if (j<=a) break;
          gain=j>=b ? y : (x*(b-j)+y*(j-a))/(b-a);
        }
        sum+=value*gain;
      }
      expected.writeFloatLE(sum,4*j);
    }
    assert.ok(expected.some(x=>x!==0));
    const invoke=(offset,n,step,curves,label,fail=false)=>{
      const destination=join(where,(replacement?"fade-":"")+hz+"-"+label+".f32le");
      const spec=[[start+offset,n,step],...curves.map(points=>[points.length,
        ...points.flatMap(([time,gain])=>[time+start,gain])])];
      writeFileSync(join(where,"gains.txt"),spec.map(x=>x.join(" ")).join("\n")+"\n");
      const run=()=>execFileSync(join(native,"host.exe"),[join(native,"voice.clap"),replacement?"--gain-transition":"--gain-bus",
        where,String(order.length),String(hz),destination],{stdio:"pipe",windowsHide:true,timeout:30000});
      if (fail) {
        assert.throws(run,e=>e.status===1 && /failure at/.test(e.stderr));
        assert.ok(!existsSync(destination));
        return;
      }
      run();
      assert.deepEqual(readFileSync(destination),expected.subarray(4*offset,4*(offset+n)));
    };
    for (const step of [1,257,512]) invoke(0,count,step,lanes,"block-"+step);
    if (replacement) {
      assert.ok(distinctBlend);
      const at=Math.floor(fadeStart*hz/48000)-start;
      const end=Math.ceil((fadeStart+fadeLength-1)*hz/48000)-start;
      invoke(at+17,311,37,lanes,"inside");
      if (bound) {
        const request={format:"offline-gain-transition/1",beforeSha256:bound.before.sha256,
          afterSha256:bound.after.sha256,voiceOrder:order,voiceId:middle,
          rateHz:hz,first:start+at+17,frames:311,block:37,start48:fadeStart,length48:fadeLength,
          gains:Object.fromEntries(order.slice().reverse().map(id=>[id,
            curves.get(id).map(([frame,gain])=>[start+frame,gain])]))};
        const fileName=join(where,hz+"-request.json"),out=join(where,hz+"-bound.f32le");
        writeFileSync(fileName,JSON.stringify(request));
        const cli=()=>execFileSync(process.execPath,[file("clap/render_transition.mjs"),native,
          bound.beforeDir,bound.afterDir,fileName,out],{encoding:"utf8",stdio:"pipe",windowsHide:true,timeout:30000});
        const receiptBytes=cli(),receipt=JSON.parse(receiptBytes),pcm=readFileSync(out);
        assert.deepEqual(pcm,expected.subarray(4*(at+17),4*(at+17+311)));
        assert.equal(receipt.pcmSha256,hash(pcm));
        assert.deepEqual(receipt.voiceOrder,order);
        assert.equal(receipt.voiceId,middle);
        assert.equal(receipt.from.route,"mid");
        assert.equal(receipt.to.route,"alto");
        assert.equal(receipt.fromRequestId,JSON.parse(bound.before.bytes).requestIds[middle]);
        assert.equal(receipt.toRequestId,JSON.parse(bound.after.bytes).requestIds[middle]);
        assert.match(receipt.planSha256,/^[a-f0-9]{64}$/);
        assert.deepEqual([receipt.first,receipt.frames,receipt.rateHz],[request.first,311,hz]);
        const accept=(name,req,raw,audio,pin=hash(raw),refuse=false)=>{
          const base=join(where,hz+"-receive-"+name);
          writeFileSync(base+".receipt",raw);
          writeFileSync(base+".json",JSON.stringify(req));
          writeFileSync(base+".pcm",audio);
          const receive=()=>execFileSync(python,["-I","-B","-X","utf8",file("clap/receive_transition.py"),
            join(bound.beforeDir,"state.json"),join(bound.afterDir,"state.json"),base+".json",
            base+".receipt",pin,base+".pcm",base+".wav"],{windowsHide:true,encoding:"utf8",stdio:"pipe"});
          if (refuse) {
            assert.throws(receive,e=>e.status===1 && /transition:/.test(e.stderr));
            assert.ok(!existsSync(base+".wav"));
            return;
          }
          const placement=JSON.parse(receive()),wav=readFileSync(base+".wav");
          assert.deepEqual(placement,{rateHz:hz,first:req.first,frames:req.frames,voiceId:middle,pcmSha256:hash(audio)});
          assert.equal(wav.toString("ascii",0,4),"RIFF");
          assert.equal(wav.readUInt32LE(4),wav.length-8);
          assert.equal(wav.toString("ascii",8,16),"WAVEfmt ");
          assert.equal(wav.readUInt16LE(20),3);
          assert.equal(wav.readUInt16LE(22),1);
          assert.equal(wav.readUInt32LE(24),hz);
          assert.equal(wav.readUInt16LE(34),32);
          assert.equal(wav.toString("ascii",38,42),"fact");
          assert.equal(wav.readUInt32LE(46),req.frames);
          assert.equal(wav.toString("ascii",50,54),"data");
          assert.equal(wav.readUInt32LE(54),audio.length);
          assert.deepEqual(wav.subarray(58),audio);
        };
        accept("ok",request,receiptBytes,pcm);
        await checkJoinedBus(where,bound,request,start,count,at,end,expected);

        if (hz===48000 && order.length===2 && order[0]===lead) {
          const render=gains=>renderTransition(native,bound.beforeDir,bound.afterDir,{...request,gains});
          const again=render(Object.fromEntries(Object.entries(request.gains).reverse()));
          assert.deepEqual(again.receipt,receipt);
          const muted=render({...request.gains,[middle]:[[0,0]]});
          assert.notEqual(muted.receipt.planSha256,receipt.planSha256);
          assert.notEqual(muted.receipt.pcmSha256,receipt.pcmSha256);
          const refuse=(name,req=request,raw=receiptBytes,audio=pcm,pin=hash(raw))=>
            accept(name,req,raw,audio,pin,true);
          refuse("stale",request,JSON.stringify(muted.receipt),muted.pcm);
          refuse("position",{...request,first:request.first+1});
          refuse("order",{...request,voiceOrder:order.slice().reverse()});
          refuse("gain",{...request,gains:{...request.gains,[middle]:[[0,0]]}});
          refuse("state",{...request,afterSha256:request.beforeSha256});
          refuse("singer",request,JSON.stringify({...receipt,to:receipt.from}));
          refuse("identity",request,JSON.stringify({...receipt,toRequestId:receipt.fromRequestId}));
          refuse("pin",request,receiptBytes,pcm,"0".repeat(64));
          const changed=Buffer.from(pcm);
          changed[1]^=1;
          refuse("changed",request,receiptBytes,changed);
          refuse("short",request,receiptBytes,pcm.subarray(4));
          changed.writeFloatLE(NaN,0);
          refuse("nan",request,JSON.stringify({...receipt,pcmSha256:hash(changed)}),changed);
          const fractional={...request.gains,[middle]:[[0,1e-8],[36050,0.1],[36200,1e-5]]};
          const custom=render(fractional);
          accept("fractional",{...request,gains:fractional},JSON.stringify(custom.receipt),custom.pcm);

          const reject=(patch,re)=>assert.throws(()=>renderTransition(native,bound.beforeDir,bound.afterDir,
            {...request,...patch}),re);
          reject({voiceId:lead},/unchanged singer|other voice changed/);
          reject({voiceOrder:[middle,middle]},/invalid routing/);
          reject({beforeSha256:request.afterSha256},/unapproved state/);
          reject({gains:{[middle]:[[0,1]]}},/gain voices/);
          reject({gains:{...request.gains,spare:[[0,1]]}},/gain voices/);
          reject({gains:{...request.gains,[lead]:[[1,0],[1,1]]}},/gain point/);
          reject({first:0},/outside audio/);
          reject({length48:1},/fade outside/);
          const names=join(bound.afterDir,"voices.json");
          const saved=readFileSync(names);
          writeFileSync(names,JSON.stringify(ids));
          reject({},/directory order/);
          writeFileSync(names,saved);
          const part=join(bound.afterDir,JSON.parse(saved).indexOf(middle)+".pcm");
          const bad=Buffer.from(replacement);
          bad[bad.length-1]^=1;
          writeFileSync(part,bad);
          reject({},/packet mismatch/);
          writeFileSync(part,replacement);
          assert.throws(cli,e=>e.status===1 && /EEXIST/.test(e.stderr));
          assert.deepEqual(readFileSync(out),pcm);
        }
      }

      invoke(at-1,3,1,lanes,"begin");
      invoke(end-1,3,1,lanes,"end");
      invoke(end+13,257,127,lanes,"after");
      if (hz===48000 && order.length===2 && order[0]===lead) {
        for (const [name,fields] of [["slot",[2,36001,257]],["short",[1,36001,1]],
            ["before",[1,33999,257]],["overrun",[1,39999,2]],["extra",[...transition,0]]]) {
          writeFade(fields);
          invoke(0,count,512,lanes,name,true);
        }
        writeFade(transition);
        const bad=Buffer.from(replacement);
        bad.writeBigUInt64LE(34001n,16);
        writeFileSync(join(where,"replacement.pcm"),bad);
        invoke(0,count,512,lanes,"shifted",true);
        writeFileSync(join(where,"replacement.pcm"),replacement);
      }
      continue;
    }
    invoke(213,863,37,lanes,"seek");
    if (hz===48000 && order.length===2 && order[0]===lead) {
      for (const [name,lane] of [["duplicate",[[0,1],[0,0]]],["reverse",[[12,1],[1,0]]],
                                 ["nonfinite",[[0,"nan"]]],["empty",[]]])
        invoke(0,count,512,[lanes[0],lane],name,true);
      invoke(-2000,512,257,lanes,"outside",true);
      invoke(0,count,513,lanes,"oversize",true);
    }
  }
}

const reportsOnly=process.argv[4]==="--reports-only";
if ((reportsOnly || process.argv[4]==="--pitch-only") && !native) throw Error("expected native build directory");
const dir=mkdtempSync(join(tmpdir(),"ostf-three-"));
probe: try {
  const source=join(dir,"score.ostf"),session=join(dir,"state.json"),project=join(dir,"three.ostfp");
  writeFileSync(source,raw);
  const banks=new Map(),registration=[];
  for (const [id,alias] of [[lower,"alto"],[middle,"mid"]]) {
    const bank=JSON.parse(readFileSync(file("alto.formants.json")));
    if (id===middle) {
      bank.singer.id="mid.demo";
      bank.voicebank.id="local.formants.mid";
      bank.vowelsHz["ɯ"]=[355,1300,2320];
    }
    const path=join(dir,alias+".json"),bytes=Buffer.from(JSON.stringify(bank));
    writeFileSync(path,bytes);
    banks.set(id,path);
    registration.push("--bank",alias,path,hash(bytes));
  }
  if (singerOnly) {
    const bank=JSON.parse(readFileSync(banks.get(middle)));
    bank.singer.id="guest.demo";
    bank.voicebank.id="local.formants.guest";
    bank.vowelsHz["ɯ"]=[425,1650,2650];
    const path=join(dir,"guest.json"),bytes=Buffer.from(JSON.stringify(bank));
    writeFileSync(path,bytes);
    registration.push("--bank","guest",path,hash(bytes));
  }
  const args=["-I","-B","-X","utf8",file("cast_worker.py"),"--pin-profile","--event-plan","--preflight",...registration];
  const run=(jobs=[],banks=registration)=>execFileSync(python,
    [...args.slice(0,args.length-registration.length),...banks],{input:jobs.map(j=>JSON.stringify(j)+"\n").join(""),
    encoding:"utf8",stdio:"pipe",maxBuffer:8000000,timeout:180000,windowsHide:true}).trim().split("\n").map(s=>JSON.parse(s));
  const [hello]=run();
  const voices=Object.fromEntries([[lead,sharedRecovery?"alto":"extended"],[lower,"alto"],[middle,"mid"]].map(
    ([id,route])=>[id,{route,binding:hello.routes[route]}]));
  const candidate={ticket:1,protocol:hello.protocol,preflight:hello.preflight,renderProfile:hello.renderProfile,
    cast:{format:"offline-cast/1",sourceSha256,voices},score:raw.toString("base64"),
    eventPlan:{format:hello.eventPlan,pitchEdit:{version:2,sourceSha256,
      points:["lower","middle"].map((part,i)=>({voiceId:"voice."+part,clipId:"clip."+part,
        noteId:part+".a",curveId:"curve."+part,at:480,expectedCents:100,cents:i?27:-20}))}}};
  if (sharedTiming) {
    delete candidate.eventPlan.pitchEdit;
    candidate.eventPlan.moves=[{voiceId:lead,left:"s.lead",right:"a.lead",fromFrame:24000,toFrame:24750}];
  }
  if (batch || ["--tempo-pitch-only","--boundary-only"].includes(process.argv[4])) {
    assert.ok(native);
    const exchange=jobs=>run(jobs).slice(1);
    const start=21000,frames=42000;
    candidate.eventPlan.moves=[{voiceId:lead,left:"s.lead",right:"a.lead",fromFrame:24000,toFrame:24750}];
    if (batch || process.argv[4]==="--boundary-only") candidate.eventPlan.pitchEdit.points.push({
      voiceId:lead,clipId:"clip.lead",noteId:"lead.a",curveId:"curve.lead",at:0,expectedCents:0,cents:-32});
    const incoming=structuredClone(candidate);
    incoming.ticket=2;
    incoming.cast.voices[middle]={route:"alto",binding:hello.routes.alto};
    function renderPair(candidates) {
      const reviews=exchange(candidates);
      for (const review of reviews) assert.ok(!review.error,JSON.stringify(review.error));
      const takes=candidates.map((c,i)=>prepareReviewedCast(c,reviews[i],ids,3+i,start,frames));
      const replies=exchange(takes.map(t=>t.request));
      return takes.map((take,i)=>{
        const packets=take.accept(replies[i]);
        const saved=saveReviewedCastState(take.request,replies[i],ids);
        const folder=mkdtempSync(join(dir,"tempo-"));
        writeFileSync(join(folder,"state.json"),saved.bytes);
        writeFileSync(join(folder,"voices.json"),JSON.stringify(ids));
        ids.forEach((id,j)=>writeFileSync(join(folder,j+".pcm"),packets.get(id)));
        return {...saved,packets,folder};
      });
    }
    const base=renderPair([candidate,incoming]);
    const request={format:"offline-gain-transition/1",beforeSha256:base[0].sha256,afterSha256:base[1].sha256,
      voiceOrder:[lead,middle,lower],voiceId:middle,rateHz:48000,block:128,first:start,frames,
      start48:35872,length48:257,gains:Object.fromEntries(ids.map(id=>[id,[[0,0.25]]]))};
    const original=renderTransition(native,base[0].folder,base[1].folder,request);
    const bytes=Buffer.from(JSON.stringify(request));
    const controller=createTransitionRecallController(bytes,{...original.receipt,requestSha256:hash(bytes)},
      base[0].bytes,base[1].bytes,raw);
    const connect=controller.connect(hello,5);
    connect.accept(native,exchange(connect.requests));
    if (singerOnly) {
      const current=structuredClone(incoming.cast.voices[middle]);
      const selection={route:"guest",binding:structuredClone(hello.routes.guest)};
      const change={side:"after",voiceId:middle,current,selection};
      const launch=()=>openPairedWorker(spawn(python,args,{windowsHide:true,stdio:["pipe","pipe","pipe"]}));
      const submit=(ticket,edit,open=launch)=>controller.latestSinger(hello,ticket,edit,native,open);
      const never=()=>assert.fail("invalid selection launched");
      const stale=structuredClone(selection);
      stale.binding.voicebank.sha256="0".repeat(64);
      for (const patch of [{side:"both"},{voiceId:lower},{current:selection},{selection:current},
        {selection:stale},{selection:voices[middle]},{selection:{route:"absent",binding:selection.binding}}])
        await assert.rejects(submit(7,{...change,...patch},never),/singer/);
      if (singerEdits) {
        const boundaries=[
          {voiceId:lead,left:"s.lead",right:"a.lead",currentFrame:24750,toFrame:25500},
          {voiceId:middle,left:"a.middle",right:"s.middle.inner",currentFrame:34500,toFrame:40500},
          {voiceId:middle,left:"s.middle.inner",right:"a.middle.tail",currentFrame:39000,toFrame:43500}
        ];
        const point={voiceId:middle,clipId:"clip.middle",noteId:"middle.a",curveId:"curve.middle",
          at:480,currentCents:27,cents:-73};
        const edits={boundaries,pitch:[point]};
        if (partialSinger) {
          const first=await controller.previewCombined(hello,7,{singer:change,boundaries:[boundaries[0]]},native,exchange);
          const second=await controller.previewCombined(hello,11,{singer:change,pitch:[point]},native,exchange);
          for (const [i,key] of ["before","after"].entries()) {
            const a=first[key],b=second[key],orig=base[i];
            assert.deepEqual(JSON.parse(a.bytes).pitchEdit,JSON.parse(orig.bytes).pitchEdit);
            assert.deepEqual(JSON.parse(b.bytes).boundaryMoves,JSON.parse(orig.bytes).boundaryMoves);
            assert.equal(a.timing[lead][1].startFrame,25500);
            assert.equal(b.timing[lead][1].startFrame,24750);
            assert.deepEqual(b.packets.get(lead),orig.packets.get(lead));
            assert.notDeepEqual(a.packets.get(lead),orig.packets.get(lead));
            for (const side of [a,b]) {
              assert.deepEqual(side.packets.get(lower),orig.packets.get(lower));
              assert.deepEqual(JSON.parse(side.bytes).cast.voices[middle],i?selection:voices[middle]);
            }
            if (!i) assert.deepEqual(a.packets.get(middle),orig.packets.get(middle));
            else assert.notDeepEqual(a.packets.get(middle),orig.packets.get(middle));
            assert.notDeepEqual(b.packets.get(middle),a.packets.get(middle));
          }
          assert.equal(hash(raw),sourceSha256);
          console.log("PASS singer + boundary and singer + pitch independently, untouched PCM exact");
          break probe;
        }
        const full={...edits,singer:change};
        const combine=(ticket,changes,open=launch)=>controller.latestCombined(hello,ticket,changes,native,open);
        for (const bad of [{singer:{...change,selection:stale}},{pitch:[{...point,currentCents:0}]},
          {boundaries:boundaries.slice(0,2)},{singer:null},{unknown:1}])
          await assert.rejects(combine(7,{...full,...bad},never),/singer|pitch|boundary|combined/);
        let next;
        const sent=[];
        let shifted;
        if (replaceStartup) {
          const older=structuredClone(full);
          older.singer.selection={route:"extended",binding:hello.routes.extended};
          older.boundaries[0].toFrame=25250;
          older.pitch[0].cents=-60;
          let starts=0,retired=false,held=false;
          const open=async signal=>{
            starts++;
            if (starts===2) {
              const child=spawn(python,["-I","-B","-X","utf8",file("check_stalled_cast.py"),
                "--hold-greeting",...registration],{windowsHide:true,stdio:["pipe","pipe","pipe"]});
              let line="";
              child.stderr.on("data",chunk=>{
                line+=chunk;
                if (!held && line.includes("holding greeting")) {
                  held=true;
                  next=combine(15,full,open);
                }
              });
              child.once("close",()=>{retired=true;});
              return openPairedWorker(child,15000,signal);
            }
            if (starts===3) assert.ok(retired,"replacement started before old child closed");
            const child=spawn(python,args,{windowsHide:true,stdio:["pipe","pipe","pipe"]});
            const worker=await openPairedWorker(child,undefined,signal);
            return {...worker,exchange(pair,limit,controls) {
              sent.push(pair.map(q=>q.ticket));
              return worker.exchange(pair,limit,{...controls,onFirstReply:()=>{
                if (pair[0].ticket===9) assert.ok(child.kill());
              }});
            }};
          };
          await assert.rejects(controller.latestCombined(hello,7,older,native,open,{retryTransport:true}),
            {name:"AbortError"});
          assert.ok(held && retired);
          shifted=await next;
          assert.equal(starts,3);
          assert.deepEqual(sent,[[7,8],[9,10],[15,16],[17,18]]);
          console.log("PASS superseded during replacement greeting, old child closed, tickets 11..14 never sent");
        } else if (recoverSinger) {
          const options={retryTransport:true};
          const submit=(ticket,open,opts=options)=>controller.latestCombined(hello,ticket,full,native,open,opts);
          await assert.rejects(submit(7,never,{retryTransport:2}),/options/);
          await assert.rejects(submit(Number.MAX_SAFE_INTEGER-6,never),/eight fresh/);
          let launches=0,closed=0,killCount=0;
          shifted=await submit(7,async()=>{
            assert.equal(launches,closed);
            launches++;
            const child=spawn(python,args,{windowsHide:true,stdio:["pipe","pipe","pipe"]});
            const worker=await openPairedWorker(child);
            return {hello:worker.hello,async close(){
              const result=await worker.close();
              if (!closed) assert.ok(result.signal || result.code!==0);
              else assert.equal(result.code,0);
              closed++;
            },exchange(pair,limit,controls) {
              sent.push(pair.map(q=>q.ticket));
              return worker.exchange(pair,limit,{...controls,onFirstReply:info=>{
                if (pair[0].ticket!==9) return;
                assert.deepEqual(info.pendingTickets,[10]);
                assert.ok(child.kill());
                killCount++;
              }});
            }};
          });
          assert.deepEqual(sent,[[7,8],[9,10],[11,12],[13,14]]);
          assert.deepEqual([launches,closed,killCount],[2,2,1]);
          await assert.rejects(submit(14,never),/eight fresh/);
        } else {
          const first=combine(7,edits,async()=>{
            const worker=await launch();
            return {...worker,exchange:(jobs,limit,controls)=>worker.exchange(jobs,limit,
              {...controls,onFirstReply:()=>{
                if (jobs[0].ticket!==9) return;
                next=combine(11,full,async()=>{
                  const fresh=await launch();
                  return {...fresh,exchange:(pair,...rest)=>{
                    sent.push(pair.map(q=>q.ticket));
                    return fresh.exchange(pair,...rest);
                  }};
                });
              }})};
          });
          await assert.rejects(first,{name:"AbortError"});
          shifted=await next;
          assert.deepEqual(sent,[[11,12],[13,14]]);
        }
        const direct=renderPair([candidate,incoming].map((c,i)=>{
          const copy=structuredClone(c);
          if (i) copy.cast.voices[middle]=selection;
          copy.eventPlan.moves=boundaries.map(({currentFrame,...m},j)=>({...m,fromFrame:j?currentFrame:24000}));
          copy.eventPlan.pitchEdit.points[1].cents=-73;
          return copy;
        }));
        for (const [i,side] of [shifted.before,shifted.after].entries()) {
          const state=JSON.parse(side.bytes);
          assert.deepEqual(state.cast.voices[middle],i?selection:voices[middle]);
          assert.equal(state.pitchEdit.points[1].cents,-73);
          assert.deepEqual(state.boundaryMoves.map(m=>m.actualFrame),[25500,40500,43500]);
          assert.deepEqual(side.packets,direct[i].packets);
          assert.deepEqual(side.packets.get(lower),base[i].packets.get(lower));
          for (const id of [middle,lead]) assert.notDeepEqual(side.packets.get(id),base[i].packets.get(id));
        }
        // The independent writer may order move fields differently. Compare
        // every state field, then bind each mix to its own exact JSON bytes.
        for (const [i,side] of [shifted.before,shifted.after].entries())
          assert.deepEqual(JSON.parse(side.bytes),JSON.parse(direct[i].bytes));
        const independent={...shifted.request,beforeSha256:direct[0].sha256,afterSha256:direct[1].sha256};
        assert.deepEqual(shifted.pcm,renderTransition(native,direct[0].folder,direct[1].folder,independent).pcm);
        const folder=join(dir,"joint"),wav=join(dir,"joint.wav"),pins=shifted.save(folder);
        const info=JSON.parse(execFileSync(python,["-I","-B","-X","utf8",file("clap/receive_transition.py"),
          "--open-mix",folder,pins.requestSha256,pins.pinsSha256,wav],{encoding:"utf8",windowsHide:true}));
        assert.deepEqual(readFileSync(wav).subarray(58),shifted.pcm);
        const saved=name=>readFileSync(join(folder,name+".json"));
        if (historyRecovery) {
          const pick=pcm=>controller.selectRevisionAndWait(saved("request"),info,saved("before"),saved("after"),pcm);
          const history=Buffer.from(readFileSync(wav).subarray(58));
          let starts=0,closed=false,notify;
          const holding=new Promise(resolve=>{notify=resolve;});
          const open=async signal=>{
            if (++starts===2) {
              const child=spawn(python,["-I","-B","-X","utf8",file("check_stalled_cast.py"),
                "--hold-greeting",...registration],{windowsHide:true,stdio:["pipe","pipe","pipe"]});
              let marker="";
              child.stderr.on("data",chunk=>{
                marker+=chunk;
                if (marker.includes("holding greeting")) notify(signal);
              });
              child.once("close",()=>{closed=true;});
              return openPairedWorker(child,15000,signal);
            }
            const child=spawn(python,args,{windowsHide:true,stdio:["pipe","pipe","pipe"]});
            const worker=await openPairedWorker(child,undefined,signal);
            return {...worker,exchange(pair,limit,controls) {
              sent.push(pair.map(q=>q.ticket));
              return worker.exchange(pair,limit,{...controls,onFirstReply:()=>{
                if (pair[0].ticket===17) assert.ok(child.kill());
              }});
            }};
          };
          const other=structuredClone(full);
          other.pitch[0].cents=59;
          const pendingEdit=controller.latestCombined(hello,15,other,native,open,{retryTransport:true});
          const signal=await Promise.race([holding,pendingEdit.then(()=>assert.fail("missing restart"))]);
          const stopped=assert.rejects(pendingEdit,{name:"AbortError"});
          history[0]^=1;
          await assert.rejects(pick(history),/wrong revision PCM/);
          assert.equal(signal.aborted,false);
          assert.equal(controller.mode,"editable");
          history[0]^=1;
          const selected=pick(history);
          history.fill(0);
          assert.equal(signal.aborted,true);
          const stored=await selected;
          assert.ok(closed);
          await stopped;
          assert.deepEqual([stored.mode,stored.rateHz,stored.first,stored.frames],["stored",48000,start,frames]);
          assert.deepEqual(stored.pcm,shifted.pcm);
          assert.equal(starts,2);
          assert.deepEqual(sent.slice(-2),[[15,16],[17,18]]);
          const late=assert.rejects(pick(shifted.pcm),/stale revision selection/);
          const final=await pick(shifted.pcm);
          await late;
          assert.deepEqual(final.pcm,shifted.pcm);
          console.log("PASS history during held greeting, bad PCM kept worker, verified copy after close, stale selection refused");
        } else if (sameRevision) {
          const stored=await controller.selectRevisionAndWait(saved("request"),info,saved("before"),saved("after"),shifted.pcm);
          const altered=structuredClone(hello);
          altered.routes.guest.voicebank.sha256="0".repeat(64);
          const child=spawn(python,args,{windowsHide:true,stdio:["pipe","pipe","pipe"]});
          const worker=await openPairedWorker(child);
          let invalid,next,deliver,started;
          const ready=new Promise(resolve=>{started=resolve;});
          try {
            const old=stored.recall(worker.hello,15,native,(jobs,limit,controls)=>
              worker.exchange(jobs,limit,{...controls,onFirstReply:info=>{
                assert.deepEqual(info.pendingTickets,[16]);
                invalid=Promise.all([
                  assert.rejects(stored.recall(hello,16,native,never),/fresh recall/),
                  assert.rejects(stored.recall(altered,17,native,never),/incompatible stored cast/),
                  assert.rejects(stored.recall({...hello,protocol:"foreign"},17,native,never),/invalid worker/)
                ]);
                assert.equal(controls.signal.aborted,false);
                assert.equal(controller.mode,"pending");
                next=stored.recall(hello,17,native,()=>new Promise((_,reject)=>{
                  deliver=()=>reject(Error("late transport rejection"));
                  started();
                }));
                assert.equal(controls.signal.aborted,true);
              }}));
            await assert.rejects(old,{name:"AbortError"});
            await invalid;
            await Promise.race([ready,next]);
          } finally { await worker.close(); }
          assert.ok(child.killed);
          const retired=assert.rejects(next,{name:"AbortError"});
          const live=await stored.recall(hello,19,native,exchange);
          await retired;
          deliver();
          await new Promise(resolve=>setImmediate(resolve));
          assert.equal(controller.mode,"editable");
          assert.deepEqual(live.pcm,shifted.pcm);
          await assert.rejects(stored.recall(altered,21,native,never),/incompatible stored cast/);
          assert.deepEqual(live.render({}).pcm,shifted.pcm);
          let newest;
          const inFlight=stored.recall(hello,21,native,(jobs,limit,{signal})=>{
            signal.addEventListener("abort",()=>{
              newest=stored.recall(hello,25,native,exchange);
            },{once:true});
            return new Promise(()=>{});
          });
          const ended=assert.rejects(inFlight,{name:"AbortError"});
          await Promise.resolve();
          await assert.rejects(stored.recall(hello,23,native,never),{name:"AbortError"});
          await ended;
          assert.deepEqual((await newest).pcm,shifted.pcm);
          await assert.rejects(stored.recall(hello,25,native,never),/fresh recall/);
          const waiting=stored.recall(hello,27,native,never);
          controller.disconnect();
          await assert.rejects(waiting,{name:"AbortError"});
          assert.equal(controller.mode,"stored");
          assert.deepEqual(stored.readFrames(start,frames),shifted.pcm);
          const reopened=await stored.recall(hello,29,native,exchange);
          assert.deepEqual(reopened.pcm,shifted.pcm);
          console.log("PASS same history 1/2 cancelled, invalid requests preserved pending and live, late rejection ignored, reentrant recall, pre-send disconnect");
        } else if (historyOverlap) {
          const guestHistory=()=>controller.selectRevisionAndWait(saved("request"),info,saved("before"),saved("after"),shifted.pcm);
          const initial=pcm=>controller.selectRevisionAndWait(bytes,{...original.receipt,requestSha256:hash(bytes)},
            base[0].bytes,base[1].bytes,pcm);
          const guest=await guestHistory();
          const child=spawn(python,args,{windowsHide:true,stdio:["pipe","pipe","pipe"]});
          const worker=await openPairedWorker(child);
          let selected,bad,stopped=false;
          try {
            const playing=guest.recall(worker.hello,15,native,(jobs,limit,controls)=>
              worker.exchange(jobs,limit,{...controls,onFirstReply:progress=>{
                assert.deepEqual(progress,{received:1,pendingTickets:[16]});
                const invalid=Buffer.from(original.pcm);
                invalid[0]^=1;
                bad=assert.rejects(initial(invalid),/wrong revision PCM/);
                assert.equal(controls.signal.aborted,false);
                selected=initial(original.pcm);
                stopped=controls.signal.aborted;
              }}));
            await assert.rejects(playing,{name:"AbortError"});
            await bad;
            assert.ok(stopped);
          } finally {
            await worker.close();
          }
          assert.ok(child.killed);
          const previous=await selected;
          assert.deepEqual(previous.readFrames(start,frames),original.pcm);
          assert.throws(()=>guest.readFrames(start,1),/stale stored mix/);
          // Simulate a legacy transport that buffers a full valid response
          // and never observes the abort signal.
          let deliver,notify;
          const ready=new Promise(resolve=>{notify=resolve;});
          const late=previous.recall(hello,17,native,jobs=>{
            const replies=exchange(jobs);
            return new Promise(resolve=>{deliver=()=>resolve(replies); notify();});
          });
          const retired=assert.rejects(late,{name:"AbortError"});
          await Promise.race([ready,late]);
          const latest=await guestHistory();
          await retired;
          const live=await latest.recall(hello,19,native,exchange);
          assert.equal(live.mode,"editable");
          assert.deepEqual(live.pcm,shifted.pcm);
          deliver();
          await new Promise(resolve=>setImmediate(resolve));
          assert.equal(controller.mode,"editable");
          assert.deepEqual(latest.readFrames(start,frames),shifted.pcm);
          assert.deepEqual(live.render({}).pcm,shifted.pcm);
          console.log("PASS history switch after 1/2, invalid PCM retained job, late valid pair ignored, newest edit session retained");
        } else if (!historyMissing && !stagedBanks) controller.selectRevision(saved("request"),info,saved("before"),saved("after"),shifted.pcm);
        let stored,recovery;
        if (stagedBanks) {
          const absent=registration.slice();
          for (let i=2;i<absent.length;i+=4) absent[i]=join(dir,"offline-"+i+".json");
          const [offline]=run([],absent);
          stored=await controller.selectRevisionAndWait(saved("request"),info,saved("before"),saved("after"),shifted.pcm);
          const initial=await stored.recall(offline,15,native,never);
          const pin=alias=>hello.routes[alias].voicebank.sha256;
          const remaining=(result,names)=>{
            assert.equal(result.mode,"stored");
            assert.ok(result.isCurrent());
            assert.deepEqual(result.pcm,shifted.pcm);
            assert.deepEqual(result.missingBanks.map(row=>row.voicebank.sha256).sort(),names.map(pin).sort());
            const lowerBank=result.missingBanks.find(row=>row.voicebank.sha256===pin("alto"));
            assert.deepEqual(lowerBank.uses,["before","after"].map(side=>({side,voiceId:lower,route:"alto"})));
          };
          remaining(initial,["mid","guest","alto"]);
          const input=absent.slice();
          recovery=initial.bankRecovery(input);
          input.fill("mutated");
          let starts=0,pairs=0;
          const startWorker=async selected=>{
            starts++;
            const worker=await openPairedWorker(spawn(python,[...args.slice(0,-registration.length),...selected],
              {windowsHide:true,stdio:["pipe","pipe","pipe"]}));
            selected.fill("mutated");
            return {...worker,exchange:jobs=>{pairs++;return worker.exchange(jobs);}};
          };
          const step=(alias,ticket,open=startWorker)=>recovery.restore(
            new Map([[pin(alias),join(dir,alias+".json")]]),ticket,native,open);
          const one=await step("mid",17);
          remaining(one,["guest","alto"]);
          assert.equal(initial.isCurrent(),false);
          const savedArgs=recovery.registration();
          savedArgs.fill("mutated");
          await assert.rejects(recovery.restore(new Map([[pin("guest"),banks.get(middle)]]),19,native,never),
            /relocated bank digest mismatch/);
          assert.ok(one.isCurrent());
          const prior=recovery.registration();
          await assert.rejects(step("guest",19,async()=>{throw Error("fixture startup failure");}),/startup failure/);
          assert.deepEqual(recovery.registration(),prior);
          assert.deepEqual(stored.readFrames(start,frames),shifted.pcm);
          const two=await step("guest",21);
          remaining(two,["alto"]);
          assert.equal(pairs,0);
          let live;
          if (competingBanks) {
            // Reconnect the original location, then choose a different valid
            // path while its first paired response is arriving.
            const offlinePath=absent[absent.indexOf("alto")+1];
            writeFileSync(offlinePath,readFileSync(banks.get(lower)));
            let winner,closed=0,progress=0,lateSignal,release,closing,drained=false;
            const previous=recovery,retained=previous.registration();
            const gate=new Promise(resolve=>{release=resolve;});
            const stale=error=>error.code==="OSTF_STALE_RECALL";
            const late=assert.rejects(recovery.refresh(23,native,async(selected,signal)=>{
              lateSignal=signal;
              const worker=await startWorker(selected);
              await gate;
              return {...worker,exchange:never,close:async()=>{await worker.close();closed++;}};
            }),stale);
            await assert.rejects(recovery.restore(new Map([[pin("alto"),banks.get(middle)]]),
              25,native,never),/relocated bank digest mismatch/);
            assert.equal(lateSignal.aborted,false);
            const interrupted=assert.rejects(recovery.refresh(25,native,async(selected,signal)=>{
              starts++;
              const worker=await openPairedWorker(spawn(python,[...args.slice(0,-registration.length),...selected],
                {windowsHide:true,stdio:["pipe","pipe","pipe"]}),undefined,signal);
              return {...worker,exchange:(jobs,limit,controls)=>{
                assert.equal(controls.signal,signal);
                return worker.exchange(jobs,limit,{...controls,onFirstReply:()=>{
                  progress++;
                  assert.deepEqual(stored.readFrames(start,frames),shifted.pcm);
                  if (closeBanks) {
                    closing=previous.close();
                    assert.equal(previous.close(),closing);
                    closing.then(()=>{drained=true;},()=>{});
                    assert.equal(signal.aborted,true);
                    recovery=stored.bankRecovery(previous.registration());
                  }
                  winner=step("alto",27);
                  assert.equal(signal.aborted,true);
                }});
              },close:async()=>{await worker.close();closed++;}};
            }),stale);
            try {
              assert.equal(lateSignal.aborted,true);
              await interrupted;
              assert.equal(progress,1);
              if (closeBanks) {
                await assert.rejects(previous.refresh(29,native,never),/closed bank recovery/);
                await assert.rejects(previous.restore(new Map(),29,native,never),/closed bank recovery/);
                assert.deepEqual(previous.registration(),retained);
                assert.equal(previous.close(),closing);
              }
              live=await winner;
              if (closeBanks) {
                assert.equal(drained,false);
                assert.equal(closed,1);
                assert.deepEqual(stored.readFrames(start,frames),shifted.pcm);
              }
            } finally {
              release();
              await late;
              await closing;
            }
            assert.equal(closed,2);
            if (closeBanks) {
              assert.equal(drained,true);
              assert.deepEqual(previous.registration(),retained);
              await recovery.close();
              console.log("PASS close waited for 2 workers, refused reuse, new session editable");
            }
          } else if (refreshBanks) {
            const midPath=banks.get(middle),midBytes=readFileSync(midPath);
            const priorPaths=recovery.registration();
            renameSync(midPath,join(dir,"mid.hidden"));
            const lost=await recovery.refresh(23,native,startWorker);
            remaining(lost,["mid","alto"]);
            assert.equal(lost.phase,"hello");
            assert.deepEqual(recovery.registration(),priorPaths);
            assert.equal(two.isCurrent(),false);
            const partial=await step("alto",25);
            assert.equal(partial.mode,"stored");
            assert.deepEqual(partial.pcm,shifted.pcm);
            assert.deepEqual(partial.missingBanks,[{voicebank:hello.routes.mid.voicebank,
              uses:[{side:"before",voiceId:middle,route:"mid"}]}]);
            writeFileSync(midPath,readFileSync(join(dir,"guest.json")));
            await assert.rejects(recovery.refresh(27,native,startWorker),/voicebank digest mismatch/);
            assert.deepEqual(recovery.registration(),registration);
            assert.deepEqual(stored.readFrames(start,frames),shifted.pcm);
            assert.equal(pairs,0);
            writeFileSync(midPath,midBytes);
            live=await recovery.refresh(29,native,startWorker);
          } else live=await step("alto",23);
          assert.equal(live.mode,"editable");
          assert.ok(live.isCurrent());
          assert.deepEqual(live.pcm,shifted.pcm);
          assert.deepEqual(recovery.registration(),registration);
          assert.deepEqual([starts,pairs],[competingBanks?5:refreshBanks?6:3,1]);
          console.log(competingBanks?"PASS late startup closed, first reply cancelled, relocation won, stored PCM exact":refreshBanks?"PASS 3→2→1→2→1→0 banks, changed bytes rejected, one paired render, exact PCM":"PASS 3→2→1→0 banks, shared lower digest, failed steps retained paths, one paired render, exact PCM");
        } else if (historyMissing) {
          // Only the guest route has an unavailable location. Keep its exact pin.
          const missing=registration.slice();
          missing[missing.length-2]=join(dir,"unavailable-guest.json");
          const digest=selection.binding.voicebank.sha256;
          const [offline]=run([],missing);
          assert.equal(offline.missingBankPins.guest,digest);
          const wavPcm=Buffer.from(readFileSync(wav).subarray(58));
          stored=await controller.selectRevisionAndWait(saved("request"),info,saved("before"),saved("after"),wavPcm);
          const status=historyLoss ? await stored.recall(offline,15,native,never) : controller.connect(offline,15);
          assert.equal(status.mode,"stored");
          assert.equal(status.requests,undefined);
          assert.deepEqual(status.missingBanks,[{voicebank:selection.binding.voicebank,
            uses:[{side:"after",voiceId:middle,route:"guest"}]}]);
          await assert.rejects(combine(17,full,never),/editable/);
          wavPcm.fill(0);
          stored.pcm.fill(0);
          const checkAudio=()=>{
            const blocks=[];
            for (let at=start;at<start+frames;at+=257)
              blocks.push(stored.readFrames(at,Math.min(257,start+frames-at)));
            assert.deepEqual(Buffer.concat(blocks),shifted.pcm);
            const seek=stored.readFrames(35872,257);
            seek.fill(0);
            assert.deepEqual(stored.readFrames(35872,257),shifted.pcm.subarray((35872-start)*4,(36129-start)*4));
          };
          checkAudio();
          for (const range of [[start-1,1],[start,0],[start+frames-1,2],[start,0.5],[start,Number.MAX_SAFE_INTEGER]])
            assert.throws(()=>stored.readFrames(...range),/outside stored mix/);
          await assert.rejects(controller.reconnectBanks(missing,new Map([[digest,banks.get(middle)]]),17,native,never),
            /relocated bank digest mismatch/);
          checkAudio();
          if (competingLoss) {
            assert.ok(status.isCurrent());
            assert.equal(status.recallTicket,15);
            const privatePath=join(dir,"changing-guest.json");
            const guestBytes=readFileSync(join(dir,"guest.json"));
            writeFileSync(privatePath,guestBytes);
            const worker=await openPairedWorker(spawn(python,[...args.slice(0,-2),privatePath,digest],
              {windowsHide:true,stdio:["pipe","pipe","pipe"]}));
            // Hold complete real responses outside the worker, like a host
            // delivering its asynchronous results on a delayed UI thread.
            async function hold(ticket,missingNow) {
              let notify,deliver;
              const ready=new Promise(resolve=>{notify=resolve;});
              const old=stored.recall(worker.hello,ticket,native,async jobs=>{
                const replies=await worker.exchange(jobs);
                assert.ok(!replies[0].error);
                if (missingNow) assert.equal(replies[1].diagnostics[0].code,"missing-bank");
                else assert.ok(!replies[1].error);
                return new Promise(resolve=>{deliver=()=>resolve(replies); notify();});
              });
              await Promise.race([ready,old.then(()=>assert.fail("unexpected early delivery"))]);
              const retired=assert.rejects(old,{name:"AbortError"});
              return async()=>{
                await retired;
                deliver();
                await new Promise(resolve=>setImmediate(resolve));
              };
            }
            try {
              const lateLive=await hold(17,false);
              assert.equal(status.isCurrent(),false);
              const atHello=await stored.recall(offline,19,native,never);
              await lateLive();
              assert.equal(atHello.phase,"hello");
              assert.ok(atHello.isCurrent());
              assert.deepEqual(atHello.pcm,shifted.pcm);
              const latePair=await hold(21,false);
              renameSync(privatePath,join(dir,"original-guest.hidden"));
              const atRender=await stored.recall(worker.hello,23,native,worker.exchange);
              await latePair();
              assert.equal(atHello.isCurrent(),false);
              assert.equal(atRender.phase,"render");
              assert.equal(atRender.recallTicket,23);
              assert.ok(atRender.isCurrent());
              assert.deepEqual(atRender.missingBanks,status.missingBanks);
              assert.deepEqual(atRender.pcm,shifted.pcm);
              assert.equal(controller.mode,"stored");
              const unknown=structuredClone(offline);
              unknown.missingBankPins.guest="0".repeat(64);
              await assert.rejects(stored.recall(unknown,25,native,never),/incompatible stored cast/);
              assert.ok(atRender.isCurrent());
              checkAudio();
              const lateMissing=await hold(25,true);
              writeFileSync(privatePath,guestBytes);
              const restored=await stored.recall(worker.hello,27,native,worker.exchange);
              await lateMissing();
              assert.equal(atRender.isCurrent(),false);
              assert.equal(restored.mode,"editable");
              assert.equal(restored.recallTicket,27);
              assert.ok(restored.isCurrent());
              assert.deepEqual(restored.render({}).pcm,shifted.pcm);
              console.log("PASS two delayed live pairs after bank loss, late missing pair after recovery, saved and editable PCM exact");
            } finally { await worker.close(); }
          } else if (historyLoss) {
            assert.equal(status.phase,"hello");
            assert.deepEqual(status.pcm,shifted.pcm);
            const changed=structuredClone(hello);
            changed.routes.guest.voicebank.sha256="0".repeat(64);
            await assert.rejects(stored.recall(changed,17,native,never),/incompatible stored cast/);
            const privatePath=join(dir,"private-guest.json"),hidden=join(dir,"private-guest.hidden");
            const guestBytes=readFileSync(join(dir,"guest.json"));
            writeFileSync(privatePath,guestBytes);
            const worker=await openPairedWorker(spawn(python,[...args.slice(0,-2),privatePath,digest],
              {windowsHide:true,stdio:["pipe","pipe","pipe"]}));
            try {
              assert.deepEqual(worker.hello.routes.guest,selection.binding);
              renameSync(privatePath,hidden);
              const fallback=await stored.recall(worker.hello,19,native,worker.exchange);
              assert.equal(fallback.mode,"stored");
              assert.equal(fallback.phase,"render");
              assert.deepEqual(fallback.missingBanks,status.missingBanks);
              assert.deepEqual(fallback.pcm,shifted.pcm);
              assert.deepEqual(fallback.readFrames(35872,257),stored.readFrames(35872,257));
              assert.equal(controller.mode,"stored");
              await assert.rejects(combine(21,full,never),/editable/);
              // A missing-bank response cannot hide a stale peer or a bad digest.
              await assert.rejects(stored.recall(worker.hello,21,native,jobs=>jobs.map((j,i)=>({
                protocol:j.protocol,ticket:j.ticket+i,error:"missing",
                diagnostics:[{code:"missing-bank",voiceId:middle}]}))),/stale ticket/);
              writeFileSync(privatePath,readFileSync(banks.get(middle)));
              await assert.rejects(stored.recall(worker.hello,23,native,worker.exchange),
                error=>error.bankMismatch?.side==="after" && !error.missingBank);
              assert.equal(controller.mode,"stored");
              checkAudio();
              writeFileSync(privatePath,guestBytes);
              const recovered=await fallback.recall(worker.hello,25,native,worker.exchange);
              assert.equal(recovered.mode,"editable");
              assert.deepEqual(recovered.pcm,shifted.pcm);
              checkAudio();
              console.log("PASS guest unavailable at greeting and after launch, whole mix retained, stale peer and swapped bank refused, same worker recovered");
            } finally { await worker.close(); }
          } else {
            const live=await controller.reconnectBanks(missing,new Map([[digest,join(dir,"guest.json")]]),17,native,
              async selected=>{
                assert.equal(controller.mode,"pending");
                checkAudio();
                return openPairedWorker(spawn(python,[...args.slice(0,-registration.length),...selected],
                  {windowsHide:true,stdio:["pipe","pipe","pipe"]}));
              });
            assert.equal(live.mode,"editable");
            assert.deepEqual(live.pcm,shifted.pcm);
            checkAudio();
          }
        } else if (!historyOverlap) {
          const pending=controller.connect(hello,historyRecovery?23:replaceStartup?19:15);
          assert.deepEqual(pending.accept(native,exchange(pending.requests)).pcm,shifted.pcm);
        }
        const undo=await combine(competingBanks?29:refreshBanks?31:stagedBanks?25:sameRevision?31:competingLoss?29:historyLoss?27:historyRecovery?25:replaceStartup || historyMissing || historyOverlap?21:17,{singer:{...change,current:selection,selection:current},
          boundaries:boundaries.map(m=>({...m,currentFrame:m.toFrame,toFrame:m.currentFrame})),
          pitch:[{...point,currentCents:-73,cents:27}]});
        assert.deepEqual(undo.pcm,original.pcm);
        assert.deepEqual(undo.before.packets,base[0].packets);
        assert.deepEqual(undo.after.packets,base[1].packets);
        assert.equal(hash(raw),sourceSha256);
        if (closeBanks) {
          const failing=stored.bankRecovery(registration);
          let barrier;
          const failure=Error("fixture close failure");
          const request=failing.refresh(101,native,async()=>{
            barrier=failing.close();
            return {exchange:never,close:async()=>{throw failure;}};
          });
          if (!barrier) await request;
          await Promise.all([
            assert.rejects(request,error=>error.code==="OSTF_STALE_RECALL" && error.cause===failure),
            assert.rejects(barrier,error=>error instanceof AggregateError && error.errors[0]===failure)
          ]);
          assert.deepEqual(stored.readFrames(start,frames),shifted.pcm);
          console.log("PASS reentrant close reports cleanup failure, saved PCM retained");
        }
        if (stagedBanks) {
          controller.selectRevision(bytes,{...original.receipt,requestSha256:hash(bytes)},base[0].bytes,base[1].bytes,original.pcm);
          assert.throws(()=>recovery.registration(),/stale stored mix/);
          await assert.rejects(recovery.restore(new Map(),29,native,never),/stale stored mix/);
          await assert.rejects(recovery.refresh(35,native,never),/stale stored mix/);
        }
        if (historyMissing) {
          controller.selectRevision(bytes,{...original.receipt,requestSha256:hash(bytes)},base[0].bytes,base[1].bytes,original.pcm);
          assert.throws(()=>stored.readFrames(start,1),/stale stored mix/);
          await assert.rejects(stored.recall(hello,31,native,never),/stale stored mix/);
          console.log("PASS missing after guest, 257-frame stored blocks and seek, wrong bank refused, reconnected, stale read refused");
        }
        if (historyRecovery) {
          // A close error must not be reported as a finished handover.
          let launched,finish;
          const started=new Promise(resolve=>{launched=resolve;});
          const changeBack={singer:{...change,current:selection,selection:current},
            pitch:[{...point,currentCents:-73,cents:27}]};
          const closing=controller.latestCombined(hello,29,changeBack,native,async()=>({
            hello,exchange:()=>new Promise(resolve=>{finish=resolve;launched();}),
            close:async()=>{throw Error("fixture close failed");}
          }));
          const cancelled=assert.rejects(closing,{name:"AbortError"});
          await started;
          const selectionWait=controller.selectRevisionAndWait(saved("request"),info,saved("before"),
            saved("after"),shifted.pcm);
          finish([]);
          await assert.rejects(selectionWait,/fixture close failed/);
          await cancelled;
          assert.equal(controller.mode,"stored");
          console.log("PASS worker close failure surfaced during history handover");
        }
        if (recoverSinger) {
          const changes={singer:{...change,current:selection,selection:current},
            pitch:[{...point,currentCents:-73,cents:27}]};
          const retry=(ticket,open)=>controller.latestCombined(hello,ticket,changes,native,open,{retryTransport:true});
          let attempts=0;
          const loss=async()=>{throw Object.assign(Error("lost"),{code:"OSTF_TRANSPORT_LOST"});};
          const stub=async()=>{attempts++;return {hello,exchange:loss,close:async()=>{}};};
          await assert.rejects(retry(21,stub),/lost/);
          assert.equal(attempts,2);
          const swapped=JSON.parse(readFileSync(join(dir,"guest.json")));
          swapped.vowelsHz["ɯ"][0]+=15;
          const path=join(dir,"changed.json"),data=Buffer.from(JSON.stringify(swapped));
          writeFileSync(path,data);
          await assert.rejects(retry(29,async()=>{
            if (attempts===2) return stub();
            attempts++;
            const other=await openPairedWorker(spawn(python,[...args.slice(0,-2),path,hash(data)],
              {windowsHide:true,stdio:["pipe","pipe","pipe"]}));
            return {...other,exchange:never};
          }),/changed preview worker greeting/);
          assert.equal(attempts,4);
          assert.equal(controller.mode,"editable");
          console.log("PASS real exit at 1/2, fresh review and render, two-loss cap, changed bank on replacement refused");
        }
        console.log("PASS unsaved 3 boundaries + middle pitch + guest, 6 direct stems, 2 retained, WAV reopen, undo, 5 refusals");
        break probe;
      }
      let next,received=0;
      const first=submit(7,{...change,selection:{route:"extended",binding:hello.routes.extended}},async()=>{
        const worker=await launch();
        return {...worker,exchange:(jobs,limit,controls)=>worker.exchange(jobs,limit,
          {...controls,onFirstReply:()=>{
            if (jobs[0].ticket!==9) return;
            received++;
            next=submit(11,change);
          }})};
      });
      await assert.rejects(first,{name:"AbortError"});
      assert.equal(received,1);
      const shifted=await next;
      const guest=structuredClone(incoming);
      guest.cast.voices[middle]=selection;
      const direct=renderPair([candidate,guest]);
      for (const [i,side] of [shifted.before,shifted.after].entries()) {
        const state=JSON.parse(side.bytes),old=JSON.parse(base[i].bytes);
        assert.deepEqual(state.pitchEdit,old.pitchEdit);
        assert.deepEqual(state.boundaryMoves,old.boundaryMoves);
        assert.deepEqual(state.cast.voices[middle],i?selection:voices[middle]);
        assert.deepEqual(side.packets,direct[i].packets);
        for (const id of ids) {
          if (i && id===middle) assert.notDeepEqual(side.packets.get(id),base[i].packets.get(id));
          else assert.deepEqual(side.packets.get(id),base[i].packets.get(id));
        }
      }
      const mix=renderTransition(native,direct[0].folder,direct[1].folder,shifted.request);
      assert.deepEqual(mix.pcm,shifted.pcm);
      assert.notDeepEqual(mix.pcm,original.pcm);
      const folder=join(dir,"guest"),wav=join(dir,"guest.wav"),pins=shifted.save(folder);
      const info=JSON.parse(execFileSync(python,["-I","-B","-X","utf8",file("clap/receive_transition.py"),
        "--open-mix",folder,pins.requestSha256,pins.pinsSha256,wav],{encoding:"utf8",windowsHide:true}));
      assert.deepEqual(readFileSync(wav).subarray(58),shifted.pcm);
      const saved=name=>readFileSync(join(folder,name+".json"));
      controller.selectRevision(saved("request"),info,saved("before"),saved("after"),shifted.pcm);
      const pending=controller.connect(hello,15);
      assert.deepEqual(pending.accept(native,exchange(pending.requests)).pcm,shifted.pcm);
      const undo=await submit(17,{...change,current:selection,selection:current});
      assert.deepEqual(undo.pcm,original.pcm);
      assert.deepEqual(undo.after.packets,base[1].packets);
      assert.equal(hash(raw),sourceSha256);
      // The same route and singer ID do not authorize a new file digest.
      const swapped=JSON.parse(readFileSync(join(dir,"guest.json")));
      swapped.vowelsHz["ɯ"][0]+=10;
      const other=join(dir,"swapped.json"),data=Buffer.from(JSON.stringify(swapped));
      writeFileSync(other,data);
      let mismatch=false;
      await assert.rejects(submit(21,{...change,current:selection,selection:current},async()=>{
        const worker=await openPairedWorker(spawn(python,[...args.slice(0,-2),other,hash(data)],
          {windowsHide:true,stdio:["pipe","pipe","pipe"]}));
        mismatch=worker.hello.routes.guest.voicebank.sha256!==selection.binding.voicebank.sha256;
        return {...worker,exchange:never};
      }),/changed preview worker greeting/);
      assert.ok(mismatch);
      assert.equal(controller.mode,"editable");
      const left=await submit(25,{...change,side:"before",current:voices[middle],selection:current});
      assert.deepEqual(left.before.packets,base[1].packets);
      assert.deepEqual(left.after.packets,shifted.after.packets);
      assert.deepEqual(JSON.parse(left.before.bytes).cast.voices[middle],current);
      console.log("PASS actual guest file substitution rejected, before-side switch preserved after-side guest PCM");
      console.log("PASS singer superseded at 1/2, guest 1 changed 5 retained, 6 direct stems, WAV, recall and undo, 7 refusals");
      break probe;
    }
    if (batch) {
      const rows=[
        {voiceId:lead,left:"s.lead",right:"a.lead",currentFrame:24750,toFrame:25500},
        {voiceId:middle,left:"a.middle",right:"s.middle.inner",currentFrame:34500,toFrame:40500},
        {voiceId:middle,left:"s.middle.inner",right:"a.middle.tail",currentFrame:39000,toFrame:43500}
      ];
      const edit=(ticket,changes,worker=exchange)=>controller.previewBoundary(hello,ticket,changes,native,worker);
      for (const bad of [[],Array(65).fill(rows[0]),[...rows,rows[1]],rows.slice(0,2),
        [...rows.slice(0,2),{...rows[2],toFrame:40500}],[rows[0],{...rows[2],currentFrame:39001}]])
        await assert.rejects(edit(7,bad,()=>assert.fail("invalid batch dispatched")),/boundary/);
      const point=(part,at,currentCents)=>({voiceId:"voice."+part,clipId:"clip."+part,
        noteId:part+".a",curveId:"curve."+part,at,currentCents});
      const pitch=[{...point("lower",480,-20),cents:55},{...point("lead",0,-32),reset:true}];
      let rounds=0;
      const send=jobs=>{ rounds++; assert.equal(jobs.length,2); return exchange(jobs); };
      if (combined) {
        for (const bad of [{boundaries:rows,pitch:[pitch[0],{...pitch[1],currentCents:-31}]},
          {boundaries:rows.slice(0,2),pitch},{boundaries:rows,pitch,extra:true},
          {boundaries:[],pitch},{boundaries:rows,pitch:[]}])
          await assert.rejects(controller.previewCombined(hello,7,bad,native,send),/pitch|boundary|combined/);
        assert.equal(rounds,0);
      }
      let shifted;
      if (latestOnly) {
        let launches=0,live=0,closed=0,second,last;
        const sent=[];
        const submit=(ticket,cents)=>controller.latestCombined(hello,ticket,
          {boundaries:rows,pitch:[{...pitch[0],cents},pitch[1]]},native,launch);
        async function launch(signal) {
          assert.equal(live++,0);
          launches++;
          const child=spawn(python,args,{windowsHide:true,stdio:["pipe","pipe","pipe"]});
          const worker=await openPairedWorker(child);
          return {hello:worker.hello,async close() {
            await worker.close();
            live--;
            closed++;
          },exchange(jobs,limit,controls) {
            assert.equal(controls.signal,signal);
            const ticket=jobs[0].ticket;
            sent.push(ticket);
            if (ticket>=15) rounds++;
            return worker.exchange(jobs,limit,{...controls,onFirstReply:info=>{
              if (ticket!==9) return;
              assert.deepEqual(info.pendingTickets,[10]);
              second=assert.rejects(submit(11,66),{name:"AbortError"});
              last=submit(15,55);
            }});
          }};
        }
        const first=assert.rejects(submit(7,77),{name:"AbortError"});
        await assert.rejects(submit(11,-20),/invalid pitch/);
        await first;
        await second;
        shifted=await last;
        assert.deepEqual(sent,[7,9,15,17]);
        assert.deepEqual([launches,closed,live],[2,2,0]);
        assert.equal(controller.mode,"editable");
        console.log("PASS 77 cancelled after first stem group, 66 skipped, 55 rendered, max one live worker");
      } else if (retry) {
        const input=structuredClone({boundaries:rows,pitch});
        if (cancelPair) input.pitch[0].cents=77;
        const draft=controller.prepareCombined(input);
        input.pitch[0].cents=99;
        input.boundaries[0].toFrame=24000;
        const never=()=>assert.fail("unexpected retry dispatch");
        if (terminated) {
          const startChild=()=>spawn(python,args,{windowsHide:true,stdio:["pipe","pipe","pipe"]});
          const child=stalled ? spawn(python,["-I","-B","-X","utf8",file("check_stalled_cast.py"),...registration],
            {windowsHide:true,stdio:["pipe","pipe","pipe"]}) : startChild();
          let marker="";
          if (stalled) child.stderr.on("data",chunk=>{ marker+=chunk; });
          const worker=await openPairedWorker(child);
          let count=0,killed=false;
          const cancel=new AbortController();
          try {
            await assert.rejects(draft.run(worker.hello,7,native,async jobs=>{
              if (cancelPair && jobs[0].ticket===9) return worker.exchange(jobs,undefined,{
                signal:cancel.signal,onFirstReply(info) {
                  assert.deepEqual(info,{received:1,pendingTickets:[10]});
                  count++;
                  cancel.abort();
                }
              });
              if (stalled && jobs[0].ticket===9) return worker.exchange(jobs,1500);
              if (jobs[0].ticket===9) {
                // Only this test's private child is terminated. Wait for the
                // complete first render line, not a fixed scheduling delay.
                child.stdout.on("data",chunk=>{
                  for (const byte of chunk) if (byte===10 && ++count===1) killed=child.kill();
                });
              }
              return worker.exchange(jobs);
            }),cancelPair ? {name:"AbortError",received:1,pendingTickets:[10]} :
              stalled ? {code:"OSTF_TRANSPORT_LOST",reason:"timeout",phase:"second-reply",
              limitMs:1500,received:1,pendingTickets:[10]} : {code:"OSTF_TRANSPORT_LOST"});
          } finally {
            controller.disconnect();
            const result=await worker.close();
            assert.ok(result.signal || result.code!==0);
          }
          if (cancelPair) {
            assert.equal(count,1);
            assert.equal(child.killed,true);
            assert.equal(draft.status,"failed");
            await assert.rejects(draft.run(hello,11,native,never),/unavailable/);
          } else if (stalled) {
            assert.match(marker,/holding ticket 10/);
            assert.equal(child.killed,true);
            await assert.rejects(worker.exchange([{ticket:11},{ticket:12}]),/unavailable/);
          } else {
            assert.equal(count,1);
            assert.equal(killed,true);
          }
          if (!cancelPair) assert.equal(draft.status,"retryable");
          const replacement=await openPairedWorker(startChild());
          try {
            const restored=controller.connect(replacement.hello,11);
            const replies=await replacement.exchange(restored.requests);
            assert.deepEqual(restored.accept(native,replies).pcm,original.pcm);
            const next=cancelPair ? controller.prepareCombined({boundaries:rows,pitch}) : draft;
            shifted=await next.run(replacement.hello,13,native,jobs=>{
              assert.deepEqual(jobs.map(j=>j.ticket),rounds?[15,16]:[13,14]);
              rounds++;
              return replacement.exchange(jobs);
            });
            assert.equal(next.status,"done");
            if (cancelPair) {
              assert.equal(draft.status,"stale");
              assert.equal(JSON.parse(shifted.before.bytes).pitchEdit.points[0].cents,55);
            }
          } finally {
            assert.equal((await replacement.close()).code,0);
          }
          if (cancelPair) console.log("PASS host cancelled after 1/2, 77-cent draft refused, original PCM recalled, 55-cent new edit");
          else if (stalled) console.log("PASS worker held ticket 10, 1500 ms second reply timeout, 1/2 discarded, replacement recall and retry");
          else console.log("PASS private worker terminated after 1 of 2 render replies, replacement recall, fresh paired retry");
        } else {
          let calls=0;
          const lost=draft.run(hello,7,native,async jobs=>{
            calls++;
            if (calls===1) return exchange(jobs);
            assert.deepEqual(jobs.map(j=>j.ticket),[9,10]);
            controller.disconnect();
            throw Object.assign(Error("simulated render transport loss"),{code:"OSTF_TRANSPORT_LOST"});
          });
          await assert.rejects(draft.run(hello,11,native,never),/unavailable/);
          await assert.rejects(lost,/simulated render transport loss/);
          assert.equal(draft.status,"retryable");
          await assert.rejects(draft.run(hello,11,native,never),/editable/);
          const restored=controller.connect(hello,11);
          assert.deepEqual(restored.accept(native,exchange(restored.requests)).pcm,original.pcm);
          await assert.rejects(draft.run(hello,11,native,never),/fresh combined/);
          shifted=await draft.run(hello,13,native,jobs=>{
            assert.deepEqual(jobs.map(j=>j.ticket),rounds?[15,16]:[13,14]);
            return send(jobs);
          });
          assert.equal(draft.status,"done");
          await assert.rejects(draft.run(hello,17,native,never),/unavailable/);
        }
      } else shifted=combined ? await controller.previewCombined(hello,7,{boundaries:rows,pitch},native,send) :
        await edit(7,rows);
      if (combined) assert.equal(rounds,2);
      const direct=renderPair([candidate,incoming].map(c=>{
        const copy=structuredClone(c);
        if (combined) {
          copy.eventPlan.pitchEdit.points.pop();
          copy.eventPlan.pitchEdit.points[0].cents=55;
        }
        copy.eventPlan.moves=rows.map(({currentFrame,...m},j)=>({...m,fromFrame:j?currentFrame:24000}));
        return copy;
      }));
      for (const [i,side] of [shifted.before,shifted.after].entries()) {
        assert.deepEqual(side.packets,direct[i].packets);
        if (combined) assert.notDeepEqual(side.packets.get(lower),base[i].packets.get(lower));
        else assert.deepEqual(side.packets.get(lower),base[i].packets.get(lower));
        for (const id of [lead,middle]) assert.notDeepEqual(side.packets.get(id),base[i].packets.get(id));
        const inner=side.timing[middle][1];
        assert.deepEqual([inner.startFrame,inner.endFrame,inner.frameCount],[40500,43500,3000]);
        assert.deepEqual(JSON.parse(side.bytes).pitchEdit,JSON.parse((combined?direct:base)[i].bytes).pitchEdit);
        if (combined) assert.deepEqual(JSON.parse(side.bytes).pitchReceipt,JSON.parse(direct[i].bytes).pitchReceipt);
      }
      const folder=join(dir,"batch"),wav=join(dir,"batch.wav"),pins=shifted.save(folder);
      const info=JSON.parse(execFileSync(python,["-I","-B","-X","utf8",file("clap/receive_transition.py"),
        "--open-mix",folder,pins.requestSha256,pins.pinsSha256,wav],{encoding:"utf8",windowsHide:true}));
      assert.deepEqual(readFileSync(wav).subarray(58),shifted.pcm);
      const saved=name=>readFileSync(join(folder,name+".json"));
      controller.selectRevision(saved("request"),info,saved("before"),saved("after"),shifted.pcm);
      const pending=controller.connect(hello,latestOnly?19:retry?17:11);
      assert.deepEqual(pending.accept(native,exchange(pending.requests)).pcm,shifted.pcm);
      const boundaries=rows.map(m=>({...m,currentFrame:m.toFrame,toFrame:m.currentFrame})).reverse();
      const undo=combined ? await controller.previewCombined(hello,latestOnly?21:retry?19:13,{boundaries,pitch:[
        {...point("lower",480,55),cents:-20},{...point("lead",0,0),cents:-32}]},native,send) :
        await edit(13,boundaries);
      if (combined) assert.equal(rounds,4);
      assert.deepEqual(undo.pcm,original.pcm);
      for (const [i,side] of [undo.before,undo.after].entries()) {
        assert.deepEqual(side.packets,base[i].packets);
        assert.deepEqual(JSON.parse(side.bytes).boundaryMoves,JSON.parse(base[i].bytes).boundaryMoves);
      }
      assert.equal(hash(raw),sourceSha256);
      if (retry) {
        const input={boundaries,pitch:[{...point("lower",480,55),cents:-20}]};
        const fail=()=>{ throw Object.assign(Error("offline"),{code:"OSTF_TRANSPORT_LOST"}); };
        const never=()=>assert.fail("stale draft dispatched");
        const once=controller.prepareCombined(input);
        await assert.rejects(once.run(hello,23,native,fail),/offline/);
        await assert.rejects(once.run(hello,27,native,fail),/offline/);
        assert.equal(once.status,"failed");
        await assert.rejects(once.run(hello,31,native,never),/unavailable/);
        const corrupt=controller.prepareCombined(input);
        await assert.rejects(corrupt.run(hello,31,native,()=>[]),/paired/);
        assert.equal(corrupt.status,"failed");
        const cancelled=controller.prepareCombined(input);
        await assert.rejects(cancelled.run(hello,35,native,()=>{throw new DOMException("cancel","AbortError");}),/cancel/);
        assert.equal(cancelled.status,"failed");
        const rejected=controller.prepareCombined(input);
        await assert.rejects(rejected.run(hello,39,native,()=>{throw Error("unsupported voice");}),/unsupported voice/);
        assert.equal(rejected.status,"failed");
        const older=controller.prepareCombined(input);
        let release;
        const old=older.run(hello,43,native,()=>new Promise(resolve=>{release=resolve;}));
        const newer=controller.prepareCombined(input);
        await assert.rejects(newer.run(hello,47,native,fail),/offline/);
        release([]);
        await assert.rejects(old,/stale combined preview/);
        assert.equal(older.status,"stale");
        await assert.rejects(older.run(hello,51,native,never),/stale/);
        controller.selectRevision(saved("request"),info,saved("before"),saved("after"),shifted.pcm);
        assert.equal(newer.status,"stale");
        await assert.rejects(newer.run(hello,51,native,never),/stale/);
        console.log("PASS combined transport loss, reconnect and retry, immutable draft, bounded failures, cancellation, stale replies");
      }
      if (latestOnly) {
        // After reopening the selected revision, even a change that fails
        // worker negotiation must retire a previously delivered preview.
        const changes={boundaries,pitch:[{...point("lower",480,55),cents:-20}]};
        let closed=0;
        const unexpected=()=>assert.fail("stale worker dispatched");
        const stub={hello,exchange:unexpected,close:async()=>{closed++;}};
        const submit=(ticket,launch)=>controller.latestCombined(hello,ticket,changes,native,launch);
        await assert.rejects(submit(25,async()=>({...stub,hello:{...hello,protocol:"foreign"}})),
          /changed preview worker greeting/);
        assert.throws(()=>undo.save(join(dir,"retired")),/stale combined preview/);
        assert.ok(!existsSync(join(dir,"retired")));
        let release,started;
        const ready=new Promise(resolve=>{started=resolve;});
        const late=assert.rejects(submit(29,()=>new Promise(resolve=>{
          release=resolve;
          started();
        })),{name:"AbortError"});
        await ready;
        const newer=assert.rejects(submit(33,async()=>{throw Error("start failed");}),/start failed/);
        release(stub);
        await Promise.all([late,newer]);
        assert.equal(closed,2);
        const cancelled=assert.rejects(submit(37,unexpected),{name:"AbortError"});
        controller.disconnect();
        await cancelled;
        assert.equal(controller.mode,"stored");
        console.log("PASS greeting mismatch, stale save blocked, late launch closed, failed launch and disconnect");
      }
      if (combined) console.log("PASS 3 boundaries + 2 pitch edits, 5 atomic refusals, reverse undo");
      console.log("PASS 3 boundaries, 2 voices, 34500→40500 across 120→60 BPM, 6 direct stems, WAV, reopen, reverse undo, 6 refusals");
      break probe;
    }
    if (process.argv[4]==="--boundary-only") {
      const move={voiceId:lead,left:"s.lead",right:"a.lead",currentFrame:24750,toFrame:25500};
      const edit=(ticket,row,worker=exchange)=>controller.previewBoundary(hello,ticket,row,native,worker);
      for (const invalid of [{currentFrame:24000},{toFrame:21000},{right:"unknown"},{toFrame:24750}])
        await assert.rejects(edit(7,{...move,...invalid},()=>assert.fail("invalid edit dispatched")),/boundary/);
      const shifted=await edit(7,move);
      const direct=renderPair([candidate,incoming].map(c=>{
        const copy=structuredClone(c);
        copy.eventPlan.moves[0].toFrame=25500;
        return copy;
      }));
      for (const [i,side] of [shifted.before,shifted.after].entries()) {
        assert.deepEqual(side.bytes,direct[i].bytes);
        assert.deepEqual(side.packets,direct[i].packets);
        assert.equal(side.timing[lead][1].startFrame,25500);
        assert.notDeepEqual(side.packets.get(lead),base[i].packets.get(lead));
        for (const id of [middle,lower]) assert.deepEqual(side.packets.get(id),base[i].packets.get(id));
      }
      assert.deepEqual(shifted.pcm,renderTransition(native,direct[0].folder,direct[1].folder,shifted.request).pcm);
      const folder=join(dir,"boundary"),wav=join(dir,"boundary.wav"),pins=shifted.save(folder);
      const info=JSON.parse(execFileSync(python,["-I","-B","-X","utf8",file("clap/receive_transition.py"),
        "--open-mix",folder,pins.requestSha256,pins.pinsSha256,wav],{encoding:"utf8",windowsHide:true}));
      assert.deepEqual(readFileSync(wav).subarray(58),shifted.pcm);
      const saved=name=>readFileSync(join(folder,name+".json"));
      controller.selectRevision(saved("request"),info,saved("before"),saved("after"),shifted.pcm);
      const pending=controller.connect(hello,11);
      assert.deepEqual(pending.accept(native,exchange(pending.requests)).pcm,shifted.pcm);
      const back=await edit(13,{...move,currentFrame:25500,toFrame:24750});
      assert.deepEqual(back.pcm,original.pcm);
      const reset=await edit(17,{...move,currentFrame:25500,toFrame:24000});
      for (const side of [reset.before,reset.after]) {
        assert.deepEqual(JSON.parse(side.bytes).boundaryMoves,[]);
        assert.equal(side.timing[lead][1].startFrame,24000);
      }
      assert.equal(hash(raw),sourceSha256);
      const clean=join(dir,"boundary-reset"),cleanPins=reset.save(clean);
      const cleanInfo=JSON.parse(execFileSync(python,["-I","-B","-X","utf8",file("clap/receive_transition.py"),
        "--open-mix",clean,cleanPins.requestSha256,cleanPins.pinsSha256,join(dir,"reset-boundary.wav")],
        {encoding:"utf8",windowsHide:true}));
      const read=name=>readFileSync(join(clean,name+".json"));
      controller.selectRevision(read("request"),cleanInfo,read("before"),read("after"),reset.pcm);
      const reopened=controller.connect(hello,21);
      reopened.accept(native,exchange(reopened.requests));
      const added=await edit(23,{...move,currentFrame:24000});
      assert.deepEqual(added.pcm,shifted.pcm);
      for (const key of ["before","after"]) {
        assert.deepEqual(added[key].packets,shifted[key].packets);
        assert.deepEqual(added[key].timing,shifted[key].timing);
        assert.equal(JSON.parse(added[key].bytes).pitchEdit.points.length,3);
      }
      console.log("PASS new boundary after reset and reopen, 3 active pitch overrides, original mix recovered");
      console.log("PASS boundary 24750→25500, 6 direct stems, 4 retained, Python WAV, reopen, undo, reset, 4 refusals");
      break probe;
    }
    const change=(id,at,currentCents,cents)=>({voiceId:"voice."+id,clipId:"clip."+id,
      noteId:id+".a",curveId:"curve."+id,at,currentCents,cents});
    const changes=[change("lead",0,0,-32),change("middle",480,27,-73),change("lead",960,100,35)];
    const preview=(edits,worker)=>controller.previewPitch(hello,7,edits,native,worker);
    for (const row of [change("lead",480,50,15),change("lead",0,15,20)]) {
      await assert.rejects(preview([row],()=>assert.fail("invalid point dispatched")),/stale or unknown/);
    }
    const result=await preview(changes,exchange);
    const fresh=renderPair([candidate,incoming].map(c=>{
      const copy=structuredClone(c),points=copy.eventPlan.pitchEdit.points;
      points[1].cents=-73;
      for (const {currentCents,...point} of [changes[0],changes[2]])
        points.push({...point,expectedCents:currentCents});
      return copy;
    }));
    for (const [i,side] of [result.before,result.after].entries()) {
      const points=JSON.parse(side.bytes).pitchReceipt.points;
      assert.deepEqual(points.map(p=>[p.songTick,p.pointFrame,p.interpolation]),[
        [1440,36000,"step"],[1440,36000,"step"],[960,24000,"linear"],[1920,60000,"linear"]]);
      assert.deepEqual(side.bytes,fresh[i].bytes);
      assert.deepEqual(side.packets,fresh[i].packets);
      assert.deepEqual(side.packets.get(lower),base[i].packets.get(lower));
      for (const id of [lead,middle]) assert.notDeepEqual(side.packets.get(id),base[i].packets.get(id));
    }
    const render=job=>renderTransition(native,fresh[0].folder,fresh[1].folder,job).pcm;
    assert.deepEqual(result.pcm,render(result.request));
    assert.notDeepEqual(result.pcm,original.pcm);
    for (const at of [24000,36000,60000]) {
      const cut=render({...result.request,first:at-128,frames:257});
      assert.deepEqual(cut,result.pcm.subarray((at-start-128)*4,(at-start+129)*4));
    }
    const folder=join(dir,"saved-tempo"),wav=join(dir,"tempo.wav");
    const pins=result.save(folder);
    const placement=JSON.parse(execFileSync(python,["-I","-B","-X","utf8",file("clap/receive_transition.py"),
      "--open-mix",folder,pins.requestSha256,pins.pinsSha256,wav],{encoding:"utf8",windowsHide:true}));
    assert.equal(placement.first,start);
    assert.equal(placement.frames,frames);
    assert.deepEqual(readFileSync(wav).subarray(58),result.pcm);
    const reset=(id,at,currentCents)=>{
      const {cents,...row}=change(id,at,currentCents,0);
      return {...row,reset:true};
    };
    const restore=async (preview,location,info,ticket)=>{
      const saved=name=>readFileSync(join(location,name+".json"));
      controller.selectRevision(saved("request"),info,saved("before"),saved("after"),preview.pcm);
      const pending=controller.connect(hello,ticket);
      const session=pending.accept(native,exchange(pending.requests));
      assert.deepEqual(session.pcm,preview.pcm);
    };
    await restore(result,folder,placement,11);
    const never=()=>assert.fail("invalid reset dispatched");
    for (const row of [reset("lead",0,0),{...reset("lead",0,-32),cents:0},
      {...reset("lead",0,-32),reset:false},change("lead",0,-32,null)]) {
      await assert.rejects(controller.previewPitch(hello,13,[row],native,never),/stale or unknown|invalid pitch/);
    }
    const removeLead=[reset("lead",0,-32),reset("lead",960,35)];
    const partial=await controller.previewPitch(hello,13,removeLead,native,exchange);
    for (const [i,side] of ["before","after"].entries()) {
      const state=JSON.parse(partial[side].bytes);
      assert.equal(state.format,"offline-cast-state/5");
      assert.deepEqual(state.pitchEdit.points.map(p=>p.cents),[-20,-73]);
      assert.deepEqual(partial[side].packets.get(lead),base[i].packets.get(lead));
      for (const id of [middle,lower]) assert.deepEqual(partial[side].packets.get(id),result[side].packets.get(id));
    }
    const cleared=await controller.previewPitch(hello,17,
      [...removeLead,reset("lower",480,-20),reset("middle",480,-73)],native,exchange);
    const direct=renderPair([candidate,incoming].map(c=>{
      const copy=structuredClone(c);
      delete copy.eventPlan.pitchEdit;
      return copy;
    }));
    for (const [i,side] of [cleared.before,cleared.after].entries()) {
      const state=JSON.parse(side.bytes);
      assert.equal(state.format,"offline-cast-state/4");
      assert.ok(!("pitchEdit" in state) && !("pitchReceipt" in state));
      assert.deepEqual(side.bytes,direct[i].bytes);
      assert.deepEqual(side.packets,direct[i].packets);
    }
    for (const key of ["before","after"]) {
      const timing=result[key].timing;
      assert.deepEqual(partial[key].timing,timing);
      assert.deepEqual(cleared[key].timing,timing);
      const [s,vowel]=timing[lead];
      assert.deepEqual([s.eventId,s.startFrame,s.endFrame,vowel.eventId,vowel.startFrame],
        ["s.lead",21000,24750,"a.lead",24750]);
    }
    const baseline=renderTransition(native,direct[0].folder,direct[1].folder,cleared.request);
    assert.deepEqual(cleared.pcm,baseline.pcm);
    assert.notDeepEqual(cleared.pcm,result.pcm);
    const resetDir=join(dir,"reset"),resetWav=join(dir,"reset.wav");
    const resetPins=cleared.save(resetDir);
    const resetInfo=JSON.parse(execFileSync(python,["-I","-B","-X","utf8",file("clap/receive_transition.py"),
      "--open-mix",resetDir,resetPins.requestSha256,resetPins.pinsSha256,resetWav],{encoding:"utf8",windowsHide:true}));
    assert.deepEqual(readFileSync(resetWav).subarray(58),baseline.pcm);
    await restore(cleared,resetDir,resetInfo,21);
    await assert.rejects(controller.previewPitch(hello,23,[reset("lead",0,0)],native,never),/no pitch override/);
    const reapplied=await controller.previewPitch(hello,23,
      [change("lower",480,100,-20),change("middle",480,100,27)],native,exchange);
    assert.deepEqual(reapplied.pcm,original.pcm);
    // Re-entered points can have a different JSON key order. Check the
    // original musical state and bind the new receipt to its own exact bytes.
    const folders=[reapplied.before,reapplied.after].map((side,i)=>{
      assert.deepEqual(JSON.parse(side.bytes),JSON.parse(base[i].bytes));
      assert.deepEqual(side.packets,base[i].packets);
      assert.equal(hash(side.bytes),side.sha256);
      const path=mkdtempSync(join(dir,"reapplied-"));
      writeFileSync(join(path,"state.json"),side.bytes);
      writeFileSync(join(path,"voices.json"),JSON.stringify(ids));
      ids.forEach((id,j)=>writeFileSync(join(path,j+".pcm"),side.packets.get(id)));
      return path;
    });
    const checked=renderTransition(native,...folders,reapplied.request);
    assert.deepEqual(reapplied.receipt,checked.receipt);
    assert.deepEqual(checked.pcm,original.pcm);
    for (const key of ["before","after"]) assert.deepEqual(reapplied[key].timing,result[key].timing);
    let round=0;
    await assert.rejects(controller.previewPitch(hello,27,[change("lower",480,100,-20)],native,jobs=>{
      const replies=exchange(jobs);
      if (++round===2) replies[1].voices[lead].events[0].noteOffsetFrames++;
      return replies;
    }),/changed phoneme timing/);
    assert.equal(round,2);
    console.log("PASS s.lead 21000..24750, both casts through reset/reopen, one-frame drift refused");
    console.log("PASS partial 2 and full 4 resets, /5 to /4, 6 exact stems, Python WAV, live reopen and /5 re-edit, 5 refusals");
    assert.equal(hash(raw),sourceSha256);
    console.log("PASS 120→60 BPM 3 edits, ticks 960/1440/1920 at frames 24000/36000/60000, 3 exact seeks, 42000-frame Python WAV, 2 refusals");
    break probe;
  }
  const [,report]=run([candidate]);
  assert.ok(!report.error,report.error);
  const take=prepareReviewedCast(candidate,report,ids,2,34000,6000);
  const [,reply]=run([take.request]);
  const reference=take.accept(reply);
  assert.equal(new Set([...reference.values()].map(hash)).size,3);
  if (native) {
    const plain={...take.request,ticket:3};
    delete plain.eventPlan;
    delete plain.castReview;
    const [,priorReply]=run([plain]);
    const prior=receiveCast(plain,priorReply,ids);
    for (const id of ids) {
      writeFileSync(join(dir,"prior-"+id.slice(6)),prior.get(id));
      writeFileSync(join(dir,"region-"+id.slice(6)),reference.get(id));
    }
    execFileSync(join(native,"host.exe"),[join(native,"voice.clap"),"--trio-handoff",dir],
      {stdio:"inherit",windowsHide:true,timeout:30000});
    console.log("PASS /5 unchanged lead, both chorus pitch edits, 9 trio handoffs");
    // Resolve the new singer through host selection and a fresh review. Only
    // submit a single replacement after verifying the other two whole stems.
    const changed=structuredClone(candidate);
    changed.cast.voices[middle]={route:"alto",binding:hello.routes.alto};
    const [,review]=run([changed]);
    assert.ok(!review.error,review.error);
    const switched=prepareReviewedCast(changed,review,ids,2,34000,6000);
    const [,answer]=run([switched.request]);
    const third=switched.accept(answer);
    for (const id of [lead,lower]) assert.deepEqual(third.get(id),reference.get(id));
    assert.notDeepEqual(third.get(middle),reference.get(middle));
    assert.notEqual(reply.voices[middle].requestId,answer.voices[middle].requestId);
    assert.notDeepEqual(candidate.cast.voices[middle].binding,changed.cast.voices[middle].binding);
    const outgoing=saveReviewedCastState(take.request,reply,ids);
    const incoming=saveReviewedCastState(switched.request,answer,ids);
    const saveDirectory=(state,packets)=>{
      const folder=mkdtempSync(join(dir,"approved-"));
      const order=JSON.parse(state.bytes).voiceOrder;
      writeFileSync(join(folder,"state.json"),state.bytes);
      writeFileSync(join(folder,"voices.json"),JSON.stringify(order));
      order.forEach((id,i)=>writeFileSync(join(folder,i+".pcm"),packets.get(id)));
      return folder;
    };
    const reversed=saveReviewedCastState(switched.request,answer,ids.slice().reverse());
    const launch=selected=>launchBankWorker([...args.slice(0,args.length-registration.length),...selected]);
    const bound={hello,banks,registration,exchange:run,launch,before:outgoing,after:reversed,beforeDir:saveDirectory(outgoing,reference),
      afterDir:saveDirectory(reversed,third)};
    if (process.argv[4]==="--pitch-only") {
      const request={format:"offline-gain-transition/1",beforeSha256:outgoing.sha256,afterSha256:reversed.sha256,
        voiceOrder:[lead,middle,lower],voiceId:middle,rateHz:48000,block:128,
        first:34000,frames:6000,start48:36001,length48:257,
        gains:Object.fromEntries(ids.map(id=>[id,[[0,0.25]]]))};
      const original=renderTransition(native,bound.beforeDir,bound.afterDir,request);
      const bytes=Buffer.from(JSON.stringify(request));
      const control=createTransitionRecallController(bytes,{...original.receipt,requestSha256:hash(bytes)},
        outgoing.bytes,reversed.bytes,raw);
      const connection=control.connect(hello,3);
      const exchange=jobs=>run(jobs).slice(1);
      const editor=connection.accept(native,exchange(connection.requests));
      const change={voiceId:middle,clipId:"clip.middle",noteId:"middle.a",curveId:"curve.middle",
        at:480,currentCents:27,cents:-73};
      const preview=(ticket,points,send=exchange)=>control.previewPitch(hello,ticket,points,native,send);
      const never=()=>assert.fail("invalid edit reached worker");
      await assert.rejects(preview(5,[{...change,currentCents:100}],never),/stale or unknown/);
      await assert.rejects(preview(5,[change,change],never),/invalid pitch/);
      await assert.rejects(preview(5,[{...change,cents:2401}],never),/invalid pitch/);
      const result=await preview(5,[change]);
      assert.notDeepEqual(result.pcm,original.pcm);
      const expected=[];
      for (const [side,base,order,old] of [["before",candidate,ids,reference],
        ["after",changed,ids.slice().reverse(),third]]) {
        const fresh=structuredClone(base);
        fresh.eventPlan.pitchEdit.points[1].cents=-73;
        const [review]=exchange([fresh]);
        const take=prepareReviewedCast(fresh,review,order,2,34000,6000);
        const [reply]=exchange([take.request]);
        const packets=take.accept(reply);
        const saved=saveReviewedCastState(take.request,reply,order);
        assert.deepEqual(result[side].bytes,saved.bytes);
        assert.deepEqual(result[side].packets,packets);
        assert.deepEqual(JSON.parse(saved.bytes).cast,base.cast);
        for (const id of [lead,lower]) assert.deepEqual(packets.get(id),old.get(id));
        assert.notDeepEqual(packets.get(middle),old.get(middle));
        expected.push(saveDirectory(saved,packets));
      }
      const direct=renderTransition(native,...expected,result.request);
      assert.deepEqual(result.pcm,direct.pcm);
      assert.deepEqual(result.receipt,direct.receipt);
      assert.deepEqual(editor.render({}).pcm,original.pcm);
      await assert.rejects(preview(5,[change],never),/fresh pitch tickets/);
      await assert.rejects(preview(9,[change],jobs=>exchange(jobs).reverse()),/invalid pronunciation preflight/);
      assert.equal(control.mode,"editable");
      const lowerChange={voiceId:lower,clipId:"clip.lower",noteId:"lower.a",curveId:"curve.lower",
        at:480,currentCents:-20,cents:80};
      const simultaneous=await preview(13,[lowerChange,change]);
      const folder=join(dir,"pitch-pair");
      assert.throws(()=>result.save(folder),/stale pitch preview/);
      assert.ok(!existsSync(folder));
      for (const [side,old] of [["before",reference],["after",third]]) {
        const group=simultaneous[side];
        assert.deepEqual(group.packets.get(lead),old.get(lead));
        assert.deepEqual(group.packets.get(middle),result[side].packets.get(middle));
        assert.notDeepEqual(group.packets.get(lower),old.get(lower));
        const state=JSON.parse(group.bytes);
        assert.deepEqual(state.pitchEdit.points.map(p=>p.cents),[80,-73]);
        assert.deepEqual(state.pitchReceipt.points.map(p=>p.pointFrame),[36000,36000]);
      }
      assert.notDeepEqual(simultaneous.pcm,result.pcm);
      simultaneous.pcm[0]^=1;
      assert.throws(()=>simultaneous.save(folder),/preview PCM changed/);
      assert.ok(!existsSync(folder));
      simultaneous.pcm[0]^=1;
      const approved=simultaneous.save(folder);
      assert.throws(()=>simultaneous.save(folder),e=>e.code==="EEXIST");
      const wav=join(dir,"accepted.wav");
      const open=(requestPin,pinsPin)=>JSON.parse(execFileSync(python,["-I","-B","-X","utf8",
        file("clap/receive_transition.py"),"--open-mix",folder,requestPin,pinsPin,wav],
        {encoding:"utf8",windowsHide:true,stdio:"pipe",timeout:30000}));
      for (const pins of [[sourceSha256,approved.pinsSha256],[approved.requestSha256,sourceSha256]]) {
        assert.throws(()=>open(...pins),e=>e.status===1 && /digest mismatch/.test(e.stderr));
        assert.ok(!existsSync(wav));
      }
      const stored=join(folder,"0.f32le"),broken=Buffer.from(simultaneous.pcm);
      broken[broken.length-1]^=1;
      writeFileSync(stored,broken);
      assert.throws(()=>open(approved.requestSha256,approved.pinsSha256),
        e=>e.status===1 && /PCM length or digest mismatch/.test(e.stderr));
      assert.ok(!existsSync(wav));
      writeFileSync(stored,simultaneous.pcm);
      const placement=open(approved.requestSha256,approved.pinsSha256);
      const audio=readFileSync(wav).subarray(58);
      assert.deepEqual(audio,simultaneous.pcm);
      assert.equal(placement.pcmSha256,approved.pcmSha256);
      const saved=name=>readFileSync(join(folder,name+".json"));
      const reopened=createTransitionRecallController(saved("request"),placement,saved("before"),saved("after"),raw);
      const connection2=reopened.connect(hello,1);
      const restored=connection2.accept(native,exchange(connection2.requests));
      assert.deepEqual(restored.pcm,audio);
      const reverted=await reopened.previewPitch(hello,3,[{...lowerChange,currentCents:80,cents:-20}],native,exchange);
      assert.deepEqual(reverted.pcm,result.pcm);
      assert.deepEqual(reverted.receipt,result.receipt);
      console.log("PASS 2 simultaneous chorus pitch edits, 2 retained leads, Python WAV exact, live recall and one-point revert exact, 6 save/open refusals");
      let finish;
      const pending=preview(17,[change],()=>new Promise(resolve=>{finish=resolve;}));
      control.disconnect();
      finish([]);
      await assert.rejects(pending,/stale pitch preview/);
      assert.equal(hash(raw),sourceSha256);
      console.log("PASS 48 kHz 3 voices: mid/alto 27 to -73 cents, 4 retained stems, fresh states and CLAP bus exact, 6 refusals");
      break probe;
    }
    const alternate=structuredClone(candidate);
    alternate.cast.voices[middle]={route:"extended",binding:hello.routes.extended};
    const [,checked]=run([alternate]);
    assert.ok(!checked.error,checked.error);
    const other=prepareReviewedCast(alternate,checked,ids,2,34000,6000);
    const [,otherReply]=run([other.request]);
    const newPackets=other.accept(otherReply);
    bound.alternate=saveReviewedCastState(other.request,otherReply,ids);
    bound.alternateDir=saveDirectory(bound.alternate,newPackets);
    const bind=entries=>bindIncomingReports(incoming.bytes,incoming.sha256,entries);
    let stale;
    for (const order of [[lead,middle],[middle,lead],[lead,lower,middle],[middle,lead,lower],[lower,middle,lead]]) {
      const entries=order.map(id=>[id,third.get(id)]);
      const binding=bind(entries),slot=order.indexOf(middle);
      const where=mkdtempSync(join(dir,"reports-"));
      entries.forEach(([id],i)=>writeFileSync(join(where,i+".pcm"),reference.get(id)));
      writeFileSync(join(where,"replacement.pcm"),entries[slot][1]);
      await checkGainBus(where,order,reference);
      await checkGainBus(where,order,reference,third.get(middle),bound);
      entries.reverse(); // a later UI reorder must not move the failed singer
      const lines=execFileSync(join(native,"host.exe"),[join(native,"voice.clap"),"--report-singer",
        where,String(order.length),String(slot),binding.runId],
        {encoding:"utf8",windowsHide:true,timeout:30000}).trim().split(/\r?\n/).map(line=>JSON.parse(line));
      assert.equal(lines.length,9);
      for (const [i,line] of lines.entries()) {
        const r=binding.resolve(line),hz=[44100,48000,96000][Math.floor(i/3)];
        assert.equal(r.voiceId,middle);
        assert.equal(r.voice,order.indexOf(middle));
        assert.equal(r.packetSha256,hash(third.get(middle)));
        assert.equal(r.requestId,answer.voices[middle].requestId);
        assert.equal(r.rateHz,hz);
        assert.equal(r.first,Math.floor(36000*hz/48000)+1);
        assert.equal(r.first+r.frames,Math.floor(36064*hz/48000)+1);
        assert.equal(r.sample,i%3 ? r.first+r.frames-1 : -1);
        assert.equal(r.issue,i%3 ? "invalid_sample" : "process_failed");
      }
      const before={...outgoing,orderedPackets:order.map(id=>[id,reference.get(id)])};
      const after={...incoming,orderedPackets:order.map(id=>[id,third.get(id)])};
      const pair=bindTransitionReports(before,after);
      const both=execFileSync(join(native,"host.exe"),[join(native,"voice.clap"),"--report-transition",
        where,String(order.length),String(slot),pair.runId],
        {encoding:"utf8",windowsHide:true,timeout:30000}).trim().split(/\r?\n/).map(line=>JSON.parse(line));
      assert.equal(both.length,18);
      assert.notEqual(pair.runId,binding.runId);
      assert.throws(()=>binding.resolve(both[0]),/wrong run/);
      assert.throws(()=>pair.resolve({...both[1],runId:binding.runId}),/wrong run/);
      before.orderedPackets.reverse();
      after.orderedPackets.reverse();
      for (const [i,line] of both.entries()) {
        const old=i%2===1, expected=old ? outgoing : incoming;
        const r=pair.resolve(line);
        assert.equal(r.voiceId,middle);
        assert.equal(r.source,old?"outgoing":"incoming");
        assert.equal(r.stateSha256,expected.sha256);
        assert.equal(r.requestId,(old?reply:answer).voices[middle].requestId);
        assert.equal(r.packetSha256,hash((old?reference:third).get(middle)));
        assert.deepEqual(r.singer,(old?candidate:changed).cast.voices[middle]);
        const original=lines[Math.floor(i/2)];
        for (const key of ["first","frames","sample","issue","rateHz","voice"])
          assert.equal(r[key],original[key]);
        r.singer.route="edited";
        assert.equal(pair.resolve(line).singer.route,old?"mid":"alto");
      }
      assert.throws(()=>pair.resolve(lines[0]),/wrong run/);
      assert.throws(()=>pair.resolve({...both[0],source:"mix"}),/wrong run/);
      assert.throws(()=>pair.resolve({...both[0],source:"retained"}),/wrong run/);
      assert.throws(()=>bindTransitionReports(before,{...after,orderedPackets:after.orderedPackets.slice().reverse()}),/incompatible/);
      assert.throws(()=>bindTransitionReports({...before,orderedPackets:after.orderedPackets},after),/packet mismatch/);
      assert.throws(()=>bindTransitionReports(before,{...after,sha256:before.sha256}),/unapproved/);
      const busLines=execFileSync(join(native,"host.exe"),[join(native,"voice.clap"),"--report-bus",
        where,String(order.length),String(slot),pair.runId],
        {encoding:"utf8",windowsHide:true,timeout:30000}).trim().split(/\r?\n/).map(line=>JSON.parse(line));
      assert.equal(busLines.length,3);
      for (const [i,row] of busLines.entries()) {
        const r=pair.resolveMix(row),hz=[44100,48000,96000][i];
        assert.equal(r.source,"bus");
        assert.deepEqual(r.voiceIds,order);
        assert.equal(r.rateHz,hz);
        assert.equal(r.first,Math.floor(36000*hz/48000)+1);
        assert.equal(r.frames,Math.floor(36064*hz/48000)+1-r.first);
        assert.equal(r.sample,r.first+Math.floor(r.frames/2));
        assert.equal(r.outgoingStateSha256,outgoing.sha256);
        assert.equal(r.incomingStateSha256,incoming.sha256);
        for (const key of ["singer","requestId","voiceId","packetSha256"]) assert.ok(!(key in r));
        assert.throws(()=>pair.resolve(row),/wrong run/);
        for (const patch of [{voice:slot},{voiceCount:1},{issue:"process_failed"},
                             {sample:r.first+r.frames},{runId:binding.runId},{source:"incoming"}])
          assert.throws(()=>pair.resolveMix({...row,...patch}),/playback:/);
        // Synthetic per-voice crossfade report, separate from the native bus probe.
        const mix=pair.resolveMix({...row,source:"mix",voice:slot});
        assert.deepEqual(mix.voiceIds,[middle]);
        assert.ok(!("singer" in mix));
      }
      if (stale) assert.throws(()=>binding.resolve(stale),/wrong run/);
      stale=lines[1];
      assert.throws(()=>bind(entries).resolve(stale),/wrong run/);
      // Independent routing check for every other incoming slot in this run.
      order.forEach((id,voice)=>{
        const mapped=binding.resolve({...stale,voice});
        assert.equal(mapped.voiceId,id);
        assert.equal(mapped.requestId,answer.voices[id].requestId);
      });
      for (const patch of [{voice:-1},{voice:order.length},{voice:0.5},{voiceCount:1},{source:"outgoing"},{first:0},
                           {sample:stale.first+stale.frames},{issue:"unknown"},{frames:513}])
        assert.throws(()=>binding.resolve({...stale,...patch}),/playback:/);
    }
    assert.throws(()=>bind([[middle,third.get(middle)],[middle,third.get(middle)]]),/invalid order/);
    assert.throws(()=>bind([[middle,reference.get(middle)],[lead,third.get(lead)]]),/packet mismatch/);
    console.log("PASS 45 native reports mapped to voice.middle in five player orders, stale and mismatched inputs refused");
    console.log("PASS 90 native transition reports: same voice and frame, distinct mid/alto assignments, packets and requests");
    console.log("PASS 15 native mono bus failures silenced and recovered, 15 synthetic per-voice mixes, no singer attribution");
    console.log("PASS 45 continuous gain renders and 15 seeks byte exact, six invalid requests rejected");
    console.log("PASS gain with singer change: 45 continuous, 60 seeks exact and six refusals");
    console.log("PASS 15 ID-bound CLI seeks, reversed archive order, 10 refusals and no overwrite");
    console.log("PASS independent Python receiver: 15 pinned WAV placements plus fractional gains, 11 refusals");
    console.log("PASS 15 six-part WAV joins equal full renders and independent samples, 11 receiver and 5 sender refusals before output");
    console.log("PASS 15 gain edits joined equal cold renders, no-op without host, six refusals");
    console.log("PASS 4 singer revision changes during exchange/close, stale results discarded, latest PCM and fade exact");
    console.log("PASS 2 launch swaps refused, 2 missing-bank fallbacks, 2 stale launches closed, latest mix editable");
    console.log("PASS 2 host bank relocations, partial then full, exact gain edits, 8 invalid selections refused");
    console.log("PASS 2 multi-bank reopens, 4 uses grouped into 2 banks, partial restore and exact live gain edit");
    console.log("PASS 2 post-request bank swaps and 2 mixed missing/mismatched pairs refused with side and voice IDs");
    console.log("PASS 2 post-request bank losses, before/after diagnosed, same-worker retry and edit exact");
    console.log("PASS 6 physical bank removals, wrong-file refusals and reconnects, stale sessions rejected");
    console.log("PASS 6 stored reopens, route/model mismatch retained audio, 6 worker recalls and fade edits exact");
    console.log("PASS 6 history branches, new redo matches fresh PCM, 12 retired redo refusals, 5 branch refusals");
    console.log("PASS 24 archived undo/redo WAV restores byte exact, 8 history refusals");
    console.log("PASS 6 gain/singer/fade chains and batches match fresh mixes, stale pins and block changes refused");
    console.log("PASS 12 singer edits and 18 fade edits joined equal cold renders, fade no-op and three refusals");
    if (reportsOnly) break probe;
    writeFileSync(join(dir,"singer-middle"),third.get(middle));
    execFileSync(join(native,"host.exe"),[join(native,"voice.clap"),"--trio-sequence",dir],
      {stdio:"inherit",windowsHide:true,timeout:30000});
    console.log("PASS re-reviewed middle singer, two unchanged voices and 5 scheduled slots");
  }
  const state=saveReviewedCastState(take.request,reply,ids);
  writeFileSync(session,state.bytes);
  const approved=execFileSync(process.execPath,[file("bake_preview.mjs"),python,source,session,
    state.sha256,project,...registration],{encoding:"utf8",windowsHide:true,timeout:200000}).trim();
  const handle=openStoredCast(state.bytes,state.sha256,project,approved);
  if (interruptRecovery) {
    const destination=createWindowDestination(), workers=[],gates=[];
    async function connect({missing=false,exitAt=0,hold=0}={}) {
      const child=spawn(python,["-I","-B","-X","utf8",file("check_exit_worker.py"),
        ...(exitAt?["--exit-ticket",String(exitAt)]:["--count-renders"]),
        "--trace-archive",project,approved,
        ...registration.map(v=>missing && v===banks.get(lower)?v+".absent":v)],
        {windowsHide:true,stdio:["pipe","pipe","pipe"]});
      const exit=once(child,"close").then(([code])=>code);
      const worker=await openWindowWorker(child,60000);
      workers.push(worker);
      const entered=Promise.withResolvers(),release=Promise.withResolvers(),sent=[];
      gates.push(release);
      return {...worker,exit,sent,entered:entered.promise,release:release.resolve,
        async exchange(q) {
          sent.push(q.ticket);
          if (q.ticket!==hold) return worker.exchange(q);
          if (exitAt) {
            // Hold the terminal transport error until cancel() has settled.
            try {
              return await worker.exchange(q);
            } catch (error) {
              entered.resolve();
              await release.promise;
              throw error;
            }
          }
          const reply=await worker.exchange(q);
          assert.ok(reply.voices && !reply.error);
          entered.resolve();
          await release.promise;
          return reply;
        }};
    }
    const waitHeld=(w,op)=>Promise.race([w.entered,op.then(()=>assert.fail("request not held"))]);
    try {
      const original=await connect({exitAt:3,hold:3});
      const player=destination.replace({handle,pin:state.sha256,approved,score:raw,
        hello:original.hello,host:{...original,storedVoiceIds:[lower]}});
      const first=await player.render(48000,34000,[3000,3000]);
      assert.ok(first.publish(result=>assert.deepEqual(result.packets,reference)));
      const aborted=player.render(48000,35000,[100]);
      await waitHeld(original,aborted);
      player.cancel();
      assert.equal(await aborted,null);
      original.release();
      // Let the terminal response drain after cancellation, with no queued request.
      await new Promise(resolve=>setImmediate(resolve));
      const exited=await original.exit;
      assert.equal(exited,23);
      const missing=await connect({missing:true,hold:1});
      const recovering=player.recover(missing);
      await waitHeld(missing,recovering);
      const queued=player.render(48000,35000,[128]);
      const latest=player.renderRanges(48000,[{startFrame:36000,frameCount:257}]);
      assert.equal(await recovering,null);
      assert.equal(await queued,null);
      assert.deepEqual(missing.sent,[1]);
      missing.release();
      await assert.rejects(latest,error=>{
        assert.match(error.message,/bank loss on recovery requires opt-in/);
        assert.deepEqual(error.diagnostics,[{code:"bank-loss-opt-in-required",voiceId:lower,route:"alto"}]);
        return true;
      });
      assert.deepEqual(missing.sent,[1,2]);
      const deferred=await connect({hold:2});
      const retry=player.recover(deferred);
      await waitHeld(deferred,retry);
      player.cancel();
      assert.equal(await retry,null);
      const healthy=await connect({hold:1});
      const resumed=player.recover(healthy);
      await waitHeld(healthy,resumed);
      const seek=player.render(48000,36111,[257]);
      assert.equal(await resumed,null);
      deferred.release();
      healthy.release();
      const current=await seek;
      assert.ok(current.publish(result=>{
        assert.deepEqual(result.packets,handle.read(48000,36111,257).packets);
        assert.equal(result.windows[0].receipt.ticket,2);
      }));
      const next=await player.reclock(96000,512);
      assert.ok(next.publish(result=>{
        assert.deepEqual(result.transport,{rateHz:96000,startFrame:72222,frameCount:514});
        assert.deepEqual(result.packets,handle.read(96000,72222,514).packets);
      }));
      assert.deepEqual(healthy.sent,[1,2,3,4]);
      // A late cancel on a retired player must not invalidate the new output.
      const replacement=destination.replace({handle,pin:state.sha256,approved,score:raw,
        hello:healthy.hello,host:healthy});
      const fresh=await replacement.render(48000,34000,[6000]);
      player.cancel();
      assert.equal(await player.recover(original),null);
      assert.equal(fresh.publish(result=>assert.deepEqual(result.packets,reference)),true);
      await assert.rejects(replacement.recover(original),/no published seek/);
      console.log("PASS cancelled loss, superseded bank refusal, second fragment cancellation, 257f seek and 514f reclock");

      // The same loss is allowed only with both permissions on the original host.
      const primary=await connect({exitAt:2});
      const allowed=destination.replace({handle,pin:state.sha256,approved,score:raw,
        hello:primary.hello,host:{...primary,storedVoiceIds:[lower],retryOnBankLoss:true}});
      const transition=(from,to)=>[{voiceId:lower,route:"alto",from,to}];
      function checkSources(report,stored,changes) {
        assert.equal(report.stateSha256,state.sha256);
        assert.equal(report.storedProjectSha256,stored?approved:null);
        assert.deepEqual(report.voices,ids.map(voiceId=>({voiceId,route:voices[voiceId].route,
          source:stored && voiceId===lower?"stored":"local"})));
        assert.deepEqual(report.changes,changes);
      }
      const before=await allowed.render(48000,34000,[6000]);
      assert.ok(before.publishWithSources((result,report)=>{
        assert.deepEqual(result.packets,reference);
        checkSources(report,false,[]);
      }));
      assert.equal(before.publish(assert.fail),false);
      await assert.rejects(allowed.render(48000,35000,[128]),{code:"OSTF_TRANSPORT_LOST"});
      const fallback=await connect({missing:true,hold:1});
      const restart=allowed.recover(fallback);
      await waitHeld(fallback,restart);
      const selected=[{startFrame:34001,frameCount:7},{startFrame:39990,frameCount:8}];
      const incoming=allowed.renderRanges(48000,selected);
      assert.equal(await restart,null);
      fallback.release();
      const failed=await incoming;
      assert.throws(()=>failed.publishWithSources((groups,report)=>{
        checkSources(report,true,transition("local","stored"));
        throw Error("consumer declined");
      }),/consumer declined/);
      const recovered=await allowed.renderRanges(48000,selected);
      assert.ok(recovered.publishWithSources((groups,report)=>{
        checkSources(report,true,transition("local","stored"));
        for (const [i,part] of groups.entries()) {
          const {startFrame,frameCount}=selected[i];
          assert.deepEqual(part.packets,handle.read(48000,startFrame,frameCount).packets);
        }
        report.voices.length=0;
        report.changes[0].to="local";
      }));
      assert.equal(recovered.publishWithSources(assert.fail),false);
      const nativeOutput=result=>renderReclock(process.argv[4],result,{
        handle,bytes:state.bytes,pin:state.sha256,approved,storedVoiceIds:[lower],rateHz:44100,startFrame:31238,frameCount:5512
      });
      let storedOutput;
      const steady=await allowed.reclock(44100,2048);
      assert.ok(steady.publishWithSources((result,report)=>{
        checkSources(report,true,[]);
        assert.equal(result.windows.length,3);
        if (process.argv[4]) storedOutput=nativeOutput(result);
      }));
      const lowerFile=banks.get(lower);
      writeFileSync(lowerFile+".absent",readFileSync(lowerFile),{flag:"wx"});
      const back=await allowed.render(48000,34000,[3000,3000]);
      assert.ok(back.publishWithSources((result,report)=>{
        checkSources(report,false,transition("stored","local"));
        assert.deepEqual(result.packets,reference);
      }));
      if (process.argv[4]) {
        const local=await allowed.reclock(44100,2048);
        assert.ok(local.publishWithSources((result,report)=>{
          checkSources(report,false,[]);
          assert.equal(storedOutput.frameCount,5512);
          assert.deepEqual(nativeOutput(result),storedOutput);
        }));
        console.log("PASS 44.1 kHz CLAP stored vs restored 3 x 5512 identical");
      }
      console.log("PASS explicit lower fallback and return, sparse delivery, rejected consumer and immutable history");
    } finally {
      destination.close();
      for (const gate of gates) gate.resolve();
      await Promise.all(workers.map(w=>w.close()));
    }
    break probe;
  }
  if (swapDestination) {
    const revised=structuredClone(candidate);
    revised.eventPlan.pitchEdit.points[0].cents=65;
    const [,review]=run([revised]);
    const nextTake=prepareReviewedCast(revised,review,ids,2,34000,6000);
    const [,answer]=run([nextTake.request]);
    const expected=nextTake.accept(answer);
    assert.notDeepEqual(expected.get(lower),reference.get(lower));
    for (const id of [lead,middle]) assert.deepEqual(expected.get(id),reference.get(id));
    const next=saveReviewedCastState(nextTake.request,answer,ids);
    const nextFile=join(dir,"next.json"),nextProject=join(dir,"next.ostfp");
    writeFileSync(nextFile,next.bytes);
    const nextApproval=execFileSync(process.execPath,[file("bake_preview.mjs"),python,source,nextFile,
      next.sha256,nextProject,...registration],{encoding:"utf8",windowsHide:true,timeout:200000}).trim();
    assert.notEqual(nextApproval,approved);
    const nextHandle=openStoredCast(next.bytes,next.sha256,nextProject,nextApproval);
    const destination=createWindowDestination(), children=[];
    const waiting=Promise.withResolvers(),release=Promise.withResolvers();
    async function connect(archive,digest,stored,pin,hold) {
      const child=spawn(python,["-I","-B","-X","utf8",file("check_exit_worker.py"),
        "--count-renders","--trace-archive",archive,digest,
        ...registration.map(v=>v===banks.get(lower)?v+".absent":v)],
        {windowsHide:true,stdio:["pipe","pipe","inherit"]});
      children.push({child,done:once(child,"close"),timer:setTimeout(()=>child.kill(),120000)});
      const lines=createInterface({input:child.stdout})[Symbol.asyncIterator]();
      const read=async()=>JSON.parse((await lines.next()).value);
      const greeting=await read();
      let ticket=0;
      return {handle:stored,pin,approved:digest,score:raw,hello:greeting,host:{
        storedVoiceIds:[lower],nextTicket:()=>++ticket,tickets:()=>ticket,
        async exchange(request) {
          child.stdin.write(JSON.stringify(request)+"\n");
          const reply=await read();
          if (hold && request.ticket===2) {
            waiting.resolve();
            await release.promise;
          }
          return reply;
        }
      }};
    }
    try {
      const old=await connect(project,approved,handle,state.sha256,!sparseTakes);
      const fresh=await connect(nextProject,nextApproval,nextHandle,next.sha256,false);
      const ranges=[{rateHz:48000,startFrame:34000,frameCount:6000}];
      function exportTake(result,report,binding,bytes,selection=ranges) {
        const batch=renderPublishedWindows(process.argv[4],result,report,{
          handle:binding.handle,bytes,pin:binding.pin,approved:binding.approved,storedVoiceIds:[lower],ranges:selection
        });
        const fileSet=writePublishedWindows(dir,batch,report,selection);
        const hostFile=fileSet.directory+".json";
        writeFileSync(hostFile,fileSet.expected,{flag:"wx"});
        const check=(folder=fileSet.directory)=>execFileSync(python,["-B",file("clap/receive_windows.py"),
          hostFile,fileSet.sha256,folder],{stdio:"pipe",encoding:"utf8",timeout:15000,windowsHide:true});
        assert.deepEqual(JSON.parse(check()),selection.map(r=>Object.fromEntries(ids.map(id=>[id,r.frameCount]))));
        return {check,report,batch,hostFile,...fileSet};
      }
      if (sparseTakes) {
        const cases=[];
        for (const [rateHz,firstFrame,frameCount] of [[44100,31238,5512],[96000,68000,11999],[48000,34000,6000]]) {
          const takes=[],spans=[{rateHz,startFrame:rateHz*3/4-129,frameCount:257},
            {rateHz,startFrame:firstFrame+frameCount-670,frameCount:513}];
          const cut=spans[0].startFrame;
          // Three adjacent pieces, a one-frame hole, then a fourth piece.
          const split=[[0,17],[17,128],[145,112],[258,257]].map(([offset,frameCount])=>
            ({rateHz,startFrame:cut+offset,frameCount}));
          let previous;
          for (const [binding,bytes] of [[old,state.bytes],[fresh,next.bytes]]) {
            const player=destination.replace(binding);
            const take={statePin:binding.pin,archivePin:binding.approved};
            const whole=[{rateHz,startFrame:firstFrame,frameCount}];
            const bridge=[{rateHz,startFrame:cut+257,frameCount:1},
                          {rateHz,startFrame:cut+515,frameCount:37}];
            const cancelled=player.prepareRanges(rateHz,whole);
            player.cancel();
            assert.equal(await cancelled.start(),null);
            for (const [label,selection] of [["whole",whole],["partial",spans],["split",split],["repeat",whole],["again",split],["bridge",bridge]]) {
              let pending;
              if (selection!==spans) {
                const obsolete=player.prepareRanges(rateHz,selection);
                const copy=structuredClone(selection);
                const job=player.prepareRanges(rateHz,copy);
                take[label+"Id"]=job.publicationId;
                copy[0].startFrame++;
                assert.deepEqual(job.requestedRanges,selection);
                assert.ok(Object.isFrozen(job.requestedRanges) && job.requestedRanges.every(Object.isFrozen));
                take[label+"Ranges"]=job.requestedRanges;
                assert.equal(await obsolete.start(),null);
                pending=await job.start();
                assert.equal(await job.start(),null);
              } else pending=await player.renderRanges(rateHz,selection);
              assert.ok(pending.publishWithSources((groups,report)=>{
                if (selection!==spans) assert.equal(report.publicationId,take[label+"Id"]);
                const saved=exportTake(groups,report,binding,bytes,selection);
                take[label]=[saved.hostFile,saved.sha256,saved.directory];
                if (selection===split && binding===fresh) {
                  for (const invalid of [[],[lower,lower],[lower,"missing"],lower,null])
                    assert.throws(()=>writePublishedWindows(dir,saved.batch,report,selection,invalid),
                      /invalid delivery voices/);
                  for (const [name,voices] of [["solo",[lower]],["pair",[lower,middle]],["middle",[middle]]]) {
                    const out=writePublishedWindows(dir,saved.batch,report,selection,voices);
                    const hostFile=out.directory+".json";
                    writeFileSync(hostFile,out.expected,{flag:"wx"});
                    take[label==="split"?name:name+"Again"]=[hostFile,out.sha256,out.directory];
                  }
                }
                if (label==="partial") {
                  if (previous) {
                    assert.deepEqual(report.intervals,previous.intervals);
                    assert.notEqual(report.publicationId,previous.publicationId);
                    assert.notEqual(report.storedProjectSha256,previous.storedProjectSha256);
                  }
                  previous=report;
                }
              }));
            }
            takes.push(take);
          }
          cases.push({rateHz,first:firstFrame,spans,takes});
        }
        execFileSync(python,["-B",file("clap/check_window_placement.py")],{
          input:JSON.stringify(cases),stdio:["pipe","inherit","inherit"],windowsHide:true,timeout:30000});
        break probe;
      }
      const first=destination.replace(old);
      const ready=await first.render(48000,34000,[6000]);
      assert.throws(()=>destination.replace({...fresh,approved}),/destination approval/);
      assert.throws(()=>destination.replace({...fresh,pin:state.sha256}),/destination approval/);
      assert.throws(()=>destination.replace({...fresh,hello:old.hello}),/wrong hybrid preview registration/);
      assert.equal(fresh.host.tickets(),0);
      let beforeTake,afterTake;
      assert.equal(ready.publishWithSources((result,report)=>{
        assert.deepEqual(result.packets,reference);
        if (process.argv[4]) beforeTake=exportTake(result,report,old,state.bytes);
      }),true);
      assert.equal(ready.publish(assert.fail),false);
      const slow=first.render(48000,34000,[3000,3000]);
      await Promise.race([waiting.promise,slow.then(()=>assert.fail("expected held reply"))]);
      const queued=first.renderRanges(48000,[{startFrame:35000,frameCount:12}]);
      const second=destination.replace(fresh);
      assert.equal(await slow,null);
      assert.equal(await queued,null);
      assert.equal(await first.render(48000,34000,[6000]),null);
      const current=await second.render(48000,34000,[6000]);
      release.resolve();
      assert.equal(current.publishWithSources((result,report)=>{
        const {packets,windows}=result;
        assert.deepEqual(packets,expected);
        if (process.argv[4]) afterTake=exportTake(result,report,fresh,next.bytes);
        assert.equal(windows[0].receipt.ticket,1);
        assert.equal(windows[0].receipt.storedProjectSha256,nextApproval);
      }),true);
      if (process.argv[4]) {
        assert.notEqual(beforeTake.directory,afterTake.directory);
        assert.deepEqual(beforeTake.report.intervals,afterTake.report.intervals);
        assert.equal(beforeTake.report.intervals[0].ticket,1);
        assert.notEqual(beforeTake.report.publicationId,afterTake.report.publicationId);
        assert.notEqual(beforeTake.report.stateSha256,afterTake.report.stateSha256);
        for (const id of ids) {
          const a=beforeTake.batch.outputs[0].stems.get(id), b=afterTake.batch.outputs[0].stems.get(id);
          assert.equal(a.equals(b),id!==lower);
        }
        assert.throws(()=>afterTake.check(beforeTake.directory),/native receipt digest mismatch/);
        assert.throws(()=>beforeTake.check(afterTake.directory),/native receipt digest mismatch/);
        assert.throws(()=>writePublishedWindows(dir,beforeTake.batch,afterTake.report,ranges),/publication receipt/);
        const lowerPath=join(afterTake.directory,"0-"+ids.indexOf(lower)+".f32le");
        const receiptPath=join(afterTake.directory,"receipt.json");
        const pcm=readFileSync(lowerPath), receiptBytes=readFileSync(receiptPath);
        const oldPCM=beforeTake.batch.outputs[0].stems.get(lower);
        writeFileSync(lowerPath,oldPCM);
        assert.throws(()=>afterTake.check(),/wrong native PCM/);
        const paired=JSON.parse(receiptBytes);
        paired.parts[0].voices[ids.indexOf(lower)].sha256=hash(oldPCM);
        writeFileSync(receiptPath,JSON.stringify(paired));
        assert.throws(()=>afterTake.check(),/native receipt digest mismatch/);
        writeFileSync(lowerPath,pcm);
        writeFileSync(receiptPath,receiptBytes);
        afterTake.check();
        console.log("PASS ticket 1 both takes, independent Python replay, cross-directory and paired lower substitution rejected");
        const readyNative=await second.reclock(48000,2048);
        const opts={handle:nextHandle,bytes:next.bytes,pin:next.sha256,approved:nextApproval,
          storedVoiceIds:[lower],rateHz:48000,startFrame:34000,frameCount:6000};
        assert.equal(readyNative.publish(group=>{
          const output=renderReclock(process.argv[4],group,opts);
          for (const [id,packet] of expected) {
            const pcm=output.stems.get(id);
            assert.equal(pcm.length,6000*4);
            for (let i=0;i<6000;i++)
              assert.equal(pcm.readFloatLE(i*4),packet.readInt16LE(24+i*2)/32768);
          }
        }),true);
        console.log("PASS destination: CLAP 3 x 6000 revised samples exact");
      }
      const pending=await second.reclock(96000,6000);
      const last=destination.replace(old);
      assert.equal(pending.publish(assert.fail),false);
      const discarded=await last.renderRanges(48000,[{startFrame:34000,frameCount:257}]);
      last.cancel();
      assert.equal(discarded.publish(assert.fail),false);
      const final=await last.render(48000,34000,[6000]);
      assert.equal(old.host.tickets(),4);
      destination.close();
      assert.equal(final.publish(assert.fail),false);
      assert.throws(()=>destination.replace(old),/closed window destination/);
      // Kill a stalled old Python process after the new session has begun.
      // Both children issue ticket 1. Only the new connection can publish.
      const managed=[],managedDestination=createWindowDestination();
      async function managedBinding(stall,exitAt,missingMiddle=false) {
        const path=stall?project:nextProject, approval=stall?approved:nextApproval;
        const child=spawn(python,["-I","-B","-X","utf8",file("check_exit_worker.py"),
          ...(exitAt?["--exit-ticket",String(exitAt)]:stall?["--stall-ticket","1"]:["--count-renders"]),
          "--trace-archive",path,approval,
          ...registration.map(v=>v===banks.get(lower) || (missingMiddle && v===banks.get(middle))?v+".absent":v)],
          {windowsHide:true,stdio:["pipe","pipe","pipe"]});
        const held=Promise.withResolvers();
        if (stall) createInterface({input:child.stderr}).on("line",line=>{
          if (line==="holding render 1") held.resolve();
        });
        const worker=await openWindowWorker(child,60000);
        managed.push(worker);
        return {child,worker,held:held.promise,binding:{
          handle:stall?handle:nextHandle,pin:stall?state.sha256:next.sha256,approved:approval,
          score:raw,hello:worker.hello,host:{...worker,storedVoiceIds:[lower]}}};
      }
      try {
        const replacement=await managedBinding(false);
        for (const stage of ["rendering","ready"]) {
          const exiting=await managedBinding(true);
          const prior=managedDestination.replace(exiting.binding);
          const abandoned=prior.render(48000,34000,[6000]);
          await Promise.race([exiting.held,abandoned.then(()=>assert.fail("expected stalled worker"))]);
          const queued=prior.renderRanges(48000,[{startFrame:36000,frameCount:3}]);
          const active=managedDestination.replace(replacement.binding);
          assert.equal(await abandoned,null);
          assert.equal(await queued,null);
          const rendering=active.render(48000,34000,[6000]);
          if (stage==="ready") await rendering;
          const stopped=once(exiting.child,"close");
          assert.ok(exiting.child.kill());
          await stopped;
          await exiting.worker.close();
          const accepted=await rendering;
          assert.equal(accepted.publish(result=>assert.deepEqual(result.packets,expected)),true);
          const continued=await active.reclock(96000,6000);
          assert.equal(continued.publish(result=>{
            assert.deepEqual(result.transport,{rateHz:96000,startFrame:68000,frameCount:12000});
            // The last output timestamp is 39999.5 in source frames.
            const region=nextHandle.read(96000,68000,12000);
            assert.equal(region.frames,6001);
            assert.deepEqual(result.packets,region.packets);
            for (const [id,pcm] of expected)
              assert.deepEqual(result.packets.get(id).subarray(24,12024),pcm.subarray(24));
          }),true);
          console.log("PASS old process exit during",stage,"new connection and next seek exact");
        }
        const failing=await managedBinding(false,6);
        const player=managedDestination.replace(failing.binding);
        await assert.rejects(player.recover(replacement.worker),/no published seek/);
        const origin=await player.render(48000,34001,[5998]);
        assert.ok(origin.publish(()=>{}));
        const approvedRate=await player.reclock(44100,2048); // tickets 2–4
        let priorPCM;
        assert.ok(approvedRate.publish(result=>{priorPCM=result.packets;}));
        const uncommitted=await player.render(48000,35000,[257]);
        await assert.rejects(player.render(48000,36000,[512]),{code:"OSTF_TRANSPORT_LOST"});
        assert.equal((await failing.worker.close()).code,23);
        assert.equal(uncommitted.publish(assert.fail),false);
        await assert.rejects(player.recover({...old.host,hello:old.hello}),/wrong hybrid preview registration/);
        const spare=await managedBinding(false);
        const resumed=await player.recover(spare.worker);
        assert.ok(resumed.publish(result=>{
          assert.deepEqual(result.transport,{rateHz:44100,startFrame:31239,frameCount:5511});
          assert.deepEqual(result.windows.map(w=>w.receipt.ticket),[1,2,3]);
          assert.deepEqual(result.packets,priorPCM);
        }));
        const roundtrip=await player.reclock(48000,6000);
        assert.ok(roundtrip.publish(result=>{
          assert.deepEqual(result.transport,{rateHz:48000,startFrame:34001,frameCount:5998});
          assert.deepEqual(result.packets,nextHandle.read(48000,34001,5998).packets);
        }));
        console.log("PASS active exit 23, published 44.1 kHz seek recovered, original 48 kHz anchor exact");
        const sparseWorker=await managedBinding(false,3);
        const sparse=managedDestination.replace(sparseWorker.binding);
        const ranges=[{startFrame:34001,frameCount:7},{startFrame:39990,frameCount:8}];
        const small=await sparse.renderRanges(48000,ranges);
        ranges[1].startFrame=36000;
        let priorParts;
        assert.ok(small.publish(groups=>{priorParts=groups.map(g=>g.packets);}));
        await assert.rejects(sparse.render(48000,35000,[100]),{code:"OSTF_TRANSPORT_LOST"});
        await assert.rejects(sparse.recover({}),/invalid recovery connection/);
        const unavailable=await managedBinding(false,undefined,true);
        await assert.rejects(sparse.recover({...unavailable.worker,storedVoiceIds:[lower,middle]}),
          error=>error.diagnostics?.some(d=>d.code==="stored-voice-denied" && d.voiceId===middle));
        const restoredParts=await sparse.recover(replacement.worker);
        assert.ok(restoredParts.publish(groups=>{
          assert.deepEqual(groups.map(g=>g.transport.startFrame),[34001,39990]);
          assert.deepEqual(groups.map(g=>g.packets),priorParts);
        }));
        console.log("PASS sparse replay, immutable ranges, no fallback widening, retry on valid connection");
      } finally {
        managedDestination.close();
        await Promise.all(managed.map(worker=>worker.close()));
      }
      console.log("PASS destination: 2 approved /5 archives, held and queued seeks, ticket restart, stale publication refused");
    } finally {
      release.resolve();
      destination.close();
      for (const {child} of children) child.stdin.end();
      for (const {done,timer} of children) {
        try { assert.equal((await done)[0],0); } finally { clearTimeout(timer); }
      }
    }
    break probe;
  }
  if (reconnectBanks) {
    async function swap(before,after,storedVoiceIds,retryOnBankLoss,expectedError) {
      let launches=0;
      const trace=[];
      function launch() {
        const initial=++launches===1;
        const absent=banks.get(initial?before:after);
        const args=registration.map(value=>value===absent?value+".absent":value);
        const child=spawn(python,["-I","-B","-X","utf8",file("check_exit_worker.py"),
          "--trace-archive",project,approved,...args,
          ...(initial?["--exit-ticket",expectedError?"1":"2"]:["--count-renders"])],
          {windowsHide:true,stdio:["pipe","pipe","pipe"]});
        if (!initial) createInterface({input:child.stderr}).on("line",line=>trace.push(line));
        return child;
      }
      const operation=renderWindowGroup(handle,raw,launch,96000,68000,[3999,4000,4000],
        {timeoutMs:60000,reconnect:true,retryOnBankLoss,storedVoiceIds});
      storedVoiceIds.push(lead,after); // Later host edits cannot widen this request.
      if (expectedError) {
        await assert.rejects(operation,expectedError);
        assert.equal(launches,2);
        assert.deepEqual(trace,[]);
        return;
      }
      const result=await operation;
      assert.equal(launches,2);
      assert.equal(result.recovery.lastTicket,2);
      assert.deepEqual(result.recovery.bankChanges.map(v=>v.voiceId).sort(),[before,after].sort());
      for (const v of result.recovery.bankChanges)
        assert.deepEqual(v,{voiceId:v.voiceId,route:voices[v.voiceId].route,
          from:v.voiceId===before?"missing":"available",to:v.voiceId===after?"missing":"available"});
      assert.deepEqual(result.windows.map(w=>w.receipt.ticket),[3,4,5]);
      assert.deepEqual(result.packets,reference);
      assert.deepEqual(joinTransportReceipts(result.windows,state.bytes,state.sha256,
        96000,68000,11999,approved),reference);
      for (const {receipt} of result.windows) {
        assert.equal(receipt.storedProjectSha256,approved);
        assert.deepEqual(receipt.voices.filter(v=>v.mode==="stored").map(v=>v.voiceId),[after]);
      }
      assert.deepEqual(trace.map(line=>JSON.parse(line).renders.sort()),[[lead,before].sort(),[],[]]);
      console.log("PASS reconnect restored",before,"stored",after,"3 windows exact");
    }
    await swap(middle,lower,[middle,lower],true);
    await swap(lower,middle,[middle,lower],true);
    await swap(middle,lower,[middle],true,error=>{
      assert.deepEqual(error.diagnostics,[{code:"stored-voice-denied",voiceId:lower,route:voices[lower].route}]);
      return true;
    });
    await swap(middle,lower,[middle,lower],false,/bank loss on reconnect/);
    console.log("PASS reconnect voice permission and bank loss opt-in");
    break probe;
  }
  if (independentBanks) {
    const detach=id=>renameSync(banks.get(id),banks.get(id)+".away");
    const attach=id=>renameSync(banks.get(id)+".away",banks.get(id));
    detach(lower);
    detach(middle);
    const worker=spawn(python,["-I","-B","-X","utf8",file("check_exit_worker.py"),
      "--count-renders",...(nativeReclock?["--trace-cost"]:[]),"--trace-archive",project,approved,...registration],
      {windowsHide:true,stdio:["pipe","pipe","pipe"]});
    const done=once(worker,"close"),timer=setTimeout(()=>worker.kill(),180000);
    const replies=createInterface({input:worker.stdout})[Symbol.asyncIterator]();
    const trace=[];
    createInterface({input:worker.stderr}).on("line",line=>trace.push(line));
    async function read() {
      const line=await replies.next();
      assert.ok(!line.done,trace.join("\n"));
      return JSON.parse(line.value);
    }
    try {
      const start=await read();
      assert.deepEqual(start.hybridPreview.bankRoutes,["alto","mid"]);
      if (sourceSwap) {
        const nativeDir=process.argv[4];
        assert.ok(nativeDir,"expected host.exe and voice.clap directory");
        attach(lower);
        const destination=createWindowDestination();
        let serial=0,stored=middle;
        function swap() {
          const next=stored===middle?lower:middle;
          attach(stored);
          detach(next);
          stored=next;
        }
        const host={nextTicket:()=>++serial,storedVoiceIds:[middle,lower],retryOnBankLoss:true,
          async exchange(request) {
            if (request.ticket===3 || request.ticket===7) swap();
            worker.stdin.write(JSON.stringify(request)+"\n");
            return read();
          }};
        const binding={handle,pin:state.sha256,approved,score:raw,hello:start,host};
        const player=destination.replace(binding);
        const outputOptions={handle,bytes:state.bytes,pin:state.sha256,approved,
          storedVoiceIds:[middle,lower],rateHz:44100,startFrame:31238,frameCount:5512};
        function verify(report,previous) {
          assert.equal(report.storedProjectSha256,approved);
          assert.deepEqual(report.voices,ids.map(voiceId=>({voiceId,route:voices[voiceId].route,
            source:voiceId===stored?"stored":"local"})));
          assert.deepEqual(report.changes,previous===stored?[]:[middle,lower].map(voiceId=>({
            voiceId,route:voices[voiceId].route,from:voiceId===previous?"stored":"local",
            to:voiceId===stored?"stored":"local"})));
        }
        const first=await player.render(48000,34000,[6000]);
        assert.ok(first.publishWithSources((group,report)=>{
          verify(report,middle);
          assert.deepEqual(group.packets,reference);
        }));
        let prior;
        for (const [ticket,previous] of [[5,middle],[9,lower]]) {
          const pending=await player.reclock(44100,2048);
          assert.ok(pending.publishWithSources((group,report)=>{
            verify(report,previous);
            assert.equal(group.retried,true);
            assert.deepEqual(report.intervals,[{ticket,
              transport:{rateHz:44100,startFrame:31238,frameCount:5512},
              pcm:{rateHz:48000,startFrame:34000,frameCount:6000}}]);
            report.intervals[0].transport.startFrame=0;
            const out=renderReclock(nativeDir,group,outputOptions);
            if (prior) assert.deepEqual(out,prior);
            prior=out;
          }));
        }
        const ranges=[{startFrame:33074,frameCount:1},{startFrame:36749,frameCount:1}];
        const pieces=await player.renderRanges(44100,ranges);
        assert.ok(pieces.publishWithSources((groups,report)=>{
          verify(report,middle);
          assert.deepEqual(report.intervals,ranges.map((r,i)=>({ticket:10+i,
            transport:{rateHz:44100,...r},pcm:{rateHz:48000,startFrame:i?39998:35998,frameCount:2}})));
          assert.equal(groups.length,2);
        }));
        const limited=destination.replace({...binding,host:{...host,storedVoiceIds:[middle]}});
        const initial=await limited.render(48000,34000,[6000]);
        assert.ok(initial.publishWithSources((result,report)=>verify(report,middle)));
        swap();
        await assert.rejects(limited.render(48000,34000,[6000]),error=>{
          assert.deepEqual(error.diagnostics,[{code:"stored-voice-denied",voiceId:lower,route:"alto"}]);
          return true;
        });
        swap();
        const resumed=await limited.render(48000,34000,[6000]);
        assert.ok(resumed.publishWithSources((result,report)=>verify(report,middle)));
        const rangesOut=[{rateHz:44100,startFrame:31238,frameCount:5512}];
        const options={...outputOptions,ranges:rangesOut};
        function deliver(pending,opts=options) {
          let delivery;
          assert.ok(pending.publishWithSources((group,report)=>{
            const retained=JSON.parse(JSON.stringify(report));
            const batch=renderPublishedWindows(nativeDir,group,report,opts);
            const receipt=JSON.parse(JSON.stringify(batch.receipt));
            const outputs=receivePublishedWindows({...batch,receipt},retained,opts.ranges);
            assert.equal(outputs,batch.outputs);
            delivery={batch,report:retained,group};
          }));
          return delivery;
        }
        const one=deliver(await limited.reclock(44100,2048));
        const two=deliver(await limited.reclock(44100,2048));
        assert.deepEqual(one.batch.outputs,two.batch.outputs);
        assert.notEqual(one.report.publicationId,two.report.publicationId);
        assert.throws(()=>renderPublishedWindows("unused",one.group,two.report,options),/wrong publication/);
        assert.throws(()=>receivePublishedWindows(one.batch,two.report,rangesOut),/publication receipt/);
        const reticketed=structuredClone(one.report);
        reticketed.intervals[0].ticket++;
        assert.throws(()=>renderPublishedWindows("unused",one.group,reticketed,options),/publication intervals/);
        assert.throws(()=>receivePublishedWindows(one.batch,reticketed,rangesOut),/publication receipt/);
        const stale=structuredClone(one.report);
        stale.requestIds[middle]+="x";
        assert.throws(()=>renderPublishedWindows("unused",one.group,stale,options),/publication voices/);
        assert.throws(()=>receivePublishedWindows(one.batch,stale,rangesOut),/publication receipt/);
        function receivePython(delivery,ranges) {
          const folder=mkdtempSync(join(dir,"received-"));
          const receipt=join(folder,"receipt.json"), expected=join(folder,"host.json");
          const raw=Buffer.from(JSON.stringify({report:delivery.report,ranges}));
          writeFileSync(expected,raw);
          writeFileSync(receipt,JSON.stringify(delivery.batch.receipt));
          delivery.batch.outputs.forEach((out,i)=>ids.forEach((id,j)=>
            writeFileSync(join(folder,i+"-"+j+".f32le"),out.stems.get(id))));
          const check=()=>execFileSync(python,["-B",file("clap/receive_windows.py"),expected,hash(raw),folder],
            {stdio:"pipe",encoding:"utf8",windowsHide:true,timeout:15000});
          assert.deepEqual(JSON.parse(check()),ranges.map(r=>Object.fromEntries(ids.map(id=>[id,r.frameCount]))));
          return {check,folder,receipt};
        }
        const saved=writePublishedWindows(dir,one.batch,one.report,rangesOut);
        assert.equal(hash(saved.expected),saved.sha256);
        assert.equal(hash(readFileSync(join(saved.directory,"receipt.json"))),
          JSON.parse(saved.expected).receiptSha256);
        const sample=one.batch.outputs[0].stems.get(lower);
        const row=one.batch.receipt.parts[0].voices.find(v=>v.voiceId===lower);
        sample[0]^=1;
        row.sha256=hash(sample);
        assert.throws(()=>writePublishedWindows(dir,one.batch,one.report,rangesOut),/modified native batch/);
        sample[0]^=1;
        row.sha256=hash(sample);
        assert.throws(()=>writePublishedWindows(dir,{...one.batch},one.report,rangesOut),/unrecognized/);
        const external=receivePython(one,rangesOut);
        const old={...one.batch.receipt,publicationId:two.report.publicationId};
        writeFileSync(external.receipt,JSON.stringify(old));
        assert.throws(external.check,/delivery mismatch/);
        writeFileSync(external.receipt,JSON.stringify(one.batch.receipt));
        writeFileSync(join(external.folder,"0-0.f32le"),one.batch.outputs[0].stems.get(lower));
        assert.throws(external.check,/wrong native PCM/);
        const output=one.batch.outputs[0], packet=output.stems.get(lower);
        packet[0]^=1;
        assert.throws(()=>receivePublishedWindows(one.batch,one.report,rangesOut),/publication receipt/);
        packet[0]^=1;
        assert.throws(()=>receivePublishedWindows({...one.batch,outputs:[
          {...output,stems:new Map([...output.stems].reverse())}]},one.report,rangesOut),/voice order/);
        const selection=ranges.map(r=>({rateHz:44100,...r}));
        const split=deliver(await limited.renderRanges(44100,ranges),{...options,ranges:selection});
        receivePython(split,selection);
        console.log("PASS Python full and sparse native output, isolated ID mismatch and substituted stem refused");
        for (const [i,r] of ranges.entries()) for (const id of ids) {
          const offset=(r.startFrame-rangesOut[0].startFrame)*4;
          assert.deepEqual(split.batch.outputs[i].stems.get(id),output.stems.get(id).subarray(offset,offset+4));
        }
        assert.throws(()=>receivePublishedWindows(split.batch,split.report,selection.toReversed()),/output interval/);
        console.log("PASS repeated native delivery, sparse results, publication, ticket, job, PCM, order and range refusals");
        destination.close();
        console.log("PASS bidirectional source swap, tickets 5/9 only, sparse clocks 10/11, denied lower, CLAP 3x5512 exact");
        break probe;
      }
      if (nativeReclock) {
        const dir=process.argv[4];
        assert.ok(dir,"expected host.exe and voice.clap directory");
        attach(middle);
        let ticket=0,restoreAt=0,replaceAt=0;
        const archive=readFileSync(project), altered=Buffer.from(archive);
        altered[altered.length-1]^=1;
        const requested=[];
        const playback=handle.createWindowSession(raw,start,{
          nextTicket:()=>++ticket,storedVoiceIds:[lower],
          async exchange(request) {
            requested.push([request.start,request.frames]);
            if (request.ticket===restoreAt) attach(lower);
            if (request.ticket===replaceAt) writeFileSync(project,altered);
            worker.stdin.write(JSON.stringify(request)+"\n");
            return read();
          }
        });
        const edits=[{startFrame:34001,frameCount:7},{startFrame:39990,frameCount:8}];
        await assert.rejects(playback.renderRanges(48000,[...edits,edits[0]]),/unordered/);
        await assert.rejects(playback.renderRanges(48000,[edits[0],{startFrame:handle.endFrame,frameCount:1}]),/excessive/);
        await assert.rejects(playback.renderRanges(48000,Array(65).fill(edits[0])),/range list/);
        assert.equal(ticket,0);
        const cold=await playback.renderRanges(48000,edits);
        assert.deepEqual(requested,[[34001,7],[39990,8]]);
        const warm=await playback.renderRanges(48000,edits);
        assert.deepEqual(warm.map(g=>g.packets),cold.map(g=>g.packets));
        assert.deepEqual(requested.slice(2),requested.slice(0,2));
        for (const part of cold) assert.deepEqual(part.packets,
          handle.read(48000,part.transport.startFrame,part.transport.frameCount).packets);
        await assert.rejects(playback.reclock(48000,512),/no accepted transport/);
        const superseded=playback.renderRanges(48000,edits);
        await playback.render(48000,34001,[5998]);
        assert.equal(await superseded,null);
        assert.deepEqual(requested.slice(4),[[34001,7],[34001,5998]]);
        for (const [rateHz,startFrame,frameCount] of [[44100,31239,5511],[96000,68002,11996],[48000,34001,5998]]) {
          const group=await playback.reclock(rateHz,2048);
          const opts={handle,bytes:state.bytes,pin:state.sha256,approved,storedVoiceIds:[lower],
            rateHz,startFrame,frameCount};
          assert.throws(()=>renderReclock(dir,group,{...opts,startFrame:startFrame+1}),/transport binding/);
          assert.throws(()=>renderReclock(dir,group,{...opts,storedVoiceIds:[]}),/stored voice not permitted/);
          const wrong=new Map(group.packets);
          wrong.set(lower,Buffer.from(wrong.get(lower)));
          wrong.get(lower)[24]^=1;
          assert.throws(()=>renderReclock(dir,{...group,packets:wrong},opts),/differs from reviewed/);
          const output=renderReclock(dir,group,opts);
          assert.deepEqual([...output.stems.keys()],ids);
          const other=renderReclock(dir,group,{...opts,blockSize:128});
          assert.deepEqual(output,other);
          for (const [id,pcm] of output.stems) {
            const full=reference.get(id);
            assert.equal(pcm.length,frameCount*4);
            for (let i=0;i<frameCount;i++) {
              const tick=(startFrame+i)*48000;
              const index=Math.floor(tick/rateHz)-34000, phase=tick%rateHz;
              const a=full.readInt16LE(24+2*index);
              const b=phase?full.readInt16LE(26+2*index):a;
              const expected=Math.fround((a*(rateHz-phase)+b*phase)/(32768*rateHz));
              assert.equal(pcm.readFloatLE(4*i),expected,id+" frame "+i);
            }
          }
          // Straddle the 120->60 tempo change with a one-frame interval.
          // At 44.1 and 96 kHz it needs both adjacent source samples.
          const tempo=rateHz*3/4, end=startFrame+frameCount;
          const edges=[startFrame,tempo-1,tempo,tempo+1,end-1,end];
          const spans=edges.slice(1).map((stop,i)=>({startFrame:edges[i],frameCount:stop-edges[i]}));
          const parts=renderReclockParts(dir,group,{...opts,blockSize:193},spans);
          assert.deepEqual(parts.map(({startFrame,frameCount})=>({startFrame,frameCount})),spans);
          for (const id of ids)
            assert.deepEqual(Buffer.concat(parts.map(p=>p.stems.get(id))),output.stems.get(id));
          const sparse=renderReclockParts(dir,group,opts,[spans[1],spans[4]]);
          assert.deepEqual(sparse,[parts[1],parts[4]]);
          const begin=requested.length, selection=[spans[1],spans[4]];
          const mutable=structuredClone(selection);
          const pending=playback.renderRanges(rateHz,mutable);
          mutable[1].startFrame=0;
          const direct=await pending;
          const expected=selection.map(({startFrame})=>{
            const t=startFrame*48000;
            return [Math.floor(t/rateHz),t%rateHz?2:1];
          });
          assert.deepEqual(requested.slice(begin),expected);
          assert.deepEqual(direct.map((part,i)=>renderReclock(dir,part,
            {...opts,...selection[i]})),sparse);
          console.log("PASS direct worker spans",rateHz,JSON.stringify(expected));
          for (const invalid of [[],Array(65).fill(spans[0]),[spans[0],spans[0]],
              [spans[2],spans[1]],[spans[0],{startFrame:end,frameCount:1}],
              [{startFrame:startFrame-1,frameCount:1}],[{startFrame,frameCount:0}],
              [{startFrame:startFrame+0.5,frameCount:1}]])
            assert.throws(()=>renderReclockParts("unused",group,opts,invalid),/native range/);
          assert.throws(()=>renderReclockParts(dir,group,{...opts,storedVoiceIds:[]},[spans[0]]),
            /stored voice not permitted/);
          console.log("PASS native 5 parts and 2 sparse frames",rateHz,tempo-1,end-1);
          console.log("PASS native reclock",rateHz,frameCount,"3 stems, 128/257 identical");
        }
        restoreAt=ticket+2;
        await assert.rejects(playback.renderRanges(48000,edits),/changed audio source across ranges/);
        detach(lower);
        detach(middle);
        await assert.rejects(playback.renderRanges(48000,edits),/stored voice not permitted/);
        assert.equal(ticket,restoreAt+1);
        attach(middle);
        assert.deepEqual((await playback.reclock(48000,6000)).transport,
          {rateHz:48000,startFrame:34001,frameCount:5998});
        replaceAt=ticket+2;
        try {
          await assert.rejects(playback.renderRanges(48000,[...edits,{startFrame:40001,frameCount:1}]),
            error=>error.diagnostics?.[0]?.code==="stored-project-digest-mismatch");
          assert.equal(ticket,replaceAt);
        } finally {
          writeFileSync(project,archive);
        }
        const recovered=await playback.renderRanges(48000,edits);
        assert.deepEqual(recovered.map(g=>g.packets),cold.map(g=>g.packets));
        playback.close();
        await assert.rejects(playback.renderRanges(48000,edits),/closed window session/);
        console.log("PASS sparse cold request, supersession, changed and denied sources, retained anchor");
        const measured=trace.slice(0,4).map(line=>JSON.parse(line));
        console.log("sparse costs",JSON.stringify(measured));
        assert.deepEqual(measured.map(row=>row.projectReads),[[],[archive.length],[archive.length],[archive.length]]);
        const failure=JSON.parse(trace[replaceAt-1]);
        assert.deepEqual(failure.projectReads,[archive.length]);
        assert.deepEqual(failure.renders,[]);
        // The trace runs inside render_group, before serve handles failure.
        // Inspect the next request at entry to observe the actual eviction.
        assert.equal(failure.hadBundle,true);
        const restoredArchive=JSON.parse(trace[replaceAt]);
        assert.equal(restoredArchive.hadBundle,false);
        assert.equal(restoredArchive.archiveDecodes,3);
        assert.deepEqual(restoredArchive.projectReads,[]);
        assert.deepEqual(JSON.parse(trace[replaceAt+1]).projectReads,[archive.length]);
        console.log("PASS one warm project scan per trio request, last byte change refused, recovered");
        assert.deepEqual(measured.map(row=>row.renders),[[lead,middle],[],[],[]]);
        assert.deepEqual(measured.map(row=>row.archiveDecodes),[3,0,0,0]);
        assert.deepEqual(measured.map(row=>row.decodedBytes),[1388880,0,0,0]);
        assert.ok(measured.every(row=>row.cachedBundleBytes===measured[0].cachedBundleBytes &&
          row.cachedBundleBytes>1388880 && row.cachedBundleBytes<1854768));
        for (const row of measured) {
          assert.equal(row.mixedFrames,0);
          assert.deepEqual(row.liveFrames,{[lead]:231480,[middle]:231480});
        }
        break probe;
      }
      const player=handle.createSeekSession(raw,start);
      let prior;
      async function window(ticket,stored) {
        const seek=player.prepare(ticket,48000,34000,6000);
        worker.stdin.write(JSON.stringify(seek.request)+"\n");
        const answer=await read();
        assert.ok(!answer.error,answer.error);
        const {packets,receipt,changes}=seek.accept(answer);
        assert.deepEqual(packets,reference);
        assert.deepEqual(receipt.voices.map(v=>v.voiceId),ids);
        assert.deepEqual(receipt.voices.filter(v=>v.mode==="stored").map(v=>v.voiceId),stored);
        assert.equal(receipt.storedProjectSha256,stored.length?approved:null);
        assert.deepEqual(changes,prior?ids.filter(id=>prior.includes(id)!==stored.includes(id))
          .map(voiceId=>({voiceId,route:voices[voiceId].route,
            from:prior.includes(voiceId)?"stored":"local",to:stored.includes(voiceId)?"stored":"local"})):[]);
        prior=stored;
        console.log("trio sources",ticket,receipt.voices.map(v=>v.mode).join("/"));
      }
      await window(3,[middle,lower]);
      attach(middle);
      await window(4,[lower]);
      attach(lower);
      await window(5,[]);
      detach(middle);
      detach(lower);
      await window(6,[middle,lower]);
      attach(lower);
      await window(7,[middle]);
      detach(lower);
      attach(middle);
      await window(8,[lower]);
      attach(lower);
      await window(9,[]);
      detach(lower);
      detach(middle);
      await window(10,[middle,lower]);
      // The lower bank returns intact, but the middle registration now
      // points to a different, otherwise valid file. Reject the whole reply.
      attach(lower);
      writeFileSync(banks.get(middle),readFileSync(banks.get(lower)),{flag:"wx"});
      const rejected=player.prepare(11,48000,34000,6000);
      worker.stdin.write(JSON.stringify(rejected.request)+"\n");
      const mismatch=await read();
      assert.ok(mismatch.error && !mismatch.voices && !mismatch.storedProjectSha256);
      assert.deepEqual(mismatch.diagnostics,[{code:"bank-digest-mismatch",voiceId:middle}]);
      assert.throws(()=>rejected.accept(mismatch));
      renameSync(banks.get(middle),banks.get(middle)+".wrong");
      await window(12,[middle]);
      attach(middle);
      await window(13,[]);
      // Replace a test-owned OSTFP without changing its path or byte count.
      // Registration refusal takes precedence. A subsequent archive failure
      // must never advance the previous accepted source history.
      const original=readFileSync(project), changed=Buffer.from(original);
      changed[10]^=1;
      assert.notEqual(hash(changed),approved);
      async function refused(ticket,diagnostic) {
        const plan=player.prepare(ticket,48000,34000,6000);
        worker.stdin.write(JSON.stringify(plan.request)+"\n");
        const response=await read();
        assert.ok(response.error && !response.voices && !response.storedProjectSha256);
        assert.deepEqual(response.diagnostics,[diagnostic]);
        assert.throws(()=>plan.accept(response),error=>{
          assert.deepEqual(error.diagnostics,[diagnostic]);
          return true;
        });
        assert.throws(()=>plan.accept(response),/consumed/);
      }
      detach(middle);
      writeFileSync(banks.get(middle),readFileSync(banks.get(lower)),{flag:"wx"});
      writeFileSync(project,changed);
      await refused(14,{code:"bank-digest-mismatch",voiceId:middle});
      renameSync(banks.get(middle),banks.get(middle)+".second-wrong");
      await refused(15,{code:"stored-project-digest-mismatch"});
      writeFileSync(project,original);
      await window(16,[middle]);
      writeFileSync(project,changed);
      await refused(17,{code:"stored-project-digest-mismatch"});
      renameSync(project,project+".away");
      await refused(18,{code:"stored-project-missing"});
      writeFileSync(project,original,{flag:"wx"});
      await window(19,[middle]);
      attach(middle);
      await window(20,[]);
      // Odd 96 kHz boundaries share interpolation samples at 48 kHz.
      let serial=20;
      const split=[3999,4000,4000], hz=96000, first=68000, count=11999;
      const group=()=>handle.renderWindowsWithReceipts(raw,start,hz,first,split,{
        nextTicket:()=>++serial,isCurrent:()=>true,retryOnBankLoss:true,
        async exchange(request) {
          if (request.ticket===22) detach(middle);
          if (request.ticket===24 || request.ticket===33) writeFileSync(project,changed);
          if (request.ticket===29) { attach(middle); detach(lower); }
          if (request.ticket===35) attach(lower);
          worker.stdin.write(JSON.stringify(request)+"\n");
          return read();
        }
      });
      function checkGroup(result,tickets,stored) {
        assert.deepEqual(result.packets,reference);
        assert.equal(result.retried,tickets.length===1);
        assert.deepEqual(result.windows.map(w=>w.receipt.ticket),tickets);
        assert.deepEqual(joinTransportReceipts(result.windows,state.bytes,state.sha256,
          hz,first,count,approved),reference);
        for (const {receipt} of result.windows) {
          assert.equal(receipt.storedProjectSha256,stored.length?approved:null);
          assert.deepEqual(receipt.voices.filter(v=>v.mode==="stored").map(v=>v.voiceId),stored);
        }
      }
      async function refuseGroup(last) {
        await assert.rejects(group(),error=>{
          assert.deepEqual(error.diagnostics,[{code:"stored-project-digest-mismatch"}]);
          return true;
        });
        assert.equal(serial,last);
        writeFileSync(project,original);
      }
      await refuseGroup(24); // archive changed on the whole-window retry
      checkGroup(await group(),[25,26,27],[middle]);
      checkGroup(await group(),[31],[lower]);
      await refuseGroup(33); // archive changed on the second fragment
      checkGroup(await group(),[37],[]);
      assert.equal(serial,37);
      // The original packet-only API still covers the same source extent.
      const legacy=await handle.renderWindows(raw,start,44100,31238,[1837,1838,1837],{
        nextTicket:()=>++serial,isCurrent:()=>true,
        async exchange(request) {
          worker.stdin.write(JSON.stringify(request)+"\n");
          return read();
        }
      });
      assert.deepEqual(legacy,reference);
      assert.equal(serial,40);
      // Hold the retry in flight. Cancellation resolves before the reply,
      // while a subsequent seek must wait for the serial stream to drain.
      const entered=Promise.withResolvers(),release=Promise.withResolvers();
      const windows=handle.createWindowSession(raw,start,{
        nextTicket:()=>++serial,retryOnBankLoss:true,
        async exchange(request) {
          if (request.ticket===42 || request.ticket===57) detach(middle);
          if (request.ticket===49) attach(middle);
          if (request.ticket===51) detach(lower);
          if (request.ticket===56) attach(lower);
          worker.stdin.write(JSON.stringify(request)+"\n");
          if (request.ticket===44) {
            assert.equal(request.frames,6000);
            entered.resolve();
            await release.promise;
          }
          return read();
        }
      });
      const grouped=()=>windows.render(hz,first,split);
      const cancelled=grouped();
      await Promise.race([entered.promise,cancelled.then(()=>{throw Error("expected pending retry");})]);
      windows.cancel();
      assert.equal(await cancelled,null);
      const skipped=grouped(), newest=grouped();
      assert.equal(await skipped,null);
      assert.equal(serial,44);
      release.resolve();
      checkGroup(await newest,[45,46,47],[middle]);
      await assert.rejects(grouped(),/unstable recovery/);
      assert.equal(serial,51);
      checkGroup(await grouped(),[52,53,54],[lower]);
      await assert.rejects(grouped(),/changed audio source/);
      assert.equal(serial,57);
      checkGroup(await grouped(),[58,59,60],[middle]);
      windows.close();
      await assert.rejects(grouped(),/closed window session/);
      assert.equal(serial,60);
      // Both banks were absent at startup. Only middle is still absent.
      const allowed=[middle];
      const restricted={
        nextTicket:()=>++serial,retryOnBankLoss:true,storedVoiceIds:allowed,isCurrent:()=>true,
        async exchange(request) {
          if (request.ticket===62) detach(lower);
          worker.stdin.write(JSON.stringify(request)+"\n");
          return read();
        }
      };
      assert.throws(()=>handle.createSeekSession(raw,start,{storedVoiceIds:["unknown"]}),/unknown stored voice/);
      const live=handle.createWindowSession(raw,start,restricted);
      const single=handle.createSeekSession(raw,start,restricted);
      allowed.push(lower);
      function denied(error) {
        assert.deepEqual(error.diagnostics,[{code:"stored-voice-denied",voiceId:lower,route:voices[lower].route}]);
        return true;
      }
      await assert.rejects(live.render(hz,first,split),denied);
      assert.equal(serial,62); // no third fragment or retry
      await assert.rejects(handle.renderWindows(raw,start,hz,first,split,
        {...restricted,storedVoiceIds:[middle]}),denied);
      assert.equal(serial,63);
      attach(lower);
      checkGroup(await live.render(hz,first,split),[64,65,66],[middle]);
      live.close();
      async function jump(offset) {
        const plan=single.prepare(++serial,48000,34000+offset,500);
        const result=plan.accept(await restricted.exchange(plan.request));
        assert.deepEqual(result.packets,handle.read(48000,34000+offset,500).packets);
        return result.changes;
      }
      assert.deepEqual(await jump(0),[]);
      detach(lower);
      attach(middle);
      await assert.rejects(jump(1500),denied);
      attach(lower);
      assert.deepEqual(await jump(2400),[
        {voiceId:middle,route:voices[middle].route,from:"stored",to:"local"}]);
      assert.equal(serial,69);
      {
        const rates=handle.createWindowSession(raw,start,{...restricted,storedVoiceIds:[middle]});
        await assert.rejects(rates.reclock(44100,2048),/no accepted transport/);
        const original=await rates.render(48000,34001,[5998]);
        await assert.rejects(rates.reclock(32000,2048),/invalid reclock/);
        await assert.rejects(rates.reclock(96000,1),/oversized reclock/);
        assert.equal(serial,70);
        async function atRate(rateHz,startFrame,frameCount,blocks) {
          const result=await rates.reclock(rateHz,2048);
          assert.deepEqual(result.transport,{rateHz,startFrame,frameCount});
          assert.deepEqual(result.windows.map(w=>w.receipt.transport.frameCount),blocks);
          assert.deepEqual(joinTransportReceipts(result.windows,state.bytes,state.sha256,
            rateHz,startFrame,frameCount,approved),result.packets);
          assert.deepEqual(result.packets,handle.read(rateHz,startFrame,frameCount).packets);
          return result;
        }
        const low=await atRate(44100,31239,5511,[2048,2048,1415]);
        low.transport.startFrame=0;
        detach(lower);
        await assert.rejects(rates.reclock(96000,2048),denied);
        await assert.rejects(rates.render(48000,35000,[250]),denied);
        attach(lower);
        await atRate(96000,68002,11996,[2048,2048,2048,2048,2048,1756]);
        const stale=rates.reclock(44100,2048);
        const restored=atRate(48000,34001,5998,[2048,2048,1902]);
        assert.equal(await stale,null);
        assert.deepEqual((await restored).packets,original.packets);
        assert.equal(serial,85);
        await rates.render(96000,68001,[1]);
        await assert.rejects(rates.reclock(48000,2048),/empty or oversized/);
        assert.equal(serial,86);
        rates.close();
        await assert.rejects(rates.reclock(44100,2048),/closed window session/);
        console.log("PASS 48 -> 44.1 -> 96 -> 48 kHz, independent receipt join, refused seeks, no drift");
      }
      console.log("PASS per-voice seek permissions, packet and group refusal, unchanged accepted history");

      console.log("PASS cancel during full retry, supersede queued seek, reject two source changes, 3 exact recoveries");
      console.log("PASS packet-only 44.1 kHz split, same 3 x 6000 source frames");
      console.log("PASS /5 transport split, archive refusals at fragment and retry, only final receipts published");
      assert.equal(hash(readFileSync(project)),approved);
    } finally {
      worker.stdin.end();
      try { assert.equal((await done)[0],0); }
      finally { clearTimeout(timer); }
    }
    const calls=trace.map(line=>JSON.parse(line));
    console.log("trio calls",JSON.stringify(calls));
    assert.deepEqual(calls.map(c=>c.ticket),Array.from({length:84},(_,i)=>3+i));
    assert.deepEqual(calls.slice(0,11).map(c=>c.renders),[[lead],[middle],[lower],[],[],[],[],[],[],[],[middle]]);
    assert.deepEqual(calls.slice(11,18).map(c=>c.renders),[[],[],[],[],[],[],[middle]]);
    assert.ok(calls.slice(18).every(c=>c.renders.length===0));
    console.log("PASS /5 two independent banks, 13 windows and 5 refusals, 3 x 6000 PCM exact across tempo change");
    break probe;
  }
  if (sharedRecovery) {
    const recipient=createCastRecovery(state.bytes,state.sha256,raw,handle,approved);
    const host=createRecoveryRunner(recipient);
    const policy={onMissingBank:"stored"};
    const launch=()=>spawn(python,args,{windowsHide:true,stdio:["pipe","pipe","pipe"]});
    const check=mode=>{
      const result=recipient.read(48000,34000,6000);
      assert.equal(result.mode,mode);
      assert.deepEqual(result.packets,reference);
    };
    const shared=[lead,lower];
    const rows=list=>list.map(voiceId=>({voiceId,route:voices[voiceId].route,status:"missing-bank"}));
    const lose=id=>renameSync(banks.get(id),banks.get(id)+".detached");
    const restore=id=>renameSync(banks.get(id)+".detached",banks.get(id));
    if (sharedRecast) {
      const old=JSON.parse(state.bytes);
      assert.equal(old.languagePolicies,null);
      assert.equal(old.format,sharedTiming?"offline-cast-state/4":"offline-cast-state/5");
      if (sharedTiming) assert.equal(old.boundaryMoves[0].actualFrame,24750);
      else assert.equal(old.pitchReceipt.points.length,2);
      const selection=voices[middle];
      const after={...voices,[lower]:selection};
      const languagePolicies=Object.fromEntries(ids.map(id=>[id,{
        singerBinding:after[id].binding,
        ipaByLanguage:{ja:["s","ɯ"],en:["ɑ"],es:["s","i"],zh:["y"],fr:["ɛ"]}
      }]));
      const change={voiceId:lower,current:voices[lower],selection,languagePolicies};
      const never=()=>assert.fail("invalid policy started a worker");
      const missing=structuredClone(change);
      delete missing.languagePolicies[lead];
      const stale=structuredClone(change);
      stale.languagePolicies[lower].singerBinding=voices[lower].binding;
      const single={voiceId:lower,current:voices[lower],selection,policy:languagePolicies[lower]};
      for (const bad of [missing,stale,single])
        await assert.rejects(host.run(1,never,{change:bad,renderTicket:2}),/language polic/);
      const unsupported=structuredClone(change);
      unsupported.languagePolicies[lead].ipaByLanguage.ja=["s"];
      await assert.rejects(host.run(1,launch,{change:unsupported,renderTicket:2}),error=>{
        assert.ok(error.checks[lead].diagnostics.some(d=>d.code==="unsupported-language-phoneme"));
        return true;
      });
      check("stored");
      assert.equal(await host.run(3,launch,{change,renderTicket:4}),true);
      const current=recipient.read(48000,34000,6000);
      assert.equal(current.mode,"local");
      for (const id of [lead,middle]) assert.deepEqual(current.packets.get(id),reference.get(id));
      assert.notDeepEqual(current.packets.get(lower),reference.get(lower));
      const exported=recipient.exportRecast();
      const changed=JSON.parse(exported.bytes);
      assert.deepEqual(changed.cast.voices,after);
      assert.deepEqual(changed.languagePolicies,languagePolicies);
      assert.notDeepEqual(changed.castReview,old.castReview);
      for (const field of ["pitchEdit","pitchReceipt","boundaryMoves","voiceOrder"])
        assert.deepEqual(changed[field],old[field]);
      const json=join(dir,"reassigned.json"),archive=join(dir,"reassigned.ostfp");
      writeFileSync(json,exported.bytes);
      const digest=execFileSync(process.execPath,[file("bake_preview.mjs"),python,source,json,
        exported.sha256,archive,...registration],{encoding:"utf8",windowsHide:true,timeout:200000}).trim();
      const saved=openStoredCast(exported.bytes,exported.sha256,archive,digest);
      const reopened=createCastRecovery(exported.bytes,exported.sha256,raw,saved,digest);
      const next=createRecoveryRunner(reopened);
      assert.deepEqual(reopened.read(48000,34000,6000).packets,current.packets);
      await assert.rejects(next.run(1,never,{change:{...change,voiceId:lead,current:voices[lead]},renderTicket:2}),
        /missing recast language policy/);
      lose(lower);
      assert.deepEqual(await next.run(1,launch,policy),{mode:"stored",ticket:1,missing:rows([lead])});
      restore(lower);
      lose(middle);
      assert.deepEqual(await next.run(2,launch,policy),{mode:"stored",ticket:2,
        missing:[middle,lower].map(voiceId=>({voiceId,route:"mid",status:"missing-bank"}))});
      restore(middle);
      assert.deepEqual(await next.run(3,launch,policy),{mode:"local",ticket:3});
      assert.deepEqual(reopened.read(48000,34000,6000),current);
      recipient.useStored();
      check("stored");
      assert.equal(hash(readFileSync(project)),approved);
      const compactArgs=[...registration,"--state-reuse"];
      const [capable]=run([],compactArgs);
      assert.equal(capable.stateReuse,"ostfpcm1-sha256/1");
      let report,answer;
      const compact=job=>{
        const [,result]=run([job],compactArgs);
        if (job.preflight) {
          assert.ok(!("knownStates" in job));
          report=result;
        } else {
          assert.deepEqual(job.knownStates,{[middle]:hash(reference.get(middle)),[lead]:hash(reference.get(lead))});
          for (const id of [middle,lead]) {
            assert.equal(result.voices[id].stateSha256,job.knownStates[id]);
            assert.ok(!Object.hasOwn(result.voices[id],"state"));
          }
          assert.equal(result.voices[lower].state,current.packets.get(lower).toString("base64"));
          answer=result;
        }
        return result;
      };
      assert.equal(await recipient.recover(capable,5,compact,{change,renderTicket:6}),true);
      assert.deepEqual(recipient.read(48000,34000,6000),current);
      assert.deepEqual(recipient.exportRecast(),exported);
      recipient.useStored();
      for (const [ticket,id] of [[7,lead],[9,lower]]) {
        await assert.rejects(recipient.recover(capable,ticket,job=>{
          const result=structuredClone(job.preflight?report:answer);
          result.ticket=job.ticket;
          if (!job.preflight) {
            delete result.voices[id].state;
            result.voices[id].stateSha256=hash(reference.get(lower));
          }
          return result;
        },{change,renderTicket:ticket+1}),/unexpected packet reference/);
        check("stored");
      }
      console.log("PASS unchanged middle and lead referenced, lower full, identical exported bytes, two invalid references rejected");
      const measured=spawn(python,["-I","-B",file("check_exit_worker.py"),"--count-renders",
        "--pin-profile","--event-plan","--preflight",...compactArgs],
        {windowsHide:true,stdio:["pipe","pipe","pipe"]});
      const trace=[];
      createInterface({input:measured.stderr}).on("line",line=>trace.push(line));
      const persistent=await openRecoveryWorker(recipient,measured);
      try {
        await assert.rejects(persistent.run(11,{onMissingBank:"stored"}),/persistent recovery options/);
        const first=persistent.run(11);
        await assert.rejects(persistent.run(12),/unavailable/);
        assert.equal(await first,true);
        check("local");
        assert.equal(await persistent.run(12,{change,renderTicket:13}),true);
        assert.deepEqual(recipient.read(48000,34000,6000),current);
        assert.deepEqual(recipient.exportRecast(),exported);
        recipient.useStored();
        assert.equal(await persistent.run(14,{change,renderTicket:15}),true);
        assert.deepEqual(recipient.read(48000,34000,6000),current);
        assert.deepEqual(recipient.exportRecast(),exported);
        // Cached mid covers middle and lower. The original request uses
        // mid only for middle, so a purge based on that request misses lower.
        const path=banks.get(middle);
        const original=readFileSync(path);
        const altered=Buffer.from(original.toString().replace("mid.demo","bad.demo"));
        assert.equal(altered.length,original.length);
        assert.notDeepEqual(altered,original);
        writeFileSync(path,altered);
        try {
          await assert.rejects(persistent.run(16,{keepOnBankMismatch:true}),error=>{
            assert.deepEqual(error.recovery.voices,[{voiceId:middle,route:"mid",
              status:"binding-mismatch",fields:["voicebank.sha256"]}]);
            return true;
          });
          assert.deepEqual(recipient.read(48000,34000,6000),current);
          assert.deepEqual(recipient.exportRecast(),exported);
        } finally { writeFileSync(path,original); }
        recipient.useStored();
        assert.equal(await persistent.run(17,{change,renderTicket:18}),true);
        assert.deepEqual(recipient.read(48000,34000,6000),current);
        assert.deepEqual(recipient.exportRecast(),exported);
        recipient.useStored();
        writeFileSync(path,altered);
        try {
          await assert.rejects(persistent.run(19,{change,renderTicket:20,keepOnBankMismatch:true}),error=>{
            assert.deepEqual(error.recovery,{phase:"preflight",ticket:19,active:"stored",
              voices:[middle,lower].map(voiceId=>({voiceId,route:"mid",status:"binding-mismatch",
                fields:["voicebank.sha256"]}))});
            assert.ok(!error.checks);
            return true;
          });
        } finally { writeFileSync(path,original); }
        check("stored");
        const blocked=structuredClone(change);
        blocked.languagePolicies[lower].ipaByLanguage.ja=["s"];
        await assert.rejects(persistent.run(21,{change:blocked,renderTicket:22,
          keepOnPronunciationBlock:true}),error=>{
          assert.deepEqual(error.recovery,{phase:"preflight",ticket:21,active:"stored",
            voices:[{voiceId:lower,route:"mid",status:"pronunciation-blocked"}]});
          const issue=error.checks[lower].diagnostics.find(d=>d.eventId==="a.lower");
          assert.equal(issue.code,"unsupported-language-phoneme");
          assert.equal(issue.requested,"ɯ");
          assert.equal(issue.language,"ja");
          assert.equal(issue.unitId,"unit.sa");
          assert.equal(issue.resolvedNoteId,"lower.a");
          assert.ok(issue.startFrame<issue.endFrame);
          return true;
        });
        check("stored");
        assert.equal(await persistent.run(23,{change,renderTicket:24}),true);
        assert.deepEqual(recipient.read(48000,34000,6000),current);
        assert.deepEqual(recipient.exportRecast(),exported);
        recipient.useStored();
        const mixed=structuredClone(blocked);
        delete mixed.languagePolicies[middle].ipaByLanguage.en;
        mixed.languagePolicies[lead].ipaByLanguage.es=["s"];
        const expected=[
          [middle,"a.middle.1","u.1","ah","ah","en","ɑ","unsupported-language"],
          [lead,"a.lead.2","u.2","sí","sí","es","i","unsupported-language-phoneme"],
          [lower,"a.lower","unit.sa","す","ス","ja","ɯ","unsupported-language-phoneme"]
        ];
        for (const [index,ticket] of [25,27].entries()) {
          await assert.rejects(persistent.run(ticket,{change:mixed,renderTicket:ticket+1,
            keepOnPronunciationBlock:true}),error=>{
            assert.deepEqual(error.pronunciationIssues.map(d=>{
              assert.equal(d.route,error.recovery.voices.find(v=>v.voiceId===d.voiceId).route);
              assert.equal(d.alphabet,"ipa");
              assert.equal(d.symbol,d.requested);
              assert.ok(d.resolvedNoteId && d.startFrame<d.endFrame && d.rateHz===48000);
              return [d.voiceId,d.eventId,d.unitId,d.text,d.pronunciation,d.language,d.requested,d.code];
            }),expected.slice(index));
            return true;
          });
          check("stored");
          mixed.languagePolicies[middle]=structuredClone(change.languagePolicies[middle]);
        }
        assert.equal(await persistent.run(29,{change,renderTicket:30}),true);
        assert.deepEqual(recipient.read(48000,34000,6000),current);
        assert.deepEqual(recipient.exportRecast(),exported);
      } finally { await persistent.close(); }
      await assert.rejects(persistent.run(31),/unavailable/);
      const counts=trace.map(line=>JSON.parse(line));
      assert.deepEqual(counts.map(row=>row.ticket),[11,12,13,14,15,16,17,18,19,21,23,24,25,27,29,30]);
      assert.deepEqual(counts[0].renders.sort(),[...ids].sort());
      assert.deepEqual(counts.slice(1,7).map(row=>row.renders),[[],[lower],[],[],[],[]]);
      assert.deepEqual(counts[7].renders.sort(),[lower,middle].sort());
      assert.ok(counts.slice(8,11).every(row=>row.renders.length===0));
      assert.deepEqual(counts[11].renders.sort(),[lower,middle].sort());
      assert.ok(counts.slice(12).every(row=>row.renders.length===0));
      console.log("PASS en/es/ja preflight 3 then 2 issues, restored policies reuse exact cached cast");
      console.log("PASS preflight bank rejection, Japanese IPA refusal, no rejected renders, same-worker correction");
      console.log("PASS persistent engine render calls",JSON.stringify(counts),"cold PCM and export exact");
      console.log("PASS",old.format,"shared recast, fresh 3-voice IPA review, only lower changed, 1/2/0 missing, cold 3 x 6000 exact");
      break probe;
    }
    assert.deepEqual(await host.run(1,launch,policy),{mode:"local",ticket:1});
    const never=()=>assert.fail("incomplete bank report reached spare");
    const failure=(ticket,list,code="missing-bank")=>({protocol:hello.protocol,ticket,
      error:"resource unavailable",diagnostics:list.map(voiceId=>({voiceId,code}))});
    for (const [ticket,list,code] of [[2,[lower],"missing-bank"],[4,[middle,lead],"missing-bank"],
        [6,[lead],"bank-digest-mismatch"]]) {
      await assert.rejects(recipient.recover(hello,ticket,()=>failure(ticket,list,code),
        {...policy,timeoutMs:30000,retry:{ticket:ticket+1,hello:never,startupTimeoutMs:30000,exchange:never}}),
        error=>{
          assert.equal(error.code,"OSTF_INCOMPLETE_BANK_REPORT");
          assert.equal(error.ticket,ticket);
          assert.deepEqual(error.omitted,[{voiceId:list.includes(lead)?lower:lead,route:"alto"}]);
          return true;
        });
      check("local");
    }
    const held=()=>{
      const child=spawn(python,["-I","-B",file("check_exit_worker.py"),"--hold-before-commit",
        "--pin-profile","--event-plan","--preflight",...registration],
        {windowsHide:true,stdio:["pipe","pipe","pipe"]});
      createInterface({input:child.stderr}).on("line",line=>{
        if (line!=="region ready") return;
        lose(lower);
        child.stdin.write("resume\n");
      });
      return child;
    };
    assert.deepEqual(await host.run(8,held,{...policy,retry:{ticket:9,launch}}),
      {mode:"stored",ticket:9,missing:rows(shared)});
    check("stored");
    lose(middle);
    assert.deepEqual(await host.run(10,launch,policy),{mode:"stored",ticket:10,missing:rows(ids)});
    // Start with both registrations absent. Reinstall on the same worker
    // and submit two cold requests to verify request-time registration.
    const warm=await launchBankWorker(args);
    try {
      assert.deepEqual(Object.keys(warm.hello.missingBankPins).sort(),["alto","mid"]);
      restore(lower);
      assert.deepEqual(await host.run(11,launch,policy),{mode:"stored",ticket:11,missing:rows([middle])});
      check("stored");
      restore(middle);
      const jobs=[13,14].map(ticket=>({...take.request,ticket}));
      const replies=await warm.exchange(jobs);
      for (const [i,job] of jobs.entries())
        assert.deepEqual(receiveCast(job,replies[i],ids),reference);
    } finally { await warm.close(); }
    assert.deepEqual(await host.run(12,launch,policy),{mode:"local",ticket:12});
    check("local");
    console.log("PASS /5 shared alto plus independent mid, 3 partial reports refused before retry, 2/3/1/0 missing, same-worker return, 3 x 6000 exact");
    break probe;
  }
  const cli=(...params)=>execFileSync(process.execPath,[file("restore_cast.mjs"),...params],
    {encoding:"utf8",stdio:["pipe","pipe","pipe"],windowsHide:true,timeout:120000});
  const flags=["--event-plan","--preflight",...registration];
  const inspect=(digest,worker=true)=>JSON.parse(cli("--inspect",session,state.sha256,project,
    digest,...(worker ? ["--worker",python,source,...flags] : [])));
  function compare(out) {
    const order=JSON.parse(readFileSync(join(out,"voices.json"),"utf8"));
    assert.deepEqual(order,ids);
    const packets=new Map(order.map((id,i)=>[id,readFileSync(join(out,i+".pcm"))]));
    assert.deepEqual(packets,reference);
    return packets;
  }
  const wrong=(approved[0]==="0"?"1":"0")+approved.slice(1);
  for (const path of banks.values()) renameSync(path,path+".off");
  try {
    for (const path of banks.values()) assert.equal(existsSync(path),false);
    const offline=inspect(approved);
    assert.deepEqual(offline.playback,{verified:true,voiceOrder:ids});
    assert.equal(offline.resynthesis.checked,true);
    assert.equal(offline.resynthesis.ready,false);
    assert.deepEqual(offline.resynthesis.voices.map(v=>[v.voiceId,v.status]),
      ids.map(id=>[id,id===lead?"available":"missing-bank"]));
    assert.deepEqual(inspect(approved,false),{playback:offline.playback,resynthesis:{checked:false}});
    const refused=join(dir,"refused");
    assert.throws(()=>cli(python,source,session,state.sha256,refused,...flags),
      err=>err.stderr.includes("missing or changed route for "+middle));
    assert.equal(existsSync(refused),false);
    const out=join(dir,"saved-only");
    cli("--stored",project,session,state.sha256,out,approved);
    const saved=compare(out);
    if (native) {
      for (const id of ids) writeFileSync(join(dir,"saved-"+id.slice(6)),saved.get(id));
      execFileSync(join(native,"host.exe"),[join(native,"voice.clap"),"--trio-stored-recovery",dir],
        {stdio:"inherit",windowsHide:true,timeout:30000});
    }
    console.log("PASS fresh receiver, two missing banks, stored PCM exact, resynthesis refused");
  } finally {
    for (const path of banks.values()) renameSync(path+".off",path);
  }
  // Simulate an external host that already obtained a worker greeting.
  // No program paths or flags are ever read from the snapshot.
  const greetingPath=join(dir,"hello.json");
  function probe(...params) {
    const report=JSON.parse(cli("--inspect",session,state.sha256,project,approved,...params));
    assert.deepEqual(report.playback,{verified:true,voiceOrder:ids});
    return report.resynthesis;
  }
  const missing=probe("--worker",join(dir,"absent.exe"),source,...flags);
  assert.equal(missing.code,"worker-unavailable");
  assert.equal(missing.checked,false);
  assert.ok(!Object.hasOwn(missing,"ready"));
  const exited=probe("--worker",python,source,"--unknown-setting");
  assert.equal(exited.code,"worker-exit");
  const snapshot=()=>probe("--greeting",greetingPath,source);
  writeFileSync(greetingPath,"{");
  assert.equal(snapshot().code,"greeting-json");
  writeFileSync(greetingPath,JSON.stringify(hello));
  const matching=snapshot();
  assert.equal(matching.source,"snapshot");
  assert.equal(matching.ready,true);
  // A DAW may own its process or plug-in connection. Only the host sends
  // the prepared request. The receiver has no Python or bank arguments.
  const sent=join(dir,"job.json"),answerPath=join(dir,"response.json");
  const external=[source,session,state.sha256,greetingPath,"41"];
  const line=cli("--prepare-request",...external);
  assert.equal(line.split("\n").length,2);
  writeFileSync(sent,line);
  const job=JSON.parse(line);
  assert.equal(job.ticket,41);
  assert.deepEqual(job.eventPlan,take.request.eventPlan);
  const [live,answer]=run([job]);
  assert.ok(!answer.error,answer.error);
  writeFileSync(greetingPath,JSON.stringify(live));
  writeFileSync(answerPath,JSON.stringify(answer));
  const received=join(dir,"external");
  cli("--accept-reply",...external,sent,answerPath,received);
  compare(received);
  const invalid=join(dir,"external-refused");
  function refuse(pattern) {
    assert.throws(()=>cli("--accept-reply",...external,sent,answerPath,invalid),
      err=>pattern.test(err.stderr));
    assert.equal(existsSync(invalid),false);
  }
  writeFileSync(sent,JSON.stringify({...job,start:job.start+1}));
  refuse(/sent request differs/);
  writeFileSync(sent,line);
  writeFileSync(answerPath,JSON.stringify({...answer,ticket:40}));
  refuse(/stale ticket/);
  const altered=structuredClone(answer);
  const pcm=Buffer.from(altered.voices[middle].state,"base64");
  pcm[pcm.length-1]^=1;
  altered.voices[middle].state=pcm.toString("base64");
  writeFileSync(answerPath,JSON.stringify(altered));
  refuse(/regenerated audio differs/);
  writeFileSync(answerPath,JSON.stringify(answer));
  const unavailable=structuredClone(live);
  delete unavailable.routes.mid;
  writeFileSync(greetingPath,JSON.stringify(unavailable));
  refuse(/missing or changed route/);
  console.log("PASS host transport, 3 exact stems, shifted request, stale ticket and lost route refused");
  const other=structuredClone(hello);
  other.renderProfile.settingsId+=".other";
  writeFileSync(greetingPath,JSON.stringify(other));
  assert.equal(snapshot().code,"compatibility-check");

  // Register a valid alternative bank with a different version and digest.
  const newer=JSON.parse(readFileSync(banks.get(middle),"utf8"));
  newer.voicebank.version="2";
  const replacement=join(dir,"v2.json"), data=Buffer.from(JSON.stringify(newer));
  writeFileSync(replacement,data);
  const updated=[...flags];
  updated.splice(updated.indexOf(banks.get(middle)),2,replacement,hash(data));
  const mismatch=probe("--worker",python,source,...updated);
  assert.equal(mismatch.ready,false);
  assert.deepEqual(mismatch.voices[0].versions,{voicebank:{required:"1",offered:"2"}});
  assert.deepEqual(mismatch.voices[0].fields,["voicebank.version","voicebank.sha256"]);
  assert.ok(mismatch.voices.slice(1).every(v=>v.status==="available"));
  const changedHello=JSON.parse(execFileSync(python,args.slice(0,args.indexOf("--event-plan")).concat(updated),
    {input:"",encoding:"utf8",windowsHide:true,timeout:30000}));
  writeFileSync(greetingPath,JSON.stringify(changedHello));
  assert.throws(()=>cli("--prepare-request",...external),err=>err.stderr.includes("missing or changed route"));
  refuse(/missing or changed route/);
  const blocked=join(dir,"version-refused");
  assert.throws(()=>cli(python,source,session,state.sha256,blocked,...updated),
    err=>err.stderr.includes("missing or changed route for "+middle));
  assert.equal(existsSync(blocked),false);

  // The formant player has no model. Synthetic metadata exercises a model
  // version change without claiming that the modified state holds valid PCM.
  const fixture=JSON.parse(state.bytes);
  const model={id:"test.model",version:"1",sha256:hash("model")};
  fixture.cast.voices[middle].binding.model=model;
  const synthetic=Buffer.from(JSON.stringify(fixture)), path=join(dir,"model-state.json");
  writeFileSync(path,synthetic);
  const foreign=structuredClone(hello);
  foreign.routes.mid.model={...model,version:"2"};
  writeFileSync(greetingPath,JSON.stringify(foreign));
  const check=JSON.parse(cli("--inspect",path,hash(synthetic),project,approved,
    "--greeting",greetingPath,source));
  assert.equal(check.playback.verified,false);
  assert.equal(check.resynthesis.ready,false);
  assert.deepEqual(check.resynthesis.voices[0].versions,{model:{required:"1",offered:"2"}});
  console.log("PASS worker unavailable/exit, greeting JSON/profile, bank v2 refused, model metadata");
  const badArchive=inspect(wrong);
  assert.equal(badArchive.playback.verified,false);
  assert.equal(badArchive.resynthesis.ready,true);
  const fresh=join(dir,"fresh");
  cli(python,source,session,state.sha256,fresh,...flags);
  compare(fresh);
  console.log("PASS wrong archive refused independently, both banks restored, fresh PCM exact");
  console.log("PASS /5 three distinct stems, two edited curves and approved OSTFP");
  const worker=spawn(python,[...args,"--hybrid","--reuse-hybrid","--fallback",project,approved],
    {windowsHide:true,stdio:["pipe","pipe","inherit"]});
  const done=once(worker,"close"),timer=setTimeout(()=>worker.kill(),600000);
  const lines=createInterface({input:worker.stdout})[Symbol.asyncIterator]();
  const read=async()=>JSON.parse((await lines.next()).value);
  try {
    const greeting=await read();
    assert.deepEqual(greeting.hybridPreview.bankRoutes,["alto","mid"]);
    const offline=new Set();
    let ticket=0;
    // All three transport intervals cover precisely [34000,40000) at 48 kHz.
    // The resampled splits share a source sample near the edited step at 36000.
    const rates=[[48000,34000,2000,4000],[44100,31238,1839,3673],[96000,68001,3999,7999]];
    async function test([hz,first,a,b],before,after,allow,success=true,flipAgain=false) {
      let calls=0;
      const extents=[];
      const result=handle.renderWindows(raw,greeting,hz,first,[a,b],{
        isCurrent:()=>true,nextTicket:()=>++ticket,retryOnBankLoss:allow,
        async exchange(request) {
          extents.push([request.start,request.start+request.frames]);
          const missing=++calls===1 || (flipAgain && calls===3) ? before : after;
          for (const [id,path] of banks) {
            if (missing.includes(id)===offline.has(id)) continue;
            if (offline.has(id)) {renameSync(path+".off",path);offline.delete(id);}
            else {renameSync(path,path+".off");offline.add(id);}
          }
          worker.stdin.write(JSON.stringify(request)+"\n");
          const reply=await read();
          assert.ok(!reply.error,reply.error);
          assert.deepEqual(new Set(reply.missingBanks),new Set(missing));
          for (const id of ids) assert.equal(reply.voices[id].reuse.mode==="stored",missing.includes(id));
          return reply;
        }
      });
      if (success) {
        const packets=await result;
        assert.deepEqual([...packets.keys()],ids);
        assert.deepEqual(packets,reference);
        if (native) {
          const whole=handle.read(48000,handle.firstFrame,handle.endFrame-handle.firstFrame);
          for (const id of ids) {
            writeFileSync(join(dir,"whole-"+id.slice(6)),whole.packets.get(id));
            writeFileSync(join(dir,"region-"+id.slice(6)),packets.get(id));
          }
          writeFileSync(join(dir,"window.txt"),[hz,first,a+b].join(" "));
          execFileSync(join(native,"host.exe"),[join(native,"voice.clap"),"--trio-seek-rate",dir],
            {stdio:"inherit",windowsHide:true,timeout:30000});
        }
      } else await assert.rejects(result,flipAgain?/unstable recovery/:/changed audio source/);
      const stable=before.length===after.length && before.every(id=>after.includes(id));
      assert.equal(calls,!stable && (success || flipAgain)?3:2);
      assert.equal(extents[0][0],34000);
      assert.equal(extents[1][1],40000);
      assert.equal(extents[0][1]-extents[1][0],hz===48000?0:1);
      if (calls===3) assert.deepEqual(extents[2],[34000,40000]);
      console.log("PASS",hz,before,"->",after,success?"exact trio":flipAgain?"unstable refused":"loss disabled",extents);
    }
    for (const rate of rates) {
      await test(rate,[lower,middle],[lower],false);
      await test(rate,[lower],[middle],true);
      await test(rate,[middle],[lower,middle],true);
      const both=[middle,lower];
      await test(rate,both,both,false);
    }
    await test(rates[1],[lower],[middle],false,false);
    await test(rates[2],[lower,middle],[middle],true,false,true);
    worker.stdin.end();
    assert.equal((await done)[0],0);
  } finally {
    clearTimeout(timer);
    if (worker.exitCode===null) worker.kill();
    await done;
  }
} finally {rmSync(dir,{recursive:true,force:true});}
