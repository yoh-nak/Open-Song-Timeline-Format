// SPDX-License-Identifier: MIT
#include "ostf/tools_vst3_draft.hpp"
#include "tools_vst3_state_stream.hpp"
#include "pluginterfaces/vst/ivstcomponent.h"
#include "pluginterfaces/vst/ivstnoteexpression.h"
#include "tools_vst3_parameter_probe.hpp"
#include <CoreFoundation/CoreFoundation.h>
#include <iostream>

namespace {
using namespace Steinberg;
namespace draft = ostf::tools::vst3_draft;
using ostf::fixture::StateStream;

bool probe(IPluginFactory& factory, bool instrument) {
    const auto count = factory.countClasses();
    if (count != (instrument ? 1 : 2)) return false;
    int tools = 0, gains = 0;
    for (int32 i = 0; i < count; ++i) {
        PClassInfo info{};
        void* raw = nullptr;
        if (factory.getClassInfo(i, &info) != kResultOk ||
            std::strcmp(info.category, "Audio Module Class") != 0 ||
            factory.createInstance(info.cid, INLINE_UID_OF(Vst::IComponent), &raw) != kResultOk || !raw)
            return false;
        std::unique_ptr<Vst::IComponent, parameter_probe::Release> c(static_cast<Vst::IComponent*>(raw));
        if (c->initialize(nullptr) != kResultOk) return false;
        std::string description, proposal;
        draft::DiscoveryStage stage{};
        const auto result = draft::readToolDescription(*c, description, &stage);
        bool ok = false;
        if (result == kResultOk && !instrument) {
            ++tools;
            const auto request = R"({"revision":1,"operation":"example.org/quantize-clip-v1","target":"clip-selection","input":{"clipId":"clip1","startTick":121}})";
            ok = description.find("example.org/quantize-clip-v1") != std::string::npos &&
                 draft::readToolProposal(*c, request, proposal) == kResultOk &&
                 proposal == R"({"clipId":"clip1","startTick":120})";
            std::cerr << description << '\n' << proposal << '\n';
        } else if (result == kNoInterface && stage == draft::DiscoveryStage::queryInterface) {
            if (instrument) {
                auto notes = parameter_probe::query<Vst::INoteExpressionController>(
                    *c, INLINE_UID_OF(Vst::INoteExpressionController));
                double value{};
                ok = parameter_probe::query<Vst::IAudioProcessor>(*c, INLINE_UID_OF(Vst::IAudioProcessor)) &&
                     notes && notes->getNoteExpressionValueByString(0, 0, Vst::kTuningTypeID, u"-12.5", value) == kResultOk &&
                     std::abs(value - (.5 - 12.5 / 240)) < 1e-12 &&
                     notes->getNoteExpressionValueByString(0, 0, Vst::kTuningTypeID, u"12x", value) == kInvalidArgument;
            } else {
                ++gains;
                const auto capture = [&] {
                    StateStream stream({}, true);
                    if (c->getState(&stream) != kResultOk || stream.writeFailed()) return std::string{};
                    return stream.bytes();
                };
                const auto restore = [&](Vst::IEditController& controller, const std::string& state) {
                    StateStream stream(state);
                    return c->setState(&stream) == kResultOk &&
                           stream.seek(0, IBStream::kIBSeekSet, nullptr) == kResultOk &&
                           controller.setComponentState(&stream) == kResultOk;
                };
                const auto id = gain_session::to_hex(std::string(info.cid, sizeof(TUID)));
                const char* error = parameter_probe::session(*c, std::cin, std::cout, id, capture, restore, 0);
                if (error) std::cerr << error << '\n';
                ok = !error;
            }
        }
        if (c->terminate() != kResultOk || !ok) return false;
    }
    return instrument || (tools == 1 && gains == 1);
}
}

int main(int argc, char** argv) {
    if (argc != 2 && !(argc == 3 && std::strcmp(argv[2], "--instrument") == 0)) return 1;
    auto url = CFURLCreateFromFileSystemRepresentation(nullptr, reinterpret_cast<const UInt8*>(argv[1]),
                                                      std::strlen(argv[1]), true);
    if (!url) return 2;
    auto bundle = CFBundleCreate(nullptr, url);
    CFRelease(url);
    if (!bundle) return 3;
    bool ok = false;
    if (CFBundleLoadExecutable(bundle)) {
        auto enter = reinterpret_cast<bool (*)(void*)>(CFBundleGetFunctionPointerForName(bundle, CFSTR("bundleEntry")));
        auto leave = reinterpret_cast<bool (*)()>(CFBundleGetFunctionPointerForName(bundle, CFSTR("bundleExit")));
        using Factory = Steinberg::IPluginFactory* (PLUGIN_API*)();
        auto get = reinterpret_cast<Factory>(CFBundleGetFunctionPointerForName(bundle, CFSTR("GetPluginFactory")));
        if (enter && leave && get && enter(bundle)) {
            if (auto factory = get()) {
                ok = probe(*factory, argc == 3);
                factory->release();
            }
            ok = leave() && ok;
        }
        CFBundleUnloadExecutable(bundle);
    }
    CFRelease(bundle);
    return ok ? 0 : 4;
}
