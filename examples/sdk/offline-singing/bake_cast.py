"""Bake a pinned worker take locally. Approval belongs to the receiving host."""
import argparse
import json
from hashlib import sha256
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cast_worker import EVENT_PLAN, cast_review, configure_routes, registry, render_profile
from cast_routes import _unique, resolve_cast
from cast_fallback import _encode, _render_archive


def bake(path, source, saved, banks, *, nasal_links=False, pickup=False, preview=None):
    options = resolve_cast(source, saved, registry(banks))
    profile = render_profile(nasal_links, pickup)
    configure_routes(options, nasal_links, pickup)
    edits = _encode(dict(renderProfile=profile))
    settings = {}
    receipt = None
    if preview is not None:
        from boundaries import frame_boundaries
        state = json.loads(preview.decode("utf8"), object_pairs_hook=_unique)
        pitch = state["format"] == "offline-cast-state/5"
        reviewed = pitch or state["format"] == "offline-cast-state/4"
        if (not (reviewed or state["format"] == "offline-cast-state/3") or state["renderProfile"] != profile
                or state["cast"] != json.loads(saved.decode("utf8"), object_pairs_hook=_unique)):
            raise ValueError("preview profile or cast mismatch")
        fields = ("voiceId", "left", "right", "fromFrame", "toFrame")
        edges = state["boundaryMoves"]
        event_plan = None if edges is None else dict(format=EVENT_PLAN)
        settings = dict(pitch_plan=True)
        if edges:
            moves = [{k: row[k] for k in fields} for row in edges]
            plan = dict(sourceSha256=state["cast"]["sourceSha256"], rateHz=48000, moves=moves)
            _, offsets = frame_boundaries(source, plan, tolerance_frames=0)
            if offsets != edges:
                raise ValueError("preview timing mismatch")
            settings["frame_moves"] = plan
            event_plan["moves"] = moves
        elif not reviewed:
            raise ValueError("missing preview moves")
        if pitch:
            receipt = state["pitchReceipt"]
            if event_plan is None or not isinstance(receipt, dict):
                raise ValueError("missing pitch preview")
            event_plan["pitchEdit"] = settings["pitch_edit"] = state["pitchEdit"]
        if reviewed:
            policies = state["languagePolicies"]
            digest = state["castReview"]["reviewSha256"]
            if state["castReview"] != cast_review(state["cast"], profile, event_plan, digest, policies):
                raise ValueError("stale cast review")
            settings.update(language_policies=policies, reviewed_sha256=digest)
        edits = preview
    data = _render_archive(source, saved, options, True, edits, settings, expected_pitch=receipt)
    if render_profile(nasal_links, pickup) != profile:
        raise ValueError("engine changed during archive render")
    with path.open("xb") as out:
        out.write(data)
    return sha256(data).hexdigest()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("score", "cast", "project"):
        parser.add_argument(name, type=Path)
    parser.add_argument("--bank", nargs=3, action="append", default=[], metavar=("ALIAS", "PATH", "SHA256"))
    parser.add_argument("--nasal-links", action="store_true")
    parser.add_argument("--preview-state", type=Path, help=argparse.SUPPRESS)
    clock = parser.add_mutually_exclusive_group()
    clock.add_argument("--smooth-pickup-s", dest="pickup", action="store_const", const="smooth")
    clock.add_argument("--anchor-pickup-s", dest="pickup", action="store_true")
    args = parser.parse_args()
    print(bake(args.project, args.score.read_bytes(), args.cast.read_bytes(),
               [(alias, Path(path), pin) for alias, path, pin in args.bank],
               nasal_links=args.nasal_links, pickup=args.pickup,
               preview=args.preview_state.read_bytes() if args.preview_state else None))
