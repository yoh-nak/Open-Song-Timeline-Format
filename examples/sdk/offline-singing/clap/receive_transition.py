"""Offline DAW receiver for a pinned offline-gain-result/1 and mono float32 LE."""
from decimal import Decimal
from hashlib import sha256
import json
import math
from pathlib import Path
import struct
import sys


def require(ok, message):
    if not ok:
        raise ValueError(message)


def read(path, limit=1048576):
    with Path(path).open("rb") as stream:
        data = stream.read(limit + 1)
    require(len(data) <= limit, "input too large")
    return data


def unique(pairs):
    result = dict(pairs)
    require(len(result) == len(pairs), "duplicate JSON key")
    return result


def parse(raw):
    def invalid(token):
        raise ValueError("nonfinite JSON number")
    return json.loads(raw.decode("utf8"), object_pairs_hook=unique, parse_constant=invalid)


def pinned(path, digest):
    raw = read(path)
    require(sha256(raw).hexdigest() == digest, "digest mismatch")
    return parse(raw)


def integer(value, lo, hi):
    require(type(value) is int and lo <= value <= hi, "invalid integer or range")
    return value


def gain_text(value):
    """Match the producer's Math.fround followed by ECMAScript decimal notation."""
    require(type(value) in (float, int), "invalid gain")
    gain, = struct.unpack("<f", struct.pack("<f", value))
    require(math.isfinite(gain), "nonfinite gain")
    if not gain:
        return "0"
    text = repr(gain)
    if 1e-6 <= abs(gain) < 1e21:
        return format(Decimal(text), "f").removesuffix(".0")
    mantissa, exponent = text.split("e")
    return f"{mantissa}e{int(exponent):+d}"


def encode(value):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"), allow_nan=False).encode()


def plan_hash(req, order, hz):
    lanes = req["gains"]
    require(isinstance(lanes, dict) and set(lanes) == set(order), "gain voices mismatch")
    lines = [f'{req["first"]} {req["frames"]} {req["block"]}']
    for voice in order:
        points = lanes[voice]
        require(isinstance(points, list) and 1 <= len(points) <= 4096, "invalid lane")
        fields = [str(len(points))]
        previous = -1
        for point in points:
            require(isinstance(point, list) and len(point) == 2, "invalid point")
            previous = integer(point[0], previous + 1, 2147483647 * hz)
            fields.extend((str(previous), gain_text(point[1])))
        lines.append(" ".join(fields))
    values = [req[k] for k in ("format", "beforeSha256", "afterSha256", "voiceOrder",
                               "voiceId", "rateHz", "start48", "length48")]
    return sha256(encode(values + ["\n".join(lines) + "\n"])).hexdigest()


def checked_states(before_path, after_path, req):
    require(req["format"] == "offline-gain-transition/1", "unsupported request")
    order, voice = req["voiceOrder"], req["voiceId"]
    require(isinstance(order, list) and len(order) in (2, 3) and
            all(isinstance(v, str) and v.strip() for v in order) and
            len(set(order)) == len(order) and voice in order, "invalid routing")
    hz = integer(req["rateHz"], 44100, 96000)
    require(hz in (44100, 48000, 96000), "unsupported rate")
    count = integer(req["frames"], 1, 60 * hz)
    first = integer(req["first"], 0, 2147483647 * hz - count)
    integer(req["block"], 1, 512)
    a = pinned(before_path, req["beforeSha256"])
    b = pinned(after_path, req["afterSha256"])
    start = integer(a["start"], 0, 2147483647 * 48000)
    end = start + integer(a["frames"], 1, 2880000)
    require(end <= 2147483647 * 48000 and start == b["start"] and a["frames"] == b["frames"]
            and a["cast"]["sourceSha256"] == b["cast"]["sourceSha256"], "state mismatch")
    for state in (a, b):
        require(state["format"] in {f"offline-cast-state/{v}" for v in range(2, 6)}
                and set(order).issubset(state["voiceOrder"]), "unsupported state or voice")
    require(first * 48000 >= start * hz and (first + count - 1) * 48000 <= (end - 1) * hz,
            "outside source audio")
    length = integer(req["length48"], 2, end - start)
    integer(req["start48"], start, end - length)
    for v in order:
        same = a["cast"]["voices"][v] == b["cast"]["voices"][v]
        require(not same if v == voice else same and a["packetSha256"][v] == b["packetSha256"][v],
                "unexpected assignment or changed retained audio")
    return a, b


def checked_pcm(a, b, req, receipt, pcm_path):
    voice, order, hz, count = req["voiceId"], req["voiceOrder"], req["rateHz"], req["frames"]
    expected = {k: req[k] for k in ("beforeSha256", "afterSha256", "voiceOrder", "voiceId",
                                    "rateHz", "first", "frames", "block", "start48", "length48")}
    expected.update({"format": "offline-gain-result/1", "planSha256": plan_hash(req, order, hz),
                     "from": a["cast"]["voices"][voice], "to": b["cast"]["voices"][voice],
                     "fromRequestId": a["requestIds"][voice], "toRequestId": b["requestIds"][voice]})
    require(all(encode(receipt[k]) == encode(value) for k, value in expected.items()),
            "result does not match request or singers")
    pcm = read(pcm_path, count * 4)
    require(len(pcm) == count * 4 and sha256(pcm).hexdigest() == receipt["pcmSha256"],
            "PCM length or digest mismatch")
    require(all(math.isfinite(x) for x, in struct.iter_unpack("<f", pcm)), "nonfinite PCM")
    return pcm


def receive(before_path, after_path, req, receipt_path, receipt_pin, pcm_path):
    """Use the host's original request and a separately retained receipt digest."""
    a, b = checked_states(before_path, after_path, req)
    receipt = pinned(receipt_path, receipt_pin)
    return checked_pcm(a, b, req, receipt, pcm_path), receipt


def receive_parts(before_path, after_path, req, directory, pins, *, source_pin=None):
    """Join pinned receipts in host frames. Never concatenate source lookahead."""
    require(isinstance(pins, list) and 1 <= len(pins) <= 64, "expected 1 to 64 receipt pins")
    a, b = checked_states(before_path, after_path, req)
    if source_pin is not None:
        require(a["cast"]["sourceSha256"] == source_pin, "history score mismatch")
    cursor = req["first"]
    end = cursor + req["frames"]
    directory = Path(directory)
    audio = bytearray()
    for index, digest in enumerate(pins):
        receipt = pinned(directory / f"{index}.json", digest)
        require(type(receipt["first"]) is int and receipt["first"] == cursor,
                f"noncontiguous part {index}")
        count = integer(receipt["frames"], 1, end - cursor)
        # Only the extent changes. Rebuild each effective plan from the host's
        # original gains, singer assignments, order, rate and block size.
        part = dict(req, first=cursor, frames=count)
        audio.extend(checked_pcm(a, b, part, receipt, directory / f"{index}.f32le"))
        cursor += count
    require(cursor == end, "incomplete transport interval")
    result = {k: req[k] for k in ("rateHz", "first", "frames", "voiceId")}
    result.update(pcmSha256=sha256(audio).hexdigest(), partCount=len(pins))
    return audio, result


def checked_cursor(history_path, history_pin, index, current_pin):
    history = pinned(history_path, history_pin)
    require(history["format"] == "offline-mix-history/1", "unsupported history")
    rows = history["revisions"]
    require(isinstance(rows, list) and 2 <= len(rows) <= 64, "invalid history size")
    integer(index, 0, len(rows) - 1)
    require(rows[index]["requestSha256"] == current_pin, "stale cursor")
    require(isinstance(history["sourceSha256"], str) and len(history["sourceSha256"]) == 64,
            "invalid history score")
    return history, rows


def branch_parts(history_path, history_pin, index, current_pin, before, after,
                 request, request_pin, directory, pin_list, list_pin, destination):
    """Build a new history candidate. The host must compare the original head before adoption."""
    history, rows = checked_cursor(history_path, history_pin, index, current_pin)
    require(index < 63, "history full")
    require(set(history) == {"format", "sourceSha256", "revisions"} and
            all(set(row) == {"requestSha256", "pins", "pcmSha256"} for row in rows),
            "unsupported history extension")
    req = pinned(request, request_pin)
    pins = pinned(pin_list, list_pin)
    _, result = receive_parts(before, after, req, directory, pins, source_pin=history["sourceSha256"])
    revision = dict(requestSha256=request_pin, pins=pins, pcmSha256=result["pcmSha256"])
    require(revision != rows[index], "unchanged revision")
    updated = encode(dict(history, revisions=rows[:index + 1] + [revision]))
    require(len(updated) <= 1048576, "history too large")
    with Path(destination).open("xb") as stream:
        stream.write(updated)
    return dict(index=index + 1, requestSha256=request_pin, historySha256=sha256(updated).hexdigest(),
                pcmSha256=result["pcmSha256"], discarded=len(rows) - index - 1)


def restore_parts(direction, history_path, history_pin, index, current_pin,
                  before, after, request, directory):
    """Read the current or one adjacent mix revision. The host owns the trusted cursor and history pin."""
    history, rows = checked_cursor(history_path, history_pin, index, current_pin)
    steps = {"--undo": -1, "--redo": 1, "--reopen": 0}
    require(direction in steps, "invalid direction")
    target = index + steps[direction]
    require(0 <= target < len(rows), "history boundary")
    row = rows[target]
    req = pinned(request, row["requestSha256"])
    pcm, result = receive_parts(before, after, req, directory, row["pins"],
                                source_pin=history["sourceSha256"])
    require(result["pcmSha256"] == row["pcmSha256"], "history audio mismatch")
    result.update(index=target, requestSha256=row["requestSha256"], historySha256=history_pin)
    return pcm, result


def open_mix(directory, request_pin, pins_pin, destination):
    """Reopen the host-approved mix without starting the original engine."""
    root = Path(directory)
    req = pinned(root / "request.json", request_pin)
    pins = pinned(root / "pins.json", pins_pin)
    pcm, result = receive_parts(root / "before.json", root / "after.json", req, root, pins)
    result.update(requestSha256=request_pin, pinsSha256=pins_pin)
    write_wave(pcm, result, destination)


def write_wave(pcm, result, destination):
    hz, frames = result["rateHz"], result["frames"]
    fmt = struct.pack("<HHIIHHH", 3, 1, hz, hz * 4, 4, 32, 0)
    chunks = b"fmt " + struct.pack("<I", len(fmt)) + fmt + b"fact" + struct.pack("<II", 4, frames)
    header = b"RIFF" + struct.pack("<I", len(chunks) + 12 + len(pcm)) + b"WAVE" + chunks
    with Path(destination).open("xb") as stream:
        stream.write(header + b"data" + struct.pack("<I", len(pcm)))
        stream.write(pcm)
    placement = {k: result[k] for k in ("rateHz", "first", "frames", "voiceId", "pcmSha256")}
    if "partCount" in result:
        placement["partCount"] = result["partCount"]
    if "pinsSha256" in result:
        placement.update({k: result[k] for k in ("requestSha256", "pinsSha256")})
    if "index" in result:
        placement.update({k: result[k] for k in ("index", "requestSha256", "historySha256")})
    print(json.dumps(placement))


def main(before, after, request, receipt, pin, audio, destination):
    pcm, result = receive(before, after, parse(read(request)), receipt, pin, audio)
    write_wave(pcm, result, destination)


if __name__ == "__main__":
    restoring = sys.argv[1:2] in (["--undo"], ["--redo"], ["--reopen"])
    branching = sys.argv[1:2] == ["--branch"]
    opening = sys.argv[1:2] == ["--open-mix"]
    if len(sys.argv) != (6 if opening else 14 if branching else 11 if restoring else 8):
        sys.exit("expected BEFORE.json AFTER.json REQUEST.json RECEIPT.json RECEIPT_SHA256 PCM NEW.wav"
                 " or --open-mix DIR REQUEST_SHA PINS_SHA NEW.wav"
                 " or --join BEFORE.json AFTER.json REQUEST.json DIR PINS.json NEW.wav"
                 " or --branch HISTORY.json SHA INDEX CURRENT_SHA A.json B.json REQUEST.json"
                 " REQUEST_SHA DIR PINS.json PINS_SHA NEW.json"
                 " or --undo|--redo|--reopen HISTORY.json SHA INDEX CURRENT_SHA A.json B.json REQUEST.json DIR NEW.wav")
    try:
        if opening:
            open_mix(*sys.argv[2:])
        elif branching:
            history, pin, index, current, a, b, request, job_pin, directory, pins, list_pin, dest = sys.argv[2:]
            print(json.dumps(branch_parts(history, pin, int(index), current, a, b, request, job_pin,
                                          directory, pins, list_pin, dest)))
        elif restoring:
            action, history, pin, index, current, a, b, request, directory, dest = sys.argv[1:]
            pcm, result = restore_parts(action, history, pin, int(index), current, a, b, request, directory)
            write_wave(pcm, result, dest)
        elif sys.argv[1] == "--join":
            before, after, request, directory, pins, destination = sys.argv[2:]
            pcm, result = receive_parts(before, after, parse(read(request)), directory, parse(read(pins)))
            write_wave(pcm, result, destination)
        else:
            main(*sys.argv[1:])
    except (OSError, ValueError, TypeError, KeyError, OverflowError, struct.error) as err:
        sys.exit(f"transition: {err}")
