# SPDX-License-Identifier: MIT
"""Offline reference host for the audio-analysis/1 exchange preview."""
import argparse
from copy import deepcopy
import hashlib
import json
import math
from pathlib import Path
from statistics import median
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "sdk/python/src"))
sys.path.insert(0, str(ROOT / "sdk/portable-dsp/examples/c-api"))
from ostf_sdk import read_core_source_tick_positions
from pcm16_wav import _open_pcm_wav, _read_pcm_blocks
from portable_dsp_analysis import analyze_pcm_window, ENGINE, PERIODICITY_THRESHOLD, RMS_FLOOR
from portable_dsp_loudness_wav import measure_wav

VERSION = "audio-analysis/1"
WINDOW = 2048
LIMIT = 192000
EXTENDED = "audio-analysis/2"
BUDGETS = {VERSION: LIMIT, EXTENDED: 1920000}
CONFIG = {
    "pitch": dict(method=ENGINE, window=WINDOW, hop=WINDOW, minHz=100, maxHz=900,
                  cmndThreshold=PERIODICITY_THRESHOLD, rmsFloor=RMS_FLOOR),
    "onset": dict(method="rms-rise/1", hopMs=10, floor=0.03, ratio=3, holdMs=60),
    "tempo": dict(method="median-inter-onset/1", minIntervals=3, tolerance=0.05,
                  minAgreement=0.75, minBpm=40, maxBpm=240),
    "loudness": dict(method="portable-dsp.loudness/1", metric="integratedLufs",
                     windowMs=400, hopMs=100, channels="all"),
}
UNITS = dict(pitch="Hz", onset="frame", tempo="BPM", loudness="LUFS")


def sha(data):
    return hashlib.sha256(data).hexdigest()


def identity(value):
    return sha(json.dumps(value, ensure_ascii=False, allow_nan=False, sort_keys=True,
                          separators=(",", ":")).encode())


def integer(n, lo, hi):
    if type(n) is not int or not lo <= n <= hi:
        raise ValueError(f"Expected an integer in [{lo}, {hi}]")
    return n


def bounded(path, size):
    with Path(path).open("rb") as stream:
        content = stream.read(size+1)
    if len(content) > size:
        raise ValueError("Input exceeds reference host budget")
    return content


def request(wav, *, start=0, end=None, channel=0, budget=LIMIT, score=None, origin=None, contract=VERSION):
    """Bind exact file bytes and an optional unwarped frame-zero placement."""
    if (score is None) != (origin is None):
        raise ValueError("Supply both score and frame-zero Source Tick, or neither")
    source = bounded(wav, 64 << 20)
    with tempfile.TemporaryDirectory() as folder:
        copy = Path(folder) / "input.wav"
        copy.write_bytes(source)
        with _open_pcm_wav(copy, (2, 3)) as (w, width, channels, rate):
            total = w.getnframes()
    if rate not in (24000, 44100, 48000):
        raise ValueError("Expected 24000, 44100 or 48000 Hz")
    integer(start, 0, total-1)
    end = total if end is None else integer(end, start+1, total)
    integer(channel, 0, channels-1)
    if contract not in BUDGETS:
        raise ValueError("Unsupported profile")
    integer(budget, 1, BUDGETS[contract])
    mapping = None
    if score is not None:
        data = bounded(score, 1000000)
        integer(origin, 0, 2**53-1)
        read_core_source_tick_positions(data, [0], rate, origin, 1000000, 20000)
        core = json.loads(data)
        mapping = dict(scoreSha256=sha(data), frameZeroSourceTick=origin, ppq=core["ppq"],
                       tempoChanges=core["timeline"]["tempoChanges"], mode="written-unwarped",
                       rounding="none", sourceTickUnit="global-PPQ")
    return dict(contract=contract, stage="request", source=dict(wavSha256=sha(source),
                frames=total, sampleRateHz=rate, sampleBits=width*8, layout=["M"] if channels == 1 else ["L","R"]),
                requested=[start, end], selectedChannel=channel, frameBudget=budget,
                conditions=deepcopy(CONFIG), mapping=mapping)


def observe(kind, first, last, value, evidence, reason=None, confidence=None):
    return dict(id=f"{kind}@{first}-{last}", kind=kind, frames=[first, last], value=value,
                unit=UNITS[kind], evidence=evidence, confidence=confidence, unavailable=reason)


class _Windows:
    """Anchor consecutive full windows at the selection start, across arbitrary reads."""

    def __init__(self, start, size):
        self.frame = start
        self.size = size
        self.pending = []

    def feed(self, samples):
        self.pending.extend(samples)
        used = 0
        while used + self.size <= len(self.pending):
            yield self.frame, self.pending[used:used+self.size]
            self.frame += self.size
            used += self.size
        del self.pending[:used]


class _RmsOnsets:
    """Shared baseline for the exchange host and the recording benchmark."""

    def __init__(self, start, hz):
        self.hz = hz
        self.energy = _Windows(start, hz*CONFIG["onset"]["hopMs"]//1000)
        self.previous = None
        self.hits = []

    def feed(self, samples):
        rule = CONFIG["onset"]
        step = self.energy.size
        previous, hits = self.previous, self.hits
        for frame, window in self.energy.feed(samples):
            rms = math.sqrt(sum(v*v for v in window)/step)
            if (previous is not None and rms >= rule["floor"] and rms > previous*rule["ratio"]
                    and (not hits or frame-hits[-1]["value"] >= self.hz*rule["holdMs"]//1000)):
                hits.append(observe("onset", frame-step, frame+step, frame,
                                    dict(previousRms=previous, currentRms=rms, resolutionFrames=step)))
            previous = rms
        self.previous = previous


def _features(blocks, start, hz, channel, channels, digest):
    pitch = _Windows(start, WINDOW)
    onsets = _RmsOnsets(start, hz)
    events = []
    for block in blocks:
        samples = block[channel::channels]
        if sys.byteorder == "big":
            block.byteswap()
        digest.update(block)
        for frame, window in pitch.feed(samples):
            item = analyze_pcm_window(window, sample_rate_hz=hz, channel=channel,
                                      start_frame=frame, min_hz=CONFIG["pitch"]["minHz"],
                                      max_hz=CONFIG["pitch"]["maxHz"])
            periodicity = item["periodicity"]
            quality = None if periodicity is None else dict(metric="one-minus-CMND", score=periodicity)
            events.append(observe("pitch", frame, frame+WINDOW, item["pitchHz"],
                                  dict(rms=item["rms"], periodicity=periodicity), item["reason"], quality))
        onsets.feed(samples)
    return events, onsets.hits


def tempo(hits, first, last, hz):
    rule = CONFIG["tempo"]
    frames = [h["value"] for h in hits]
    gaps = [b-a for a,b in zip(frames, frames[1:])]
    proof = dict(onsetIds=[h["id"] for h in hits], intervalFrames=gaps)
    if len(gaps) < rule["minIntervals"]:
        return observe("tempo", first, last, None, proof, "insufficient-onsets")
    period = median(gaps)
    bpm = hz*60/period
    matched = sum(abs(g-period) <= rule["tolerance"]*period for g in gaps)
    score = matched/len(gaps)
    proof.update(medianFrames=period, matchingIntervals=matched)
    reason = None
    if not rule["minBpm"] <= bpm <= rule["maxBpm"]:
        reason = "outside-range"
    elif score < rule["minAgreement"]:
        reason = "irregular-onsets"
    return observe("tempo", first, last, bpm if not reason else None, proof, reason,
                   dict(metric="interval-agreement", score=score))


def coverage_for(start, end, n, hz):
    tick = hz//100
    covered = dict(pitch=n//WINDOW*WINDOW, onset=n//tick*tick if n >= 2*tick else 0,
                   loudness=n//(10*tick)*(10*tick) if hz != 24000 and n >= 40*tick else 0)
    covered["tempo"] = covered["onset"]
    coverage = {}
    for kind, frames in covered.items():
        gaps = []
        if kind == "loudness" and hz == 24000:
            coverage[kind] = dict(analyzed=[start,start], unanalyzed=[
                dict(frames=[start,end], reason="unsupported-rate")])
            continue
        if frames < n:
            gaps.append(dict(frames=[start+frames, start+n], reason="incomplete-window"))
        if start+n < end:
            gaps.append(dict(frames=[start+n, end], reason="budget"))
        coverage[kind] = dict(analyzed=[start, start+frames], unanalyzed=gaps)
    return coverage


def validate(result):
    """Check exchange invariants before comparison or review. Apply additionally replays PCM."""
    req = result["request"]
    if (result["stage"] != "analysis" or result["contract"] != req["contract"] or
            req["stage"] != "request" or req["contract"] not in BUDGETS or
            identity(req["conditions"]) != identity(CONFIG)):
        raise ValueError("Unsupported profile")
    source = req["source"]
    rate = source["sampleRateHz"]
    if (rate not in (24000, 44100, 48000) or source["layout"] not in (["M"], ["L","R"])
            or source["sampleBits"] not in (16,24)):
        raise ValueError("Unsupported PCM")
    integer(req["selectedChannel"], 0, len(source["layout"])-1)
    start, end = req["requested"]
    integer(start, 0, source["frames"]-1)
    integer(end, start+1, source["frames"])
    n = min(end-start, integer(req["frameBudget"], 1, BUDGETS[req["contract"]]))
    if result["processed"] != [start,start+n] or result["coverage"] != coverage_for(start,end,n,rate):
        raise ValueError("Inconsistent coverage")
    if (result["sourceTicks"] is None) != (req["mapping"] is None):
        raise ValueError("Missing or unexpected clock")
    seen = set()
    for row in result["observations"]:
        kind = row["kind"]
        a,b = row["frames"]
        if (kind not in UNITS or row["unit"] != UNITS[kind] or row["id"] in seen or
                row["id"] != f"{kind}@{a}-{b}"):
            raise ValueError("Inconsistent observation")
        seen.add(row["id"])
        integer(a, start, end-1)
        integer(b, a+1, result["coverage"][kind]["analyzed"][1])
        value = row["value"]
        if (value is None) != (row["unavailable"] is not None):
            raise ValueError("Expected a reason exactly when a value is missing")
        if value is not None and (type(value) not in (float,int) or not math.isfinite(value)):
            raise ValueError("Invalid value")
        if kind == "onset":
            integer(value, a, b-1)
        confidence = row["confidence"]
        proof = row["evidence"]
        expected = None
        if kind == "pitch" and value is not None:
            expected = dict(metric="one-minus-CMND", score=proof["periodicity"])
        if kind == "tempo" and len(proof["intervalFrames"]) >= CONFIG["tempo"]["minIntervals"]:
            gaps = proof["intervalFrames"]
            m = median(gaps)
            matches = sum(abs(g-m) <= CONFIG["tempo"]["tolerance"]*m for g in gaps)
            expected = dict(metric="interval-agreement", score=matches/len(gaps))
        if (confidence != expected or (confidence is not None and
                (type(confidence["score"]) not in (float,int) or not 0 <= confidence["score"] <= 1))):
            raise ValueError("Unsubstantiated confidence")
        if result["sourceTicks"] is not None:
            for f in [a,b] + ([value] if kind == "onset" else []):
                if str(f) not in result["sourceTicks"]:
                    raise ValueError("Missing Source Tick")


def analyze(req, wav, worker, score=None, *, block_frames=4096):
    """Use a private snapshot for all engines, returning a JSON-only result."""
    start, end = req["requested"]
    integer(block_frames, 1, LIMIT)
    channel = req["selectedChannel"]
    binding = req["mapping"]
    origin = binding["frameZeroSourceTick"] if binding is not None else None
    with tempfile.TemporaryDirectory() as folder:
        snapshot = Path(folder) / "source.wav"
        snapshot.write_bytes(bounded(wav, 64 << 20))
        core = None
        if score is not None:
            core = Path(folder) / "core.ostf"
            core.write_bytes(bounded(score, 1000000))
        fresh = request(snapshot, start=start, end=end, channel=channel, budget=req["frameBudget"],
                        score=core, origin=origin, contract=req["contract"])
        if identity(req) != identity(fresh):
            raise ValueError("Stale source, score or unsupported request")
        n = min(req["frameBudget"], end-start)
        with _open_pcm_wav(snapshot, (2, 3)) as (w, width, channels, hz):
            w.setpos(start)
            digest = hashlib.sha256()
            blocks = _read_pcm_blocks(w, n, width, channels, block_frames)
            events, hits = _features(blocks, start, hz, channel, channels, digest)
        meter = None
        if hz != 24000:
            meter = measure_wav(snapshot, worker, report=True, start_frame=start, frame_count=n)
            if meter["pcmF32LeSha256"] != digest.hexdigest():
                raise ValueError("Different PCM delivered to the loudness worker")
        score_bytes = core.read_bytes() if core else None

    coverage = coverage_for(start, end, n, hz)
    covered = {k:v["analyzed"][1]-start for k,v in coverage.items()}
    events.extend(hits)
    if covered["tempo"]:
        events.append(tempo(hits, start, start+covered["tempo"], hz))
    if covered["loudness"]:
        value = meter["integratedLufs"]
        events.append(observe("loudness", start, start+covered["loudness"], value,
                              dict(blocks=meter["blocks"], gatedBlocks=meter["gatedBlocks"]),
                              "no-gated-blocks" if value is None else None))
    boundaries = {start, start+n, end}
    for c in coverage.values():
        boundaries.update(c["analyzed"])
    for item in events:
        boundaries.update(item["frames"])
        if item["kind"] == "onset":
            boundaries.add(item["value"])
    ticks = None
    if score_bytes is not None:
        frames = sorted(boundaries)
        positions = read_core_source_tick_positions(score_bytes, frames, hz, origin, 1000000, 50000)
        duration = json.loads(score_bytes)["timeline"].get("duration")
        if duration is not None and int(positions[-1].numerator) > duration * int(positions[-1].denominator):
            raise ValueError("Selection exceeds authored score duration")
        ticks = {str(f): [p.numerator, p.denominator] for f,p in zip(frames, positions, strict=True)}
    return dict(contract=fresh["contract"], stage="analysis", request=fresh, processed=[start, start+n],
                pcmF32LeSha256=digest.hexdigest(), coverage=coverage,
                observations=events, sourceTicks=ticks)

def propose(result, ids, target_lufs=-18):
    """Reviewable guide edits only. No changes to a score or rendered audio."""
    validate(result)
    if type(target_lufs) not in (int, float) or not -70 <= target_lufs <= 0:
        raise ValueError("Expected a finite loudness target between -70 and 0 LUFS")
    if not ids or len(ids) != len(set(ids)):
        raise ValueError("Choose unique observation IDs")
    by_id = {e["id"]: e for e in result["observations"]}
    edits = []
    for key in ids:
        event = by_id.get(key)
        if not event or event["value"] is None:
            raise ValueError("Unknown or unavailable observation")
        kind, value = event["kind"], event["value"]
        if kind == "pitch":
            action = dict(operation="pitch-guide", hz=value)
        elif kind == "tempo":
            action = dict(operation="tempo-guide", bpm=value)
        elif kind == "onset":
            action = dict(operation="attack-marker", atFrame=value)
        elif kind == "loudness":
            action = dict(operation="gain-guide", gainDb=target_lufs-value, targetLufs=target_lufs)
        else:
            raise ValueError("Unknown observation kind")
        edits.append(dict(observation=key, frames=event["frames"].copy(), **action))
    return dict(contract=result["contract"], stage="proposal", analysisSha256=identity(result),
                targetLufs=target_lufs, edits=edits)


def apply(result, proposal, approval, wav, worker, score=None):
    """Replay all inputs and commit exactly the reviewed edits to a new layer."""
    if identity(proposal) != approval:
        raise ValueError("Approval does not match proposal")
    current = analyze(result["request"], wav, worker, score)
    if identity(current) != identity(result):
        raise ValueError("Analysis has changed")
    ids = [e["observation"] for e in proposal["edits"]]
    checked = propose(current, ids, proposal["targetLufs"])
    if identity(checked) != approval:
        raise ValueError("Proposal does not match fresh measurements")
    return dict(contract=current["contract"], stage="guide-layer", approvedProposalSha256=approval,
                request=current["request"], analysisSha256=identity(current),
                sourceTicks=current["sourceTicks"], edits=checked["edits"])


def compare(a, b):
    """Signed differences only on like-for-like inputs, windows and units."""
    validate(a)
    validate(b)
    for key in ("request", "processed", "coverage", "sourceTicks", "pcmF32LeSha256"):
        if identity(a[key]) != identity(b[key]):
            raise ValueError(f"Different {key}")
    diffs = []
    for x,y in zip(a["observations"], b["observations"], strict=True):
        if any(x[k] != y[k] for k in ("kind","id","unit","frames","unavailable")):
            raise ValueError("Unmatched observation")
        left, right = x["value"], y["value"]
        if left is None and right is None:
            delta = None
        elif all(type(v) in (int,float) and math.isfinite(v) for v in (left,right)):
            delta = right-left
        else:
            raise ValueError("Unmatched value")
        diffs.append(dict(id=x["id"], unit=x["unit"], delta=delta,
                          evidenceEqual=identity(x["evidence"]) == identity(y["evidence"]),
                          confidenceEqual=identity(x["confidence"]) == identity(y["confidence"])))
    return diffs


def load(path):
    return json.loads(bounded(path, 4000000))


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    modes = cli.add_subparsers(dest="mode", required=True)
    analyze_cmd = modes.add_parser("analyze")
    analyze_cmd.add_argument("request")
    analyze_cmd.add_argument("--block-frames", type=int, default=4096)
    propose_cmd = modes.add_parser("propose")
    propose_cmd.add_argument("analysis")
    propose_cmd.add_argument("ids", nargs="+")
    propose_cmd.add_argument("--target-lufs", type=float, default=-18.0)
    apply_cmd = modes.add_parser("apply")
    apply_cmd.add_argument("analysis")
    apply_cmd.add_argument("proposal")
    apply_cmd.add_argument("--approved-sha256", required=True)
    compare_cmd = modes.add_parser("compare")
    compare_cmd.add_argument("reference")
    compare_cmd.add_argument("candidate")
    request_cmd = modes.add_parser("request")
    request_cmd.add_argument("--start", type=int, default=0)
    request_cmd.add_argument("--end", type=int)
    request_cmd.add_argument("--channel", type=int, default=0)
    request_cmd.add_argument("--budget", type=int, default=LIMIT)
    request_cmd.add_argument("--contract", choices=list(BUDGETS), default=VERSION)
    request_cmd.add_argument("--origin", type=int)
    for cmd in (request_cmd, analyze_cmd, apply_cmd):
        cmd.add_argument("wav")
        cmd.add_argument("--score")
        if cmd != request_cmd:
            cmd.add_argument("worker")
    cli.add_argument("--output", required=True, help="New JSON path, before subcommand")
    args = cli.parse_args()
    if args.mode == "request":
        result = request(args.wav, start=args.start, end=args.end, channel=args.channel,
                         budget=args.budget, score=args.score, origin=args.origin, contract=args.contract)
    elif args.mode == "analyze":
        result = analyze(load(args.request), args.wav, args.worker, args.score, block_frames=args.block_frames)
    elif args.mode == "propose":
        result = propose(load(args.analysis), args.ids, args.target_lufs)
    elif args.mode == "apply":
        result = apply(load(args.analysis), load(args.proposal), args.approved_sha256,
                       args.wav, args.worker, args.score)
    else:
        result = compare(load(args.reference), load(args.candidate))
    encoded = json.dumps(result, ensure_ascii=False, allow_nan=False, indent=2)
    with Path(args.output).open("x", encoding="utf-8") as out:
        out.write(encoded+"\n")
    print(identity(result))


if __name__ == "__main__":
    main()
