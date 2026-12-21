#pragma once

#include "pluginterfaces/vst/ivstaudioprocessor.h"
#include "pluginterfaces/vst/ivsteditcontroller.h"
#include "pluginterfaces/vst/ivstparameterchanges.h"
#include "../../portable-dsp/examples/common/gain_session.hpp"
#ifdef _WIN32
#include "../../portable-dsp/examples/common/windows_process_observation.hpp"
#endif

#include <algorithm>
#include <array>
#include <cmath>
#include <cstring>
#include <filesystem>
#include <fstream>
#include <memory>
#include <optional>
#include <vector>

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

#ifdef _WIN32
struct SidechainProcessObservation {
    portable_dsp_example::HeapObservation heap;
    portable_dsp_example::IoObservation io;
    std::size_t callbacks{};

    tresult process(IAudioProcessor& processor, ProcessData& data) {
        if (!io.begin()) return kInternalError;
        heap.begin();
        const auto status = processor.process(data);
        heap.end();
        ++callbacks;
        return io.end(io.processing) ? status : kInternalError;
    }
};

inline const char* renderSidechain(IComponent& component, std::vector<Sample32>& program,
                                  std::vector<Sample32>& detector, std::vector<Sample32>& samples,
                                  std::vector<Sample32>* rightProgram = nullptr, double sampleRate = 48000,
                                  int32 blockFrames = 127, SidechainProcessObservation* observation = nullptr,
                                  std::ostream* routing = nullptr, bool rejectStereoDetector = false,
                                  std::vector<Sample32>* detectorPadding = nullptr) {
    const auto frames = program.size();
    if (frames == 0 || frames > (observation ? 131072 : 8192) || detector.size() != frames ||
        (rightProgram && rightProgram->size() != frames) ||
        (detectorPadding && (!rightProgram || detectorPadding->size() != frames))) return "invalid sidechain input length";
    const int32 channels = rightProgram ? 2 : 1;
    const int32 detectorWidth = detectorPadding ? 2 : 1;
    const auto processor = query<IAudioProcessor>(component, INLINE_UID_OF(IAudioProcessor));
    SpeakerArrangement outputArrangement = rightProgram ? SpeakerArr::kStereo : SpeakerArr::kMono;
    SpeakerArrangement arrangements[]{outputArrangement, detectorPadding ? SpeakerArr::kStereo : SpeakerArr::kMono};
    ProcessSetup setup{kRealtime, kSample32, blockFrames, sampleRate};
    samples.resize(frames * channels);
    if (!processor) return "missing sidechain audio processor";
    if (rightProgram && rejectStereoDetector) {
        SpeakerArrangement invalid[]{SpeakerArr::kStereo, SpeakerArr::kStereo};
        if (processor->setBusArrangements(invalid, 2, &outputArrangement, 1) == kResultOk)
            return "stereo was accepted on the mono detector";
    }
    if (processor->setBusArrangements(arrangements, 2, &outputArrangement, 1) != kResultOk)
        return "could not negotiate the program and detector inputs";
    BusInfo main{}, aux{}, mainOutput{};
    if (component.getBusCount(kAudio, kInput) != 2 || component.getBusCount(kAudio, kOutput) != 1 ||
        component.getBusInfo(kAudio, kInput, 0, main) != kResultOk ||
        component.getBusInfo(kAudio, kInput, 1, aux) != kResultOk ||
        component.getBusInfo(kAudio, kOutput, 0, mainOutput) != kResultOk ||
        main.busType != kMain || aux.busType != kAux || mainOutput.busType != kMain ||
        main.channelCount != channels || aux.channelCount != detectorWidth || mainOutput.channelCount != channels ||
        component.activateBus(kAudio, kInput, 1, true) != kResultOk ||
        processor->setupProcessing(setup) != kResultOk || component.setActive(true) != kResultOk) {
        return "could not prepare the auxiliary input";
    }
    if (processor->setProcessing(true) != kResultOk) {
        component.setActive(false);
        return "could not start sidechain processing";
    }
    if (routing) {
        *routing << "VST3 active sidechain layout: {\"inputs\":[{\"id\":\"vst3-input.0\",\"role\":\"main\",\"channels\":"
                 << main.channelCount << "},{\"id\":\"vst3-input.1\",\"role\":\"aux\",\"channels\":" << aux.channelCount
                 << "}],\"outputs\":[{\"id\":\"vst3-output.0\",\"role\":\"main\",\"channels\":"
                 << mainOutput.channelCount << "}]}\n";
    }
    Sample32* programChannels[2]{};
    Sample32* detectorChannels[2]{};
    Sample32* outputChannels[2]{};
    AudioBusBuffers inputs[2]{}, output{};
    inputs[0].numChannels = output.numChannels = channels;
    inputs[1].numChannels = detectorWidth;
    inputs[0].channelBuffers32 = programChannels;
    inputs[1].channelBuffers32 = detectorChannels;
    output.channelBuffers32 = outputChannels;
    ProcessData data;
    data.numInputs = 2;
    data.numOutputs = 1;
    data.inputs = inputs;
    data.outputs = &output;
    tresult rendered = kResultOk;
    for (std::size_t offset = 0; offset < frames && rendered == kResultOk;) {
        const auto count = std::min<std::size_t>(blockFrames, frames - offset);
        programChannels[0] = program.data() + offset;
        detectorChannels[0] = detector.data() + offset;
        if (detectorPadding) detectorChannels[1] = detectorPadding->data() + offset;
        outputChannels[0] = samples.data() + offset;
        if (rightProgram) {
            programChannels[1] = rightProgram->data() + offset;
            outputChannels[1] = samples.data() + frames + offset;
        }
        data.numSamples = static_cast<int32>(count);
        rendered = observation ? observation->process(*processor, data) : processor->process(data);
        offset += count;
    }
    const auto stopped = processor->setProcessing(false);
    const auto deactivated = component.setActive(false);
    if (rendered != kResultOk) return "could not render auxiliary input";
    return stopped == kResultOk && deactivated == kResultOk ? nullptr : "could not stop sidechain processing";
}

inline const char* checkSidechainProcess(IComponent& component, IPluginFactory& factory, const TUID cid,
                                         const wchar_t* modulePath, int sampleRate, std::ostream& output,
                                         bool verifyPartitions = false, const wchar_t* capturePath = nullptr,
                                         bool verifyDetectorTransport = false) {
    SidechainProcessObservation observation;
    if (!observation.heap.install([&] {
            void* instance{};
            if (factory.createInstance(cid, INLINE_UID_OF(IComponent), &instance) != kResultOk || !instance)
                return false;
            static_cast<IComponent*>(instance)->release();
            return true;
        }) || !observation.io.calibrate(modulePath)) return "could not calibrate module heap and synchronous read";

    constexpr std::size_t callbacks = 512;
    const int32 blockFrames = sampleRate == 44100 ? 64 : 256;
    const auto frames = callbacks * blockFrames - 3;
    constexpr Sample32 programPattern[]{0.75f, -0.5f, -0.25f, 0.125f};
    constexpr Sample32 detectorPattern[]{0.0f, 0.5f, -0.25f, 1.25f};
    std::vector<Sample32> program(frames), right(frames), detector(frames), samples;
    for (std::size_t frame = 0; frame < frames; ++frame) {
        program[frame] = programPattern[frame % 4];
        right[frame] = -0.5f * program[frame];
        detector[frame] = detectorPattern[frame % 4];
    }
    if (const auto* error = renderSidechain(component, program, detector, samples, &right, sampleRate,
                                             blockFrames, &observation)) return error;
    for (std::size_t frame = 0; frame < frames; ++frame) {
        const auto left = programPattern[frame % 4];
        const auto key = detectorPattern[frame % 4];
        const auto duck = 1.0f - std::min(std::abs(key), 1.0f);
        if (program[frame] != left || right[frame] != -0.5f * left || detector[frame] != key ||
            samples[frame] != left * 0.35f * duck || samples[frame + frames] != (-0.5f * left) * 0.35f * duck)
            return "sidechain PCM or input differs from reference";
    }
    const auto& heap = observation.heap;
    const auto& io = observation.io;
    if (observation.callbacks != callbacks || heap.processing.allocations != 0 || heap.processing.frees != 0 ||
        io.processing != portable_dsp_example::IoObservation::Counters{})
        return "unexpected callback count or resource activity";
    if (verifyDetectorTransport) {
        constexpr int32 transportBlockFrames = 127;
        const auto expectedCallbacks = (frames + transportBlockFrames - 1) / transportBlockFrames;
        std::vector<Sample32> padding(frames), transported;
        for (const bool duplicate : {false, true}) {
            if (duplicate) padding = detector;
            observation.callbacks = 0;
            if (const auto* error = renderSidechain(component, program, detector, transported, &right, sampleRate,
                                                    transportBlockFrames, &observation, nullptr, false, &padding)) return error;
            if (transported.size() != samples.size() ||
                std::memcmp(samples.data(), transported.data(), samples.size() * sizeof(Sample32)) != 0)
                return "detector transport changed PCM bytes";
            for (std::size_t frame = 0; frame < frames; ++frame) {
                const auto left = programPattern[frame % 4];
                const auto key = detectorPattern[frame % 4];
                if (program[frame] != left || right[frame] != -0.5f * left || detector[frame] != key ||
                    padding[frame] != (duplicate ? key : 0.f)) return "detector transport modified an input";
            }
            if (observation.callbacks != expectedCallbacks || heap.processing.allocations != 0 ||
                heap.processing.frees != 0 || io.processing != portable_dsp_example::IoObservation::Counters{})
                return "unexpected detector transport callback count or resource activity";
            output << "VST3 " << (duplicate ? "duplicated" : "silent") << " detector at " << sampleRate << " Hz: "
                   << frames << " frames, blocks of " << transportBlockFrames << ", " << observation.callbacks
                   << " callbacks, byte-identical PCM, zero observed heap or I/O events\n";
        }
        observation.callbacks = callbacks;
    }
    if (verifyPartitions) {
        // Reprepare the same instance at the same rate. An odd block size moves every
        // partition boundary relative to the four-frame input pattern.
        constexpr int32 alternateBlockFrames = 127;
        const auto alternateCallbacks = (frames + alternateBlockFrames - 1) / alternateBlockFrames;
        std::vector<Sample32> alternate;
        observation.callbacks = 0;
        if (const auto* error = renderSidechain(component, program, detector, alternate, &right, sampleRate,
                                                alternateBlockFrames, &observation)) return error;
        if (alternate.size() != samples.size() ||
            std::memcmp(samples.data(), alternate.data(), samples.size() * sizeof(Sample32)) != 0)
            return "sidechain PCM bytes differ after changing only the block partition";
        for (std::size_t frame = 0; frame < frames; ++frame) {
            const auto left = programPattern[frame % 4];
            if (program[frame] != left || right[frame] != -0.5f * left || detector[frame] != detectorPattern[frame % 4])
                return "alternate partition modified sidechain input";
        }
        if (observation.callbacks != alternateCallbacks || heap.processing.allocations != 0 ||
            heap.processing.frees != 0 || io.processing != portable_dsp_example::IoObservation::Counters{})
            return "unexpected alternate callback count or resource activity";
        if (capturePath) {
            const std::filesystem::path directory(capturePath);
            std::error_code error;
            if (!std::filesystem::create_directory(directory, error))
                return "partition capture directory must be new";
            std::ofstream first(directory / "baseline.f32le", std::ios::binary);
            std::ofstream second(directory / "alternate.f32le", std::ios::binary);
            const auto bytes = static_cast<std::streamsize>(samples.size() * sizeof(Sample32));
            first.write(reinterpret_cast<const char*>(samples.data()), bytes);
            second.write(reinterpret_cast<const char*>(alternate.data()), bytes);
            first.close();
            second.close();
            if (!first || !second) return "could not write partition PCM captures";
        }
        output << "VST3 sidechain partition match at " << sampleRate << " Hz: " << frames
               << " frames, blocks " << blockFrames << '/' << alternateBlockFrames << ", callbacks "
               << callbacks << '/' << alternateCallbacks << ", byte-identical PCM, zero observed heap or I/O events\n";
        output << "VST3 sidechain partition observation: {\"sampleRateHz\":" << sampleRate
               << ",\"frames\":" << frames << ",\"baselineBlockFrames\":" << blockFrames
               << ",\"alternateBlockFrames\":" << alternateBlockFrames << ",\"baselineCallbacks\":" << callbacks
               << ",\"alternateCallbacks\":" << alternateCallbacks
               << ",\"crtAllocations\":" << heap.processing.allocations << ",\"crtFrees\":" << heap.processing.frees
               << ",\"controlAllocations\":" << heap.control.allocations << ",\"controlFrees\":" << heap.control.frees
               << ",\"readOperations\":" << io.processing[0] << ",\"writeOperations\":" << io.processing[1]
               << ",\"otherOperations\":" << io.processing[2] << ",\"controlReadOperations\":" << io.control[0] << "}\n";
        return nullptr;
    }
    output << "VST3 sidechain process observation: {\"sampleRateHz\":" << sampleRate
           << ",\"blockFrames\":" << blockFrames << ",\"callbackCount\":" << observation.callbacks
           << ",\"frames\":" << frames
           << ",\"crtAllocations\":" << heap.processing.allocations << ",\"crtFrees\":" << heap.processing.frees
           << ",\"controlAllocations\":" << heap.control.allocations << ",\"controlFrees\":" << heap.control.frees
           << ",\"readOperations\":" << io.processing[0] << ",\"writeOperations\":" << io.processing[1]
           << ",\"otherOperations\":" << io.processing[2] << ",\"controlReadOperations\":" << io.control[0] << "}\n";
    return nullptr;
}

inline const char* checkSidechain(IComponent& component) {
    std::vector<Sample32> program{1.0f, -1.0f, 0.5f, -0.5f}, detector{0.0f, 0.5f, -1.0f, 0.0f}, samples;
    if (const auto error = renderSidechain(component, program, detector, samples)) return error;
    const Sample32 expected[]{0.35f, -0.175f, 0.0f, -0.175f};
    if (!std::equal(std::begin(expected), std::end(expected), samples.begin())) return "unexpected auxiliary input samples";
    std::vector<Sample32> right{-.5f, .5f, -.25f, .25f};
    if (const auto error = renderSidechain(component, program, detector, samples, &right,
                                           48000, 127, nullptr, nullptr, true)) return error;
    const Sample32 stereoExpected[]{0.35f, -0.175f, 0.0f, -0.175f, -.175f, .0875f, 0.0f, .0875f};
    if (!std::equal(std::begin(stereoExpected), std::end(stereoExpected), samples.begin()))
        return "unexpected stereo program with mono detector";
    // Restore the default mono layout before callers inspect the fixture buses.
    return renderSidechain(component, program, detector, samples);
}

inline const char* renderSidechainInput(IComponent& component, const std::string& bytes, std::ostream& output,
                                       bool stereo, double sampleRate) {
    const std::size_t inputs = stereo ? 3 : 2;
    const std::size_t frameBytes = inputs * sizeof(Sample32);
    if (bytes.empty() || bytes.size() % frameBytes != 0 || bytes.size() / frameBytes > 8192)
        return "invalid sidechain frame count";
    std::vector<Sample32> program, right, detector, samples;
    for (std::size_t offset = 0; offset < bytes.size(); offset += frameBytes) {
        Sample32 frame[3]{};
        std::memcpy(frame, bytes.data() + offset, frameBytes);
        if (!std::all_of(frame, frame + inputs, [](Sample32 value) { return std::isfinite(value); }))
            return "non-finite sidechain input";
        program.push_back(frame[0]);
        if (stereo) right.push_back(frame[1]);
        detector.push_back(frame[inputs - 1]);
    }
    const auto expectedProgram = program;
    const auto expectedRight = right;
    const auto expectedDetector = detector;
    if (const auto error = renderSidechain(component, program, detector, samples, stereo ? &right : nullptr, sampleRate,
                                           127, nullptr, &output))
        return error;
    if (program != expectedProgram || right != expectedRight || detector != expectedDetector)
        return "render changed the input buffers";
    if (stereo) {
        std::vector<Sample32> interleaved(samples.size());
        for (std::size_t frame = 0; frame < program.size(); ++frame) {
            interleaved[frame * 2] = samples[frame];
            interleaved[frame * 2 + 1] = samples[program.size() + frame];
        }
        samples.swap(interleaved);
    }
    output << "VST3 sidechain negotiated: " << (stereo ? 2 : 1) << " 1 " << sampleRate << '\n';
    const std::string capture(reinterpret_cast<const char*>(samples.data()), samples.size() * sizeof(Sample32));
    output << "VST3 sidechain PCM: " << gain_session::to_hex(capture) << '\n';
    return nullptr;
}

inline const char* checkPaddedSidechain(IComponent& component, bool allowDuplicate) {
    std::vector<Sample32> left{1.f, -.5f, .25f}, right{-.5f, .25f, .5f}, detector{.5f, 0.f, 1.f};
    std::vector<Sample32> padding(left.size(), 0.f), mono, padded;
    if (const auto* error = renderSidechain(component, left, detector, mono, &right, 44100,
                                            127, nullptr, nullptr, false)) return error;
    if (const auto* error = renderSidechain(component, left, detector, padded, &right, 44100,
                                            127, nullptr, nullptr, false, &padding)) return error;
    if (mono != padded) return "silent detector padding changed the stereo output";
    if (allowDuplicate) {
        padding = detector;
        if (const auto* error = renderSidechain(component, left, detector, padded, &right, 44100,
                                                127, nullptr, nullptr, false, &padding)) return error;
        if (mono != padded) return "duplicating the mono detector changed the stereo output";
    }
    padding[0] = .25f;
    const auto* error = renderSidechain(component, left, detector, padded, &right, 44100,
                                       127, nullptr, nullptr, false, &padding);
    if (!error || std::string_view(error) != "could not render auxiliary input" || padded != mono)
        return "non-silent detector padding was not refused without changing output";
    return nullptr;
}

#endif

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
