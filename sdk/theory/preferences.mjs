// One bounded, read-only JSON request. Never load paths or evaluate rules as code.
import {scoreScaleFit,scoreScaleRules,comparisonTones,nearestPitch,reviewScaleChoice,selectScaleComparison} from "./plan.mjs";
import {resolveChord} from "./chart.mjs";
import {chordCatalog,inspectVoicing,recommend,planDrop,stackedDegrees,chordShell,toneDegree,harmonizeScale,chordMembers,chordDegreeLabel,scaleDegreeLabel,spellDegree,readPitch} from "./scales.mjs";
import {planCourseParts,planGrips,transposeGrip,describeGrip,ensembleProfile,scoreVoicing,planEnsemble,checkVoicing,selectGrip} from "./voices.mjs";

let version="ostf.preferences/1";
function fields(value,allowed) {
  if (!value||typeof value!=="object"||Array.isArray(value)||
      Object.keys(value).some(k=>!allowed.includes(k))) throw RangeError("Unexpected request fields");
}
function evaluate(request) {
  const courses=request?.version==="ostf.preferences/9";
  const planning=courses||request?.version==="ostf.preferences/8";
  const catalog=planning||request?.version==="ostf.preferences/7";
  const naming=catalog||request?.version==="ostf.preferences/6";
  const audit=naming||request?.version==="ostf.preferences/5";
  const ensemble=audit||request?.version==="ostf.preferences/4";
  const review=ensemble||request?.version==="ostf.preferences/3";
  const extended=review||request?.version==="ostf.preferences/2";
  if (extended) version=request.version;
  fields(request,[...(courses?["courseParts"]:[]),...(planning?["gripPlan"]:[]),...(catalog?["catalog","played"]:[]),...(naming?["members","harmonization"]:[]),...(audit?["drop","stack","playability","grip"]:[]),...(ensemble?["ensemble"]:[]),...(review?["review"]:[]),...(extended?["style","comparison"]:[]),"version","chord","next","aliases","melody","scaleFit","parts","rootless","partial","preferences"]);
  if (request.version!==version) throw RangeError("Unsupported version");
  function resolve(row) {
    fields(row,["label","root","intervals","colors","altered"]);
    if ((row.label!==undefined&&typeof row.label!=="string")||
        (row.altered!==undefined&&typeof row.altered!=="boolean")||
        (row.intervals===undefined&&(row.colors!==undefined||row.altered!==undefined)))
      throw RangeError("Invalid chord fields");
    const view=resolveChord(row,{aliases:request.aliases});
    if (!view.supported) throw RangeError(view.reason);
    const {tonic:root,profile:{offsets:intervals,colors},altered}=view;
    return {view,chord:{root,intervals,colors,altered}};
  }
  const {view,chord}=resolve(request.chord);
  const next=request.next===undefined?undefined:resolve(request.next).chord;
  const scales=recommend(chord,{next,melody:request.melody});
  if (request.scaleFit!==undefined) {
    fields(request.scaleFit,["key","estimate","weight","outsideCost","estimateFactor","base","minimum","maximum","decimals"]);
    for (const scale of scales) scale.fit=scoreScaleFit(scale.pcs,request.scaleFit);
  }
  if (request.style!==undefined) {
    fields(request.style,["context","policy"]);
    const {context={},policy={}}=request.style;
    fields(context,["key","estimate","lens","cadence","minorResolution","substitute","blues"]);
    fields(policy,["rules","requireThirdOrKey","weight","outsideCost","estimateFactor","minimum","maximum","decimals"]);
    const {family,offsets:intervals}=view.profile;
    for (const scale of scales) scale.preference=scoreScaleRules(scale,{...context,family,intervals},policy);
  }
  if (request.comparison!==undefined) {
    fields(request.comparison,["reference","anchor","low","high"]);
    const {reference,anchor,low,high}=request.comparison;
    if (anchor===undefined) throw RangeError("Missing comparison anchor");
    for (const scale of scales) {
      scale.tones=comparisonTones(scale.pcs,view.profile.pcs,reference)
        .map(t=>({...t,midi:nearestPitch(t.pc,anchor,low,high)}));
    }
  }
  const result={view,scales};
  if (request.members!==undefined) {
    fields(request.members,["added","required","rootless","bass","quality","extended"]);
    const {quality="",extended=false,...options}=request.members;
    const members=chordMembers(view.profile.base,request.chord.intervals??chord.intervals,options);
    const tensions=new Set((options.added??[]).map(x=>(x%12+12)%12));
    const labels=members.tones.map(n=>chordDegreeLabel(n,quality,{extended,tension:tensions.has(n)}));
    result.members={...members,labels};
  }
  if (request.courseParts!==undefined) {
    fields(request.courseParts,["tuning","variants","startIndex","playerStep","attemptStep","players",
      "attempts","spacing","center","repeatCost","allowRepeat","lo","hi","shift","bassIndex",
      "positionGap","goal","weights","minNotes","maxNotes","stretch","courseSpan","perCourse",
      "limit","maxFret","start","span","openOnly"]);
    const {tuning,...options}=request.courseParts;
    const {variants=[{}],players=1,attempts=1,limit=100000}=options;
    if (!Array.isArray(variants)||![players,attempts,limit].every(Number.isSafeInteger)||
        Math.min(variants.length,players*attempts)*limit>1000000)
      throw RangeError("Course search budget exceeded");
    const tones=result.members?.tones??request.chord.intervals??chord.intervals;
    result.courseParts=planCourseParts(view.profile.base,tones,tuning,options);
  }
  if (request.gripPlan!==undefined) {
    fields(request.gripPlan,["source","tuning","library","anchor","octaves","maxFret","reach",
      "minimum","search","keep","limit","profile"]);
    const {source,tuning,library=[],anchor=source?.root,profile={},...options}=request.gripPlan;
    fields(source,["root","frets"]);
    fields(profile,["fingers","span","upperSpan","upperFrom","barre","target","edgeCount","openThreshold","weights"]);
    if (!Array.isArray(library)||options.limit>100000) throw RangeError("Invalid grip plan");
    for (const row of library) fields(row,["root","frets"]);
    const root=view.profile.base;
    const position=transposeGrip(source.frets,source.root,root,{anchor,octaves:options.octaves,maxFret:options.maxFret});
    if (!position.complete) throw RangeError("Starting grip outside fretboard");
    const {tones,required}=result.members??chordMembers(root,request.chord.intervals??chord.intervals);
    result.gripPlan={position,...planGrips(position.frets,tuning,root,tones,
      {...options,anchor,library,profile,required,bass:request.members?.bass??null})};
  }
  if (request.catalog!==undefined) {
    fields(request.catalog,["pcs","patterns","filter","order"]);
    const {pcs,patterns,filter,order}=request.catalog;
    if (!Array.isArray(patterns)) throw RangeError("Expected patterns");
    for (const row of patterns) fields(row,["quality","intervals"]);
    result.catalog=chordCatalog(pcs,patterns,{filter,order});
  }
  if (request.played!==undefined) {
    fields(request.played,["frets","tuning"]);
    const {frets,tuning}=request.played;
    result.played=describeGrip(frets,tuning,view.profile.base,
      result.members?.tones??request.chord.intervals??chord.intervals);
  }
  if (request.harmonization!==undefined) {
    fields(request.harmonization,["tonic","intervals","size"]);
    const {tonic,intervals,size}=request.harmonization;
    const root=readPitch(tonic);
    result.harmonization=harmonizeScale(intervals,size).map((row,i)=>{
      const degree=scaleDegreeLabel(intervals[i],intervals,{diatonic:true});
      const name=spellDegree(root.name,i+1,intervals[i],6);
      return {...row,degree,name,label:row.suffix===null?null:name+row.suffix};
    });
  }
  if (request.ensemble!==undefined) {
    const common=["keys","targets","weights","distance","maxGap","wideCost","rootCost"];
    const greedy=["coverage","bass","bassBonus","crossing","crossStep"];
    const search=["width","perClass","repeat","minGap","closeCost","fallback"];
    fields(request.ensemble,[...common,"mode",...(request.ensemble?.mode==="greedy"?greedy:search)]);
    const {keys,targets,...options}=request.ensemble;
    if (options.fallback!==undefined) fields(options.fallback,[...common,...greedy]);
    const intervals=request.chord.intervals??chord.intervals;
    result.ensemble=planEnsemble(view.profile.base,intervals,keys,targets,options);
  }
  if (review) {
    const options=request.review===undefined?{}:request.review;
    fields(options,["authoredKey","keyChange","performance","allowExpressive","pinned","saved","selected","preferred"]);
    const {authoredKey,keyChange,performance,allowExpressive,pinned,saved,selected,preferred}=options;
    if (saved!=null) fields(saved,["id","pcs"]);
    for (const scale of scales) scale.review=reviewScaleChoice(scale,{
      intervals:view.profile.offsets,authoredKey,keyChange,performance,allowExpressive
    });
    result.selection=selectScaleComparison(scales,{pinned,saved,selected,preferred});
  }
  const {parts,preferences={},rootless,partial}=request;
  if (audit) {
    const intervals=request.chord.intervals??chord.intervals;
    if (request.drop!==undefined) {
      fields(request.drop,["voice","keys","lo","hi","bassMax","diminishedSeventh"]);
      const {voice,...options}=request.drop;
      // Label resolution returns sorted classes. Pick the fifth before
      // reducing extended chords rather than using the third array slot.
      let ordered=intervals;
      if (!view.authored) {
        const quality=view.resolvedLabel??"";
        options.diminishedSeventh??=toneDegree(9,quality)===7;
        const shell=chordShell(intervals,options.diminishedSeventh);
        if (shell&&intervals.length>=4) {
          const fifth=intervals.find(n=>toneDegree(n,quality)===5);
          ordered=fifth===undefined?shell:[0,shell[1],fifth,shell[2]];
        }
      }
      result.drop=planDrop(view.profile.base,ordered,voice,options);
    }
    if (request.grip!==undefined) {
      fields(request.grip,["tuning","starts","target","minimum","split","avoid","costs",
        "lo","hi","maxFret","span","positions","openOnly","width","perGroup"]);
      const {tuning,...options}=request.grip;
      if (options.costs!==undefined) fields(options.costs,["coverage","size","pressed",
        "missing","deviation","stretch","positions","open","full","avoided","extra"]);
      result.grip=selectGrip(view.profile.pcs,tuning,options);
    }
    if (request.stack!==undefined) {
      fields(request.stack,["step","first"]);
      if (!view.authored) throw RangeError("Stack spelling requires ordered explicit intervals");
      result.degrees=stackedDegrees(intervals.length,request.stack.step,request.stack);
    }
    if (request.playability!==undefined) {
      if (parts===undefined) throw RangeError("Playability requires parts");
      fields(request.playability,["constraints","keys","fretboard","technique"]);
      const {constraints,fretboard,technique}=request.playability;
      if (constraints!==undefined) {
        fields(constraints,["lo","hi","unique","limits","groups","maxNotes"]);
        if (constraints.limits!==undefined) {
          if (!Array.isArray(constraints.limits)) throw RangeError("Expected part limits");
          for (const limit of constraints.limits) fields(limit,["min","max","span"]);
        }
      }
      if (fretboard!==undefined) fields(fretboard,["tuning","separate","maxFret","span","positions","openOnly"]);
      if (technique!==undefined) fields(technique,["maxNotes","target","independent","pairs","hand","count","capacity","span"]);
      result.playability=checkVoicing(view.profile.base,intervals,parts,request.playability);
    }
  }
  if (parts===undefined) {
    if (request.preferences!==undefined||rootless!==undefined||partial!==undefined)
      throw RangeError("Voicing options require parts");
    return result;
  }
  fields(preferences,["base","rules","wideGap","omission"]);
  if (preferences.rules!==undefined) {
    if (!Array.isArray(preferences.rules)) throw RangeError("Expected rules");
    for (const rule of preferences.rules) fields(rule,["metric","mode","weight","at","requireBoth"]);
  }
  const root=view.profile.base;
  const {keys}=ensembleProfile(parts);
  const structure=inspectVoicing(root,chord.intervals,keys,{rootless,partial});
  const {constrained,intentional}=structure;
  const evaluation=scoreVoicing(parts,{...preferences,root,constrained,intentional});
  return {...result,structure,evaluation};
}

try {
  let length=0;
  const chunks=[];
  for await (const chunk of process.stdin) {
    length+=chunk.length;
    if (length>65536) throw RangeError("Request exceeds 65536 bytes");
    chunks.push(chunk);
  }
  const text=new TextDecoder("utf-8",{fatal:true}).decode(Buffer.concat(chunks));
  const result=evaluate(JSON.parse(text));
  console.log(JSON.stringify({version,result}));
} catch (error) {
  if (!(error instanceof RangeError||error instanceof TypeError||error instanceof SyntaxError)) throw error;
  console.log(JSON.stringify({version,error:error instanceof RangeError?error.message:"Invalid request"}));
  process.exitCode=1;
}
