// Offline host: review a pitch point, compare against an independently edited score.
import assert from "node:assert/strict";
import {execFileSync} from "node:child_process";
import {createHash} from "node:crypto";
import {existsSync,mkdirSync,readFileSync,writeFileSync,mkdtempSync,rmSync} from "node:fs";
import {fileURLToPath} from "node:url";
import {tmpdir} from "node:os";
import {join} from "node:path";
import {capture,wav} from "./audition_edits.mjs";
import {reopenCast,scoreEditRequest,reopenScorePreflight,saveReviewedCastState,restoreCastState,prepareReviewedCast,receiveCast,saveCastState,boundaryRequest} from "./cast_receiver.mjs";

const [python,native,out]=process.argv.slice(2);
const file=name=>fileURLToPath(new URL(name,import.meta.url));
const run=jobs=>execFileSync(python,["-I","-B","-X","utf8",file("cast_worker.py"),
  "--preflight","--pin-profile","--event-plan","--smooth-pickup-s"],{
  input:jobs.map(job=>JSON.stringify(job)+"\n").join(""),encoding:"utf8",
  maxBuffer:12000000,timeout:180000,windowsHide:true}).trim().split("\n").map(x=>JSON.parse(x));
const [hello]=run([]);
assert.equal(hello.pitchEdit,"clip-point-cents/1");
const raw=readFileSync(file("mixed.ostf")),lead="voice.lead",lower="voice.lower",ids=[lead,lower];
const hash=b=>createHash("sha256").update(b).digest("hex");
const point={version:1,sourceSha256:hash(raw),clipId:"clip.lead",voiceId:lead,
  noteId:"lead.a",curveId:"curve.lead",at:960,expectedCents:100,cents:-50};
const moves=[{voiceId:lead,left:"a.lead.1",right:"s.lead.2",fromFrame:102000,toFrame:103500}];
function job(ticket,source=raw) {
  return {protocol:hello.protocol,renderProfile:hello.renderProfile,ticket,score:source.toString("base64"),
    cast:{format:"offline-cast/1",sourceSha256:hash(source),voices:Object.fromEntries(
      ids.map(id=>[id,{route:"extended",binding:hello.routes.extended}]))},
    eventPlan:{format:hello.eventPlan,moves},start:21000,frames:231480};
}
const candidate={...job(1),preflight:hello.preflight};
delete candidate.start; delete candidate.frames;
candidate.eventPlan.pitchEdit=point;
candidate.languagePolicies=Object.fromEntries(ids.map(id=>[id,{
  singerBinding:hello.routes.extended,ipaByLanguage:{ja:["s","ɯ"],en:["ɑ"],es:["s","i"],zh:["y"],fr:["ɛ"]}
}]));
const [,report]=run([candidate]);
assert.equal(report.pitchEdit.pointFrame,60000);
assert.equal(report.pitchEdit.songTick,1920);
const edit=prepareReviewedCast(candidate,report,ids,3,21000,231480);
const seek=prepareReviewedCast(candidate,report,ids,4,54000,6000);
const bad=[{expectedCents:90},{at:480},{noteId:"other"},{cents:2401},{sourceSha256:"0".repeat(64)}]
  .map((fields,i)=>({...candidate,ticket:i+5,eventPlan:{...candidate.eventPlan,pitchEdit:{...point,...fields}}}));
const stale=structuredClone({...edit.request,ticket:10});
stale.eventPlan.pitchEdit.cents++;
const original=job(2);
const [,before,after,slice,...errors]=run([original,edit.request,seek.request,...bad,stale]);
for (const e of errors) assert.ok(e.error && !e.voices && !e.castReview);
assert.equal(errors.length,6);
const a=receiveCast(original,before,ids),b=edit.accept(after),short=seek.accept(slice);
{
  const saved=saveReviewedCastState(edit.request,after,ids);
  assert.equal(JSON.parse(saved.bytes).format,"offline-cast-state/5");
  const restore=(worker=hello,source=raw)=>restoreCastState(saved.bytes,saved.sha256,source,worker,1);
  assert.throws(()=>restore({...hello,pitchEdit:undefined}),/pitch capability/);
  assert.throws(()=>restore(hello,Buffer.concat([raw,Buffer.from(" ")])),/wrong saved score/);
  const reopened=restore();
  assert.deepEqual(reopened.request.eventPlan,edit.request.eventPlan);
  const [,fresh]=run([reopened.request]);
  assert.deepEqual(reopened.accept(fresh),b);
  const wrong=structuredClone(fresh);
  const pitch=wrong.eventPlan.pitchEdit;
  (pitch.points?.[0]??pitch).pointFrame++;
  assert.throws(()=>reopened.accept(wrong),/pitch timing/);
  console.log("PASS reviewed pitch recall",pitch.version,reopened.request.frames);
}
assert.notDeepEqual(a.get(lead),b.get(lead));
assert.deepEqual(a.get(lower),b.get(lower));
for (const id of ids) assert.deepEqual(short.get(id).subarray(24),b.get(id).subarray(24+66000,24+78000));
const changed=JSON.parse(raw);
changed.tracks[0].clips[0].vocalPerformances[0].pitchCurves[0].points[1].value=point.cents;
const direct=job(1,Buffer.from(JSON.stringify(changed)));
const [,cold]=run([direct]);
assert.deepEqual(b,receiveCast(direct,cold,ids));
const wrong=structuredClone(after);
wrong.eventPlan.pitchEdit.cents++;
assert.throws(()=>edit.accept(wrong),/pitch point/);
const wrongClock=structuredClone(after);
wrongClock.eventPlan.pitchEdit.pointFrame++;
assert.throws(()=>edit.accept(wrongClock),/differs from preflight/);
assert.throws(()=>boundaryRequest(edit.request,after,ids),/pending pitch/);
assert.throws(()=>saveCastState(edit.request,after,ids),/language policies/);
const dir=mkdtempSync(join(tmpdir(),"ostf-score-pitch-"));
try {
  const source=join(dir,"original.ostf"),proposal=join(dir,"proposal.json"),output=join(dir,"new.ostf");
  const take={request:edit.request,reply:after}, edits=scoreEditRequest(take.request,take.reply,ids);
  const write=(bytes,plan,dest=output)=>{
    writeFileSync(source,bytes);
    writeFileSync(proposal,JSON.stringify(plan));
    return JSON.parse(execFileSync(python,["-I","-B","-X","utf8",file("save_cast_events.py"),
      "--score",source,"--moves",proposal,"--output",dest],{stdio:"pipe",windowsHide:true}));
  };
  for (const fields of [{at:480},{cents:2401},{expectedCents:99},{curveId:"other"},
      {sourceSha256:"0".repeat(64)}]) {
    assert.throws(()=>write(raw,{...edits,pitchEdit:{...point,...fields}}),/pitch/);
    assert.ok(!existsSync(output));
  }
  assert.throws(()=>write(raw,{...edits,moves:[{...moves[0],toFrame:103501}]}),/boundary/);
  assert.ok(!existsSync(output));
  const timingOnly=join(dir,"timing.ostf");
  const legacy=boundaryRequest(original,before,ids);
  assert.deepEqual(scoreEditRequest(original,before,ids),legacy);
  const prior=write(raw,legacy,timingOnly);
  const legacyJob=reopenCast({request:original,reply:before},ids,prior,readFileSync(timingOnly),hello,1);
  const [,legacyReply]=run([legacyJob]);
  assert.deepEqual(receiveCast(legacyJob,legacyReply,ids),a);
  console.log("PASS boundary-only save and cold render");
  const receipt=write(raw,edits);
  assert.throws(()=>write(raw,edits),/File exists|Errno 17/);
  const saved=readFileSync(output);
  const expected=raw.toString().replace('"duration": 840','"duration": 870')
    .replace('"start": 1800','"start": 1830').replace(/("start": 1830,\s*"duration": )120/,(_,p)=>p+"90")
    .replace('"value": 100','"value": -50');
  assert.deepEqual(saved,Buffer.from(expected));
  assert.deepEqual(readFileSync(source),raw);
  const reopen=r=>reopenScorePreflight(take,ids,r,saved,hello,1);
  assert.throws(()=>reopen({...receipt,pitchEdit:{...point,cents:20}}),/stale pitch/);
  const next=reopen(receipt);
  assert.deepEqual(next.languagePolicies,candidate.languagePolicies);
  assert.ok(!next.eventPlan && !next.castReview && !next.knownStates);
  const [,review]=run([next]);
  const clean=prepareReviewedCast(next,review,ids,2,21000,231480);
  const [,answer]=run([clean.request]);
  assert.deepEqual(clean.accept(answer),b);
  const opaque=Buffer.from(" "+raw.toString().replace('"title":','"extra":0.1234567890123456789, "title":')
    .replace('"alphabet": "ipa"','"alphabet": "xsampa"'));
  assert.ok(opaque.includes("0.1234567890123456789") && opaque.includes("xsampa"));
  const only=join(dir,"point.ostf"),digest=hash(opaque);
  write(opaque,{sourceSha256:digest,rateHz:48000,moves:[],pitchEdit:{...point,sourceSha256:digest,cents:-32.5}},only);
  assert.deepEqual(readFileSync(only),Buffer.from(opaque.toString().replace('"value": 100','"value": -32.5')));
  console.log("PASS scoped point and joint save, exact unrelated bytes, fresh policy review and 2 x 231480 PCM");
} finally { rmSync(dir,{recursive:true,force:true}); }
assert.deepEqual(raw,readFileSync(file("mixed.ostf")));
console.log("PASS pitch + boundary, cold PCM, unchanged lower, 6000-frame seek, six refusals",
  JSON.stringify(after.voices[lead].reuse),JSON.stringify(after.voices[lower].reuse));
if (native) {
  const dir=mkdtempSync(join(tmpdir(),"ostf-point-"));
  try {
    const clips=[a,b].map(p=>capture(native,dir,p.get(lead)).subarray(0,2*39000));
    for (const p of [a,b]) capture(native,dir,p.get(lower));
    // Normalized autocorrelation over a 40 ms voiced window at song frame 57000.
    function frequency(pcm) {
      const x=i=>pcm.readInt16LE(2*(35040+i));
      const corr=lag=>{
        let sum=0,xx=0,yy=0;
        for (let i=0;i<1920;i++) {
          const a=x(i),b=x(i+lag);
          sum+=a*b;xx+=a*a;yy+=b*b;
        }
        return sum/Math.sqrt(xx*yy);
      };
      let k=90;
      for(let lag=91;lag<=130;lag++) if(corr(lag)>corr(k)) k=lag;
      assert.ok(k>90 && k<130 && corr(k)>0.75);
      const l=corr(k-1),m=corr(k),r=corr(k+1);
      return 48000/(k+0.5*(l-r)/(l-2*m+r));
    }
    const hz=clips.map(frequency);
    console.log("CLAP F0 Hz",hz);
    assert.ok(hz[0]>hz[1]+15);
    const targets=[before,after].map(reply=>{
      const segments=reply.voices[lead].events.flatMap(e=>e.scorePitchSegments);
      const p=segments.find(s=>s.startFrame<=57000 && 57000<s.endFrame);
      const cents=p.firstCents+(p.lastCents-p.firstCents)*(57000-p.startFrame)/(p.endFrame-p.startFrame-1);
      return 440*2**(cents/1200);
    });
    const errors=hz.map((v,i)=>1200*Math.log2(v/targets[i]));
    console.log("Score Hz",targets,"deviation cents",errors);
    assert.ok(errors.every(x=>Math.abs(x)<10));
    if (out) {
      for (const clip of clips) for (let i=0;i<480;i++) for (const j of [i,38999-i])
        clip.writeInt16LE(Math.round(clip.readInt16LE(2*j)*i/479),2*j);
      mkdirSync(out,{recursive:true});
      writeFileSync(join(out,"pitch-comparison.wav"),wav(Buffer.concat([clips[0],Buffer.alloc(33600),clips[1]])),{flag:"wx"});
    }
  } finally { rmSync(dir,{recursive:true,force:true}); }
}
