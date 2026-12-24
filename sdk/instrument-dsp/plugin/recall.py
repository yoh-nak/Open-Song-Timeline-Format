"""Independent CLAP reader for Windows x64. Run after clap-test.cmd."""
import ctypes as c
from pathlib import Path
import struct
import threading
from concurrent.futures import ThreadPoolExecutor
import zlib

P, U, B, S = c.c_void_p, c.c_uint32, c.c_bool, c.c_char_p
F = c.CFUNCTYPE
ID = b'org.ostf.instrument.synth'
PREFIX = b'CLAP:' + ID + b'\0'
Version = U*3


def record(kind, **fields):
    return type(kind, (c.Structure,), {'_fields_': list(fields.items())})


Entry = record('Entry', version=Version, init=F(B, S), deinit=F(None), factory=F(P, S))
Factory = record('Factory', count=P, descriptor=P, create=F(P, P, P, S))
Host = record('Host', version=Version, data=P, name=S, vendor=S, url=S, version_text=S,
              extension=F(P, P, S), restart=F(None, P), process=F(None, P), callback=F(None, P))
Plugin = record('Plugin', descriptor=P, data=P, init=F(B, P), destroy=F(None, P),
                activate=F(B, P, c.c_double, U, U), deactivate=F(None, P), start=F(B, P),
                stop=F(None, P), reset=F(None, P), process=F(c.c_int32, P, P),
                extension=F(P, P, S), main=P)
State = record('State', save=F(B, P, P), load=F(B, P, P))
Transfer = F(c.c_int64, P, P, c.c_uint64)
Stream = record('Stream', ctx=P, transfer=Transfer)
Audio = record('Audio', samples=P, doubles=P, channels=U, latency=U, mask=c.c_uint64)
Inputs = record('Inputs', ctx=P, size=F(U, P), get=F(P, P, U))
Process = record('Process', time=c.c_int64, frames=U, transport=P, inputs=P, outputs=P,
                 nin=U, nout=U, events=P, out_events=P)


def at(address, kind):
    if not address:
        raise RuntimeError('missing plug-in, factory or state extension')
    return kind.from_address(address)


def load(state, plugin, data, error=False):
    pos = 0

    def read(_, dest, requested):
        nonlocal pos
        if error and pos >= 6:
            return -1
        block = data[pos:pos+min(requested, 3)]
        c.memmove(dest, block, len(block))
        pos += len(block)
        return len(block)
    stream = Stream(None, Transfer(read))
    result = state.load(plugin, c.byref(stream))
    if not error:
        assert pos == min(len(data), 133)
    return result


def save(state, plugin, blocked=False):
    data = bytearray()

    def write(_, src, requested):
        if blocked:
            return 0
        n = min(requested, 5)
        data.extend(c.string_at(src, n))
        return n
    stream = Stream(None, Transfer(write))
    return bytes(data) if state.save(plugin, c.byref(stream)) else None


def render(api, plugin, score):
    left, right = bytearray(), bytearray()
    for start in range(0, 8192, 127):
        n = min(127, 8192-start)
        messages = [c.create_string_buffer(struct.pack('<IIHHIHBBBx', 24, t-start, 0, 10,
                                                      0, 0, status, a, b))
                    for t, status, a, b in score if start <= t < start+n]
        inputs = Inputs(None, F(U, P)(lambda _: len(messages)),
                        F(P, P, U)(lambda _, i: c.addressof(messages[i])))
        l, r = (c.c_float*n)(), (c.c_float*n)()
        planes = (P*2)(c.addressof(l), c.addressof(r))
        audio = Audio(c.addressof(planes), None, 2, 0, 0)
        block = Process(-1, n, None, None, c.addressof(audio), 0, 1, c.addressof(inputs), None)
        if api.process(plugin, c.byref(block)) != 1:
            raise RuntimeError('process failed')
        left.extend(bytes(l))
        right.extend(bytes(r))
    return bytes(left+right)


def seal(body):
    return bytes(body) + struct.pack('<I', zlib.crc32(body))


def inspect_record(data):
    """Diagnostic for this exact setup layout. The plug-in validates independently."""
    if len(data) != 132 or seal(data[:-4]) != data:
        return 'corrupt'
    if not data.startswith(b'CLAP:'):
        return 'format'
    if not data.startswith(PREFIX):
        return 'id'
    if data[len(PREFIX)] != 1:
        return 'revision'
    if any(value > (3 if index % 6 == 0 else 127)
           for index, value in enumerate(data[32:-4])):
        return 'corrupt'
    return 'ok'


def restore(state, plugin, data):
    if not plugin:
        return 'missing'
    if not state:
        return 'unsupported'
    reason = inspect_record(data)
    if reason != 'ok':
        return reason
    if not load(state, plugin, data):
        return 'apply'
    return 'ok' if save(state, plugin) == data else 'verify'


def overlap(api, plugin, state, defaults, data):
    # Keep callbacks off this audio thread. CDLL releases the GIL for process().
    ready, done = threading.Event(), threading.Event()

    def audio():
        l, r = (c.c_float*128)(), (c.c_float*128)()
        planes = (P*2)(c.addressof(l), c.addressof(r))
        output = Audio(c.addressof(planes), None, 2, 0, 0)
        block = Process(-1, 128, None, None, c.addressof(output), 0, 1, None, None)
        count = 0
        while not done.is_set():
            assert api.process(plugin, c.byref(block)) == 1
            count += 1
            ready.set()
        return count

    with ThreadPoolExecutor(max_workers=1) as pool:
        future = pool.submit(audio)
        try:
            if not ready.wait(10):
                done.set()
                future.result()
                raise RuntimeError("audio thread did not start")
            for i in range(256):
                expected = (defaults, data)[i%2]
                assert load(state, plugin, expected)
                actual = save(state, plugin)
                assert actual is not None, ('save failed', i)
                assert actual == expected, ('wrong snapshot', i, actual.hex())
        finally:
            done.set()
        assert future.result() > 1


def verify(api, plugin):
    state = at(api.extension(plugin, b'clap.state'), State)
    data = Path('setup.bin').read_bytes()
    score = [tuple(map(int, row.split())) for row in Path('recall.events').read_text().splitlines()]
    reference = Path('recall.f32').read_bytes()
    expected = bytes(v for i in range(16) for v in (i%4, 110-i, 4+i*8, 120-i, 30+i*5, 10+i*7))
    assert data == seal(PREFIX + bytes([1]) + expected)
    assert len(score) == 32 and len(reference) == 65536 and any(reference)
    defaults = save(state, plugin)
    assert restore(None, None, data) == 'missing'
    assert restore(None, plugin, data) == 'unsupported'
    assert defaults != data and restore(state, plugin, data) == 'ok'
    # Fault injection: a host stub refusing a load or claiming success without applying it.
    for accepted, reason in ((False, 'apply'), (True, 'verify')):
        def consume_without_apply(_, stream):
            scratch = c.create_string_buffer(132)
            while at(stream, Stream).transfer(stream, scratch, 132) > 0:
                pass
            return accepted
        stub = State(state.save, F(B, P, P)(consume_without_apply))
        assert restore(stub, plugin, defaults) == reason
    assert api.activate(plugin, 48000, 1, 128)
    try:
        assert api.start(plugin)
        try:
            assert render(api, plugin, score) == reference
            assert save(state, plugin) == data
            assert load(state, plugin, defaults)
            assert render(api, plugin, score) != reference
            assert load(state, plugin, data)
            assert save(state, plugin) == data
            assert render(api, plugin, score) == reference
            # Mutate the header and payload with a fresh checksum to isolate each rejection.
            bad = {'truncated': data[:-1], 'trailing': data+b'x', 'empty': b'',
                   'checksum': data[:-1]+bytes([data[-1]^1])}
            for key, offset, value in [('format', 0, 88), ('id', 10, 89), ('revision', len(PREFIX), 2),
                                       ('program', 32, 4), ('cc', 33, 128)]:
                body = bytearray(data[:-4])
                body[offset] = value
                bad[key] = seal(body)
            for name, payload in bad.items():
                expected_reason = name if name in ('format', 'id', 'revision') else 'corrupt'
                assert restore(state, plugin, payload) == expected_reason, name
                assert not load(state, plugin, payload), name
                assert save(state, plugin) == data, name
            assert not load(state, plugin, data, error=True)
            assert save(state, plugin, blocked=True) is None
            assert save(state, plugin) == data
            overlap(api, plugin, state, defaults, data)
            api.reset(plugin)
            assert render(api, plugin, score) == reference
        finally:
            api.stop(plugin)
    finally:
        api.deactivate(plugin)
    assert save(state, plugin) == data
    print('16 channels, 8192 exact stereo frames, inactive/active load, 9 bad states, 2 I/O failures and 256 overlapping saves OK')


def main(check=verify):
    if not __debug__:
        raise RuntimeError('run without -O')
    path = Path('OSTFSynth.clap').resolve()
    dll = c.CDLL(str(path))
    entry = Entry.in_dll(dll, 'clap_entry')
    assert entry.init(str(path).encode())
    try:
        factory = entry.factory(b'clap.plugin-factory')
        noop = F(None, P)(lambda _: None)
        host = Host(Version(1, 2, 7), None, b'Recall reader', b'OSTF', b'https://github.com/yoh-nak',
                    b'1', F(P, P, S)(lambda *_: None), noop, noop, noop)
        create = at(factory, Factory).create
        assert not create(factory, c.byref(host), ID+b'.missing')
        plugin = create(factory, c.byref(host), ID)
        api = at(plugin, Plugin)
        try:
            assert api.init(plugin)
            check(api, plugin)
        finally:
            api.destroy(plugin)
    finally:
        entry.deinit()


if __name__ == '__main__':
    main()
