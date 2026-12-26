<a id="rust-sdk-development-preview"></a>

# Rust SDK

[![English](../../../../images/nav/lang-en.svg)](README.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/sdk/rust/README.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/sdk/rust/README.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/sdk/rust/README.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../sdk/rust/README.md)



<a id="ostfp-stable-reading"></a>

## Stable OSTFP reading

The stable source contract covers bounded OSTFP 1.4.0/Core 5.4.0 and OSTFP 2.0.0/Core 6.0.0 reading. It covers ZIP32 with supported stored or Deflate members and ASCII paths. Project editing, media playback, ZIP64 and the remaining interfaces have separate scope.

Use `inspect_ostfp_stored_zip` or pass a host raw-Deflate inflater to `inspect_ostfp_zip32`. Keep the archive inspection alive when borrowing exact member bytes. Verify the Score with `verify_ostfp_manifest_members`, `decode_ostfp_manifest_json` and `sha256`, then call `inspect_score_overview` on the verified bytes.

[Compatibility scope](../../../../../sdk/SCOPE.json) · [SDK 1.1.27](../../../../releases/receipts/SDK-1.1.27.json)

Read the title and track names of an OSTF score for a Rust song catalog.

<a id="package-c-binary-boundary"></a>

## Use a compatible Package C DLL from a Rust executable

The Rust source contract covers recompiling a Rust application. For Windows x64 applications that need to swap a compatible OSTFP reader DLL while keeping the Rust executable fixed, use the versioned Package C ABI 1. The independent example checks the version and required exports before requesting a reviewed-opening report. [Rust consumer and replay](../../examples/sdk/package-c-rust/README.md)

The stable Score C ABI v1 covers title reads from standalone Core scores. A compiled client can load a compatible Rust-built shared library for the same OS and architecture. Direct reuse of native Rust libraries across compiler versions remains dependent on the compiler. [Score C ABI compatibility and replay](score-c-abi/README.md) · [Compiler diagnostic E0514](https://doc.rust-lang.org/error_codes/E0514.html)

## Use the crate from a separate application

Build a local Cargo archive from the repository root. The Cargo archive is for local use.

```sh
cargo package --offline --locked --manifest-path sdk/rust/Cargo.toml
```

Extract the resulting crate archive into a source directory. Add a path dependency pointing to that directory in the application's Cargo.toml. It contains the Rust sources, the license, and a small score with two tempos and a pinned resource for offline tests.

To repeat the standalone checks from your own Cargo project, copy the packaged `tests/functional_groups.rs` and `tests/fixtures/functional-groups.ostf` into the same relative locations in that project. Run `cargo test --offline --test functional_groups` there to check the functional imports, exact sample frames and resource validation.

```toml
[dependencies]
ostf-sdk-development = { path = "../ostf-rust-preview" }
```

Use the [song summary example](../../../../../sdk/rust/examples/song_summary.rs) as the application's entry point. Build with cargo build --offline and pass a Core file to read the song title and track names. The separate project needs no TypeScript or Python SDK to read the score.

## Place a selection on the audio sample grid

At 44,100 Hz the first beat in this file spans 42,336 frames and the second spans 21,168. Together they occupy 63,504 frames. Selecting only the first tick yields 441/10 frames (44.1). A host can keep the fraction until it needs an integer boundary for a waveform or buffer.

`elapsed_sample_frames(&song, start_tick, end_tick, sample_rate_hz)`

Pass the original Core bytes, the inclusive start tick, the exclusive end tick and the sample rate in Hz (1–768000). The Rust preview reads the original decimal tempo numbers for Core 5.4.0 and 6.0.0. The reduced numerator and denominator must each fit in an unsigned 64-bit integer. Decimal coefficients, powers of ten and intermediate products are bounded by unsigned 128-bit arithmetic. The calculation checks the score clock and uses source positions, including when a performance plan repeats a passage.

An empty valid selection yields 0/1. A reversed range or invalid sample rate gives SDK.INVALID_ARGUMENT. An unordered clock or a tempo outside (0,1000] gives SDK.INVALID_STRUCTURE. A valid clock beyond the arithmetic bounds gives SDK.RESOURCE_LIMIT.

```sh
cargo run --offline --manifest-path sdk/rust/Cargo.toml --example selection_time -- examples/sdk/decimal-clocks.candidate.ostf 0 1 44100
```

```text
441/10 frames
```

## Show the duration of a selection in a Rust editor

The example file has 960 ticks per quarter note. The first beat at 62.5 BPM lasts 0.96 seconds. The next beat at 125 BPM lasts 0.48 seconds. The Rust preview reports 1.44 seconds when you select both beats. The calculation follows source score ticks. A repeated passage in a performance plan has its own playback positions.

```sh
cargo run --offline --manifest-path sdk/rust/Cargo.toml --example selection_time -- examples/sdk/decimal-clocks.candidate.ostf 0 1920
```

```text
1.440000 s
```

`elapsed_score_seconds(&score, start_tick, end_tick)`

Pass a parsed ScoreOverview and a start and end tick. A tempo change at the start applies immediately. A change at the end belongs to the following selection. An empty range yields zero. A nonempty range needs an active tempo at its start. Reversed ranges, invalid tempo maps and results outside finite floating-point seconds return diagnostics.

![Each beat spans 960 ticks. At 62.5 BPM the first lasts twice as long as the second beat at 125 BPM.](../../../../images/workflows/selection-time.svg)

[selection_time.rs](../../../../../sdk/rust/examples/selection_time.rs) · [Core](../../../../../examples/sdk/decimal-clocks.candidate.ostf)

## Identify a recording chosen by the user

A musician reconnects a missing take in a song library. Daybreak and its alternate take are both 15 seconds long. Choose the score, its resource ID and a file. The Rust preview measures the selected bytes and checks the saved SHA-256 before the host marks the take as available.

![Daybreak takes](../../../../images/workshop/recording-identity.svg)

```sh
cargo run --offline --manifest-path sdk/rust/Cargo.toml --example check_recording -- examples/sdk/workshop/daybreak-with-audio.ostf daybreak.preview examples/sdk/workshop/song/base.wav
```

Try variation.wav as the selected file. The example exits with SDK.STALE_ARTIFACT. A declaration without a digest yields a measured identity and the message “No saved SHA-256”. The saved URI is displayed for reference. Only the two paths passed on the command line are opened.

[check_recording.rs](../../../../../sdk/rust/examples/check_recording.rs)

## List a song while its recording is offline

The Rust preview reads the title and track names from the standalone score. Daybreak produces the same listing when the recording is missing, when the same-length alternate take is present, and when the original recording is present. A library can display that listing immediately. To mark audio as available and verified, check the selected recording against its resource declaration separately.

```sh
cargo run --offline --manifest-path sdk/rust/Cargo.toml --example song_summary -- examples/sdk/workshop/daybreak-with-audio.ostf
```

[Daybreak](../../../../OVERVIEW.md#standalone-media) · [Rust](../../../../../sdk/rust/examples/song_summary.rs) · [SHA-256](../../../../../examples/sdk/workshop/check-recording.py)

[Choose an SDK for your app and try the C++ and Rust examples](../../../../OVERVIEW.md#choose-sdk)

[Illustrated API reference](../reference/rust/README.md)

This dependency-free crate provides the original-byte storage needed by readers and editors. It captures a private copy within a caller-supplied byte limit and supports bounded half-open range copies. Counts use the same nonnegative safe-integer bound and error precedence as the TypeScript and Python SDKs.

```text
cargo test --manifest-path sdk/rust/Cargo.toml
```

`inspect_ostfp_prefix(&bytes, max_byte_length)` captures the original bytes and identifies the stored `mimetype` member and following `manifest.json` local header. It checks the leading media type and reports malformed or unsupported headers.

`inspect_ostfp_stored_zip` also validates the central directory, local headers, CRCs and signed or unsigned data descriptors in single-disk, uncompressed ZIP32 with ordinary ASCII file names. Use `inspect_ostfp_zip32` with a host raw-Deflate callback to read compressed members. Use `inspect_ostfp_zip` for the supported single-disk ZIP64 layout, including 64-bit data descriptors. The callback receives a fixed-size output slice and must report success only when it consumes all input and fills that slice. These APIs retain the archive and expose bounded, immutable member slices.

`verify_ostfp_manifest_members` accepts a strict JSON decoder and SHA-256 callback. Pass the SDK's `decode_ostfp_manifest_json` and `sha256` for the bundled implementations. The decoder rejects duplicate keys, invalid UTF-8 and trailing data, caps nesting at 64, and accepts plain nonnegative integer tokens for declared byte lengths. The verifier checks the 5.4 or 6.0 candidate version pair, local declarations, lengths and hashes, then returns the exact Score bytes. Musical reference resolution and full format validation remain open. [FIPS 180-4](https://csrc.nist.gov/pubs/fips/180-4/upd1/final)

Use `validation::preflight_ostfp_external_assets` after a host selects external assets and captures their bytes. Pass the ZIP inspection, a slice of asset IDs and byte slices, and the Manifest, member and aggregate asset limits. The result carries the original archive identity, structured findings and missing optional IDs. A host uses this identity check before resolving document bindings or offering playback.

The `check_ostfp_external_assets` example reads stored ZIP fixtures and can join the shared handoff replay with `--rust-reader`. Applications can prepare a Deflate ZIP inspection through the existing host callback. [Shared handoff example](../../docs/SDK_ADOPTION.md#open-a-project-with-authorized-external-bytes)

Use `inspect_ostfp_manifest_bindings` for verified local asset lookup by ID or by the exact tuple of document path, resource kind and resource ID. Call `declared_resource` to also check the referenced declaration inside Score, Production Session, Portable DSP, Musical Expression, or the 5.4 Generation and Reproducibility profiles before returning asset bytes. The 5.4 Reproducibility dependency graph is checked for missing IDs, duplicate edges and cycles. This lookup verifies one bound asset. Full document semantics remain open.

For candidate OSTFP 2.0.0, the binding reader checks companion role uniqueness, family/version pairs and binding ownership. Call `verify_candidate_companion_score_pins` to check Score pins and any Production Session pins in candidate Production Session, Expression and Portable DSP. For these companions, the document profile and version must match the Manifest, and the Score pin must declare `6.0.0` and match the Score digest. Any Production dependency digest is checked against the complete Production member bytes. For Prepared Distributed Session it checks the Score identity, finite Visit order and source ranges, cumulative performance tick bounds, and optional participant roster and assigned Score tracks. Use `candidate_prepared_route` to get the verified Visits in performance order and the snapshot anchor index. Each Visit reports source position, performance position and duration in Score ticks. Call candidate_prepared_route_details for the same route plus all source intervals per Visit, in playback order. Call `verify_candidate_package_evidence` to check the candidate evidence subject against the Manifest with evidence descriptors omitted. Decimal values are compared without binary rounding. For nonzero values whose normalized exponent exceeds the signed 64-bit range, matching requires identical number tokens. Call `verify_all_resource_declarations` to check every explicit Manifest binding against its owning document. Call `reproducibility_resources` for the root and its transitive embedded 5.4 dependencies in depth-first declaration order. Each resource ID appears once. Missing or mismatched dependency bindings fail the lookup.

To exercise the shared fixtures, set `OSTF_TEST_STORED_ZIP` to the stored candidate produced by migrating the 5.4 `04-portable-dsp.ostfp` through draft to candidate. Set `OSTF_TEST_DESCRIPTOR_DIR` to the directory prepared by `sdk/cpp/tests/ostfp_score_binding_fixtures.mjs`, `OSTF_TEST_BASELINE_EXAMPLES` to the extracted 5.4 examples directory and `OSTF_TEST_SDK_CANDIDATE` to the prepared-session fixture described below. The Deflate test uses Node as its host backend. Run `cargo test --offline --manifest-path sdk/rust/Cargo.toml -- --ignored`. The native-candidate CI job prepares these inputs. Windows checks used Rust 1.85.1 and the MSVC linker.

After building the TypeScript SDK, run `node sdk/rust/tests/candidate_interop_fixture.mjs output.ostfp` from the repository root. Set `OSTF_TEST_SDK_CANDIDATE` to that path and run the ignored `reads_typescript_prepared_session_and_evidence` Rust test. Keep all generated companion test archives next to the candidate. The snapshot without a roster must resolve to the same route as the snapshot with an explicit roster. The test verifies member integrity in each archive and checks that companion validation rejects a stale Expression revision, a mismatched Production dependency, and a stale Portable DSP profile version.
`inspect_score_overview` reads title, melody track and primary lyric document references, PPQ, tempo and meter events, sections, optional duration and bar origin, tracks, clip names, enabled state and spans, and note previews with pitch or resolved Sound Slot IDs, velocity and enabled state from a bounded 5.4 or candidate 6.0 Score. Use `score_overview` on verified package bindings to also check the Manifest Score version.
The overview checks lyric links among documents, phrases, units, alignments and voices, including note and track ownership when an alignment names a voice.
Vocal Performance checks cover Voice/Track ownership and explicit local Note lists, including required coverage of locally aligned Notes.
Vocal curve and event checks include Voice-owned Note targets and phoneme Unit document ownership. The overview also checks same-tick phoneme order, event bounds, curve point ordering and pitch Note gates. Rendering remains outside this check.
The overview exposes Special Tracks 1.0 Lyrics, Vocal and Chorus declarations in author order. Chorus membership resolves to Vocal declarations and preserves member order.
Special Tracks IDs are also compared against Core declarations outside the overview. Vocal checks include curve interpolation, units and value ranges.
Score key inspection preserves the authored tonal mode and spelling, and distinguishes atonal and unspecified keys.

Use `inspect_score_performance_plan_route` with a bounded standalone Score and an explicit plan ID to inspect its finite Visit timeline without a prepared session. The result gives the default realization, all projected segments and authored Track Parts, including their optional playing role and replacement Direction IDs. The reader checks same-Track ownership and intersection with the Visit source intervals. For a package, call score_performance_plan_route on OstfpVerifiedBindings to query the same route directly and check the Score version against the Manifest. Playback remains outside this API.
