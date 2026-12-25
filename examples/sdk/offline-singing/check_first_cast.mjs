// An external host owns the transport, singer selection and job tickets.
import assert from "node:assert/strict";
import {checkLiveSwitch,checkEditedRecovery} from "./check_live_switch.mjs";
import {createReviewedSeekPlayer} from "./cast_receiver.mjs";
import {execFileSync} from "node:child_process";
import {createHash} from "node:crypto";
import {existsSync,mkdtempSync,readFileSync,rmSync,writeFileSync} from "node:fs";
import {tmpdir} from "node:os";
import {join} from "node:path";
import {fileURLToPath} from "node:url";

const python=process.argv[2], file=name=>fileURLToPath(new URL(name,import.meta.url));
const dir=mkdtempSync(join(tmpdir(),"ostf-first-"));
const hash=b=>createHash("sha256").update(b).digest("hex");
const bank=file("alto.formants.json");
const flags=["--preflight","--event-plan","--bank","alto",bank,hash(readFileSync(bank))];
const opts={encoding:"utf8",maxBuffer:8388608,timeout:120000,windowsHide:true,stdio:["pipe","pipe","pipe"]};
const cli=(...args)=>execFileSync(process.execPath,[file("restore_cast.mjs"),...args],opts);
const worker=(input="")=>execFileSync(python,["-I","-B","-X","utf8",file("cast_worker.py"),
  "--pin-profile",...flags],{...opts,input}).trim().split("\n").map(x=>JSON.parse(x));
const write=(name,value)=>{
  const path=join(dir,name);
  writeFileSync(path,typeof value==="string"?value:JSON.stringify(value));
  return path;
};
try {
  const [hello]=worker();
  const lead="voice.lead",lower="voice.lower";
  const route=write("routes.json",[[lower,"alto"],[lead,"extended"]]);
  const inventory={ja:["s","ɯ"],en:["ɑ"],es:["s","i"],zh:["y"],fr:["ɛ"]};
  const library=[
    {singerBinding:hello.routes.extended,ipaByLanguage:inventory},
    {singerBinding:hello.routes.alto,ipaByLanguage:inventory},
    {singerBinding:hello.routes["compact-wide"],ipaByLanguage:{...inventory,es:["s"]}}
  ];
  assert.ok(library.every(row=>row.singerBinding));
  const catalog=write("singers.json",library);
  const base=[file("mixed.ostf"),write("hello.json",hello),route,"1"];
  const send=(name,line)=>{
    assert.equal(line.split("\n").length,2);
    const [live,reply]=worker(line);
    assert.deepEqual(live,hello);
    assert.ok(!reply.error,reply.error);
    return [write(name+".json",line),write(name+"-reply.json",reply)];
  };
  const review=[...base,...send("check",cli("--first-preflight",...base))];
  assert.equal(JSON.parse(cli("--first-check",...review)).supported,true);
  const render=[...review,"2","34000","6000"];
  const pair=send("render",cli("--first-render",...render));
  const out=join(dir,"out");
  const accept=()=>cli("--first-accept",...render,...pair,out).trim();
  write("routes.json",[[lower,"extended"],[lead,"extended"]]);
  assert.throws(accept,e=>/changed since dispatch/.test(e.stderr));
  assert.equal(existsSync(out),false);
  for (const invalid of [[[lower,"missing"]],[[lead,"alto"],[lead,"extended"]]]) {
    write("routes.json",invalid);
    assert.throws(()=>cli("--first-preflight",...base),e=>/unavailable route/.test(e.stderr));
  }
  write("routes.json",[[lower,"alto"],[lead,"extended"]]);
  assert.throws(()=>cli("--first-render",...review,"1","34000","6000"),e=>/stale ticket/.test(e.stderr));
  const pin=accept(),state=join(out,"state.json"),again=join(dir,"recall");
  assert.equal(pin,hash(readFileSync(state)));
  cli(python,base[0],state,pin,again,...flags);
  const recallArgs=[base[0],state,pin,base[1],"7"];
  const recall=send("recall",cli("--prepare-request",...recallArgs));
  const viaHost=join(dir,"host-recall");
  assert.equal(cli("--with-receipt","--accept-reply",...recallArgs,...recall,viaHost),"");
  const player=createReviewedSeekPlayer();
  player.connect(readFileSync(state),pin,readFileSync(base[0]),hello,job=>{
    assert.deepEqual(job,JSON.parse(readFileSync(recall[0])));
    return JSON.parse(readFileSync(recall[1]));
  });
  player.select(34000,6000);
  const accepted=await player.dispatchWithReceipt(7);
  assert.deepEqual(JSON.parse(readFileSync(join(viaHost,"receipt.json"))),
    {format:"offline-cast-receipt/1",...accepted.receipt,writtenStateSha256:null});
  assert.equal(existsSync(join(out,"receipt.json")),false);
  player.close();
  console.log("PASS external bank CLI receipt matches in-process player");
  assert.deepEqual(JSON.parse(readFileSync(join(out,"voices.json"))),[lower,lead]);
  for (const name of ["0.pcm","1.pcm"]) {
    const packet=readFileSync(join(out,name));
    assert.equal(packet.length,12024);
    assert.equal(packet.readBigUInt64LE(16),34000n);
    assert.deepEqual(packet,readFileSync(join(again,name)));
    assert.deepEqual(packet,readFileSync(join(viaHost,name)));
  }
  assert.notDeepEqual(readFileSync(join(out,"0.pcm")),readFileSync(join(out,"1.pcm")));
  console.log("PASS first take: external bank and built-in, 2 exact stems, fresh recall and selection guards");
  write("routes.json",[[lower,"extended"],[lead,"extended"]]);
  base[3]="3";
  const select=[...base,"--singer-policies",catalog];
  const switched=[...select,...send("switch",cli("--first-preflight",...select)),"4","34000","6000"];
  const changed=send("changed",cli("--first-render",...switched));
  const next=join(dir,"switched");
  assert.throws(()=>cli("--first-accept",...switched,changed[0],pair[1],next),
    e=>/stale ticket/.test(e.stderr));
  assert.equal(existsSync(next),false);
  const switchedPin=cli("--first-accept",...switched,...changed,next).trim();
  const selected=JSON.parse(readFileSync(join(next,"state.json")));
  assert.deepEqual(selected.languagePolicies,{[lower]:library[0],[lead]:library[0]});
  assert.deepEqual(readFileSync(join(out,"1.pcm")),readFileSync(join(next,"1.pcm")));
  assert.notDeepEqual(readFileSync(join(out,"0.pcm")),readFileSync(join(next,"0.pcm")));
  console.log("PASS new lower singer changes only the lower stem, old reply refused");
  await checkLiveSwitch(python,flags,readFileSync(base[0]),out,pin,next,switchedPin);
  write("routes.json",[[lower,"alto"],[lead,"extended"]]);
  const raw=readFileSync(base[0]);
  const point={voiceId:lower,clipId:"clip.lower",noteId:"lower.a",curveId:"curve.lower",
    at:480,expectedCents:100,cents:-20};
  const pitchEdit={version:2,sourceSha256:hash(raw),points:[point]};
  const move={voiceId:lead,left:"a.lead.1",right:"s.lead.2",fromFrame:102000,toFrame:103500};
  const plan={format:hello.eventPlan,moves:[move],pitchEdit};
  const policies={
    [lower]:{singerBinding:hello.routes.alto,ipaByLanguage:inventory},
    [lead]:{singerBinding:hello.routes.extended,ipaByLanguage:inventory}
  };
  const policyPath=write("languages.json",policies);
  const aliases=["compact-wide","alto","extended"];
  const list=write("choices.json",aliases);
  const common=[...base.slice(0,3),"21","--singer-policies",catalog];
  const args=[...common,lower,list];
  const lines=cli("--first-candidates",...args);
  const requests=lines.trim().split("\n").map(line=>JSON.parse(line));
  assert.deepEqual(requests.map(r=>r.ticket),[21,22,23]);
  for (const r of requests) {
    assert.equal(r.preflight,hello.preflight);
    assert.ok(!("frames" in r) && !("start" in r));
    assert.equal(r.cast.voices[lead].route,"extended");
  }
  const [live,...reports]=worker(lines);
  assert.deepEqual(live,hello);
  assert.ok(reports.every(r=>!r.error && !("voices" in r)));
  const batch=rows=>rows.map(row=>JSON.stringify(row)).join("\n")+"\n";
  const sent=write("sent.jsonl",lines), replies=write("reply.jsonl",batch(reports));
  const compare=()=>JSON.parse(cli("--first-compare",...args,sent,replies));
  const result=compare();
  assert.equal(result.voiceId,lower);
  assert.deepEqual(result.results.map(r=>[r.route,r.supported]),
    [["compact-wide",false],["alto",true],["extended",true]]);
  assert.equal(result.results[0].checks[lower].diagnostics[0].eventId,"a.lower.2");
  assert.ok(result.results.every(r=>r.checks[lead].status==="supported"));
  const rejected=fn=>assert.throws(fn,e=>e.status!==0 && e.stdout==="");
  for (const bad of [reports.slice(1),[reports[1],reports[0],reports[2]]]) {
    write("reply.jsonl",batch(bad));
    rejected(compare);
  }
  write("reply.jsonl",batch(reports));
  write("routes.json",[[lower,"alto"],[lead,"alto"]]);
  rejected(compare);
  write("routes.json",[[lower,"alto"],[lead,"extended"]]);
  for (const bad of [["alto","alto"],["alto","missing"]]) {
    write("choices.json",bad);
    rejected(()=>cli("--first-candidates",...args));
  }
  write("choices.json",aliases);
  // The host explicitly picks extended. Reuse that preflight, no second review.
  const pick=result.results.findIndex(r=>r.route==="extended");
  write("routes.json",[[lower,"extended"],[lead,"extended"]]);
  const selectedReview=[...base.slice(0,3),String(result.results[pick].ticket),
    "--singer-policies",catalog,write("selected-job.json",requests[pick]),
    write("selected-review.json",reports[pick]),"24","34000","6000"];
  const selectedPair=send("selected-render",cli("--first-render",...selectedReview));
  const compared=join(dir,"compared");
  cli("--first-accept",...selectedReview,...selectedPair,compared);
  for (const name of ["0.pcm","1.pcm"])
    assert.deepEqual(readFileSync(join(next,name)),readFileSync(join(compared,name)));
  console.log("PASS 3 candidates, 2 supported, 5 comparison refusals, selected take exact");
  write("routes.json",[[lower,"alto"],[lead,"extended"]]);
  const inactive=[...base.slice(0,3),"18","--singer-policies",catalog];
  const choose=()=>cli("--first-preflight",...inactive);
  assert.deepEqual(JSON.parse(choose()).languagePolicies,policies);
  assert.throws(()=>cli("--first-preflight",...inactive,"--language-policies",policyPath),
    e=>/either singer or voice/.test(e.stderr));
  write("singers.json",[...library,library[1]]);
  assert.throws(choose,e=>/ambiguous singer policy for voice.lower/.test(e.stderr));
  const staleLibrary=structuredClone(library);
  staleLibrary[1].singerBinding.voicebank.version="2";
  write("singers.json",staleLibrary);
  assert.throws(choose,e=>/missing singer policy for voice.lower/.test(e.stderr));
  write("singers.json",library);
  write("routes.json",[[lower,"compact-wide"],[lead,"extended"]]);
  const unused=structuredClone(library);
  unused[2].ipaByLanguage.es=["i"];
  write("singers.json",unused);
  const allowed=[...inactive,...send("allowed-singer",choose())];
  const checkedSwitch=JSON.parse(cli("--first-check",...allowed));
  assert.equal(checkedSwitch.supported,true);
  assert.equal(checkedSwitch.checks[lower].languageStatus,"supported");
  write("singers.json",library);
  inactive[3]="19";
  const limitedReview=[...inactive,...send("limited-singer",choose())];
  const deniedSwitch=JSON.parse(cli("--first-check",...limitedReview));
  assert.equal(deniedSwitch.supported,false);
  assert.equal(deniedSwitch.checks[lead].status,"supported");
  assert.deepEqual(deniedSwitch.checks[lower].diagnostics.map(d=>[d.code,d.language,d.eventId,d.startFrame]),
    [["unsupported-language-phoneme","es","a.lower.2",108000]]);
  assert.throws(()=>cli("--first-render",...limitedReview,"20","34000","6000"),
    e=>/no approved pronunciation review/.test(e.stderr));
  const retained=join(dir,"retained");
  cli(python,base[0],join(next,"state.json"),switchedPin,retained,...flags);
  for (const name of ["0.pcm","1.pcm"])
    assert.deepEqual(readFileSync(join(next,name)),readFileSync(join(retained,name)));
  console.log("PASS singer inventory lookup, lower es /i/ blocked, prior two stems recovered exactly");
  write("routes.json",[[lower,"alto"],[lead,"extended"]]);
  const edited=[...base.slice(0,3),"8","--event-plan",write("plan.json",plan),
    "--language-policies",policyPath];
  const invalidPolicy=(value,pattern)=>{
    write("languages.json",value);
    assert.throws(()=>cli("--first-preflight",...edited),e=>pattern.test(e.stderr));
  };
  invalidPolicy({[lead]:policies[lead]},/voice set differs/);
  invalidPolicy({...policies,[lower]:policies[lead]},/singer differs for voice.lower/);
  const duplicate=structuredClone(policies);
  duplicate[lower].ipaByLanguage={...inventory,es:["s","s"]};
  invalidPolicy(duplicate,/invalid IPA inventory for voice.lower/);
  write("languages.json",policies);
  write("routes.json",[[lower,"extended"],[lead,"extended"]]);
  assert.throws(()=>cli("--first-preflight",...edited),e=>/singer differs for voice.lower/.test(e.stderr));
  write("routes.json",[[lower,"alto"],[lead,"extended"]]);
  const oldHello={...hello};
  delete oldHello.languagePolicies;
  write("hello.json",oldHello);
  assert.throws(()=>cli("--first-preflight",...edited),e=>/lacks language policy/.test(e.stderr));
  write("hello.json",hello);
  write("plan.json",{...plan,pitchEdit:{...pitchEdit,sourceSha256:"0".repeat(64)}});
  assert.throws(()=>cli("--first-preflight",...edited),e=>/unsupported pitch/.test(e.stderr));
  write("plan.json",plan);
  const checked=[...edited,...send("events",cli("--first-preflight",...edited))];
  const report=JSON.parse(cli("--first-check",...checked));
  assert.equal(report.supported,true);
  assert.equal(report.moves[0].actualFrame,103500);
  for (const id of [lead,lower]) assert.equal(report.checks[id].languageStatus,"supported");
  const limited=structuredClone(policies);
  limited[lead].ipaByLanguage={...inventory,es:["i"]};
  write("languages.json",limited);
  assert.throws(()=>cli("--first-check",...checked),e=>/changed since dispatch/.test(e.stderr));
  write("languages.json",policies);
  assert.equal(report.pitchEdit.points[0].cents,-20);
  const window=[...checked,"9","34000","72000"];
  write("plan.json",{...plan,moves:[{...move,toFrame:103000}]});
  assert.throws(()=>cli("--first-render",...window),e=>/changed since dispatch/.test(e.stderr));
  write("plan.json",plan);
  const jobs=send("events-render",cli("--first-render",...window));
  const receipt=JSON.parse(readFileSync(jobs[1]));
  const forged=structuredClone(receipt);
  forged.eventPlan.moves[0].toTick++;
  const dest=join(dir,"edited");
  assert.throws(()=>cli("--first-accept",...window,jobs[0],write("forged.json",forged),dest),
    e=>/boundary timing differs|invalid event plan/.test(e.stderr));
  assert.equal(existsSync(dest),false);
  const digest=cli("--first-accept",...window,...jobs,dest).trim();
  assert.deepEqual(JSON.parse(readFileSync(join(dest,"state.json"))).languagePolicies,policies);
  await checkEditedRecovery(python,flags,raw,dest,digest);
  // All candidates share the same score and the same two edits, on
  // opposite sides of the 120 -> 60 BPM change.
  const timed=[...base.slice(0,3),"31","--event-plan",edited[5],"--singer-policies",catalog];
  const compareArgs=[...timed,lower,list];
  const timedLines=cli("--first-candidates",...compareArgs);
  const timedJobs=timedLines.trim().split("\n").map(line=>JSON.parse(line));
  const [editedHello,...answers]=worker(timedLines);
  assert.deepEqual(editedHello,hello);
  const sentPath=write("timed.jsonl",timedLines);
  const compareEdits=rows=>JSON.parse(cli("--first-compare",...compareArgs,sentPath,
    write("timed-replies.jsonl",batch(rows))));
  const comparison=compareEdits(answers);
  assert.deepEqual(comparison.results.map(r=>r.supported),[false,true,true]);
  for (const row of comparison.results) {
    assert.deepEqual(row.timing.moves,report.moves);
    assert.deepEqual(row.timing.pitchEdit,report.pitchEdit);
    assert.equal(row.timing.pitchEdit.points[0].pointFrame,36000);
    assert.equal(row.timing.moves[0].actualFrame,103500);
  }
  for (const mutate of [r=>r.moves[0].toTick++,r=>r.pitchEdit.points[0].pointFrame++,
                        r=>r.pitchEdit.points[0].firstPhoneFrame++]) {
    const inconsistent=structuredClone(answers);
    mutate(inconsistent[2]);
    rejected(()=>compareEdits(inconsistent));
  }
  // Even identical wrong times on every candidate must fail.
  const unanimous=structuredClone(answers);
  for (const row of unanimous) row.pitchEdit.points[0].pointFrame++;
  rejected(()=>compareEdits(unanimous));
  write("plan.json",{...plan,moves:[{...move,toFrame:103000}]});
  rejected(()=>compareEdits(answers));
  write("plan.json",plan);
  const chosen=comparison.results.findIndex(r=>r.route==="alto");
  const confirm=[...timed];
  confirm[3]=String(comparison.results[chosen].ticket);
  const selectedWindow=[...confirm,write("selected-timed.json",timedJobs[chosen]),
    write("selected-timed-review.json",answers[chosen]),"34","34000","72000"];
  const selectedFiles=send("timed-render",cli("--first-render",...selectedWindow));
  const selectedDir=join(dir,"selected-edits");
  cli("--first-accept",...selectedWindow,...selectedFiles,selectedDir);
  for (const name of ["0.pcm","1.pcm"])
    assert.deepEqual(readFileSync(join(dest,name)),readFileSync(join(selectedDir,name)));
  console.log("PASS 3 timed candidates, 5 refusals, selected 2 x 72000 exact");
  const restored=join(dir,"edited-recall");
  cli(python,base[0],join(dest,"state.json"),digest,restored,...flags);
  const clean=join(dir,"baseline");
  const whole=[...review,"10","34000","72000"];
  cli("--first-accept",...whole,...send("whole",cli("--first-render",...whole)),clean);
  const pitchOnly=[...base.slice(0,3),"11","--event-plan",
    write("pitch-plan.json",{format:hello.eventPlan,pitchEdit})];
  const pitched=[...pitchOnly,...send("pitch",cli("--first-preflight",...pitchOnly)),"12","34000","72000"];
  const single=join(dir,"pitched");
  cli("--first-accept",...pitched,...send("pitch-render",cli("--first-render",...pitched)),single);
  const pcm=(folder,v)=>readFileSync(join(folder,v+".pcm"));
  assert.deepEqual(pcm(clean,1),pcm(single,1));
  assert.notDeepEqual(pcm(clean,0),pcm(single,0));
  assert.deepEqual(pcm(single,0),pcm(dest,0));
  assert.notDeepEqual(pcm(single,1),pcm(dest,1));
  for (const v of [0,1]) assert.deepEqual(pcm(dest,v),pcm(restored,v));
  assert.deepEqual(raw,readFileSync(base[0]));
  console.log("PASS first take pitch and boundary",report.pitchEdit.points[0].pointFrame,
    report.moves[0].actualFrame,"2 x 72000 exact recall, isolated changes");
  const restricted=[...base.slice(0,3),"13","--language-policies",policyPath,"--event-plan",edited[5]];
  write("languages.json",limited);
  const denied=[...restricted,...send("restricted",cli("--first-preflight",...restricted))];
  const es=JSON.parse(cli("--first-check",...denied));
  assert.equal(es.supported,false);
  assert.equal(es.checks[lower].languageStatus,"supported");
  assert.equal(es.checks[lead].phonemeStatus,"supported");
  assert.deepEqual(es.checks[lead].diagnostics.map(d=>[d.code,d.language,d.eventId,d.startFrame,d.endFrame]),
    [["unsupported-language-phoneme","es","s.lead.2",103500,108000]]);
  assert.throws(()=>cli("--first-render",...denied,"14","34000","72000"),
    e=>/no approved pronunciation review/.test(e.stderr));
  for (const alter of [
    d=>d.language="ja", d=>d.requested="i", d=>d.singerBinding=hello.routes.alto,
    d=>d.endFrame=d.startFrame, d=>d.code="unsupported-language"
  ]) {
    const tampered=JSON.parse(readFileSync(denied.at(-1)));
    alter(tampered.checks[lead].diagnostics[0]);
    assert.throws(()=>cli("--first-check",...denied.slice(0,-1),write("bad-language.json",tampered)),
      e=>/invalid pronunciation preflight/.test(e.stderr));
  }
  const noEnglish=structuredClone(policies);
  noEnglish[lower].ipaByLanguage={...inventory};
  delete noEnglish[lower].ipaByLanguage.en;
  write("languages.json",noEnglish);
  const simple=[...base.slice(0,3),"15","--language-policies",policyPath];
  const en=JSON.parse(cli("--first-check",...simple,...send("no-en",cli("--first-preflight",...simple))));
  assert.equal(en.supported,false);
  assert.ok(en.checks[lower].diagnostics.some(d=>d.code==="unsupported-language" && d.language==="en"));
  assert.equal(en.checks[lead].languageStatus,"supported");
  console.log("PASS ja/en/es/zh/fr policies, Spanish s at 103500, missing English, singer and inventory drift");
  base[3]="16";
  const score=JSON.parse(readFileSync(base[0]));
  const event=score.tracks[0].clips[0].vocalPerformances[0].phonemeEvents[0];
  event.symbol="ɬ";
  base[0]=write("blocked.ostf",score);
  const blocked=[...base,...send("blocked",cli("--first-preflight",...base))];
  const check=JSON.parse(cli("--first-check",...blocked));
  assert.equal(check.supported,false);
  assert.ok(check.checks[lead].diagnostics.some(d=>d.code==="unsupported-phoneme" &&
    d.eventId===event.id && d.ipa==="ɬ" && d.endFrame>d.startFrame));
  assert.throws(()=>cli("--first-render",...blocked,"17","34000","6000"),
    e=>/no approved pronunciation review/.test(e.stderr));
  console.log("PASS first take: unsupported IPA identified and render refused");
} finally {
  rmSync(dir,{recursive:true,force:true});
}
