# SPDX-License-Identifier: MIT
"""Capture a saved retained-audio DAWproject lane with headless Chromium."""

import argparse
from base64 import b64decode, b64encode
from hashlib import file_digest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from importlib import import_module
from io import BytesIO
import json
from math import isfinite
from pathlib import Path
from queue import Empty, Queue
import re
from secrets import token_urlsafe
from shutil import copyfile
import struct
import subprocess
import wave as wave_file
from tempfile import TemporaryDirectory
from threading import Thread
from zipfile import BadZipFile, ZipFile

from ostfp_handoff_preview import digest, mono_pcm16
from retained_playback_host import PlaybackRefused, refuse


def read_entry(archive, name, limit):
    with archive.open(name) as stream:
        data = stream.read(limit + 1)
    if len(data) > limit:
        raise ValueError(f"{name} exceeds the acceptance limit.")
    return data


def browser_capture(browser, xml, wave, rate, *, full_window=False):
    return browser_capture_members(browser, {
        "xml": b64encode(xml).decode("ascii"), "wav": b64encode(wave).decode("ascii"), "outputRate": rate,
        "fullWindow": full_window,
    }, "retained-dawproject-web-audio.js")


def browser_capture_members(browser, members, script_name):
    script = Path(__file__).with_name(script_name).read_text(encoding="utf-8")
    members = json.dumps(members)
    endpoint = f"/capture/{token_urlsafe(24)}"
    html = ('<!doctype html><meta charset="utf-8"><pre id="capture">pending</pre>'
            f'<script type="module">const projectMembers = {members};\n'
            f'const captureEndpoint = {json.dumps(endpoint)};\n{script}</script>').encode("utf-8")
    reports = Queue(maxsize=1)

    class CaptureHandler(BaseHTTPRequestHandler):
        def log_message(self, *_):
            pass

        def do_GET(self):
            if self.path != "/":
                self.send_error(404)
                return
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(html)))
            self.end_headers()
            self.wfile.write(html)

        def do_POST(self):
            length = self.headers.get("Content-Length", "")
            if self.path != endpoint or not length.isdecimal() or not 1 <= int(length) <= 3_000_000:
                self.send_error(400)
                return
            data = self.rfile.read(int(length))
            self.send_response(204)
            self.end_headers()
            reports.put(data, block=False)

    with TemporaryDirectory(prefix="ostf-web-audio-", ignore_cleanup_errors=True) as temporary:
        runtime = Path(temporary)
        with ThreadingHTTPServer(("127.0.0.1", 0), CaptureHandler) as server, (runtime / "browser.log").open("w+b") as log:
            worker = Thread(target=server.serve_forever, daemon=True)
            worker.start()
            process = None
            try:
                process = subprocess.Popen([
                    browser, "--headless", "--disable-gpu", "--disable-background-networking", "--no-first-run",
                    f"--user-data-dir={runtime / 'browser'}", f"http://127.0.0.1:{server.server_port}/",
                ], stdout=log, stderr=log)
                data = reports.get(timeout=30)
            except Empty as error:
                log.seek(max(0, log.seek(0, 2) - 1000))
                raise ValueError(f"The browser produced no completed offline capture: "
                                 f"{log.read().decode(errors='replace')}") from error
            finally:
                if process is not None and process.poll() is None:
                    process.terminate()
                    process.wait(timeout=10)
                server.shutdown()
                worker.join()
    capture = json.loads(data)
    if capture.get("state") != "complete":
        raise ValueError(capture.get("cause", "The browser rejected the project."))
    return capture


def target_frame_range(first, end, source_rate, output_rate):
    if source_rate != 48000 or output_rate not in (44100, 48000) or not 0 <= first < end:
        raise ValueError("Unsupported source rate, output rate or clip range.")
    start_frame, start_remainder = divmod(first * output_rate, source_rate)
    end_frame = end * output_rate // source_rate
    if start_remainder or end_frame <= start_frame:
        raise ValueError("The clip start must map to a whole output frame with at least one full frame in the range.")
    return start_frame, end_frame


def check(browser, dawproject, expected, output_rate=48000, *, full_window=False,
          expected_project_sha256=None):
    with dawproject.open("rb") as stream:
        package = stream.read(2_000_001)
    if len(package) > 2_000_000:
        raise ValueError("The DAWproject bundle exceeds the acceptance limit.")
    project_digest = digest(package)
    if expected_project_sha256 is not None and expected_project_sha256 != project_digest:
        refuse("SDK.STALE_ARTIFACT", "dawproject", "/dawprojectSha256",
               "The saved DAWproject changed since review.")
    with ZipFile(BytesIO(package)) as archive:
        if sorted(archive.namelist()) != ["audio/retained.wav", "metadata.xml", "project.xml"]:
            raise ValueError("Expected the single-region retained DAWproject bundle.")
        xml = read_entry(archive, "project.xml", 65536)
        wave = read_entry(archive, "audio/retained.wav", 2_000_000)
    frames, pcm = mono_pcm16(wave)
    source_rate = expected["sampleRateHz"]
    source_first, source_end = expected["sourceFrameRange"]
    if (digest(wave) != expected["waveSha256"] or digest(pcm) != expected["pcmSha256"]
            or frames != source_end - source_first or source_rate != 48000):
        raise ValueError("The embedded audio differs from the verified OSTFP observation.")
    first, end = target_frame_range(source_first, source_end, source_rate, output_rate)
    tail = 2 * output_rate - end if full_window else 128
    if tail < 0:
        raise ValueError("The retained clip must fit within the two-second PCM16 window.")
    capture = browser_capture(browser, xml, wave, output_rate, full_window=full_window)
    if (capture["rate"], capture["first"], capture["end"], capture["tail"]) != (output_rate, first, end, tail):
        raise ValueError("The browser clip boundaries differ from the verified OSTFP observation.")
    actual = b64decode(capture["float32"], validate=True)
    if len(actual) != (end + capture["tail"]) * 4:
        raise ValueError("The offline render returned a different frame count.")
    if any(sample for (sample,) in struct.iter_unpack("<f", actual[:first * 4] + actual[end * 4:])):
        raise ValueError("The offline render is nonzero outside the saved clip.")
    clip = actual[first * 4:end * 4]
    if output_rate == source_rate:
        error = 0.0
        for frame, ((rendered,), (expected_sample,)) in enumerate(zip(
                struct.iter_unpack("<f", clip), struct.iter_unpack("<h", pcm), strict=True), first):
            if not isfinite(rendered) or round(rendered * 32768) != expected_sample:
                raise ValueError(f"The offline render differs at frame {frame} after PCM16 quantization.")
            error = max(error, abs(rendered - expected_sample / 32768))
        comparison = {"pcm16Quantization": "nearest-ties-to-even", "maxFloat32DifferenceBeforeQuantization": error}
    else:
        decoded = b64decode(capture["decodedFloat32"], validate=True)
        if decoded != clip or not any(value != 0 for value, in struct.iter_unpack("<f", decoded)):
            raise ValueError("The offline render differs from the resampled clip or is silent.")
        if not all(isfinite(value) for value, in struct.iter_unpack("<f", decoded)):
            raise ValueError("The resampled clip has a non-finite sample.")
        comparison = {"resamplingPolicy": "web-audio-decode-at-output-rate",
                      "outputBoundaryPolicy": "exact-start-floor-end",
                      "decodedFloat32Sha256": digest(decoded), "decodedFloat32MatchesScheduledClip": True}
    with browser.open("rb") as stream:
        browser_sha256 = file_digest(stream, "sha256").hexdigest()
    report = {
        "format": "OSTF-RetainedDawprojectWebAudioObservation-1",
        "dawprojectSha256": project_digest, "browserSha256": browser_sha256, "browser": capture["browser"],
        "archiveIdentity": expected["archiveIdentity"], "waveSha256": digest(wave),
        "pcmSha256": digest(pcm), "capturedFloat32Sha256": digest(actual),
        "sourceFrameRange": [source_first, source_end], "sourceSampleRateHz": source_rate,
        "targetFrameRange": [first, end], "sampleRateHz": output_rate, "frames": end - first,
        "leadingSilenceFrames": first, "trailingSilenceFrames": capture["tail"], "scope": "offline-web-audio",
        **comparison,
    }
    return report, actual


def write_pcm16_outputs(output, report, samples):
    """Write the measured capture and retained clip as mono PCM16 WAVs."""
    rate = report["sampleRateHz"]
    first, end = report["targetFrameRange"]
    pcm = b"".join(struct.pack("<h", max(-32768, min(32767, round(value * 32768))))
                   for value, in struct.iter_unpack("<f", samples))
    for name, data in (("mixdown.wav", pcm), ("clip.wav", pcm[first * 2:end * 2])):
        with wave_file.open(str(output / name), "wb") as audio:
            audio.setparams((1, 2, rate, 0, "NONE", "not compressed"))
            audio.writeframes(data)


def preflight_reviewed_window(observation, window_path, checkpoint_sha256, window_sha256):
    if not isinstance(observation, dict):
        refuse("SDK.INVALID_STRUCTURE", "source-observation", "", "Expected an OSTFP observation object.")
    archive = observation.get("archiveIdentity")
    if (not isinstance(archive, dict) or not isinstance(archive.get("sha256"), str)
            or re.fullmatch(r"[a-f0-9]{64}", archive["sha256"]) is None
            or type(archive.get("byteLength")) is not int or archive["byteLength"] <= 0):
        refuse("SDK.INVALID_STRUCTURE", "source-observation", "/archiveIdentity",
               "A reviewed window requires the full OSTFP archive identity.")
    read_window = import_module("check-retained-host-pcm-window").read_window
    (first, end, clip_start, clip_end, rate, _), _ = read_window(
        window_path, checkpoint_sha256, window_sha256, archive)
    if rate != observation.get("sampleRateHz"):
        refuse("SDK.STALE_ARTIFACT", "window-report", "/pcmWindow/sampleRateHz",
               "The reviewed sample rate differs from the verified OSTFP observation.")
    if [clip_start, clip_end] != observation.get("sourceFrameRange"):
        refuse("SDK.STALE_ARTIFACT", "window-report", "/targetFrameRange",
               "The reviewed clip placement differs from the verified OSTFP observation.")
    if (first, end) != (0, 2 * rate):
        refuse("SDK.INVALID_STRUCTURE", "window-report", "/pcmWindow/frameRange",
               "The offline receiving example requires a two-second window starting at frame zero.")


def verify_reviewed_window(directory, report, window_path, checkpoint_sha256, window_sha256):
    comparison = import_module("check-retained-host-pcm-window").compare_window
    conversion = None
    if report["sampleRateHz"] != report["sourceSampleRateHz"]:
        clip = directory / "clip.wav"
        with clip.open("rb") as stream:
            clip_digest = file_digest(stream, "sha256").hexdigest()
        conversion = (clip, clip_digest, "down", 0)
    return comparison(window_path, directory / "mixdown.wav", checkpoint_sha256,
                      convert=conversion, report_sha256=window_sha256, archive_identity=report["archiveIdentity"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("browser", type=Path, help="Trusted local Chromium executable")
    parser.add_argument("dawproject", type=Path)
    parser.add_argument("observation", type=Path, help="Trusted native reader observation of the original OSTFP")
    parser.add_argument("output", type=Path, help="New capture directory")
    parser.add_argument("--output-rate", type=int, choices=(44100, 48000), default=48000)
    parser.add_argument("--pcm16-window", action="store_true",
                        help="Also write a two-second PCM16 mixdown and its clip")
    parser.add_argument("--expected-project-sha256", help="Require these exact saved DAWproject bytes")
    parser.add_argument("--reviewed-window", type=Path, help="Compare the reopened render with this reviewed PCM window")
    parser.add_argument("--expected-window-report-sha256")
    parser.add_argument("--expected-checkpoint-sha256")
    args = parser.parse_args()
    pins = (args.expected_project_sha256, args.expected_window_report_sha256, args.expected_checkpoint_sha256)
    if any(pin is not None and re.fullmatch(r"[a-f0-9]{64}", pin) is None for pin in pins):
        parser.error("Expected lowercase SHA-256 digests.")
    if args.reviewed_window is not None and (not args.pcm16_window or not all(pins)):
        parser.error("A reviewed window requires --pcm16-window and the saved project, window and checkpoint hashes.")
    if args.reviewed_window is None and any(pins[1:]):
        parser.error("Window and checkpoint hashes require --reviewed-window.")
    try:
        with args.observation.open("rb") as stream:
            observation = stream.read(65537)
        if len(observation) > 65536:
            raise ValueError("The OSTFP observation exceeds the acceptance limit.")
        observation = json.loads(observation)
        if args.reviewed_window is not None:
            preflight_reviewed_window(observation, args.reviewed_window, args.expected_checkpoint_sha256,
                                      args.expected_window_report_sha256)
        report, pcm = check(args.browser.resolve(strict=True), args.dawproject, observation,
                            args.output_rate, full_window=args.pcm16_window,
                            expected_project_sha256=args.expected_project_sha256)
        with TemporaryDirectory(prefix="ostf-web-pcm-", dir=args.output.parent) as folder:
            staged = Path(folder)
            if args.pcm16_window:
                write_pcm16_outputs(staged, report, pcm)
            if args.reviewed_window is not None:
                report["reviewedWindow"] = verify_reviewed_window(
                    staged, report, args.reviewed_window, args.expected_checkpoint_sha256,
                    args.expected_window_report_sha256)
            args.output.mkdir()
            for suffix in ("mixdown.wav", "clip.wav") if args.pcm16_window else ():
                copyfile(staged / suffix, args.output / suffix)
            (args.output / "capture.f32le").write_bytes(pcm)
            (args.output / "report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    except PlaybackRefused as error:
        parser.exit(1, json.dumps(error.report) + "\n")
    except (OSError, ValueError, KeyError, BadZipFile, subprocess.TimeoutExpired) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
