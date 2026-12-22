"""Independent ABI 1 consumer. Run after verify.cmd, using the build directory."""
from ctypes import (CDLL, Structure, c_uint8, c_uint32, c_int32, c_void_p, c_float,
                    POINTER, byref, sizeof, alignment)
from pathlib import Path
from struct import unpack
from zlib import crc32


class Event(Structure):
    _fields_ = [("frame", c_uint32), ("track", c_uint8), ("midi", c_uint8 * 3)]


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def main():
    lib = CDLL(str(Path("bin/ostf_keys.dll").resolve(strict=True)))
    handle, u32, plane = c_void_p, c_uint32, POINTER(c_float)

    def bind(name, result, *args):
        fn = getattr(lib, "ostf_keys_" + name)
        fn.argtypes, fn.restype = args, result
        return fn

    abi = bind("abi", u32)
    create = bind("create", c_int32, u32, u32, c_void_p, u32, POINTER(handle))
    destroy = bind("destroy", None, handle)
    start = bind("start", c_int32, handle)
    stop = bind("stop", c_int32, handle)
    process = bind("process", c_int32, handle, plane, plane, u32, POINTER(Event), u32)
    require(abi() == 1 and sizeof(Event) == 8 and alignment(Event) == 4, "ABI")
    saved = Path("keys.state").read_bytes()
    _, body = saved.split(b"\n", 1)
    for old, new, status in [(b"cpp17-source", b"other", 4),
                             (b"org.open-song-timeline-format", b"org.other", 4),
                             (b"instrument.keys", b"instrument.other", 4),
                             (b"0.26.0-rc.1", b"0.26.0", 5),
                             (b"KeysState 1", b"KeysState 2", 5)]:
        altered = body.replace(old, new, 1)
        require(altered != body, "unexpected fixture")
        data = f"{crc32(altered):08x}\n".encode() + altered
        slot = handle(1)
        require(create(48000, 512, data, len(data), byref(slot)) == status
                and not slot, f"wrong rejection for {new}")
    for bad in (saved[:-1], saved + b"x", b"x" + saved[1:]):
        slot = handle(1)
        require(create(48000, 512, bad, len(bad), byref(slot)) == 3 and not slot, "damage")

    header, *rows = Path("keys.events").read_text("ascii").splitlines()
    score = [list(map(int, line.split())) for line in rows]
    require(header == "KeysEvents 1 48000 72000" and len(score) == 20, "events")
    ref = unpack("<144000f", Path("original.f32").read_bytes())
    slot = handle()
    require(create(48000, 512, saved, len(saved), byref(slot)) == 0 and slot, "restore")
    try:
        for width in (257, 480):
            require(start(slot) == 0, "start")
            for pos in range(0, 72000, width):
                n = min(width, 72000-pos)
                local = [Event(at-pos, track, (c_uint8*3)(*msg))
                         for at, track, *msg in score if pos <= at < pos+n]
                left, right = (c_float*n)(), (c_float*n)()
                events = (Event*len(local))(*local)
                require(process(slot, left, right, n, events, len(local)) == 0, "render")
                require(tuple(left) == ref[2*pos:2*(pos+n):2]
                        and tuple(right) == ref[2*pos+1:2*(pos+n):2], f"audio at {pos}")
            require(stop(slot) == 0, "stop")
    finally:
        destroy(slot)
    print("ABI 1: six exports, eight rejection vectors, 144000 exact stereo frames")


if __name__ == "__main__":
    main()
