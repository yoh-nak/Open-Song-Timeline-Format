-- SPDX-License-Identifier: MIT
local ok,err=xpcall(function()

local root=assert(os.getenv("OSTF_REAPER_WORK"))
local capture=assert(os.getenv("OSTF_CLAP_CAPTURE"))
local reopen=os.getenv("OSTF_CLAP_REOPEN")=="1"
if reopen then
    reaper.Main_openProject("noprompt:"..root.."/notes.rpp")
else
    assert(reaper.CountTracks(0)==0,"Run the fixture in an empty isolated project")
    local existing=io.open(root.."/notes.rpp","rb")
    if existing then existing:close(); error("Use a new capture folder") end
    reaper.InsertTrackAtIndex(0,false)
    local track=assert(reaper.GetTrack(0,0))
    assert(reaper.SetMediaTrackInfo_Value(track,"I_PERFFLAGS",2))
    local effect=reaper.TrackFX_AddByName(track,"CLAPi: Portable DSP Polyphonic Sine Preview",false,-1)
    assert(effect==0,"Instrument was not found: "..effect)
    assert(reaper.TrackFX_AddByName(track,"JS: OSTF CLAP channel bend tap",false,-1)==1)
    local item=assert(reaper.CreateNewMIDIItemInProj(track,0,.22,false))
    local take=assert(reaper.GetActiveTake(item))

    local function ppq(frame)
        return reaper.MIDI_GetPPQPosFromProjTime(take, frame / 48000)
    end
    assert(reaper.MIDI_InsertNote(take,false,false,ppq(0),ppq(4680),1,69,64,true))
    assert(reaper.MIDI_InsertNote(take,false,false,ppq(2400),ppq(6600),2,69,96,true))
    for _, bend in ipairs({{3600,16383},{4200,0},{4520,8192}}) do
        assert(reaper.MIDI_InsertCC(take,false,false,ppq(bend[1]),224,2,bend[2]&127,bend[2]>>7))
    end
    reaper.MIDI_Sort(take)
    reaper.Main_SaveProjectEx(0,root.."/notes.rpp",0)

end
local track=assert(reaper.GetTrack(0,0))
assert(reaper.TrackFX_GetCount(track)==2)
assert(reaper.TrackFX_GetEnabled(track,0) and not reaper.TrackFX_GetOffline(track,0))

local take=assert(reaper.GetActiveTake(reaper.GetTrackMediaItem(track,0)))
local _, notes, cc=reaper.MIDI_CountEvts(take)
assert(notes==2 and cc==3)
local function frame(ppq)
    return math.floor(reaper.MIDI_GetProjTimeFromPPQPos(take,ppq)*48000+0.5)
end
local markers=assert(io.open(capture.."/stored-notes.txt","w"))
for i=0,notes-1 do
    local ok,_,_,first,last,ch,key,vel=reaper.MIDI_GetNote(take,i)
    assert(ok)
    markers:write(string.format("note %d %d %d %d %d\n",frame(first),frame(last),ch,key,vel))
end
for i=0,cc-1 do
    local ok,_,_,at,msg,ch,low,high=reaper.MIDI_GetCC(take,i)
    assert(ok)
    markers:write(string.format("cc %d %d %d %d\n",frame(at),msg,ch,low | high<<7))
end
markers:close()
reaper.Audio_Init()
local _, mode=reaper.GetAudioDeviceInfo("MODE")
local _, rate=reaper.GetAudioDeviceInfo("SRATE")
local _, block=reaper.GetAudioDeviceInfo("BSIZE")
assert(mode=="WASAPI" and rate=="48000")
reaper.GetSetRepeat(0)
reaper.SetEditCurPos(0,false,false)
reaper.gmem_attach("OstfClapChannelBend")
for i=0,20015 do reaper.gmem_write(i,0) end
local start=reaper.time_precise()
local playing=false
local function poll()
    local elapsed=reaper.time_precise()-start
    if not playing and elapsed>.75 then playing=true;reaper.OnPlayButton() end
    if elapsed>2.25 then
        reaper.OnStopButton()
        assert(reaper.gmem_read(0)==10000)
        local f=assert(io.open(capture.."/audio.f32le","wb"))
        for i=16,20015,2 do f:write(string.pack("<ff",reaper.gmem_read(i),reaper.gmem_read(i+1))) end
        f:close()
        local trace=assert(io.open(capture.."/driver.txt","w"))
        trace:write(reaper.GetAppVersion()," ",mode," ",rate," ",block,"\n")
        trace:close()
        reaper.Main_OnCommand(40004,0)
    else
        reaper.defer(poll)
    end
end
reaper.defer(poll)

end,debug.traceback)
if not ok then
    local errorlog=assert(io.open(os.getenv("OSTF_CLAP_CAPTURE").."/lua-error.txt","w"))
    errorlog:write(err)
    errorlog:close()
    reaper.Main_OnCommand(40004,0)
end
