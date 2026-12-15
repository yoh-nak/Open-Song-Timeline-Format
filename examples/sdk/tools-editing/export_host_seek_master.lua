-- SPDX-License-Identifier: MIT
-- Call after playback stops. Reset gmem cell zero before each run.
return function(path)
    reaper.gmem_attach("OSTF_Host_Seek_Master")
    local frames = math.tointeger(reaper.gmem_read(0))
    assert(frames and frames > 0 and frames < 90000, "Incomplete master capture")
    local output = assert(io.open(path, "wb"))
    for frame = 0, frames - 1 do
        local offset = 8 + 2 * frame
        assert(output:write(string.pack("<ff", reaper.gmem_read(offset), reaper.gmem_read(offset + 1))))
    end
    assert(output:close())
    return frames
end
