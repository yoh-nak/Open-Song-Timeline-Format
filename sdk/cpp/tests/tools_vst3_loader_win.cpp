#include "ostf/tools_vst3_draft.hpp"
#include "pluginterfaces/vst/ivstcomponent.h"

#include <windows.h>
#include <cassert>
#include <iostream>

using namespace Steinberg;
namespace draft = ostf::tools::vst3_draft;

int wmain(int argc, wchar_t** argv) {
    assert(argc == 2);
    HMODULE module = LoadLibraryW(argv[1]);
    assert(module);
    using Lifecycle = bool (*)();
    const auto init = reinterpret_cast<Lifecycle>(GetProcAddress(module, "InitDll"));
    const auto exit = reinterpret_cast<Lifecycle>(GetProcAddress(module, "ExitDll"));
    const auto getFactory = reinterpret_cast<GetFactoryProc>(GetProcAddress(module, "GetPluginFactory"));
    assert(init && exit && getFactory && init());
    IPluginFactory* factory = getFactory();
    assert(factory && factory->countClasses() == 2);

    int discovered = 0;
    for (int32 index = 0; index < factory->countClasses(); ++index) {
        PClassInfo info{};
        assert(factory->getClassInfo(index, &info) == kResultOk);
        void* raw = nullptr;
        assert(factory->createInstance(info.cid, INLINE_UID_OF(Vst::IComponent), &raw) == kResultOk && raw);
        auto* component = static_cast<Vst::IComponent*>(raw);
        assert(component->initialize(nullptr) == kResultOk);
        std::string description;
        const auto result = draft::readToolDescription(*component, description);
        if (result == kResultOk) {
            ++discovered;
            assert(description.find("edit-note-velocity") != std::string::npos);
        } else {
            assert(result == kNoInterface && description.empty());
        }
        assert(component->terminate() == kResultOk);
        assert(component->release() == 0);
    }
    assert(discovered == 1);
    assert(factory->release() == 0);
    assert(exit());
    assert(FreeLibrary(module));
    std::cout << "PASS native VST3 factory and discovery: one tool, one ordinary component\n";
}
