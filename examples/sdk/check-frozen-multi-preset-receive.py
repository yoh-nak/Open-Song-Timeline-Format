# SPDX-License-Identifier: MIT
"""Replay two channel-scoped restore decisions and independent saved DAW mixes."""

from argparse import ArgumentParser
from importlib import import_module
import json
from math import isclose
from pathlib import Path
import re

from ostf_sdk import SdkError

restore = import_module("check-frozen-restore-routes")
receiver, audio, mix, digest = restore.receiver, restore.audio, restore.mix, restore.digest
FORMAT = "OSTF-FrozenMultiPresetReceiveEvidence-1"
PHASES = ("first", "reopen")
HOSTS = {"reaper": "rpp", "transit": "transit"}
SOURCE_INPUTS = ("source.ostfp", "review.json", "inventory.json", "lead-channel-receipt.json",
                 "peer-channel-receipt.json", "lead-native-audition.wav", "origin.ostfp",
                 "origin-review.json", "origin-receipt.json", "probe-observations.json")


def read_case(root, expected):
    suite = restore.read(root / "suite.json", receiver.MAX_MAP)
    if digest(suite) != expected:
        raise ValueError("The multi-track capture suite differs from its reviewed SHA-256.")
    manifest = receiver.fallback.load_json(suite)
    paths = [*SOURCE_INPUTS, "plan.json", "media-1.wav", "media-2.wav"]
    for host, extension in HOSTS.items():
        paths.append(f"{host}/processes.json")
        paths.extend(f"{host}/{phase}.{kind}" for phase in PHASES for kind in ("wav", extension))
    if manifest["format"] != FORMAT or set(manifest["files"]) != set(paths):
        raise ValueError("Expected exactly the frozen inputs and both saved DAW captures.")
    files = {name: restore.read(root / name, receiver.LIMITS.max_archive_bytes) for name in paths}
    for name, data in files.items():
        if digest(data) != manifest["files"][name]:
            raise ValueError(f"A retained capture differs from its reviewed identity: {name}.")
    return files


def verify_audition_origin(files):
    load = receiver.fallback.load_json
    prior = load(files["origin-receipt.json"])
    current = load(files["lead-channel-receipt.json"])
    identities = {"archiveSha256": digest(files["origin.ostfp"]), "reviewSha256": digest(files["origin-review.json"])}
    if (any(prior[key] != value for key, value in identities.items())
            or current != {**prior, "archiveSha256": digest(files["source.ostfp"]),
                           "reviewSha256": digest(files["review.json"])}):
        raise ValueError("The lead audition receipt differs from its original observation.")
    key = current["channelId"]
    prior_track, = [row for row in load(files["origin-review.json"])["tracks"] if row["channelId"] == key]
    current_track, = [row for row in load(files["review.json"])["tracks"] if row["channelId"] == key]
    compared = ("renderId", "endTick", "renderer", "stateSha256", "waveSha256")
    if any(prior_track[field] != current_track[field] for field in compared):
        raise ValueError("The archived lead preset or approved audio changed since the original audition.")
    scores = []
    for name in ("origin.ostfp", "source.ostfp"):
        frozen = files[name]
        live = receiver.stage_draft_track_unfreeze_all(frozen, receiver.LIMITS,
                                                       expected_project_sha256=digest(frozen)).output.copy_bytes()
        scores.append(load(receiver.inspect_edition_ostfp(live, receiver.LIMITS).score.original.copy_bytes()))
    lead_tracks = [tuple(row for row in score["tracks"] if row["id"] == "lead") for score in scores]
    if (any(len(tracks) != 1 for tracks in lead_tracks) or lead_tracks[0] != lead_tracks[1]
            or any(scores[0][field] != scores[1][field] for field in ("ppq", "timeline"))):
        raise ValueError("The lead audition's notes or clock changed in the new project.")


def verify(root, expected):
    files = read_case(root, expected)
    load = receiver.fallback.load_json
    verify_audition_origin(files)
    receipts = (files["lead-channel-receipt.json"], files["peer-channel-receipt.json"])
    attempts = [(receipts[0], digest(receipts[0]), files["lead-native-audition.wav"]),
                (receipts[1], digest(receipts[1]), None)]
    inputs = (files["source.ostfp"], files["review.json"], digest(files["review.json"]),
              {"clap": files["inventory.json"]})
    plan, payloads = receiver.prepare(*inputs, restore_attempts=attempts)
    if plan != load(files["plan.json"]) or receiver.prepare(*inputs, restore_attempts=reversed(attempts)) != (plan, payloads):
        raise ValueError("The replayed two-track route plan differs from its recorded decision.")
    lead, peer = plan["tracks"]
    if (lead.get("selectionReason"), peer.get("selectionReason")) != (
            "native-audition-mismatch", "native-state-refused"):
        raise ValueError("Expected a checked audition mismatch and a separate native state refusal.")
    probe = load(files["probe-observations.json"])
    matching = [row for row in probe["channels"] if row["channelId"] == peer["channelId"]]
    if len(matching) != 1 or (matching[0]["stateSha256"], matching[0]["observed"]["status"]) != (
            peer["savedNativeState"]["sha256"], "state-refused"):
        raise ValueError("The peer receipt does not correspond to the observed native refusal.")
    stems = []
    for index, track in enumerate(plan["tracks"], 1):
        payload = files[f"media-{index}.wav"]
        if payload != payloads[track["path"]]:
            raise ValueError(f"DAW input differs from reviewed retained WAV: {track['channelId']}.")
        stems.append(audio.read_capture(payload))
    routes = mix.mixer_routes(plan)
    expected_mix = mix.sum_stems(*stems, routes)
    reports = {}
    renders = []
    for host, project_format in HOSTS.items():
        metadata = load(files[f"{host}/processes.json"])
        phases = metadata["phases"]
        processes = [phases[phase]["projectProcessId"] for phase in PHASES]
        if (metadata["format"] != project_format or set(phases) != set(PHASES) or len(set(processes)) != 2
                or any(type(pid) is not int or pid <= 0 for pid in processes)):
            raise ValueError(f"Expected separate recorded save and reopen processes for {host}.")
        captures = []
        peak = 0
        for phase in PHASES:
            project = files[f"{host}/{phase}.{project_format}"]
            if project_format == "rpp":
                restore.check_retained_rpp(project, routes)
                track_lengths = re.findall(rb"^      LENGTH (\S+)\r?$", project, flags=re.M)
                offsets = re.findall(rb"^      SOFFS (\S+)\r?$", project, flags=re.M)
                if (len(track_lengths) != len(plan["tracks"]) or len(offsets) != len(track_lengths)
                        or any(not isclose(float(value), audio.FRAMES / audio.RATE, abs_tol=1e-10)
                               for value in track_lengths) or any(float(value) != 0 for value in offsets)):
                    raise ValueError("The REAPER media item extent differs from its reviewed frame range.")
            else:
                restore.check_retained_transit(project, routes, plan["tracks"])
            pcm = audio.read_capture(files[f"{host}/{phase}.wav"])
            peak = max(peak, max(abs(a - b) for a, b in zip(audio.samples(pcm), expected_mix, strict=True)))
            captures.append(pcm)
        if captures[0] != captures[1] or peak > 1:
            raise ValueError(f"{host}: saved or reopened PCM differs from the approved sum.")
        reports[host] = {"processes": processes, "binarySha256": metadata["binarySha256"],
                         "frames": audio.FRAMES, "pcmSha256": digest(captures[0]), "maxPcm24Difference": peak}
        renders.append(audio.samples(captures[0]))
    if len({row["binarySha256"] for row in reports.values()}) != len(HOSTS):
        raise ValueError("Expected different host binaries.")
    cross_error = max(abs(a - b) for a, b in zip(*renders, strict=True))
    if cross_error > 1:
        raise ValueError("Independent DAW captures differ by more than one PCM24 code.")
    return {"format": FORMAT, "archiveSha256": digest(files["source.ostfp"]), "suiteSha256": expected,
            "reasons": {row["channelId"]: row["selectionReason"] for row in plan["tracks"]},
            "hosts": reports, "crossHostMaxPcm24Difference": cross_error, "replayedFiles": len(files)}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--suite-sha256", required=True)
    args = parser.parse_args()
    try:
        print(json.dumps(verify(args.directory, args.suite_sha256), indent=2))
    except (KeyError, OSError, SdkError, TypeError, ValueError) as error:
        parser.exit(1, f"Frozen multi-preset replay failed: {error}\n")


if __name__ == "__main__":
    main()
