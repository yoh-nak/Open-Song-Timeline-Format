# SPDX-License-Identifier: MIT
"""Replay reviewed frozen-track receiver decisions and their saved audio."""

from argparse import ArgumentParser
from base64 import b64decode
from importlib import import_module
import json
from pathlib import Path, PureWindowsPath
import re
import wave

from ostf_sdk import SDK_VERSION, SdkError

receiver = import_module("open-frozen-tracks")
audio = import_module("check-instrument-preset-map-audio")
mix = import_module("check-frozen-track-replay")
normalize_media = import_module("musicxml-playback.check_notation_daw_playback").exact_float32_pcm24
digest = receiver.fallback.digest
read = receiver.read_bounded
REASONS = {
    "selected": "explicit-retained-selection",
    "refused": "native-state-refused",
    "readback": "native-state-readback-mismatch",
    "audition": "native-audition-mismatch",
}


def check_retained_rpp(data, routes):
    for index, track in enumerate(mix.check_reaper_mixer(data, routes), 1):
        media = re.findall(r'^        FILE "([^"]+)"', track, re.M)
        if (len(media) != 1 or PureWindowsPath(media[0]).name != f"media-{index}.wav"
                or track.count("    <ITEM\n") != 1 or "    <FXCHAIN" in track
                or "      <SOURCE WAVE\n" not in track or "      POSITION 0\n" not in track):
            raise ValueError("The saved project does not use the selected retained WAV.")


def check_retained_transit(data, routes, tracks):
    project = mix.check_transit_mixer(data, routes, ["Audio", "Audio"], [row["trackId"] for row in tracks])
    sources = {row["id"]: row for row in project["sources"]}
    if len(project["sources"]) != len(sources) or len(sources) != len(tracks):
        raise ValueError("The saved project does not contain one media source per retained track.")
    for track, route in zip(project["tracks"][:len(tracks)], tracks, strict=True):
        clip = mix.transit_fixture_clip(track)
        media = clip["content"]["Audio"]
        source = sources.pop(media["source"])
        if (media["offset"] != 0 or source["path"] != f'Audio Files/{route["trackId"]}.wav'
                or (source["frames"], source["sample_rate"], source["channels"]) != (audio.FRAMES, audio.RATE, 2)):
            raise ValueError("The Transit clip does not refer to the selected retained WAV and frame range.")


def verify(root, expected_manifest, retained=None):
    files = {}

    def capture(name, limit=receiver.MAX_MAP):
        payload = read(root / name, limit)
        files[name] = payload
        return payload

    manifest_bytes = capture("suite.json")
    if digest(manifest_bytes) != expected_manifest:
        raise ValueError("The capture suite differs from the reviewed SHA-256.")
    manifest = json.loads(manifest_bytes)
    routed = manifest["format"] == "OSTF-FrozenRoutedRestoreCapture-1"
    if routed:
        if set(manifest["cases"]) != {"refused"} or manifest["projectFormat"] != "rpp":
            raise ValueError("Expected one native refusal with saved static routing in an RPP project.")
        cases = ("refused",)
    else:
        if manifest["format"] != "OSTF-FrozenRestoreCapture-1" or set(manifest["cases"]) != REASONS.keys():
            raise ValueError("Expected the frozen receiver's four measured restore cases.")
        cases = REASONS
    source = capture("source.ostfp", receiver.LIMITS.max_archive_bytes)
    review = capture("review.json")
    expected_archive = manifest["archiveSha256"]
    review_sha = manifest["reviewSha256"]
    if digest(source) != expected_archive or digest(review) != review_sha:
        raise ValueError("The source archive or review differs from the reviewed bytes.")
    channel = manifest["channelId"]

    def verify_case(case, directory, info, tolerance, project_format=None):
        reason = REASONS[case]
        inventory = capture(f"{directory}/inventory.json")
        restore = None
        receipt = None
        native = None
        explicit = (channel,) if case == "selected" else ()
        if not explicit:
            restore = (capture(f"{directory}/restore-receipt.json"), info["restoreReceiptSha256"])
            receipt = json.loads(restore[0])
            if receipt["channelId"] != channel:
                raise ValueError(f"{case}: the restoration evidence targets another channel.")
            if case == "audition":
                native = capture(f"{directory}/native.wav", audio.MAX_WAV_BYTES)
        plan, payloads = receiver.prepare(source, review, review_sha, {"clap": inventory}, retain_channels=explicit,
                                          restore_receipt=restore, native_audition=native)
        if plan != json.loads(capture(f"{directory}/plan.json")) or ("mixer" in plan) != routed:
            raise ValueError(f"{case}: the saved route plan differs from the reviewed fixture.")
        [chosen] = [row for row in plan["tracks"] if row["channelId"] == channel]
        if chosen.get("selectionReason") != reason or chosen["nativeDiscovery"]["status"] != "listed":
            raise ValueError(f"{case}: the capture does not verify its claimed restore selection.")
        stems = []
        for index, row in enumerate(plan["tracks"], start=1):
            if row["selection"] != "retained-audio":
                raise ValueError(f"{case}: expected retained audio for each measured channel.")
            approved = payloads[row["path"]]
            stem = audio.read_capture(approved)
            media = capture(f"{directory}/media-{index}.wav", 128_000)
            if media != approved and normalize_media(media, audio.FRAMES, directory, audio.RATE) != stem:
                raise ValueError(f"{case}: the materialized DAW audio differs for {row['channelId']}.")
            stems.append(stem)
        if routed:
            routes = mix.mixer_routes(plan)
            expected = mix.sum_stems(*stems, routes)
        else:
            expected = [sum(values) for values in zip(*(audio.samples(stem) for stem in stems), strict=True)]
        bounces = []
        peak = 0
        for phase in ("first", "reopen"):
            data = capture(f"{directory}/{phase}.project", 131_072)
            pcm = audio.read_capture(capture(f"{directory}/{phase}.wav", audio.MAX_WAV_BYTES))
            pin = info["runs"][phase]
            if not data or digest(data) != pin["projectSha256"] or digest(pcm) != pin["pcmSha256"]:
                raise ValueError(f"{case}/{phase}: saved project or bounce differs from its capture identity.")
            if project_format == "rpp":
                check_retained_rpp(data, routes)
            elif project_format == "transit":
                check_retained_transit(data, routes, plan["tracks"])
            delta = max(abs(a - b) for a, b in zip(audio.samples(pcm), expected, strict=True))
            if delta > tolerance:
                raise ValueError(f"{directory}/{phase}: PCM differs from the selected-track sum.")
            peak = max(peak, delta)
            bounces.append(pcm)
        if bounces[0] != bounces[1]:
            raise ValueError(f"{case}: reopened PCM changed.")
        observation = {"selectionReason": reason, "pcmSha256": digest(bounces[0]), "frames": audio.FRAMES,
                       "savedNativeStateSha256": chosen["savedNativeState"]["sha256"]}
        if routed:
            observation.update(mixer=plan["mixer"], maxPcm24DifferenceFromStaticMix=peak)
        if case == "audition":
            observation["nativeAudition"] = chosen["nativeAudition"]
        if project_format == "transit":
            observation["nativeProbe"] = verify_readback_probe(directory, info, receipt)
        elif routed or "restoreProbeSha256" in info:
            observation["nativeProbe"] = verify_native_probe(case, directory, info, observation)
        return observation, bounces[0], peak

    def verify_readback_probe(directory, info, receipt):
        payload = capture(f"{directory}/restore-probe.json")
        probe = json.loads(payload)
        requested = b64decode(probe["requestResponseState"], validate=True)
        if (digest(payload) != info["restoreProbeSha256"] or digest(requested) != receipt["state"]["sha256"]
                or probe["sourceStateSha256"] != digest(requested)
                or probe["nativeReadbackSha256"] != receipt["readbackState"]["sha256"]):
            raise ValueError("The native state request or readback differs from the routed restore receipt.")
        states, audio_hashes, peaks = {}, {}, {}
        same_context = None
        for phase in ("initial", "attempt", "compatible"):
            project = receiver.fallback.load_json(capture(f"{directory}/{phase}.project", 131_072))
            track, = project["tracks"]
            instrument = track["instrument"]
            states[phase] = b64decode(instrument["state"], validate=True)
            clip = mix.transit_fixture_clip(track)
            context = (project["sample_rate"], project["tempo"], track["mixer"], clip["content"])
            if same_context is None:
                same_context = context
            elif context != same_context:
                raise ValueError("The native control changed the audition context.")
            pcm = audio.read_capture(capture(f"{directory}/{phase}.wav", audio.MAX_WAV_BYTES))
            audio_hashes[phase] = digest(pcm)
            peaks[phase] = max(map(abs, audio.samples(pcm)))
            measured = probe[phase]
            if (instrument["plugin"] != "clap:" + receipt["renderer"]["id"] or instrument["params"]
                    or instrument["bypass"] or not instrument["active"] or states[phase].hex() != measured["state"]
                    or audio_hashes[phase] != measured["pcmSha256"] or peaks[phase] != measured["max"]):
                raise ValueError(f"The recorded state readback or audition differs for {phase}.")
        if (digest(states["attempt"]) != receipt["readbackState"]["sha256"]
                or len(states["attempt"]) != receipt["readbackState"]["byteLength"]
                or states["attempt"] != states["initial"] or audio_hashes["attempt"] != audio_hashes["initial"]
                or states["compatible"] in (states["initial"], requested) or not peaks["compatible"]
                or abs(peaks["attempt"] - 2 * peaks["compatible"]) > 1):
            raise ValueError("The native readback and compatible control did not reproduce the expected mismatch.")
        return {"restoreProbeSha256": digest(payload), "requestedStateSha256": digest(requested),
                "observedStateSha256": digest(states["attempt"]), "pcm24Peaks": peaks}

    def verify_native_probe(case, directory, info, observation):
        payload = capture(f"{directory}/restore-probe.json")
        if case != "refused" or digest(payload) != info["restoreProbeSha256"]:
            raise ValueError("The native restore probe does not match the reviewed capture.")
        probe = json.loads(payload)
        if (probe["attempt"]["restoreReturned"] is not False or probe["compatible"]["restoreReturned"] is not True
                or probe["sourceStateSha256"] != observation["savedNativeStateSha256"]):
            raise ValueError("Expected the observed state refusal and its compatible control.")
        peaks = {}
        for phase in ("attempt", "compatible"):
            waveform = capture(f"{directory}/{phase}.wav", audio.MAX_WAV_BYTES)
            pcm = audio.read_capture(waveform)
            peaks[phase] = max(map(abs, audio.samples(pcm)))
            if digest(pcm) != probe[phase]["pcmSha256"] or peaks[phase] != probe[phase]["peak"]:
                raise ValueError(f"The recorded native probe differs from its audio for {phase}.")
        if not peaks["compatible"] or abs(peaks["attempt"] - 2 * peaks["compatible"]) > 1:
            raise ValueError("The native refusal and compatible control did not reproduce the expected gain contrast.")
        return {"restoreProbeSha256": digest(payload), "pcm24Peaks": peaks,
                "attemptRestored": False, "compatibleRestored": True}

    observed, primary_pcm = {}, {}
    for case in cases:
        observed[case], primary_pcm[case], _ = verify_case(
            case, case, manifest["cases"][case], int(routed), manifest["projectFormat"] if routed else None,
        )
    peers = {}
    for case, info in manifest.get("peers", {}).items():
        against = info["against"] if routed else case
        if routed and (case != "readback" or against != "refused" or info["projectFormat"] != "transit"):
            raise ValueError("Expected the Transit readback capture paired with the routed RPP refusal.")
        if (case not in REASONS or against not in primary_pcm
                or not isinstance(info["host"], str) or not info["host"].strip()
                or info["host"] == manifest["host"]
                or any(info["runs"][phase]["projectSha256"] == manifest["cases"][against]["runs"][phase]["projectSha256"]
                       for phase in ("first", "reopen"))):
            raise ValueError("Peer observations must identify a distinct host and saved projects.")
        observation, pcm, peak = verify_case(
            case, f"peer-{case}", info, 1, info["projectFormat"] if routed else None,
        )
        delta = max(abs(a - b) for a, b in zip(audio.samples(pcm), audio.samples(primary_pcm[against]), strict=True))
        if delta > 1:
            raise ValueError(f"{case}: peer PCM exceeds the cross-host tolerance.")
        peers[case] = {"recordedHost": info["host"], **observation, "maxPcm24DifferenceFromSelectedStems": peak,
                       "maxPcm24DifferenceFromPrimary": delta, **({"against": against} if routed else {})}
    if retained is not None:
        retained.mkdir()
        for name, payload in files.items():
            path = retained / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(payload)
    return {"status": "verified", "scope": ("reviewed-frozen-routed-restore-offline-pcm" if routed
                                            else "reviewed-frozen-restore-offline-pcm"),
            "sdkVersion": SDK_VERSION, "suiteSha256": expected_manifest, "archiveSha256": expected_archive,
            "recordedHost": manifest["host"], "cases": observed,
            **({"independentPeers": peers} if peers else {})}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("evidence", type=Path)
    parser.add_argument("--suite-sha256", required=True)
    parser.add_argument("--retain", type=Path)
    args = parser.parse_args()
    if not re.fullmatch(r"[0-9a-f]{64}", args.suite_sha256):
        parser.error("--suite-sha256 requires the reviewed lowercase digest.")
    try:
        print(json.dumps(verify(args.evidence, args.suite_sha256, args.retain), indent=2))
    except (EOFError, KeyError, OSError, SdkError, TypeError, ValueError, wave.Error) as error:
        parser.exit(1, f"Could not verify frozen restore routes: {error}\n")


if __name__ == "__main__":
    main()
