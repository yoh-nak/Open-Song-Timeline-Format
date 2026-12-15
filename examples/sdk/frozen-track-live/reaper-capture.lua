-- SPDX-License-Identifier: MIT
-- Play saved source gates through REAPER's mixer and capture its stereo master.
local root = assert(os.getenv("OSTF_FROZEN_RUN"))
local phase = assert(os.getenv("OSTF_FROZEN_PHASE"))
local dynamic = os.getenv("OSTF_FROZEN_DYNAMIC") == "1"
local tickets = os.getenv("OSTF_FROZEN_TICKETS") == "1"
local seeking = os.getenv("OSTF_FROZEN_SEEK") == "1"
local direct = os.getenv("OSTF_FROZEN_DIRECT") == "1"
local strict_timing = os.getenv("OSTF_FROZEN_STRICT_TIMING") == "1"
local capture_notes = os.getenv("OSTF_FROZEN_CAPTURE_NOTES") == "1"
local retained_index, native_index = direct and 2 or 3, direct and 3 or 4
local rate, frames, prefix = 48000, 10240, 4096
local seek_destination = prefix + 7 * frames / 4
local function put(name, value)
    local file = assert(io.open(root .. "/" .. phase .. "-" .. name, "wb"))
    assert(file:write(value))
    file:close()
end
local function track(index)
    return assert(reaper.GetTrack(0, index))
end
local function add_track(index, name, gain, mains)
    reaper.InsertTrackAtIndex(index, false)
    local result = track(index)
    assert(reaper.GetSetMediaTrackInfo_String(result, "P_NAME", name, true))
    for key, value in pairs({D_VOL=gain, D_PANLAW=1, I_PERFFLAGS=2, B_MAINSEND=mains}) do
        assert(reaper.SetMediaTrackInfo_Value(result, key, value))
    end
    return result
end
local function add_audio(target, filename, at)
    local item = assert(reaper.AddMediaItemToTrack(target))
    for key, value in pairs({D_POSITION=at/rate, D_LENGTH=frames/rate, B_LOOPSRC=0,
                             D_FADEINLEN=0, D_FADEOUTLEN=0, D_FADEINLEN_AUTO=0, D_FADEOUTLEN_AUTO=0}) do
        assert(reaper.SetMediaItemInfo_Value(item, key, value))
    end
    local take = assert(reaper.AddTakeToMediaItem(item))
    reaper.SetMediaItemTake_Source(take, assert(reaper.PCM_Source_CreateFromFile(root .. "/" .. filename)))
end
local function send(source, destination, gain, mode, destination_channels)
    local index = reaper.CreateTrackSend(source, destination)
    assert(index == 0)
    for key, value in pairs({D_VOL=gain, I_SENDMODE=mode, I_MIDIFLAGS=31, I_DSTCHAN=destination_channels or 0}) do
        assert(reaper.SetTrackSendInfo_Value(source, 0, index, key, value))
    end
end
local function source_position(target, index, expected)
    local item = assert(reaper.GetTrackMediaItem(target, index))
    assert(math.abs(reaper.GetMediaItemInfo_Value(item, "D_POSITION") * rate - expected) < 1e-6)
    assert(math.abs(reaper.GetMediaItemInfo_Value(item, "D_LENGTH") * rate - frames) < 1e-6)
    return item
end
local function run()
    local state_file = assert(io.open(root .. "/native-state.b64", "rb"))
    local state = state_file:read("*a")
    state_file:close()
    local recipe = assert(io.open(root .. "/recipe.txt", "r"))
    local lead_gain, peer_gain, bus_gain, lead_send, peer_send, pitch, velocity, first, last =
        recipe:read("*n", "*n", "*n", "*n", "*n", "*n", "*n", "*n", "*n")
    recipe:close()
    if strict_timing then
        reaper.Main_openProject("noprompt:" .. assert(os.getenv("OSTF_FROZEN_TIMING_PROJECT")))
    elseif phase ~= "reopen" then
        assert(reaper.CountTracks(0) == 0)
        local lead = add_track(0, "lead-channel", lead_gain, 1)
        local peer = add_track(1, "peer-channel", peer_gain, 1)
        if not direct then
            local bus = add_track(2, "submix", bus_gain, 1)
            send(lead, bus, lead_send, 0)
            send(peer, bus, peer_send, 3)
        end
        local retained = add_track(retained_index, "Retained lead", 1, 0)
        local native = add_track(native_index, "Restored lead", 1, 0)
        send(retained, lead, 1, 0)
        if dynamic then
            assert(reaper.SetMediaTrackInfo_Value(lead, "I_NCHAN", 4))
            send(native, lead, 1, 0, 2)
            assert(reaper.TrackFX_AddByName(lead, "JS: OSTF Frozen Restore Gate", false, -1) == 0)
            for pin = 0, 3 do assert(reaper.TrackFX_SetPinMappings(lead, 0, 0, pin, 1 << pin, 0)) end
            for pin = 0, 1 do assert(reaper.TrackFX_SetPinMappings(lead, 0, 1, pin, 1 << pin, 0)) end
            for pass = 0, 2 do add_audio(retained, "lead.wav", prefix + frames * pass) end
        else
            send(native, lead, 1, 0)
            add_audio(retained, "lead.wav", prefix)
        end
        for pass = 0, 2 do add_audio(peer, "peer.wav", prefix + frames * pass) end
        assert(reaper.SetTempoTimeSigMarker(0, -1, 0, 0, 0, 120, 4, 4, false))
        local fx = reaper.TrackFX_AddByName(native, "Portable DSP Polyphonic Sine Preview", false, -1)
        assert(fx == 0)
        if dynamic then
            assert(reaper.TrackFX_SetParam(native, fx, 0, 1))
        else
            assert(reaper.TrackFX_SetNamedConfigParm(native, fx, "clap_chunk", state))
        end
        if dynamic or phase ~= "withheld" then
            local at = prefix + frames * 2
            local item = assert(reaper.CreateNewMIDIItemInProj(native, at / rate, (at + frames) / rate, false))
            local take = assert(reaper.GetActiveTake(item))
            local start = reaper.MIDI_GetPPQPosFromProjTime(take, (at + first) / rate)
            local finish = reaper.MIDI_GetPPQPosFromProjTime(take, (at + last) / rate)
            assert(reaper.MIDI_InsertNote(take, false, false, start, finish, 0, pitch, velocity, false))
        end
        assert(reaper.TrackFX_AddByName(reaper.GetMasterTrack(0), "JS: OSTF Frozen Restore Master Capture", false, -1) == 0)
    else
        reaper.Main_openProject("noprompt:" .. root .. "/first.rpp")
    end
    assert(reaper.CountTracks(0) == native_index + 1)
    local sends = {{retained_index, 0, 1, 0}, {native_index, 0, 1, 0}}
    if not direct then
        table.insert(sends, {0, 2, lead_send, 0})
        table.insert(sends, {1, 2, peer_send, 3})
    end
    for _, row in ipairs(sends) do
        local path = track(row[1])
        assert(reaper.GetTrackNumSends(path, 0) == 1)
        assert(reaper.GetTrackSendInfo_Value(path, 0, 0, "P_DESTTRACK") == track(row[2]))
        assert(reaper.GetTrackSendInfo_Value(path, 0, 0, "I_SENDMODE") == row[4])
        assert(reaper.GetTrackSendInfo_Value(path, 0, 0, "I_DSTCHAN") == (dynamic and row[1] == native_index and 2 or 0))
        assert(math.abs(reaper.GetTrackSendInfo_Value(path, 0, 0, "D_VOL") - row[3]) < 1e-8)
    end
    assert(reaper.CountTrackMediaItems(track(0)) == 0)
    if not direct then assert(reaper.CountTrackMediaItems(track(2)) == 0) end
    assert(reaper.CountTrackMediaItems(track(1)) == 3 and reaper.CountTrackMediaItems(track(retained_index)) == (dynamic and 3 or 1))
    for pass = 0, 2 do source_position(track(1), pass, prefix + frames * pass) end
    for pass = 0, dynamic and 2 or 0 do source_position(track(retained_index), pass, prefix + frames * pass) end
    local native = track(native_index)
    assert(reaper.CountTrackMediaItems(native) == (not dynamic and phase == "withheld" and 0 or 1))
    if dynamic or phase ~= "withheld" then source_position(native, 0, prefix + frames * 2) end
    local ok, actual = reaper.TrackFX_GetNamedConfigParm(native, 0, "clap_chunk")
    assert(ok and (dynamic and actual ~= state or not dynamic and actual == state))
    if dynamic then put("before.b64", actual) end
    local found, name = reaper.TrackFX_GetFXName(reaper.GetMasterTrack(0), 0, "")
    assert(found and name:find("OSTF Frozen Restore Master Capture", 1, true))
    reaper.GetSetRepeat(0)
    reaper.SetEditCurPos(0, false, false)
    reaper.Audio_Init()
    local _, mode = reaper.GetAudioDeviceInfo("MODE")
    local _, sample_rate = reaper.GetAudioDeviceInfo("SRATE")
    local _, block = reaper.GetAudioDeviceInfo("BSIZE")
    assert(mode == "WASAPI" and sample_rate == "48000")
    reaper.Main_SaveProjectEx(0, root .. "/" .. phase .. ".rpp", 0)
    reaper.gmem_attach("OSTF_Frozen_Restore_Master")
    for i = 0, 31 + 6 * frames do reaper.gmem_write(i, 0) end
    local expected_ticket = tickets and 2 or 1
    local restore_ticket = tickets and ({stale=1, foreign=3})[phase] or expected_ticket
    reaper.gmem_write(9, expected_ticket)
    if os.getenv("OSTF_FROZEN_ENDPOINT_AUDIO") == "1" then reaper.gmem_write(10, 1) end
    if seeking then reaper.gmem_write(11, 1) end
    local timing_passed = not strict_timing
    if strict_timing then
        local receipt = io.open(root .. "/" .. phase .. "-timing-frames.txt", "r")
        if receipt then
            local onset, release = receipt:read("*n", "*n")
            receipt:close()
            timing_passed = onset == prefix + 2 * frames + first and release == prefix + 2 * frames + last
        end
    end
    local started = reaper.time_precise()
    local playing = false
    local observed_at, admitted, restored = 0, 0, false
    local requested_seek, refreshed_at = false, 0
    local function capture()
        local elapsed = reaper.time_precise() - started
        if not playing and elapsed > 0.4 then
            reaper.OnPlayButton()
            playing = true
        end
        local captured = reaper.gmem_read(0)
        local restore_at = seeking and 512 or phase == "late" and 2 * frames + 1024 or frames / 2
        if dynamic and not restored and playing and reaper.GetPlayState() & 1 == 1 and phase ~= "withheld"
                and captured >= restore_at then
            local accepted = reaper.TrackFX_SetNamedConfigParm(native, 0, "clap_chunk", state)
            local loaded, state_after = reaper.TrackFX_GetNamedConfigParm(native, 0, "clap_chunk")
            restored = true
            observed_at = reaper.gmem_read(0)
            put("after.b64", loaded and state_after or "")
            if accepted and loaded and state_after == state then
                if timing_passed then reaper.gmem_write(4, restore_ticket) end
                admitted = 1
            end
        end
        if seeking and admitted == 1 and not requested_seek and captured >= 3 * frames / 4
                and reaper.gmem_read(18) < seek_destination then
            reaper.SetEditCurPos(seek_destination / rate, false, true)
            requested_seek = true
        end
        if seeking and phase == "seek-current" and requested_seek and refreshed_at == 0 and reaper.gmem_read(14) == 1
                and reaper.gmem_read(18) >= seek_destination then
            local loaded, state_after = reaper.TrackFX_GetNamedConfigParm(native, 0, "clap_chunk")
            if loaded and state_after == state then
                refreshed_at = reaper.gmem_read(18)
                reaper.gmem_write(4, reaper.gmem_read(9))
            end
        end
        local complete = seeking and reaper.gmem_read(18) == prefix + 3 * frames or not seeking and captured == 3 * frames
        if not complete and elapsed < 7 then
            reaper.defer(capture)
            return
        end
        reaper.OnStopButton()
        if not complete then
            put("error.txt", "Incomplete master capture: " .. tostring(captured))
            reaper.Main_OnCommand(40004, 0)
            return
        end
        local samples = assert(io.open(root .. "/" .. phase .. ".f32le", "wb"))
        for i = 32, 31 + 6 * frames do samples:write(string.pack("<f", reaper.gmem_read(i))) end
        samples:close()
        put("capture.tsv", table.concat({reaper.GetAppVersion(), mode, sample_rate, block,
                                        reaper.gmem_read(0), reaper.gmem_read(1)}, "\t"))
        if strict_timing then put("timing-gate.tsv", timing_passed and "1" or "0") end
        if dynamic then
            local fields = {restored and 1 or 0, observed_at, admitted, reaper.gmem_read(5),
                            reaper.gmem_read(6), reaper.gmem_read(7)}
            if tickets then
                fields[7], fields[8] = expected_ticket, reaper.gmem_read(4)
            end
            put("switch.tsv", table.concat(fields, "\t"))
            if seeking then
                put("seek.tsv", table.concat({reaper.gmem_read(12), reaper.gmem_read(13), reaper.gmem_read(14),
                                               reaper.gmem_read(15), reaper.gmem_read(16), reaper.gmem_read(17),
                                               reaper.gmem_read(9), refreshed_at}, "\t"))
            end
            local completed = root .. "/" .. phase .. "-completed.rpp"
            reaper.Main_SaveProjectEx(0, completed, 0)
            if capture_notes then
                reaper.TrackFX_SetOffline(native, 0, true)
                reaper.Main_openProject("noprompt:" .. root .. "/trace-empty.rpp")
            else
                reaper.Main_openProject("noprompt:" .. completed)
            end
        end
        reaper.Main_OnCommand(40004, 0)
    end
    reaper.defer(capture)
end
local ok, message = xpcall(run, debug.traceback)
if not ok then
    put("error.txt", message)
    reaper.Main_OnCommand(40004, 0)
end
