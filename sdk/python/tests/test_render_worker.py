"""No dependency on a live audio engine. Use deterministic test impulses only."""
from hashlib import sha256
from io import BytesIO
import json
import struct
import unittest

from ostf_sdk import render_worker as rw


def msg(op, data=b"", **fields):
    header = json.dumps(dict(v=1, op=op, **fields)).encode()
    return struct.pack(">II", len(header), len(data)) + header + data


def request(target="wav@1", frames=4801, rate=48000, quality=24):
    return dict(target=target, frames=frames, rate=rate, quality=quality, revision="r1")


def samples(n):
    return struct.pack("<ff", 0.5, -0.25) + bytes(8*(n-1))


def exchange(frames):
    output = BytesIO()
    rw.serve(BytesIO(frames), output)
    output.seek(0)
    responses = []
    while prefix := output.read(12):
        status, size, length = struct.unpack(">III", prefix)
        info = json.loads(output.read(size))
        payload = output.read(length)
        assert len(payload) == length and (status < 2 or not payload)
        responses.append((info, payload))
    return responses


def blocks(raw):
    return b"".join(msg("block", raw[start:start+4096], at=start//8) for start in range(0, len(raw), 4096))


def preview(req, data):
    init = msg("preview", **req) + blocks(data)
    return init + msg("read", offset=0)


class Render(unittest.TestCase):
    def test_capabilities(self):
        info, _ = exchange(msg("capabilities"))[0]
        self.assertEqual(len(info["routes"]), 7)
        self.assertEqual(info["maxBlockFrames"], 65536)
        self.assertEqual(exchange(msg("preview", **request(frames=0)))[0][0]["status"], "limit")
        self.assertEqual(exchange(msg("preview", **request(target="unknown")))[0][0]["status"], "unsupported")

    @unittest.skipUnless(rw.backend(), "optional av==16.0.1")
    def test_formats(self):
        av = rw.backend()
        for route in rw.capabilities()["routes"]:
            self.assertTrue(route["values"])
            for rate in route["rates"]:
                for quality in route["values"]:
                    with self.subTest(target=route["target"], rate=rate, quality=quality):
                        req = request(route["target"], rate=rate, quality=quality)
                        raw = samples(req["frames"])
                        result = exchange(preview(req, raw))
                        meta, payload = result[-2][0], result[-1][1]
                        self.assertEqual(meta["status"], "lossy")
                        self.assertEqual(meta["sourceSha256"], sha256(raw).hexdigest())
                        self.assertEqual(meta["outputSha256"], sha256(payload).hexdigest())
                        self.assertEqual(meta["outputBytes"], len(payload))
                        with av.open(BytesIO(payload)) as source:
                            frame = next(source.decode(audio=0))
                            self.assertEqual((frame.sample_rate, len(frame.layout.channels)), (rate, 2))
                            if route["unit"] == "bits":
                                decoded = av.AudioResampler(format="flt", layout="stereo", rate=rate).resample(frame)[0]
                                self.assertEqual(struct.unpack_from("<ff", bytes(decoded.planes[0])), (0.5, -0.25))
                                self.assertEqual(meta["decodedFrames"], len(raw)//8)

    @unittest.skipUnless(rw.backend(), "optional av==16.0.1")
    def test_presentation_clock(self):
        av = rw.backend()
        for target in ("vorbis@1", "aac-m4a@1"):
            for rate, count in ((48000, 640), (44100, 44101), (48000, 4801), (48000, 1024), (48000, 1536)):
                with self.subTest(target=target, rate=rate, count=count):
                    req = request(target, frames=count, rate=rate, quality=192)
                    pulse = struct.pack("<ff", .75, -.125)
                    raw = bytes(8*256) + pulse + bytes(8*(count-514)) + pulse + bytes(8*256)
                    reply = exchange(preview(req, raw))
                    meta, blob = reply[-2][0], reply[-1][1]
                    self.assertEqual(meta["presentationFrames"], count)
                    self.assertEqual(meta["decodedFrames"] - meta["trailingFrames"], count)
                    with av.open(BytesIO(blob)) as demux:
                        audio = demux.streams.audio[0]
                        self.assertEqual(audio.duration * audio.time_base * rate, count)
                        convert = av.AudioResampler(format="flt", layout="stereo", rate=rate)
                        values = [abs(x[0]) for frame in demux.decode(audio=0)
                                  for out in convert.resample(frame)
                                  for x in struct.iter_unpack("<ff", bytes(out.planes[0])[:out.samples*8])]
                    if target == "vorbis@1":
                        self.assertEqual(len(values), count)
                    self.assertEqual(max(range(count//2), key=values.__getitem__), 256)
                    self.assertEqual(max(range(count//2, count), key=values.__getitem__), count-257)

    @unittest.skipUnless(rw.backend(), "optional av==16.0.1")
    def test_transaction(self):
        req = request()
        raw = samples(req["frames"])
        start = preview(req, raw)
        size = exchange(start)[-2][0]["outputBytes"]
        pending = start + msg("read", offset=size)
        for tail, expected in [(msg("cancel"), "cancelled"),
                               (msg("acceptLoss", **dict(req, revision="r2")), "stale"),
                               (msg("acceptLoss", **req) + blocks(bytes(len(raw))), "stale"),
                               (msg("acceptLoss", **req) + blocks(raw), "ok")]:
            result = exchange(pending + tail)
            self.assertEqual(result[-1][0]["status"], expected)
            if expected == "ok":
                self.assertEqual(result[-1][0]["outputSha256"], sha256(next(b for _, b in result if b)).hexdigest())
        init = msg("preview", **req)
        for tail, expected in [(msg("cancel"), "cancelled"),
                               (msg("block", raw, at=1), "invalid"),
                               (msg("block", raw[:-1], at=0), "invalid"),
                               (msg("block", struct.pack("<ff", float("nan"), 0), at=0), "invalid")]:
            self.assertEqual(exchange(init+tail)[-1][0]["status"], expected)

    @unittest.skipUnless(rw.backend(), "optional av==16.0.1")
    def test_chunked_output(self):
        req = request(frames=140000, quality=32)
        first = preview(req, samples(req["frames"]))
        result = exchange(first+msg("read", offset=1024**2))
        self.assertEqual(len(result[-2][1]), 1024**2)
        self.assertEqual(sha256(result[-2][1]+result[-1][1]).hexdigest(), result[-3][0]["outputSha256"])


if __name__ == "__main__":
    unittest.main()
