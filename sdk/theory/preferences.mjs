// One bounded, read-only JSON request. Never load paths or evaluate rules as code.
import {scoreScaleFit,scoreScaleRules,comparisonTones,nearestPitch,reviewScaleChoice,selectScaleComparison} from "./plan.mjs";
import {resolveChord} from "./chart.mjs";
import {inspectVoicing,recommend} from "./scales.mjs";
import {ensembleProfile,scoreVoicing,planEnsemble} from "./voices.mjs";

let version="ostf.preferences/1";
function fields(value,allowed) {
  if (!value||typeof value!=="object"||Array.isArray(value)||
      Object.keys(value).some(k=>!allowed.includes(k))) throw RangeError("Unexpected request fields");
}
function evaluate(request) {
  const ensemble=request?.version==="ostf.preferences/4";
  const review=ensemble||request?.version==="ostf.preferences/3";
  const extended=review||request?.version==="ostf.preferences/2";
  if (extended) version=request.version;
  fields(request,[...(ensemble?["ensemble"]:[]),...(review?["review"]:[]),...(extended?["style","comparison"]:[]),"version","chord","next","aliases","melody","scaleFit","parts","rootless","partial","preferences"]);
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
