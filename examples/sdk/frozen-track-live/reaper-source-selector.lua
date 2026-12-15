-- SPDX-License-Identifier: MIT
-- Record the two-input fixture through a device-backed REAPER session.
local root=assert(os.getenv("OSTF_SELECTOR_DIR"))
local format=os.getenv("OSTF_SELECTOR_FORMAT") or "clap"
local reopening=os.getenv("OSTF_SELECTOR_REOPEN")=="1"
local r=reaper
local rate=48000
local function write(name, text)
    local output=assert(io.open(root.."/"..name,"wb"))
    assert(output:write(text))
    output:close()
end
local function track(index,name,main,width)
    r.InsertTrackAtIndex(index,false)
    local t=assert(r.GetTrack(0,index))
    assert(r.GetSetMediaTrackInfo_String(t,"P_NAME",name,true))
    for k,v in pairs({D_VOL=1,D_PANLAW=1,B_MAINSEND=main,I_NCHAN=width,I_PERFFLAGS=2}) do
        assert(r.SetMediaTrackInfo_Value(t,k,v))
    end
    return t
end
local function send(source,dest,pins)
    local slot=r.CreateTrackSend(source,dest)
    assert(slot==0)
    for k,v in pairs({D_VOL=1,I_SENDMODE=0,I_MIDIFLAGS=31,I_DSTCHAN=pins}) do
        assert(r.SetTrackSendInfo_Value(source,0,slot,k,v))
    end
end
local function prepare(state)
    assert(r.CountTracks(0)==0,"The capture requires an empty project.")
    r.GetSetProjectInfo(0,"PROJECT_SRATE",rate,true)
    r.GetSetProjectInfo(0,"PROJECT_SRATE_USE",1,true)
    r.SetTempoTimeSigMarker(0,-1,0,0,0,120,4,4,false)
    local selected=track(0,"Selected stereo source",1,4)
    local retained=track(1,"Retained stereo source",0,2)
    local native=track(2,"Native stereo source",0,2)
    send(retained,selected,0)
    send(native,selected,2)
    local name="Portable DSP Source Selector Fixture"
    if format=="vst3" then
        name=nil
        for i=0,2048 do
            local found,candidate,id=r.EnumInstalledFX(i)
            if not found then break end
            if candidate=="VST3: Portable DSP Source Selector (OSTF contributors)" then
                write("scanner.tsv",candidate.."\t"..id)
                name=candidate
                break
            end
        end
        assert(name,"VST3 selector absent from the host inventory")
    end
    local selector=r.TrackFX_AddByName(selected,name,false,-1)
    local instrument=assert(r.TrackFX_AddByName(native,"Portable DSP Polyphonic Sine Preview",false,-1))
    local master=r.GetMasterTrack(0)
    local tap=r.TrackFX_AddByName(master,"Portable DSP Gain Preview",false,-1)
    assert(selector==0 and instrument==0 and tap==0,"fixture scan")
    for pin=0,3 do assert(r.TrackFX_SetPinMappings(selected,0,0,pin,1<<pin,0)) end
    for pin=0,1 do assert(r.TrackFX_SetPinMappings(selected,0,1,pin,1<<pin,0)) end
    local param_ok,param=r.TrackFX_GetParamName(selected,0,0,"")
    assert(param_ok and param=="Main input selected",param)
    assert(r.TrackFX_SetParamNormalized(selected,0,0,1))
    assert(r.TrackFX_SetNamedConfigParm(native,0,"clap_chunk",state))
    for i=0,74 do
        local item=assert(r.AddMediaItemToTrack(retained))
        for k,v in pairs({D_POSITION=(32768+i*1024)/rate,D_LENGTH=1024/rate,B_LOOPSRC=0,
                D_FADEINLEN=0,D_FADEOUTLEN=0,D_FADEINLEN_AUTO=0,D_FADEOUTLEN_AUTO=0}) do
            assert(r.SetMediaItemInfo_Value(item,k,v))
        end
        local take=assert(r.AddTakeToMediaItem(item))
        assert(r.SetMediaItemTake_Source(take,assert(r.PCM_Source_CreateFromFile(root.."/lead.wav"))))
        assert(r.SetMediaItemTakeInfo_Value(take,"D_STARTOFFS",1600/rate))
    end
    local item=assert(r.CreateNewMIDIItemInProj(native,0,132000/rate,false))
    local take=assert(r.GetActiveTake(item))
    assert(r.MIDI_InsertNote(take,false,false,r.MIDI_GetPPQPosFromProjTime(take,32775/rate),
        r.MIDI_GetPPQPosFromProjTime(take,132000/rate),0,69,80,false))
    r.UpdateArrange()
    r.Main_SaveProjectEx(0,root.."/before.rpp",0)
    return selected,native,master
end
local function run()
    assert(format=="clap" or format=="vst3","Unknown selector fixture format")
    local handle=assert(io.open(root.."/native-state.b64","rb"))
    local state=handle:read("*a")
    handle:close()
    local selected,native,master
    if reopening then
        assert(r.CountTracks(0)==3,"Open the saved project before starting the restore capture")
        selected,native,master=r.GetTrack(0,0),r.GetTrack(0,2),r.GetMasterTrack(0)
        local ok,param=r.TrackFX_GetParamName(selected,0,0,"")
        assert(ok and param=="Main input selected","Saved selector is missing")
        assert(r.TrackFX_GetParamNormalized(selected,0,0)==0,"Saved selector value differs")
        ok,param=r.TrackFX_GetNamedConfigParm(native,0,"clap_chunk")
        assert(ok and param==state,"Saved instrument state differs")
        write("restored.tsv","0\t"..param)
    else
        selected,native,master=prepare(state)
    end
    r.SetEditCurPos(0,false,false)
    r.Audio_Init()
    local _, mode=r.GetAudioDeviceInfo("MODE")
    local _, sample_rate=r.GetAudioDeviceInfo("SRATE")
    local _, partition=r.GetAudioDeviceInfo("BSIZE")
    assert(mode=="WASAPI" and sample_rate=="48000", tostring(mode)..":"..tostring(sample_rate))
    write("audio.tsv",table.concat({r.GetAppVersion(),mode,sample_rate,partition},"	"))
    local jumped,requested=false,false
    local before,after
    local started=r.time_precise()
    local playing=false
    local function update()
        if not playing and r.time_precise()-started>0.5 then
            r.OnPlayButton()
            playing=true
        end
        local pos=math.floor(r.GetPlayPosition()*rate+0.5)
        if not jumped and pos>=6000 then
            before=pos
            jumped=true
            r.SetEditCurPos(24576/rate,false,true)
        elseif not reopening and jumped and not requested and pos>=49152 then
            local ok,actual=r.TrackFX_GetNamedConfigParm(native,0,"clap_chunk")
            assert(ok and actual==state,"preset readback differs")
            requested=true
            assert(r.TrackFX_SetParamNormalized(selected,0,0,0))
            after=math.floor(r.GetPlayPosition()*rate+0.5)
            write("selection.tsv",table.concat({before,24576,pos,after,actual},"	"))
        elseif (requested or reopening) and pos>=89000 then
            r.OnStopButton()
            r.Main_SaveProjectEx(0,root..(reopening and "/restored.rpp" or "/after.rpp"),0)
            r.TrackFX_SetOffline(selected,0,true)
            r.TrackFX_SetOffline(master,0,true)
            r.Audio_Quit()
            write("done.txt","complete")
            return
        end
        assert(r.time_precise()-started<13,"transport timed out")
        r.defer(function()
            local ok,msg=xpcall(update,debug.traceback)
            if not ok then write("error.txt",msg); r.OnStopButton(); r.Main_OnCommand(40004,0) end
        end)
    end
    update()
end
local ok,msg=xpcall(run,debug.traceback)
if not ok then write("error.txt",msg); r.OnStopButton(); r.Main_OnCommand(40004,0) end
