<a id="c-sdk-development-preview"></a>

# C++ SDK

[![English](../../../../images/nav/lang-en.svg)](README.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/sdk/cpp/README.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/sdk/cpp/README.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/sdk/cpp/README.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../sdk/cpp/README.md)



<a id="ostfp-stable-reading"></a>

## Stable OSTFP reading

The stable source contract covers bounded OSTFP 1.4.0/Core 5.4.0 and OSTFP 2.0.0/Core 6.0.0 reading. It covers ZIP32 with supported stored or Deflate members and ASCII paths. Project editing, media playback, ZIP64 and the remaining interfaces have separate scope.

Use `inspectOstfpReadOnly` for memory or `readOstfpReadOnly` for a host stream. A supported package returns a verified Score overview. If the version pair is delegated to the host, the result carries declared versions and an empty overview. Rebuild against the chosen SDK for C++ source compatibility.

[Compatibility scope](../../../../../sdk/SCOPE.json) · [SDK 1.1.27](../../../../releases/receipts/SDK-1.1.27.json)

Use this C++17 SDK to show a packaged song’s title and tracks in a native application, or to discover compatible VST3 tools in a host.

[Choose an SDK for your app and try the C++ and Rust examples](../../../../OVERVIEW.md#choose-sdk)

[Illustrated API reference](../reference/cpp/README.md)

`include/ostf/tools_vst3_draft.hpp` declares the draft discovery interface and a bounded reader for a host that has obtained a VST3 component. Build against the host's Steinberg VST3 SDK headers. The header uses the SDK's TUID layout and calling convention. The header itself does not load a VST3 binary.

The independent fixture uses an in-process C++ component mock. Run it with a C++17 compiler and the include root that contains `pluginterfaces/`.

```sh
c++ -std=c++17 -I sdk/cpp/include -isystem "$VST3_SDK_ROOT" \
  sdk/cpp/tests/tools_vst3_discovery.cpp -o artifacts/ostf-tools-vst3-discovery
./artifacts/ostf-tools-vst3-discovery
```

The host validates and negotiates the decoded JSON separately. The native fixture covers reference ownership, successful copy, inconsistent reported length, a size above the bound and a component that lacks the IID. It also distinguishes a failed query, success with a null interface, a failed size read, and a failed copy. Failure cases preserve the caller’s output and release any acquired reference. See the [interop draft](../../spec/6.0/OSTF_TOOLS_DRAFT.ja.md) for the wire contract and outstanding real plug-in checks.

For a plug-in adapter, expose `IToolDiscovery` from the audio component's `queryInterface` using `discovery_iid` and the component's reference-ownership convention. Implement `getToolDescription` by returning `writeToolDescription(stableJson, buffer, capacity, size)`. Supply stable UTF-8 JSON for the operations the plug-in actually implements. The helper serves the bytes and enforces the buffer contract. The host negotiates the declared operations separately.

## Match an audio boundary to the tempo saved in the score

When aligning a waveform with the saved score, pass the original Core bytes to ostfElapsedSourceSampleFrames. At 480 ticks per quarter note, 120.1 BPM and 44,100 Hz, the first tick lasts exactly 55125/1201 sample frames. Rust returns the same fraction from elapsed_sample_frames. If your C++ editor has already changed the tempo in memory, use ostfElapsedSampleFrames on that overview to measure the edited value.

For Core 5.4.0 or 6.0.0, supply startTick (inclusive), endTick (exclusive) and sampleRateHz (1–768000). A valid empty interval yields 0/1. The C++ preview checks the entire tempo map, which starts at tick zero. A selected decimal coefficient must fit in 128 unsigned bits and its normalized power of ten must be within −38 to 38. Each reduced segment and running total must fit in two unsigned 64-bit integers. Limits produce SDK.RESOURCE_LIMIT.

## Identify a recording chosen by the user

In a C++ DAW, let the musician choose a recording to reconnect to a standalone score. Daybreak and its alternate recording have the same size. The saved SHA-256 identifies the original take. The SDK accepts two bounded byte snapshots and a resource ID, so the DAW keeps control of which file is opened.

![Daybreak takes](../../../../images/workshop/recording-identity.svg)

From the repository root, configure the read-only examples with CMake as described below. Run the executable from that build directory. The second invocation tries the alternate take and exits with SDK.STALE_ARTIFACT. A declaration without a digest reports the measured hash and “No saved SHA-256”.

```sh
cmake --build artifacts/cpp-host --target check_recording
artifacts/cpp-host/check_recording examples/sdk/workshop/daybreak-with-audio.ostf daybreak.preview examples/sdk/workshop/song/base.wav
artifacts/cpp-host/check_recording examples/sdk/workshop/daybreak-with-audio.ostf daybreak.preview examples/sdk/workshop/song/variation.wav
```

[check_recording.cpp](../../../../../examples/sdk/check_recording.cpp)

## Original byte storage

Include `ostf/byte_sequence.hpp` for an owned input snapshot and bounded range copying. `ByteSequence::capture` makes a private copy of the input vector. `copyRange` validates counts, the result limit, then the half-open interval. Inspect `ByteError::code()` for the shared SDK diagnostic. Use these APIs on a control thread. The Windows implementation of `identify()` returns byte length and lowercase SHA-256 using [Windows CNG](https://learn.microsoft.com/en-us/windows/seccng/creating-a-hash-with-cng). Link `sdk/cpp/src/byte_identity_win.cpp` with `bcrypt`. On non-Windows builds, the optional package reader uses the system OpenSSL 3 Crypto library. Build the backend from `sdk/cpp/src/byte_identity_openssl.cpp` and link `OpenSSL::Crypto` when compiling it separately. The ZIP-only target remains independent of this dependency. [OpenSSL EVP digest API](https://docs.openssl.org/3.0/man3/EVP_DigestInit/)

```powershell
clang++ -std=c++17 -I sdk/cpp/include sdk/cpp/src/byte_identity_win.cpp sdk/cpp/tests/byte_identity_win.cpp -lbcrypt -o artifacts/ostf-cpp-byte-identity.exe
& (Resolve-Path artifacts/ostf-cpp-byte-identity.exe)
```

```powershell
clang++ -std=c++17 -I sdk/cpp/include sdk/cpp/tests/byte_sequence.cpp -o artifacts/ostf-cpp-byte-sequence.exe
& (Resolve-Path artifacts/ostf-cpp-byte-sequence.exe)
```

## OSTFP prefix inspection

Include `ostf/ostfp_prefix.hpp` and call `inspectOstfpPrefix(bytes, maxByteLength)` to retain the input and recognize its leading mimetype and Manifest local headers. The result has scope `local-header-prefix`. Central-directory consistency, Manifest JSON, CRC, asset checks and reference resolution require the full package reader.

## Stored ZIP32 member inventory

`inspectOstfpStoredZip` checks central and local metadata, member CRCs and archive, member-count and expanded-byte limits. It returns exact input bytes with ordered member paths and byte ranges. The subset is contiguous stored ZIP32 file records in physical order with ordinary ASCII paths. Deflate, ZIP64, extra fields, data descriptors and directories require a broader reader. Manifest JSON, SHA-256 bindings and music references are outside this inspection.

```powershell
clang++ -std=c++17 -I sdk/cpp/include sdk/cpp/src/ostfp_stored_zip.cpp sdk/cpp/tests/ostfp_stored_zip.cpp -o artifacts/ostf-cpp-stored-zip.exe
& (Resolve-Path artifacts/ostf-cpp-stored-zip.exe) CANDIDATE.ostfp
```

### Reading and verifying a selected member

`readMember(path, maxByteLength)` returns an owned snapshot for an exact member path. `readVerifiedMember(path, expected, maxByteLength)` also checks the supplied byte length and lowercase SHA-256 before returning bytes. Link `ostfp_member_identity.cpp` and an identity backend, such as `byte_identity_win.cpp` with `bcrypt` on Windows. The host supplies the expected identity from the relevant manifest declaration.

```powershell
clang++ -std=c++17 -I sdk/cpp/include sdk/cpp/src/ostfp_stored_zip.cpp sdk/cpp/src/ostfp_member_identity.cpp sdk/cpp/src/byte_identity_win.cpp sdk/cpp/tests/ostfp_member_identity_win.cpp -lbcrypt -o artifacts/ostf-cpp-member-identity.exe
& (Resolve-Path artifacts/ostf-cpp-member-identity.exe) CANDIDATE.ostfp MEMBER_PATH BYTE_LENGTH SHA256
```

### Verifying decoded Manifest declarations

`verifyOstfpManifestMembers` passes an exact, bounded Manifest snapshot to the host JSON decoder. The decoder must reject malformed or ambiguous JSON and provide the local member declarations. The SDK then checks the 5.4 or candidate version pairing, exact path coverage, lengths and SHA-256 before returning the Score bytes. Link `ostfp_manifest_members.cpp` and the identity backend. Full JSON/schema validation, external media, Score semantics and references remain separate.

After selecting locally authorized files, a host can pass their immutable byte snapshots to `preflightOstfpExternalAssets`. The preview checks local member identities first, then compares the supplied bytes against the declared SHA-256 values within the host's total byte limit. The result carries the original archive identity, the unresolved optional IDs and all external asset findings with the target ID and Manifest pointer. The host owns the file selection and retains the original project. Archive and argument failures use `ByteError`.

Build `inspect_ostfp_read_only` with `OSTF_CPP_BUILD_READ_ONLY_EXAMPLE=ON` and run the shared OSTFP handoff example with `--cpp-reader` to compare the C++ result with Python and JavaScript. This preview covers external asset verification. Resource binding, playback and rendering require their own checks. [Shared handoff example](../../docs/SDK_ADOPTION.md#open-a-project-with-authorized-external-bytes)

The optional C package library exposes the same preflight to native hosts using caller-owned buffers. Build and install with `OSTF_CPP_BUILD_PACKAGE_C_ABI=ON`. In an independent CMake project, request the `package_c` component from `ostf_cpp` and link `ostf::package_c`. The package ABI has its own version query. [C header](../../../../../sdk/cpp/include/ostf/package_c.h) · [C consumer example](../../../../../examples/sdk/check_ostfp_package_c.c)

### Optional Manifest JSON decoder

Pass `ostf::decodeOstfpManifestJson` as the decoder to `verifyOstfpManifestMembers`. Build `src/ostfp_manifest_json.cpp` with a jsoncons 1.5.0 include root. jsoncons is separately obtained under the Boost Software License 1.0. The adapter rejects duplicate keys, comments, trailing data, invalid UTF-8 and nesting beyond 64 levels. It decodes the local member claims needed for byte verification. Full schema and musical reference validation remain open.

The read-only example also accepts `PROJECT.ostfp DOCUMENT_PATH RESOURCE_KIND RESOURCE_ID`. It prints the SHA-256 of the bytes resolved by `ostf::readOstfpDeclaredResource`.

Use `ostf::readOstfpEmbeddedAsset(archive, id, maxManifestBytes, maxMemberBytes)` when the caller already knows the embedded asset ID. When a document parser supplies the resource identity, use `ostf::readOstfpBoundResource(archive, documentPath, resourceKind, resourceId, maxManifestBytes, maxMemberBytes)`. Both check the local Manifest member claims before returning an independent byte snapshot. Invalid binding targets and duplicate binding keys fail Manifest decoding. A missing lookup yields `SDK.ASSET_NOT_FOUND` after successful verification. Use `ostf::readOstfpDeclaredResource` with the same arguments to also check the source declaration in Score, Production Session, Portable DSP or Musical Expression. The fixed 5.4 package also supports the Generative Music and Reproducibility registries. Reproducibility lookup also checks the document resource graph for missing targets, duplicate dependencies and cycles. Full semantic validation and external asset retrieval remain open. The read-only Score preparation checks the Score member and its Manifest declaration. Call `ostf::verifyCandidateCompanionScorePins` explicitly to verify candidate Production Session, Musical Expression and Portable DSP profile versions and Score pins, including declared document and revision IDs and any declared Production SHA-256 dependency. It also checks the closed Prepared Distributed Session 0.1.0 snapshot and Score identity shapes, snapshot status, state revision 0, Score document and revision IDs, SHA-256 and byte length. The selected Visit must belong to the named finite Performance Plan in the Score overview. If a roster is supplied, the verifier checks participant IDs and kinds, authority membership and assigned Score Tracks. Event replay remains outside this check. Use `ostf::inspectCandidatePreparedSessionRoute` to obtain the verified finite plan with Visit segments and the zero-based anchor index. A candidate without a session returns an empty optional. The read-only example accepts `--prepared-session-route` to print the selected plan with its Visit segments and part settings, the anchor Visit ID and the zero-based anchor index.

After building the TypeScript SDK, run `node sdk/cpp/tests/ostfp_score_binding_fixtures.mjs artifacts` from the repository root. Prepare the locked 5.4 reference with the bootstrap command in AGENTS.md. Pass the Portable DSP candidate OSTFP, the generated test fixture directory, and the prepared 5.4 examples directory as the three required arguments to the executable built from `tests/ostfp_manifest_json_win.cpp`. The generated files exercise the Score registry checks and are deliberately scoped SDK fixtures.

## Windows native module smoke test

With an LLVM-MinGW C++ compiler and the same header root, use PowerShell. The loader also supports builds with `NDEBUG`.

After building both files below, run the loader on `artifacts/curve-editor-fixture.vst3` with `--fixture --parameter-audio`. The probe reads the ordinary VST3 gain class through `IEditController`, updates the controller and queues the normalized value at offset 0 through `IParameterChanges`. Four mono Float32 samples verify 35%, 25.5% and the restored 35%. A controller-only write and a rejected nonzero offset leave the audio gain unchanged. The JavaScript and Python proposal hosts are separate test runs.

```powershell
clang++ -std=c++17 -static -shared -I sdk/cpp/include -isystem $vstSdk sdk/cpp/tests/tools_vst3_fixture.cpp -o artifacts/curve-editor-fixture.vst3
clang++ -std=c++17 -static -municode -I sdk/cpp/include -isystem $vstSdk sdk/cpp/tests/tools_vst3_loader_win.cpp -o artifacts/ostf-tools-vst3-loader.exe
& (Resolve-Path artifacts/ostf-tools-vst3-loader.exe) (Resolve-Path artifacts/curve-editor-fixture.vst3) --fixture
```

The loader opens the Windows module directly, calls its factory and queries the shared IID on each audio component. In fixture mode it expects one velocity tool and one ordinary component. To probe another plug-in, pass the path to the Windows module inside its VST3 bundle and omit `--fixture`. The loader prints descriptors and audio component counts. Exit 3 means discovery completed with no eligible component. Exit 4 means a module, component lifecycle or discovery error occurred. The probe covers factory discovery; DAW bundle scanning, operation negotiation and editing require separate tests.

The Windows distribution workflow builds the same module and probe with Visual Studio. With `pluginterfaces` under `$vstSdk`, this is the CMake equivalent of the compiler commands above.

```powershell
cmake -S sdk/cpp -B artifacts/windows-vst3 -DOSTF_CPP_BUILD_VST3_TEST_FIXTURES=ON "-DOSTF_CPP_VST3_SDK_ROOT=$vstSdk"
cmake --build artifacts/windows-vst3 --config Release --target ostf_vst3_fixture_probe ostf_vst3_gain_fixture
```

The Visual Studio generator puts `ostf_vst3_fixture_probe.exe` and `ostf_vst3_gain_fixture.vst3` in `artifacts/windows-vst3/Release`. They can be supplied as the first two binary arguments of the [checkpoint replay](../../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls).

To pass the native fixture's descriptor into the installed TypeScript and Python SDKs, set `OSTF_VST3_PROBE` to the loader executable and `OSTF_VST3_FIXTURE` to the rebuilt anonymous fixture, then run the distribution check. It verifies the expected revision and operation and rejects eligibility when the host omits `edit-transaction`. [Distribution check](../../../../../tools/check_sdk_distribution.mjs)

The Windows loader's fixture mode requests a velocity proposal with `readVelocityProposal` after discovery. The distribution check validates the returned changes, saves an OSTF score and an OSTFP project, and compares exact Score bytes after reopening. The OSTFP case also checks the saved order of a utility and an instrument and the opaque state bytes bound to the utility. When Python is supplied, each SDK also reopens the other's output. The host owns the write and transaction.

With `--class-id HEX --state FILE`, the probe passes up to 65,536 bytes from the explicitly supplied file to the selected component's `setState` through a read-only stream after initialization. With `--capture-state FILE`, it then saves up to 65,536 bytes from `getState` to the requested path. The distribution check sources restore bytes from the saved project's explicitly bound state. The fixture returns a changed proposal after restoration and rejects incompatible state. Controller restoration and any vendor-specific state container remain host responsibilities.

The probe prints each audio class ID as 32 hexadecimal digits in canonical GUID field order. Pass a saved ID with `--class-id HEX` to instantiate only the matching audio class in the supplied module. Hexadecimal case is ignored. The native distribution test saves the reported IDs as VST3 `pluginId` values and uses them after reopening to resolve the tool and ordinary class. This convention applies to the probe fixture. Existing host-specific `pluginId` strings remain opaque.

For compatibility with the earlier scale proposal draft, expose `IScaleProposal` with `scale_proposal_iid` and declare `edit-scale` for `harmony-range`. The host calls `readScaleProposal` with the scoped Core harmony as JSON. The Windows probe accepts this request via `--scale-context FILE`. The native distribution check commits the fixture's proposal through the host SDK, reopens the OSTFP, and verifies Undo restores the prior bytes.

For shared proposal transport, expose `IToolProposal` with `tool_proposal_iid`. The independent Windows probe takes the negotiated request via `--proposal-request FILE`. The fixture covers a velocity proposal and a test extension over the same IID. The host still owns payload validation, transaction and Undo. [Shared proposal transport draft](../../spec/6.0/OSTF_TOOLS_DRAFT.ja.md#共通提案搬送の設計方針)

For compatibility with the earlier note split proposal draft, expose `INoteSplitProposal` with `note_split_proposal_iid` and declare `split-notes` for `note-selection` with `edit-transaction`. The host can use `readNoteSplitProposal` with the UTF-8 selection from the shared fixture. The Windows probe takes this request via `--note-split-selection FILE`. Validate the reply with the SDK's note split proposal parser before staging a host edit. [Note split contract](../../spec/6.0/OSTF_TOOLS_DRAFT.ja.md#ノート分割提案)

## Score overview and vocal references

The read-only Score overview checks lyric document, Phrase, Unit, Voice and alignment references. For a Vocal Performance it checks the owning Track and Clip, explicit Note IDs and Voice-scoped alignment. Phoneme Note references and curve Note targets use the explicit set or, when omitted, the aligned Notes in that Clip. The reader checks selected event timing, normalized values and pitch points within the target Note's half-open interval.

These checks return `SDK.UNRESOLVED_RESOURCE` for missing references and `SDK.INVALID_STRUCTURE` for invalid ownership or bounds. The overview API is a read-only projection. Its chord and scale spans expose authored IDs, Score Tick ranges and optional labels in document order. Scale spans also expose explicit typed targets, tonic and intervals. Chord spans expose any authored root, bass, intervals and voicing. Voicing preserves repeated pitches and distinguishes absent velocities from explicit null entries. Interval and target arrays retain their authored order. The optional songScale field reports the authored song-wide scale definition. Use ostfEffectiveKeyScale(score, tick) to derive the canonical intervals from an unambiguous effective Key. It returns an empty result for atonal, unspecified, unknown or ambiguous keys. Rebuild consumers against the updated overview structure. Full Core conformance, phoneme interpretation and singing synthesis remain outside its scope.

## Track Direction overview

Inspect an OSTFP with the read-only CLI to see each Track's Direction declarations. The example accepts an optional Score Tick for effective Key scale lookup.

~~~sh
./inspect_ostfp_read_only project.ostfp 960
~~~

In C++, read `overview.tracks[i].directions`. Each item has an authored ID, type and Score Tick. An empty `durationTicks` denotes a point. A duration denotes a half-open range. Typed parameter fields include `playingRole`, `pitchRange`, `improvisation`, `phrasing` and `vocalFreedom`. The vendor payload can be retained using the original Score bytes. Reading a Direction leaves execution, phrase choice and playback to the caller.

## Deflate ZIP32 members

Call inspectOstfpZip32 with a raw Deflate callback, or compile src/ostfp_deflate_zlib.cpp and link zlib to use ostf::inflateOstfpWithZlib. The Windows test used zlib 1.3.2 under the zlib license. The reader bounds declared expanded sizes before allocation and checks expanded CRC and Manifest identity while retaining the original archive bytes. Signed and unsigned ZIP32 data descriptors are accepted after non-leading entries and checked against the central directory. Central-directory order can differ from physical member order. The Windows fixtures exercise stored descriptors and a Deflate descriptor with reversed central-directory entries. Use inspectOstfpZip for bounded, single-disk ZIP64 with a fixed-size ZIP64 end record and size/offset extra fields. General extra fields remain outside this subset. Supply an OstfpUnicodePathKey to enable UTF-8 member paths. The callback must check Unicode 15 repertoire and NFC and return the same Unicode 15 full case-folded key used by the TypeScript reader. The C++ reader validates UTF-8 and relative path structure and preserves the exact lookup name. The optional ostfp::ostfpUnicode15PathKey implementation in src/ostfp_unicode15.cpp provides this callback. Its generated tables use the shared Unicode 15.0 repertoire and folds, under UNICODE-LICENSE. Regenerate them from the repository root with tools/build_cpp_unicode_paths.py and CPython with Unicode 15.0 or 15.1 data. The Windows test covers ZIP64 member resolution, invalid locator rejection, signed and unsigned ZIP64 descriptors and a compressed-size mismatch in the upper 32 bits.

Run the standalone Unicode differential test by generating cases with python sdk/cpp/tests/ostfp_unicode15_vectors.py artifacts/ostfp-unicode15-vectors.txt. Compile sdk/cpp/src/ostfp_unicode15.cpp with sdk/cpp/tests/ostfp_unicode15_vectors.cpp and pass that generated file as the sole executable argument. Python 3.13.9 was used for the recorded run.

For the official NFC membership cases, pass the downloaded Unicode 15.0.0 test file as the second generator argument. The generator verifies its SHA-256 and uses the official NFC columns to determine whether each input is already NFC. For accepted inputs, the expected key uses the pinned folds and Python NFC. [Unicode 15.0.0 NormalizationTest.txt](https://www.unicode.org/Public/15.0.0/ucd/NormalizationTest.txt)

For host routing, identifyOstfpDeclaredVersions reads the Manifest package and Score versions after ZIP inspection. Run profile and member validation after choosing the reader.

After building the TypeScript SDK, generate sample-frame vectors with `node sdk/cpp/tests/ostf_sample_frame_vectors.mjs artifacts/ostf-sample-frame-vectors.txt`. Pass the vector file as the optional fourth argument to the Windows Manifest test executable. This compares C++ fractions with the TypeScript SDK's BigInt arithmetic inside the tested C++ bounds.

The [read-only OSTFP host example](../../../../../examples/sdk/inspect_ostfp_read_only.cpp) calls `inspectOstfpReadOnly` with an explicit `OstfpReadOnlyLimits`. Build it with the CMake option below, then pass one OSTFP filename. It prints JSON on success and an SDK diagnostic on failure. A `requires-host-reader` result carries declared versions for the host to evaluate with its own legacy policy.

## CMake targets

Add `sdk/cpp` with `add_subdirectory` and link `ostf::zip` for ZIP inspection and Unicode path keys. Configure `OSTF_CPP_BUILD_PACKAGE_READER=ON` to link `ostf::package` for JSON, Deflate and SHA-256 checks. Windows uses CNG. Other platforms require OpenSSL 3 Crypto. Supply zlib through CMake's `FindZLIB` and point `OSTF_CPP_JSONCONS_INCLUDE_DIR` to the directory containing `jsoncons/json.hpp`. Set `OSTF_CPP_BUILD_READ_ONLY_EXAMPLE=ON` to build `inspect_ostfp_read_only` as well.

```sh
cmake -S sdk/cpp -B artifacts/cpp-host -DOSTF_CPP_BUILD_READ_ONLY_EXAMPLE=ON -DOSTF_CPP_JSONCONS_INCLUDE_DIR=PATH_TO_JSONCONS_INCLUDE
cmake --build artifacts/cpp-host --config Release
```

The [consumer smoke project](../../../../../sdk/cpp/tests/cmake_consumer/CMakeLists.txt) verifies the external-host link boundary. Configure it with `-S sdk/cpp/tests/cmake_consumer` and the same dependency paths. Run `ostf_cpp_consumer` with the OSTFP path, expected package version, expected Score version, and expected song title. Use `host-reader` in place of the title when a legacy archive must be routed to a host reader.

With a Windows MSVC environment, also set `OSTF_CPP_JUCE_SOURCE_DIR` to an existing JUCE source tree and build `--target ostfp_juce_stream`. The test accepts the OSTFP path, expected Score version, and expected song title. Use `host-reader` as the title for legacy routing or an SDK diagnostic code to check refusal with cursor restoration. JUCE and the SDK use the same zlib target in this build.

For a local macOS build with OpenSSL 3 available, point CMake at the installed OpenSSL prefix and the pinned jsoncons include directory. The read-only executable reports the package and Score versions and the Score overview after checking the Manifest member identities.

```sh
cmake -S sdk/cpp -B build/ostf-cpp \
  -DOSTF_CPP_BUILD_READ_ONLY_EXAMPLE=ON \
  -DOPENSSL_ROOT_DIR="$OPENSSL_ROOT_DIR" \
  -DOSTF_CPP_JSONCONS_INCLUDE_DIR="$JSONCONS_INCLUDE_DIR"
cmake --build build/ostf-cpp
./build/ostf-cpp/inspect_ostfp_read_only PROJECT.ostfp
```

### Use the installed C++ reader

Install the configured C++ build into a prefix. In a separate CMake project, point CMAKE_PREFIX_PATH at that prefix and link the imported package-reader target. The consumer needs zlib and, outside Windows, OpenSSL 3 Crypto at link time. jsoncons is used when building the reader.

```sh
cmake --install artifacts/cpp-host --config Release --prefix artifacts/cpp-install
```

```cmake
find_package(ostf_cpp CONFIG REQUIRED COMPONENTS package)
target_link_libraries(my_app PRIVATE ostf::package)
```

Use the zip component and ostf::zip to install or consume just the ZIP reader without zlib or OpenSSL. Configure the SDK with both OSTF_CPP_BUILD_PACKAGE_READER and OSTF_CPP_BUILD_READ_ONLY_EXAMPLE off for a ZIP-only install.

To run the existing consumer sample against the installed library, configure sdk/cpp/tests/cmake_consumer with OSTF_CPP_CONSUMER_USE_INSTALLED=ON and the same prefix. Pass examples/6.0/a-path-into-the-chorus.ostfp, 2.0.0, 6.0.0 and the title “A path into the chorus” to ostf_cpp_consumer.

Pass `sdk/rust/tests/fixtures/functional-groups.ostf` as an optional fifth argument to the same executable. It checks that one tick projects to exactly 441/10 sample frames at 44.1 kHz and that a change to the supplied resource bytes fails the saved SHA-256 check.

### Finite performance plans

The read-only Score overview exposes finite plans in document order and their Visits in ordinal order. Each Visit lists source segments in playback order with source and performance start ticks, and Part settings in document order. Part settings contain the Track ID, realization and optional playing role. The optional replacement IDs retain their declared order. An explicitly empty list stays present in the C++ overview and the example CLI JSON.
