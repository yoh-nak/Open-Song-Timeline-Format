"""Wire a trusted C++ demo executable to one worker. No shell or shared files."""
import argparse
import json
from pathlib import Path
import subprocess
import sys


def _json_source(path):
    """Use the same byte protocol as an external host before launching C++."""
    from io import BytesIO
    import struct
    from . import conversion_worker
    header = b'{"v":1,"op":"identifyJson"}'
    with Path(path).open("rb") as f:
        data = f.read(conversion_worker.LIMIT + 1)
    request = struct.pack(">II", len(header), len(data)) + header + data
    reply = BytesIO()
    conversion_worker.serve(BytesIO(request), reply)
    reply.seek(0)
    status, length, size = struct.unpack(">III", reply.read(12))
    meta = json.loads(reply.read(length))
    if size or reply.read(1) or meta.get("status") != conversion_worker.STATUS[status]:
        raise ValueError("invalid identification response")
    return status, meta


def _snapshot_object(value):
    from . import SdkError
    from ._json import parse_json
    try:
        parse_json(value.encode("utf-8"))
        result = json.loads(value)
    except (SdkError, ValueError) as exc:
        raise argparse.ArgumentTypeError("Expected JSON with unique keys") from exc
    if not isinstance(result, dict):
        raise argparse.ArgumentTypeError("Expected a snapshot object")
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("client", type=Path)
    parser.add_argument("file", nargs="?")
    parser.add_argument("source", nargs="?", help="Source ID or auto-json for MIDI notes, events or arrangement")
    parser.add_argument("target", nargs="?", help="Target ID or notationParts for read-only discovery")
    parser.add_argument("--track", action="append")
    parser.add_argument("--voice", action="append")
    parser.add_argument("--voices-v1", action="store_true")
    parser.add_argument("--parts", choices=["all", "lead", "chorus"])
    parser.add_argument("--primary-track")
    parser.add_argument("--vocal-track-snapshot", type=_snapshot_object, help="JSON live track names and vocal membership with sourceSha256 (Core) or packageSha256 (OSTFP)")
    parser.add_argument("--performance-plan", help="Flatten an ordered finite plan with --parts.")
    parser.add_argument("--comp", nargs=2, action="append", metavar=("GROUP", "COMP"),
                        help="Select a saved comp output for voices, SMF or --score-daw.")
    parser.add_argument("--fixed-trigger-lyrics", action="store_true",
                        help="With --active-lyrics, reserve trigger lyric positions without singing triggers.")
    parser.add_argument("--disabled-clip-lyrics", action="store_true",
                        help="With --active-lyrics, preserve link order across disabled clips.")
    parser.add_argument("--active-lyrics", action="store_true",
                        help="With --parts, filter disabled notes within lyric alignments.")
    parser.add_argument("--normalize-audio", action="store_true")
    parser.add_argument("--resolve-audio-loops", action="store_true")
    parser.add_argument("--resolve-clip-timing", action="store_true")
    parser.add_argument("--resolve-notes", action="store_true")
    parser.add_argument("--split-branch-note-windows", action="store_true")
    parser.add_argument("--split-inline-note-windows", action="store_true")
    parser.add_argument("--linearize-mixed-pan", action="store_true")
    parser.add_argument("--linearize-local-pan", action="store_true")
    parser.add_argument("--extend-automation-tail", action="store_true")
    parser.add_argument("--gain-automation", action="store_true")
    parser.add_argument("--resolve-lane-automation", action="store_true")
    parser.add_argument("--render-volume-automation", action="store_true")
    parser.add_argument("--render-clip", action="append", help="one JSON edit object per clip")
    parser.add_argument("--overlap", choices=["reject", "fifo", "retrigger"])
    parser.add_argument("--omit-channel-mode", action="store_true")
    parser.add_argument("--max-parts", type=int)
    parser.add_argument("--max-notes", type=int)
    parser.add_argument("--max-controls", type=int)
    parser.add_argument("--drum-channel", type=int, action="append")
    parser.add_argument("--drum-mapping", choices=("gm1", "custom"))
    parser.add_argument("--end-tick", type=int, help="Extend SMF end-of-track to this absolute score tick.")
    parser.add_argument("--include-event-ends", action="store_true", help="Include score placements and event ends for SMF, voices-v1 or score-daw-v1.")
    parser.add_argument("--running-status", action="store_true", help="Omit repeated channel status bytes in SMF score export.")
    parser.add_argument("--track-only", action="store_true", help="Export one SMF 1 track without a conductor.")
    parser.add_argument("--keep-empty-tracks", action="store_true")
    parser.add_argument("--allow-empty-performance", action="store_true",
                        help="Permit SMF export without channel events, e.g. a tempo map.")
    parser.add_argument("--default-channel", type=int)
    parser.add_argument("--chord-part", action="append", help="Repeat with each part ID to rebuild the marker track.")
    parser.add_argument("--multi-channel-chords", action="store_true",
                        help="Allow equal-duration marker attacks across channels on the named track.")
    parser.add_argument("--chord-marker-track", help="Exact name of a track with note-aligned chord markers.")
    parser.add_argument("--meter-bytes", nargs=2, type=int, metavar=("CLOCKS", "THIRTY_SECONDS"))
    parser.add_argument("--note-loop", action="append", nargs=2, metavar=("CLIP_ID", "TICKS"))
    parser.add_argument("--split-warp-markers", action="store_true")
    parser.add_argument("--audio-layout-snapshot", type=_snapshot_object, help="JSON audioLayoutSnapshot from production import")
    parser.add_argument("--warp-snapshot", type=_snapshot_object, help="JSON warpSnapshot from production import")
    parser.add_argument("--audio-loop-snapshot", type=_snapshot_object,
                        help="JSON audioLoopSnapshot returned on DAWproject import")
    parser.add_argument("--note-loop-snapshot", type=_snapshot_object,
                        help="JSON noteLoopSnapshot returned on DAWproject import")
    parser.add_argument("--resolve-note-loops", action="store_true")
    parser.add_argument("--mix-snapshot", type=_snapshot_object, help="Static DAWproject mix as JSON bound to the input SHA-256.")
    parser.add_argument("--channel", nargs=2, action="append", metavar=("TRACK_ID", "CHANNEL"))
    parser.add_argument("--large-media", action="store_true")
    parser.add_argument("--project-id")
    parser.add_argument("--project-title")
    parser.add_argument("--pad-to-bar", action="store_true")
    parser.add_argument("--sync-note-pitches", action="store_true")
    parser.add_argument("--sync-note-timing", action="store_true")
    parser.add_argument("--sync-note-set", action="store_true")
    parser.add_argument("--sync-lyrics", action="store_true")
    parser.add_argument("--adopted-part", type=_snapshot_object,
                        help="JSON written part, bound tracks, revision and exact score digest.")
    parser.add_argument("--display-snapshot", type=_snapshot_object,
                        help="ChordPro JSON replacement for the selected document's displayed phrases")
    parser.add_argument("--document-id")
    parser.add_argument("--lyric-source", choices=["units", "phrases", "readings"])
    parser.add_argument("--phrase-unit", nargs=2, action="append", metavar=("UNIT_ID", "TEXT"))
    parser.add_argument("--fallback-bpm", type=int)
    parser.add_argument("--chord-reference", choices=("concert", "written"))
    daw = parser.add_mutually_exclusive_group()
    daw.add_argument("--score-daw", action="store_true")
    daw.add_argument("--production-daw", action="store_true")
    parser.add_argument("--zero-gain-at-minus-100-db", action="store_true",
                        help="Reserve the -100 dB mixer floor for linear zero on production DAW routes.")
    parser.add_argument("--allow-note-only", action="store_true",
                        help="Allow a production session with notes and mixer but no recordings.")
    parser.add_argument("--render-regions", action="store_true")
    parser.add_argument("--silence-muted-prints", action="store_true",
                        help="With --render-regions, write silence for muted prints only. Shared sources may remain.")
    parser.add_argument("--ppq", type=int)
    parser.add_argument("--velocity", type=int)
    parser.add_argument("--accept-loss", action="store_true")
    args = parser.parse_args()
    command = [str(args.client.resolve(strict=True))]
    flags = ["--large-media"] if args.large_media else []
    command.extend(flags)
    if args.target == "notationParts":
        if not args.file or not args.source or args.accept_loss or (args.track and len(args.track) != 1):
            parser.error("notationParts takes one source and at most one --track, without --accept-loss")
        fields = dict(source=args.source)
        if args.track:
            fields["trackId"] = args.track[0]
        command.extend([args.file, json.dumps(fields)[1:], "--notation-parts"])
    elif args.file:
        if not args.source or not args.target:
            parser.error("specify source and target")
        if args.large_media:
            from ._media_limits import limits
            if Path(args.file).stat().st_size > limits(args.source, args.target)[0]:
                print(json.dumps(dict(v=1, status="limit", error=dict(code="FRAME", path="/"))), file=sys.stderr)
                return 7
        fields = dict(source=args.source, target=args.target)
        if args.source == "auto-json":
            status, identified = _json_source(args.file)
            if status:
                print(json.dumps(identified), file=sys.stderr)
                return status
            fields.update(source=identified["source"], identifiedSha256=identified["sourceSha256"])
        if args.track:
            fields["trackIds"] = args.track
        if args.velocity is not None:
            fields["options"] = dict(missingVelocity=args.velocity)
        if args.performance_plan is not None and (not args.parts or args.comp):
            parser.error("--performance-plan requires --parts and excludes --comp")
        if args.comp:
            if not (args.parts or args.score_daw or args.target in ("smf@0", "smf@1")):
                parser.error("--comp requires --parts, --score-daw or SMF export")
            if len(dict(args.comp)) != len(args.comp):
                parser.error("--comp requires distinct group IDs")
        if args.fixed_trigger_lyrics and not args.active_lyrics:
            parser.error("--fixed-trigger-lyrics requires --active-lyrics")
        if args.disabled_clip_lyrics and not args.active_lyrics:
            parser.error("--disabled-clip-lyrics requires --active-lyrics")
        if args.active_lyrics and not args.parts:
            parser.error("--active-lyrics requires --parts")
        if args.vocal_track_snapshot is not None and not args.parts:
            parser.error("--vocal-track-snapshot requires --parts")
        if args.primary_track and not args.parts:
            parser.error("--primary-track requires --parts")
        if args.voice or args.voices_v1 or args.parts:
            if args.velocity is not None:
                parser.error("velocity is for DAWproject notes only")
            fields["options"] = dict(profile="voices-v1")
            if args.parts:
                fields["options"]["parts"] = args.parts
            if args.performance_plan is not None:
                fields["options"]["performancePlanId"] = args.performance_plan
            if args.fixed_trigger_lyrics:
                fields["options"]["fixedTriggerLyrics"] = True
            if args.disabled_clip_lyrics:
                fields["options"]["disabledClipLyrics"] = True
            if args.active_lyrics:
                fields["options"]["activeLyrics"] = True
            if args.vocal_track_snapshot is not None:
                fields["options"]["vocalTrackSnapshot"] = args.vocal_track_snapshot
            if args.primary_track:
                fields["options"]["primaryTrackId"] = args.primary_track
            if args.voice:
                fields["options"]["voiceIds"] = args.voice
        if args.adopted_part is not None:
            fields.setdefault("options", {})["adoptedPart"] = args.adopted_part
        if args.display_snapshot is not None:
            fields.setdefault("options", {})["displaySnapshot"] = args.display_snapshot
        if args.document_id is not None:
            fields.setdefault("options", {})["documentId"] = args.document_id
        if args.lyric_source:
            fields.setdefault("options", {})["lyricSource"] = args.lyric_source
        if args.phrase_unit:
            if args.lyric_source != "phrases" or len(dict(args.phrase_unit)) != len(args.phrase_unit):
                parser.error("--phrase-unit requires --lyric-source phrases and distinct unit IDs")
            fields.setdefault("options", {})["phraseUnits"] = dict(args.phrase_unit)
        if args.sync_lyrics:
            fields.setdefault("options", {})["syncLyrics"] = True
        if args.sync_note_set:
            fields.setdefault("options", {})["syncNoteSet"] = True
        if args.sync_note_timing:
            fields.setdefault("options", {})["syncNoteTiming"] = True
        if args.sync_note_pitches:
            fields.setdefault("options", {})["syncNotePitches"] = True
        if args.chord_reference is not None:
            fields.setdefault("options", {})["chordReference"] = args.chord_reference
        if args.fallback_bpm is not None:
            fields.setdefault("options", {})["fallbackBpm"] = args.fallback_bpm
        if args.split_warp_markers:
            fields.setdefault("options", {})["splitWarpMarkers"] = True
        if args.audio_layout_snapshot is not None:
            fields.setdefault("options", {})["audioLayoutSnapshot"] = args.audio_layout_snapshot
        if args.warp_snapshot is not None:
            fields.setdefault("options", {})["warpSnapshot"] = args.warp_snapshot
        if args.audio_loop_snapshot is not None:
            fields.setdefault("options", {})["audioLoopSnapshot"] = args.audio_loop_snapshot
        if args.note_loop_snapshot is not None:
            fields.setdefault("options", {})["noteLoopSnapshot"] = args.note_loop_snapshot
        if args.note_loop:
            if len(dict(args.note_loop)) != len(args.note_loop):
                parser.error("--note-loop requires distinct clip IDs")
            try:
                periods = {key: int(value) for key, value in args.note_loop}
            except ValueError:
                parser.error("--note-loop requires integer periods")
            fields.setdefault("options", {})["noteLoopTicks"] = periods
        if args.resolve_note_loops:
            fields.setdefault("options", {})["resolveNoteLoops"] = True
        if args.mix_snapshot is not None:
            fields.setdefault("options", {})["mixSnapshot"] = args.mix_snapshot
        if args.production_daw:
            fields.setdefault("options", {})["profile"] = "production-daw-v1"
        if args.score_daw:
            fields.setdefault("options", {})["profile"] = "score-daw-v1"
        if args.silence_muted_prints:
            fields.setdefault("options", {})["silenceMutedPrints"] = True
        if args.zero_gain_at_minus_100_db:
            fields.setdefault("options", {})["zeroGainAtMinus100Db"] = True
        if args.allow_note_only:
            fields.setdefault("options", {})["allowNoteOnly"] = True
        if args.render_regions:
            fields.setdefault("options", {})["renderRegions"] = True
        if args.ppq is not None:
            fields.setdefault("options", {})["ppq"] = args.ppq
        if args.pad_to_bar:
            fields.setdefault("options", {})["padToBar"] = True
        if args.project_title is not None:
            fields.setdefault("options", {})["title"] = args.project_title
        if args.project_id:
            fields.setdefault("options", {})["projectId"] = args.project_id
        if args.render_clip:
            from ._json import parse_json
            # Validate duplicates and limits, then keep JSON integers for index and frame fields.
            for item in args.render_clip:
                parse_json(item.encode())
            fields.setdefault("options", {})["renderClips"] = [json.loads(item) for item in args.render_clip]
        if args.split_inline_note_windows:
            fields.setdefault("options", {})["splitInlineNoteWindows"] = True
        if args.split_branch_note_windows:
            fields.setdefault("options", {})["splitBranchNoteWindows"] = True
        if args.resolve_notes:
            fields.setdefault("options", {})["resolveNotes"] = True
        if args.render_volume_automation:
            fields.setdefault("options", {})["renderVolumeAutomation"] = True
        if args.linearize_local_pan:
            fields.setdefault("options", {})["linearizeLocalPan"] = True
        if args.linearize_mixed_pan:
            fields.setdefault("options", {})["linearizeMixedPan"] = True
        if args.extend_automation_tail:
            fields.setdefault("options", {})["extendAutomationTail"] = True
        if args.gain_automation:
            fields.setdefault("options", {})["gainAutomation"] = True
        if args.resolve_lane_automation:
            fields.setdefault("options", {})["resolveLaneAutomation"] = True
        if args.resolve_clip_timing:
            fields.setdefault("options", {})["resolveClipTiming"] = True
        if args.resolve_audio_loops:
            fields.setdefault("options", {})["resolveAudioLoops"] = True
        if args.normalize_audio or (args.resolve_audio_loops and not args.production_daw):
            fields.setdefault("options", {})["normalizeAudio"] = True
        if args.omit_channel_mode:
            fields.setdefault("options", {})["omitChannelMode"] = True
        for key, value in (("maxParts", args.max_parts), ("maxNotes", args.max_notes),
                           ("maxControls", args.max_controls)):
            if value is not None:
                fields.setdefault("options", {})[key] = value
        if args.overlap:
            fields.setdefault("options", {})["overlap"] = args.overlap
        if args.allow_empty_performance:
            fields.setdefault("options", {})["allowEmptyPerformance"] = True
        if args.running_status:
            fields.setdefault("options", {})["runningStatus"] = True
        if args.comp:
            fields.setdefault("options", {})["compSelections"] = dict(args.comp)
        if args.include_event_ends:
            fields.setdefault("options", {})["includeEventEnds"] = True
        if args.end_tick is not None:
            fields.setdefault("options", {})["endTick"] = args.end_tick
        if args.track_only:
            fields.setdefault("options", {})["trackOnly"] = True
        if args.keep_empty_tracks:
            fields.setdefault("options", {})["keepEmptyTracks"] = True
        if args.meter_bytes is not None:
            fields.setdefault("options", {})["meterBytes"] = args.meter_bytes
        if args.chord_part is not None:
            fields.setdefault("options", {})["chordPartIds"] = args.chord_part
        if args.multi_channel_chords:
            fields.setdefault("options", {})["multiChannelChords"] = True
        if args.chord_marker_track is not None:
            fields.setdefault("options", {})["chordMarkerTrack"] = args.chord_marker_track
        if args.default_channel is not None:
            fields.setdefault("options", {})["defaultChannel"] = args.default_channel
        if args.channel:
            if len(dict(args.channel)) != len(args.channel):
                parser.error("--channel requires distinct track IDs")
            try:
                mapping = {key: int(ch) for key, ch in args.channel}
            except ValueError:
                parser.error("--channel requires integer MIDI channels")
            fields.setdefault("options", {})["channels"] = mapping
        if args.drum_mapping:
            fields.setdefault("options", {})["drumMapping"] = args.drum_mapping
        if args.drum_channel:
            fields.setdefault("options", {})["drumChannels"] = args.drum_channel
        command.extend([args.file, json.dumps(fields)[1:]])
        if args.accept_loss:
            command.append("--accept-loss")
    with subprocess.Popen([sys.executable, "-m", "ostf_sdk.conversion_worker", *flags],
                          stdin=subprocess.PIPE, stdout=subprocess.PIPE) as worker:
        try:
            with subprocess.Popen(command, stdin=worker.stdout, stdout=worker.stdin) as client:
                worker.stdin.close()
                worker.stdout.close()
                try:
                    status = client.wait(timeout=90)
                finally:
                    if client.poll() is None:
                        client.kill()
            return status or worker.wait(timeout=5)
        finally:
            if worker.poll() is None:
                worker.kill()


if __name__ == "__main__":
    raise SystemExit(main())
