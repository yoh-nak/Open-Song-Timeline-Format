// Independent normalized autocorrelation on the two matched WAV files.
// Use the same lag interval for both inputs, irrespective of the expected glide.
import {readFileSync, writeFileSync} from "node:fs";
import {join} from "node:path";
import assert from "node:assert/strict";

const root = process.argv[2];
function read(name) {
  const b = readFileSync(join(root,name+".wav"));
  assert.equal(b.readUInt32LE(24),48000);
  assert.equal(b.readUInt32LE(40),1394400*2);
  assert.equal(b.length,44+1394400*2);
  return Int16Array.from({length:1394400}, (_,i)=>b.readInt16LE(44+i*2));
}

function cents(x, center) {
  const scores = [];
  let peak = 72;
  for (let lag=72; lag<=135; lag++) {
    let sum=0, power=0;
    const start=center-288-Math.floor(lag/2);
    for (let i=0; i<576; i++) {
      const w=1-Math.cos(2*Math.PI*i/576);
      const a=x[start+i], b=x[start+i+lag];
      sum+=2*w*a*b;
      power+=w*(a*a+b*b);
    }
    scores[lag]=power ? sum/power : 0;
    if (scores[lag]>scores[peak]) peak=lag;
  }
  if (peak===72 || peak===135 || scores[peak]<.9) return null;
  const [a,b,c]=scores.slice(peak-1,peak+2);
  if (a+c>=2*b) return null;
  const period=peak+.5*(a-c)/(a-2*b+c);
  return 6900+1200*Math.log2(48000/(440*period));
}

const release = process.argv[3] === "--release";
const dry=read(release ? "sweep" : "dry"), wet=read(release ? "blend" : "wet");
const rows=[];
for (let i=1; i<=120; i++) {
  const lead=[16,24,32][(i-1)%3];
  const start=240*i;
  const bend=i%2 ? 50 : -50;
  const initial=(i%2 ? 6900 : 7400)+bend*(1-lead/120);
  const target=(i%2 ? 7400 : 6900)+bend;
  const t=4/lead;
  for (const [region,at,expected] of [
    ["early",start-lead+4,initial+(target-initial)*t*t*(3-2*t)],
    ["late",start-lead+40,target-bend*(40-lead)/120],
    ["body",start+120,target-bend]
  ]) {
    const row={i,lead,region,expected};
    for (const [name,pcm] of [["dry",dry],["wet",wet]]) {
      const v=cents(pcm,at*48);
      row[name]=v===null ? null : Math.abs(v-expected);
    }
    rows.push(row);
  }
}
function stats(values) {
  const v=values.filter(x=>x!==null).sort((a,b)=>a-b);
  const k=Math.floor(v.length/2);
  return [v.length,v.length%2?v[k]:(v[k-1]+v[k])/2,v.at(-1)];
}
for (const region of ["early","late","body"]) {
  const group=rows.filter(x=>x.region===region);
  const both=group.filter(x=>x.dry!==null && x.wet!==null);
  if (release) {
    if (region==="late") {
      const before=stats(both.map(x=>x.dry)), after=stats(both.map(x=>x.wet));
      const [valid,median,worst]=stats(group.map(x=>x.wet));
      assert.ok(valid===120 && median<2 && worst<10);
      assert.ok(both.length>=90 && after[1]<before[1] && after[2]<before[2]);
      const regressions=both.filter(x=>x.wet>x.dry);
      assert.ok(regressions.every(x=>x.wet-x.dry<1));
      console.log("paired increases",regressions.map(x=>x.i));
    } else if (region==="body") {
      assert.ok(both.length===120 && both.every(x=>x.wet<1));
    } else {
      assert.ok(both.length>=95 && stats(both.map(x=>x.wet))[2]<20);
    }
  } else if (region==="early") {
    assert.ok(group.filter(x=>x.wet!==null).length>=95);
    assert.ok(both.length>=8 && both.every(x=>x.wet<x.dry));
    assert.ok(stats(group.map(x=>x.wet))[2]<20);
  } else if (region==="late") {
    assert.ok(both.length>=90 && stats(both.map(x=>x.wet))[1]<25);
  } else {
    assert.ok(both.length===120 && both.every(x=>x.wet<1));
  }
  console.log(region,stats(group.map(x=>x.dry)),stats(group.map(x=>x.wet)));
  console.log("paired",stats(both.map(x=>x.dry)),stats(both.map(x=>x.wet)));
}
writeFileSync(join(root,release ? "release-pcm.json" : "pcm-pitch.json"),JSON.stringify(rows,null,2));
