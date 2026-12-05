#pragma once

#include "pluginterfaces/vst/ivstaudioprocessor.h"
#include "pluginterfaces/vst/ivsteditcontroller.h"
#include "pluginterfaces/vst/ivstparameterchanges.h"

#include <algorithm>
#include <array>
#include <cmath>
#include <iomanip>
#include <iostream>
#include <limits>
#include <locale>
#include <memory>
#include <sstream>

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

class GainBlock {
public:
    explicit GainBlock(IAudioProcessor& processor) : processor_(processor) {
        in_.numChannels = out_.numChannels = 1;
        in_.channelBuffers32 = inputChannels_;
        out_.channelBuffers32 = outputChannels_;
        data_.numSamples = static_cast<int32>(input_.size());
        data_.numInputs = data_.numOutputs = 1;
        data_.inputs = &in_;
        data_.outputs = &out_;
    }

    tresult render(IParameterChanges* changes) {
        data_.inputParameterChanges = changes;
        return processor_.process(data_);
    }
    bool matches(IParameterChanges* changes, ParamValue gain) {
        return render(changes) == kResultOk &&
            std::equal(input_.begin(), input_.end(), output.begin(), [gain](Sample32 a, Sample32 b) {
                return a * static_cast<Sample32>(gain) == b;
            });
    }
    std::array<Sample32, 4> output{};

private:
    IAudioProcessor& processor_;
    std::array<Sample32, 4> input_{1.0f, -0.5f, 0.25f, 0.0f};
    Sample32* inputChannels_[1]{input_.data()};
    Sample32* outputChannels_[1]{output.data()};
    AudioBusBuffers in_, out_;
    ProcessData data_;
};

template <class Run>
const char* withGain(IComponent& component, Run run) {
    const auto controller = query<IEditController>(component, INLINE_UID_OF(IEditController));
    const auto processor = query<IAudioProcessor>(component, INLINE_UID_OF(IAudioProcessor));
    if (!controller || !processor) return "missing controller or processor";
    ParameterInfo parameter{};
    if (controller->getParameterCount() != 1 || controller->getParameterInfo(0, parameter) != kResultOk ||
        parameter.stepCount != 0 || (parameter.flags & ParameterInfo::kIsReadOnly) ||
        parameter.units[0] != u'%' || parameter.units[1] != 0) return "unexpected gain descriptor";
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

    GainBlock block(*processor);
    const auto error = run(*controller, parameter, block);
    const auto stopped = processor->setProcessing(false);
    const auto deactivated = component.setActive(false);
    if (error) return error;
    return stopped == kResultOk && deactivated == kResultOk ? nullptr : "could not stop processing";
}

inline const char* check(IComponent& component) {
    return withGain(component, [](IEditController& controller, const ParameterInfo& parameter,
                                  GainBlock& block) -> const char* {
        const auto id = parameter.id;
        const auto initial = controller.getParamNormalized(id);
        const auto edited = controller.plainParamToNormalized(id, 25.5);
        if (initial != parameter.defaultNormalizedValue || controller.normalizedParamToPlain(id, initial) != 35 ||
            controller.normalizedParamToPlain(id, edited) != 25.5) return "unexpected gain conversion";
        if (!block.matches(nullptr, initial)) return "initial audio gain differs";
        if (controller.setParamNormalized(id, edited) != kResultOk || controller.getParamNormalized(id) != edited ||
            !block.matches(nullptr, initial)) return "controller value and processor gain did not stay separate";
        SingleChange apply(id, edited);
        if (!block.matches(&apply, edited) || !block.matches(nullptr, edited)) return "queued gain did not reach audio";
        SingleChange invalid(id, initial, 1);
        const auto previous = block.output;
        if (block.render(&invalid) != kInvalidArgument || block.output != previous ||
            !block.matches(nullptr, edited)) return "rejected offset changed audio or retained gain";
        SingleChange restore(id, initial);
        if (controller.setParamNormalized(id, initial) != kResultOk || controller.getParamNormalized(id) != initial ||
            !block.matches(&restore, initial) || !block.matches(nullptr, initial)) return "restore did not reach audio";
        return nullptr;
    });
}

inline const char* session(IComponent& component, std::istream& commands, std::ostream& replies) {
    return withGain(component, [&](IEditController& controller, const ParameterInfo& parameter,
                                  GainBlock& block) -> const char* {
        const auto id = parameter.id;
        replies << "parameter ready " << id << std::endl;
        char line[128]{};
        while (commands.getline(line, sizeof(line))) {
            std::istringstream command(line);
            command.imbue(std::locale::classic());
            std::string verb, extra;
            command >> verb;
            if (verb == "quit" && !(command >> extra)) return nullptr;
            const auto current = controller.getParamNormalized(id);
            const auto plain = controller.normalizedParamToPlain(id, current);
            if (verb == "read" && !(command >> extra)) {
                if (!block.matches(nullptr, current)) return "controller and audio gain differ on read";
                replies << "parameter value " << std::setprecision(std::numeric_limits<double>::max_digits10)
                        << plain << ' ' << block.output.front() << std::endl;
                continue;
            }
            ParamValue before{}, after{};
            if (verb != "set" || !(command >> before >> after) || (command >> extra) ||
                !std::isfinite(before) || !std::isfinite(after) || after < 0 || after > 100) {
                replies << "parameter invalid" << std::endl;
                continue;
            }
            if (plain != before) {
                replies << "parameter stale" << std::endl;
                continue;
            }
            const auto next = controller.plainParamToNormalized(id, after);
            if (controller.normalizedParamToPlain(id, next) != after) {
                replies << "parameter invalid" << std::endl;
                continue;
            }
            SingleChange change(id, next);
            if (controller.setParamNormalized(id, next) != kResultOk || controller.getParamNormalized(id) != next ||
                !block.matches(&change, next)) return "native update or audio readback failed";
            replies << "parameter applied " << std::setprecision(std::numeric_limits<double>::max_digits10)
                    << controller.normalizedParamToPlain(id, controller.getParamNormalized(id)) << ' '
                    << block.output.front() << std::endl;
        }
        return "parameter session ended before quit";
    });
}
}
