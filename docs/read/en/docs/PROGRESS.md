<a id="開発引き継ぎ記録"></a>
# Development and verification log

[![English](../../../images/nav/lang-en.svg)](PROGRESS.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../PROGRESS.md)

[Pitch-guided extraction](../sdk/source-separation/README.md#pitch-guided) · [2026.12.21-rc.3 pre-release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.21-rc.3) · In the Python --refine-harmonics example, false changes fell from 16 to zero across 64 synthetic mixtures lasting 80–200 ms. All 16 solo decay controls corrected ±25 cent offsets.

[Pitch-guided extraction](../sdk/source-separation/README.md#pitch-guided) · [2026.12.21-rc.2 pre-release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.21-rc.2) · The Python --refine-harmonics example reduced false guide changes from 16 to 0 in 32 synthetic mixtures. Across four takes by another singer, target error fell in 7 of 8 detuned cases compared with the uncorrected guide.

[Pitch-guided extraction](../sdk/source-separation/README.md#pitch-guided) · [2026.12.21-rc.1 pre-release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.21-rc.1) · The Python example adds --refine-harmonics. Target error fell in all 24 detuned cases across four VocalSet vowels. Backing leakage increased by up to 2.49 dB.

[Pitch-guided extraction](../sdk/source-separation/README.md#pitch-guided) · [2026.12.20-rc.6 pre-release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.20-rc.6) · The Python example steady-phase/3 accepts stable pitches with exponential decay. Corrections of a +25 cent offset on a synthetic 220 Hz tone rose from 6 to 12 of 12 cases. No false corrections occurred in 96 neighbor tests.

[Pitch-guided extraction](../sdk/source-separation/README.md#pitch-guided) · [2026.12.20-rc.5 pre-release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.20-rc.5) · The Python example uses steady-phase/2 to reduce false corrections. With a 220 Hz target and a 218 or 222 Hz neighbor, changes to the correct guide fell from 30 to 0 across 48 cases.

[Pitch-guided extraction](../sdk/source-separation/README.md#pitch-guided) · [2026.12.20-rc.4 pre-release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.20-rc.4) · Optional guide refinement in the Python example. For a 220 Hz tone with 277 Hz accompaniment, target error fell at ±25 and ±50 cents. The residual strike stayed at frame 72000 with 95.83% peak amplitude. Four VocalSet vowels at +25 cents were unchanged. No continuous tracking or instrument identification.

[Pitch-guided extraction](../sdk/source-separation/README.md#pitch-guided) · [Source Separation 2026.12.20-rc.3 pre-release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.20-rc.3). Three partitions matched in shared and static Windows x64 C hosts. Measured four VocalSet excerpts. Unison and harmonics pass. No instrument isolation, other OS or DAW qualification.

[Separation results](../sdk/source-separation/README.md#separation-result) · Separate HPSS and instrument-stem capabilities. Windows x64 installed C hosts passed shared and static builds, 44 blocks and partial failures. Python verified paired WAV and JSON delivery and rollback. Instrument methods are unavailable and unevaluated.


[Score layout 0.1.0-rc.1 preview](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/score-layout-v0.1.0-rc.1) · Windows 10.0.22621 · Python 3.12.14 · [3 + 5](../../../releases/receipts/score-layout-v0.1.0-rc.1.json)

[SDK 1.1.27](releases/SDK-1.1.27.md) · OSTF 6.0.0 · [sdk-v1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [3c0c143b745a](../../../releases/receipts/SDK-1.1.27.json) · [CI 28/28](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50569596968)

| Entries (oldest = 1) | Dates | First heading on this page |
|---|---|---|
| [3701–3724](PROGRESS-038.md) | 2026-12-20 | 2026-12-20 OSTFPの操作別判定と復元を公開SDKで照合 |
| [3601–3700](PROGRESS-037.md) | 2026-12-19 – 2026-12-20 | 2026-12-20 · mano から「あの」への声帯音源と音量 |
| [3501–3600](PROGRESS-036.md) | 2026-12-17 – 2026-12-19 | 「かさ」と「かざ」の短い子音 |
| [3401–3500](PROGRESS-035.md) | — | Use the reviewed OSTFP identity before reading retained delivery files |
| [3301–3400](PROGRESS-034.md) | — | Reverify the same OSTF-derived Tuning state in two DAWs |
| [3201–3300](PROGRESS-033.md) | — | Verify saved gain steps and filter/delay processing order |
| [3101–3200](PROGRESS-032.md) | — | Distinguish unavailable intervals from PCM differences with packet timestamps |
| [3001–3100](PROGRESS-031.md) | — | Measure the CLAP sidechain callback at three rates |
| [2901–3000](PROGRESS-030.md) | — | Check the WAV and processing settings against the preview |
| [2801–2900](PROGRESS-029.md) | — | Verify preservation of saved AAX data outside the native operation scope |
| [2701–2800](PROGRESS-028.md) | — | Reopen the OSTFP with only VST3 after removing CLAP |
| [2601–2700](PROGRESS-027.md) | — | Save Core and its Tool reference in the same host revision |
| [2501–2600](PROGRESS-026.md) | — | Replay sidechain projects from other operating systems on Linux |
| [2401–2500](PROGRESS-025.md) | — | Preserve a mono track routed to a stereo Bus in Visit edits |
| [2301–2400](PROGRESS-024.md) | — | Save a sidechain connection gain through the SDK |
| [2201–2300](PROGRESS-023.md) | — | Render Portable DSP C instruments directly into separate channel buffers |
| [2101–2200](PROGRESS-022.md) | — | List all 100 archive 014 entries in the four language indexes |
| [2001–2100](PROGRESS-021.md) | — | Generate four bars using the project’s clip IDs |
| [1901–2000](PROGRESS-020.md) | — | Replay published native Tools checkpoint evidence on Linux |
| [1801–1900](PROGRESS-019.md) | — | Remove DC offset from a 24-bit WAV |
| [1701–1800](PROGRESS-018.md) | — | Place kick and snare on eighth-note positions in 6/8 |
| [1601–1700](PROGRESS-017.md) | — | Use a monophonic sine voice in a standalone C++ application |
| [1501–1600](PROGRESS-016.md) | — | Compare gain clipping counts with WAV endpoint counts |
| [1401–1500](PROGRESS-015.md) | — | Verify the acceptance record for a recording-region tempo change |
| [1301–1400](PROGRESS-014.md) | — | Update the title while the harmony reader is behind |
| [1201–1300](PROGRESS-013.md) | 2026-11-30 | Check a take against an audio reference inside the project |
| [1101–1200](PROGRESS-012.md) | — | Report the MIDI take reference failing before moving |
| [1001–1100](PROGRESS-011.md) | — | Distinguish Render re-publishing and unknown extensions reviews |
| [901–1000](PROGRESS-010.md) | — | C++ Direction Summary to get the vocalFreedom settings and candidates |
| [801–900](PROGRESS-009.md) | 2026-11-29 | Fixed 5.4.0 Validator also check the song references |
| [701–800](PROGRESS-008.md) | 2026-11-29 | 2026-11-29 — View Rust SDK’s Expression, Generation and Reproducibility asset |
| [601–700](PROGRESS-007.md) | 2026-11-28 – 2026-11-29 | 2026-11-29 — CandidateProduction with OSTFP limited velocity storage checked |
| [501–600](PROGRESS-006.md) | 2026-11-28 | 2026-11-28 — Certificate of CLI Render History. |
| [401–500](PROGRESS-005.md) | 2026-11-28 | 2026-11-28 — Sound Take Section Binding, Derivate, Output, Retention |
| [301–400](PROGRESS-004.md) | 2026-11-27 – 2026-11-28 | 2026-11-28 — Testing the integrity and reference of the OSTFP asset. |
| [201–300](PROGRESS-003.md) | 2026-11-27 | 2026-11-27 — Conversion of Interchange. |
| [101–200](PROGRESS-002.md) | 2026-11-27 | 2026-11-27 — M5 Distributed Session starts and stops |
| [1–100](PROGRESS-001.md) | 2026-11-26 – 2026-11-27 | 2026-11-27 — M3's Lite Conversion Numerical Testing and Unification of UTF-8 Output |
