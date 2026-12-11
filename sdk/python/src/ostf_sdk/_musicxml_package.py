"""Bounded OSTFP scope, recording and rebinding helpers for MusicXML edits."""

from hashlib import sha256
from io import BytesIO
import json
from wave import Error as WaveError, open as open_wave

from . import ByteSequence
from ._musicxml import TempoError
from ._package import OstfpInspection, _prepare_ostfp_score_members, open_project
from ._zip import OstfpLimits, _write_stored_ostfp


LIMITS = OstfpLimits(max_archive_bytes=16 * 1024 * 1024, max_expanded_bytes=16 * 1024 * 1024, max_members=256)
MANIFEST_FIELDS = {"packageFormat", "packageVersion", "projectId", "title", "score", "documents", "assets", "bindings"}
CORE_REVIEW_FIELDS = {"document", "extensions", "generation", "interchange", "provenance"}
ROUTING_FIELDS = {"profile", "profileVersion", "score", "channels", "notes"}
EMPTY_ROUTING_FIELDS = {"assets", "automation", "devices", "audioRegions", "audioTakeGroups", "sidechainConnections"}


def inspect_package_scope(project, score_bytes, *, native_region_review=False):
    manifest = json.loads(project.read_member("manifest.json").copy_bytes())
    if manifest.keys() - MANIFEST_FIELDS:
        raise TempoError("package-review", "Manifest history, external assets or extension metadata require separate review.")
    if CORE_REVIEW_FIELDS.intersection(json.loads(score_bytes)):
        raise TempoError("score-review", "Core revision identities, provenance or extensions require separate review.")
    documents = manifest["documents"]
    paths = {"mimetype", "manifest.json", project.score_path}
    paths.update(item["path"] for item in documents)
    paths.update(item["path"] for item in manifest["assets"])
    if set(project.member_paths) != paths:
        raise TempoError("package-review", "Undeclared ZIP members require separate review.")
    if len(documents) > 1 or any(item["role"] != "productionSession" for item in documents):
        raise TempoError("companion-review", "Only one routing-only Production Session companion can be rebound.")
    production = None
    if documents:
        production = json.loads(project.read_member(documents[0]["path"]).copy_bytes())
        allowed_state = {"assets", "audioRegions"} if native_region_review else set()
        if (
            production.keys() - ROUTING_FIELDS - EMPTY_ROUTING_FIELDS
            or any(production.get(key, []) != [] for key in EMPTY_ROUTING_FIELDS - allowed_state)
            or production["score"].keys() - {"formatVersion", "sha256"}
            or any(channel["deviceIds"] or (channel["kind"] == "audioTrack" and not native_region_review)
                   for channel in production["channels"])
            or project.production_routing is None
            or project.production_routing.issues
        ):
            raise TempoError("companion-review", "Production contains audio placement, time-dependent state or other bindings.")
    return documents, production


def open_tempo_project(package, limits):
    project = open_project(package, limits)
    if not isinstance(project, OstfpInspection) or project.score.version != "6.0.0":
        raise TempoError("unsupported-package", "Use an OSTFP 2.0 project containing OSTF Core 6.0.")
    return project


def rebuild_tempo_package(project, revised, limits):
    """Rebind and reopen the output after the caller has checked edit scope."""
    score = ByteSequence.capture(revised, limits.max_expanded_bytes)
    manifest, score, members, _ = _prepare_ostfp_score_members(project, score, limits)
    candidate = _write_stored_ostfp(
        project.score_path, project.read_member("mimetype"), manifest, score, members, limits,
    ).copy_bytes()
    reopened = open_project(candidate, limits)
    if not isinstance(reopened, OstfpInspection) or reopened.score.original.copy_bytes() != revised:
        raise TempoError("candidate-mismatch", "The reopened OSTFP does not contain the staged score.")
    return candidate


def resolve_recording(project, path, region, asset, waves):
    if (region["playbackMode"] != "native" or region.get("pitchPolicy") is not None
            or any(region.get(key, 0) for key in ("fadeInTicks", "fadeOutTicks"))
            or region["mute"] or region["sourceAssetId"] != asset["id"] or asset["purpose"] != "audioSource"):
        raise TempoError("companion-review", "The recording must be unmuted native audio without fades or pitch policy.")
    clocks = [region[key] for key in ("startTick", "durationTicks", "sourceStartFrame", "sourceFrameCount")]
    if any(type(value) not in (int, float) or int(value) != value or value < 0 for value in clocks):
        raise TempoError("companion-review", "The recording requires nonnegative integral ticks and frames.")
    start_tick, duration, start_frame, frame_count = map(int, clocks)
    if not duration or not frame_count:
        raise TempoError("companion-review", "The recording must have a nonempty tick and source-frame window.")

    if asset["id"] not in waves:
        waves[asset["id"]] = read_recording_wave(project, path, asset)
    rate, frames, audio_sha256 = waves[asset["id"]]
    if start_frame + frame_count > frames:
        raise TempoError("recording-wave", "The recording's declared window exceeds the available WAVE samples.")
    return region["id"], rate, audio_sha256, start_tick, duration, start_frame, frame_count


def read_recording_wave(project, path, asset):
    audio = project.resolve_resource(path, "productionAsset", asset["id"]).copy_bytes()
    try:
        with open_wave(BytesIO(audio), "rb") as wav:
            rate, frames, channels = wav.getframerate(), wav.getnframes(), wav.getnchannels()
            payload_size = len(wav.readframes(frames))
            expected_size = frames * wav.getsampwidth() * channels
    except (WaveError, EOFError) as error:
        raise TempoError("recording-wave", "The recording asset could not be read as PCM WAVE.") from error
    if ((rate, frames, channels) != (asset["sampleRateHz"], asset["frameCount"], asset["audioChannels"])
            or payload_size != expected_size):
        raise TempoError("recording-wave", "WAVE metadata or available samples differ from the declared recording.")
    return rate, frames, sha256(audio).hexdigest()
