# SPDX-License-Identifier: MIT
"""Exercise both preset bindings with SDK 1.0 archive and Visit readers."""

from copy import deepcopy
from importlib import import_module
from io import BytesIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase, main
import wave

from ostf_sdk import SDK_VERSION, SdkError


preset = import_module("check-instrument-preset-map")
playback = import_module("check-instrument-preset-map-playback")
audio = import_module("check-instrument-preset-map-audio")
fallback = import_module("check-instrument-preset-map-fallback")
adoption = import_module("check-instrument-adoption")
entry = import_module("check-midi-entry")
instrument = import_module("check-instrument-preset-transfer")


class PresetMapTests(TestCase):
    def test_restore_attempts_are_bound_and_report_the_failing_entry(self):
        receiver = import_module("open-frozen-tracks")
        reviewed = {"lead": {}, "peer": {}}

        def attempt(channel, status="state-refused", audition=None):
            receipt = json.dumps({"format": receiver.RESTORE_FORMAT, "status": status, "channelId": channel,
                                  "archiveSha256": "archive", "reviewSha256": "review"}).encode()
            return receipt, fallback.digest(receipt), audition

        first = attempt("lead")
        second = attempt("peer", "audition-mismatch", b"peer audio")

        def index(attempts):
            return receiver.index_restore_attempts(attempts, reviewed, set(), "archive", "review", legacy=False)

        pair = index([first, second])
        self.assertEqual(pair["lead"][2], None)
        self.assertEqual(pair["peer"][2], b"peer audio")
        for entry, code, pointer in (
            (first, "SDK.INVALID_DOCUMENT", "/restoreAttempts/1/receipt"),
            ((second[0], "wrong hash", second[2]), "SDK.STALE_ARTIFACT", "/restoreAttempts/1/receipt"),
            ((second[0], second[1], None), "SDK.INVALID_ARGUMENT", "/restoreAttempts/1/audition"),
        ):
            with self.subTest(code=code), self.assertRaises(SdkError) as error:
                index([first, entry])
            self.assertEqual((error.exception.diagnostic.code, error.exception.pointer), (code, pointer))

    def test_profile_comparison_preserves_unavailable_and_checks_exact_evidence_scope(self):
        operation = "midi2-independent-ump-delivery"
        profile = json.loads(Path(__file__).with_name("instrument-adoption-profile.example.json").read_bytes())
        with TemporaryDirectory() as directory:
            root = Path(directory)
            evidence = root / "contrast.json"
            evidence.write_bytes(b'{"scope":"authored control"}')
            report = evidence.read_bytes()
            claim = profile["claims"][0]
            claim["evidence"] = [{"recordType": "external-report", "recordId": operation,
                                  "document": {"mediaType": "application/json", "sha256": fallback.digest(report),
                                               "byteLength": len(report)}}]
            result = {"sdkVersion": SDK_VERSION, "operations": {operation: {
                "status": "observed-unavailable", "evidence": {
                    "path": evidence.name, "sha256": fallback.digest(report), "byteLength": len(report),
                },
            }}}

            def check(offer="ump-offer"):
                return adoption.check_profile(root, result, operation, json.dumps(profile).encode(), offer)

            linked = check()
            self.assertEqual(linked["preflightStatus"], "unknown")
            self.assertEqual(linked["comparison"]["status"], "linked-observation")
            self.assertEqual(linked["comparison"]["observedStatus"], "observed-unavailable")
            self.assertEqual(check("fallback-offer")["comparison"]["status"], "feature-not-offered")
            claim["evidence"][0]["recordId"] = "midi2-reference-ump-delivery"
            self.assertEqual(check()["comparison"]["status"], "unlinked-observation")
            claim["evidence"][0]["recordId"] = operation
            claim["evidence"][0]["document"]["sha256"] = "0" * 64
            stale = check()["comparison"]
            self.assertEqual(stale["status"], "cited-evidence-unmatched")
            self.assertEqual(stale["findings"][0]["code"], "SDK.STALE_ARTIFACT")

    @classmethod
    def setUpClass(cls):
        vectors = json.loads((entry.HERE / "midi-entry-vectors.json").read_bytes())
        case = vectors["cases"][0]
        base = entry.inspect_edition_ostfp((entry.HERE / "melody-routing.ostfp").read_bytes(), entry.LIMITS)
        cls.source = entry.fixture_project(base, vectors, case, case["events"])
        score = entry.inspect_edition_ostfp(cls.source, entry.LIMITS).score.original
        cls.state = bytes.fromhex("4f535446010000000000003f")
        cls.native = instrument.package(score.copy_bytes(), cls.state)
        cls.asset = preset.files.receiver.test_soundfont(**preset.files.DESTINATION)
        cls.external, _ = preset.files.receiver.authorize_soundfont(cls.source, cls.asset)
        cls.source_binding = {"scoreSha256": score.identify().sha256, "planId": "excerpt", "visitId": "entry",
                              "trackId": "lead", "clipId": "lead-clip", "eventId": "select-program"}

    def draft(self, native):
        if native:
            renderer = ("clap", instrument.PLUGIN_ID)
            binding = {"kind": "bound-state", "channelId": "lead-channel", "deviceId": "instrument",
                       "assetId": "instrument-state", "sha256": preset.patch.digest(self.state)}
        else:
            renderer = preset.files.RENDERER
            binding = {"kind": "external-bank-program", "assetId": preset.files.ASSET,
                       "sha256": preset.patch.digest(self.asset), **preset.files.DESTINATION}
        receiver = self.native if native else self.external
        return {"format": "OSTF-Instrument-Preset-Map", "draft": 1, "source": dict(self.source_binding),
                "destination": {"archiveSha256": preset.patch.digest(receiver),
                                "renderer": dict(zip(("kind", "id"), renderer)), "binding": binding}}, renderer

    def test_same_visit_prepares_two_explicit_receiving_bindings(self):
        native_map, native_renderer = self.draft(True)
        external_map, external_renderer = self.draft(False)
        native = preset.preflight(self.source, self.native, native_map, native_renderer)
        external = preset.preflight(self.source, self.external, external_map, external_renderer, self.asset)
        self.assertEqual(native["location"], external["location"])
        self.assertEqual(external["selection"], {"busId": "voice-bus", "channel": 3, "bankMsb": 0, "bankLsb": 5, "program": 17})
        self.assertEqual((external["binding"]["bank"], external["binding"]["program"]), (3, 42))
        self.assertEqual(native["asset"]["sha256"], native_map["destination"]["binding"]["sha256"])
        self.assertEqual(external["asset"]["sha256"], external_map["destination"]["binding"]["sha256"])

    def test_stale_score_and_wrong_event_stop_preflight(self):
        original, renderer = self.draft(True)
        for field, replacement, code in (("scoreSha256", "0" * 64, "SDK.STALE_ARTIFACT"),
                                         ("eventId", "later-bank", "SDK.UNRESOLVED_RESOURCE")):
            with self.subTest(field=field):
                mapping = deepcopy(original)
                mapping["source"][field] = replacement
                with self.assertRaises(SdkError) as error:
                    preset.preflight(self.source, self.native, mapping, renderer)
                self.assertEqual((error.exception.diagnostic.code, error.exception.pointer), (code, f"/source/{field}"))

    def test_source_binding_does_not_grant_receiver_access(self):
        mapping, renderer = self.draft(False)
        for asset, code in ((None, "SDK.UNRESOLVED_RESOURCE"), (b"different", "SDK.STALE_ARTIFACT")):
            with self.subTest(asset=asset), self.assertRaises(SdkError) as error:
                preset.preflight(self.source, self.external, mapping, renderer, asset)
            self.assertEqual(error.exception.diagnostic.code, code)
        with self.assertRaises(SdkError) as denied:
            preset.preflight(self.source, self.external, mapping, (renderer[0], "different"), self.asset)
        self.assertEqual(denied.exception.pointer, "/destination/renderer")

    def test_native_binding_checks_receiver_and_state_separately(self):
        mapping, renderer = self.draft(True)
        with self.assertRaises(SdkError) as stale:
            preset.preflight(self.source, self.external, mapping, renderer)
        self.assertEqual(stale.exception.pointer, "/destination/archiveSha256")
        mapping["destination"]["binding"]["sha256"] = "0" * 64
        with self.assertRaises(SdkError) as stale:
            preset.preflight(self.source, self.native, mapping, renderer)
        self.assertEqual(stale.exception.pointer, "/destination/binding/sha256")

    def test_structural_validation_rejects_path_fields_and_duplicate_keys(self):
        mapping, _ = self.draft(False)
        mapping["destination"]["binding"]["path"] = "local.sf2"
        with self.assertRaises(SdkError) as invalid:
            preset.read_map(mapping)
        self.assertEqual(invalid.exception.pointer, "/destination/binding")
        with self.assertRaises(SdkError):
            json.loads('{"draft":1,"draft":2}', object_pairs_hook=preset.unique_object)

    def test_recheck_requires_fresh_receipt_and_current_asset(self):
        mapping, renderer = self.draft(False)
        archives = (self.source, self.external)
        receipt = preset.preflight(*archives, mapping, renderer, self.asset)
        self.assertEqual(playback.recheck(archives, mapping, receipt, renderer, self.asset), (receipt, self.asset))
        stale = deepcopy(receipt)
        stale["binding"]["program"] = 43
        with self.assertRaises(SdkError) as error:
            playback.recheck(archives, mapping, stale, renderer, self.asset)
        self.assertEqual((error.exception.diagnostic.code, error.exception.pointer), ("SDK.STALE_ARTIFACT", "/receipt"))
        with self.assertRaises(SdkError) as error:
            playback.recheck(archives, mapping, receipt, renderer, None)
        self.assertEqual(error.exception.diagnostic.code, "SDK.UNRESOLVED_RESOURCE")

    def test_recheck_returns_bound_native_state(self):
        mapping, renderer = self.draft(True)
        archives = (self.source, self.native)
        receipt = preset.preflight(*archives, mapping, renderer)
        self.assertEqual(playback.recheck(archives, mapping, receipt, renderer, None), (receipt, self.state))

    def test_peer_difference_is_checked_even_when_each_capture_matches_reference(self):
        def wav(samples):
            target = BytesIO()
            with wave.open(target, "wb") as writer:
                writer.setparams((2, 3, audio.RATE, audio.FRAMES, "NONE", "not compressed"))
                writer.writeframes(b"".join(value.to_bytes(3, "little", signed=True) for value in samples))
            return target.getvalue()

        half, unity = list(audio.expected(0.5)), list(audio.expected(1))
        index = next(i for i in range(2 * (audio.START + audio.ATTACK), 2 * audio.END) if 2 * half[i] == unity[i])
        half_wave, silent = wav(half), wav([0] * len(half))
        half_pcm = audio.read_capture(half_wave)
        reopened = audio.verify_reopened_pcm(half_pcm, half_pcm)
        self.assertTrue(reopened["reopenedPcmIdentical"])
        self.assertEqual(reopened["maxPcm24CodeError"], 0)
        changed = half.copy()
        changed[index] += 2
        changed_pcm = audio.read_capture(wav(changed))
        with self.assertRaisesRegex(ValueError, "changed after reopening"):
            audio.verify_reopened_pcm(half_pcm, changed_pcm)
        with self.assertRaisesRegex(ValueError, "more than one PCM24 code"):
            audio.verify_reopened_pcm(changed_pcm, changed_pcm)
        captures = []
        for delta in (0, 1, -1):
            adjusted = unity.copy()
            adjusted[index] += delta
            capture = (half_wave, half_wave, wav(adjusted), silent)
            audio.verify(*capture)
            captures.append(capture)
        baseline, higher, lower = captures
        self.assertEqual(audio.verify_peers(baseline, higher)["betweenHostsMaxPcm24CodeError"]["unity"], 1)
        with self.assertRaisesRegex(ValueError, "'unity': 2"):
            audio.verify_peers(higher, lower)

    def test_frozen_receiver_preserves_send_tap_and_refuses_a_second_send(self):
        receiver = import_module("open-frozen-tracks")
        defaults = {"audioChannels": 2, "pan": 0, "mute": False, "solo": False,
                    "soloSafe": False, "deviceIds": [], "gainDb": 0}
        project = {"channels": [
            {**defaults, "id": "source", "kind": "track", "outputChannelId": "bus"},
            {**defaults, "id": "bus", "kind": "bus", "outputChannelId": "master", "gainDb": -6},
            {**defaults, "id": "master", "kind": "master"},
        ]}
        mixer = receiver.plan_mixer(project, "production.json", {"source"})
        self.assertEqual(mixer["sourceTap"], "preFader")
        self.assertEqual([(row["outputChannelId"], row["gainDb"]) for row in mixer["channels"]],
                         [("bus", 0), ("master", -6), (None, 0)])
        send = {"id": "send", "targetChannelId": "bus", "gainDb": 0, "preFader": True, "enabled": False}
        project["channels"][0]["sends"] = [send]
        mixer = receiver.plan_mixer(project, "production.json", {"source"})
        self.assertEqual(mixer["channels"][0]["send"], send)
        project["channels"][0]["sends"].append({**send, "id": "extra", "preFader": False})
        with self.assertRaises(receiver.UnsupportedMixer) as error:
            receiver.plan_mixer(project, "production.json", {"source"})
        self.assertEqual((error.exception.member_path, error.exception.pointer, error.exception.target_id),
                         ("production.json", "/channels/0/sends", "source"))

    def test_frozen_receiver_renders_distinct_pre_and_post_fader_taps(self):
        replay = import_module("check-frozen-track-replay")
        gain = -6.020599913279624
        pre = {"preFader": True, "gainDb": 0, "enabled": True}
        post = {**pre, "preFader": False}
        bus = {"channelId": "bus", "gainDb": gain}
        master = {"gainDb": 0}
        pcm = (16).to_bytes(3, "little", signed=True)
        silent = b"\0" * 3
        cases = ((pre, 0, 24), (pre, gain, 16), (post, 0, 24), (post, gain, 12),
                 ({**pre, "enabled": False}, gain, 8))
        for send, channel_gain, expected in cases:
            with self.subTest(send=send, channel_gain=channel_gain):
                inputs = [{"outputChannelId": "master", "gainDb": channel_gain, "send": send},
                          {"outputChannelId": "master", "gainDb": 0}]
                self.assertEqual(replay.sum_stems(pcm, silent, (inputs, bus, master)), [expected])

    def test_fallback_is_bound_to_reviewed_state_and_audio_interval(self):
        mapping, renderer = self.draft(True)
        binding = preset.preflight(self.source, self.native, mapping, renderer)

        def encode(value):
            return json.dumps(value).encode("utf-8")

        files = {"source.ostfp": self.source, "native.ostfp": self.native,
                 "native.map.json": encode(mapping), "native.receipt.json": encode(binding)}
        live, _ = fallback.audition_input(files)
        out = BytesIO()
        with wave.open(out, "wb") as writer:
            writer.setparams((2, 3, audio.RATE, audio.FRAMES, "NONE", "not compressed"))
            writer.writeframes(b"".join(value.to_bytes(3, "little", signed=True) for value in audio.expected(0.5)))
        rendered = out.getvalue()
        frozen = fallback.freeze(live, rendered, "lead-channel")
        receipt = {"scope": "mapped-preset-audition-fallback", "preset": binding, "liveSha256": fallback.digest(live),
                   "frozenSha256": fallback.digest(frozen), "waveSha256": fallback.digest(rendered),
                   "pcmSha256": fallback.digest(audio.read_capture(rendered)), "sourceFrameRange": [0, audio.FRAMES],
                   "sampleRateHz": audio.RATE}
        with TemporaryDirectory() as directory:
            root = Path(directory)
            for name, data in {**files, "linear.ostfp": live, "frozen.ostfp": frozen}.items():
                (root / name).write_bytes(data)
            seal = encode(receipt)
            (root / "handoff.json").write_bytes(seal)
            self.assertEqual(fallback.receive(root, root, fallback.digest(seal), native_available=False)[0], rendered)
            self.assertIsNone(fallback.receive(root, root, fallback.digest(seal), native_available=True)[0])
            inventory = {"format": fallback.INVENTORY_FORMAT, "rendererKind": binding["renderer"]["kind"],
                         "rendererIds": [binding["renderer"]["id"] + "-different"]}
            wav, missing = fallback.receive(root, root, fallback.digest(seal), native_inventory=encode(inventory))
            self.assertEqual(wav, rendered)
            self.assertEqual(missing["nativeDiscovery"]["status"], "not-listed")
            inventory["rendererIds"].append(binding["renderer"]["id"])
            wav, available = fallback.receive(root, root, fallback.digest(seal), native_inventory=encode(inventory))
            self.assertIsNone(wav)
            self.assertEqual(available["nativeDiscovery"]["status"], "listed")
            native, state = fallback.open_frozen(frozen, seal, fallback.digest(seal), encode(inventory))
            self.assertEqual(native["auditionNote"], {"pitch": 69, "velocity": 80, "frameRange": [1000, 4075]})
            self.assertEqual(fallback.digest(state), binding["asset"]["sha256"])
            inventory["rendererIds"] = []
            retained, direct_wav = fallback.open_frozen(frozen, seal, fallback.digest(seal), encode(inventory))
            self.assertEqual(retained["status"], "retained-audio")
            self.assertEqual(direct_wav, rendered)
            tracks = import_module("open-frozen-tracks")
            track_review = {"channelId": "lead-channel", "renderId": fallback.RENDER_ID, "endTick": audio.FRAMES,
                            "inputSha256": receipt["liveSha256"], "renderer": binding["renderer"],
                            "stateSha256": binding["asset"]["sha256"], "waveSha256": receipt["waveSha256"]}
            reviewed = {"format": tracks.REVIEW_FORMAT, "archiveSha256": receipt["frozenSha256"],
                        "tracks": [track_review]}
            reviewed_bytes = encode(reviewed)
            plan, payloads = tracks.prepare(frozen, reviewed_bytes, fallback.digest(reviewed_bytes),
                                            {inventory["rendererKind"]: encode(inventory)})
            self.assertEqual(payloads[plan["tracks"][0]["path"]], rendered)
            warning, = plan["diagnostics"]
            self.assertEqual((warning["code"], warning["pointer"]), ("SDK.UNRESOLVED_RESOURCE", "/externalAssets/0"))
            inventory["rendererIds"] = [binding["renderer"]["id"]]
            inventories = {inventory["rendererKind"]: encode(inventory)}
            default, _ = tracks.prepare(frozen, reviewed_bytes, fallback.digest(reviewed_bytes), inventories)
            self.assertEqual(default["tracks"][0]["selection"], "native-state")
            selected, data = tracks.prepare(frozen, reviewed_bytes, fallback.digest(reviewed_bytes), inventories,
                                            retain_channels=["lead-channel"])
            row, = selected["tracks"]
            self.assertEqual(row["selection"], "retained-audio")
            self.assertEqual(row["nativeDiscovery"]["status"], "listed")
            self.assertEqual(row["savedNativeState"]["sha256"], binding["asset"]["sha256"])
            self.assertEqual(data[row["path"]], rendered)
            no_scan, payload = tracks.prepare(frozen, reviewed_bytes, fallback.digest(reviewed_bytes), {},
                                               retain_channels=["lead-channel"])
            [selected_without_scan] = no_scan["tracks"]
            self.assertEqual(selected_without_scan["nativeDiscovery"],
                             {"status": "not-scanned", "renderer": binding["renderer"]})
            self.assertEqual(selected_without_scan["savedNativeState"], row["savedNativeState"])
            self.assertEqual(payload[selected_without_scan["path"]], rendered)
            with self.assertRaises(tracks.MissingRendererInventory) as unscanned:
                tracks.prepare(frozen, reviewed_bytes, fallback.digest(reviewed_bytes), {})
            self.assertEqual((unscanned.exception.channel_id, unscanned.exception.pointer),
                             ("lead-channel", "/tracks/0"))
            refusal = {"format": tracks.RESTORE_FORMAT, "status": "state-refused", "channelId": "lead-channel",
                       "archiveSha256": receipt["frozenSha256"], "reviewSha256": fallback.digest(reviewed_bytes),
                       "renderer": binding["renderer"], "inventorySha256": fallback.digest(inventories["clap"]),
                       "state": row["savedNativeState"]}
            refused_bytes = encode(refusal)
            received, selected = tracks.prepare(
                frozen, reviewed_bytes, fallback.digest(reviewed_bytes), inventories,
                restore_receipt=(refused_bytes, fallback.digest(refused_bytes)),
            )
            [route] = received["tracks"]
            self.assertEqual((route["selection"], route["selectionReason"]), ("retained-audio", "native-state-refused"))
            self.assertEqual(route["savedNativeState"], row["savedNativeState"])
            self.assertEqual(selected[route["path"]], rendered)
            mismatch = {**refusal, "status": "state-readback-mismatch",
                        "readbackState": {"sha256": "a" * 64, "byteLength": 12}}
            mismatch_bytes = encode(mismatch)
            received, selected = tracks.prepare(
                frozen, reviewed_bytes, fallback.digest(reviewed_bytes), inventories,
                restore_receipt=(mismatch_bytes, fallback.digest(mismatch_bytes)),
            )
            [route] = received["tracks"]
            self.assertEqual(route["selectionReason"], "native-state-readback-mismatch")
            self.assertEqual(route["nativeReadbackState"], mismatch["readbackState"])
            self.assertEqual(selected[route["path"]], rendered)
            matching = encode({**mismatch, "readbackState": binding["asset"]})
            with self.assertRaises(SdkError) as error:
                tracks.prepare(frozen, reviewed_bytes, fallback.digest(reviewed_bytes), inventories,
                               restore_receipt=(matching, fallback.digest(matching)))
            self.assertEqual(error.exception.pointer, "/restoreReceipt/readbackState")
            def changed_audition(delta):
                with wave.open(BytesIO(rendered), "rb") as reader:
                    parameters = reader.getparams()
                    pcm = bytearray(reader.readframes(reader.getnframes()))
                pcm[3:6] = delta.to_bytes(3, "little", signed=True)
                target = BytesIO()
                with wave.open(target, "wb") as writer:
                    writer.setparams(parameters)
                    writer.writeframes(pcm)
                return target.getvalue()

            for delta in (1, 2):
                wav = changed_audition(delta)
                observation = {"waveSha256": fallback.digest(wav), "tap": "preFader", "startFrame": 0}
                audition_receipt = encode({**refusal, "status": "audition-mismatch", "readbackState": binding["asset"],
                                           "audition": observation})
                options = {"restore_receipt": (audition_receipt, fallback.digest(audition_receipt)),
                           "native_audition": wav}
                if delta == 1:
                    with self.assertRaises(SdkError) as error:
                        tracks.prepare(frozen, reviewed_bytes, fallback.digest(reviewed_bytes), inventories, **options)
                    self.assertEqual(error.exception.pointer, "/nativeAudition")
                else:
                    received, selected = tracks.prepare(
                        frozen, reviewed_bytes, fallback.digest(reviewed_bytes), inventories, **options)
                    [route] = received["tracks"]
                    self.assertEqual(route["selectionReason"], "native-audition-mismatch")
                    self.assertEqual((route["nativeAudition"]["firstDifferentFrame"],
                                      route["nativeAudition"]["firstDifferentChannel"]), (0, 1))
                    self.assertEqual(selected[route["path"]], rendered)
            for field, invalid in (("inventorySha256", "0" * 64), ("archiveSha256", "0" * 64),
                                   ("state", {**refusal["state"], "sha256": "0" * 64})):
                wrong = encode({**refusal, field: invalid})
                with self.subTest(restore_receipt=field), self.assertRaises(SdkError) as error:
                    tracks.prepare(frozen, reviewed_bytes, fallback.digest(reviewed_bytes), inventories,
                                   restore_receipt=(wrong, fallback.digest(wrong)))
                self.assertEqual(error.exception.diagnostic.code, "SDK.STALE_ARTIFACT")
            with self.assertRaises(SdkError) as error:
                tracks.prepare(frozen, reviewed_bytes, fallback.digest(reviewed_bytes), inventories,
                               restore_receipt=(refused_bytes, "0" * 64))
            self.assertEqual(error.exception.diagnostic.code, "SDK.STALE_ARTIFACT")
            for invalid in (["absent-channel"], ["lead-channel", "lead-channel"]):
                with self.subTest(retain_channels=invalid), self.assertRaises(SdkError) as error:
                    tracks.prepare(frozen, reviewed_bytes, fallback.digest(reviewed_bytes), inventories,
                                   retain_channels=invalid)
                self.assertEqual(error.exception.diagnostic.code, "SDK.INVALID_ARGUMENT")
            inventory["rendererIds"] = []
            for field, wrong_value in (("stateSha256", "0" * 64), ("waveSha256", "0" * 64),
                                       ("inputSha256", "0" * 64), ("endTick", audio.FRAMES - 1)):
                modified = encode({**reviewed, "tracks": [{**track_review, field: wrong_value}]})
                with self.subTest(field=field), self.assertRaises(SdkError) as error:
                    tracks.prepare(frozen, modified, fallback.digest(modified),
                                   {inventory["rendererKind"]: encode(inventory)})
                self.assertEqual((error.exception.diagnostic.code, error.exception.pointer),
                                 ("SDK.STALE_ARTIFACT", "/tracks/0"))
            reviewed["tracks"].append(track_review)
            duplicated = encode(reviewed)
            with self.assertRaises(SdkError) as error:
                tracks.prepare(frozen, duplicated, fallback.digest(duplicated),
                               {inventory["rendererKind"]: encode(inventory)})
            self.assertEqual(error.exception.pointer, "/tracks")
            wrong_state = {**receipt, "preset": {**binding, "asset": {**binding["asset"], "sha256": "0" * 64}}}
            wrong_seal = encode(wrong_state)
            with self.assertRaises(SdkError) as error:
                fallback.open_frozen(frozen, wrong_seal, fallback.digest(wrong_seal), encode(inventory))
            self.assertEqual(error.exception.pointer, "/preset/asset")
            for invalid, code in (({**inventory, "rendererKind": "vst3"}, "SDK.UNSUPPORTED_FORMAT"),
                                  ({**inventory, "rendererIds": ["duplicate", "duplicate"]}, "SDK.INVALID_DOCUMENT")):
                with self.subTest(inventory=invalid), self.assertRaises(SdkError) as error:
                    fallback.receive(root, root, fallback.digest(seal), native_inventory=encode(invalid))
                self.assertEqual(error.exception.diagnostic.code, code)
            receipt["sourceFrameRange"] = [1, audio.FRAMES]
            wrong = encode(receipt)
            (root / "handoff.json").write_bytes(wrong)
            with self.assertRaises(SdkError) as error:
                fallback.receive(root, root, fallback.digest(wrong), native_available=False)
            self.assertEqual((error.exception.diagnostic.code, error.exception.pointer), ("SDK.STALE_ARTIFACT", "/preset"))


if __name__ == "__main__":
    main()
