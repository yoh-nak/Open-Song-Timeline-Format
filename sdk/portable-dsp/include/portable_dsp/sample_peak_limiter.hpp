// SPDX-License-Identifier: MIT
#pragma once

#include <portable_dsp/parameter_descriptor.hpp>
#include <portable_dsp/process_spec.hpp>

#include <cstddef>
#include <vector>

namespace portable_dsp {

struct SamplePeakLimiterSettings {
    double ceiling_db{};
    std::size_t release_frames{};
};

// Sample-peak limiting with one gain shared by all channels.
class SamplePeakLimiter final {
public:
    SamplePeakLimiter() = default;
    SamplePeakLimiter(const SamplePeakLimiter&) = default;
    SamplePeakLimiter(SamplePeakLimiter&& other) noexcept;
    SamplePeakLimiter& operator=(SamplePeakLimiter other) noexcept;

    static constexpr ParameterDescriptor<double> ceiling_parameter() noexcept {
        return {"ceilingDb", ParameterUnit::dbfs, -120, 0, true, true};
    }
    static constexpr ParameterDescriptor<std::size_t> release_parameter() noexcept {
        return {"releaseFrames", ParameterUnit::frames, 0, 16777216, true, true};
    }
    // The available history byte budget may reduce the usable lookahead.
    static constexpr ParameterDescriptor<std::size_t> lookahead_parameter() noexcept {
        return {"lookaheadFrames", ParameterUnit::frames, 1, 16777216, true, true};
    }
    // Largest lookahead that satisfies the stream and history-storage limits.
    // Zero means no positive lookahead is available. This query does not allocate.
    static std::size_t max_lookahead_frames(ProcessSpec spec, std::size_t max_history_bytes) noexcept;

    // Prepare zero lookahead. A rejected configuration retains the stream.
    bool prepare(ProcessSpec spec, SamplePeakLimiterSettings settings) noexcept;
    // Prepare positive lookahead within a history-storage byte budget.
    // Allocation failure propagates and retains the prepared stream.
    bool prepare_lookahead(ProcessSpec spec, SamplePeakLimiterSettings settings,
                           std::size_t lookahead_frames, std::size_t max_history_bytes);
    std::size_t latency_frames() const noexcept { return lookahead_; }
    void reset() noexcept;

    // Each successful frame advances the release. An invalid block leaves both
    // the buffers and gain unchanged. Calls on an instance must be serialized.
    bool process(float* interleaved, std::size_t frames) noexcept;
    bool process_planar(float* const* buffers, std::size_t frames, std::size_t channels) noexcept;
    bool process_planar(const float* const* inputs, float* const* outputs,
                        std::size_t frames, std::size_t channels) noexcept;

    // Read pending frames into interleaved output, then reset before supplying
    // another stream. A rejected call preserves output, written and state.
    bool drain(float* interleaved, std::size_t capacity_frames, std::size_t& written) noexcept;
    // The same pending frames can be read into disjoint channel planes.
    // Every plane has room for capacity_frames, and channels matches prepare.
    bool drain_planar(float* const* outputs, std::size_t capacity_frames, std::size_t channels,
                      std::size_t& written) noexcept;

private:
    struct Peak {
        double amplitude;
        std::size_t position;
    };

    void configure(ProcessSpec spec, SamplePeakLimiterSettings settings) noexcept;
    void swap(SamplePeakLimiter& other) noexcept;
    template <typename Block>
    bool process_block(Block block, std::size_t frames) noexcept;
    template <typename Block>
    void drain_block(Block block, std::size_t capacity_frames, std::size_t& written) noexcept;
    template <typename Block>
    void write_block(Block block, std::size_t frames) noexcept;
    double window_peak(double peak) noexcept;

    std::size_t channels_{};
    std::size_t max_block_frames_{};
    double ceiling_{1};
    float output_ceiling_{1};
    double release_{};
    double gain_{1};
    std::size_t lookahead_{};
    std::vector<float> delay_;
    std::vector<Peak> peaks_;
    std::size_t delay_cursor_{};
    std::size_t peak_head_{};
    std::size_t peak_count_{};
    std::size_t position_{};
    std::size_t tail_remaining_{};
    bool draining_{};
};

}  // namespace portable_dsp
