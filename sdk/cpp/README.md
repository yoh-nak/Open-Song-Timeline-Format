# OSTF Tools VST3 discovery draft

`include/ostf/tools_vst3_draft.hpp` declares the draft discovery interface and a bounded reader for a host that has obtained a VST3 component. Build against the host's Steinberg VST3 SDK headers. The header uses the SDK's TUID layout and calling convention. The header itself does not load a VST3 binary.

The independent fixture uses an in-process C++ component mock. Run it with a C++17 compiler and the include root that contains `pluginterfaces/`.

```sh
c++ -std=c++17 -I sdk/cpp/include -isystem "$VST3_SDK_ROOT" \
  sdk/cpp/tests/tools_vst3_discovery.cpp -o artifacts/ostf-tools-vst3-discovery
./artifacts/ostf-tools-vst3-discovery
```

The host validates and negotiates the decoded JSON separately. The native fixture covers reference ownership, successful copy, inconsistent reported length, a size above the bound and a component that lacks the IID. See the [interop draft](../../spec/6.0/OSTF_TOOLS_DRAFT.ja.md) for the wire contract and outstanding real plug-in checks.
