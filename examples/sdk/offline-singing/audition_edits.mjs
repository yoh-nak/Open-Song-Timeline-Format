// Offline listening copies from the native CLAP probe, never the worker payload alone.
import assert from "node:assert/strict";
import {execFileSync} from "node:child_process";
import {mkdtempSync,readFileSync,rmSync,writeFileSync,mkdirSync} from "node:fs";
import {tmpdir} from "node:os";
import {join,resolve} from "node:path";

export function wav(pcm) {
  const h=Buffer.alloc(44);
  h.write("RIFF"); h.writeUInt32LE(36+pcm.length,4); h.write("WAVEfmt ",8);
  h.writeUInt32LE(16,16); h.writeUInt16LE(1,20); h.writeUInt16LE(1,22);
  h.writeUInt32LE(48000,24); h.writeUInt32LE(96000,28);
  h.writeUInt16LE(2,32); h.writeUInt16LE(16,34); h.write("data",36);
  h.writeUInt32LE(pcm.length,40);
  return Buffer.concat([h,pcm]);
}

export function capture(native,dir,packet) {
  const path=join(dir,"voice.pcm");
  writeFileSync(path,packet);
  execFileSync(resolve(native,"host.exe"),[resolve(native,"voice.clap"),path,path+".f32"],
    {windowsHide:true,timeout:30000});
  const data=readFileSync(path+".f32");
  const start=Number(packet.readBigUInt64LE(16)), frames=packet.readUInt32LE(12);
  assert.equal(packet.readUInt32LE(8),48000);
  // The probe begins with six seconds from song frame zero at 48 kHz.
  assert.ok(start+frames<=6*48000);
  const pcm=Buffer.alloc(frames*2);
  for (let i=0;i<frames;i++) {
    const sample=data.readFloatLE((start+i)*4)*32768;
    assert.equal(sample,packet.readInt16LE(24+2*i));
    pcm.writeInt16LE(sample,2*i);
  }
  return pcm;
}

function difference(a,b,start) {
  let first=null,end=null,changed=0,peak=0;
  for (let i=0;i<a.length;i+=2) {
    const delta=Math.abs(a.readInt16LE(i)-b.readInt16LE(i));
    if (!delta) continue;
    first??=start+i/2;
    end=start+i/2+1;
    changed++;
    peak=Math.max(peak,delta);
  }
  return {first,end,changed,peak};
}

export function auditionEdits(native,out,takes) {
  const dir=mkdtempSync(join(tmpdir(),"ostf-listen-"));
  try {
    const names=["original","timing","vowel"];
    const start=21000,frames=231480;
    const clips=[],files=new Map(),report={rateHz:48000,start,frames,gain:1,takes:[]};
    let previous,lower;
    for (const [index,name] of names.entries()) {
      const take=takes[index];
      assert.equal(take.request.start,start);
      assert.equal(take.request.frames,frames);
      const pcm=capture(native,dir,take.packets.get("voice.lead"));
      const harmony=capture(native,dir,take.packets.get("voice.lower"));
      lower??=harmony;
      assert.deepEqual(harmony,lower);
      const row={name};
      if (previous) {
        const span=difference(previous,pcm,start);
        const patch=take.reply.voices["voice.lead"].statePatch.header;
        assert.ok(span.changed>0 && span.first>=patch.startFrame && span.end<=patch.endFrame);
        row.changeFromPrevious=span;
      }
      let energy=0,peak=0;
      for (let i=0;i<frames;i++) {
        const sample=pcm.readInt16LE(2*i);
        energy+=sample*sample;
        peak=Math.max(peak,Math.abs(sample));
      }
      assert.ok(peak>0 && peak<32767);
      Object.assign(row,{peak,rmsDbFS:20*Math.log10(Math.sqrt(energy/frames)/32768)});
      report.takes.push(row);
      files.set(name+".wav",wav(pcm));
      // Taper only the audition excerpts. Neither full stems nor metrics are faded.
      const clip=Buffer.from(pcm.subarray(2*(84000-start),2*(156000-start)));
      for (let i=0;i<480;i++) for (const j of [i,71999-i])
        clip.writeInt16LE(Math.round(clip.readInt16LE(2*j)*i/479),2*j);
      if (index) clips.push(Buffer.alloc(2*16800));
      clips.push(clip);
      previous=pcm;
    }
    files.set("comparison.wav",wav(Buffer.concat(clips)));
    report.comparison={start:84000,end:156000,edgeFrames:480,gapFrames:16800,order:names};
    files.set("measurements.json",JSON.stringify(report,null,2)+"\n");
    // Attenuate louder excerpts only. RMS is a level reference, not a
    // perceptual loudness model. Measure again after signed-16 quantization.
    const rms=clip=>{
      let sum=0;
      for (let i=0;i<clip.length;i+=2) sum+=clip.readInt16LE(i)**2;
      return Math.sqrt(sum/(clip.length/2));
    };
    const target=Math.min(...clips.filter((_,i)=>i%2===0).map(rms));
    assert.ok(target>0);
    const matched=clips.map((clip,i)=>{
      if (i%2) return clip;
      const copy=Buffer.from(clip),gain=target/rms(clip);
      for (let j=0;j<copy.length;j+=2) copy.writeInt16LE(Math.round(copy.readInt16LE(j)*gain),j);
      const level=rms(copy);
      assert.ok(Math.abs(20*Math.log10(level/target))<0.001);
      report.takes[i/2].excerpt={gain,rmsDbFS:20*Math.log10(level/32768)};
      return copy;
    });
    files.set("matched.wav",wav(Buffer.concat(matched)));
    mkdirSync(out);
    for (const [file,data] of files) writeFileSync(join(out,file),data,{flag:"wx"});
    console.log("PASS CLAP audition",JSON.stringify(report));
  } finally { rmSync(dir,{recursive:true,force:true}); }
}
