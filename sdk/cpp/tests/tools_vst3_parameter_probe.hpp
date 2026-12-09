#pragma once

#include "pluginterfaces/vst/ivstaudioprocessor.h"
#include "pluginterfaces/vst/ivsteditcontroller.h"
#include "pluginterfaces/vst/ivstparameterchanges.h"
#include "../../portable-dsp/examples/common/gain_session.hpp"

#include <algorithm>
#include <array>
#include <cstring>
#include <memory>
#include <optional>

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

class ParameterTitlesHandler final : public Borrowed<IComponentHandler> {
public:
    tresult PLUGIN_API queryInterface(const TUID iid, void** out) override {
        if (!out) return kInvalidArgument;
        *out = nullptr;
        if (!iid || (std::memcmp(iid, INLINE_UID_OF(IComponentHandler), sizeof(TUID)) != 0 &&
                     std::memcmp(iid, INLINE_UID_OF(FUnknown), sizeof(TUID)) != 0)) return kNoInterface;
        *out = static_cast<IComponentHandler*>(this);
        addRef();
        return kResultOk;
    }
    tresult PLUGIN_API beginEdit(ParamID) override { return kNotImplemented; }
    tresult PLUGIN_API performEdit(ParamID, ParamValue) override { return kNotImplemented; }
    tresult PLUGIN_API endEdit(ParamID) override { return kNotImplemented; }
    tresult PLUGIN_API restartComponent(int32 flags) override {
        if (flags & kParamTitlesChanged) ++notices;
        return kResultOk;
    }
    unsigned notices{};
};

class ParameterQueue final : public Borrowed<IParamValueQueue> {
public:
    struct Point { int32 offset; ParamValue value; };
    ParameterQueue(ParamID id, ParamValue value, int32 offset) : id_(id), count_(1), points_{{{offset, value}}} {}
    ParameterQueue(ParamID id, const std::array<Point, 4>& points, int32 count)
        : id_(id), count_(count), points_(points) {}
    ParamID PLUGIN_API getParameterId() override { return id_; }
    int32 PLUGIN_API getPointCount() override { return count_; }
    tresult PLUGIN_API getPoint(int32 index, int32& offset, ParamValue& value) override {
        if (index < 0 || index >= count_) return kInvalidArgument;
        offset = points_[index].offset;
        value = points_[index].value;
        return kResultOk;
    }
    tresult PLUGIN_API addPoint(int32, ParamValue, int32&) override { return kNotImplemented; }

private:
    ParamID id_;
    int32 count_;
    std::array<Point, 4> points_;
};

class SingleChange final : public Borrowed<IParameterChanges> {
public:
    SingleChange(ParamID id, ParamValue value, int32 offset = 0) : point_(id, value, offset) {}
    SingleChange(ParamID id, const std::array<ParameterQueue::Point, 4>& points, int32 count)
        : point_(id, points, count) {}
    int32 PLUGIN_API getParameterCount() override { return 1; }
    IParamValueQueue* PLUGIN_API getParameterData(int32 index) override { return index == 0 ? &point_ : nullptr; }
    IParamValueQueue* PLUGIN_API addParameterData(const ParamID&, int32&) override { return nullptr; }

private:
    ParameterQueue point_;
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
    bool renderInput(const std::array<Sample32, 4>& input) {
        const auto previous = input_;
        input_ = input;
        const auto result = render(nullptr);
        input_ = previous;
        return result == kResultOk;
    }
    std::array<Sample32, 4> output{};
    void useUnitInput() { input_.fill(1); }

private:
    IAudioProcessor& processor_;
    std::array<Sample32, 4> input_{1.0f, -0.5f, 0.25f, 0.0f};
    Sample32* inputChannels_[1]{input_.data()};
    Sample32* outputChannels_[1]{output.data()};
    AudioBusBuffers in_, out_;
    ProcessData data_;
};

template <class Run>
const char* withGain(IComponent& component, Run run, int steps = 0) {
    const auto controller = query<IEditController>(component, INLINE_UID_OF(IEditController));
    const auto processor = query<IAudioProcessor>(component, INLINE_UID_OF(IAudioProcessor));
    if (!controller || !processor) return "missing controller or processor";
    ParameterInfo parameter{};
    if (controller->getParameterCount() != 1 || controller->getParameterInfo(0, parameter) != kResultOk ||
        parameter.stepCount != steps || (parameter.flags & ParameterInfo::kIsReadOnly) ||
        parameter.units[0] != (steps ? 0 : u'%') || parameter.units[1] != 0)
        return "unexpected gain descriptor";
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

inline const char* checkSidechain(IComponent& component) {
    const auto processor = query<IAudioProcessor>(component, INLINE_UID_OF(IAudioProcessor));
    SpeakerArrangement arrangements[]{SpeakerArr::kMono, SpeakerArr::kMono};
    SpeakerArrangement outputArrangement = SpeakerArr::kMono;
    ProcessSetup setup{kRealtime, kSample32, 4, 48000};
    if (!processor || processor->setBusArrangements(arrangements, 2, &outputArrangement, 1) != kResultOk ||
        component.activateBus(kAudio, kInput, 1, true) != kResultOk ||
        processor->setupProcessing(setup) != kResultOk || component.setActive(true) != kResultOk) {
        return "could not prepare the auxiliary input";
    }
    if (processor->setProcessing(true) != kResultOk) {
        component.setActive(false);
        return "could not start sidechain processing";
    }
    Sample32 program[]{1.0f, -1.0f, 0.5f, -0.5f};
    Sample32 detector[]{0.0f, 0.5f, -1.0f, 0.0f};
    Sample32 samples[4]{};
    Sample32* programChannels[]{program};
    Sample32* detectorChannels[]{detector};
    Sample32* outputChannels[]{samples};
    AudioBusBuffers inputs[2]{}, output{};
    inputs[0].numChannels = inputs[1].numChannels = output.numChannels = 1;
    inputs[0].channelBuffers32 = programChannels;
    inputs[1].channelBuffers32 = detectorChannels;
    output.channelBuffers32 = outputChannels;
    ProcessData data;
    data.numSamples = 4;
    data.numInputs = 2;
    data.numOutputs = 1;
    data.inputs = inputs;
    data.outputs = &output;
    const auto rendered = processor->process(data);
    const auto stopped = processor->setProcessing(false);
    const auto deactivated = component.setActive(false);
    const Sample32 expected[]{0.35f, -0.175f, 0.0f, -0.175f};
    if (rendered != kResultOk || !std::equal(std::begin(expected), std::end(expected), std::begin(samples))) {
        return "unexpected auxiliary input samples";
    }
    return stopped == kResultOk && deactivated == kResultOk ? nullptr : "could not stop sidechain processing";
}

// The dedicated fixture stores its processor's exact normalized gain in V3AP state.
inline std::optional<ParamValue> automationGain(const std::string& state) {
    constexpr char header[]{'V', '3', 'A', 'P', 1, 0, 0, 0};
    if (state.size() != 16 || std::memcmp(state.data(), header, sizeof(header)) != 0) return std::nullopt;
    uint64 bits = 0;
    for (unsigned index = 0; index < 8; ++index) {
        bits |= static_cast<uint64>(static_cast<unsigned char>(state[index + 8])) << (8 * index);
    }
    ParamValue gain{};
    static_assert(sizeof(gain) == sizeof(bits));
    std::memcpy(&gain, &bits, sizeof(gain));
    if (!std::isfinite(gain) || gain < 0 || gain > 1) return std::nullopt;
    return gain;
}

template <class Capture>
const char* automation(IComponent& component, std::istream& commands, std::ostream& replies, Capture capture) {
    return withGain(component, [&](IEditController& controller, const ParameterInfo& parameter,
                                  GainBlock& block) -> const char* {
        std::array<gain_session::BlockPlan, 16> plans{};
        unsigned count{};
        if (!(parameter.flags & ParameterInfo::kCanAutomate) || !gain_session::read_block_sequence(commands, plans, count))
            return "invalid automation fixture or plan";
        block.useUnitInput();
        for (unsigned blockIndex = 0; blockIndex < count; ++blockIndex) {
            const auto& plan = plans[blockIndex];
            const auto before = automationGain(capture());
            if (!before || controller.normalizedParamToPlain(parameter.id, *before) != plan.before)
                return "stale automation gain";
            std::array<ParameterQueue::Point, 4> points{};
            for (unsigned index = 0; index < plan.count; ++index) {
                const auto [frame, percent] = plan.points[index];
                const auto normalized = controller.plainParamToNormalized(parameter.id, percent);
                if (controller.normalizedParamToPlain(parameter.id, normalized) != percent) return "inexact automation value";
                points[index] = {static_cast<int32>(frame), normalized};
            }
            if (blockIndex == 0 && plan.count) {
                const auto previous = block.output;
                auto malformed = points;
                malformed[plan.count - 1].offset = 4;
                SingleChange invalid(parameter.id, malformed, static_cast<int32>(plan.count));
                if (block.render(&invalid) != kInvalidArgument || block.output != previous ||
                    automationGain(capture()) != before) return "invalid automation changed audio or gain";
            }
            SingleChange change(parameter.id, points, static_cast<int32>(plan.count));
            if (block.render(plan.count ? &change : nullptr) != kResultOk) return "automation queue failed";
            const auto last = plan.count ? points[plan.count - 1].value : *before;
            if (automationGain(capture()) != last) return "automation gain was not carried";
            replies << "automation samples" << std::setprecision(std::numeric_limits<double>::max_digits10);
            for (auto sample : block.output) replies << ' ' << sample;
            replies << ' ' << controller.normalizedParamToPlain(parameter.id, last) << '\n';
        }
        return nullptr;
    });
}

template <class Capture, class Restore>
const char* session(IComponent& component, std::istream& commands, std::ostream& replies,
                    std::string_view pluginId, Capture capture, Restore restore, int steps, bool metadata = false) {
    return withGain(component, [&](IEditController& controller, const ParameterInfo& parameter,
                                  GainBlock& block) -> const char* {
        const auto id = parameter.id;
        const double wireScale = steps ? 100 : 1;
        const double signalScale = steps == 2 ? 2 : 1;
        if (steps == 2) {
            const std::u16string_view labels[]{u"Muted", u"Unity", u"Double"};
            for (unsigned index = 0; index < 3; ++index) {
                String128 text{};
                ParamValue actual{};
                const double normalized = index / 2.0;
                if (controller.getParamStringByValue(id, normalized, text) != kResultOk ||
                    std::u16string_view(text) != labels[index] ||
                    controller.getParamValueByString(id, text, actual) != kResultOk || actual != normalized)
                    return "unexpected choice label or normalized value";
            }
        }
        const auto read = [&]() -> std::optional<gain_session::Reading> {
            const auto current = controller.getParamNormalized(id);
            if (!block.matches(nullptr, current * signalScale)) return std::nullopt;
            return gain_session::Reading{controller.normalizedParamToPlain(id, current) * wireScale, block.output};
        };
        const auto canSet = [&](double after) {
            if (steps) return after == 0 || after == 100 || (steps == 2 && after == 200);
            return controller.normalizedParamToPlain(id, controller.plainParamToNormalized(id, after)) == after;
        };
        const auto set = [&](double after) -> std::optional<gain_session::Reading> {
            const auto next = controller.plainParamToNormalized(id, after / wireScale);
            SingleChange change(id, next);
            if (controller.setParamNormalized(id, next) != kResultOk || controller.getParamNormalized(id) != next ||
                !block.matches(&change, next * signalScale)) return std::nullopt;
            return gain_session::Reading{controller.normalizedParamToPlain(id, next) * wireScale, block.output};
        };
        ParameterTitlesHandler handler;
        std::function<std::string()> readInfo;
        if (metadata) {
            if (controller.setComponentHandler(&handler) != kResultOk) return "could not attach title callback";
            readInfo = [&]() -> std::string {
                ParameterInfo current{};
                if (controller.getParameterInfo(0, current) != kResultOk || current.id != id) return {};
                std::string name;
                for (const auto code : current.title) {
                    if (code == 0) break;
                    if (code > 127) return {};
                    name += static_cast<char>(code);
                }
                if (name.empty()) return {};
                return std::to_string(handler.notices) + " " + gain_session::to_hex(name);
            };
        }
        const auto error = gain_session::run(commands, replies, id, "vst3", pluginId, read, canSet, set, capture,
                                 [&](const std::string& state) { return restore(controller, state); },
                                 steps == 2 ? 200 : 100, nullptr, readInfo,
                                 [&](const gain_session::PcmChannels& input, unsigned channels)
                                     -> std::optional<gain_session::Reading> {
                                     if (channels != 1 || !block.renderInput(input[0])) return std::nullopt;
                                     return gain_session::Reading{0, block.output};
                                 });
        if (metadata && controller.setComponentHandler(nullptr) != kResultOk) return "could not detach title callback";
        return error;
    }, steps);
}
}
