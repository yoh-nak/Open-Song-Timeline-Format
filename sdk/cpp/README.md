# OSTF Tools VST3 discovery draft

`include/ostf/tools_vst3_draft.hpp` declares the draft discovery interface and a bounded reader for a host that has obtained a VST3 component. Build against the host's Steinberg VST3 SDK headers. The header uses the SDK's TUID layout and calling convention. The header itself does not load a VST3 binary.

The independent fixture uses an in-process C++ component mock. Run it with a C++17 compiler and the include root that contains `pluginterfaces/`.

```sh
c++ -std=c++17 -I sdk/cpp/include -isystem "$VST3_SDK_ROOT" \
  sdk/cpp/tests/tools_vst3_discovery.cpp -o artifacts/ostf-tools-vst3-discovery
./artifacts/ostf-tools-vst3-discovery
```

The host validates and negotiates the decoded JSON separately. The native fixture covers reference ownership, successful copy, inconsistent reported length, a size above the bound and a component that lacks the IID. See the [interop draft](../../spec/6.0/OSTF_TOOLS_DRAFT.ja.md) for the wire contract and outstanding real plug-in checks.

For a plug-in adapter, expose `IToolDiscovery` from the audio component's `queryInterface` using `discovery_iid` and the component's reference-ownership convention. Implement `getToolDescription` by returning `writeToolDescription(stableJson, buffer, capacity, size)`. Supply stable UTF-8 JSON for the operations the plug-in actually implements. The helper serves the bytes and enforces the buffer contract. The host negotiates the declared operations separately.

## Windows native module smoke test

With an LLVM-MinGW C++ compiler and the same header root, use PowerShell. Keep assertions enabled in both test executables.

```powershell
clang++ -std=c++17 -static -shared -I sdk/cpp/include -isystem $vstSdk sdk/cpp/tests/tools_vst3_fixture.cpp -o artifacts/curve-editor-fixture.vst3
clang++ -std=c++17 -static -municode -I sdk/cpp/include -isystem $vstSdk sdk/cpp/tests/tools_vst3_loader_win.cpp -o artifacts/ostf-tools-vst3-loader.exe
& (Resolve-Path artifacts/ostf-tools-vst3-loader.exe) (Resolve-Path artifacts/curve-editor-fixture.vst3) --fixture
```

The loader opens the Windows module directly, calls its factory and queries the shared IID on each audio component. In fixture mode it expects one velocity tool and one ordinary component. To probe another plug-in, pass the path to the Windows module inside its VST3 bundle and omit `--fixture`. The loader prints descriptors and audio component counts. Exit 3 means no component exposed the IID and each query returned `kNoInterface`. Exit 4 means at least one component returned another discovery failure. The probe covers factory discovery; DAW bundle scanning, operation negotiation and editing require separate tests.

To pass the native fixture's descriptor into the installed TypeScript and Python SDKs, set `OSTF_VST3_PROBE` to the loader executable and `OSTF_VST3_FIXTURE` to the rebuilt anonymous fixture, then run the distribution check. It verifies the expected revision and operation and rejects eligibility when the host omits `edit-transaction`. [Distribution check](../../tools/check_sdk_distribution.mjs)

The installed SDKs use a shared velocity proposal fixture to save an OSTF score and an OSTFP project. When Python is supplied, the test also reopens each SDK's output in the other SDK and compares exact Score bytes. The native fixture supplies discovery metadata. The test proposal is supplied by the host harness, and the edit does not traverse a VST3 transaction ABI.
