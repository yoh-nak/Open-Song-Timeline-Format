#include "ostf/tools_vst3_draft.hpp"
#include "pluginterfaces/vst/ivstcomponent.h"

#include <windows.h>
#include <cstring>
#include <iostream>
#include <string_view>

using namespace Steinberg;
namespace draft = ostf::tools::vst3_draft;

namespace {
std::string classId(const TUID& id) {
    constexpr char hex[] = "0123456789ABCDEF";
    // Windows uses COM byte order for the first three fields of a TUID.
    constexpr int order[] = {3, 2, 1, 0, 5, 4, 7, 6, 8, 9, 10, 11, 12, 13, 14, 15};
    std::string result;
    result.reserve(32);
    for (const auto index : order) {
        const auto byte = static_cast<unsigned char>(id[index]);
        result.push_back(hex[byte >> 4]);
        result.push_back(hex[byte & 15]);
    }
    return result;
}
}

int wmain(int argc, wchar_t** argv) {
    bool fixture = false;
    std::string selected;
    const auto usage = [] {
        std::cerr << "Usage: ostf-tools-vst3-loader MODULE [--fixture] [--class-id HEX]\n";
        return 2;
    };
    if (argc < 2) return usage();
    for (int index = 2; index < argc; ++index) {
        const std::wstring_view option(argv[index]);
        if (option == L"--fixture" && !fixture) {
            fixture = true;
        } else if (option == L"--class-id" && selected.empty() && index + 1 < argc) {
            const std::wstring_view input(argv[++index]);
            if (input.size() != 32) return usage();
            for (auto digit : input) {
                if (digit >= L'a' && digit <= L'f') digit -= L'a' - L'A';
                if (!(digit >= L'0' && digit <= L'9') && !(digit >= L'A' && digit <= L'F')) return usage();
                selected.push_back(static_cast<char>(digit));
            }
        } else return usage();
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
    int matched = 0;
    const auto classCount = factory->countClasses();
    for (int32 index = 0; index < classCount; ++index) {
        PClassInfo info{};
        if (factory->getClassInfo(index, &info) != kResultOk) {
            ++probeErrors;
            std::cerr << "Could not read VST3 class " << index << '\n';
            continue;
        }
        if (std::strncmp(info.category, "Audio Module Class", sizeof(info.category)) != 0) continue;
        const auto id = classId(info.cid);
        if (!selected.empty() && id != selected) continue;
        if (++matched > 1 && !selected.empty()) {
            ++probeErrors;
            std::cerr << "Ambiguous VST3 audio class ID\n";
            continue;
        }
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
            std::cout << "OSTF Tools class ID: " << id << '\n';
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
            std::cout << "Ordinary VST3 class ID: " << id << '\n';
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
    if (fixture && selected.empty()) return discovered == 1 && ordinary == 1 ? 0 : 1;
    return discovered > 0 ? 0 : 3;
}
