# OSTF SDK 1.1.13

[![English](../../../../images/nav/lang-en.svg)](SDK-1.1.13.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-1.1.13.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-1.1.13.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-1.1.13.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../releases/SDK-1.1.13.md)



SDK 1.1.13 is a compatible patch for OSTF 6.0.0. The nine stable SDK 1.0 operations and both C ABI revisions carry forward.

The supplied test fixture replays two independent Windows DAW master captures. It checks restoration, withdrawal and a separate-process reopen. The second host also captures an enable event within a region that would otherwise be audible.

The calibrated callback trace separately reports Debug CRT allocation and free counters on the callback thread and process-level I/O counters. The tested playing windows had no increments. Hardware output and blocking waits require independent measurements.

The tagged commit passed distribution and native acceptance on Windows, Ubuntu and macOS. The sizes and SHA-256 digests of all six public downloads matched the verified artifacts.

[GitHub Releases](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.13) · [Distribution CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49734225156) · [Publication receipt](../../../../releases/receipts/SDK-1.1.13.json)

[Acceptance fixture](../../../../../examples/sdk/fixtures/retained-preset-host-acceptance.zip) · [Adoption guide](../SDK_ADOPTION.md) · [SDK scope](../../../../../sdk/SCOPE.json) · [API reference](../../../../../sdk/reference/README.md)
