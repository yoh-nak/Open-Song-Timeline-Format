# SPDX-License-Identifier: MIT
"""Prepare reviewed frozen tracks for a live CLAP fixture and replay its captures."""

from argparse import ArgumentParser
from importlib import import_module
import json
from math import isfinite
from pathlib import Path
from struct import iter_unpack, pack
from tempfile import TemporaryDirectory

from ostf_sdk import SDK_VERSION, SdkError

routes = import_module("check-frozen-restore-routes")
audio, mix, receiver = routes.audio, routes.mix, routes.receiver
CASES = ("restore", "fresh", "withheld")


def prepare(evidence, suite_sha256):
    with TemporaryDirectory() as directory:
        root = Path(directory) / "verified"
        saved = routes.verify(evidence, suite_sha256, root)
        if saved["scope"] != "reviewed-frozen-routed-restore-offline-pcm":
            raise ValueError("The live fixture needs a verified static mixer capture.")
        source = routes.read(root / "source.ostfp", receiver.LIMITS.max_archive_bytes)
        review = routes.read(root / "review.json", receiver.MAX_MAP)
        inventory = routes.read(root / "refused/inventory.json", receiver.MAX_MAP)
        receipt = routes.read(root / "refused/restore-receipt.json", receiver.MAX_MAP)
        inv = {"clap": inventory}
        native, native_payloads = receiver.prepare(source, review, routes.digest(review), inv)
        plan, payloads = receiver.prepare(source, review, routes.digest(review), inv,
                                          restore_receipt=(receipt, routes.digest(receipt)))
        lead, peer = plan["tracks"]
        if native["tracks"][0]["selection"] != "native-state" or lead["selectionReason"] != "native-state-refused":
            raise ValueError("Expected the saved CLAP lead state and its reviewed fallback.")
        state = native_payloads[native["tracks"][0]["path"]]
        if len(state) != 12:
            raise ValueError("The CLAP fixture expects its 12-byte instrument state.")
        pcm = tuple(audio.read_capture(payloads[row["path"]]) for row in (lead, peer))
        gains = mix.route_gains(mix.mixer_routes(plan))
        fixed = [round(gain * 65536) for gain in gains]
        if any(not 0 <= raw < 2**32 or abs(gain - raw / 65536) > 1e-12
               for raw, gain in zip(fixed, gains, strict=True)):
            raise ValueError("The live test fixture requires gains exact in unsigned Q16.16.")
    inputs = {"approved.bin": state + pcm[0], "peer.bin": pack("<III", *fixed, 0) + pcm[1]}
    return inputs, pcm, [raw / 65536 for raw in fixed]


def verify_host(root, inputs, pcm, gains):
    host = json.loads(routes.read(root / "host.json", receiver.MAX_MAP))
    if (host["inputSha256"] != routes.digest(inputs["approved.bin"])
            or host["peerSha256"] != routes.digest(inputs["peer.bin"])):
        raise ValueError("The live host recorded different prepared input bytes.")
    lead, peer = map(audio.samples, pcm)
    mixed = [round(a * gains[0] + b * gains[1]) for a, b in zip(lead, peer, strict=True)]
    peer_only = [round(b * gains[1]) for b in peer]
    if not any(peer_only):
        raise ValueError("The approved peer audio cannot prove continuity.")
    results, captures = {}, {}
    extent = 3 * audio.FRAMES * 8
    for case in CASES:
        report = json.loads(routes.read(root / case / "callback.json", receiver.MAX_MAP))
        data = routes.read(root / case / "callback.f32le", extent)
        withheld = case == "withheld"
        if (len(data) != extent or report["capturedFrames"] != 3 * audio.FRAMES
                or report["sampleRateHz"] != audio.RATE or report["callbacks"] <= 0
                or not report["lateSeen"] or report["discontinuities"]
                or report["routes"] != ["retained-pcm", "silence",
                                        "silence" if withheld else "prepared-instrument"]):
            raise ValueError(f"{case}: the lead did not follow a continuous fallback sequence.")
        observed = [value for value, in iter_unpack("<f", data)]
        if not all(isfinite(value) for value in observed):
            raise ValueError(f"{case}: the live capture contains a nonfinite sample.")
        ext = 2 * audio.FRAMES
        errors = [
            max(abs(round(value * audio.SCALE) - reference)
                for value, reference in zip(observed[index * ext:(index + 1) * ext], expected, strict=True))
            for index, expected in enumerate((mixed, peer_only, peer_only if withheld else mixed))
        ]
        if max(errors) > 1:
            raise ValueError(f"{case}: the live mix differs from the reviewed lead and peer ({errors}).")
        results[case] = {**report, "mixSha256": routes.digest(data), "maxPcm24ErrorByCycle": errors}
        captures[case] = data
    if captures["restore"] != captures["fresh"]:
        raise ValueError("The live routed mix changed after the saved host session reopened.")
    return {"host": host, "cases": results}, captures


def verify(evidence, suite_sha256, first, second):
    inputs, pcm, gains = prepare(evidence, suite_sha256)
    primary, peer = (verify_host(root, inputs, pcm, gains) for root in (first, second))
    hosts = [item[0]["host"] for item in (primary, peer)]
    if (hosts[0]["host"] == hosts[1]["host"] or hosts[0]["hostSha256"] == hosts[1]["hostSha256"]
            or hosts[0]["moduleSha256"] != hosts[1]["moduleSha256"]):
        raise ValueError("The live comparison requires distinct hosts using the same fixture build.")
    differences = {}
    for case in CASES:
        left, right = (record[1][case] for record in (primary, peer))
        delta = max(abs(round(a * audio.SCALE) - round(b * audio.SCALE))
                    for (a,), (b,) in zip(iter_unpack("<f", left), iter_unpack("<f", right), strict=True))
        if delta > 1:
            raise ValueError(f"{case}: the live host mixes differ by {delta} PCM24 codes.")
        differences[case] = delta
    return {"sdkVersion": SDK_VERSION, "scope": "two-host-live-clap-fixture-routed-fallback",
            "suiteSha256": suite_sha256, "gains": gains, "primary": primary[0], "peer": peer[0],
            "crossHostMaxPcm24ErrorByCase": differences}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("evidence", type=Path)
    parser.add_argument("--suite-sha256", required=True)
    commands = parser.add_mutually_exclusive_group(required=True)
    commands.add_argument("--prepare", type=Path)
    commands.add_argument("--verify", nargs=2, type=Path, metavar=("PRIMARY", "PEER"))
    args = parser.parse_args()
    try:
        if args.prepare:
            inputs, _, _ = prepare(args.evidence, args.suite_sha256)
            args.prepare.mkdir()
            for name, data in inputs.items():
                (args.prepare / name).write_bytes(data)
            report = {name: routes.digest(data) for name, data in inputs.items()}
        else:
            report = verify(args.evidence, args.suite_sha256, *args.verify)
        print(json.dumps(report, indent=2))
    except (KeyError, OSError, SdkError, TypeError, ValueError) as error:
        parser.exit(1, f"Could not verify routed live capture: {error}\n")


if __name__ == "__main__":
    main()
