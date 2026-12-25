// Reconstruct the note and phoneme targets from authored ticks, without the SDK.
import assert from "node:assert/strict";

function near(actual, expected) {
  assert(Number.isFinite(actual) && Math.abs(actual - expected) <= 1e-8, "pitch mismatch");
}

function checkSegments(actual, expected) {
  assert.equal(actual.length, expected.length);
  expected.forEach((s,i) => {
    const a = actual[i];
    assert.equal(a.startFrame, s.startFrame);
    assert.equal(a.endFrame, s.endFrame);
    near(a.firstCents, s.firstCents);
    near(a.lastCents, s.lastCents);
  });
}

function targets(points, mode, start, end) {
  if (end <= start) return [];
  function value(f) {
    if (!points.length) return 0;
    const i = points.findIndex(p => p.frame > f);
    if (i < 0) return points.at(-1).value;
    if (i === 0) return points[0].value;
    const a = points[i-1], b = points[i];
    return mode === "step" ? a.value :
      a.value + (b.value-a.value)*((f-a.frame)/(b.frame-a.frame));
  }
  const edges = [start,...points.map(p => p.frame).filter(f => start < f && f < end),end];
  return edges.slice(1).map((endFrame,i) => ({
    startFrame:edges[i], endFrame, firstCents:value(edges[i]), lastCents:value(endFrame-1)
  }));
}

export function reconstruct({score,clip,perf,plan,edit,frame,one,match,projectedCount=perf.phonemeEvents.length}) {
  assert.equal(plan.format,"offline-pitch-plan/1");
  assert.equal(plan.notes.length,clip.notes.length);
  assert.equal(plan.pitchCurves.length,perf.pitchCurves.length);
  assert.equal(plan.phonemes.length,projectedCount);
  const notes = new Map();
  for (const note of clip.notes) {
    const startTick = clip.start+note.start, endTick = startTick+note.duration;
    const startFrame = frame(startTick), endFrame = frame(endTick);
    const curves = perf.pitchCurves.filter(c => c.targetNoteId === note.id);
    assert(curves.length <= 1 && !notes.has(note.id));
    const curve = curves[0], points = [];
    if (curve) {
      const {id,unit,interpolation,targetNoteId} = curve;
      assert(unit === "cents" && ["step","linear"].includes(interpolation));
      const received = one(plan.pitchCurves,"id",id);
      match(received,{unit,interpolation,targetNoteId});
      const authored = curve.points.map(({at,value}) => ({at,value}));
      assert(authored.length);
      if (edit?.noteId === note.id) {
        match(edit,{clipId:clip.id,curveId:id,version:1});
        const point = one(authored,"at",edit.at);
        assert.equal(point.value,edit.expectedCents);
        point.value = edit.cents;
      }
      for (const [i,b] of authored.entries()) {
        const a = authored[i-1];
        assert(Number.isFinite(b.value) && b.at >= note.start && b.at <= note.start+note.duration);
        if (a) {
          assert(a.at < b.at);
          if (interpolation === "linear") {
            for (const tempo of score.timeline.tempoChanges) {
              const at = tempo.at-clip.start;
              if (a.at < at && at < b.at) {
                const value = a.value+(b.value-a.value)*((at-a.at)/(b.at-a.at));
                points.push({at,value,derived:true,frame:frame(tempo.at)});
              }
            }
          }
        }
        points.push({...b,frame:frame(clip.start+b.at)});
      }
      assert.equal(received.points.length,points.length);
      points.forEach((p,i) => {
        const q = received.points[i];
        match(q,{at:p.at,frame:p.frame});
        assert.equal(q.derived,p.derived);
        near(q.value,p.value);
      });
    }
    const planned = one(plan.notes,"id",note.id);
    match(planned,{startTick,endTick,startFrame,endFrame,midi:note.pitch,curveId:curve?.id ?? null});
    const slice = (from,to) => targets(points,curve?.interpolation,
      Math.max(startFrame,from),Math.min(endFrame,to));
    const segments = slice(startFrame,endFrame);
    checkSegments(planned.segments,segments);
    notes.set(note.id,{noteId:note.id,midi:note.pitch,segments,slice});
  }
  assert.equal(perf.pitchCurves.length,plan.notes.filter(n => n.curveId !== null).length);
  if (edit) {
    assert(notes.has(edit.noteId));
    const curve = one(perf.pitchCurves,"targetNoteId",edit.noteId);
    assert.equal(curve.id,edit.curveId);
  }
  return {
    notes:Array.from(notes.values(),({noteId,midi,segments}) => ({noteId,midi,segments})),
    phone(link) {
      const {eventId,unitId,resolvedNoteId:noteId,startFrame,endFrame,requestedIPA:symbol} = link;
      match(one(plan.phonemes,"eventId",eventId),{noteId,unitId,startFrame,endFrame,symbol,alphabet:"ipa"});
      const segments = notes.get(noteId).slice(startFrame,endFrame);
      checkSegments(link.scorePitchSegments,segments);
      return {eventId,noteId,symbol,startFrame,endFrame,segments};
    }
  };
}
