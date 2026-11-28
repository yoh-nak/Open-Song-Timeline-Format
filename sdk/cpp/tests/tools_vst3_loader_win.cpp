#include "ostf/tools_vst3_draft.hpp"
#include "pluginterfaces/vst/ivstcomponent.h"

#include <windows.h>
#include <cassert>
#include <cstring>
#include <iostream>
#include <string_view>

using namespace Steinberg;
namespace draft = ostf::tools::vst3_draft;

int wmain(int argc, wchar_t** argv) {
    const bool fixture = argc == 3 && std::wstring_view(argv[2]) == L"--fixture";
    if (argc != 2 && !fixture) {
        std::cerr << "Usage: ostf-tools-vst3-loader MODULE [--fixture]\n";
        return 2;
    }
    HMODULE module = LoadLibraryW(argv[1]);
    assert(module);
    using Lifecycle = bool (*)();
    const auto init = reinterpret_cast<Lifecycle>(GetProcAddress(module, "InitDll"));
    const auto exit = reinterpret_cast<Lifecycle>(GetProcAddress(module, "ExitDll"));
    const auto getFactory = reinterpret_cast<GetFactoryProc>(GetProcAddress(module, "GetPluginFactory"));
    assert(init && exit && getFactory && init());
    IPluginFactory* factory = getFactory();
    assert(factory);

    int discovered = 0;
    int ordinary = 0;
    int probeErrors = 0;
    for (int32 index = 0; index < factory->countClasses(); ++index) {
        PClassInfo info{};
        assert(factory->getClassInfo(index, &info) == kResultOk);
        if (std::strncmp(info.category, "Audio Module Class", sizeof(info.category)) != 0) continue;
        void* raw = nullptr;
        assert(factory->createInstance(info.cid, INLINE_UID_OF(Vst::IComponent), &raw) == kResultOk && raw);
        auto* component = static_cast<Vst::IComponent*>(raw);
        assert(component->initialize(nullptr) == kResultOk);
        std::string description;
        draft::DiscoveryStage stage{};
        const auto result = draft::readToolDescription(*component, description, &stage);
        if (result == kResultOk) {
            ++discovered;
            if (fixture) assert(description.find("edit-note-velocity") != std::string::npos);
            std::cout << "OSTF Tools descriptor: " << description << '\n';
        } else if (stage == draft::DiscoveryStage::queryInterface && result == kNoInterface && description.empty()) {
            ++ordinary;
        } else {
            ++probeErrors;
            const char* stages[] = {"queryInterface", "description size", "description copy"};
            std::cerr << "Discovery failed for audio class " << index << " during "
                      << stages[static_cast<unsigned>(stage)] << " with tresult " << result << '\n';
        }
        assert(component->terminate() == kResultOk);
        component->release();
    }
    factory->release();
    assert(exit());
    assert(FreeLibrary(module));
    std::cout << "OSTF Tools components: " << discovered << "; ordinary audio components: " << ordinary << '\n';
    if (probeErrors > 0) return 4;
    if (fixture) return discovered == 1 && ordinary == 1 ? 0 : 1;
    return discovered > 0 ? 0 : 3;
}
