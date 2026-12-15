# SPDX-License-Identifier: MIT
"""Replay the two-track CLAP and retained WAV handoff from saved evidence."""

from argparse import ArgumentParser
from base64 import b64decode
from fractions import Fraction
from importlib import import_module
from io import BytesIO
import json
from math import isclose
from pathlib import Path, PureWindowsPath
import re
from zipfile import ZipFile

from preset_map_inputs import MAX_MAP, read_bounded

receiver = import_module("open-frozen-tracks")
audio = import_module("check-instrument-preset-map-audio")
digest = receiver.fallback.digest
LIMITS = {
    "source.ostfp": receiver.LIMITS.max_archive_bytes,
    "review.json": MAX_MAP,
    "mixed-inventory.json": receiver.fallback.INVENTORY_LIMIT,
    "mixed.zip": receiver.LIMITS.max_archive_bytes,
    "daw-report.json": MAX_MAP,
    "peer-retained.wav": audio.MAX_WAV_BYTES,
    "native-stem.wav": audio.MAX_WAV_BYTES,
    "mixed.rpp": 131_072,
    "reopen.rpp": 131_072,
    "mixed.wav": audio.MAX_WAV_BYTES,
    "reopen.wav": audio.MAX_WAV_BYTES,
}
PEER_LIMITS = {
    "transit-inventory.json": receiver.fallback.INVENTORY_LIMIT,
    "transit-plan.json": MAX_MAP,
    "transit-report.json": MAX_MAP,
    "transit-media.wav": audio.FRAMES * 8 + 4096,
    "transit-native-stem.wav": audio.MAX_WAV_BYTES,
    "transit-mixed.transit": 131_072,
    "transit-reopen.transit": 131_072,
    "transit-mixed.wav": audio.MAX_WAV_BYTES,
    "transit-reopen.wav": audio.MAX_WAV_BYTES,
}


def mixer_routes(plan):
    native, retained = plan["tracks"]
    if "mixer" not in plan:
        return ([{"outputChannelId": "master", "gainDb": 0} for _ in (native, retained)], None,
                {"channelId": "master", "gainDb": 0})
    rows = plan["mixer"]["channels"]
    lookup = {row["channelId"]: row for row in rows}
    bus = next((row for row in rows if row["kind"] == "bus"), None)
    master, = (row for row in rows if row["kind"] == "master")
    return [lookup[track["channelId"]] for track in (native, retained)], bus, master


def route_gains(routes):
    inputs, bus, master = routes
    gains = []
    for row in inputs:
        channel_gain = 10 ** (row["gainDb"] / 20)
        bus_gain = 10 ** (bus["gainDb"] / 20) if bus else 1
        direct = channel_gain * bus_gain if bus and row["outputChannelId"] == bus["channelId"] else channel_gain
        send = row.get("send")
        branch = 0
        if send and send["enabled"]:
            tap = 1 if send["preFader"] else channel_gain
            branch = tap * 10 ** (send["gainDb"] / 20) * bus_gain
        gains.append((direct + branch) * 10 ** (master["gainDb"] / 20))
    return gains


def sum_stems(native_pcm, retained_pcm, routes):
    gains = route_gains(routes)
    return [round(left * gains[0] + right * gains[1]) for left, right in
            zip(audio.samples(native_pcm), audio.samples(retained_pcm), strict=True)]


def check_reaper_mixer(data, routes):
    project = data.decode("utf-8").replace("\r\n", "\n")
    master, *tracks = re.split(r"^  <TRACK ", project, flags=re.M)
    inputs, bus, main = routes
    channel_rows = [*inputs, bus] if bus else inputs
    master_gain = re.findall(r"^  MASTER_VOLUME (\S+) 0 ", master, re.M)
    if (len(tracks) != len(channel_rows) or len(master_gain) != 1
            or not isclose(float(master_gain[0]), 10 ** (main["gainDb"] / 20), rel_tol=1e-8)):
        raise ValueError("The REAPER master or channel count differs from the plan.")
    for index, (track, row) in enumerate(zip(tracks, channel_rows, strict=True)):
        direct = not bus or row["outputChannelId"] != bus["channelId"]
        for line in (f"MAINSEND {int(direct)} 0", "MUTESOLO 0 0 0", "ISBUS 0 0", "NCHAN 2"):
            if track.splitlines().count(f"    {line}") != 1:
                raise ValueError(f"Unexpected saved routing or mix setting: {line}")
        gain = re.findall(r"^    VOLPAN (\S+) 0 1 -1 1$", track, re.M)
        receives = re.findall(r"^    AUXRECV (.+)$", track, re.M)
        expected_receives = []
        if bus and index == 2:
            for i, source in enumerate(inputs):
                if source["outputChannelId"] == bus["channelId"]:
                    expected_receives.append((str(i), "0", 1.0, "0"))
                if send := source.get("send"):
                    expected_receives.append((str(i), "3" if send["preFader"] else "0",
                                              10 ** (send["gainDb"] / 20), "0" if send["enabled"] else "1"))
        valid_receives = len(receives) == len(expected_receives) and all(
            len(fields) == 13 and (fields[0], fields[1], fields[4]) == (origin, mode, muted)
            and isclose(float(fields[2]), level, rel_tol=1e-8)
            and fields[3] == "0" and fields[5:] == ["0", "0", "0", "0", "-1:U", "0", "-1", "''"]
            for fields, (origin, mode, level, muted) in
            zip((line.split() for line in receives), expected_receives, strict=True))
        if (len(gain) != 1 or not isclose(float(gain[0]), 10 ** (row["gainDb"] / 20), rel_tol=1e-8)
                or not valid_receives or re.search(r"^    (HWOUT|<\w*ENV)\b", track, re.M)):
            raise ValueError("Unexpected additional routing or track automation.")
    if bus and (f'    NAME {bus["channelId"]}\n' not in tracks[2] or re.search(r"^    <(ITEM|FXCHAIN)", tracks[2], re.M)):
        raise ValueError("The REAPER bus differs from the saved mixer plan.")
    return tracks[:2]


def check_project(data, renderer_id, state, routes):
    native, retained = check_reaper_mixer(data, routes)
    plugins = re.findall(r'^      <CLAP "[^"]*" (\S+) ', native, re.M)
    states = re.findall(r"^        <STATE\n([ A-Za-z0-9+/=\n]+)^        >", native, re.M)
    if (plugins != [renderer_id] or len(states) != 1 or b64decode("".join(states[0].split()), validate=True) != state
            or native.count("    <FXCHAIN\n") != 1 or native.count("      BYPASS 0 0 0\n") != 1
            or "      <SOURCE MIDI\n" not in native):
        raise ValueError("The saved instrument or state differs from the selected native route.")
    media = re.findall(r'^        FILE "([^"]+)"', retained, re.M)
    if (len(media) != 1 or PureWindowsPath(media[0]).name != "peer-retained.wav"
            or retained.count("    <ITEM\n") != 1 or "    <FXCHAIN" in retained
            or "      <SOURCE WAVE\n" not in retained or "      POSITION 0\n" not in retained):
        raise ValueError("The saved retained-audio route differs from the selected WAV.")


def check_transit_mixer(data, routes, source_kinds, source_names):
    project = receiver.fallback.load_json(data)
    tracks = project["tracks"]
    inputs, bus, master = routes
    kinds = [*source_kinds, "Aux", "Master"] if bus else [*source_kinds, "Master"]
    if (project["sample_rate"] != audio.RATE or [row["kind"] for row in tracks] != kinds
            or [row["name"] for row in tracks[:2]] != source_names
            or project["tempo"]["tempos"] != [{"tick": 0, "bpm": 120}]):
        raise ValueError("The Transit project differs from the two-track fixture.")
    saved_buses = project["busses"]
    if bool(bus) != bool(saved_buses) or (bus and (len(saved_buses) != 1 or saved_buses[0]["name"] != bus["channelId"]
                                                    or saved_buses[0]["format"] != "Stereo")):
        raise ValueError("The Transit bus differs from the saved mixer plan.")
    bus_target = {"Bus": saved_buses[0]["id"]} if bus else None
    if any(track["instrument"] is not None for track in tracks if track["kind"] != "Instrument") or any(
            lane["clips"] for track in tracks[2:] for lane in track["playlists"]):
        raise ValueError("The Transit downstream channels must have no additional instrument or media.")
    channel_rows = [*inputs, bus, master] if bus else [*inputs, master]
    for track, row in zip(tracks, channel_rows, strict=True):
        mixer = track["mixer"]
        output = bus_target if bus and row.get("outputChannelId") == bus["channelId"] else "Main"
        incoming = bus_target if track["kind"] == "Aux" else "Main" if track["kind"] == "Master" else "None"
        sends = [send for send in mixer["sends"] if send is not None]
        desired = row.get("send")
        if desired:
            if len(sends) != 1:
                raise ValueError("The Transit channel is missing its saved send.")
            send, = sends
            if (send["target"] != bus_target or not isclose(send["level_db"], desired["gainDb"], rel_tol=0, abs_tol=1e-4)
                    or send["pre_fader"] != desired["preFader"] or send["mute"] != (not desired["enabled"])
                    or send["pan"] != 0 or not send["follow_main_pan"] or send["surround"] is not None):
                raise ValueError("The Transit send differs from the saved tap or gain.")
        elif sends:
            raise ValueError("The Transit channel has an unexpected send.")
        if (track["format"] != "Stereo" or mixer["output"] != output or mixer["input"] != incoming
                or not isclose(mixer["volume_db"], row["gainDb"], rel_tol=0, abs_tol=1e-4)
                or mixer["trim_db"] != 0 or mixer["pan"] != [-1, 1] or mixer["phase_invert"]
                or mixer["mute"] or mixer["solo"] or any(mixer["inserts"])
                or track["inactive"] or track["automation"]):
            raise ValueError("The Transit saved route differs from the mixer plan.")
    return project


def transit_fixture_clip(track):
    clip, = (clip for lane in track["playlists"] for clip in lane["clips"])
    if (clip["start"] != 0 or clip["length"] != audio.FRAMES or clip["muted"] or clip["looping"]
            or clip["gain_db"] != 0 or clip["gain_env"] or clip["stretch"] != 1
            or clip["fade_in"]["len"] or clip["fade_out"]["len"]):
        raise ValueError("The Transit clip position or gain differs from the fixture.")
    return clip


def check_transit_project(data, native, retained, payloads, routes):
    project = check_transit_mixer(data, routes, ["Instrument", "Audio"], [native["trackId"], retained["trackId"]])
    tracks = project["tracks"]
    instrument = tracks[0]["instrument"]
    if (instrument["plugin"] != "clap:" + native["nativeDiscovery"]["renderer"]["id"]
            or b64decode(instrument["state"], validate=True) != payloads[native["path"]]
            or instrument["bypass"] or not instrument["active"] or instrument["params"]):
        raise ValueError("The Transit instrument differs from the selected state.")
    score = receiver.fallback.load_json(payloads["score.ostf"])
    lead, = (track for track in score["tracks"] if track["id"] == native["trackId"])
    source_clip, = lead["clips"]
    note, = source_clip["notes"]
    instrument_clip, retained_clip = map(transit_fixture_clip, tracks[:2])
    saved_note, = instrument_clip["content"]["Midi"]["sequence"]["notes"]
    if (source_clip["start"] != 0
            or (saved_note["pitch"], saved_note["velocity"], saved_note["channel"], saved_note["start"], saved_note["length"])
            != (note["pitch"], note["velocity"], 0, Fraction(note["start"] * 960, score["ppq"]),
                Fraction(note["duration"] * 960, score["ppq"]))):
        raise ValueError("The Transit saved note differs from the selected Score.")
    media, = project["sources"]
    if (retained_clip["content"]["Audio"] != {"source": media["id"], "offset": 0}
            or (media["path"], media["frames"], media["sample_rate"], media["channels"])
            != ("Audio Files/peer.wav", audio.FRAMES, audio.RATE, 2)):
        raise ValueError("The Transit retained-audio clip refers to different media.")


def verify_transit(files, review_sha256, primary, primary_payloads):
    inventory = files["transit-inventory.json"]
    plan, payloads = receiver.prepare(files["source.ostfp"], files["review.json"], review_sha256, {"clap": inventory})
    if (plan != receiver.fallback.load_json(files["transit-plan.json"]) or payloads != primary_payloads
            or [(track["trackId"], track["selection"]) for track in plan["tracks"]]
            != [(track["trackId"], track["selection"]) for track in primary["tracks"]]):
        raise ValueError("The receiving inventories did not select the same payloads.")
    native, retained = plan["tracks"]
    normalizer = import_module("musicxml-playback.check_notation_daw_playback").exact_float32_pcm24
    retained_pcm = audio.read_capture(payloads[retained["path"]])
    if normalizer(files["transit-media.wav"], audio.FRAMES, "Transit media", audio.RATE) != retained_pcm:
        raise ValueError("The Transit copied media differs from the selected WAV.")
    routes = mixer_routes(plan)
    mix = sum_stems(audio.read_capture(files["transit-native-stem.wav"]), retained_pcm, routes)
    report = receiver.fallback.load_json(files["transit-report.json"])
    observed = {}
    for phase in ("mixed", "reopen"):
        project = files[f"transit-{phase}.transit"]
        check_transit_project(project, native, retained, payloads, routes)
        pcm = audio.read_capture(files[f"transit-{phase}.wav"])
        samples = audio.samples(pcm)
        reference = audio.samples(audio.read_capture(files[f"{phase}.wav"]))
        own_delta = max(abs(a - b) for a, b in zip(samples, mix, strict=True))
        peer_delta = max(abs(a - b) for a, b in zip(samples, reference, strict=True))
        observed[phase] = {"projectSha256": digest(project), "pcmSha256": digest(pcm),
                           "maxPcm24DifferenceFromSumOfStems": own_delta, "maxPcm24DifferenceFromReaper": peer_delta}
        if own_delta > 1 or peer_delta > 1 or observed[phase] != report["runs"][phase]:
            raise ValueError(f"The Transit {phase} capture differs from the stems or the other host.")
    if (observed["mixed"]["pcmSha256"] != observed["reopen"]["pcmSha256"]
            or (report["archiveSha256"], report["reviewSha256"], report["frames"])
            != (primary["archiveSha256"], review_sha256, audio.FRAMES)):
        raise ValueError("The Transit captures do not bind to the same reviewed source and reopened mix.")
    return {"hostDeclared": report["host"], "mediaPcmSha256": digest(retained_pcm), "runs": observed}


def verify(files, review_sha256):
    inventory_bytes = files["mixed-inventory.json"]
    inventory = receiver.fallback.load_json(inventory_bytes)
    plan, expected = receiver.prepare(files["source.ostfp"], files["review.json"], review_sha256,
                                      {inventory["rendererKind"]: inventory_bytes})
    native, retained = plan["tracks"]
    if (native["selection"], retained["selection"]) != ("native-state", "retained-audio"):
        raise ValueError("Expected one native route followed by one retained-audio route.")
    with ZipFile(BytesIO(files["mixed.zip"])) as output:
        if sorted(output.namelist()) != sorted([*expected, "plan.json"]):
            raise ValueError("Selected output has unexpected or duplicate members.")
        if any(output.getinfo(path).file_size != len(data) or output.read(path) != data
               for path, data in expected.items()):
            raise ValueError("A selected payload differs from the replayed OSTFP route.")
        if (output.getinfo("plan.json").file_size > MAX_MAP
                or receiver.fallback.load_json(output.read("plan.json")) != plan):
            raise ValueError("The selected plan differs from the replayed OSTFP route.")
    if files["peer-retained.wav"] != expected[retained["path"]]:
        raise ValueError("Saved project media differs from the selected WAV.")

    report = receiver.fallback.load_json(files["daw-report.json"])
    routes = mixer_routes(plan)
    has_send = any("send" in row for row in routes[0])
    expected_mix = sum_stems(audio.read_capture(files["native-stem.wav"]),
                             audio.read_capture(files["peer-retained.wav"]), routes)
    observed = {}
    for phase in ("mixed", "reopen"):
        project = files[f"{phase}.rpp"]
        check_project(project, native["nativeDiscovery"]["renderer"]["id"], expected[native["path"]], routes)
        pcm = audio.read_capture(files[f"{phase}.wav"])
        difference = max(abs(actual - reference) for actual, reference in
                         zip(audio.samples(pcm), expected_mix, strict=True))
        observed[phase] = {"projectSha256": digest(project), "pcmSha256": digest(pcm),
                           "maxPcm24DifferenceFromSumOfStems": difference}
        if difference > int(has_send) or observed[phase] != report["runs"][phase]:
            raise ValueError(f"The {phase} capture differs from the expected mix or recorded observation.")
    if observed["mixed"]["pcmSha256"] != observed["reopen"]["pcmSha256"]:
        raise ValueError("The REAPER mix changed after reopening.")
    result = {"scope": "two-track-clap-and-retained-wav-unity-offline", "reviewSha256": review_sha256,
              "archiveSha256": plan["archiveSha256"], "hostDeclared": report["host"],
              "frames": audio.FRAMES, "sampleRateHz": audio.RATE, "tracks": plan["tracks"], "runs": observed}
    if "mixer" in plan:
        result.update(scope="two-track-clap-and-retained-wav-static-mixer-offline", mixer=plan["mixer"])
    if "transit-report.json" in files:
        result["independentReceiver"] = verify_transit(files, review_sha256, result, expected)
    return result


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("suite", type=Path)
    parser.add_argument("--review-sha256", required=True)
    parser.add_argument("--retain", type=Path)
    args = parser.parse_args()
    if not re.fullmatch(r"[0-9a-f]{64}", args.review_sha256):
        parser.error("--review-sha256 requires a lowercase SHA-256 digest.")
    limits = {**LIMITS, **PEER_LIMITS} if any((args.suite / name).exists() for name in PEER_LIMITS) else LIMITS
    files = {name: read_bounded(args.suite / name, limit) for name, limit in limits.items()}
    result = verify(files, args.review_sha256)
    if args.retain:
        args.retain.mkdir()
        for name, data in files.items():
            (args.retain / name).write_bytes(data)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
