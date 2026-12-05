#pragma once

#include "pluginterfaces/vst/ivstaudioprocessor.h"
#include "pluginterfaces/vst/ivsteditcontroller.h"
#include "pluginterfaces/vst/ivstparameterchanges.h"

#include <algorithm>
#include <array>
#include <memory>

namespace parameter_probe {
using namespace Steinberg;
using namespace Steinberg::Vst;

// Host-owned stack objects borrowed by the processor during a single block.
template <class Interface>
class Borrowed : public Interface {
public:
    tresult PLUGIN_API queryInterface(const TUID, void** out) override {
        if (!out) return kInvalidArgument;
        *out = nullptr;
        return kNoInterface;
    }
    uint32 PLUGIN_API addRef() override { return ++refs_; }
    uint32 PLUGIN_API release() override { return --refs_; }

private:
    uint32 refs_ = 1;
};

class SinglePoint final : public Borrowed<IParamValueQueue> {
public:
    SinglePoint(ParamID id, ParamValue value, int32 offset) : id_(id), value_(value), offset_(offset) {}
    ParamID PLUGIN_API getParameterId() override { return id_; }
    int32 PLUGIN_API getPointCount() override { return 1; }
    tresult PLUGIN_API getPoint(int32 index, int32& offset, ParamValue& value) override {
        if (index != 0) return kInvalidArgument;
        offset = offset_;
        value = value_;
        return kResultOk;
    }
    tresult PLUGIN_API addPoint(int32, ParamValue, int32&) override { return kNotImplemented; }

private:
    ParamID id_;
    ParamValue value_;
    int32 offset_;
};

class SingleChange final : public Borrowed<IParameterChanges> {
public:
    SingleChange(ParamID id, ParamValue value, int32 offset = 0) : point_(id, value, offset) {}
    int32 PLUGIN_API getParameterCount() override { return 1; }
    IParamValueQueue* PLUGIN_API getParameterData(int32 index) override { return index == 0 ? &point_ : nullptr; }
    IParamValueQueue* PLUGIN_API addParameterData(const ParamID&, int32&) override { return nullptr; }

private:
    SinglePoint point_;
};

struct Release {
    void operator()(FUnknown* pointer) const { pointer->release(); }
};

template <class Interface>
auto query(IComponent& component, const TUID iid) {
    void* raw = nullptr;
    const auto status = component.queryInterface(iid, &raw);
    return std::unique_ptr<Interface, Release>(status == kResultOk ? static_cast<Interface*>(raw) : nullptr);
}

inline const char* check(IComponent& component) {
    const auto controller = query<IEditController>(component, INLINE_UID_OF(IEditController));
    const auto processor = query<IAudioProcessor>(component, INLINE_UID_OF(IAudioProcessor));
    if (!controller || !processor) return "missing controller or processor";
    ParameterInfo parameter{};
    if (controller->getParameterCount() != 1 || controller->getParameterInfo(0, parameter) != kResultOk ||
        parameter.stepCount != 0 || (parameter.flags & ParameterInfo::kIsReadOnly) ||
        parameter.units[0] != u'%' || parameter.units[1] != 0) return "unexpected gain descriptor";
    const auto id = parameter.id;
    const auto initial = controller->getParamNormalized(id);
    const auto edited = controller->plainParamToNormalized(id, 25.5);
    if (initial != parameter.defaultNormalizedValue || controller->normalizedParamToPlain(id, initial) != 35 ||
        controller->normalizedParamToPlain(id, edited) != 25.5) return "unexpected gain conversion";
    SpeakerArrangement mono = SpeakerArr::kMono;
    ProcessSetup setup{kRealtime, kSample32, 4, 48000};
    if (processor->setBusArrangements(&mono, 1, &mono, 1) != kResultOk ||
        processor->setupProcessing(setup) != kResultOk || component.setActive(true) != kResultOk) {
        return "could not prepare mono processing";
    }
    if (processor->setProcessing(true) != kResultOk) {
        component.setActive(false);
        return "could not start processing";
    }

    const auto render = [&]() -> const char* {
        std::array<Sample32, 4> input{1.0f, -0.5f, 0.25f, 0.0f}, output{};
        Sample32* inputChannels[] = {input.data()};
        Sample32* outputChannels[] = {output.data()};
        AudioBusBuffers in, out;
        in.numChannels = out.numChannels = 1;
        in.channelBuffers32 = inputChannels;
        out.channelBuffers32 = outputChannels;
        ProcessData block;
        block.numSamples = 4;
        block.numInputs = block.numOutputs = 1;
        block.inputs = &in;
        block.outputs = &out;
        const auto blockMatches = [&](IParameterChanges* changes, ParamValue gain) {
            block.inputParameterChanges = changes;
            return processor->process(block) == kResultOk &&
                std::equal(input.begin(), input.end(), output.begin(), [gain](Sample32 a, Sample32 b) {
                    return a * static_cast<Sample32>(gain) == b;
                });
        };
        if (!blockMatches(nullptr, initial)) return "initial audio gain differs";
        if (controller->setParamNormalized(id, edited) != kResultOk || controller->getParamNormalized(id) != edited ||
            !blockMatches(nullptr, initial)) return "controller value and processor gain did not stay separate";
        SingleChange apply(id, edited);
        if (!blockMatches(&apply, edited) || !blockMatches(nullptr, edited)) return "queued gain did not reach audio";
        SingleChange invalid(id, initial, 1);
        const auto previous = output;
        block.inputParameterChanges = &invalid;
        if (processor->process(block) != kInvalidArgument || output != previous ||
            !blockMatches(nullptr, edited)) return "rejected offset changed audio or retained gain";
        SingleChange restore(id, initial);
        if (controller->setParamNormalized(id, initial) != kResultOk || controller->getParamNormalized(id) != initial ||
            !blockMatches(&restore, initial) || !blockMatches(nullptr, initial)) return "restore did not reach audio";
        return nullptr;
    };
    const auto error = render();
    const auto stopped = processor->setProcessing(false);
    const auto deactivated = component.setActive(false);
    if (error) return error;
    return stopped == kResultOk && deactivated == kResultOk ? nullptr : "could not stop processing";
}
}
