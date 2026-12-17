-- SPDX-License-Identifier: MIT
local r=reaper
local root=assert(os.getenv("OSTF_SIDECHAIN_PEER"))
local function log(key,value)
  local f=assert(io.open(root.."/transport.txt","a"))
  f:write(key.."="..tostring(value).."\n")
  f:close()
end
r.Audio_Init()
r.Main_openProject("noprompt:"..root.."/reviewed.rpp")
local program,key=r.GetTrack(0,0),r.GetTrack(0,1)
assert(r.GetTrackNumSends(key,0)==1)
assert(r.GetTrackSendInfo_Value(key,0,0,"I_DSTCHAN")==1026)
assert(r.GetMediaTrackInfo_Value(key,"B_MAINSEND")==0)
local ok,chunk=r.TrackFX_GetNamedConfigParm(program,0,"clap_chunk")
assert(ok and chunk=="UERTQwEAAAAAbIAA")
assert(r.SetMediaTrackInfo_Value(program,"I_PERFFLAGS",3))
assert(r.SetMediaTrackInfo_Value(key,"I_PERFFLAGS",3))
local _,backend=r.GetAudioDeviceInfo("MODE")
local _,deviceClock=r.GetAudioDeviceInfo("SRATE")
log("host",r.GetAppVersion())
log("backend",backend)
log("deviceClock",deviceClock)
assert(tonumber(deviceClock)==48000 and backend=="WASAPI")
r.GetSetRepeat(0)
local guard=assert(r.AddMediaItemToTrack(program))
r.SetMediaItemInfo_Value(guard,"D_POSITION",1.15)
r.SetMediaItemInfo_Value(guard,"D_LENGTH",0.15)
r.UpdateArrange()
local start=r.time_precise()
local phase=0
local function play()
  r.SetEditCurPos(0,false,false)
  r.OnPlayButton()
end
local function finish()
  r.OnStopButton()
  r.TrackFX_SetOffline(program,0,true)
  r.Main_OnCommand(40004,0)
end
local function pump()
  local now=r.time_precise()
  if now-start>12 then log("timeout",phase); finish(); return end
  if phase==0 and now-start>0.7 then
    play()
    phase=1
  elseif phase==1 and r.GetPlayState()==1 and r.GetPlayPosition2()>=0.56 then
    log("seekBefore",r.GetPlayPosition2())
    log("stateBefore",r.GetPlayState())
    local target=0
    r.SetEditCurPos(target,false,true)
    log("seekTarget",target)
    log("stateAfter",r.GetPlayState())
    log("seekAfter",r.GetPlayPosition2())
    phase=2
  elseif phase==2 and r.GetPlayState()~=1 then
    log("unexpectedStop",r.GetPlayState())
    finish()
    return
  elseif phase==2 and r.GetPlayPosition2()>=1.08 then
    log("endPosition",r.GetPlayPosition2())
    finish()
    return
  end
  r.defer(pump)
end
r.defer(pump)
