// SPDX-License-Identifier: MIT
#include "ostf/tools_vst3_draft.hpp"
#include "tools_vst3_state_stream.hpp"
#include "pluginterfaces/vst/ivstcomponent.h"
#include "pluginterfaces/vst/ivstnoteexpression.h"
#include "tools_vst3_parameter_probe.hpp"
#include "audition.hpp"
#include <CoreFoundation/CoreFoundation.h>
#include <iostream>

bool renderOutput(Steinberg::Vst::IComponent&, int, std::string_view);

namespace {
using namespace Steinberg;
namespace draft = ostf::tools::vst3_draft;
using ostf::fixture::StateStream;

std::string captureState(Vst::IComponent& device) {
    StateStream stream({}, true);
    if (device.getState(&stream) != kResultOk || stream.writeFailed()) return {};
    return stream.bytes();
}

// Keep both processors active in the same address space, including during Undo.
bool isolatedPair(IPluginFactory& factory, const TUID cid, Vst::IComponent& lead) {
    using namespace parameter_probe;
    void* raw = nullptr;
    if (factory.createInstance(cid, INLINE_UID_OF(Vst::IComponent), &raw) != kResultOk || !raw) return false;
    std::unique_ptr<Vst::IComponent, Release> backing(static_cast<Vst::IComponent*>(raw));
    if (backing.get() == &lead || backing->initialize(nullptr) != kResultOk) return false;
    const auto initial = captureState(lead);
    const auto error = withGain(lead, [&](auto& a, const auto& pa, GainBlock& left) {
        return withGain(*backing, [&](auto& b, const auto& pb, GainBlock& right) -> const char* {
            const auto update = [](auto& control, auto id, GainBlock& block, double gain) {
                SingleChange change(id, gain);
                return control.setParamNormalized(id, gain) == kResultOk && block.matches(&change, gain);
            };
            const auto both = [&](double x, double y) {
                return a.getParamNormalized(pa.id) == x && b.getParamNormalized(pb.id) == y &&
                       left.matches(nullptr, x) && right.matches(nullptr, y);
            };
            if (initial.empty() || initial != captureState(*backing) || !both(.35, .35))
                return "initial pair differs";
            if (!update(a, pa.id, left, .25) || !both(.25, .35) || captureState(*backing) != initial)
                return "lead edit crossed instances";
            const auto edited = captureState(lead);
            if (edited.empty() || edited == initial || !update(b, pb.id, right, .75) ||
                !both(.25, .75) || captureState(lead) != edited) return "backing edit crossed instances";
            if (!update(b, pb.id, right, .35) || !both(.25, .35) || captureState(lead) != edited ||
                captureState(*backing) != initial || !update(a, pa.id, left, .35) ||
                !both(.35, .35) || captureState(lead) != initial || captureState(*backing) != initial)
                return "pair Undo mismatch";
            return nullptr;
        });
    });
    if (error) std::cerr << error << '\n';
    return backing->terminate() == kResultOk && !error;
}

bool midiSession(Vst::IComponent& component, const std::string& description) {
    std::cout << description << std::endl;
    std::string wire, reply;
    while (std::getline(std::cin, wire)) {
        if (wire == "quit") return true;
        if (wire.size() > draft::max_description_bytes ||
            draft::readToolProposal(component, wire, reply) != kResultOk) {
            std::cout << "declined" << std::endl;
        } else {
            std::cout << reply << std::endl;
        }
    }
    return false;
}

bool probe(IPluginFactory& factory, bool instrument, bool midi, int auditionRate, std::string_view mode) {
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
            if (midi) {
                const bool served = midiSession(*c, description);
                return c->terminate() == kResultOk && served;
            }
            ++tools;
            const auto request = R"({"revision":1,"operation":"example.org/quantize-clip-v1","target":"clip-selection","input":{"clipId":"clip1","startTick":121}})";
            ok = description.find("example.org/quantize-clip-v1") != std::string::npos &&
                 draft::readToolProposal(*c, request, proposal) == kResultOk &&
                 proposal == R"({"clipId":"clip1","startTick":120})";
            std::cerr << description << '\n' << proposal << '\n';
        } else if (result == kNoInterface && stage == draft::DiscoveryStage::queryInterface) {
            if (auditionRate) {
                ok = mode == "--audition" ? audition::run(*c, auditionRate)
                                           : renderOutput(*c, auditionRate, mode);
            } else if (instrument) {
                auto notes = parameter_probe::query<Vst::INoteExpressionController>(
                    *c, INLINE_UID_OF(Vst::INoteExpressionController));
                double value{};
                ok = parameter_probe::query<Vst::IAudioProcessor>(*c, INLINE_UID_OF(Vst::IAudioProcessor)) &&
                     notes && notes->getNoteExpressionValueByString(0, 0, Vst::kTuningTypeID, u"-12.5", value) == kResultOk &&
                     std::abs(value - (.5 - 12.5 / 240)) < 1e-12 &&
                     notes->getNoteExpressionValueByString(0, 0, Vst::kTuningTypeID, u"12x", value) == kInvalidArgument;
            } else if (!midi) {
                ++gains;
                if (!isolatedPair(factory, info.cid, *c)) {
                    c->terminate();
                    return false;
                }
                std::cerr << "Same-process VST3 pair: isolated controller, PCM and state after edits and Undo\n";
                const auto capture = [&] { return captureState(*c); };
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
    int auditionRate = 0;
    const std::string_view mode = argc >= 3 ? argv[2] : "";
    if ((argc == 3 || argc == 4) && (mode == "--audition" || mode == "--pull" ||
                                    mode == "--pull-chain" || mode == "--device-chain" || mode == "--play-chain" ||
                                    mode == "--pull-replay" || mode == "--device-replay" ||
                                    mode == "--pull-stop" || mode == "--device-control" ||
                                    mode == "--play-control" || mode == "--device-check" || mode == "--play")) {
        const std::string_view rate = argc == 4 ? argv[3] : "48000";
        if (rate == "44100") auditionRate = 44100;
        else if (rate == "48000") auditionRate = 48000;
        else if (rate == "96000") auditionRate = 96000;
        else return 1;
    }
    const bool instrument = auditionRate != 0 || (argc == 3 && std::strcmp(argv[2], "--instrument") == 0);
    const bool parameterSession = argc == 4 && std::strcmp(argv[2], "--fixture") == 0 &&
                                  std::strcmp(argv[3], "--parameter-session") == 0;
    const bool midi = argc == 3 && std::strcmp(argv[2], "--midi-session") == 0;
    if (argc != 2 && !instrument && !parameterSession && !midi) return 1;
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
                ok = probe(*factory, instrument, midi, auditionRate, mode);
                factory->release();
            }
            ok = leave() && ok;
        }
        CFBundleUnloadExecutable(bundle);
    }
    CFRelease(bundle);
    return ok ? 0 : 4;
}
