// Read-only preflight for the authored tick fields of the mixed transfer fixture.
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { openVariants } from "./receive_variants.mjs";

function gcd(a,b) {
  while (b) [a,b] = [b,a%b];
  return a;
}

export function inspectPpq({score,transfer,voices},targetPpq) {
  assert.ok(Number.isInteger(targetPpq) && targetPpq>=1 && targetPpq<=960000,"invalid PPQ");
  const issues = [];
  let common = BigInt(score.ppq);
  function tick(path,sourceTicks,ids={}) {
    assert.ok(Number.isSafeInteger(sourceTicks),path);
    const ticks = BigInt(sourceTicks);
    common = gcd(common,ticks<0n ? -ticks : ticks);
    const n = ticks*BigInt(targetPpq), d = BigInt(score.ppq);
    if (n%d===0n) return;
    const factor = gcd(d,n<0n ? -n : n);
    issues.push({path,sourceTicks,targetTicks:String(n/factor)+"/"+String(d/factor),...ids});
  }
  function gates(path,list) {
    list.forEach((item,i) => {
      tick(path+"/"+i+"/start",item.start);
      tick(path+"/"+i+"/duration",item.duration);
    });
  }
  const time = score.timeline;
  tick("/timeline/duration",time.duration);
  tick("/timeline/barOrigin",time.barOrigin);
  for (const k of ["tempoChanges","meterChanges"])
    time[k].forEach((point,i)=>tick("/timeline/"+k+"/"+i+"/at",point.at));
  gates("/timeline/sections",time.sections);
  gates("/harmony/chords",score.harmony.chords);
  gates("/harmony/scales",score.harmony.scales);
  score.tracks.forEach((track,i)=>{
    const path = "/tracks/"+i+"/clips";
    gates(path,track.clips);
    track.clips.forEach((clip,k)=>{
      gates(path+"/"+k+"/notes",clip.notes);
      clip.vocalPerformances.forEach((perf,j)=>{
        const base = path+"/"+k+"/vocalPerformances/"+j;
        const voiceId = perf.voiceId;
        perf.phonemeEvents.forEach((e,index)=>{
          const ids = {voiceId,eventId:e.id,unitId:e.unitId};
          for (const field of ["start","duration"])
            tick(base+"/phonemeEvents/"+index+"/"+field,e[field],ids);
        });
        perf.pitchCurves.forEach((curve,c)=>curve.points.forEach((p,index)=>{
          tick(base+"/pitchCurves/"+c+"/points/"+index+"/at",p.at,
               {voiceId,curveId:curve.id,noteId:curve.targetNoteId});
        }));
      });
    });
  });
  return {profile:"singing-transfer/2",scoreSha256:transfer.scoreSha256,
          sourcePpq:score.ppq,targetPpq,exactFixtureTicks:issues.length===0,
          requiredPpqMultiple:Number(BigInt(score.ppq)/common),issues,
          verifiedStoredStems:voices.flat().map(v=>({voiceId:v.job.voice.id,singer:v.singer,
            startFrame:v.job.pcm.startFrame,frameCount:v.raw.length/2}))};
}

if (process.argv[1]===fileURLToPath(import.meta.url)) {
  const [file,pin,target] = process.argv.slice(2);
  assert.ok(process.argv.length===5 && /^[0-9]+$/.test(target),"expected PACKAGE SHA256 TARGET_PPQ");
  const bundle = await openVariants(readFileSync(file),pin);
  console.log(JSON.stringify(inspectPpq(bundle,Number(target)),null,2));
}
