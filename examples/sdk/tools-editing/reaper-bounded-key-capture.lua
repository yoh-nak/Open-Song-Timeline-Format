-- SPDX-License-Identifier: MIT
-- Capture a bounded notated key change in a dedicated REAPER MIDI take.
local out = assert(os.getenv("OSTF_KEY_CAPTURE_DIR"))
local phase = assert(os.getenv("OSTF_KEY_CAPTURE_PHASE"))
local bridge = os.getenv("OSTF_KEY_CAPTURE_BRIDGE") == "1"
local function write(name, data)
    local file = assert(io.open(out .. "/" .. name, "wb"))
    assert(file:write(data))
    file:close()
end

local function publish(name, data)
    write(name .. ".tmp", data)
    assert(os.rename(out .. "/" .. name .. ".tmp", out .. "/" .. name))
end

local function track_take(index)
    local track = assert(reaper.GetTrack(0, index))
    assert(reaper.CountTrackMediaItems(track) == 1)
    return assert(reaper.GetActiveTake(reaper.GetTrackMediaItem(track, 0)))
end

local function insert_key(take, qn, sharps, minor)
    local ppq = reaper.MIDI_GetPPQPosFromProjQN(take, qn)
    assert(reaper.MIDI_InsertEvt(take, false, false, ppq, string.char(0xff, 0x59, 2, sharps, minor)))
    reaper.MIDI_Sort(take)
end

local function key_rows(take)
    local ok, data = reaper.MIDI_GetAllEvts(take, "")
    assert(ok)
    local position, ppq = 1, 0
    local rows = {}
    while position <= #data do
        local delta, flags, message
        delta, flags, message, position = string.unpack("<i4Bs4", data, position)
        ppq = ppq + delta
        if #message == 5 and message:byte(1) == 0xff and message:byte(2) == 0x59 then
            assert(message:byte(3) == 2 and flags == 0)
            local time = reaper.MIDI_GetProjTimeFromPPQPos(take, ppq)
            rows[#rows + 1] = string.format("%d,%d,%d,%d", math.floor(time * 48000 + 0.5), ppq,
                                            message:byte(4), message:byte(5))
        end
    end
    return table.concat(rows, "\n"), data
end

local function snapshot()
    local project = assert(reaper.EnumProjects(-1, ""))
    local revision = reaper.GetProjectStateChangeCount(project)
    local track = reaper.GetTrack(project, 0)
    local item = track and reaper.CountTrackMediaItems(track) == 1 and reaper.GetTrackMediaItem(track, 0)
    local take = item and reaper.GetActiveTake(item)
    if not take or not reaper.TakeIsMIDI(take) then return {project = project, revision = revision} end
    local ok, take_id = reaper.GetSetMediaItemTakeInfo_String(take, "GUID", "", false)
    assert(ok and #take_id > 0)
    local _, data = key_rows(take)
    return {project = project, revision = revision, take_id = take_id, take = take, midi = data}
end

local function guarded_insert(preview, qn, sharps, minor)
    -- Check and apply on the host thread without yielding or calling a Tool between them.
    local current = snapshot()
    if current.project ~= preview.project or current.revision ~= preview.revision
        or current.take_id ~= preview.take_id or current.midi ~= preview.midi then
        return false, current.revision, "REAPER_KEY_EDIT_STALE"
    end
    reaper.Undo_BeginBlock2(current.project)
    insert_key(current.take, qn, sharps, minor)
    reaper.Undo_EndBlock2(current.project, "Apply bounded OSTF key change", -1)
    return true, current.revision, "APPLIED"
end

local function observe(label, save)
    assert(reaper.CountTracks(0) == 2 and reaper.Master_GetTempo() == 120)
    local keys, harmony = key_rows(track_take(0))
    local _, unaffected = key_rows(track_take(1))
    write(label .. "-keys.csv", keys .. "\n")
    write(label .. "-harmony.bin", harmony)
    write(label .. "-peer.bin", unaffected)
    local undo = reaper.Undo_CanUndo2(0) or ""
    local redo = reaper.Undo_CanRedo2(0) or ""
    write(label .. "-history.txt", undo .. "\n" .. redo .. "\n")
    if save then reaper.Main_SaveProjectEx(0, out .. "/" .. label .. ".rpp", 0) end
end

local function create_take(index, name)
    reaper.InsertTrackAtIndex(index, false)
    local track = assert(reaper.GetTrack(0, index))
    assert(reaper.GetSetMediaTrackInfo_String(track, "P_NAME", name, true))
    local item = assert(reaper.CreateNewMIDIItemInProj(track, 0, 4, true))
    return assert(reaper.GetActiveTake(item))
end

local function finish(ok, failure)
    write(ok and phase .. ".done" or phase .. ".error", ok and reaper.GetAppVersion() or failure)
    if phase == "first" then
        local filename = ok and "redo.rpp" or "before.rpp"
        local saved = io.open(out .. "/" .. filename, "rb")
        if saved then
            saved:close()
            reaper.Main_openProject("noprompt:" .. out .. "/" .. filename)
        end
    end
    reaper.Main_OnCommand(40004, 0)
end

local function exchange(label, preview, payload, frame, complete)
    write(label .. "-snapshot.json", payload)
    publish(label .. "-ready.txt", string.format("%s\n%d\n", preview.take_id, preview.revision))
    local deadline = reaper.time_precise() + 12
    local function poll()
        local f = io.open(out .. "/" .. label .. "-request.txt", "rb")
        if not f then
            if reaper.time_precise() >= deadline then error("Timed out waiting for the guarded edit request.") end
            reaper.defer(function()
                local ok, failure = xpcall(poll, debug.traceback)
                if not ok then finish(false, failure) end
            end)
            return
        end
        local take_id, revision, start_frame, key = f:read("*l", "*l", "*l", "*l")
        local requested_snapshot = f:read("*a")
        f:close()
        assert(take_id == preview.take_id and tonumber(revision) == preview.revision
               and tonumber(start_frame) == frame and key == "A minor" and requested_snapshot == payload,
               "The guarded request does not match the native preview.")
        local applied, before, reason = guarded_insert(preview, frame / 24000, 0, 1)
        local after = snapshot().revision
        assert(applied and after > before or not applied and after == before)
        publish(label .. "-receipt.csv", string.format("%s,%d,%d\n", reason, before, after))
        complete(applied, before, reason)
    end
    poll()
end

local function run()
    if phase == "reopen" then
        observe("reopened", true)
        return
    end
    assert(phase == "first" and reaper.CountTracks(0) == 0 and reaper.Master_GetTempo() == 120)
    reaper.Undo_BeginBlock2(0)
    local harmony = create_take(0, "Harmony key signatures")
    local peer = create_take(1, "Unrelated notes")
    insert_key(harmony, 0, 0, 0)
    insert_key(harmony, 1, 1, 0)
    assert(reaper.MIDI_InsertNote(peer, false, false, 0, 480, 0, 77, 96, false))
    reaper.Undo_EndBlock2(0, "Seed the acceptance project", -1)
    observe("before", true)
    local f = assert(io.open(out .. "/approved-range.txt", "r"))
    local first, last = f:read("*n", "*n")
    f:close()
    assert(first == 12000 and last == 24000 and key_rows(harmony) == "0,0,0,0\n24000,960,1,0")
    local preview = snapshot()
    reaper.Undo_BeginBlock2(0)
    insert_key(harmony, first / 24000, 2, 0)
    reaper.Undo_EndBlock2(0, "Apply competing native key", -1)
    observe("competing", true)
    local ok, revision, reason = guarded_insert(preview, first / 24000, 0, 1)
    assert(not ok and revision ~= preview.revision)
    write("stale-commit.csv", string.format("%s,%d,%d\n", reason, preview.revision, revision))
    observe("refused", true)
    reaper.Undo_DoUndo2(0)
    observe("restored", true)
    assert(key_rows(harmony) == "0,0,0,0\n24000,960,1,0")
    local refreshed = snapshot()
    assert(refreshed.take_id == preview.take_id and refreshed.midi == preview.midi)
    ok, revision, reason = guarded_insert(preview, first / 24000, 0, 1)
    assert(not ok and revision == refreshed.revision)
    write("stale-after-undo.csv", string.format("%s,%d,%d\n", reason, preview.revision, revision))
    observe("refused-after-undo", true)
    local function record_applied(applied, before, status)
        assert(applied and before == refreshed.revision)
        write("fresh-commit.csv", string.format("%s,%d,%d\n", status, refreshed.revision, before))
        observe("applied", true)
        reaper.Undo_DoUndo2(0)
        observe("undo", true)
        reaper.Undo_DoRedo2(0)
        observe("redo", true)
    end
    if bridge then
        -- The fixture checks both captured key rows before offering this same projection for the two revisions.
        local payload = '{"key_signatures":[[0,"C major"],[24000,"G major"]],"sample_rate":48000,'
                        .. '"tempo":{"tempos":[{"bpm":120,"tick":0}]}}'
        exchange("bridge-stale", preview, payload, first, function(applied)
            assert(not applied)
            observe("bridge-refused", true)
            exchange("bridge-fresh", refreshed, payload, first, function(...)
                record_applied(...)
                finish(true)
            end)
        end)
        return true
    end
    record_applied(guarded_insert(refreshed, first / 24000, 0, 1))
end

local ok, pending = xpcall(run, debug.traceback)
if not ok or not pending then finish(ok, pending) end
