"""Exercise host-capture receipts against a built CLAP replay bundle."""

from argparse import ArgumentParser
from base64 import b64decode
import json
from pathlib import Path
import struct
import subprocess
from tempfile import TemporaryDirectory
from unittest import TestCase
from zipfile import ZIP_STORED, ZipFile

from check_clap_sidechain_evidence import (
    HERE, PRODUCTION, identity, make_host_capture_receipt, verify_host_capture_receipt, verify_native_detector_evidence,
)


def check_capture(reference):
    test = TestCase()
    original = reference / "release.ostfp"
    with TemporaryDirectory() as temporary:
        folder = Path(temporary)
        observed = folder / "captured.f32le"
        receipt = folder / "capture.json"
        # One Float32 rounding step below the first dry sample remains within the comparison tolerance.
        pcm = bytearray((reference / "reference.f32le").read_bytes())
        struct.pack_into("<I", pcm, 0, 0x3EFFFFFF)
        observed.write_bytes(pcm)
        metadata = make_host_capture_receipt(reference, observed, original, "Receipt fixture", "test build")
        test.assertEqual(metadata["comparison"], {"pcmMatchesFixture": True, "byteIdenticalToReference": False,
                                                  "projectRoutingRestoration": "unverified"})
        receipt.write_text(json.dumps(metadata), encoding="utf-8")
        test.assertEqual(verify_host_capture_receipt(reference, observed, original, receipt), metadata)

        metadata["comparison"]["projectRoutingRestoration"] = "verified"
        receipt.write_text(json.dumps(metadata), encoding="utf-8")
        with test.assertRaisesRegex(ValueError, "receipt differs"):
            verify_host_capture_receipt(reference, observed, original, receipt)

        different = folder / "different.ostfp"
        different.write_bytes(original.read_bytes() + b"test")
        with test.assertRaisesRegex(ValueError, "archive differs"):
            make_host_capture_receipt(reference, observed, different, "Receipt fixture", "test build")


def check_routing_capture(reference, probe, module):
    test = TestCase()
    original = reference / "release.ostfp"
    inputs = json.loads((reference / "receipt.json").read_bytes())["inputs"]
    with TemporaryDirectory() as temporary:
        folder = Path(temporary)
        observation = folder / "routing.json"
        result = subprocess.check_output(["node", HERE / "replay-clap-sidechain.mjs", original, probe, module,
                                          inputs["channelId"], inputs["deviceId"], observation], timeout=30)
        observed = folder / "captured.f32le"
        observed.write_bytes(b64decode(json.loads(result)["pcm"], validate=True))
        metadata = make_host_capture_receipt(reference, observed, original, "JavaScript reference host",
                                             "routing test", observation)
        test.assertEqual(metadata["routingObservation"]["status"], "matches-fixture")
        test.assertEqual(metadata["comparison"]["projectRoutingRestoration"], "unverified")
        receipt = folder / "capture.json"
        receipt.write_text(json.dumps(metadata), encoding="utf-8")
        test.assertEqual(verify_host_capture_receipt(reference, observed, original, receipt, observation), metadata)

        original_report = json.loads(observation.read_bytes())
        for section, field, value in (("detector", "livePortId", "clap-port.99"),
                                      ("detector", "sourceChannelId", inputs["channelId"]),
                                      ("detector", "start", inputs["detector"]["start"] + 1),
                                      ("device", "deviceId", "other-device"),
                                      ("capture", "sha256", "0" * 64)):
            changed = {**original_report, section: {**original_report[section], field: value}}
            observation.write_text(json.dumps(changed), encoding="utf-8")
            with test.assertRaisesRegex(ValueError, "routing observation differs"):
                verify_host_capture_receipt(reference, observed, original, receipt, observation)


def check_saved_capture(reference, probe, module):
    test = TestCase()
    original = reference / "release.ostfp"
    after = reference / "after-save"
    inputs = json.loads((after / "receipt.json").read_bytes())["inputs"]
    with TemporaryDirectory() as temporary:
        folder = Path(temporary)
        saved = folder / "host-save.ostfp"
        with ZipFile(after / "release.ostfp") as bundle:
            names = bundle.namelist()
            members = {name: bundle.read(name) for name in names}

        def write_archive(path, entries):
            with ZipFile(path, "w", ZIP_STORED) as bundle:
                for name in (*names[:3], *reversed(names[3:])):
                    bundle.writestr(name, entries[name])

        write_archive(saved, members)
        test.assertNotEqual(saved.read_bytes(), (after / "release.ostfp").read_bytes())
        observation = folder / "routing.json"
        result = subprocess.check_output(["node", HERE / "replay-clap-sidechain.mjs", saved, probe, module,
                                          inputs["channelId"], inputs["deviceId"], observation], timeout=30)
        observed = folder / "captured.f32le"
        observed.write_bytes(b64decode(json.loads(result)["pcm"], validate=True))
        metadata = make_host_capture_receipt(reference, observed, original, "JavaScript reference host",
                                             "saved replay test", observation, saved_archive=saved)
        test.assertEqual(metadata["comparison"]["savedArchiveTransition"], "matches-fixture")
        test.assertEqual(metadata["comparison"]["projectRoutingRestoration"], "unverified")
        receipt = folder / "saved-capture.json"
        receipt.write_text(json.dumps(metadata), encoding="utf-8")
        test.assertEqual(verify_host_capture_receipt(reference, observed, original, receipt, observation,
                                                      saved_archive=saved), metadata)
        with test.assertRaises(AssertionError):
            make_host_capture_receipt(reference, reference / "reference.f32le", original,
                                      "JavaScript reference host", "saved replay test", saved_archive=saved)

        production = json.loads(members[PRODUCTION])
        production["channels"][0]["gainDb"] = 1
        members[PRODUCTION] = json.dumps(production).encode()
        manifest = json.loads(members["manifest.json"])
        document, = [row for row in manifest["documents"] if row["path"] == PRODUCTION]
        document["sha256"] = identity(members[PRODUCTION])["sha256"]
        members["manifest.json"] = json.dumps(manifest).encode()
        changed = folder / "extra-edit.ostfp"
        write_archive(changed, members)
        with test.assertRaisesRegex(AssertionError, "unrelated Production data changed"):
            make_host_capture_receipt(reference, observed, original, "JavaScript reference host",
                                      "saved replay test", saved_archive=changed)


def check_native_region_capture(reference):
    test = TestCase()
    frames = verify_native_detector_evidence(reference)
    original_archive = (reference / "project.ostfp").read_bytes()
    original_observation = (reference / "observation.json").read_bytes()
    unbound = "unboundSourceAssetIds" in json.loads(original_observation)["detector"]
    original_pcm = (reference / "output.f32le").read_bytes()
    with TemporaryDirectory() as temporary:
        folder = Path(temporary)
        archive, observation, pcm = (folder / name for name in ("project.ostfp", "observation.json", "output.f32le"))
        archive.write_bytes(original_archive)
        pcm.write_bytes(original_pcm)
        fields = ("unboundSourceAssetIds",) if unbound else ("crops", "mixed")
        for field in fields:
            report = json.loads(original_observation)
            if unbound:
                report["detector"][field] = []
            elif field == "crops":
                report["detector"]["crops"][0]["start"] += 1
            else:
                report["detector"][field]["sha256"] = "0" * 64
            observation.write_text(json.dumps(report), encoding="utf-8")
            with test.assertRaisesRegex(AssertionError, "detector crop or mixed identity differs"):
                verify_native_detector_evidence(folder)

        report = json.loads(original_observation)
        if report["program"].get("encoding") == "float32le":
            report["program"]["crops"][0]["timelineStartFrame"] += 1
            observation.write_text(json.dumps(report), encoding="utf-8")
            with test.assertRaisesRegex(AssertionError, "program crop differs"):
                verify_native_detector_evidence(folder)

        report = json.loads(original_observation)
        if "sampleRate" in report["detector"]:
            report["detector"]["sampleRate"] = 24_000
            observation.write_text(json.dumps(report), encoding="utf-8")
            with test.assertRaisesRegex(AssertionError, "detector crop or mixed identity differs"):
                verify_native_detector_evidence(folder)
            report = json.loads(original_observation)
            report["capture"]["channelLayout"] = "stereo-rl"
            observation.write_text(json.dumps(report), encoding="utf-8")
            with test.assertRaisesRegex(AssertionError, "native output identity, layout or length differs"):
                verify_native_detector_evidence(folder)
            if report["program"]["sampleRate"] == 44_100:
                report = json.loads(original_observation)
                for section in ("program", "detector", "capture"):
                    report[section]["sampleRate"] = 48_000
                observation.write_text(json.dumps(report), encoding="utf-8")
                with test.assertRaisesRegex(ValueError, "requires source and processing sample rates to match"):
                    verify_native_detector_evidence(folder)

        for name, reason in (("program", "program crop differs"), ("detector", "detector crop or mixed identity differs")):
            report = json.loads(original_observation)
            for crop in report[name].get("crops", ()):
                if "gainDb" in crop:
                    del crop["gainDb"]
                    observation.write_text(json.dumps(report), encoding="utf-8")
                    with test.assertRaisesRegex(AssertionError, reason):
                        verify_native_detector_evidence(folder)

        report = json.loads(original_observation)
        route = report["detector"].get("routeProcessing")
        if route:
            route["tapPoint"] = "postFader" if route["tapPoint"] == "preFader" else "preFader"
            observation.write_text(json.dumps(report), encoding="utf-8")
            with test.assertRaisesRegex(AssertionError, "detector crop or mixed identity differs"):
                verify_native_detector_evidence(folder)
            if route["sourceMuted"]:
                for field in ("sourceMuted", "followMute"):
                    report = json.loads(original_observation)
                    route = report["detector"]["routeProcessing"]
                    route[field] = not route[field]
                    observation.write_text(json.dumps(report), encoding="utf-8")
                    with test.assertRaisesRegex(AssertionError, "detector crop or mixed identity differs"):
                        verify_native_detector_evidence(folder)
            if route.get("enabled") is False:
                report = json.loads(original_observation)
                report["detector"]["routeProcessing"]["enabled"] = True
                observation.write_text(json.dumps(report), encoding="utf-8")
                with test.assertRaisesRegex(AssertionError, "detector crop or mixed identity differs"):
                    verify_native_detector_evidence(folder)

        # Even a coherently rehashed output must agree with the expected audio.
        offset = next(offset for offset in range(0, len(original_pcm), 8)
                      if struct.unpack_from("<f", original_pcm, offset)[0] != 0)
        damaged = original_pcm[:offset] + struct.pack("<f", 0) + original_pcm[offset + 4:]
        pcm.write_bytes(damaged)
        report = json.loads(original_observation)
        report["capture"].update(identity(damaged))
        observation.write_text(json.dumps(report), encoding="utf-8")
        with test.assertRaisesRegex(AssertionError, "left"):
            verify_native_detector_evidence(folder)
        pcm.write_bytes(original_pcm)

        with ZipFile(reference / "project.ostfp") as bundle:
            members = {name: bundle.read(name) for name in bundle.namelist()}
        production = json.loads(members[PRODUCTION])
        if unbound:
            connection, = production["sidechainConnections"]
            connection["enabled"] = True
        else:
            muted, = [row for row in production["audioRegions"] if row["id"] == "detector-muted"]
            muted["mute"] = False
        members[PRODUCTION] = json.dumps(production).encode()
        manifest = json.loads(members["manifest.json"])
        document, = [row for row in manifest["documents"] if row["path"] == PRODUCTION]
        document["sha256"] = identity(members[PRODUCTION])["sha256"]
        members["manifest.json"] = json.dumps(manifest).encode()
        with ZipFile(archive, "w", ZIP_STORED) as bundle:
            for name, data in members.items():
                bundle.writestr(name, data)
        report = json.loads(original_observation)
        report["openedArchive"] = identity(archive.read_bytes())
        observation.write_text(json.dumps(report), encoding="utf-8")
        reason = "Enabled detector has an unbound source asset" if unbound else "detector crop or mixed identity differs"
        with test.assertRaisesRegex(AssertionError, reason):
            verify_native_detector_evidence(folder)
    return frames


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("reference", type=Path)
    parser.add_argument("--native", type=Path, nargs=2, metavar=("PROBE", "MODULE"))
    parser.add_argument("--saved-reopen", action="store_true", help="also check a host save and its reopened capture")
    args = parser.parse_args()
    if args.saved_reopen and not args.native:
        parser.error("--saved-reopen requires --native")
    check_capture(args.reference)
    print("Capture receipt accepted a matching render and rejected a different archive and unverified routing claim.")
    if args.native:
        check_routing_capture(args.reference, *args.native)
        print("Native routing observation matched, and wrong route, device and capture identities were rejected.")
    if args.saved_reopen:
        check_saved_capture(args.reference, *args.native)
        print("Saved host capture accepted a repacked archive and refused old PCM or unrelated mixer changes.")


if __name__ == "__main__":
    main()
