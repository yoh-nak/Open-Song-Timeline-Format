# SPDX-License-Identifier: MIT
"""Acceptance examples for prepared C ABI discovery and receipt scope."""

from pathlib import Path
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from portable_dsp_runtime_inventory import check_endpoint, check_runtime


IDENTITY = {"byteLength": 16, "sha256": "0" * 64}
LIBRARY = Path(__file__)
PROCESSOR = "mono-sidechain-compressor"


class RuntimeInventoryTests(unittest.TestCase):
    def test_abi_mismatch_reports_observed_abi_without_querying_other_symbols(self):
        library = SimpleNamespace(portable_dsp_c_abi_version=lambda: 9)
        with patch("portable_dsp_runtime_inventory.ctypes.CDLL", return_value=library):
            result = check_runtime(LIBRARY, PROCESSOR)
        self.assertEqual(result["status"], "blocked")
        self.assertEqual(result["abiVersion"], 9)
        self.assertEqual(result["findings"][0]["code"], "native-abi-version-mismatch")

    def test_capability_alone_does_not_establish_callable_path(self):
        library = SimpleNamespace(portable_dsp_c_abi_version=lambda: 1,
                                  portable_dsp_c_capability_id=lambda i: b"compressor-sidechain" if i == 0 else None)
        with patch("portable_dsp_runtime_inventory.ctypes.CDLL", return_value=library):
            result = check_runtime(LIBRARY, PROCESSOR)
        self.assertEqual(result["status"], "blocked")
        self.assertEqual(result["capabilityIds"], ["compressor-sidechain"])
        self.assertIn("portable_dsp_c_compressor_process_sidechain",
                      {row["targetId"] for row in result["findings"] if row["code"] == "native-export-missing"})

    def test_duplicate_capabilities_are_refused(self):
        library = SimpleNamespace(portable_dsp_c_abi_version=lambda: 1,
                                  portable_dsp_c_capability_id=lambda _: b"compressor-sidechain")
        with patch("portable_dsp_runtime_inventory.ctypes.CDLL", return_value=library):
            result = check_runtime(LIBRARY, PROCESSOR)
        self.assertEqual(result["status"], "blocked")
        self.assertEqual(result["findings"][0]["pointer"], "/nativeRuntime/capabilityIds")

    def test_endpoint_requires_same_library_processor_rate_and_width(self):
        observed = {"sampleRateHz": 48000, "channels": 2, "renderBlocks": 150}
        report = {"binaries": {"library": IDENTITY, "probe": IDENTITY}, "fixture": PROCESSOR,
                  "environment": {"os": "Windows"}, "observation": observed,
                  "assessment": {"endpoint": "observed", "timing": "within-observed-block-durations",
                                 "remainingChecks": ["independent-host"]}}
        runtime = {"status": "available", "libraryIdentity": IDENTITY}
        with patch("portable_dsp_runtime_inventory.load_json", return_value=report), \
                patch("portable_dsp_runtime_inventory.verify") as verify:
            match = check_endpoint(LIBRARY, runtime, PROCESSOR, 48000, 2, LIBRARY, LIBRARY)
            verify.assert_called_once_with(LIBRARY, LIBRARY, report)
            self.assertEqual(match["status"], "reference-observation")
            self.assertEqual(match["remainingChecks"], ["independent-host"])
            self.assertEqual(match["rateBinding"], {"clientSampleRateHz": 48000})
            for processor, rate, channels in (("gain-filter-delay", 48000, 2),
                                              (PROCESSOR, 44100, 2), (PROCESSOR, 48000, 1)):
                mismatch = check_endpoint(LIBRARY, runtime, processor, rate, channels, LIBRARY, LIBRARY)
                self.assertEqual(mismatch["finding"]["code"], "endpoint-evidence-mismatch")
            changed = {"status": "available", "libraryIdentity": {"sha256": "1" * 64}}
            self.assertEqual(check_endpoint(LIBRARY, changed, PROCESSOR, 48000, 2, LIBRARY, LIBRARY)["status"], "refused")
            verify.side_effect = ValueError("Changed executable")
            self.assertEqual(check_endpoint(LIBRARY, runtime, PROCESSOR, 48000, 2, LIBRARY, LIBRARY)["status"], "refused")

    def test_verified_endpoint_exposes_client_and_mix_clocks_separately(self):
        report = {
            "binaries": {"library": IDENTITY, "probe": IDENTITY}, "fixture": PROCESSOR, "environment": {},
            "observation": {"sampleRateHz": 44100, "channels": 2, "renderBlocks": 20,
                            "endpointMixRateHz": 48000, "sharedModeRateConversion": True,
                            "minBlockFrames": 441, "maxBlockFrames": 448},
            "assessment": {"endpoint": "observed", "timing": "within-observed-block-durations",
                           "remainingChecks": ["independent-host"]},
        }
        runtime = {"status": "available", "libraryIdentity": IDENTITY}
        with patch("portable_dsp_runtime_inventory.load_json", return_value=report), \
                patch("portable_dsp_runtime_inventory.verify"):
            endpoint = check_endpoint(LIBRARY, runtime, PROCESSOR, 44100, 2, LIBRARY, LIBRARY)
        self.assertEqual(endpoint["rateBinding"], {"clientSampleRateHz": 44100, "mixSampleRateHz": 48000,
                                                 "sharedModeConversion": True, "blockFramesRange": [441, 448]})

    def test_clap_endpoint_requires_matching_reference_library_and_fixture(self):
        module = LIBRARY.with_suffix(".clap")
        report = {"binaries": {"referenceLibrary": IDENTITY, "probe": IDENTITY, "module": IDENTITY},
                  "fixture": "clap-mono-sidechain-compressor", "environment": {},
                  "observation": {"sampleRateHz": 48000, "channels": 2, "renderBlocks": 300},
                  "assessment": {"endpoint": "observed", "timing": "within-observed-block-durations",
                                 "remainingChecks": ["independent-host"]}}
        runtime = {"status": "available", "libraryIdentity": IDENTITY}
        with (
            patch("portable_dsp_runtime_inventory.load_json", return_value=report),
            patch("portable_dsp_runtime_inventory.verify") as verify,
        ):
            accepted = check_endpoint(LIBRARY, runtime, PROCESSOR, 48000, 2, LIBRARY, LIBRARY, clap_module=module)
            verify.assert_called_once_with(LIBRARY, module, report, reference_library=LIBRARY)
            self.assertEqual((accepted["status"], accepted["format"]), ("reference-observation", "clap"))
            self.assertEqual(accepted["moduleIdentity"], IDENTITY)
            report["binaries"]["referenceLibrary"] = {"sha256": "1" * 64}
            refused = check_endpoint(LIBRARY, runtime, PROCESSOR, 48000, 2, LIBRARY, LIBRARY, clap_module=module)
            self.assertIn("different library bytes", refused["finding"]["cause"])
            report["binaries"]["referenceLibrary"] = IDENTITY
            report["fixture"] = "clap-gain-filter-delay"
            refused = check_endpoint(LIBRARY, runtime, PROCESSOR, 48000, 2, LIBRARY, LIBRARY, clap_module=module)
            self.assertIn("different processor path", refused["finding"]["cause"])


if __name__ == "__main__":
    unittest.main()
