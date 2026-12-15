// SPDX-License-Identifier: MIT
#include "fixture_factory.hpp"
#include "../common/parameter_word.hpp"
#include "../common/stereo_source_selection.hpp"

#include <pluginterfaces/base/ibstream.h>
#include <pluginterfaces/vst/ivsteditcontroller.h>
#include <pluginterfaces/vst/ivstparameterchanges.h>
#include <algorithm>
#include <array>
#include <cmath>
#include <string>

namespace {
using namespace Steinberg;
using namespace Steinberg::Vst;
using portable_dsp_vst3::same_id;
using portable_dsp_example::StereoSourceSelection;

constexpr TUID selector_id = INLINE_UID(0xe309c049, 0x94154378, 0x915904aa, 0x932de192);
constexpr char selector_name[] = "Portable DSP Source Selector";
constexpr ParamID source_id = 0;
constexpr std::array<unsigned char, 12> state(bool main) noexcept {
    return {'P', 'D', 'S', 'S', 1, 0, 0, 0, 0, 0,
            static_cast<unsigned char>(main ? 0x80 : 0), static_cast<unsigned char>(main ? 0x3f : 0)};
}

class Selector final : public IComponent, public IAudioProcessor, public IEditController {
public:
    tresult PLUGIN_API queryInterface(const TUID requested, void** out) override {
        if (!out) return kInvalidArgument;
        *out = nullptr;
        if (same_id(requested, INLINE_UID_OF(FUnknown)) || same_id(requested, INLINE_UID_OF(IPluginBase)) ||
            same_id(requested, INLINE_UID_OF(IComponent))) *out = static_cast<IComponent*>(this);
        else if (same_id(requested, INLINE_UID_OF(IAudioProcessor))) *out = static_cast<IAudioProcessor*>(this);
        else if (same_id(requested, INLINE_UID_OF(IEditController))) *out = static_cast<IEditController*>(this);
        if (!*out) return kNoInterface;
        addRef();
        return kResultOk;
    }
    uint32 PLUGIN_API addRef() override { return ++references_; }
    uint32 PLUGIN_API release() override {
        const auto remaining = --references_;
        if (!remaining) delete this;
        return remaining;
    }
    tresult PLUGIN_API initialize(FUnknown*) override { return kResultOk; }
    tresult PLUGIN_API terminate() override { return kResultOk; }
    tresult PLUGIN_API getControllerClassId(TUID) override { return kNotImplemented; }
    tresult PLUGIN_API setIoMode(IoMode) override { return kResultOk; }
    int32 PLUGIN_API getBusCount(MediaType type, BusDirection direction) override {
        return type == kAudio ? audio_bus_count(direction) : 0;
    }
    tresult PLUGIN_API getBusInfo(MediaType type, BusDirection direction, int32 index, BusInfo& info) override {
        if (index < 0 || index >= getBusCount(type, direction)) return kInvalidArgument;
        info = {};
        info.mediaType = type;
        info.direction = direction;
        info.channelCount = 2;
        info.busType = index == 1 ? kAux : kMain;
        info.flags = BusInfo::kDefaultActive;
        const auto* name = direction == kOutput ? u"Selected stereo" : index == 0 ? u"Main stereo" : u"Alternate stereo";
        std::copy_n(name, std::char_traits<char16_t>::length(name) + 1, info.name);
        return kResultOk;
    }
    tresult PLUGIN_API activateBus(MediaType type, BusDirection direction, int32 index, TBool enabled) override {
        if (index < 0 || index >= getBusCount(type, direction)) return kInvalidArgument;
        bus_active_[direction == kOutput ? 2 : index] = enabled != 0;
        return kResultOk;
    }
    tresult PLUGIN_API getRoutingInfo(RoutingInfo&, RoutingInfo&) override { return kNotImplemented; }
    tresult PLUGIN_API setActive(TBool active) override {
        if (active && max_frames_ == 0) return kResultFalse;
        active_ = active != 0;
        if (!active_) processing_ = false;
        return kResultOk;
    }
    tresult PLUGIN_API setState(IBStream* stream) override {
        if (!stream) return kInvalidArgument;
        std::array<unsigned char, 12> bytes{};
        int32 count{};
        if (stream->read(bytes.data(), static_cast<int32>(bytes.size()), &count) != kResultOk ||
            count != static_cast<int32>(bytes.size()) || (bytes != state(true) && bytes != state(false)))
            return kInvalidArgument;
        controller_main_ = bytes == state(true);
        selection_.recall(controller_main_ ? 1u : 0u);
        return kResultOk;
    }
    tresult PLUGIN_API getState(IBStream* stream) override {
        if (!stream) return kInvalidArgument;
        auto bytes = state(static_cast<uint32>(selection_.snapshot()) != 0);
        int32 count{};
        return stream->write(bytes.data(), static_cast<int32>(bytes.size()), &count) == kResultOk &&
            count == static_cast<int32>(bytes.size()) ? kResultOk : kResultFalse;
    }
    tresult PLUGIN_API setComponentState(IBStream* stream) override { return setState(stream); }
    int32 PLUGIN_API getParameterCount() override { return 1; }
    tresult PLUGIN_API getParameterInfo(int32 index, ParameterInfo& info) override {
        if (index != 0) return kInvalidArgument;
        info = {};
        constexpr char16_t title[] = u"Main input selected";
        std::copy_n(title, std::size(title), info.title);
        info.id = source_id;
        info.stepCount = 1;
        info.defaultNormalizedValue = 1.0;
        info.flags = ParameterInfo::kCanAutomate;
        return kResultOk;
    }
    tresult PLUGIN_API getParamStringByValue(ParamID id, ParamValue value, String128 output) override {
        if (id != source_id || !output || !StereoSourceSelection::valid(value)) return kInvalidArgument;
        std::copy_n(value == 1.0 ? u"1" : u"0", 2, output);
        return kResultOk;
    }
    tresult PLUGIN_API getParamValueByString(ParamID id, TChar* text, ParamValue& value) override {
        if (id != source_id || !text || (text[0] != u'0' && text[0] != u'1') || text[1]) return kInvalidArgument;
        value = text[0] == u'1' ? 1.0 : 0.0;
        return kResultOk;
    }
    ParamValue PLUGIN_API normalizedParamToPlain(ParamID, ParamValue value) override { return value; }
    ParamValue PLUGIN_API plainParamToNormalized(ParamID, ParamValue value) override { return value; }
    ParamValue PLUGIN_API getParamNormalized(ParamID id) override {
        return id == source_id && controller_main_ ? 1.0 : 0.0;
    }
    tresult PLUGIN_API setParamNormalized(ParamID id, ParamValue value) override {
        if (id != source_id || !StereoSourceSelection::valid(value)) return kInvalidArgument;
        controller_main_ = value == 1.0;
        return kResultOk;
    }
    tresult PLUGIN_API setComponentHandler(IComponentHandler*) override { return kResultOk; }
    IPlugView* PLUGIN_API createView(FIDString) override { return nullptr; }

    tresult PLUGIN_API setBusArrangements(SpeakerArrangement* inputs, int32 num_inputs,
                                        SpeakerArrangement* outputs, int32 num_outputs) override {
        return num_inputs == 2 && num_outputs == 1 && inputs && outputs && inputs[0] == SpeakerArr::kStereo &&
            inputs[1] == SpeakerArr::kStereo && outputs[0] == SpeakerArr::kStereo ? kResultOk : kResultFalse;
    }
    tresult PLUGIN_API getBusArrangement(BusDirection direction, int32 index, SpeakerArrangement& result) override {
        if (index < 0 || index >= audio_bus_count(direction)) return kInvalidArgument;
        result = SpeakerArr::kStereo;
        return kResultOk;
    }
    tresult PLUGIN_API canProcessSampleSize(int32 size) override { return size == kSample32 ? kResultTrue : kResultFalse; }
    uint32 PLUGIN_API getLatencySamples() override { return 0; }
    uint32 PLUGIN_API getTailSamples() override { return kNoTail; }
    tresult PLUGIN_API setupProcessing(ProcessSetup& setup) override {
        if (active_ || setup.symbolicSampleSize != kSample32 || setup.maxSamplesPerBlock < 1 ||
            setup.maxSamplesPerBlock > 65536 || !std::isfinite(setup.sampleRate) || setup.sampleRate <= 0)
            return kInvalidArgument;
        max_frames_ = setup.maxSamplesPerBlock;
        return kResultOk;
    }
    tresult PLUGIN_API setProcessing(TBool processing) override {
        if (processing && !active_) return kResultFalse;
        processing_ = processing != 0;
        return kResultOk;
    }
    tresult PLUGIN_API process(ProcessData& data) override {
        if (!processing_ || data.symbolicSampleSize != kSample32 || data.numSamples < 0 ||
            data.numSamples > max_frames_) return kInvalidArgument;
        const auto before = selection_.snapshot();
        StereoSourceSelection block(static_cast<uint32>(before) != 0);
        if (auto* changes = data.inputParameterChanges) {
            const auto queues = changes->getParameterCount();
            if (queues < 0 || queues > 1) return kInvalidArgument;
            if (queues) {
                auto* queue = changes->getParameterData(0);
                if (!queue || queue->getParameterId() != source_id) return kInvalidArgument;
                const auto count = queue->getPointCount();
                if (count < 0 || count > 65536) return kInvalidArgument;
                for (int32 point = 0; point < count; ++point) {
                    int32 offset{};
                    ParamValue value{};
                    if (queue->getPoint(point, offset, value) != kResultOk || offset < 0 ||
                        !block.add(static_cast<std::size_t>(offset), value, std::max(1, data.numSamples)))
                        return kInvalidArgument;
                }
            }
        }
        if (data.numSamples) {
            if (!data.inputs || !data.outputs || data.numInputs < 1 || data.numInputs > 2 || data.numOutputs != 1 ||
                !bus_active_[2] || data.outputs[0].numChannels != 2) return kInvalidArgument;
            const int selected = block.current ? 0 : 1;
            if (!bus_active_[selected] || selected >= data.numInputs || data.inputs[selected].numChannels != 2)
                return kInvalidArgument;
            auto* const* main = data.inputs[0].channelBuffers32;
            auto* const* alternate = data.numInputs == 2 ? data.inputs[1].channelBuffers32 : nullptr;
            if (!block.copy(main, alternate, data.outputs[0].channelBuffers32, data.numSamples))
                return kInvalidArgument;
            data.outputs[0].silenceFlags = data.inputs[selected].silenceFlags & 3;
        }
        if (block.changed) selection_.apply_automation(before, block.next ? 1u : 0u);
        return kResultOk;
    }
private:
    static int32 audio_bus_count(BusDirection direction) noexcept {
        return direction == kInput ? 2 : direction == kOutput ? 1 : 0;
    }
    uint32 references_{1};
    portable_dsp_example::ParameterWord selection_{1};
    int32 max_frames_{};
    bool controller_main_{true};
    bool active_{}, processing_{};
    bool bus_active_[3]{true, true, true};
};
}  // namespace

extern "C" SMTG_EXPORT_SYMBOL bool InitDll() { return true; }
extern "C" SMTG_EXPORT_SYMBOL bool ExitDll() { return true; }
extern "C" SMTG_EXPORT_SYMBOL Steinberg::IPluginFactory* PLUGIN_API GetPluginFactory() {
    static portable_dsp_vst3::FixtureFactory<Selector> factory(selector_id, selector_name, Steinberg::Vst::PlugType::kFx);
    factory.addRef();
    return &factory;
}
