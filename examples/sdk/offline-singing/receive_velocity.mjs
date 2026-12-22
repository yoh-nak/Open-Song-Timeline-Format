// Standalone receiver for the paired-velocity/1 reference fixture.
import {readFileSync, writeFileSync} from 'node:fs';
import {join} from 'node:path';
import {createHash} from 'node:crypto';

const [root,pin,mode,output]=process.argv.slice(2);
const hash=x=>createHash('sha256').update(x).digest('hex');
function requireMatch(ok,reason) {
  if (!ok) throw Error(reason);
}
function read(name,digest) {
  const bytes=readFileSync(join(root,name));
  requireMatch(hash(bytes)===digest,'stale '+name);
  return bytes;
}
const plan=JSON.parse(read('plan.json',pin));
const {startFrame,frameCount,rateHz,channels,format}=plan.pcm;
const partial=plan.format==='paired-velocity-range/1';
const parent=partial ? JSON.parse(read('parent.json',plan.sha256['parent.json'])) : plan;
const origin=parent.pcm.startFrame, limit=origin+parent.pcm.frameCount;
requireMatch(parent.format==='paired-velocity/1' && origin===28800 && limit===191280 &&
             parent.pcm.rateHz===48000 && parent.pcm.channels===1 && parent.pcm.format==='s16le' &&
             rateHz===48000 && channels===1 && format==='s16le','unsupported layout');
requireMatch(Number.isSafeInteger(startFrame) && Number.isSafeInteger(frameCount) &&
             startFrame>=origin && frameCount>0 && startFrame+frameCount<=limit &&
             (!partial || plan.mode===mode),'invalid interval or mode');
const asset=name=>read(name,plan.sha256[name]);
const size=frameCount*2;
const header=Buffer.alloc(44);
header.write('RIFF'); header.writeUInt32LE(size+36,4); header.write('WAVEfmt ',8);
header.writeUInt32LE(16,16); header.writeUInt16LE(1,20); header.writeUInt16LE(1,22);
header.writeUInt32LE(rateHz,24); header.writeUInt32LE(rateHz*2,28);
header.writeUInt16LE(2,32); header.writeUInt16LE(16,34); header.write('data',36);
header.writeUInt32LE(size,40);

function nearest(x) {
  const n=Math.floor(x);
  return x-n===0.5 ? n+(n&1) : Math.round(x);
}
function frame(tick) {
  const n=30*Math.min(3360,tick)+37.5*Math.max(0,tick-3360);
  requireMatch(Number.isSafeInteger(n),'fractional frame');
  return n;
}
function replay() {
  requireMatch(plan.sha256['edited.ostf']===parent.sha256['edited.ostf'],'wrong score binding');
  const song=JSON.parse(asset('edited.ostf'));
  const [first,next,...extra]=song.timeline.tempoChanges;
  requireMatch(song.ppq===960 && first.at===0 && first.bpm===100 && next.at===3360 &&
               next.bpm===80 && !extra.length,'unsupported tempo');
  const clip=song.tracks.find(t=>t.id==='lead').clips[0];
  const perf=clip.vocalPerformances[0];
  requireMatch(clip.id==='clip.lead' && perf.voiceId==='voice.lead','wrong voice');
  const base=asset('base.pcm'), lead=asset('lead.pcm');
  requireMatch(base.length===size && lead.length===size,'wrong PCM length');
  const rows=parent.rows;
  const ids=new Set();
  requireMatch(rows.length>=2 && rows.length===clip.notes.filter(n=>n.velocity!==undefined).length,
               'incomplete edits');
  for (const [i,row] of rows.entries()) {
    const n=clip.notes.find(n=>n.id===row.noteId);
    const p=perf.phonemeEvents.find(p=>p.id===row.eventId);
    const prev=rows[i-1], a=row.startFrame, b=row.endFrame;
    requireMatch(n && p && !ids.has(n.id) && p.noteId===n.id && p.alphabet==='ipa' &&
      p.namespace==null && ['a','e','i','o','u','ɯ'].includes(p.symbol) &&
      n.start===p.start && p.duration<=n.duration && n.velocity===row.velocity &&
      Number.isInteger(n.velocity) && n.velocity>=1 && n.velocity<96 &&
      row.gainDb===(n.velocity-96)/8 && a===frame(clip.start+p.start) &&
      b===frame(clip.start+p.start+p.duration) && a>=origin && b<=limit &&
      b-a>=1440 && (!prev || prev.endFrame<=a) &&
      row.joinedFrom===(prev?.endFrame===a ? prev.noteId : undefined),'invalid envelope');
    ids.add(n.id);
  }
  const smooth=t=>t*t*(3-2*t);
  for (const [i,row] of rows.entries()) {
    const prev=rows[i-1], next=rows[i+1];
    // Keep the original gate and its neighbours even for a one-frame slice.
    const stop=Math.min(row.endFrame,startFrame+frameCount);
    for (let f=Math.max(row.startFrame,startFrame); f<stop; ++f) {
      const left=f-row.startFrame, right=row.endFrame-1-f;
      let db=row.gainDb*smooth(Math.min(1,left/480,right/480));
      if (left<480 && row.joinedFrom!==undefined)
        db=prev.gainDb+(row.gainDb-prev.gainDb)*smooth((left+480)/959);
      if (right<480 && next?.joinedFrom===row.noteId)
        db=row.gainDb+(next.gainDb-row.gainDb)*smooth((479-right)/959);
      const pos=2*(f-startFrame), raw=lead.readInt16LE(pos);
      const delta=nearest(raw*10**(db/20))-raw;
      base.writeInt16LE(nearest(base.readInt16LE(pos)+delta/2),pos);
    }
  }
  return base;
}
requireMatch(mode==='stored' || mode==='replay','choose stored or replay');
const wav=mode==='stored' ? asset('stored.wav') : Buffer.concat([header,replay()]);
requireMatch(wav.length===size+44 && wav.subarray(0,44).equals(header) &&
             hash(wav.subarray(44))===plan.monitorSha256,'monitor mismatch');
writeFileSync(output,wav,{flag:'wx'});
console.log(mode,startFrame,frameCount,plan.monitorSha256);
