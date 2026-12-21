// SPDX-License-Identifier: MIT
#include "note_events.hpp"
#include "fixture_factory.hpp"

#include <pluginterfaces/vst/ivstaudioprocessor.h>
#include <pluginterfaces/vst/ivsteditcontroller.h>
#include <charconv>
#ifdef __APPLE__
#include <locale>
#include <sstream>
#endif
#include <cstdlib>
#include <cstring>
#include <new>
#ifdef PORTABLE_DSP_VST3_NOTE_TRACE
#include "note_trace.hpp"
#endif

namespace {
using namespace Steinberg;
using namespace Steinberg::Vst;

#if defined(PORTABLE_DSP_VST3_PULSE_CHANNEL)
constexpr int pulse_channel = PORTABLE_DSP_VST3_PULSE_CHANNEL;
static_assert(pulse_channel == 0 || pulse_channel == 1);
constexpr TUID instrument_id = INLINE_UID(0x8ab41036, 0x76e64792, 0xb2001b4c, 0x2f461f10 + pulse_channel);
constexpr char instrument_name[] =
#if PORTABLE_DSP_VST3_PULSE_CHANNEL == 0
    "OSTF Test Pulse Left";
#else
    "OSTF Test Pulse Right";
#endif
#else
constexpr TUID instrument_id = INLINE_UID(0x5d826712, 0xc3c04f91, 0xb7d74b55, 0x250f326a);
constexpr char instrument_name[] = "Portable DSP Note Instrument";
#endif

using portable_dsp_vst3::same_id;

class Component final : public IComponent, public IAudioProcessor, public IEditController,
                        public INoteExpressionController {
public:
    tresult PLUGIN_API queryInterface(const TUID requested, void** out) override {
        if (!out) return kInvalidArgument;
        *out = nullptr;
        if (same_id(requested, INLINE_UID_OF(FUnknown)) || same_id(requested, INLINE_UID_OF(IPluginBase)) ||
            same_id(requested, INLINE_UID_OF(IComponent))) *out = static_cast<IComponent*>(this);
        else if (same_id(requested, INLINE_UID_OF(IAudioProcessor))) *out = static_cast<IAudioProcessor*>(this);
        else if (same_id(requested, INLINE_UID_OF(IEditController))) *out = static_cast<IEditController*>(this);
#ifndef PORTABLE_DSP_VST3_PULSE_CHANNEL
        else if (same_id(requested, INLINE_UID_OF(INoteExpressionController)))
            *out = static_cast<INoteExpressionController*>(this);
#endif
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
    tresult PLUGIN_API terminate() override {
#ifdef PORTABLE_DSP_VST3_NOTE_TRACE
        trace_.finish();
#endif
        return kResultOk;
    }
    tresult PLUGIN_API getControllerClassId(TUID) override { return kNotImplemented; }
    tresult PLUGIN_API setIoMode(IoMode) override { return kResultOk; }
    int32 PLUGIN_API getBusCount(MediaType type, BusDirection direction) override {
        return (type == kAudio && direction == kOutput) || (type == kEvent && direction == kInput);
    }
    tresult PLUGIN_API getBusInfo(MediaType type, BusDirection direction, int32 index, BusInfo& bus) override {
        if (index != 0 || !getBusCount(type, direction)) return kInvalidArgument;
        bus = {};
        bus.mediaType = type;
        bus.direction = direction;
        bus.channelCount = type == kEvent ? 16 : 2;
        bus.busType = kMain;
        bus.flags = BusInfo::kDefaultActive;
        if (type == kEvent) std::copy_n(u"Notes", 6, bus.name);
        else std::copy_n(u"Stereo", 7, bus.name);
        return kResultOk;
    }
    tresult PLUGIN_API activateBus(MediaType type, BusDirection direction, int32 index, TBool enabled) override {
        if (index != 0 || !getBusCount(type, direction)) return kInvalidArgument;
        if (type == kEvent) notes_enabled_ = enabled != 0;
        else output_enabled_ = enabled != 0;
        return kResultOk;
    }
    tresult PLUGIN_API getRoutingInfo(RoutingInfo&, RoutingInfo&) override { return kNotImplemented; }
    tresult PLUGIN_API setActive(TBool active) override {
        if (active) {
            if (!configured_) return kResultFalse;
#ifndef PORTABLE_DSP_VST3_PULSE_CHANNEL
            try {
                const auto* mode = std::getenv("OSTF_VST3_NOTE_ADDRESS_FALLBACK");
                if (!instrument_.prepare(setup_.sampleRate, static_cast<std::size_t>(setup_.maxSamplesPerBlock),
                                         mode && std::strcmp(mode, "1") == 0))
                    return kResultFalse;
            } catch (...) {
                return kOutOfMemory;
            }
#endif
#ifdef PORTABLE_DSP_VST3_NOTE_TRACE
            trace_.begin(setup_.sampleRate);
#endif
        } else {
#ifdef PORTABLE_DSP_VST3_NOTE_TRACE
            trace_.finish();
#endif
            reset_instrument();
            processing_ = false;
        }
        active_ = active != 0;
        return kResultOk;
    }
    // All instrument state is transient. An empty stream is the complete saved state.
    tresult PLUGIN_API setState(IBStream* stream) override { return stream ? kResultOk : kInvalidArgument; }
    tresult PLUGIN_API getState(IBStream* stream) override { return stream ? kResultOk : kInvalidArgument; }
    tresult PLUGIN_API setComponentState(IBStream* stream) override { return setState(stream); }
    int32 PLUGIN_API getParameterCount() override { return 0; }
    tresult PLUGIN_API getParameterInfo(int32, ParameterInfo&) override { return kInvalidArgument; }
    tresult PLUGIN_API getParamStringByValue(ParamID, ParamValue, String128) override { return kInvalidArgument; }
    tresult PLUGIN_API getParamValueByString(ParamID, TChar*, ParamValue&) override { return kInvalidArgument; }
    ParamValue PLUGIN_API normalizedParamToPlain(ParamID, ParamValue) override { return 0; }
    ParamValue PLUGIN_API plainParamToNormalized(ParamID, ParamValue) override { return 0; }
    ParamValue PLUGIN_API getParamNormalized(ParamID) override { return 0; }
    tresult PLUGIN_API setParamNormalized(ParamID, ParamValue) override { return kInvalidArgument; }
    tresult PLUGIN_API setComponentHandler(IComponentHandler*) override { return kResultOk; }
    IPlugView* PLUGIN_API createView(FIDString) override { return nullptr; }
    tresult PLUGIN_API setBusArrangements(SpeakerArrangement*, int32 num_inputs,
                                        SpeakerArrangement* outputs, int32 num_outputs) override {
        return num_inputs == 0 && num_outputs == 1 && outputs && outputs[0] == SpeakerArr::kStereo
            ? kResultOk : kResultFalse;
    }
    tresult PLUGIN_API getBusArrangement(BusDirection direction, int32 index, SpeakerArrangement& output) override {
        if (direction != kOutput || index != 0) return kInvalidArgument;
        output = SpeakerArr::kStereo;
        return kResultOk;
    }
    tresult PLUGIN_API canProcessSampleSize(int32 size) override {
        return size == kSample32 ? kResultTrue : kResultFalse;
    }
    uint32 PLUGIN_API getLatencySamples() override { return 0; }
    uint32 PLUGIN_API getTailSamples() override {
#ifdef PORTABLE_DSP_VST3_PULSE_CHANNEL
        return kNoTail;
#else
        return configured_ ? static_cast<uint32>(std::ceil(setup_.sampleRate / 100)) : kNoTail;
#endif
    }
    tresult PLUGIN_API setupProcessing(ProcessSetup& setup) override {
        if (active_ || setup.symbolicSampleSize != kSample32 || setup.maxSamplesPerBlock < 1 ||
            setup.maxSamplesPerBlock > 8192 || !std::isfinite(setup.sampleRate) ||
            setup.sampleRate < 1 || setup.sampleRate > 768000) return kInvalidArgument;
        configured_ = true;
        setup_ = setup;
        return kResultOk;
    }
    tresult PLUGIN_API setProcessing(TBool processing) override {
        if (processing && !active_) return kResultFalse;
        if (!processing) reset_instrument();
        processing_ = processing != 0;
        return kResultOk;
    }
    tresult PLUGIN_API process(ProcessData& data) override {
        if (!processing_ || data.symbolicSampleSize != kSample32 || data.numSamples < 0 ||
            data.numSamples > setup_.maxSamplesPerBlock) return kInvalidArgument;
        const auto count = data.inputEvents ? data.inputEvents->getEventCount() : 0;
        if (count < 0 || count > static_cast<int32>(events_.size()) || (count && !notes_enabled_))
            return kInvalidArgument;
        if (data.numSamples == 0) return count == 0 ? kResultOk : kInvalidArgument;
        if (!output_enabled_ || data.numInputs != 0 || data.numOutputs != 1 || !data.outputs ||
            data.outputs[0].numChannels != 2) return kInvalidArgument;
        for (int32 index = 0; index < count; ++index)
            if (data.inputEvents->getEvent(index, events_[index]) != kResultOk) return kInvalidArgument;
        auto& output = data.outputs[0];
#ifdef PORTABLE_DSP_VST3_PULSE_CHANNEL
        auto** channels = output.channelBuffers32;
        if (!channels || !channels[0] || !channels[1] || channels[0] == channels[1]) return kInvalidArgument;
        for (int32 index = 0; index < count; ++index) {
            const auto& event = events_[index];
            if (event.type != Event::kNoteOnEvent) continue;
            if (event.sampleOffset < 0 || event.sampleOffset >= data.numSamples ||
                event.noteOn.pitch < 0 || event.noteOn.pitch > 127 ||
                !std::isfinite(event.noteOn.velocity) || event.noteOn.velocity < 0 || event.noteOn.velocity > 1)
                return kInvalidArgument;
        }
        std::fill_n(channels[0], data.numSamples, 0.0f);
        std::fill_n(channels[1], data.numSamples, 0.0f);
        output.silenceFlags = 3;
        for (int32 index = 0; index < count; ++index) {
            const auto& event = events_[index];
            if (event.type != Event::kNoteOnEvent || event.noteOn.velocity <= 0 || event.noteOn.pitch == 0) continue;
            channels[pulse_channel][event.sampleOffset] = event.noteOn.pitch / 128.0f;
            output.silenceFlags &= ~(uint64{1} << pulse_channel);
        }
#ifdef PORTABLE_DSP_VST3_NOTE_TRACE
        trace_.observe(data, events_.data(), static_cast<std::size_t>(count), {});
#endif
#else
        const auto result = instrument_.process(output.channelBuffers32, static_cast<std::size_t>(data.numSamples),
                                                events_.data(), static_cast<std::size_t>(count));
#ifdef PORTABLE_DSP_VST3_NOTE_TRACE
        trace_.observe(data, events_.data(), static_cast<std::size_t>(count), result);
#endif
        if (!result) return kResultFalse;
        output.silenceFlags = 0;
#endif
        return kResultOk;
    }

    int32 PLUGIN_API getNoteExpressionCount(int32 bus, int16 channel) override {
#ifdef PORTABLE_DSP_VST3_PULSE_CHANNEL
        (void)bus;
        (void)channel;
        return 0;
#else
        return bus == 0 && channel >= 0 && channel < 16 ? 1 : 0;
#endif
    }

    tresult PLUGIN_API getNoteExpressionInfo(int32 bus, int16 channel, int32 index,
                                            NoteExpressionTypeInfo& info) override {
        if (!getNoteExpressionCount(bus, channel) || index != 0) return kInvalidArgument;
        info = {};
        info.typeId = kTuningTypeID;
        constexpr char16_t title[] = u"Tuning", short_title[] = u"Tune", units[] = u"semitones";
        std::copy_n(title, std::size(title), info.title);
        std::copy_n(short_title, std::size(short_title), info.shortTitle);
        std::copy_n(units, std::size(units), info.units);
        info.unitId = -1;
        info.valueDesc.defaultValue = .5;
        info.valueDesc.minimum = 0;
        info.valueDesc.maximum = 1;
        info.flags = NoteExpressionTypeInfo::kIsBipolar;
        return kResultOk;
    }

    tresult PLUGIN_API getNoteExpressionStringByValue(int32 bus, int16 channel, NoteExpressionTypeID type,
                                                     NoteExpressionValue value, String128 string) override {
        if (!getNoteExpressionCount(bus, channel) || type != kTuningTypeID || !string ||
            !(value >= 0 && value <= 1)) return kInvalidArgument;
        char text[32];
        const auto result = std::to_chars(text, text + sizeof(text), portable_dsp_vst3::tuning_semitones(value),
                                          std::chars_format::general, 10);
        if (result.ec != std::errc{}) return kResultFalse;
        std::copy(text, result.ptr, string);
        string[result.ptr - text] = 0;
        return kResultOk;
    }

    tresult PLUGIN_API getNoteExpressionValueByString(int32 bus, int16 channel, NoteExpressionTypeID type,
                                                     const TChar* string, NoteExpressionValue& value) override {
        if (!getNoteExpressionCount(bus, channel) || type != kTuningTypeID || !string) return kInvalidArgument;
        char text[32];
        std::size_t count = 0;
        for (; count < sizeof(text) && string[count]; ++count) {
            if (string[count] > 127) return kInvalidArgument;
            text[count] = static_cast<char>(string[count]);
        }
        if (count == sizeof(text)) return kInvalidArgument;
        double semitones{};
#ifdef __APPLE__
        // Apple libc++ can provide floating to_chars without floating from_chars.
        // This conversion is a controller operation, outside the audio callback.
        if (!count || text[0] == '+') return kInvalidArgument;
        std::istringstream input(std::string(text, count));
        input.imbue(std::locale::classic());
        if (!(input >> std::noskipws >> semitones) || !input.eof() || !(semitones >= -120 && semitones <= 120))
            return kInvalidArgument;
#else
        const auto result = std::from_chars(text, text + count, semitones);
        if (result.ec != std::errc{} || result.ptr != text + count || !(semitones >= -120 && semitones <= 120))
            return kInvalidArgument;
#endif
        value = semitones / 240 + .5;
        return kResultOk;
    }

private:
    void reset_instrument() {
#ifndef PORTABLE_DSP_VST3_PULSE_CHANNEL
        instrument_.reset();
#endif
    }

    uint32 refs_{1};
#ifndef PORTABLE_DSP_VST3_PULSE_CHANNEL
    portable_dsp_vst3::Instrument instrument_;
#endif
    std::array<Event, 128> events_{};
#ifdef PORTABLE_DSP_VST3_NOTE_TRACE
#ifdef PORTABLE_DSP_VST3_PULSE_CHANNEL
    portable_dsp_vst3::NoteTrace trace_{pulse_channel == 0 ? "pulse-left-" : "pulse-right-"};
#else
    portable_dsp_vst3::NoteTrace trace_;
#endif
#endif
    ProcessSetup setup_{};
    bool configured_{};
    bool active_{};
    bool processing_{};
    bool notes_enabled_{true};
    bool output_enabled_{true};
};

} // namespace

#ifdef __APPLE__
extern "C" SMTG_EXPORT_SYMBOL bool bundleEntry(void* bundle) { return bundle != nullptr; }
extern "C" SMTG_EXPORT_SYMBOL bool bundleExit() { return true; }
#else
extern "C" SMTG_EXPORT_SYMBOL bool InitDll() { return true; }
extern "C" SMTG_EXPORT_SYMBOL bool ExitDll() { return true; }
#endif
extern "C" SMTG_EXPORT_SYMBOL Steinberg::IPluginFactory* PLUGIN_API GetPluginFactory() {
    static portable_dsp_vst3::FixtureFactory<Component> factory(instrument_id, instrument_name, PlugType::kInstrumentSynth);
    factory.addRef();
    return &factory;
}
