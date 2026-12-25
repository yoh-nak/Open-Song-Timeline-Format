"""In-process preview host. Consume complete consecutive OSTF scores in order."""
import argparse
from array import array
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import sys
import wave
from uuid import UUID

from ostf_sdk._singing import (_mix_pcm16, _nasal_runs, _plan, _phrase_dynamics,
                               _render_frames, _render_mix, _sound_touches)


def _local_envelope(span, start, end):
    """Ignore distant phrase endpoints on a flat, unattenuated block."""
    if not span:
        return None, None
    begin, finish, rise, fall, attack, release = span
    return ((begin, rise, attack) if attack and start < begin + rise else None,
            (finish, fall, release) if release and end - 1 > finish - fall else None)


def _curve_key(curve):
    # Renaming a curve updates the host binding without changing its sound.
    if curve:
        return curve["mode"], tuple(map(tuple, curve["points"]))


def _timed_note(row):
    """Resolve the preview's vowel or consonant + vowel on the mix clock."""
    boundaries = [row["start"], row["end"]]
    if len(row["phones"]) == 2:
        boundaries.insert(1, row["vowelFrame"])
    events = [dict(id=key, alphabet="ipa", symbol=symbol, startFrame=start, endFrame=end)
              for key, symbol, start, end in zip(row["phonemeIds"], row["phones"],
                                                 boundaries[:-1], boundaries[1:], strict=True)]
    events[0]["startTick"] = row["soundTick"]
    events[0]["endTick"] = row["beginTick"] if len(events) == 2 else row["soundEndTick"]
    events[-1].update(startTick=row["beginTick"], endTick=row["soundEndTick"])
    note = dict(track=row["track"], note=row["note"], voiceId=row["voice"],
                noteStartTick=row["beginTick"], noteEndTick=row["endTick"],
                performanceId=row["performance"], unitId=row["unit"], midi=row["pitch"],
                phonemeIds=row["phonemeIds"], phonemes=events, startFrame=row["start"],
                vowelFrame=row["vowelFrame"], endFrame=row["end"],
                noteEndFrame=row["noteEndFrame"])
    if "pitchCurve" in row:
        curve = row["pitchCurve"]
        derived = set(curve.get("derivedIndices", ()))
        note["pitchCurve"] = dict(id=curve["id"], interpolation=curve["mode"], unit="cents",
                                  points=[dict(tick=curve["ticks"][i], frame=f, value=v, derived=i in derived)
                                          for i, (f, v) in enumerate(curve["points"])])
    return note


def _blocks(plan, cast):
    """Key every independently started vowel by its actual render dependencies."""
    events, _ = _nasal_runs(plan["events"])
    dynamics = _phrase_dynamics(events, plan.get("previewDynamics", {}))
    blocks = {}
    first = 0
    while first < len(events):
        head = events[first]
        track = head["track"]
        last = first
        while last + 1 < len(events) and events[last + 1].get("joinPrevious"):
            last += 1
        tail = events[last]
        following = events[last + 1] if last + 1 < len(events) else None
        final = not following or not _sound_touches(tail, following)
        # Labels and source spelling do not alter already resolved phones.
        notes = tuple((e["start"], e["end"], e["pitch"], tuple(e["phones"]),
                       bool(e["warning"]), e.get("nasalTarget"), bool(e.get("nasalContinuation")),
                       e.get("joinHalfFrames"), e.get("vowelFrame"), _curve_key(e.get("pitchCurve")))
                      for e in events[first:last+1])
        key = track, head["start"], tail["end"]
        envelope = _local_envelope(dynamics.get(first), head["start"], tail["end"])
        blocks[key] = (notes, cast[track], envelope,
                       plan.get("previewVowelLevel", {}).get(track, 0),
                       plan.get("previewVibrato", {}).get(track),
                       plan.get("previewBreath", {}).get(track) if final else None)
        first = last + 1
    return blocks


def _changes(before, after):
    # Union both timelines. Deleted and moved notes must clear their old PCM.
    dirty = sorted(key[1:] for key in before.keys() | after.keys()
                   if before.get(key) != after.get(key))
    merged = []
    for start, end in dirty:
        if merged and start <= merged[-1][1]:
            merged[-1] = merged[-1][0], max(end, merged[-1][1])
        else:
            merged.append((start, end))
    return merged


def _voice_plan(plan, track):
    """Keep absolute timing and every phrase dependency within one voice."""
    voice = dict(plan, events=[e for e in plan["events"] if e["track"] == track])
    for name in ("previewVowelLevel", "previewVibrato", "previewDynamics", "previewBreath"):
        if name in plan:
            voice[name] = {track: plan[name][track]} if track in plan[name] else {}
    return voice


def _windows(ranges):
    return [dict(startFrame=a, frameCount=b-a) for a, b in ranges]


class PreviewSession:
    """One trusted in-memory session for full, independent-attack previews."""

    def __init__(self, *, on_voice=None):
        self._on_voice = on_voice
        self._layout = self._blocks = self._pcm = None
        self._voices = {}

    def render(self, source, singers, *, vibrato=None, dynamics=None, breath=None, vowel_links=(),
               timed_ipa=False, vowel_level=None, nasal_links=()):
        cast = dict(singers)
        plan = _plan(source, list(cast), vowel_links=vowel_links, timed_ipa=timed_ipa,
                     vowel_level=vowel_level, nasal_links=nasal_links)
        plan.update(independentAttacks=True, previewVibrato=deepcopy(vibrato or {}),
                    previewDynamics=deepcopy(dynamics or {}), previewBreath=deepcopy(breath or {}))
        # Validate even if all controls belong to silent or non-final groups.
        for controls, limits in [
            (plan["previewVibrato"], {"rateHz":(3,8), "depthCents":(0,60)}),
            (plan["previewDynamics"], {"attackDb":(0,12), "releaseDb":(0,12)}),
            (plan["previewBreath"], {"durationMs":(20,400), "amount":(0,1)})]:
            for track, values in controls.items():
                if (track not in cast or set(values) != limits.keys()
                        or any(type(values[k]) not in (int,float) or not lo <= values[k] <= hi
                               for k,(lo,hi) in limits.items())):
                    raise ValueError("invalid preview control")
        if any(s not in ("warm", "bright") for s in cast.values()):
            raise ValueError("unknown preview singer")
        order = tuple(dict.fromkeys(e["track"] for e in plan["events"]))
        layout = plan["rate"], plan["frames"], tuple(cast), order
        blocks = _blocks(plan, cast)
        reset = layout != self._layout
        ranges = [(0, plan["frames"])] if reset else _changes(self._blocks, blocks)
        # Each window rebuilds the expression context. Bound repeated work on
        # heavily fragmented edits, including edits spanning silent gaps.
        if len(ranges) > 32:
            ranges = [(ranges[0][0], ranges[-1][1])]
        # A failed render cannot corrupt the last usable take.
        pcm = array("h") if reset else self._pcm[:]
        voices = {} if reset else self._voices.copy()
        voice_windows = {}
        if len(order) == 1:
            for start, end in ranges:
                pcm[start:end] = _render_frames(plan, cast, start, end-start)
            voice_windows[order[0]] = _windows(ranges)
            if ranges and self._on_voice:
                self._on_voice()
        else:
            # Copy only edited voices. Never subtract a rounded stem from PCM16.
            for track in order:
                if reset:
                    edits = ranges
                else:
                    before, after = ({k:v for k,v in state.items() if k[0] == track}
                                     for state in (self._blocks, blocks))
                    edits = _changes(before, after)
                    if len(edits) > 32:
                        edits = [(edits[0][0], edits[-1][1])]
                voice_windows[track] = _windows(edits)
                if not edits:
                    continue
                voice = _voice_plan(plan, track)
                samples = array("d") if reset else voices[track][:]
                for start, end in edits:
                    samples[start:end] = _render_mix(voice, cast, start, end-start)
                voices[track] = samples
                if self._on_voice:
                    self._on_voice()
            for start, end in ranges:
                mix = voices[order[0]][start:end]
                for track in order[1:]:
                    samples = voices[track]
                    for i in range(end-start):
                        mix[i] += samples[start+i]
                pcm[start:end] = _mix_pcm16(mix, len(order))
        report = dict(rate=plan["rate"], frames=plan["frames"], independentAttacks=True,
                      sourceSha256=hashlib.sha256(source).hexdigest(), singers=cast,
                      layoutReset=reset, renderedFrames=sum(b-a for a,b in ranges),
                      windows=_windows(ranges), voiceWindows=voice_windows)
        if "previewVowelLevel" in plan:
            report["vowelLevel"] = plan["previewVowelLevel"]
        if timed_ipa:
            # Bind the saved take to this report independently of WAV metadata.
            little = pcm
            if sys.byteorder == "big":
                little = pcm[:]
                little.byteswap()
            report["pcm16leSha256"] = hashlib.sha256(little).hexdigest()
            report["scoreClock"] = plan["scoreClock"]
            report["timedUnits"] = plan["timedUnits"]
            report["timedIpa"] = [_timed_note(row) for row in plan["events"]]
        if nasal_links:
            report["nasalLinks"] = [dict(track=row["track"], left=plan["events"][i-1]["note"],
                                         right=row["note"], startFrame=row["start"]-row["joinHalfFrames"],
                                         frameCount=row["joinHalfFrames"])
                                    for i,row in enumerate(plan["events"]) if row.get("nasalLink")]
        if vowel_links:
            report["vowelLinks"] = [
                dict(track=row["track"], left=plan["events"][i-1]["note"], right=row["note"],
                     requestedMs=row["vowelLinkMs"], startFrame=row["start"]-row["joinHalfFrames"],
                     frameCount=2*row["joinHalfFrames"],
                     vowelCenterLimited=row.get("vowelCenterLimited", False))
                for i, row in enumerate(plan["events"]) if "vowelLinkMs" in row]
        self._layout, self._blocks, self._pcm = layout, blocks, pcm
        self._voices = voices
        return pcm[:], report


def _bundled_resources(cast):
    """Identify the bundled Python source files actually selected by this process."""
    def digest(path):
        return hashlib.sha256(Path(path).read_bytes()).hexdigest()

    engine = digest(sys.modules["ostf_sdk._singing"].__file__)
    files = [__file__, sys.modules["ostf_sdk._offline_singing"].__file__,
             sys.modules["ostf_sdk._validation"].__file__]
    settings = hashlib.sha256("\n".join(map(digest, files)).encode()).hexdigest()
    profile = dict(format="offline-render-profile/1", engineId="preview-ipa/1",
                   engineSha256=engine, settingsId="timed-ipa/1." + settings)
    bindings = {}
    for track, name in cast.items():
        singer = dict(id=name, version="1",
                      sha256=hashlib.sha256((engine + "\n" + name).encode()).hexdigest())
        bindings[track] = dict(format="offline-singer/1", singer=singer, model=None, voicebank=None)
    return dict(renderProfile=profile, singerBindings=bindings)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("scores", type=Path, nargs="+")
    parser.add_argument("--tracks", nargs="+", default=["lead"])
    parser.add_argument("--timed-ipa", action="store_true")
    parser.add_argument("--vowel-level", nargs=2, action="append", default=[],
                        metavar=("TRACK", "AMOUNT"))
    parser.add_argument("--nasal-link", nargs=3, action="append", default=[],
                        metavar=("TRACK", "LEFT", "RIGHT"), help="carry a vowel into adjacent m/n")
    parser.add_argument("--vowel-link", nargs=4, action="append", default=[],
                        metavar=("TRACK", "LEFT", "RIGHT", "MS"))
    parser.add_argument("--singer", choices=["warm","bright"], default="warm")
    parser.add_argument("--track-singer", nargs=2, action="append", default=[],
                        metavar=("TRACK", "SINGER"), help="override --singer for one selected track")
    parser.add_argument("--request-id", type=UUID, help="host UUID for a single timed preview")
    parser.add_argument("--voice-progress", action="store_true", help="flush a line after each rendered voice")
    parser.add_argument("--bind-resources", action="store_true", help="identify bundled timed defaults")
    args = parser.parse_args()
    if args.bind_resources and (not args.timed_ipa or args.vowel_level or args.nasal_link or args.vowel_link):
        parser.error("--bind-resources requires --timed-ipa without optional expression controls")
    if args.request_id is not None and (len(args.scores) != 1 or not args.timed_ipa):
        parser.error("--request-id requires one score and --timed-ipa")
    if len(set(args.tracks)) != len(args.tracks):
        parser.error("duplicate track")
    cast = dict.fromkeys(args.tracks, args.singer)
    if len(dict(args.track_singer)) != len(args.track_singer):
        parser.error("duplicate --track-singer track")
    for track, singer in args.track_singer:
        if track not in cast or singer not in ("warm", "bright"):
            parser.error("--track-singer requires a selected track and warm or bright")
        cast[track] = singer
    progress = (lambda: print("voice-complete", flush=True)) if args.voice_progress else None
    session = PreviewSession(on_voice=progress)
    try:
        links = [(track, left, right, float(ms)) for track, left, right, ms in args.vowel_link]
        levels = {track:float(value) for track,value in args.vowel_level}
        if len(levels) != len(args.vowel_level):
            parser.error("duplicate --vowel-level track")
    except ValueError:
        parser.error("vowel links and levels require numeric values")
    resources = _bundled_resources(cast) if args.bind_resources else {}
    args.output.mkdir(parents=True, exist_ok=False)
    for i, path in enumerate(args.scores):
        try:
            pcm, report = session.render(path.read_bytes(), cast,
                                         vowel_links=links, timed_ipa=args.timed_ipa, vowel_level=levels, nasal_links=args.nasal_link)
        except ValueError as error:
            parser.error(str(error))
        if sys.byteorder == "big":
            pcm.byteswap()
        with wave.open(str(args.output/f"{i:03}.wav"),"wb") as wav:
            wav.setparams((1,2,report["rate"],len(pcm),"NONE","NONE"))
            wav.writeframes(pcm.tobytes())
        if args.request_id is not None:
            report["requestId"] = str(args.request_id)
        report.update(resources)
        (args.output/f"{i:03}.json").write_text(json.dumps(report,indent=2),"utf8")
        print(i,report["renderedFrames"],report["windows"])


if __name__ == "__main__":
    main()
