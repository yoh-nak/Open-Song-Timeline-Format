// Independent PCM oracle for slow waves and phase cancellation at a cut.
import assert from "node:assert/strict";
import { applyJump } from "./jump_fade.mjs";

const length = 240;
function render(left,right,mode) {
  const tracks = [left,right].map(samples=>{
    const pcm = Buffer.alloc(4*length);
    samples.forEach((v,i)=>{
      pcm.writeInt16LE(v,2*(length+i));
      pcm.writeInt16LE(-v,2*(length-1-i));
    });
    return pcm;
  });
  const width = applyJump(tracks,length,mode==="dry" ? 0 : 96,length,mode==="dry" ? false : mode);
  const [a,b] = tracks.map(pcm=>Array.from({length:2*length},(_,i)=>pcm.readInt16LE(i*2)));
  const mix = a.map((v,i)=>Math.floor((v+b[i])/2));
  const peaks = [];
  for (const signal of [a,b,mix]) {
    for (const dir of [-1,1]) {
      const at = dir===1 ? length : length-1;
      let slope = 0, curve = 0;
      for (let i=0;i<=96;i++) {
        const p = at+dir*i;
        const d = signal[p+dir]-signal[p];
        if (i<96) slope = Math.max(slope,Math.abs(d));
        if (i || width) curve = Math.max(curve,Math.abs(d-signal[p]+signal[p-dir]));
      }
      peaks.push(slope,curve);
    }
    if (width) assert.ok(signal[length-1]===0 && signal[length]===0);
  }
  return {width,peaks,mix};
}

for (const phase of [0,178,180]) {
  let splitShorter = 0;
  let exceeded = 0, shortened = 0, worst = 0, guardedWorst = 0;
  for (const hz of [55,82.41,110,146.83,220]) {
    for (let start=0;start<180;start+=5) {
      const sine = deg=>Array.from({length},(_,i)=>
        Math.round(20000*Math.sin(Math.PI*(deg/180+2*hz*i/48000))));
      const a = sine(start), b = phase===180 ? a.map(x=>-x) : sine(start+phase);
      const [dry,fixed,old,guard,split] = ["dry",false,true,"curvature","split"].map(mode=>render(a,b,mode));
      const cap = fixed.peaks.map((v,i)=>Math.max(v,dry.peaks[i]));
      assert.ok(guard.peaks.every((v,i)=>v<=cap[i]));
      assert.ok(split.peaks.every((v,i)=>v<=cap[i]));
      const widths = [split.width.fadeOutFrames,split.width.fadeInFrames];
      assert.ok(widths.every(n=>n>=24 && n<=guard.width));
      if (widths.some(n=>n<guard.width)) splitShorter++;
      if (phase===180) assert.ok(split.mix.every(x=>x===0));
      if (phase===178) assert.ok(split.mix.every(x=>Math.abs(x)<=350));
      assert.ok(guard.width>=old.width && guard.width<=96);
      if (phase===180) assert.ok(guard.mix.every(x=>x===0));
      if (phase===178) assert.ok(guard.mix.every(x=>Math.abs(x)<=350));
      if (guard.width<96) shortened++;
      if (old.peaks.some((v,i)=>v>cap[i])) exceeded++;
      worst = Math.max(worst,...old.peaks.map((v,i)=>v-cap[i]));
      guardedWorst = Math.max(guardedWorst,...guard.peaks.map((v,i)=>v-cap[i]));
    }
  }
  assert.ok(exceeded>0 && shortened>0);
  console.log({phase,cases:180,exceeded,shortened,worst,guardedWorst,splitShorter});
}
