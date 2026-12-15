// SPDX-License-Identifier: MIT
#pragma once

#include "pluginterfaces/vst/ivstprocesscontext.h"
#ifndef NOMINMAX
#define NOMINMAX
#endif
#include <windows.h>
#include <algorithm>
#include <array>
#include <atomic>
#include <filesystem>
#include <fstream>
#include <vector>

namespace parameter_fixture {

// For this test module only. Preparing and writing the recording are outside process().
class SidechainCallbackTrace {
public:
    void observeLayout(const Steinberg::Vst::SpeakerArrangement* inputs, Steinberg::int32 inputCount,
                       const Steinberg::Vst::SpeakerArrangement* outputs, Steinberg::int32 outputCount,
                       bool accepted) noexcept {
        if (layoutAttempts_ >= 64) return;
        try {
            constexpr auto key = L"OSTF_VST3_SIDECHAIN_LAYOUT_LOG";
            wchar_t path[32768]{};
            const auto chars = GetEnvironmentVariableW(key, path, static_cast<DWORD>(std::size(path)));
            if (chars == 0 || chars >= std::size(path)) return;
            ++layoutAttempts_;
            std::ofstream output(std::filesystem::path(path), std::ios::app);
            const auto widths = [&](const auto* arrangements, Steinberg::int32 count) {
                output << '[';
                for (Steinberg::int32 index = 0; arrangements && index < std::min(count, Steinberg::int32{16}); ++index) {
                    if (index) output << ',';
                    output << Steinberg::Vst::SpeakerArr::getChannelCount(arrangements[index]);
                }
                output << ']';
            };
            output << "{\"processId\":" << GetCurrentProcessId()
                   << ",\"accepted\":" << (accepted ? "true" : "false") << ",\"inputs\":";
            widths(inputs, inputCount);
            output << ",\"outputs\":";
            widths(outputs, outputCount);
            output << "}\n";
        } catch (...) {
            // The verifier diagnoses missing measurements.
        }
    }

    void begin(double rate, bool stereo) noexcept {
        directory_.clear();
        inputDirectory_.clear();
        blocks_ = frames_ = omitted_ = 0;
        inputBlocks_ = inputFrames_ = inputOmitted_ = 0;
        rate_ = rate;
        directory_ = traceDirectory(L"OSTF_VST3_SIDECHAIN_TRACE_DIR");
        inputDirectory_ = traceDirectory(L"OSTF_VST3_SIDECHAIN_INPUT_DIR");
        rightPcm_.clear();
        try {
            if (enabled() && stereo) rightPcm_.resize(pcm_.size());
        } catch (...) {
            directory_.clear();
        }
        try {
            if (inputEnabled()) inputPcm_.resize(65536 * 4);
        } catch (...) {
            inputDirectory_.clear();
        }
    }

    bool enabled() const noexcept { return !directory_.empty(); }
    bool inputEnabled() const noexcept { return !inputDirectory_.empty(); }

    Steinberg::tresult* copyInputs(const Steinberg::Vst::ProcessData& data) noexcept {
        using namespace Steinberg::Vst;
        if (data.symbolicSampleSize != kSample32 || data.numSamples <= 0 || !data.inputs ||
            data.numInputs != 2) return nullptr;
        const auto& main = data.inputs[0];
        const auto& key = data.inputs[1];
        const auto count = static_cast<std::size_t>(data.numSamples);
        if (main.numChannels != 2 || !main.channelBuffers32 || !main.channelBuffers32[0] ||
            !main.channelBuffers32[1] || key.numChannels < 1 || key.numChannels > 2 ||
            !key.channelBuffers32 || !key.channelBuffers32[0] ||
            (key.numChannels == 2 && !key.channelBuffers32[1])) return nullptr;
        const auto* left = main.channelBuffers32[0];
        const auto* right = main.channelBuffers32[1];
        if (!inputBlocks_ && std::none_of(left, left + count, nonzero) &&
            std::none_of(right, right + count, nonzero)) return nullptr;
        if (inputBlocks_ == inputRows_.size() || count > inputPcm_.size() / 4 - inputFrames_) {
            ++inputOmitted_;
            return nullptr;
        }
        const auto* detector = key.channelBuffers32[0];
        const auto* extra = key.numChannels == 2 ? key.channelBuffers32[1] : nullptr;
        auto* destination = inputPcm_.data() + inputFrames_ * 4;
        for (std::size_t index = 0; index < count; ++index) {
            destination[4 * index] = left[index];
            destination[4 * index + 1] = right[index];
            destination[4 * index + 2] = detector[index];
            destination[4 * index + 3] = extra ? extra[index] : 0;
        }
        auto& row = inputRows_[inputBlocks_++];
        row = {inputFrames_, count, key.numChannels, data.processMode, Steinberg::kResultFalse};
        inputFrames_ += count;
        return &row.result;
    }

    static LONGLONG ticks() noexcept {
        LARGE_INTEGER result{};
        QueryPerformanceCounter(&result);
        return result.QuadPart;
    }

    void observe(const Steinberg::Vst::ProcessData& data, LONGLONG start, LONGLONG end) noexcept {
        const auto count = static_cast<std::size_t>(data.numSamples);
        const auto* program = data.inputs[0].channelBuffers32[0];
        if (!blocks_ && !std::any_of(program, program + count, [](float sample) { return sample != 0; })) return;
        if (blocks_ == rows_.size() || count > pcm_.size() - frames_) {
            ++omitted_;
            return;
        }
        const auto* context = data.processContext;
        rows_[blocks_++] = {frames_, count, start, end, GetCurrentThreadId(), data.processMode,
                            context ? context->projectTimeSamples : 0, context != nullptr,
                            context && (context->state & Steinberg::Vst::ProcessContext::kPlaying)};
        std::copy_n(data.outputs[0].channelBuffers32[0], count, pcm_.data() + frames_);
        if (!rightPcm_.empty()) {
            if (data.outputs[0].numChannels == 2)
                std::copy_n(data.outputs[0].channelBuffers32[1], count, rightPcm_.data() + frames_);
            else
                ++omitted_;
        }
        frames_ += count;
    }

    void finish() noexcept {
        finishInputs();
        if (!enabled()) return;
        try {
            if (blocks_) {
                const auto stem = directory_ / ("vst3-sidechain-" + std::to_string(nextId_++));
                auto pcmPath = stem;
                pcmPath += L".f32le";
                std::ofstream pcm(pcmPath, std::ios::binary);
                pcm.write(reinterpret_cast<const char*>(pcm_.data()),
                          static_cast<std::streamsize>(frames_ * sizeof(float)));
                pcm.close();
                if (!rightPcm_.empty()) {
                    auto rightPath = stem;
                    rightPath += L".right.f32le";
                    std::ofstream right(rightPath, std::ios::binary);
                    right.write(reinterpret_cast<const char*>(rightPcm_.data()),
                                static_cast<std::streamsize>(frames_ * sizeof(float)));
                    right.close();
                    if (!right) return;
                }
                LARGE_INTEGER frequency{};
                if (pcm && QueryPerformanceFrequency(&frequency)) {
                    auto jsonPath = stem;
                    jsonPath += L".json";
                    std::ofstream json(jsonPath);
                    json << "{\"format\":\"OSTF-Vst3SidechainCallbackTrace-1\",\"processId\":" << GetCurrentProcessId()
                         << ",\"sampleRateHz\":" << rate_ << ",\"frames\":" << frames_ << ",\"omitted\":" << omitted_
                         << ",\"outputChannels\":" << (rightPcm_.empty() ? 1 : 2)
                         << ",\"qpcFrequency\":" << frequency.QuadPart << ",\"blocks\":[";
                    for (std::size_t index = 0; index < blocks_; ++index) {
                        const auto& row = rows_[index];
                        json << (index ? ",\n" : "\n") << "{\"offset\":" << row.offset << ",\"frames\":" << row.frames
                             << ",\"qpcStart\":" << row.start << ",\"qpcEnd\":" << row.end
                             << ",\"threadId\":" << row.thread << ",\"processMode\":" << row.mode
                             << ",\"playing\":" << (row.playing ? "true" : "false") << ",\"projectFrame\":";
                        if (row.hasContext) json << row.projectFrame;
                        else json << "null";
                        json << "}";
                    }
                    json << "\n]}\n";
                }
            }
        } catch (...) {
            // Failure to record is checked by the external evidence verifier.
        }
        directory_.clear();
    }

private:
    static bool nonzero(float sample) noexcept { return sample != 0; }

    static std::filesystem::path traceDirectory(const wchar_t* key) noexcept {
        try {
            const auto size = GetEnvironmentVariableW(key, nullptr, 0);
            if (size > 1 && size <= 32768) {
                std::wstring path(size, L'\0');
                const auto written = GetEnvironmentVariableW(key, path.data(), size);
                if (written > 0 && written < size) {
                    path.resize(written);
                    return path;
                }
            }
        } catch (...) {
        }
        return {};
    }

    void finishInputs() noexcept {
        if (!inputEnabled()) return;
        try {
            if (inputBlocks_) {
                const auto stem = inputDirectory_ / ("vst3-sidechain-input-" + std::to_string(nextId_++));
                auto pcmPath = stem;
                pcmPath += L".f32le";
                std::ofstream pcm(pcmPath, std::ios::binary);
                pcm.write(reinterpret_cast<const char*>(inputPcm_.data()),
                          static_cast<std::streamsize>(inputFrames_ * 4 * sizeof(float)));
                pcm.close();
                if (pcm) {
                    auto jsonPath = stem;
                    jsonPath += L".json";
                    std::ofstream json(jsonPath);
                    json << "{\"format\":\"OSTF-Vst3SidechainInputs-1\",\"processId\":" << GetCurrentProcessId()
                         << ",\"sampleRateHz\":" << rate_ << ",\"frames\":" << inputFrames_
                         << ",\"omitted\":" << inputOmitted_ << ",\"blocks\":[";
                    for (std::size_t index = 0; index < inputBlocks_; ++index) {
                        const auto& row = inputRows_[index];
                        json << (index ? ",\n" : "\n") << "{\"offset\":" << row.offset << ",\"frames\":" << row.frames
                             << ",\"detectorChannels\":" << row.detectorChannels << ",\"processMode\":" << row.mode
                             << ",\"accepted\":" << (row.result == Steinberg::kResultOk ? "true" : "false") << '}';
                    }
                    json << "\n]}\n";
                }
            }
        } catch (...) {
        }
        inputDirectory_.clear();
    }

    struct InputBlock {
        std::size_t offset, frames;
        Steinberg::int32 detectorChannels, mode;
        Steinberg::tresult result;
    };
    struct Block {
        std::size_t offset, frames;
        LONGLONG start, end;
        DWORD thread;
        Steinberg::int32 mode;
        Steinberg::int64 projectFrame;
        bool hasContext, playing;
    };
    std::filesystem::path directory_;
    std::filesystem::path inputDirectory_;
    std::array<Block, 4096> rows_{};
    std::array<float, 262144> pcm_{};
    std::vector<float> rightPcm_;
    std::array<InputBlock, 4096> inputRows_{};
    std::vector<float> inputPcm_;
    std::size_t blocks_{}, frames_{}, omitted_{}, layoutAttempts_{};
    std::size_t inputBlocks_{}, inputFrames_{}, inputOmitted_{};
    double rate_{};
    static inline std::atomic<unsigned> nextId_{};
};

} // namespace parameter_fixture
