"""Test fixture: stop after reading a valid worker request, before rendering."""
import argparse
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cast_worker


render_group = cast_worker.render_group


def exit_before_reply(msg, *args, **kwargs):
    if options.exit_on_render and "preflight" in msg:
        return render_group(msg, *args, **kwargs)
    if options.exit_ticket is not None and msg["ticket"] != options.exit_ticket:
        return render_group(msg, *args, **kwargs)
    if options.stall_ticket is not None and msg["ticket"] != options.stall_ticket:
        return render_group(msg, *args, **kwargs)
    if options.stall_render or options.stall_ticket is not None:
        print("holding render", msg["ticket"], file=sys.stderr, flush=True)
        time.sleep(60)
    raise SystemExit(23)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--pin-profile", action="store_true")
    parser.add_argument("--preflight", action="store_true")
    parser.add_argument("--state-reuse", action="store_true")
    parser.add_argument("--event-plan", action="store_true")
    parser.add_argument("--bank", nargs=3, action="append", default=[])
    parser.add_argument("--exit-on-render", action="store_true")
    parser.add_argument("--stall-render", action="store_true")
    parser.add_argument("--stall-ticket", type=int)
    parser.add_argument("--exit-ticket", type=int)
    parser.add_argument("--smooth-pickup-s", action="store_const", const="smooth", default=False)
    parser.add_argument("--hold-before-commit", action="store_true")
    parser.add_argument("--count-renders", action="store_true")
    parser.add_argument("--trace-cost", action="store_true")
    parser.add_argument("--trace-archive", nargs=2)
    options = parser.parse_args()
    if options.count_renders:
        import json
        import negotiate
        exchange = negotiate.exchange
        renders = []
        mixed_frames = []
        if options.trace_cost:
            mix = negotiate._mix_pcm
            import cast_fallback
            decoded = []
            decode = cast_fallback._decode_stored

            def counted_decode(encoded):
                pcm = decode(encoded)
                decoded.append(len(pcm))
                return pcm

            cast_fallback._decode_stored = counted_decode
            project_reads = []
            project_digest = cast_worker._project_digest

            def measured_digest(stream):
                project_reads.append(0)

                class Reader:
                    def readinto(self, target):
                        size = stream.readinto(target)
                        project_reads[-1] += size
                        return size

                return project_digest(Reader())

            cast_worker._project_digest = measured_digest

            def counted_mix(plan, results):
                mixed_frames.append(plan["pcm"]["frameCount"])
                return mix(plan, results)

            negotiate._mix_pcm = counted_mix

        def counted(command, message):
            if message.get("operation") != "capabilities":
                renders.append(message["voice"]["id"])
            return exchange(command, message)

        def trace(msg, *args, **kwargs):
            renders.clear()
            mixed_frames.clear()
            if options.trace_cost:
                decoded.clear()
                project_reads.clear()
                had_bundle = args[5] is not None and args[5].bundle is not None
            try:
                return render_group(msg, *args, **kwargs)
            finally:
                row = dict(ticket=msg["ticket"], renders=renders)
                if options.trace_cost:
                    # serve passes routes, region cache, fallback, absent, hybrid, hybrid cache.
                    # Count PCM retained in the live hybrid entries, not reader JSON or checkpoints.
                    cache = args[5]
                    entries = cache.entries._entries if cache and cache.entries else {}
                    row.update(hadBundle=had_bundle, projectReads=project_reads, archiveDecodes=len(decoded), decodedBytes=sum(decoded),
                               cachedBundleBytes=(len(cache.bundle[1]) + sum(map(len, cache.bundle[3]))
                                                  if cache and cache.bundle else 0))
                    row.update(mixedFrames=sum(mixed_frames), liveFrames={
                        voice: len(item[1]) // 2 for voice, (item, _) in entries.items()})
                print(json.dumps(row), file=sys.stderr, flush=True)

        negotiate.exchange = counted
        cast_worker.render_group = trace
    elif options.hold_before_commit:
        original = cast_worker.render_score_region

        def hold_region(*args, **kwargs):
            result = original(*args, **kwargs)
            pending = kwargs["cache"]
            if not pending.results or pending._read():
                raise RuntimeError("unexpected cache publication")
            print("region ready", file=sys.stderr, flush=True)
            if sys.stdin.buffer.readline() != b"resume\n":
                raise RuntimeError("expected resume")
            return result

        cast_worker.render_score_region = hold_region
    else:
        cast_worker.render_group = exit_before_reply
    absent = {}
    routes = cast_worker.registry(options.bank, absent if options.trace_archive else None)
    cast_worker.serve(routes, absent=absent, pin_profile=True,
                      fallback=options.trace_archive, hybrid=bool(options.trace_archive),
                      reuse_hybrid=bool(options.trace_archive),
                      event_plan=True, preflight=True, state_reuse=options.state_reuse,
                      anchor_pickup_s=options.smooth_pickup_s)
