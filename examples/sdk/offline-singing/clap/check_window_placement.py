"""Independent sparse take comparison using real host and receipt files."""
import json
import math
import struct
from pathlib import Path
from tempfile import TemporaryDirectory
import sys

from concurrent.futures import ThreadPoolExecutor
from threading import Event
from unittest.mock import patch

from receive_windows import LoopTakes, PlacementTarget, TrackBlocks, receive, receive_placed, receive_selected, receive_tracks


def check_target(target, revised, incoming, wrong, expected):
    buffers = target["stems"].copy()
    slot = PlacementTarget(**{**target, "stems": buffers})
    buffers.clear()
    initial = slot.snapshot()
    assert initial["stems"] == target["stems"]
    old = slot.begin()
    fresh = slot.begin()
    assert old(*incoming) is False
    assert fresh(*incoming) is True and fresh(*incoming) is False
    assert slot.snapshot()["stems"] == expected
    slot.replace(**target)
    failed = slot.begin()
    before = slot.snapshot()
    try:
        failed(*wrong)
    except ValueError as exc:
        assert "native receipt digest mismatch" in str(exc)
    else:
        raise AssertionError("accepted another take")
    assert failed(*incoming) is False and slot.snapshot() == before

    # Hold real verified bytes just before the final commit, without sleeps.
    with ThreadPoolExecutor(max_workers=1) as pool:
        for action in ("edit", "undo", "cancel", "supersede"):
            slot.replace(**target)
            snapshot = slot.snapshot()
            started, resume = Event(), Event()

            def held(*args, **kwargs):
                result = receive_placed(*args, **kwargs)
                started.set()
                assert resume.wait(10)
                return result

            with patch("receive_windows.receive_placed", held):
                apply = slot.begin()
                pending = pool.submit(apply, *incoming)
                try:
                    assert started.wait(10)
                    assert apply(*incoming) is False
                    if action in ("edit", "undo"):
                        slot.replace(**{**target, "stems": revised})
                        if action == "undo":
                            slot.replace(**target)
                    elif action == "cancel":
                        slot.cancel()
                    else:
                        replacement = slot.begin()
                finally:
                    resume.set()
                assert pending.result(timeout=10) is False
            after = slot.snapshot()
            assert after["stems"] == (revised if action == "edit" else target["stems"])
            assert after["revision"] == snapshot["revision"] + {"edit": 1, "undo": 2}.get(action, 0)
            if action == "supersede":
                assert replacement(*incoming) is True
                assert slot.snapshot()["stems"] == expected
    print("PASS placement target", target["rate_hz"], "edit, undo, cancel, supersede, duplicate, refusal")


def check_fade(target, revised, incoming, spans, raw):
    slot = PlacementTarget(**target)
    base = target["stems"]
    assert receive_placed(*incoming, **target, fade_frames=0) == raw
    for n in (32, 128):
        slot.replace(**target)
        assert slot.begin(fade_frames=n)(*incoming)
        output = slot.snapshot()["stems"]
        for voice, pcm in base.items():
            if voice != "voice.lower":
                assert output[voice] == pcm
                continue
            mixed = output[voice]
            cursor = 0
            for span in spans:
                left = span["startFrame"] - target["start_frame"]
                right = left + span["frameCount"]
                assert mixed[cursor:4*(left+1)] == pcm[cursor:4*(left+1)]
                assert mixed[4*(right-1):4*right] == pcm[4*(right-1):4*right]
                middle = slice(4*(left+n), 4*(right-n))
                assert mixed[middle] == revised[voice][middle]
                for i in range(1, n):
                    w = math.sin(math.pi * i / (2*n)) ** 2
                    for index in (left+i, right-1-i):
                        a, b, actual = [struct.unpack_from("<f", buf, 4*index)[0]
                                        for buf in (pcm, revised[voice], mixed)]
                        assert math.isclose(actual, (1-w)*a + w*b, rel_tol=1e-7, abs_tol=1e-12)
                cursor = 4*right
            assert mixed[cursor:] == pcm[cursor:] and mixed != raw[voice]
    before = slot.snapshot()
    for n in (True, -1, 1.5, 129):
        try:
            slot.begin(fade_frames=n)(*incoming)
        except ValueError:
            assert slot.snapshot() == before
        else:
            raise AssertionError("invalid fade accepted")
    print("PASS raised cosine", target["rate_hz"], "32/128 frames, exact boundaries and gaps")


def check_joined(target, revised, incoming, left, reference):
    slot = PlacementTarget(**target)
    before = slot.snapshot()
    for options, reason in [({}, "fade exceeds"), ({"join_adjacent": 1}, "expected boolean")]:
        try:
            slot.begin(fade_frames=128, **options)(*incoming)
        except ValueError as exc:
            assert reason in str(exc) and slot.snapshot() == before
        else:
            raise AssertionError("accepted invalid split placement")
    assert len(receive(*incoming)) == 4
    for n in (0, 32, 128):
        assert slot.begin(fade_frames=n, join_adjacent=True)(*incoming)
        actual = slot.snapshot()["stems"]
        single = receive_placed(*reference, **target, fade_frames=n)
        for voice, pcm in target["stems"].items():
            start = 4 * (left - target["start_frame"])
            hole = start + 257*4
            end = hole + 258*4
            out = actual[voice]
            assert out[:start] == pcm[:start] and out[end:] == pcm[end:]
            assert out[start:hole] == single[voice][start:hole]
            assert out[hole:hole+4] == pcm[hole:hole+4]
            for i in range(257):
                d = min(i, 256-i)
                pos = hole + 4*(1+i)
                if d >= n:
                    assert out[pos:pos+4] == revised[voice][pos:pos+4]
                elif d == 0:
                    assert out[pos:pos+4] == pcm[pos:pos+4]
                else:
                    w = math.sin(math.pi*d/(2*n))**2
                    a, b, x = [struct.unpack_from("<f", buf, pos)[0]
                               for buf in (pcm, revised[voice], out)]
                    assert math.isclose(x, a*(1-w)+b*w, rel_tol=1e-7, abs_tol=1e-12)
            if voice == "voice.lower":
                assert pcm[hole:hole+4] != revised[voice][hole:hole+4]
                assert out[start:hole] != pcm[start:hole]
        slot.replace(**target)
    print("PASS joined placement", target["rate_hz"], "17+128+112 exact, one frame retained")


def check_selected(target, incoming):
    base = target["stems"]
    lead, middle, lower = "voice.lead", "voice.middle", "voice.lower"
    muted = bytes(len(base[lead]))
    opts = dict(fade_frames=32, join_adjacent=True)
    full = receive_placed(*incoming, **target, **opts)
    assert full[lower] != base[lower]
    edited = {**base, lead: muted, middle: muted}
    single = receive_placed(*incoming, **{**target, "stems": edited}, **opts, voice_ids=[lower])
    assert single == {**edited, lower: full[lower]} and list(single) == list(base)
    pair = receive_placed(*incoming, **{**target, "stems": edited}, **opts, voice_ids=[middle, lower])
    assert pair[lead] == muted and pair[lower] == full[lower] and pair[middle] != muted

    slot = PlacementTarget(**target)
    ids = [lower]
    pending = slot.begin(**opts, voice_ids=ids)
    ids.append(lead)
    for invalid in ([], lower, [lower, lower], [lead, "missing"], [None]):
        try:
            slot.begin(voice_ids=invalid)
        except ValueError:
            pass
        else:
            raise AssertionError("invalid voice selection accepted")
    for invalid in ({}, {"missing": muted}, {lead: b""}, {middle: bytearray(muted)}):
        try:
            slot.replace_voices(invalid)
        except ValueError:
            pass
        else:
            raise AssertionError("invalid voice edit accepted")
    assert slot.snapshot()["revision"] == 1
    slot.replace_voices({lead: muted})
    with ThreadPoolExecutor(max_workers=1) as pool:
        for overlap in (False, True):
            started, resume = Event(), Event()

            def held(*args, **kwargs):
                result = receive_placed(*args, **kwargs)
                started.set()
                assert resume.wait(10)
                return result

            if overlap:
                slot.replace(**target)
                pending = slot.begin(**opts, voice_ids=[middle, lower])
            with patch("receive_windows.receive_placed", held):
                future = pool.submit(pending, *incoming)
                try:
                    assert started.wait(10)
                    slot.replace_voices({middle: muted})
                    if overlap:
                        slot.replace_voices({middle: base[middle]})
                    before = slot.snapshot()
                finally:
                    resume.set()
                assert future.result(timeout=10) is (not overlap)
                if overlap:
                    assert slot.snapshot() == before and before["stems"] == base
                else:
                    assert slot.snapshot()["stems"] == single and slot.snapshot()["revision"] == 4
    print("PASS selected voices", target["rate_hz"], "disjoint edits retained, overlap undo refused")


def check_direct(new):
    lower, middle = "voice.lower", "voice.middle"
    complete = receive(*new["split"])
    for label, ids in [("solo", [lower]), ("pair", [lower, middle])]:
        host, digest, directory = new[label]
        meta = json.loads(Path(host).read_bytes())
        order = [v["voiceId"] for v in meta["report"]["voices"]]
        direct = receive_selected(host, digest, directory, voice_ids=ids)
        assert direct == receive_selected(*new["split"], voice_ids=ids)
        for window, span, full in zip(direct, meta["ranges"], complete, strict=True):
            stems = {k: v for k, v in full.items() if k in ids}
            assert window == dict(**span, format="f32le", stems=stems)
            assert list(window["stems"]) == list(stems)
        for invalid in (None, [], [lower, lower], ["unknown"], [middle]):
            try:
                receive_selected(host, digest, directory, voice_ids=invalid)
            except ValueError:
                pass
            else:
                raise AssertionError("invalid direct selection accepted")
        # Reproduce a partial handoff in a private directory. Leave the
        # producer's output intact, damage only the final selected part.
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            for file in Path(directory).iterdir():
                (root / file.name).write_bytes(file.read_bytes())
            last = root / f"{len(direct)-1}-{max(order.index(k) for k in ids)}.f32le"
            pcm = last.read_bytes()
            last.unlink()
            for payload, error in [(None, FileNotFoundError), (pcm[:-1], ValueError),
                                   (pcm+b"x", ValueError), (pcm[:-1]+bytes([pcm[-1]^1]), ValueError)]:
                if payload is not None:
                    last.write_bytes(payload)
                try:
                    receive_selected(host, digest, root, voice_ids=ids)
                except error:
                    pass
                else:
                    raise AssertionError("accepted damaged last part")
            last.write_bytes(pcm)
            # A full receipt can be consumed with only the requested files.
            (root / "receipt.json").write_bytes((Path(new["split"][2]) / "receipt.json").read_bytes())
            assert receive_selected(*new["split"][:2], root, voice_ids=ids) == direct
    print("PASS direct read", direct[0]["rateHz"], "full/solo/pair, eight damaged deliveries refused")


def check_loops(tracks):
    rate, start, total = tracks["rateHz"], tracks["startFrame"], tracks["frameCount"]
    source = tracks["stems"]
    reader = TrackBlocks(tracks)
    outputs = {key: bytearray([165]) * (4 * 257) for key in reversed(source)}
    gap = (19 if total == 571 else 0) + 257
    for left, right, cursor in [(gap-3, gap+4, gap-10), (31, 32, 32), (-3, 23, -1),
                                (total-42, total+3, total), (0, total, total-257),
                                (gap, gap+1, gap), (10, 17, 15)]:
        # Independent per-frame oracle across changing block sizes.
        for count in (257, 1, 63, 128, 17):
            positions = []
            initial = cursor
            for _ in range(count):
                if cursor == right:
                    cursor = left
                positions.append(cursor)
                cursor += 1
            if cursor == right:
                cursor = left
            before = {k: bytes(v) for k, v in outputs.items()}
            after = reader.read_loop_into(outputs, rate_hz=rate, start_frame=start+initial,
                                          frame_count=count, loop_start=start+left, loop_end=start+right)
            assert after == start + cursor
            for key, buf in outputs.items():
                data = source[key]
                expected = b"".join(data[4*j:4*j+4] if 0 <= j < total else bytes(4)
                                    for j in positions)
                assert buf == expected + before[key][4*count:]
    before = {k: bytes(v) for k, v in outputs.items()}
    for a, b, pos in [(0, 0, 0), (2, 1, 0), (-1, 3, 0), (0, 3, 4),
                      (0, True, 0), (0, 2147483647*rate+1, 0)]:
        try:
            reader.read_loop_into(outputs, rate_hz=rate, start_frame=pos,
                                  frame_count=257, loop_start=a, loop_end=b)
        except ValueError:
            assert outputs == before
        else:
            raise AssertionError("invalid loop accepted")


def check_blocks(tracks):
    rate, start, total = tracks["rateHz"], tracks["startFrame"], tracks["frameCount"]
    source = tracks["stems"]
    reader = TrackBlocks({**tracks, "stems": source.copy()})
    outputs = {key: bytearray([165]) * (4 * 257) for key in reversed(source)}
    rebuilt = {key: bytearray() for key in source}
    with patch("receive_windows.read", side_effect=AssertionError("unexpected file I/O")):
        for offset in range(0, total, 257):
            count = min(257, total-offset)
            assert reader.read_into(outputs, rate_hz=rate, start_frame=start+offset,
                                    frame_count=count) == count
            for key, buf in outputs.items():
                rebuilt[key].extend(buf[:4*count])
        assert rebuilt == source
        for offset, count in [(total+3, 128), (-34, 128), (total-7, 64), (254, 31),
                              (-200, 64), (0, 257), (total, 1), (254, 31)]:
            previous = {k: bytes(v) for k, v in outputs.items()}
            overlap = reader.read_into(outputs, rate_hz=rate, start_frame=start+offset,
                                       frame_count=count)
            indices = range(offset, offset+count)
            assert overlap == sum(0 <= j < total for j in indices)
            for key, buf in outputs.items():
                expected = b"".join(source[key][4*j:4*j+4] if 0 <= j < total else bytes(4)
                                    for j in indices)
                assert buf == expected + previous[key][4*count:]
    before = {k: bytes(v) for k, v in outputs.items()}
    keys = list(outputs)
    invalid = [({}, rate), ({**outputs, keys[-1]: bytearray(3)}, rate), (outputs, rate+1)]
    if len(keys) > 1:
        invalid.append(({**outputs, keys[-1]: outputs[keys[0]]}, rate))
    for bad, hz in invalid:
        try:
            reader.read_into(bad, rate_hz=hz, start_frame=start, frame_count=64)
        except ValueError:
            assert outputs == before
        else:
            raise AssertionError("invalid block accepted")


def check_tracks(case, new, revised):
    rate = case["rateHz"]
    first = case["spans"][0]["startFrame"]
    origin = first - case["first"]
    pair = ["voice.lower", "voice.middle"]
    for label, ids in [("solo", pair[:1]), ("pair", pair), ("split", list(reversed(revised)))]:
        for head, tail in [(0, 0), (19, 37)]:
            count = head + 515 + tail
            tracks = receive_tracks(*new[label], voice_ids=ids, rate_hz=rate,
                                    start_frame=first-head, frame_count=count)
            check_blocks(tracks)
            check_loops(tracks)
            assert list(tracks["stems"]) == ids
            expected = {}
            for key in ids:
                src = revised[key][4*origin:4*(origin+515)]
                expected[key] = bytes(4*head) + src[:4*257] + bytes(4) + src[4*258:] + bytes(4*tail)
                assert type(tracks["stems"][key]) is bytes
            assert tracks == dict(rateHz=rate, startFrame=first-head, frameCount=count,
                                  format="f32le", stems=expected)
    opts = dict(rate_hz=rate, start_frame=first, frame_count=515, voice_ids=pair)
    for invalid in [dict(start_frame=first+1), dict(frame_count=514), dict(frame_count=True),
                    dict(frame_count=60*rate+1), dict(start_frame=-1), dict(start_frame=2147483647*rate),
                    dict(rate_hz=44100 if rate == 48000 else 48000), dict(voice_ids=pair[:1])]:
        try:
            receive_tracks(*new["pair"], **{**opts, **invalid})
        except ValueError:
            pass
        else:
            raise AssertionError("invalid new track accepted")
    print("PASS loops", rate, "210 blocks, 1-frame cycles, gaps, lead-in, 36 refusals")
    print("PASS block reads", rate, "257, short tail, seeks, zero fill, invalid buffers")
    print("PASS new tracks", rate, "1/2/3 voices, exact 515 and padded 571, eight refusals")


def check_request_bounds(target, new):
    spans = new["splitRanges"]
    first = spans[0]["startFrame"]
    ids = ["voice.lower", "voice.middle"]
    delivery = new["pair"]
    pins = dict(publication_id=new["splitId"], requested_ranges=spans)
    bounds = dict(rate_hz=target["rate_hz"], start_frame=first-19, frame_count=571)
    for read_result, opts in [(receive_selected, {}), (receive_tracks, bounds),
                              (receive_placed, target)]:
        expected = read_result(*delivery, voice_ids=ids, **opts)
        assert read_result(*delivery, voice_ids=ids, **opts, **pins) == expected
        wrong = [
            dict(publication_id=new["againId"]),
            dict(requested_ranges=[dict(s, startFrame=s["startFrame"]+1) for s in spans]),
            dict(requested_ranges=[*spans[:-1], dict(spans[-1], frameCount=256)]),
            dict(requested_ranges=[dict(spans[0], frameCount=257), spans[-1]]),
            dict(requested_ranges=spans[::-1]),
            dict(requested_ranges=spans[:-1]),
            dict(requested_ranges=[dict(s, rateHz=44100 if bounds["rate_hz"] == 48000 else 48000)
                                   for s in spans]),
            dict(requested_ranges=[dict(spans[0], frameCount=17.0), *spans[1:]]),
        ]
        with patch("receive_windows._receive", side_effect=AssertionError("read unexpected delivery")):
            for override in wrong:
                try:
                    read_result(*delivery, voice_ids=ids, **opts, **{**pins, **override})
                except ValueError:
                    pass
                else:
                    raise AssertionError("accepted mismatched job or host ranges")
    slot = PlacementTarget(**target)
    mutable = [s.copy() for s in spans]
    accept = slot.begin(voice_ids=ids, publication_id=new["splitId"], requested_ranges=mutable)
    mutable[0]["startFrame"] += 1
    mutable.pop()
    assert accept(*delivery) and slot.snapshot()["stems"] == expected
    print("PASS request bounds", bounds["rate_hz"], "24 refusals, frozen selection, padded track")


def check_placement_id(target, new):
    from receive_windows import read as read_file

    slot = PlacementTarget(**target)
    before = slot.snapshot()
    first, second = new["splitId"], new["againId"]
    assert first != second and receive(*new["split"]) == receive(*new["again"])
    opts = dict(join_adjacent=True, fade_frames=32)
    for label, repeat, ids in [("split", "again", None), ("solo", "soloAgain", ["voice.lower"]),
                               ("pair", "pairAgain", ["voice.lower", "voice.middle"])]:
        for wanted, wrong in [(first, repeat), (second, label)]:
            apply = slot.begin(**opts, voice_ids=ids, publication_id=wanted)
            with patch("receive_windows._receive", side_effect=AssertionError("read wrong job")):
                try:
                    apply(*new[wrong])
                except ValueError as exc:
                    assert "wrong placement publication" in str(exc)
                else:
                    raise AssertionError("accepted swapped placement")
            assert not apply(*new[label]) and slot.snapshot() == before
        expected = receive_placed(*new[label], **target, **opts, voice_ids=ids, publication_id=first)
        assert receive_placed(*new[repeat], **target, **opts, voice_ids=ids,
                              publication_id=second) == expected

    started, resume = Event(), Event()
    def held(path, *args):
        data = read_file(path, *args)
        if Path(path).suffix == ".f32le" and not started.is_set():
            started.set()
            assert resume.wait(10)
        return data

    with ThreadPoolExecutor(max_workers=1) as pool:
        with patch("receive_windows.read", held):
            apply = slot.begin(**opts, voice_ids=["voice.lower"], publication_id=first)
            future = pool.submit(apply, *new["solo"])
            try:
                assert started.wait(10)
                slot.cancel()
                assert slot.snapshot() == before
            finally:
                resume.set()
            assert future.result(timeout=10) is False and slot.snapshot() == before
    accept = slot.begin(**opts, voice_ids=["voice.lower"], publication_id=second)
    try:
        slot.begin(publication_id="bad")
    except ValueError as exc:
        assert "invalid placement publication" in str(exc)
    else:
        raise AssertionError("invalid reservation replaced active request")
    assert accept(*new["soloAgain"])
    assert slot.snapshot()["stems"] == receive_placed(*new["solo"], **target, **opts,
                                                     voice_ids=["voice.lower"])
    print("PASS pinned placement", target["rate_hz"], "six swaps, cancelled during PCM, valid retry")


def check_delivery(target, new):
    lower, middle = "voice.lower", "voice.middle"
    opts = dict(fade_frames=32, join_adjacent=True)
    sizes = []
    for label, ids in [("split", None), ("solo", [lower]), ("pair", [lower, middle])]:
        host_file, digest, directory = new[label]
        meta = json.loads(Path(host_file).read_bytes())
        order = [v["voiceId"] for v in meta["report"]["voices"]]
        files = {f"{i}-{j}.f32le" for i in range(len(meta["ranges"]))
                 for j, key in enumerate(order) if ids is None or key in ids}
        root = Path(directory)
        assert {f.name for f in root.iterdir()} == files | {"receipt.json"}
        sizes.append(sum((root / name).stat().st_size for name in files))
        if ids is None:
            continue
        expected = receive_placed(*new["split"], **target, **opts, voice_ids=ids)
        slot = PlacementTarget(**target)
        assert slot.begin(**opts, voice_ids=ids)(host_file, digest, directory)
        assert slot.snapshot()["stems"] == expected
        before = slot.snapshot()
        for wrong in (None, [middle], [lower] if label == "pair" else [middle, lower]):
            try:
                slot.begin(voice_ids=wrong)(host_file, digest, directory)
            except ValueError as exc:
                assert "delivery" in str(exc) and slot.snapshot() == before
            else:
                raise AssertionError("accepted mismatched transfer")
        try:
            slot.begin(voice_ids=ids)(host_file, digest, new["split"][2])
        except ValueError as exc:
            assert "receipt digest mismatch" in str(exc) and slot.snapshot() == before
        else:
            raise AssertionError("accepted full folder for selective receipt")
    assert sizes == [6168, 2056, 4112]
    print("PASS selective PCM", target["rate_hz"], "full/solo/pair bytes", sizes)


def check_grouped_loop(tracks, new, left, right, pins):
    rate = tracks["rateHz"]
    lower, middle = "voice.lower", "voice.middle"
    start = tracks["startFrame"]
    a, b = 4*(left-start), 4*(right-start)
    base = tracks["stems"]
    middle_edit = dict(pins, voice_ids=[middle], publication_id=new["againId"],
                       requested_ranges=new["againRanges"], fade_frames=32, join_adjacent=True)
    jobs = [pins, middle_edit]
    files = [new["solo"], new["middleAgain"]]
    expected = base
    for selected, delivery in zip(jobs, files, strict=True):
        expected = receive_placed(*delivery, rate_hz=rate, start_frame=start, stems=expected,
                                  voice_ids=selected["voice_ids"], join_adjacent=True,
                                  fade_frames=selected.get("fade_frames", 0))
    assert all(expected[k][a:b] != base[k][a:b] for k in (lower, middle))
    for first in (0, 1):
        player = LoopTakes(tracks, revision=1, loop_start=left, loop_end=right)
        buffers = {k: bytearray(b-a) for k in base}

        def unchanged():
            assert player.read_into(buffers, rate_hz=rate, start_frame=right, frame_count=571) == (left, 1)
            assert buffers == {k: v[a:b] for k, v in base.items()}

        accept = player.begin_edits(revision=2, base_revision=1, edits=jobs)
        assert accept[first](*files[first])
        assert not accept[first](*files[first])
        unchanged()
        player.cancel()
        assert not accept[1-first](*files[1-first])
        unchanged()
        accept = player.begin_edits(revision=3, base_revision=1, edits=jobs)
        assert accept[first](*files[first])
        try:
            accept[1-first](*files[first])
        except ValueError as exc:
            assert "wrong loop publication" in str(exc)
        else:
            raise AssertionError("accepted swapped part")
        unchanged()
        accept = player.begin_edits(revision=4, base_revision=1, edits=jobs)
        assert accept[first](*files[first])
        for conflict in (dict(middle_edit, voice_ids=[lower]),
                         dict(middle_edit, publication_id=pins["publication_id"])):
            try:
                player.begin_edits(revision=5, base_revision=1, edits=[pins, conflict])
            except ValueError:
                pass
            else:
                raise AssertionError("accepted conflicting edit")
        unchanged()
        assert accept[1-first](*files[1-first])
        assert player.read_into(buffers, rate_hz=rate, start_frame=right-7, frame_count=571) == (right-7, 4)
        assert buffers == {k: base[k][b-28:b]+v[a:b-28] for k, v in expected.items()}
        assert player.read_into(buffers, rate_hz=rate, start_frame=right, frame_count=571) == (left, 4)
        assert buffers == {k: v[a:b] for k, v in expected.items()}
    print("PASS grouped loop", rate, "both orders, late part, cancellation, failure, conflicts")


def check_switches(player, args, result, limit, spans):
    total = args["frame_count"]
    # First fade straddles the wrap at 7, second straddles the next wrap at 578.
    plan = [(2, 17), (540, 81), (621, 2)] if args["looped"] else [(5, 31), (130, 19)]
    if total == 2:
        plan = [(0, 2)]
    request = [list(item) for item in plan]
    read = player.prepare_review_blocks(**args, peak_limit=limit, switches=request)
    request[0][0] = total
    whole = read(offset=0, count=total)
    for key, view in whole["preview"].items():
        assert view.readonly
        a, b = (result[side][key] for side in ("active", "held"))
        for i in range(total):
            x, = struct.unpack_from("<f", a, i*4)
            y, = struct.unpack_from("<f", b, i*4)
            weight = 0.
            for j, (start, length) in enumerate(plan):
                fraction = min(1, max(0, (i-start)/(length-1)))
                weight += (-1 if j%2 else 1)*fraction
            value, = struct.unpack_from("<f", view, i*4)
            assert abs(value) <= result["peakLimit"]
            if weight in (0,1):
                assert view[i*4:i*4+4] == (b if weight else a)[i*4:i*4+4]
            else:
                assert math.isclose(value, x + weight*(y-x), abs_tol=1e-7*max(abs(x),abs(y)))
    for offset, count in reversed(spans):
        block = read(offset=offset, count=count)
        for side in ("active","held","preview"):
            for key, buf in whole[side].items():
                if side != "preview":
                    assert buf == result[side][key]
                assert block[side][key] == buf[offset*4:(offset+count)*4]
    for bad in ([], [(0,1)], [(0,2),(1,2)], [(total-1,2)], [(False,2)], [(0,)], [(0,2)]*257):
        try:
            player.prepare_review_blocks(**args, switches=bad)
        except ValueError:
            continue
        raise AssertionError("invalid switch accepted")
    print("PASS switches", args["rate_hz"], total, limit, len(plan))


def check_review_blocks(player, args, result, limit, left, right):
    read = player.prepare_review_blocks(**args, peak_limit=limit)
    total = args["frame_count"]
    frames = []
    cursor = args["start_frame"]
    for _ in range(total+1):
        if args["looped"] and cursor == right:
            cursor = left
        frames.append(cursor)
        cursor += 1
    assert frames[-1] == result["nextFrame"]
    offset = 0
    spans = []
    while offset < total:
        count = min((1, 6, 127, 256, 31, 512)[len(spans) % 6], total-offset)
        spans.append((offset, count))
        offset += count
    assert "preview" not in read(offset=0, count=1)
    check_switches(player, args, result, limit, spans)
    with patch.object(player, "review_matched", side_effect=AssertionError("gain recalculated")):
        for offset, count in spans + spans[::-1] + [(total//2, total-total//2)]:
            block = read(offset=offset, count=count)
            assert block["offset"] == offset and block["nextOffset"] == offset+count
            assert block["startFrame"] == frames[offset] and block["nextFrame"] == frames[offset+count]
            assert block["frameCount"] == count
            for key in ("activeGain","heldGain","activeRms","heldRms","revision","baseRevision","status"):
                assert block[key] == result[key]
            for side in ("active","held"):
                assert list(block[side]) == list(result[side])
                for key, view in block[side].items():
                    assert view.readonly and view == result[side][key][4*offset:4*(offset+count)]
                    view.release()
                block[side].clear()
    for offset, count in ((-1,1),(0,0),(total,1),(total-1,2),(True,1),(0,False)):
        try:
            read(offset=offset, count=count)
        except ValueError:
            continue
        raise AssertionError("invalid review span")
    return len(spans)


def check_matched(player, pair, left, right):
    args = dict(revision=pair["revision"], rate_hz=pair["rateHz"], start_frame=pair["startFrame"],
                frame_count=pair["frameCount"], looped=pair["looped"], voice_ids=list(pair["active"]))

    def samples(stems):
        return [x for buf in stems.values() for x, in struct.iter_unpack("<f", buf)]

    def rms(values):
        return math.sqrt(math.fsum(x*x for x in values)/len(values))

    for limit in (1.0, 0.0001):
        result = player.review_matched(**args, peak_limit=limit)
        spans = check_review_blocks(player, args, result, limit, left, right)
        print("PASS blocks", pair["rateHz"], pair["frameCount"], limit, spans)
        levels = []
        for side in ("active", "held"):
            gain = result[side+"Gain"]
            assert 0 < gain <= 1
            original = samples(pair[side])
            assert math.isclose(result[side+"Rms"], rms(original))
            assert list(result[side]) == args["voice_ids"]
            for key, buf in pair[side].items():
                expected = b"".join(struct.pack("<f", x*gain) for x, in struct.iter_unpack("<f", buf))
                assert result[side][key] == expected
            output = samples(result[side])
            assert max(map(abs, output)) <= result["peakLimit"] <= limit
            levels.append(rms(output))
        assert math.isclose(*levels, rel_tol=2e-7)
        assert result["status"] == ("matched" if levels[0] else "silent-both")
        if levels[0]:
            if limit == 1:
                assert max(result["activeGain"], result["heldGain"]) == 1
            print("PASS matched", pair["rateHz"], pair["frameCount"], limit, *levels)
    assert player.review_pair(**args) == pair


def check_levels(player, pair, left, right):
    check_matched(player, pair, left, right)
    count, start = pair["frameCount"], pair["startFrame"]
    report = player.review_levels(revision=pair["revision"], rate_hz=pair["rateHz"],
                                  start_frame=start, frame_count=count, looped=pair["looped"],
                                  voice_ids=list(pair["active"]))
    json.dumps(report, allow_nan=False)
    assert list(report["voices"]) == list(pair["active"])
    assert {k:v for k,v in report.items() if k != "voices"} == {
        k:v for k,v in pair.items() if k not in ("active", "held")}
    frames = []
    cursor = start
    for i in range(count):
        if pair["looped"] and cursor == right:
            cursor = left
        frames.append(dict(offset=i, frame=cursor))
        cursor += 1
    for key, row in report["voices"].items():
        original, candidate = [struct.unpack(f"<{count}f", pair[side][key]) for side in ("active","held")]
        delta = [abs(x-y) for x,y in zip(original, candidate)]
        positions = [frames[i] for i,d in enumerate(delta) if d]
        assert row["changedFrames"] == len(positions)
        assert row["firstChange"] == (positions[0] if positions else None)
        assert row["lastChange"] == (positions[-1] if positions else None)
        assert row["peakDifference"] == max(delta)
        assert row["peakPosition"] == (frames[delta.index(max(delta))] if positions else None)
        a, b = [math.fsum(x*x for x in buf)/count for buf in (original, candidate)]
        assert math.isclose(row["activeRms"]**2, a, rel_tol=1e-12)
        assert math.isclose(row["heldRms"]**2, b, rel_tol=1e-12)
        if a and b:
            assert math.isclose(row["rmsDeltaDb"], 10*math.log10(b/a), abs_tol=1e-10)
        else:
            assert row["rmsDeltaDb"] is None
    if count == 571:
        print("PASS review levels", pair["rateHz"], json.dumps(report["voices"]["voice.lower"]))


def check_review(tracks, jobs, left, right, base, edited, peak):
    rate = tracks["rateHz"]
    player = LoopTakes(tracks, revision=1, loop_start=left, loop_end=right)
    assert peak > 0
    def submit(revision, limit):
        done = player.begin_edits(revision=revision, base_revision=1, edits=[j[0] for j in jobs],
                                  joined_fade_frames=32, review_limit=limit)
        assert done[0](*jobs[0][1])
        assert not player.resolve_review(revision=revision, approve=True)
        assert done[1](*jobs[1][1])
        return player.seam_report(revision=revision, max_increase=limit)

    def wrap(revision, expected):
        buffers = {k: bytearray(571*4) for k in base}
        assert player.read_into(buffers, rate_hz=rate, start_frame=right, frame_count=571) == (left, revision)
        assert buffers == expected

    def compare(revision, **opts):
        return player.review_pair(revision=revision, rate_hz=rate, **opts)

    def race_decision(revision, decision):
        started, resume = Event(), Event()
        read = TrackBlocks.read_into
        def held_read(*args, **kwargs):
            result = read(*args, **kwargs)
            started.set()
            assert resume.wait(10)
            return result
        with ThreadPoolExecutor(max_workers=1) as pool, patch.object(TrackBlocks, "read_into", held_read):
            future = pool.submit(compare, revision, start_frame=left, frame_count=571)
            try:
                assert started.wait(10)
                decision()
            finally:
                resume.set()
            assert future.result(timeout=10) is None

    report = submit(2, 0)
    assert compare(1, start_frame=left, frame_count=1) is None
    with patch("receive_windows.read", side_effect=AssertionError("unexpected review I/O")):
        pair = compare(2, start_frame=left, frame_count=571)
        assert pair == dict(baseRevision=1, revision=2, rateHz=rate, startFrame=left,
                            frameCount=571, nextFrame=right, looped=False, format="f32le",
                            active=base, held=edited)
        assert pair["active"] != pair["held"]
        check_levels(player, pair, left, right)
        solo = player.review_matched(revision=2, rate_hz=rate, start_frame=left,
                                     frame_count=571, voice_ids=["voice.middle"])
        assert solo["status"] == "silent-active" and solo["held"]["voice.middle"] == edited["voice.middle"]
        pair["held"].clear()
        ids = ["voice.middle", "voice.lower"]
        repeated = compare(2, start_frame=right-7, frame_count=1152, looped=True, voice_ids=ids)
        assert repeated["nextFrame"] == left+3
        check_levels(player, repeated, left, right)
        for name, original in [("active", base), ("held", edited)]:
            assert list(repeated[name]) == ids
            for key in ids:
                buf = original[key]
                assert repeated[name][key] == buf[-28:] + buf*2 + buf[:12]
                assert type(repeated[name][key]) is bytes
        outside = compare(2, start_frame=tracks["startFrame"]-2, frame_count=2)
        check_levels(player, outside, left, right)
        assert all(buf == bytes(8) for name in ("active","held") for buf in outside[name].values())
    for opts in [dict(frame_count=0), dict(voice_ids=["missing"]), dict(looped=1),
                 dict(start_frame=right+1, looped=True), dict(rate_hz=rate+1)]:
        try:
            player.review_pair(revision=2, **{**dict(start_frame=left, frame_count=1, rate_hz=rate), **opts})
        except ValueError:
            pass
        else:
            raise AssertionError("invalid review request accepted")
    assert report["status"] == "held" and any(r["warning"] for r in report["seams"])
    for bad in (-1, True, float("nan"), float("inf")):
        try:
            submit(3, bad)
        except ValueError as exc:
            assert "threshold" in str(exc)
        else:
            raise AssertionError("invalid threshold accepted")
    other = player.seam_report(revision=2, max_increase=peak)
    assert other["status"] == "held" and other["reviewLimit"] == 0
    assert all(not row["warning"] for row in other["seams"])
    wrap(1, base)
    wrap(1, base)
    prepared = player.prepare_review_blocks(revision=2, rate_hz=rate, start_frame=left, frame_count=571)
    assert player.resolve_review(revision=2, approve=False)
    assert prepared(offset=0, count=1) is None
    assert player.prepare_review_blocks(revision=2, rate_hz=rate, start_frame=left, frame_count=571) is None
    assert not player.resolve_review(revision=2, approve=True)
    assert player.seam_report(revision=2, max_increase=0) is None
    assert player.review_levels(revision=2, rate_hz=rate, start_frame=left, frame_count=571) is None
    wrap(1, base)
    assert submit(3, 0)["status"] == "held"
    assert submit(4, 0)["status"] == "held"
    assert not player.resolve_review(revision=3, approve=True)
    wrap(1, base)
    race_decision(4, lambda: player.resolve_review(revision=4, approve=True))
    assert compare(4, start_frame=left, frame_count=1) is None
    assert not player.resolve_review(revision=4, approve=False)
    assert player.seam_report(revision=4, max_increase=0)["status"] == "pending"
    wrap(4, edited)
    assert player.seam_report(revision=4, max_increase=0)["status"] == "active"
    player = LoopTakes(tracks, revision=1, loop_start=left, loop_end=right)
    assert submit(2, 0)["status"] == "held"
    race_decision(2, player.cancel)
    wrap(1, base)
    assert submit(3, peak)["status"] == "pending"
    wrap(3, edited)
    print("PASS review pair", rate, "571 straight, 1152 looped, zero fill, approval and cancel races")
    print("PASS seam review", rate, "hold, reject, stale, approve, equality")


def check_joined_jobs(tracks, new, left, right, pins, revised):
    rate, start = tracks["rateHz"], tracks["startFrame"]
    a, b = 4*(left-start), 4*(right-start)
    base = {k: v[a:b] for k, v in tracks["stems"].items()}
    lower, middle = "voice.lower", "voice.middle"
    pair = dict(pins, voice_ids=[middle, lower])
    bridge = dict(pins, publication_id=new["bridgeId"], requested_ranges=new["bridgeRanges"])
    # Only lower receives the single-frame bridge and the final 37 frames.
    # Middle must keep its gap and two independent pairs of fades.
    for fade in (32, 128):
        for first in (0, 1):
            jobs = [(bridge, new["bridge"]), (pair, new["pair"])]
            if first:
                jobs.reverse()
            player = LoopTakes(tracks, revision=1, loop_start=left, loop_end=right)
            done = player.begin_edits(revision=2, base_revision=1, edits=[j[0] for j in jobs],
                                      joined_fade_frames=fade)
            assert done[1](*jobs[1][1])
            assert player.seam_report(revision=2, max_increase=0) is None
            for length, edits in [(129, [pair, bridge]), (True, [pair, bridge]),
                                  (32, [dict(pair, fade_frames=1), bridge])]:
                try:
                    player.begin_edits(revision=3, base_revision=1, edits=edits,
                                       joined_fade_frames=length)
                except ValueError:
                    pass
                else:
                    raise AssertionError("invalid grouped fade accepted")
            assert done[0](*jobs[0][1])
            report = player.seam_report(revision=2, max_increase=0)
            assert report["status"] == "pending" and report["rateHz"] == rate
            assert player.seam_report(revision=1, max_increase=0)["seams"] == []
            out = {k: bytearray(b-a) for k in base}
            assert player.read_into(out, rate_hz=rate, start_frame=right, frame_count=571) == (left, 2)
            active = player.seam_report(revision=2, max_increase=0)
            assert active == {**report, "status": "active"}
            assert player.seam_report(revision=1, max_increase=0) is None
            for row, pos, order in zip(active["seams"], [276, 277, 534],
                                       [(pair, bridge), (bridge, pair), (pair, bridge)], strict=True):
                assert row["voiceId"] == lower and row["frame"] == left+pos
                assert row["leftPublicationId"] == order[0]["publication_id"]
                assert row["rightPublicationId"] == order[1]["publication_id"]
                def step(buf):
                    x, y = struct.unpack("<ff", buf[4*pos-4:4*pos+4])
                    return abs(x-y)
                delta = step(out[lower])-step(base[lower])
                assert row["baseStep"] == step(base[lower]) and row["editedStep"] == step(out[lower])
                assert row["increase"] == delta
                assert row["warning"] == ("step-increase" if delta > 0 else None)
            peak = max(0, *(r["increase"] for r in active["seams"]))
            assert all(r["warning"] is None for r in player.seam_report(
                revision=2, max_increase=peak)["seams"])
            if fade == 32 and not first:
                check_review(tracks, jobs, left, right, base, out, peak)
            if not first:
                print("PASS seam report", rate, fade, "maximum increase", peak)
            for key, pcm in out.items():
                ranges = {lower: [(19,571)], middle: [(19,276),(277,534)]}.get(key, [])
                for i in range(571):
                    pos = 4*i
                    d = next((min(i-x, y-1-i) for x,y in ranges if x <= i < y), 0)
                    if d == 0:
                        assert pcm[pos:pos+4] == base[key][pos:pos+4]
                    elif d >= fade:
                        assert pcm[pos:pos+4] == revised[key][a+pos:a+pos+4]
                    else:
                        old, = struct.unpack_from("<f", base[key], pos)
                        fresh, = struct.unpack_from("<f", revised[key], a+pos)
                        actual, = struct.unpack_from("<f", pcm, pos)
                        w = math.sin(math.pi*d/(2*fade))**2
                        assert math.isclose(actual, old*(1-w)+fresh*w, rel_tol=1e-7, abs_tol=1e-12)
    print("PASS cross-job fades", rate, "32/128, two orders, one voice bridged, one gap")


def check_same_voice(tracks, new, left, right, pins, revised):
    from receive_windows import _apply_patches as merge

    rate = tracks["rateHz"]
    a, b = 4*(left-tracks["startFrame"]), 4*(right-tracks["startFrame"])
    base = {k: v[a:b] for k, v in tracks["stems"].items()}
    lower = "voice.lower"
    expected = {**base, lower: base[lower][:76] + revised[lower][a+76:b]}
    assert expected[lower][276*4:277*4] != base[lower][276*4:277*4]
    bridge = dict(pins, publication_id=new["bridgeId"], requested_ranges=new["bridgeRanges"])
    files = [new["solo"], new["bridge"]]
    for first in (0, 1):
        player = LoopTakes(tracks, revision=1, loop_start=left, loop_end=right)
        def wrap(rev, reference):
            buffers = {k: bytearray(b-a) for k in base}
            assert player.read_into(buffers, rate_hz=rate, start_frame=right, frame_count=571) == (left, rev)
            assert buffers == reference

        done = player.begin_edits(revision=2, base_revision=1, edits=[pins, bridge])
        assert done[first](*files[first])
        wrap(1, base)
        bad = [dict(s) for s in bridge["requested_ranges"]]
        bad[1]["startFrame"] -= 1
        try:
            player.begin_edits(revision=3, base_revision=1, edits=[pins, dict(bridge, requested_ranges=bad)])
        except ValueError as exc:
            assert "overlapping loop edits" in str(exc)
        else:
            raise AssertionError("one-frame overlap accepted")
        assert done[1-first](*files[1-first])
        wrap(2, expected)

    player = LoopTakes(tracks, revision=1, loop_start=left, loop_end=right)
    done = player.begin_edits(revision=2, base_revision=1, edits=[pins, bridge])
    assert done[0](*files[0])
    started, resume = Event(), Event()

    def held(*args):
        result = merge(*args)
        started.set()
        assert resume.wait(10)
        return result

    with ThreadPoolExecutor(max_workers=1) as pool, patch("receive_windows._apply_patches", held):
        pending = pool.submit(done[1], *files[1])
        try:
            assert started.wait(10)
            wrap(1, base)
            player.cancel()
        finally:
            resume.set()
        assert pending.result(timeout=10) is False
    wrap(1, base)
    print("PASS same voice", rate, "two orders, adjacent, one-frame hole/overlap, cancel during merge")


def check_sparse_loop(target, new, revised):
    rate, start = target["rate_hz"], target["start_frame"]
    spans = new["splitRanges"]
    left = spans[0]["startFrame"] - 19
    right = left + 571
    a, b = 4*(left-start), 4*(right-start)
    lower, middle = "voice.lower", "voice.middle"
    size = len(target["stems"][lower])
    base = {k: v if k == lower else bytes(size) for k, v in target["stems"].items()}
    tracks = dict(rateHz=rate, startFrame=start, frameCount=size//4, format="f32le", stems=base)
    player = LoopTakes(tracks, revision=1, loop_start=left, loop_end=right)
    pins = dict(state_sha256=new["statePin"], stored_project_sha256=new["archivePin"],
                requested_ranges=spans, publication_id=new["splitId"], voice_ids=[lower])
    def read(pos, count, rev):
        buffers = {k: bytearray(4*count) for k in reversed(base)}
        assert player.read_into(buffers, rate_hz=rate, start_frame=pos, frame_count=count) == (
            left+(pos-left+count)%571, rev)
        return buffers

    check_joined_jobs(tracks, new, left, right, pins, revised)
    check_same_voice(tracks, new, left, right, pins, revised)
    check_grouped_loop(tracks, new, left, right, pins)
    reject = player.begin_edit(revision=2, base_revision=1, **pins)
    try:
        reject(*new["soloAgain"])
    except ValueError as exc:
        assert "wrong loop publication" in str(exc)
    else:
        raise AssertionError("wrong sparse job accepted")
    assert read(left, 571, 1) == {k: v[a:b] for k, v in base.items()}
    apply = player.begin_edit(revision=3, base_revision=1, **pins)
    assert apply(*new["solo"]) and not apply(*new["solo"])
    expected = {k: bytearray(v[a:b]) for k, v in base.items()}
    for span in spans:
        offset = 4*(span["startFrame"]-left)
        end = offset+4*span["frameCount"]
        expected[lower][offset:end] = revised[lower][a+offset:a+end]
    assert expected[lower] != base[lower][a:b]
    assert read(right-7, 7+571*2, 3) == {
        k: base[k][b-28:b]+pcm*2 for k, pcm in expected.items()}
    pair = dict(pins, publication_id=new["againId"], voice_ids=[middle, lower],
                fade_frames=32, join_adjacent=True)
    finish = player.begin_edit(revision=4, base_revision=3, **pair)
    try:
        player.begin_edit(revision=5, base_revision=1, **pins)
    except ValueError as exc:
        assert "stale loop edit base" in str(exc)
    else:
        raise AssertionError("stale edit displaced a valid reservation")
    assert finish(*new["pairAgain"])
    assert read(left, 571, 4) == expected
    prior = {k: v[:a]+expected[k]+v[b:] for k, v in base.items()}
    updated = receive_placed(*new["pairAgain"], **{**target, "stems": prior},
                             voice_ids=[middle, lower], fade_frames=32, join_adjacent=True)
    assert updated[middle][a:b] != expected[middle]
    assert read(left, 571, 4) == {k: v[a:b] for k, v in updated.items()}
    print("PASS sparse loop", rate, "solo/pair, stale base, gap, two wraps, joined fades")


def check_loop_delivery(case, tracks, new, left, right):
    old, fresh = case["takes"]
    pins = dict(state_sha256=fresh["statePin"], stored_project_sha256=fresh["archivePin"])
    player = LoopTakes(tracks, revision=1, loop_start=left, loop_end=right)
    rate = tracks["rateHz"]
    offset = 4*(left-tracks["startFrame"])

    def wrap(expected, revision):
        outputs = {key: bytearray(148) for key in tracks["stems"]}
        assert player.read_into(outputs, rate_hz=rate, start_frame=right,
                                frame_count=37) == (left, revision)
        assert all(buf == expected["stems"][key][offset:offset+148] for key, buf in outputs.items())

    for rev, (overrides, args, reason) in enumerate([
        ({}, old["whole"], "wrong loop state"),
        (dict(stored_project_sha256=old["archivePin"]), fresh["whole"], "wrong loop archive"),
        (dict(stored_project_sha256=None), fresh["whole"], "wrong loop archive"),
        ({}, fresh["partial"], "expected full loop take"),
        ({}, fresh["whole"][:2]+old["whole"][2:], "native receipt digest mismatch"),
        ({}, [fresh["whole"][0], old["whole"][1], fresh["whole"][2]], "digest mismatch"),
    ], 2):
        finish = player.begin_delivery(revision=rev, **{**pins, **overrides})
        try:
            finish(*args)
        except ValueError as exc:
            assert reason in str(exc), exc
        else:
            raise AssertionError("accepted wrong loop delivery")
        assert not finish(*fresh["whole"])
        wrap(tracks, 1)

    started, resume = Event(), Event()
    def held(*args, **kwargs):
        started.set()
        assert resume.wait(10)
        return receive_read(*args, **kwargs)

    from receive_windows import _receive as receive_read
    with ThreadPoolExecutor(max_workers=1) as pool:
        with patch("receive_windows._receive", held):
            finish = player.begin_delivery(revision=8, **pins)
            future = pool.submit(finish, *fresh["whole"])
            try:
                assert started.wait(10)
                assert not finish(*fresh["whole"])
                wrap(tracks, 1)
                latest = player.begin_delivery(revision=9, **pins)
            finally:
                resume.set()
            assert future.result(timeout=10) is False
    assert latest(*fresh["whole"]) and not latest(*old["whole"])
    wrap(new, 9)
    assert fresh["wholeId"] != fresh["repeatId"]
    assert receive(*fresh["whole"]) == receive(*fresh["repeat"])
    for rev, (wanted, wrong) in enumerate([("repeat", "whole"), ("whole", "repeat")], 10):
        accept = player.begin_delivery(revision=rev, publication_id=fresh[wanted+"Id"], **pins)
        try:
            accept(*fresh[wrong])
        except ValueError as exc:
            assert "wrong loop publication" in str(exc)
        else:
            raise AssertionError("accepted another run of identical input")
        assert not accept(*fresh[wanted])
        wrap(new, 9)
    accept = player.begin_delivery(revision=12, publication_id=fresh["repeatId"], **pins)
    try:
        player.begin_delivery(revision=13, publication_id="", **pins)
    except ValueError as exc:
        assert "invalid loop publication" in str(exc)
    else:
        raise AssertionError("empty publication ID accepted")
    assert accept(*fresh["repeat"])
    wrap(new, 12)
    print("PASS reserved publication", rate, "identical PCM, both swaps rejected, correct run accepted")
    print("PASS pinned loop", rate, "six refusals, supersession during I/O, valid switch")


def check_loop_dispatch(case, tracks, new, left, right):
    player = LoopTakes(tracks, revision=1, loop_start=left, loop_end=right)
    opts = dict(rate_hz=tracks["rateHz"], start_frame=tracks["startFrame"],
                frame_count=tracks["frameCount"], voice_ids=list(tracks["stems"]))
    offset = 4*(left-opts["start_frame"])

    def wrap(expected, revision):
        outputs = {key: bytearray(148) for key in tracks["stems"]}
        assert player.read_into(outputs, rate_hz=opts["rate_hz"], start_frame=right,
                                frame_count=37) == (left, revision)
        assert all(buf == expected["stems"][key][offset:offset+148] for key, buf in outputs.items())

    assert player.queue(new, revision=2)
    prior = player.begin(revision=3)
    wrap(tracks, 1)  # Revision 2 was ready but is no longer wanted.
    started, resume = Event(), Event()

    def worker():
        prepared = receive_tracks(*case["takes"][0]["whole"], **opts)
        started.set()
        assert resume.wait(10)
        return prior(prepared)

    with ThreadPoolExecutor(max_workers=1) as pool:
        future = pool.submit(worker)
        try:
            assert started.wait(10)
            latest = player.begin(revision=4)
            for invalid in (3, 4, True, 2**53):
                try:
                    player.begin(revision=invalid)
                except ValueError:
                    pass
                else:
                    raise AssertionError("invalid reservation accepted")
            wrap(tracks, 1)
            prepared = receive_tracks(*case["takes"][1]["whole"], **opts)
            assert latest(prepared) and not latest(tracks)
        finally:
            resume.set()
        assert future.result(timeout=10) is False
    wrap(new, 4)
    cancelled = player.begin(revision=5)
    player.cancel()
    assert not cancelled(tracks) and not player.queue(tracks, revision=5)
    bad = player.begin(revision=6)
    try:
        bad({**tracks, "startFrame": tracks["startFrame"]+1})
    except ValueError:
        assert not bad(tracks)
    else:
        raise AssertionError("incompatible completion accepted")
    wrap(new, 4)
    older = player.begin(revision=7)
    current = player.begin(revision=8)
    assert not older(tracks)
    wrap(new, 4)
    assert current(tracks)
    player.cancel()
    wrap(new, 4)
    replaced = player.begin(revision=9)
    assert player.queue(tracks, revision=10) and not replaced(new)
    wrap(tracks, 10)
    print("PASS loop dispatch", opts["rate_hz"], "reverse completion, waiting, cancellation, invalid take")


def check_loop_takes(case, base, revised):
    rate, start = case["rateHz"], case["first"]
    size = len(next(iter(base.values())))
    # Find a real lower-take difference. For each other voice, use a local
    # mute or a copy of the nonzero lower stem if that voice is silent.
    lower = "voice.lower"
    a = next(i for i in range(4, size-37*4+1, 4)
             if base[lower][i:i+4] != revised[lower][i:i+4] and any(base[lower][i:i+4]))
    b = a + 37*4
    left = start + a//4
    right = left + 37
    old = {k: base[lower] if k == lower or not any(revised[k][a:a+4]) else bytes(size)
           for k in base}
    assert all(old[k][a:a+4] != revised[k][a:a+4] for k in old)
    print("Loop fixture", rate, left, "local lower copies", [k for k in old if old[k] is base[lower]])
    tracks = dict(rateHz=rate, startFrame=start, frameCount=size//4, format="f32le", stems=old)
    new = {**tracks, "stems": revised}
    check_loop_delivery(case, tracks, new, left, right)
    check_loop_dispatch(case, tracks, new, left, right)
    for distance in (0, 1, 17, 37, 38):
        player = LoopTakes(tracks, revision=1, loop_start=left, loop_end=right)
        assert player.queue(new, revision=2)
        player.cancel()
        assert not player.queue(new, revision=2)
        assert player.queue(tracks, revision=3)
        assert player.queue(new, revision=5)
        assert not player.queue(tracks, revision=4)
        for invalid in [dict(startFrame=start+1), dict(rateHz=48000 if rate != 48000 else 44100),
                        dict(stems={"other": bytes(size)})]:
            try:
                player.queue({**new, **invalid}, revision=6)
            except ValueError:
                pass
            else:
                raise AssertionError("accepted incompatible loop take")
        cursor = right - distance
        outputs = {key: bytearray(4*257) for key in base}
        try:
            player.read_into(outputs, rate_hz=rate+1, start_frame=cursor, frame_count=257)
        except ValueError:
            assert not any(any(buf) for buf in outputs.values())
        else:
            raise AssertionError("accepted bad rate at switch")
        played = 0
        for count in (17, 20, 257, 1):
            cursor, revision = player.read_into(outputs, rate_hz=rate, start_frame=cursor,
                                                frame_count=count)
            for key, buf in outputs.items():
                reference = old[key][b-4*distance:b] + revised[key][a:b]*9
                assert buf[:4*count] == reference[4*played:4*(played+count)]
            played += count
            assert revision == (1 if played < distance else 5)
            assert cursor == (right-distance+played if played < distance else left+(played-distance)%37)
    print("PASS loop take switch", rate, "three voices, exact and mid-block, repeated wraps")


def check(case):
    old, new = case["takes"]
    rate, start = case["rateHz"], case["first"]
    base, = receive(*old["whole"])
    revised, = receive(*new["whole"])
    base = dict(reversed(list(base.items())))
    previous = base.copy()
    target = dict(rate_hz=rate, start_frame=start, stems=base)
    assert receive_placed(*old["partial"], **target) == base
    result = receive_placed(*new["partial"], **target)
    assert list(result) == list(base)
    for voice, pcm in base.items():
        expected = bytearray(pcm)
        for span in case["spans"]:
            left = 4 * (span["startFrame"] - start)
            right = left + 4 * span["frameCount"]
            expected[left:right] = revised[voice][left:right]
        assert result[voice] == expected
        assert (result[voice] != pcm) == (voice == "voice.lower")
    assert result["voice.lower"] != revised["voice.lower"]
    for args, overrides, reason in [
        (new["partial"][:2] + old["partial"][2:], {}, "native receipt digest mismatch"),
        (new["partial"], dict(rate_hz=44100 if rate == 48000 else 48000), "range outside target"),
        (new["partial"], dict(start_frame=start+len(next(iter(base.values())))//4), "range outside target"),
        (new["partial"], dict(stems={"other": b""}), "target voice mismatch"),
        (new["partial"], dict(stems={**base, "voice.lower": b""}), "target length mismatch"),
    ]:
        try:
            receive_placed(*args, **{**target, **overrides})
        except ValueError as exc:
            assert reason in str(exc), exc
        else:
            raise AssertionError("invalid placement accepted")
    check_target(target, revised, new["partial"], new["partial"][:2] + old["partial"][2:], result)
    check_fade(target, revised, new["partial"], case["spans"], result)
    check_joined(target, revised, new["split"], case["spans"][0]["startFrame"], new["partial"])
    check_selected(target, new["split"])
    check_sparse_loop(target, new, revised)
    check_loop_takes(case, base, revised)
    check_tracks(case, new, revised)
    check_direct(new)
    check_request_bounds(target, new)
    check_placement_id(target, new)
    check_delivery(target, new)
    assert base == previous
    print("PASS sparse placement", rate, "two takes, reversed voices, gaps, 5 refusals")


if __name__ == "__main__":
    for case in json.load(sys.stdin):
        check(case)
