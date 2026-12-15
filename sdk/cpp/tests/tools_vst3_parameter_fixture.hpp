#pragma once

#include "pluginterfaces/base/ibstream.h"
#include "pluginterfaces/vst/ivstaudioprocessor.h"
#include "pluginterfaces/vst/ivsteditcontroller.h"
#include "pluginterfaces/vst/ivstparameterchanges.h"
#include "pluginterfaces/vst/ivstunits.h"

#include <algorithm>
#include <array>
#include <cmath>
#include <cstring>
#include <iterator>
#include <limits>
#include <string_view>
#ifdef OSTF_VST3_SIDECHAIN_HOST_TRACE
#include "vst3_sidechain_callback_trace.hpp"
#endif

namespace parameter_fixture {
using namespace Steinberg;
using namespace Steinberg::Vst;

#ifdef OSTF_VST3_SIDECHAIN_FIXTURE
constexpr bool sidechainFixture = true;
#else
constexpr bool sidechainFixture = false;
#endif
#ifdef OSTF_VST3_SIDECHAIN_PADDED_DETECTOR
constexpr bool paddedDetector = true;
#else
constexpr bool paddedDetector = false;
#endif
#ifdef OSTF_VST3_SIDECHAIN_DUPLICATED_DETECTOR
constexpr bool duplicatedDetector = true;
#else
constexpr bool duplicatedDetector = false;
#endif

#ifdef OSTF_VST3_SWITCH_FIXTURE
constexpr bool signalSwitch = true;
#else
constexpr bool signalSwitch = false;
#endif
#ifdef OSTF_VST3_CHOICE_FIXTURE
constexpr bool levelChoice = true;
#else
constexpr bool levelChoice = false;
#endif
constexpr std::u16string_view levelLabels[]{u"Muted", u"Unity", u"Double"};
#ifdef OSTF_VST3_AUTOMATION_FIXTURE
constexpr bool automationFixture = true;
#else
constexpr bool automationFixture = false;
#endif
#ifdef OSTF_VST3_METADATA_FIXTURE
constexpr bool metadataFixture = true;
#else
constexpr bool metadataFixture = false;
#endif

class Gain final : public IComponent, public IEditController, public IAudioProcessor {
public:
    ~Gain() {
#ifdef OSTF_VST3_SIDECHAIN_HOST_TRACE
        callbackTrace_.finish();
#endif
        if (handler_) handler_->release();
    }
    tresult PLUGIN_API queryInterface(const TUID iid, void** out) override {
        if (!out) return kInvalidArgument;
        const auto is = [iid](const TUID expected) { return iid && std::memcmp(iid, expected, sizeof(TUID)) == 0; };
        *out = nullptr;
        if (is(INLINE_UID_OF(IComponent)) || is(INLINE_UID_OF(IPluginBase)) || is(INLINE_UID_OF(FUnknown))) {
            *out = static_cast<IComponent*>(this);
        } else if (is(INLINE_UID_OF(IEditController))) {
            *out = static_cast<IEditController*>(this);
        } else if (is(INLINE_UID_OF(IAudioProcessor))) {
            *out = static_cast<IAudioProcessor*>(this);
        }
        if (!*out) return kNoInterface;
        addRef();
        return kResultOk;
    }

    uint32 PLUGIN_API addRef() override { return ++refs_; }
    uint32 PLUGIN_API release() override {
        const auto remaining = --refs_;
        if (!remaining) delete this;
        return remaining;
    }
    tresult PLUGIN_API initialize(FUnknown*) override { return kResultOk; }
    tresult PLUGIN_API terminate() override { return setComponentHandler(nullptr); }
    tresult PLUGIN_API getControllerClassId(TUID) override { return kResultFalse; }
    tresult PLUGIN_API setIoMode(IoMode) override { return kResultOk; }
    int32 PLUGIN_API getBusCount(MediaType type, BusDirection direction) override {
        if (type != kAudio) return 0;
        if (direction == kInput) return sidechainFixture ? 2 : 1;
        return direction == kOutput ? 1 : 0;
    }
    tresult PLUGIN_API getBusInfo(MediaType type, BusDirection direction, int32 index, BusInfo& bus) override {
        if (index < 0 || index >= getBusCount(type, direction)) return kInvalidArgument;
        bus = {};
        bus.mediaType = type;
        bus.direction = direction;
        bus.channelCount = index == 0 ? mainChannels_ : detectorChannels_;
        bus.busType = index == 0 ? kMain : kAux;
        bus.flags = BusInfo::kDefaultActive;
        std::copy_n(u"Mono", 5, bus.name);
        return kResultOk;
    }
    tresult PLUGIN_API getRoutingInfo(RoutingInfo&, RoutingInfo&) override { return kNotImplemented; }
    tresult PLUGIN_API activateBus(MediaType type, BusDirection direction, int32 index, TBool active) override {
        if (index < 0 || index >= getBusCount(type, direction)) return kInvalidArgument;
        if constexpr (sidechainFixture) {
            if (direction == kInput && index == 1) sidechainActive_ = active;
        }
        return kResultOk;
    }
    tresult PLUGIN_API setActive(TBool active) override {
#ifdef OSTF_VST3_SIDECHAIN_HOST_TRACE
        if (active && !active_) callbackTrace_.begin(sampleRate_, mainChannels_ == 2);
        if (!active && active_) callbackTrace_.finish();
#endif
        active_ = active;
        return kResultOk;
    }
    tresult PLUGIN_API setComponentState(IBStream* stream) override {
        const auto result = readState(stream, controllerGain_);
        if constexpr (metadataFixture) {
            if (result == kResultOk && !recalledName_) {
                recalledName_ = true;
                if (handler_) handler_->restartComponent(kParamTitlesChanged);
            }
        }
        return result;
    }
    tresult PLUGIN_API setState(IBStream* stream) override { return readState(stream, processorGain_); }
    tresult PLUGIN_API getState(IBStream* stream) override {
        if (!stream) return kInvalidArgument;
        uint64 bits{};
        std::memcpy(&bits, &processorGain_, sizeof(bits));
        unsigned char bytes[16]{};
        std::copy(std::begin(stateMagic), std::end(stateMagic), bytes);
        for (int32 i = 0; i < 8; ++i) bytes[i + 8] = static_cast<unsigned char>(bits >> (8 * i));
        const int32 size = static_cast<int32>(sizeof(bytes));
        for (int32 offset = 0; offset < size;) {
            int32 written = 0;
            if (stream->write(bytes + offset, size - offset, &written) != kResultOk ||
                written <= 0 || written > size - offset) return kResultFalse;
            offset += written;
        }
        return kResultOk;
    }
    int32 PLUGIN_API getParameterCount() override { return 1; }
    tresult PLUGIN_API getParameterInfo(int32 index, ParameterInfo& info) override {
        if (index) return kInvalidArgument;
        info = {};
        info.id = gainId;
        info.defaultNormalizedValue = defaultGain;
        if constexpr (automationFixture) info.flags = ParameterInfo::kCanAutomate;
        info.unitId = kRootUnitId;
        if constexpr (levelChoice) {
            info.stepCount = 2;
            std::copy_n(u"Output level", 13, info.title);
        } else if constexpr (signalSwitch) {
            info.stepCount = 1;
            std::copy_n(u"Signal enabled", 15, info.title);
        } else {
            const std::u16string_view title = metadataFixture && recalledName_ ? u"Recalled gain" : u"Gain";
            std::copy(title.begin(), title.end(), info.title);
            std::copy_n(u"%", 2, info.units);
        }
        return kResultOk;
    }
    tresult PLUGIN_API getParamStringByValue(ParamID id, ParamValue value, String128 text) override {
        if constexpr (!levelChoice) return kNotImplemented;
        if (id != gainId || !valid(value) || !text) return kInvalidArgument;
        const auto label = levelLabels[static_cast<unsigned>(value * 2)];
        std::copy(label.begin(), label.end(), text);
        text[label.size()] = 0;
        return kResultOk;
    }
    tresult PLUGIN_API getParamValueByString(ParamID id, TChar* text, ParamValue& value) override {
        if constexpr (!levelChoice) return kNotImplemented;
        if (id != gainId || !text) return kInvalidArgument;
        for (unsigned index = 0; index < std::size(levelLabels); ++index) {
            if (levelLabels[index] == std::u16string_view(text)) {
                value = index / 2.0;
                return kResultOk;
            }
        }
        return kInvalidArgument;
    }
    ParamValue PLUGIN_API normalizedParamToPlain(ParamID id, ParamValue value) override {
        return id == gainId ? value * plainScale : 0;
    }
    ParamValue PLUGIN_API plainParamToNormalized(ParamID id, ParamValue value) override {
        return id == gainId ? value / plainScale : 0;
    }
    ParamValue PLUGIN_API getParamNormalized(ParamID id) override { return id == gainId ? controllerGain_ : 0; }
    tresult PLUGIN_API setParamNormalized(ParamID id, ParamValue value) override {
        if (id != gainId || !valid(value)) return kInvalidArgument;
        controllerGain_ = value;
        return kResultOk;
    }
    tresult PLUGIN_API setComponentHandler(IComponentHandler* handler) override {
        if constexpr (metadataFixture) {
            if (handler) handler->addRef();
            if (handler_) handler_->release();
            handler_ = handler;
        }
        return kResultOk;
    }
    IPlugView* PLUGIN_API createView(FIDString) override { return nullptr; }

    tresult PLUGIN_API setBusArrangements(SpeakerArrangement* inputs, int32 numInputs,
                                          SpeakerArrangement* outputs, int32 numOutputs) override {
        const auto inputCount = getBusCount(kAudio, kInput);
        const bool accepted = inputs && outputs && numInputs == inputCount && numOutputs == 1 && inputs[0] == outputs[0] &&
            (inputs[0] == SpeakerArr::kMono || (sidechainFixture && inputs[0] == SpeakerArr::kStereo)) &&
            (!sidechainFixture || inputs[1] == SpeakerArr::kMono ||
                (paddedDetector && inputs[0] == SpeakerArr::kStereo && inputs[1] == SpeakerArr::kStereo));
#ifdef OSTF_VST3_SIDECHAIN_HOST_TRACE
        callbackTrace_.observeLayout(inputs, numInputs, outputs, numOutputs, accepted);
#endif
        if (!accepted) return kResultFalse;
        mainChannels_ = inputs[0] == SpeakerArr::kStereo ? 2 : 1;
        if constexpr (sidechainFixture)
            detectorChannels_ = inputs[1] == SpeakerArr::kStereo ? 2 : 1;
        return kResultOk;
    }
    tresult PLUGIN_API getBusArrangement(BusDirection direction, int32 index, SpeakerArrangement& arrangement) override {
        if (index < 0 || index >= getBusCount(kAudio, direction)) return kInvalidArgument;
        const auto channels = index == 0 ? mainChannels_ : detectorChannels_;
        arrangement = channels == 2 ? SpeakerArr::kStereo : SpeakerArr::kMono;
        return kResultOk;
    }
    tresult PLUGIN_API canProcessSampleSize(int32 size) override { return size == kSample32 ? kResultOk : kResultFalse; }
    uint32 PLUGIN_API getLatencySamples() override { return 0; }
    tresult PLUGIN_API setupProcessing(ProcessSetup& setup) override {
        if (setup.symbolicSampleSize != kSample32 || setup.maxSamplesPerBlock < 1) return kInvalidArgument;
        maxSamples_ = setup.maxSamplesPerBlock;
#ifdef OSTF_VST3_SIDECHAIN_HOST_TRACE
        sampleRate_ = setup.sampleRate;
#endif
        return kResultOk;
    }
    tresult PLUGIN_API setProcessing(TBool processing) override {
        processing_ = processing;
        return kResultOk;
    }
    tresult PLUGIN_API process(ProcessData& data) override {
#ifdef OSTF_VST3_SIDECHAIN_HOST_TRACE
        auto* inputResult = callbackTrace_.inputEnabled() ? callbackTrace_.copyInputs(data) : nullptr;
        if (callbackTrace_.enabled()) {
            const auto start = SidechainCallbackTrace::ticks();
            const auto result = processFixture(data);
            if (inputResult) *inputResult = result;
            const auto end = SidechainCallbackTrace::ticks();
            if (result == kResultOk) callbackTrace_.observe(data, start, end);
            return result;
        }
        if (inputResult) return *inputResult = processFixture(data);
#endif
        return processFixture(data);
    }
    uint32 PLUGIN_API getTailSamples() override { return 0; }

private:
    tresult processFixture(ProcessData& data) {
        if (!active_ || !processing_ || data.symbolicSampleSize != kSample32 ||
            data.numSamples < 1 || data.numSamples > maxSamples_ ||
            data.numInputs != getBusCount(kAudio, kInput) || data.numOutputs != 1 ||
            !audioBuffer(data.inputs, mainChannels_) || !audioBuffer(data.outputs, mainChannels_)) return kInvalidArgument;
        if constexpr (sidechainFixture) {
            const auto& detector = data.inputs[1];
            if (sidechainActive_ && !audioBuffer(&detector, detectorChannels_)) return kInvalidArgument;
            if constexpr (paddedDetector) {
                if (sidechainActive_ && detectorChannels_ == 2) {
                    const auto* padding = detector.channelBuffers32[1];
                    const auto* primary = detector.channelBuffers32[0];
                    const auto* end = padding + data.numSamples;
                    if (!std::all_of(padding, end, [](auto sample) { return sample == 0; }) &&
                        (!duplicatedDetector || !std::equal(padding, end, primary))) {
                        return kInvalidArgument;
                    }
                }
            }
        }

        if constexpr (automationFixture) return processAutomation(data);

        // The other fixtures exercise an immediate change at the start of a block.
        auto gain = processorGain_;
        if (auto* changes = data.inputParameterChanges;
            changes && (!sidechainFixture || changes->getParameterCount() != 0)) {
            if (changes->getParameterCount() != 1) return kInvalidArgument;
            auto* queue = changes->getParameterData(0);
            int32 offset = -1;
            if (!queue || queue->getParameterId() != gainId || queue->getPointCount() != 1 ||
                queue->getPoint(0, offset, gain) != kResultOk || offset != 0 || !valid(gain)) return kInvalidArgument;
        }
        processorGain_ = gain;
        const auto signalGain = static_cast<Sample32>(levelChoice ? gain * 2 : gain);
        const Sample32* key = nullptr;
        if constexpr (sidechainFixture) {
            if (sidechainActive_) key = data.inputs[1].channelBuffers32[0];
        }
        uint64 silenceFlags = 0;
        for (int32 channel = 0; channel < mainChannels_; ++channel) {
            const auto* input = data.inputs[0].channelBuffers32[channel];
            auto* output = data.outputs[0].channelBuffers32[channel];
            if (key) {
                for (int32 index = 0; index < data.numSamples; ++index) {
                    output[index] = input[index] * signalGain * (1.0f - std::min(std::abs(key[index]), 1.0f));
                }
                if (std::all_of(output, output + data.numSamples, [](auto sample) { return sample == 0.0f; }))
                    silenceFlags |= uint64{1} << channel;
            } else {
                for (int32 index = 0; index < data.numSamples; ++index) output[index] = input[index] * signalGain;
                const auto channelFlag = uint64{1} << channel;
                if (gain == 0 || (data.inputs[0].silenceFlags & channelFlag)) silenceFlags |= channelFlag;
            }
        }
        data.outputs[0].silenceFlags = silenceFlags;
        return kResultOk;
    }
    tresult processAutomation(ProcessData& data) {
        struct Change { int32 frame; ParamValue gain; };
        std::array<Change, 4> points{};
        int32 count = 0;
        if (auto* changes = data.inputParameterChanges) {
            if (changes->getParameterCount() != 1) return kInvalidArgument;
            auto* queue = changes->getParameterData(0);
            if (!queue || queue->getParameterId() != gainId) return kInvalidArgument;
            count = queue->getPointCount();
            if (count <= 0 || count > static_cast<int32>(points.size())) return kInvalidArgument;
            int32 previous = -1;
            for (int32 index = 0; index < count; ++index) {
                auto& point = points[index];
                if (queue->getPoint(index, point.frame, point.gain) != kResultOk ||
                    point.frame <= previous || point.frame >= data.numSamples || !valid(point.gain))
                    return kInvalidArgument;
                previous = point.frame;
            }
        }
        const auto* input = data.inputs[0].channelBuffers32[0];
        auto* output = data.outputs[0].channelBuffers32[0];
        auto gain = processorGain_;
        bool silent = true;
        int32 next = 0;
        for (int32 frame = 0; frame < data.numSamples; ++frame) {
            if (next < count && points[next].frame == frame) gain = points[next++].gain;
            output[frame] = input[frame] * static_cast<Sample32>(gain);
            silent = silent && output[frame] == 0;
        }
        processorGain_ = gain;
        data.outputs[0].silenceFlags = silent ? 1 : 0;
        return kResultOk;
    }

    static_assert(sizeof(ParamValue) == sizeof(uint64) && std::numeric_limits<ParamValue>::is_iec559);
    static constexpr unsigned char stateMagic[]{
        'V', '3', automationFixture ? 'A' : levelChoice ? 'E' : signalSwitch ? 'B' : metadataFixture ? 'M' : 'G', 'P', 1, 0, 0, 0};
    static tresult readState(IBStream* stream, ParamValue& gain) {
        if (!stream) return kInvalidArgument;
        unsigned char bytes[16]{}, extra{};
        const int32 size = static_cast<int32>(sizeof(bytes));
        for (int32 offset = 0; offset < size;) {
            int32 read = 0;
            if (stream->read(bytes + offset, size - offset, &read) != kResultOk ||
                read <= 0 || read > size - offset) return kResultFalse;
            offset += read;
        }
        int32 trailing = 0;
        if (stream->read(&extra, 1, &trailing) != kResultOk || trailing ||
            !std::equal(std::begin(stateMagic), std::end(stateMagic), bytes)) return kResultFalse;
        uint64 bits = 0;
        for (int32 i = 0; i < 8; ++i) bits |= static_cast<uint64>(bytes[i + 8]) << (8 * i);
        ParamValue next{};
        std::memcpy(&next, &bits, sizeof(bits));
        if (!valid(next)) return kResultFalse;
        gain = next;
        return kResultOk;
    }

    static bool valid(ParamValue value) {
        if (levelChoice) return value == 0 || value == .5 || value == 1;
        return signalSwitch ? value == 0 || value == 1 : std::isfinite(value) && value >= 0 && value <= 1;
    }
    static bool audioBuffer(const AudioBusBuffers* bus, int32 channels) {
        return bus && bus->numChannels == channels && bus->channelBuffers32 &&
            std::all_of(bus->channelBuffers32, bus->channelBuffers32 + channels, [](auto* buffer) { return buffer; });
    }
    static constexpr ParamID gainId = automationFixture ? 20 : levelChoice ? 19 : signalSwitch ? 18 : 17;
    static constexpr ParamValue plainScale = levelChoice ? 2 : signalSwitch ? 1 : 100;
    static constexpr ParamValue defaultGain = levelChoice ? .5 : signalSwitch || automationFixture ? 1 : 0.35;
    uint32 refs_ = 1;
    IComponentHandler* handler_{};
    bool recalledName_{};
    int32 maxSamples_ = 0;
    int32 mainChannels_ = 1;
    int32 detectorChannels_ = 1;
    bool active_ = false;
    bool sidechainActive_ = sidechainFixture;
    bool processing_ = false;
    ParamValue controllerGain_ = defaultGain;
    ParamValue processorGain_ = defaultGain;
#ifdef OSTF_VST3_SIDECHAIN_HOST_TRACE
    double sampleRate_{};
    SidechainCallbackTrace callbackTrace_;
#endif
};
}
