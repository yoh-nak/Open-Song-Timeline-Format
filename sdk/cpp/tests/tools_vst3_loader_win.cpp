#include "ostf/tools_vst3_draft.hpp"
#include "pluginterfaces/vst/ivstcomponent.h"

#include <windows.h>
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
    if (!module) {
        std::cerr << "Could not load VST3 module (Windows error " << GetLastError() << ")\n";
        return 4;
    }
    using Lifecycle = bool (*)();
    const auto init = reinterpret_cast<Lifecycle>(GetProcAddress(module, "InitDll"));
    const auto exit = reinterpret_cast<Lifecycle>(GetProcAddress(module, "ExitDll"));
    const auto getFactory = reinterpret_cast<GetFactoryProc>(GetProcAddress(module, "GetPluginFactory"));
    if (!init || !exit || !getFactory || !init()) {
        std::cerr << "Could not initialize VST3 module\n";
        FreeLibrary(module);
        return 4;
    }
    IPluginFactory* factory = getFactory();
    if (!factory) {
        std::cerr << "VST3 module returned no factory\n";
        exit();
        FreeLibrary(module);
        return 4;
    }

    int discovered = 0;
    int ordinary = 0;
    int probeErrors = 0;
    const auto classCount = factory->countClasses();
    for (int32 index = 0; index < classCount; ++index) {
        PClassInfo info{};
        if (factory->getClassInfo(index, &info) != kResultOk) {
            ++probeErrors;
            std::cerr << "Could not read VST3 class " << index << '\n';
            continue;
        }
        if (std::strncmp(info.category, "Audio Module Class", sizeof(info.category)) != 0) continue;
        void* raw = nullptr;
        if (factory->createInstance(info.cid, INLINE_UID_OF(Vst::IComponent), &raw) != kResultOk || !raw) {
            ++probeErrors;
            std::cerr << "Could not create VST3 audio class " << index << '\n';
            continue;
        }
        auto* component = static_cast<Vst::IComponent*>(raw);
        if (component->initialize(nullptr) != kResultOk) {
            ++probeErrors;
            std::cerr << "Could not initialize VST3 audio class " << index << '\n';
            component->release();
            continue;
        }
        std::string description;
        draft::DiscoveryStage stage{};
        const auto result = draft::readToolDescription(*component, description, &stage);
        if (result == kResultOk) {
            ++discovered;
            if (fixture && description.find("edit-note-velocity") == std::string::npos) ++probeErrors;
            std::cout << "OSTF Tools descriptor: " << description << '\n';
            if (fixture) {
                std::string proposal;
                const auto edit = draft::readVelocityProposal(*component,
                    R"([{"noteId":"n1","before":60},{"noteId":"n2","before":null}])", proposal);
                if (edit == kResultOk) std::cout << "OSTF Tools proposal: " << proposal << '\n';
                else ++probeErrors;
                if (draft::readVelocityProposal(*component, R"([{"noteId":"other","before":60}])", proposal) != kResultFalse) {
                    ++probeErrors;
                }
            }
        } else if (stage == draft::DiscoveryStage::queryInterface && result == kNoInterface && description.empty()) {
            ++ordinary;
        } else {
            ++probeErrors;
            const char* stages[] = {"queryInterface", "description size", "description copy"};
            std::cerr << "Discovery failed for audio class " << index << " during "
                      << stages[static_cast<unsigned>(stage)] << " with tresult " << result << '\n';
        }
        if (component->terminate() != kResultOk) {
            ++probeErrors;
            std::cerr << "Could not terminate VST3 audio class " << index << '\n';
        }
        component->release();
    }
    factory->release();
    if (!exit()) {
        ++probeErrors;
        std::cerr << "Could not shut down VST3 module\n";
    }
    if (!FreeLibrary(module)) {
        ++probeErrors;
        std::cerr << "Could not unload VST3 module\n";
    }
    std::cout << "OSTF Tools components: " << discovered << "; ordinary audio components: " << ordinary << '\n';
    if (probeErrors > 0) return 4;
    if (fixture) return discovered == 1 && ordinary == 1 ? 0 : 1;
    return discovered > 0 ? 0 : 3;
}
