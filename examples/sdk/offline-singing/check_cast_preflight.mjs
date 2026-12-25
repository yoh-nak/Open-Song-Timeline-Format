// Independent host. Try a new singer on the same timed X-SAMPA input.
import assert from "node:assert/strict";
import {once} from "node:events";
import {createInterface} from "node:readline";
import {execFileSync,spawnSync,spawn} from "node:child_process";
import {createHash} from "node:crypto";
import {readFileSync,writeFileSync,existsSync,mkdtempSync,renameSync} from "node:fs";
import {dirname,join} from "node:path";
import {fileURLToPath} from "node:url";
import {renderWindowGroup} from "./clap/paired_worker.mjs";
import {bakeReviewedTake} from "./bake_preview.mjs";
import {assessCastRecall} from "./play_stored_cast.mjs";
import {retryCastSingers,retryCastSinger,retryCastNotation,prepareSingerPreflight,saveReviewedCastState,savePreviewCastState,saveCastState,readCastState,restoreCastState,prepareReviewedCast,receiveCastPreflight,receiveCast} from "./cast_receiver.mjs";

const [python,bank,pin]=process.argv.slice(2);
const path=name=>fileURLToPath(new URL(name,import.meta.url));
const guest=path("alto.formants.json");
const guestPin=createHash("sha256").update(readFileSync(guest)).digest("hex");
const worker=["-I","-B","-X","utf8",path("cast_worker.py"),"--pin-profile","--event-plan","--bank","limited",bank,pin,"--bank","guest",guest,guestPin];
const run=(jobs,enable=true)=>execFileSync(python,enable?[...worker,"--preflight"]:worker,{
  input:jobs.map(j=>JSON.stringify(j)+"\n").join(""),encoding:"utf8",timeout:150000,windowsHide:true
}).trim().split("\n").map(line=>JSON.parse(line));
const [hello]=run([]);
assert.equal(hello.preflight,"offline-cast-preflight/1");
assert.equal(hello.languagePolicies,"ipa-by-language/1");
const lead="voice.lead", lower="voice.lower", ids=[lead,lower];
const score=JSON.parse(readFileSync(path("mixed.ostf")));
const phone=score.tracks[0].clips[0].vocalPerformances[0].phonemeEvents[2];
phone.alphabet="xsampa";
const move={voiceId:lead,left:"a.lead.1",right:"s.lead.2",fromFrame:102000,toFrame:103500};
function ask(ticket,route,symbol="A") {
  phone.symbol=symbol;
  const raw=Buffer.from(JSON.stringify(score));
  const voices=Object.fromEntries(ids.map(id=>{
    const key=id===lead?route:"extended";
    return [id,{route:key,binding:hello.routes[key]}];
  }));
  return {protocol:hello.protocol,ticket,preflight:hello.preflight,renderProfile:hello.renderProfile,
    score:raw.toString("base64"),eventPlan:{format:hello.eventPlan,moves:[move]},
    cast:{format:"offline-cast/1",sourceSha256:createHash("sha256").update(raw).digest("hex"),voices}};
}
const jobs=[ask(1,"extended"),ask(2,"limited"),ask(3,"limited","unknown"),{...ask(4,"extended"),frames:1}];
const [,ok,blocked,unknown,bad]=run(jobs);
assert.equal(ok.supported,true,ok.error);
assert.equal(receiveCastPreflight(jobs[0],ok)[lead].eventCount,7);
assert.equal(jobs[0].score,jobs[1].score);
assert.equal(blocked.supported,false,blocked.error);
const checks=receiveCastPreflight(jobs[1],blocked);
assert.equal(checks[lower].status,"supported");
assert.equal(checks[lower].languageStatus,"not-declared");
assert.equal(checks[lead].status,"blocked");
const [issue]=checks[lead].diagnostics;
assert.deepEqual([issue.code,issue.symbol,issue.ipa,issue.eventId,issue.endFrame],
  ["unsupported-phoneme","A","ɑ","a.lead.1",103500]);
assert.equal(unknown.checks[lead].diagnostics[0].code,"unmapped-token");
assert.equal(receiveCastPreflight(jobs[2],unknown)[lower].status,"unchecked");
// Exercise the Node projection with the Python worker's complete token
// table. The simulated failure tests conversion only, not engine coverage.
if (process.argv[5]) {
  const pairs=Object.entries(JSON.parse(process.argv[5]));
  assert.ok(pairs.length);
  for (const [token,ipa] of pairs) {
    const job=ask(2,"limited",token);
    const probe=structuredClone(blocked);
    probe.sourceSha256=job.cast.sourceSha256;
    const d=probe.checks[lead].diagnostics[0];
    Object.assign(d,{symbol:token,ipa});
    receiveCastPreflight(job,probe);
    d.ipa=ipa+"!";
    assert.throws(()=>receiveCastPreflight(job,probe),/preflight/);
  }
  console.log("PASS Python to Node X-SAMPA table",pairs.length,"tokens and mismatches");
}
const twoBad=ask(37,"extended","unknown");
const malformed=JSON.parse(Buffer.from(twoBad.score,"base64"));
const other=malformed.tracks[1].clips[0].vocalPerformances[0].phonemeEvents[0];
Object.assign(other,{alphabet:"xsampa",symbol:"missing"});
const rawBad=Buffer.from(JSON.stringify(malformed));
twoBad.score=rawBad.toString("base64");
twoBad.cast.sourceSha256=createHash("sha256").update(rawBad).digest("hex");
const [,twoIssues]=run([twoBad]);
assert.ok(!twoIssues.error,twoIssues.error);
const rejected=receiveCastPreflight(twoBad,twoIssues);
assert.deepEqual(ids.map(id=>rejected[id].diagnostics[0].symbol),["unknown","missing"]);
for (const mutate of [
  (r,d)=>d.code="unsupported-notation",
  (r,d)=>d.performanceId="wrong",
  (r,d)=>d.startFrame=0,
  (r,d)=>r.checks[lead].diagnostics.push(d),
  r=>Object.assign(r.checks[lower],{status:"unchecked",diagnostics:[]}),
  r=>r.checks[lower].phonemeStatus="supported"
]) {
  const r=structuredClone(twoIssues);
  mutate(r,r.checks[lead].diagnostics[0]);
  assert.throws(()=>receiveCastPreflight(twoBad,r),/preflight/);
}
const falseAlarm=structuredClone(unknown);
falseAlarm.sourceSha256=jobs[0].cast.sourceSha256;
falseAlarm.ticket=jobs[0].ticket;
falseAlarm.checks[lead].diagnostics[0].symbol="A";
assert.throws(()=>receiveCastPreflight(jobs[0],falseAlarm),/preflight/);
console.log("PASS two unmapped voices and seven invalid notation reports");
const pcm={...ask(5,"extended"),start:103501,frames:5000};
delete pcm.preflight;
const [,again,live]=run([jobs[1],pcm]);
assert.deepEqual(receiveCastPreflight(jobs[1],again),checks);
const [,clean]=run([pcm],false);
assert.deepEqual(receiveCast(pcm,live,ids),receiveCast(pcm,clean,ids));
console.log("PASS render after rejected singer matches fresh 5000-frame pair");
assert.throws(()=>prepareReviewedCast(jobs[1],blocked,ids,6,103501,5000),/no approved/);
assert.throws(()=>prepareReviewedCast(jobs[0],ok,ids,1,103501,5000),/stale ticket/);
const reviewed=prepareReviewedCast(jobs[0],ok,ids,6,103501,5000);
const second=prepareReviewedCast(jobs[0],ok,ids,7,104501,4000);
const changed=[8,9,10,11].map(ticket=>structuredClone({...reviewed.request,ticket}));
changed[0].cast.voices[lead]=jobs[1].cast.voices[lead];
changed[1].eventPlan.moves[0].toFrame=103550;
changed[2].castReview.reviewSha256="0".repeat(64);
changed[3].castReview.bindingSha256="0".repeat(64);
const [,firstSlice,secondSlice,...deniedSlices]=run([reviewed.request,second.request,...changed]);
const a=reviewed.accept(firstSlice), b=second.accept(secondSlice);
assert.deepEqual(a,receiveCast(pcm,clean,ids));
for (const id of ids) assert.deepEqual(a.get(id).subarray(24+2000),b.get(id).subarray(24));
for (const denied of deniedSlices) {
  assert.match(denied.error,/stale cast review/);
  assert.ok(!denied.voices);
}
assert.equal(deniedSlices.length,4);
assert.throws(()=>reviewed.accept({...firstSlice,castReview:null}),/wrong cast review/);
console.log("PASS two reviewed seeks, fresh PCM parity, changed selection, move, digests and echo refused");
assert.match(bad.error,/preflight/);
assert.throws(()=>receiveCast(jobs[0],ok,ids));
for (const mutate of [r=>r.ticket++,r=>r.checks[lead].selection=hello.routes.extended,
    r=>r.checks[lead].diagnostics[0].eventId="a.lower",r=>r.supported=true,
    r=>r.moves[0].actualFrame++,r=>r.voices={}]) {
  const r=structuredClone(blocked);
  mutate(r);
  assert.throws(()=>receiveCastPreflight(jobs[1],r),/preflight/);
}
const [legacy,denied]=run([jobs[0]],false);
assert.ok(!legacy.preflight && denied.error && !denied.voices);
console.log("PASS cast preflight",JSON.stringify(issue));

// This inventory is supplied by the host, not inferred from a model name.
function multilingual(ticket,route="extended") {
  const candidate=ask(ticket,route);
  candidate.languagePolicies=Object.fromEntries(ids.map(id=>[id,{
    singerBinding:structuredClone(candidate.cast.voices[id].binding),
    ipaByLanguage:{ja:["s","ɯ"],en:["ɑ"],es:["s","i"],zh:["y"],fr:["ɛ"]},
  }]));
  return candidate;
}
const all=multilingual(12), spanish=multilingual(13), missing=multilingual(14);
spanish.languagePolicies[lead].ipaByLanguage.es=["i"];
delete missing.languagePolicies[lead].ipaByLanguage.en;
const both=multilingual(15,"limited");
delete both.languagePolicies[lead].ipaByLanguage.en;
const ambiguous=multilingual(16), edited=JSON.parse(Buffer.from(ambiguous.score,"base64"));
edited.lyrics.units[0].phonetics.push({alphabet:"ipa",language:"es",symbols:["s","i"]});
const bytes=Buffer.from(JSON.stringify(edited));
ambiguous.score=bytes.toString("base64");
ambiguous.cast.sourceSha256=createHash("sha256").update(bytes).digest("hex");
const stale=multilingual(17);
stale.languagePolicies[lower].singerBinding.singer.version="2";
const partial=multilingual(18);
delete partial.languagePolicies[lower];
const candidates=[all,spanish,missing,both,ambiguous,stale,partial];
const [,ready,es,en,double,unsure,invalid,incomplete]=run(candidates);
for (const [i,result] of [ready,es,en,double,unsure].entries()) {
  assert.ok(!result.error,result.error);
  receiveCastPreflight(candidates[i],result);
  assert.equal(result.supported,i===0);
}
assert.equal(ready.checks[lead].languageStatus,"supported");
assert.equal(es.checks[lead].phonemeStatus,"supported");
assert.equal(es.checks[lead].languageStatus,"blocked");
assert.equal(es.checks[lower].languageStatus,"supported");
assert.deepEqual(es.checks[lead].diagnostics.map(d=>[d.code,d.eventId,d.language,d.startFrame]),
  [["unsupported-language-phoneme","s.lead.2","es",103500]]);
assert.deepEqual(en.checks[lead].diagnostics.map(d=>[d.code,d.inputAlphabet,d.inputSymbol]),
  [["unsupported-language","xsampa","A"]]);
assert.deepEqual(double.checks[lead].diagnostics.map(d=>d.code).sort(),
  ["unsupported-language","unsupported-phoneme"]);
assert.equal(double.checks[lead].phonemeStatus,"blocked");
assert.equal(unsure.checks[lower].diagnostics[0].code,"unresolved-language");
assert.ok(invalid.error && incomplete.error && !invalid.castReview && !incomplete.castReview);
const forged=structuredClone(es);
forged.checks[lead].languageStatus="supported";
assert.throws(()=>receiveCastPreflight(spanish,forged),/preflight/);
// Each forged reason is plausible against the inventory alone.
for (const [job,response,patch] of [
  [spanish,es,{language:"fr"}],
  [spanish,es,{source:"ɑ",requested:"ɑ"}],
  [missing,en,{source:"i",requested:"i"}],
  [missing,en,{language:"de"}],
  [ambiguous,unsure,{language:"es",code:"unsupported-language-phoneme",requested:"ɯ"}]
]) {
  const copy=structuredClone(response);
  Object.assign(copy.checks[lead].diagnostics[0],patch);
  assert.throws(()=>receiveCastPreflight(job,copy),/preflight/);
}
const duplicated=structuredClone(es);
duplicated.checks[lead].diagnostics.push(structuredClone(es.checks[lead].diagnostics[0]));
assert.throws(()=>receiveCastPreflight(spanish,duplicated),/preflight/);
const omitted=structuredClone(ready);
omitted.ticket=spanish.ticket;
omitted.languagePolicies=spanish.languagePolicies;
assert.throws(()=>receiveCastPreflight(spanish,omitted),/preflight/);
const wrongPhone=structuredClone(double);
wrongPhone.checks[lead].diagnostics.find(d=>d.code==="unsupported-phoneme").ipa="i";
assert.throws(()=>receiveCastPreflight(both,wrongPhone),/preflight/);
console.log("PASS rejected wrong IPA, X-SAMPA projection, language, missing and duplicate inventory diagnostics");
const selected=prepareReviewedCast(all,ready,ids,19,103501,5000);
const changedPolicy=structuredClone({...selected.request,ticket:20});
changedPolicy.languagePolicies[lead].ipaByLanguage.es.push("e");
const stripped=structuredClone({...selected.request,ticket:21});
delete stripped.languagePolicies;
const [,rendered,changedAnswer,strippedAnswer]=run([selected.request,changedPolicy,stripped]);
assert.ok(!rendered.error,rendered.error);
assert.deepEqual(selected.accept(rendered),a);
assert.match(changedAnswer.error,/stale cast review/);
assert.match(strippedAnswer.error,/stale cast review/);
assert.throws(()=>selected.accept({...rendered,languagePolicies:undefined}),/language policy/);
console.log("PASS host ja/en/es/zh/fr, es-only s, unknown language, dual failures, reviewed PCM and policy drift");

const order=[lower,lead], source=Buffer.from(all.score,"base64");
const oldPreview=savePreviewCastState(pcm,live,ids);
const restoredPreview=restoreCastState(oldPreview.bytes,oldPreview.sha256,source,hello,pcm.ticket);
assert.deepEqual(restoredPreview.accept(live),a);
console.log("PASS /3 preview still resolves without language policies");
const saved=saveReviewedCastState(selected.request,rendered,order);
const reopen=(greeting=hello)=>restoreCastState(saved.bytes,saved.sha256,source,greeting,1);
assert.deepEqual(reopen().request.languagePolicies,all.languagePolicies);
assert.deepEqual(reopen().request.eventPlan,all.eventPlan);
assert.throws(()=>reopen({...hello,preflight:undefined}),/preflight capability/);
assert.throws(()=>reopen({...hello,languagePolicies:undefined}),/preflight capability/);
assert.throws(()=>reopen({...hello,eventPlan:undefined}),/event plan/);
assert.throws(()=>saveCastState(selected.request,rendered,order),/language policies/);
assert.throws(()=>saveReviewedCastState(pcm,clean,ids),/reviewed local/);
const changedTicks=structuredClone(rendered);
changedTicks.ticket=1;
changedTicks.eventPlan.moves[0].toTick++;
assert.throws(()=>reopen().accept(changedTicks),/boundary timing/);
const digest=data=>createHash("sha256").update(data).digest("hex");
for (const mutate of [s=>delete s.languagePolicies[lower],
    s=>s.languagePolicies[lead].singerBinding.singer.version="2",
    s=>s.languagePolicies[lower].ipaByLanguage.ja.push("s"),
    s=>delete s.castReview]) {
  const bad=JSON.parse(saved.bytes);
  mutate(bad);
  const raw=Buffer.from(JSON.stringify(bad));
  assert.throws(()=>readCastState(raw,digest(raw)),/state/);
}
// Restart with only host-owned score, approved state, worker options and local engines.
const dir=mkdtempSync(join(dirname(bank),"review-")), original=join(dir,"original.ostf"), stateFile=join(dir,"review.json");
writeFileSync(original,source);
const restore=(state,out)=>{
  writeFileSync(stateFile,state);
  execFileSync(process.execPath,[path("restore_cast.mjs"),python,original,stateFile,digest(state),
    join(dir,out),"--preflight","--event-plan"],{windowsHide:true,timeout:120000,stdio:"pipe"});
};
const staleTable=JSON.parse(saved.bytes);
staleTable.languagePolicies[lead].ipaByLanguage.es.push("e");
assert.throws(()=>restore(Buffer.from(JSON.stringify(staleTable)),"stale"),
  e=>e.stderr.toString().includes("stale cast review"));
assert.ok(!existsSync(join(dir,"stale")));
restore(saved.bytes,"fresh");
assert.deepEqual(JSON.parse(readFileSync(join(dir,"fresh","voices.json"))),order);
for (const [i,id] of order.entries())
  assert.deepEqual(readFileSync(join(dir,"fresh",i+".pcm")),a.get(id));
console.log("PASS cold /4 language review and preview, reverse order, stale inventory refused",saved.bytes.length);

const plain=multilingual(22), meta=multilingual(23);
delete plain.eventPlan;
meta.eventPlan={format:hello.eventPlan};
const [,plainReport,metaReport]=run([plain,meta]);
const requests=[plain,meta].map((job,i)=>prepareReviewedCast(job,
  i?metaReport:plainReport,ids,24+i,103501,5000).request);
const [,plainReply,metaReply]=run(requests);
for (const [i,request] of requests.entries()) {
  const reply=i?metaReply:plainReply;
  const state=saveReviewedCastState(request,reply,ids);
  const cold=restoreCastState(state.bytes,state.sha256,source,i?hello:{...hello,eventPlan:undefined},request.ticket);
  assert.deepEqual(cold.request,request);
  assert.deepEqual(cold.accept(reply),receiveCast(request,reply,ids));
}
console.log("PASS /4 preserves absent vs metadata-only event plan");

const take={request:selected.request,reply:rendered};
const replace=(route,source=take)=>({
  voiceId:lead,current:structuredClone(source.request.cast.voices[lead]),
  selection:{route,binding:hello.routes[route]},
  policy:{singerBinding:hello.routes[route],ipaByLanguage:structuredClone(all.languagePolicies[lead].ipaByLanguage)}
});
const recheck=(ticket,change)=>prepareSingerPreflight(take,ids,hello,ticket,change);
const change=replace("guest"), next=recheck(26,change);
change.policy.ipaByLanguage.es.length=0;
assert.deepEqual(next.languagePolicies[lead].ipaByLanguage.es,["s","i"]);
assert.deepEqual(next.cast.voices[lower],all.cast.voices[lower]);
assert.deepEqual(next.languagePolicies[lower],all.languagePolicies[lower]);
assert.deepEqual(next.eventPlan,all.eventPlan);
assert.equal(next.score,all.score);
for (const k of ["castReview","start","frames","known","stored"]) assert.ok(!(k in next));
assert.throws(()=>recheck(27,{...replace("guest"),current:next.cast.voices[lead]}),/stale singer/);
assert.throws(()=>recheck(27,{...replace("guest"),policy:all.languagePolicies[lead]}),/language policy/);
assert.throws(()=>recheck(27,change),/language policy/);
assert.throws(()=>recheck(19,replace("guest")),/stale singer ticket/);
const restricted=replace("guest");
restricted.policy.ipaByLanguage.es=["i"];
const noS=recheck(27,restricted), noA=recheck(28,replace("limited"));
const [,approved,deniedS,deniedA]=run([next,noS,noA]);
assert.deepEqual(receiveCastPreflight(noS,deniedS)[lead].diagnostics.map(d=>[d.code,d.eventId,d.startFrame]),
  [["unsupported-language-phoneme","s.lead.2",103500]]);
assert.deepEqual(receiveCastPreflight(noA,deniedA)[lead].diagnostics.map(d=>[d.code,d.inputSymbol??d.symbol,d.endFrame]),
  [["unsupported-phoneme","A",103500]]);
assert.throws(()=>prepareReviewedCast(noS,deniedS,ids,29,90000,18000),/no approved/);
const baseline=prepareReviewedCast(all,ready,ids,29,90000,18000);
const switched=prepareReviewedCast(next,approved,ids,30,90000,18000);
const [,oldPCM,newPCM]=run([baseline.request,switched.request]);
const oldPackets=baseline.accept(oldPCM),newPackets=switched.accept(newPCM);
assert.deepEqual(newPackets.get(lower),oldPackets.get(lower));
assert.notDeepEqual(newPackets.get(lead),oldPackets.get(lead));
const audition={request:switched.request,reply:newPCM};
const back=prepareSingerPreflight(audition,ids,hello,31,replace("extended",audition));
assert.deepEqual(back,{...all,ticket:31});
const [,backReport]=run([back]);
const reverted=prepareReviewedCast(back,backReport,ids,32,90000,18000);
const [,revertedPCM]=run([reverted.request]);
assert.deepEqual(reverted.accept(revertedPCM),oldPackets);
console.log("PASS 5-language singer switch, edited X-SAMPA/IPA boundary, 2 refusals, lower unchanged, reverse PCM exact");

// One shared lyric, two voices. Keep the old IPA candidate for the lower
// voice and select the new token only on the lead's timed event.
const manual=structuredClone({...all,ticket:33});
const document=JSON.parse(Buffer.from(manual.score,"base64"));
const unit=document.lyrics.units.find(u=>u.id==="u.1");
assert.deepEqual([unit.text,unit.pronunciation],["ah","ah"]);
unit.phonetics.push({alphabet:"ipa",language:"en",symbols:["i"]});
const target=document.tracks[0].clips[0].vocalPerformances[0].phonemeEvents[2];
assert.deepEqual([target.id,target.symbol,target.alphabet],["a.lead.1","A","xsampa"]);
target.symbol="i";
const updated=Buffer.from(JSON.stringify(document));
manual.score=updated.toString("base64");
manual.cast.sourceSha256=createHash("sha256").update(updated).digest("hex");
const allowed=structuredClone({...manual,ticket:34});
allowed.languagePolicies[lead].ipaByLanguage.en.push("i");
const [,refusal,approval]=run([manual,allowed]);
assert.ok(!refusal.error,refusal.error);
assert.deepEqual(receiveCastPreflight(manual,refusal)[lead].diagnostics.map(d=>
  [d.eventId,d.language,d.requested,d.startFrame,d.endFrame]),[["a.lead.1","en","i",60000,103500]]);
assert.equal(refusal.checks[lower].status,"supported");
assert.ok(approval.supported,approval.error);
const corrected=prepareReviewedCast(allowed,approval,ids,35,90000,18000);
const staleEdit=structuredClone({...corrected.request,ticket:36,castReview:baseline.request.castReview});
const [,fresh,expired]=run([corrected.request,staleEdit]);
assert.match(expired.error,/stale cast review/);
const afterEdit=corrected.accept(fresh);
assert.deepEqual(afterEdit.get(lower),oldPackets.get(lower));
assert.notDeepEqual(afterEdit.get(lead),oldPackets.get(lead));
console.log("PASS manual lead X-SAMPA A to i, unchanged reading, lower PCM exact, stale approval rejected");

// Repair a namespaced IPA event first, then an unknown X-SAMPA token.
// The host never overwrites its active document or adopts a partial review.
const broken=structuredClone({...all,ticket:38});
const draft=JSON.parse(Buffer.from(broken.score,"base64"));
const leadEvent=draft.tracks[0].clips[0].vocalPerformances[0].phonemeEvents[0];
const lowerEvent=draft.tracks[1].clips[0].vocalPerformances[0].phonemeEvents[0];
leadEvent.namespace="example.v1";
Object.assign(lowerEvent,{alphabet:"xsampa",symbol:"missing"});
const input=Buffer.from(JSON.stringify(draft));
broken.score=input.toString("base64");
broken.cast.sourceSha256=createHash("sha256").update(input).digest("hex");
broken.castBytes=Buffer.from(JSON.stringify(broken.cast,null,2)).toString("base64");
const before=structuredClone(broken);
const [,errors]=run([broken]);
assert.ok(!errors.error,errors.error);
const fix={sourceSha256:broken.cast.sourceSha256,voiceId:lead,eventId:leadEvent.id,ipa:"s"};
for (const patch of [{sourceSha256:all.cast.sourceSha256},{voiceId:lower},{eventId:"a.lead"},
                     {ipa:"s i"},{ipa:""}])
  assert.throws(()=>retryCastNotation(broken,errors,39,{...fix,...patch}),/notation correction|IPA token/);
assert.throws(()=>retryCastNotation(broken,errors,38,fix),/stale ticket/);
const half=retryCastNotation(broken,errors,39,fix);
assert.deepEqual(broken,before);
assert.ok(!("castReview" in half));
assert.deepEqual(JSON.parse(Buffer.from(half.castBytes,"base64")),half.cast);
const [,pending]=run([half]);
assert.ok(!pending.error,pending.error);
const rows=receiveCastPreflight(half,pending);
assert.equal(rows[lead].status,"unchecked");
assert.equal(rows[lower].diagnostics[0].code,"unmapped-token");
assert.throws(()=>prepareReviewedCast(half,pending,ids,40,90000,18000),/no approved/);
assert.throws(()=>retryCastNotation(half,pending,40,fix),/stale/);
const done=retryCastNotation(half,pending,40,{sourceSha256:half.cast.sourceSha256,
  voiceId:lower,eventId:lowerEvent.id,ipa:"ɯ"});
assert.equal(done.score,all.score);
assert.deepEqual(done.languagePolicies,all.languagePolicies);
assert.deepEqual(done.eventPlan,all.eventPlan);
assert.throws(()=>receiveCastPreflight(done,pending),/preflight/);
const [,review]=run([done]);
assert.ok(review.supported,review.error);
const resumed=prepareReviewedCast(done,review,ids,41,90000,18000);
const [,audio]=run([resumed.request]);
assert.deepEqual(resumed.accept(audio),oldPackets);
assert.deepEqual(broken,before);
console.log("PASS manual notation repair 2 to 1 to 0, immutable original, exact score and 2 x 18000 frames");

// Include both repaired events and the 120 to 60 BPM change at 36000.
const early=prepareReviewedCast(done,review,ids,42,21000,18000);
const cleanEarly=prepareReviewedCast(all,ready,ids,43,21000,18000);
const [,pickup]=run([early.request]);
const [,cleanPickup]=run([cleanEarly.request]);
const packets=early.accept(pickup);
assert.deepEqual(packets,cleanEarly.accept(cleanPickup));
for (const [voice,id,ipa,first,last] of [[lead,"s.lead","s",21000,24000],
                                       [lower,"a.lower","ɯ",24000,60000]]) {
  const e=pickup.voices[voice].events.find(event=>event.eventId===id);
  assert.deepEqual([e.requestedIPA,e.startFrame,e.endFrame],[ipa,first,last]);
  const offset=24+2*e.offsetFrames;
  assert.ok(packets.get(voice).subarray(offset,offset+2*e.frameCount).some(v=>v!==0));
}
console.log("PASS non-silent corrected pickup and lower vowel, exact PCM across tempo change");

// Correct the notation first. The selected bank has no ɑ, so the host
// must explicitly choose another singer for just the rejected voice.
const limitedDraft=multilingual(44,"limited");
const unrecognized=ask(44,"limited","unknown");
limitedDraft.score=unrecognized.score;
limitedDraft.cast=unrecognized.cast;
limitedDraft.castBytes=Buffer.from(JSON.stringify(limitedDraft.cast)).toString("base64");
const [,notationError]=run([limitedDraft]);
const fixed=retryCastNotation(limitedDraft,notationError,45,{
  sourceSha256:limitedDraft.cast.sourceSha256,voiceId:lead,eventId:"a.lead.1",ipa:"ɑ"
});
const [,missingVowel]=run([fixed]);
const rejectedVowel=receiveCastPreflight(fixed,missingVowel);
assert.deepEqual(rejectedVowel[lead].diagnostics.map(d=>[d.eventId,d.code,d.ipa]),
  [["a.lead.1","unsupported-phoneme","ɑ"]]);
assert.equal(rejectedVowel[lower].status,"supported");
assert.throws(()=>prepareReviewedCast(fixed,missingVowel,ids,46,90000,18000),/no approved/);
const originalFixed=structuredClone(fixed);
const choose={...replace("guest",{request:fixed}),sourceSha256:fixed.cast.sourceSha256};
const retrySinger=(patch={})=>retryCastSinger(fixed,missingVowel,hello,46,{...choose,...patch});
assert.throws(()=>retryCastSinger(limitedDraft,notationError,hello,46,
  {...choose,sourceSha256:limitedDraft.cast.sourceSha256}),/no matching singer refusal/);
assert.throws(()=>retrySinger({sourceSha256:limitedDraft.cast.sourceSha256}),/no matching/);
assert.throws(()=>retrySinger({voiceId:lower}),/no matching/);
assert.throws(()=>retrySinger({current:all.cast.voices[lead]}),/stale singer/);
assert.throws(()=>retrySinger({selection:choose.current}),/unchanged/);
assert.throws(()=>retrySinger({policy:fixed.languagePolicies[lead]}),/language policy/);
assert.throws(()=>retrySinger({selection:{...choose.selection,route:"absent"}}),/changed route/);
assert.throws(()=>retryCastSinger(fixed,missingVowel,hello,45,choose),/stale singer ticket/);
const switchedJob=retrySinger();
assert.deepEqual(fixed,originalFixed);
assert.equal(switchedJob.score,fixed.score);
assert.deepEqual(switchedJob.eventPlan,fixed.eventPlan);
assert.deepEqual(switchedJob.cast.voices[lower],fixed.cast.voices[lower]);
assert.deepEqual(switchedJob.languagePolicies[lower],fixed.languagePolicies[lower]);
assert.deepEqual(JSON.parse(Buffer.from(switchedJob.castBytes,"base64")),switchedJob.cast);
assert.equal(switchedJob.cast.voices[lead].route,"guest");
assert.ok(!("castReview" in switchedJob));
const [,newReview]=run([switchedJob]);
assert.ok(newReview.supported,newReview.error);
const newTake=prepareReviewedCast(switchedJob,newReview,ids,47,90000,18000);
const [,newAudio]=run([newTake.request]);
const recovered=newTake.accept(newAudio);
assert.deepEqual(recovered,newPackets);
assert.deepEqual(recovered.get(lower),oldPackets.get(lower));
assert.notDeepEqual(recovered.get(lead),oldPackets.get(lead));
assert.deepEqual(fixed,originalFixed);
console.log("PASS unknown to IPA ɑ, limited refusal, explicit guest retry, 8 guards, guest X-SAMPA PCM exact");

// One engine refusal and one host language restriction on the same vowel.
const pair=structuredClone({...fixed,ticket:48});
delete pair.languagePolicies[lower].ipaByLanguage.en;
const pairBefore=structuredClone(pair);
const [,bothDenied]=run([pair]);
const refusals=receiveCastPreflight(pair,bothDenied);
assert.deepEqual(ids.map(id=>refusals[id].diagnostics.map(d=>d.code)),
  [["unsupported-phoneme"],["unsupported-language"]]);
const assign=(voiceId,route)=>({
  voiceId,sourceSha256:pair.cast.sourceSha256,current:structuredClone(pair.cast.voices[voiceId]),
  selection:{route,binding:hello.routes[route]},
  policy:{singerBinding:hello.routes[route],ipaByLanguage:structuredClone(all.languagePolicies[voiceId].ipaByLanguage)}
});
const mainChange=assign(lead,"extended"), harmonyChange=assign(lower,"guest");
const batchRetry=changes=>retryCastSingers(pair,bothDenied,hello,49,changes);
assert.throws(()=>batchRetry([]),/invalid singer retry list/);
assert.throws(()=>batchRetry([mainChange,mainChange]),/duplicate singer/);
for (const [patch,reason] of [
  [{sourceSha256:limitedDraft.cast.sourceSha256},/no matching/],
  [{current:mainChange.current},/stale singer/],
  [{policy:mainChange.policy},/language policy/],
  [{selection:{...harmonyChange.selection,route:"absent"}},/changed route/]
]) assert.throws(()=>batchRetry([mainChange,{...harmonyChange,...patch}]),reason);
assert.deepEqual(pair,pairBefore);
const batchJob=batchRetry([harmonyChange,mainChange]);
assert.deepEqual(batchJob,batchRetry([mainChange,harmonyChange]));
const oneJob=retryCastSinger(pair,bothDenied,hello,50,mainChange);
const [,batchOK,oneLeft]=run([batchJob,oneJob]);
assert.ok(batchOK.supported,batchOK.error);
const remaining=receiveCastPreflight(oneJob,oneLeft);
assert.deepEqual(ids.map(id=>remaining[id].status),["supported","blocked"]);
assert.throws(()=>prepareReviewedCast(oneJob,oneLeft,ids,51,90000,18000),/no approved/);
assert.throws(()=>retryCastSinger(oneJob,oneLeft,hello,51,mainChange),/no matching/);
const secondJob=retryCastSinger(oneJob,oneLeft,hello,51,harmonyChange);
assert.deepEqual(secondJob,{...batchJob,ticket:51});
assert.deepEqual(secondJob.cast.voices[lead],oneJob.cast.voices[lead]);
assert.deepEqual(secondJob.languagePolicies[lead],oneJob.languagePolicies[lead]);
const [,secondOK]=run([secondJob]);
assert.deepEqual(secondOK.castReview,batchOK.castReview);
const together=prepareReviewedCast(batchJob,batchOK,ids,52,90000,18000);
const successive=prepareReviewedCast(secondJob,secondOK,ids,53,90000,18000);
const [,togetherReply]=run([together.request]);
const [,successiveReply]=run([successive.request]);
const togetherPCM=together.accept(togetherReply);
assert.deepEqual(togetherPCM,successive.accept(successiveReply));
assert.deepEqual(togetherPCM.get(lead),oldPackets.get(lead));
assert.notDeepEqual(togetherPCM.get(lower),oldPackets.get(lower));
assert.deepEqual(pair,pairBefore);
console.log("PASS batch and sequential singer retries, 2 to 1 to 0, 6 invalid batches, cold 2 x 18000 PCM exact");

// The archive stores the full score. Keep both digests outside the project.
const bundle=bakeReviewedTake(python,{request:together.request,reply:togetherReply},ids,
  ["--bank","guest",guest,guestPin]);
const archivePath=join(dir,"batch.ostfp"), archiveState=join(dir,"batch.json");
writeFileSync(archivePath,bundle.project.bytes,{flag:"wx"});
writeFileSync(archiveState,bundle.state.bytes,{flag:"wx"});
const stateBytes=readFileSync(archiveState), statePin=bundle.state.sha256;
const projectPin=bundle.project.sha256;
assert.equal(digest(readFileSync(archivePath)),projectPin);
assert.deepEqual(bundle.score,Buffer.from(batchJob.score,"base64"));
const storedState=readCastState(stateBytes,statePin);
assert.deepEqual(storedState.cast,batchJob.cast);
assert.deepEqual(storedState.languagePolicies,batchJob.languagePolicies);
assert.deepEqual(storedState.castReview,batchOK.castReview);
const assess=(greeting,approval=projectPin)=>
  assessCastRecall(stateBytes,statePin,bundle.score,greeting,archivePath,approval);
const offline=assess(null);
assert.equal(offline.resources.status,"no-worker");
assert.ok(offline.playback.ready && !offline.automaticFallback);
assert.deepEqual(offline.handle.saved(),togetherPCM);
const unavailable=worker.slice();
unavailable[unavailable.indexOf(guest)]=join(dir,"absent-guest.json");
const missingHello=JSON.parse(execFileSync(python,[...unavailable,"--preflight"],{
  input:"",encoding:"utf8",windowsHide:true,timeout:30000}));
const fallback=assess(missingHello);
assert.deepEqual(fallback.resources.voices.map(v=>[v.voiceId,v.status]),
  [[lead,"available"],[lower,"missing-bank"]]);
assert.ok(!fallback.resources.ready && fallback.automaticFallback);
assert.deepEqual(fallback.handle.saved(),togetherPCM);
assert.throws(()=>restoreCastState(stateBytes,statePin,bundle.score,missingHello,54),/missing or changed route/);
const wrong=assess(missingHello,statePin);
assert.ok(!wrong.playback.ready && !wrong.automaticFallback && !wrong.handle);
const available=assess(hello,statePin);
assert.ok(available.resources.ready && !available.playback.ready);
const local=restoreCastState(stateBytes,statePin,bundle.score,hello,55);
const [,localReply]=run([local.request]);
assert.deepEqual(local.accept(localReply),togetherPCM);
// Check another region outside the saved audition with the restored bank.
const seek=fallback.handle.prepareSeek(bundle.score,hello,56,48000,21000,18000);
const [,seekReply]=run([seek.request]);
assert.deepEqual(seek.accept(seekReply),offline.handle.read(48000,21000,18000).packets);
console.log("PASS batch /4 OSTFP offline, registered guest loss, wrong approval rejected, local recall and independent seek exact");

// A cancelled read still owns its place in the serial stream. A wrong
// ticket or failed exchange must not be delivered to a waiting seek.
for (const failure of ["ticket","disconnect"]) {
  const drain=Promise.withResolvers();
  let sent=0;
  const stream=offline.handle.createWindowSession(bundle.score,hello,{
    nextTicket:()=>++sent,
    async exchange(request) {
      await drain.promise;
      if (failure==="disconnect") throw Error("transport disconnected");
      return {protocol:request.protocol,ticket:request.ticket+1};
    }
  });
  const queued=()=>stream.render(48000,90000,[6000,12000]);
  const old=queued(), waiting=queued();
  assert.equal(await old,null);
  assert.equal(sent,1);
  drain.resolve();
  await assert.rejects(waiting,failure==="ticket"?/mismatched window response/:/transport disconnected/);
  await assert.rejects(queued(),/closed window session/);
  assert.equal(sent,1);
}
console.log("PASS cancelled stream closes on stale ticket and disconnect before dispatching queued seek");

// A fresh trace worker with only the guest file absent. Count actual
// render exchanges, independently of the reported per-stem reuse labels.
const traceArgs=["-I","-B","-X","utf8",path("check_exit_worker.py"),"--count-renders",
  "--bank","guest",join(dir,"absent-guest.json"),guestPin,"--trace-archive",archivePath,projectPin];
// Keep the same pinned score and archive across a real second-fragment timeout.
const children=[];
const launchGroup=args=>{
  if (children.length) {
    const previous=children.at(-1);
    assert.ok(previous.exitCode!==null || previous.signalCode!==null);
  }
  const child=spawn(python,args,{windowsHide:true,stdio:["pipe","pipe","pipe"]});
  children.push(child);
  return child;
};
const stallArgs=traceArgs.filter(arg=>arg!=="--count-renders");
const seekSizes=[6000,12000], seekSource=Buffer.from(bundle.score);
const retry=renderWindowGroup(offline.handle,seekSource,()=>{
  if (!children.length) return launchGroup([...stallArgs,"--stall-ticket","2"]);
  return launchGroup(traceArgs);
},48000,90000,seekSizes,{timeoutMs:18000,reconnect:true});
seekSizes.reverse();
seekSource.fill(0);
const resumedGroup=await retry;
assert.equal(children.length,2);
assert.deepEqual(resumedGroup.recovery,{reason:"timeout",phase:"window",lastTicket:2});
assert.deepEqual(resumedGroup.windows.map(w=>[w.receipt.ticket,w.receipt.frameCount]),
  [[3,6000],[4,12000]]);
assert.ok(resumedGroup.windows.every(w=>w.receipt.storedProjectSha256===projectPin));
assert.deepEqual(resumedGroup.packets,togetherPCM);
assert.equal(resumedGroup.retried,false);
console.log("PASS stalled second fragment closed before reconnect, fresh tickets 3/4, exact pinned 2x18000 PCM");

// A restarted connection can have a different file registration status.
const availableArgs=traceArgs.map(arg=>arg===join(dir,"absent-guest.json")?guest:arg);
const beforeExit=(args,ticket)=>[...args.filter(arg=>arg!=="--count-renders"),"--exit-ticket",String(ticket)];
async function reconnectBanks(from,to,allow,stop=2) {
  const initial=children.length;
  try {
    return await renderWindowGroup(offline.handle,bundle.score,
      ()=>launchGroup(children.length===initial?beforeExit(from,stop):to),
      48000,90000,[6000,12000],{timeoutMs:60000,reconnect:true,retryOnBankLoss:allow});
  } finally {
    assert.equal(children.length,initial+2);
  }
}
for (const lost of [true,false]) {
  const result=await reconnectBanks(lost?availableArgs:traceArgs,lost?traceArgs:availableArgs,lost);
  assert.deepEqual(result.recovery,{reason:"disconnected",phase:"window",lastTicket:2,
    bankChanges:[{voiceId:lower,route:"guest",from:lost?"available":"missing",to:lost?"missing":"available"}]});
  assert.deepEqual(result.windows.map(w=>w.receipt.ticket),[3,4]);
  assert.deepEqual(result.packets,togetherPCM);
  for (const {receipt} of result.windows) {
    assert.equal(receipt.storedProjectSha256,lost?projectPin:null);
    assert.deepEqual(receipt.voices.filter(v=>v.mode==="stored").map(v=>v.voiceId),lost?[lower]:[]);
  }
}
await assert.rejects(reconnectBanks(availableArgs,traceArgs,false,1),/bank loss on reconnect/);
const otherPin=traceArgs.map(arg=>arg===guestPin?"0".repeat(64):arg);
await assert.rejects(reconnectBanks(availableArgs,otherPin,true,1),/missing or changed route|registration/);
const otherProject=traceArgs.map(arg=>arg===projectPin?statePin:arg);
await assert.rejects(reconnectBanks(availableArgs,otherProject,true,1),/registration/);
console.log("PASS reconnect guest loss and return, explicit opt-in, wrong bank pin and archive refused");
const greeting=JSON.parse(execFileSync(python,traceArgs,{input:"",encoding:"utf8",windowsHide:true}));
const intervals=[[48000,90000,18000],[48000,21000,18000],[96000,180001,513]];
const plans=intervals.map((window,i)=>fallback.handle.prepareSeek(bundle.score,greeting,57+i,...window));
const traced=spawnSync(python,traceArgs,{encoding:"utf8",windowsHide:true,timeout:120000,
  input:plans.map(p=>JSON.stringify(p.request)+"\n").join("")});
assert.equal(traced.status,0,traced.stderr);
const [started,...answers]=traced.stdout.trim().split(/\r?\n/).map(line=>JSON.parse(line));
assert.deepEqual(started,greeting);
assert.equal(answers.length,plans.length);
assert.deepEqual(traced.stderr.trim().split(/\r?\n/).map(line=>JSON.parse(line)),
  [{ticket:57,renders:[lead]},{ticket:58,renders:[]},{ticket:59,renders:[]}]);
for (const [i,answer] of answers.entries()) {
  assert.ok(!answer.error,answer.error);
  const {packets,receipt}=plans[i].acceptWithReceipt(answer);
  const [rateHz,startFrame,frameCount]=intervals[i];
  assert.deepEqual(receipt.transport,{rateHz,startFrame,frameCount});
  assert.equal(receipt.storedProjectSha256,projectPin);
  assert.equal(receipt.stateSha256,statePin);
  assert.deepEqual(receipt.voices.map(v=>[v.voiceId,v.route,v.mode,v.packetSha256]),
    [[lead,"extended",i?"reused":"full",digest(packets.get(lead))],
     [lower,"guest","stored",digest(packets.get(lower))]]);
  assert.deepEqual(packets,offline.handle.read(...intervals[i]).packets);
  const forged=structuredClone(answer);
  forged.voices[lead].reuse.mode="stored";
  assert.throws(()=>plans[i].acceptWithReceipt(forged),/wrong preview source/);
}
console.log("PASS batch hybrid 48/96 kHz verified receipts, lead 1/0/0 renders, lower always stored");

// Begin with an absent pinned registration and retain one worker and
// startup greeting throughout. Only test-owned bank copies are changed.
const livePath=join(dir,"absent-guest.json");
const child=spawn(python,traceArgs,{windowsHide:true,stdio:["pipe","pipe","pipe"]});
const closed=once(child,"close"), timer=setTimeout(()=>child.kill(),120000);
const lines=createInterface({input:child.stdout})[Symbol.asyncIterator]();
const traces=[];
createInterface({input:child.stderr}).on("line",line=>traces.push(line));
const readReply=async()=>JSON.parse((await lines.next()).value);
try {
  const startup=await readReply();
  assert.deepEqual(startup,greeting);
  const session=fallback.handle.createSeekSession(bundle.score,startup);
  const abandoned=session.prepare(60,48000,90000,18000);
  session.cancel();
  assert.throws(()=>abandoned.accept({}),/consumed/);
  assert.throws(()=>session.prepare(60,48000,90000,18000),/stale/);
  const outdated=session.prepare(61,48000,90000,18000);
  const restored=[{voiceId:lower,route:"guest",from:"stored",to:"local"}];
  const lost=[{voiceId:lower,route:"guest",from:"local",to:"stored"}];
  async function probe(ticket,expected,changes=[]) {
    const plan=session.prepare(ticket,48000,90000,18000);
    child.stdin.write(JSON.stringify(plan.request)+"\n");
    const response=await readReply();
    if (expected===null) {
      assert.deepEqual(response.diagnostics,[{voiceId:lower,code:"bank-digest-mismatch"}]);
      assert.throws(()=>plan.accept(response));
    } else {
      assert.ok(!response.error,response.error);
      const {packets,receipt,changes:actual}=plan.accept(response);
      assert.deepEqual(packets,togetherPCM);
      assert.deepEqual(actual,changes);
      assert.deepEqual(receipt.voices.map(v=>v.mode),expected);
      assert.equal(receipt.storedProjectSha256,expected.includes("stored")?projectPin:null);
      receipt.voices[1].mode="modified by consumer";
    }
    assert.throws(()=>plan.accept(response),/consumed/);
  }
  await probe(62,["full","stored"]);
  assert.throws(()=>outdated.accept({}),/superseded/);
  writeFileSync(livePath,readFileSync(guest),{flag:"wx"});
  await probe(63,["reused","full"],restored);
  await probe(64,["reused","reused"]);
  renameSync(livePath,livePath+".away");
  await probe(65,["reused","stored"],lost);
  writeFileSync(livePath,Buffer.concat([readFileSync(guest),Buffer.from(" ")]),{flag:"wx"});
  await probe(66,null);
  writeFileSync(livePath,readFileSync(guest));
  await probe(67,["reused","full"],restored);
} finally {
  child.stdin.end();
  await closed;
  clearTimeout(timer);
}
const history=traces.map(line=>JSON.parse(line));
console.log("Hybrid session trace",JSON.stringify(history));
assert.deepEqual(history.map(row=>row.ticket),[62,63,64,65,66,67]);
assert.deepEqual(history.map(row=>row.renders.sort()),[[lead],[lower],[],[],[],[lower]]);
console.log("PASS persistent hybrid recovery, verified changes, mismatch stopped before render");
