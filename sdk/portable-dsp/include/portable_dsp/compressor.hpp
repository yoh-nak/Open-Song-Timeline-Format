// SPDX-License-Identifier: MIT
#pragma once

#include <portable_dsp/process_spec.hpp>

#include <cstddef>
#include <vector>

namespace portable_dsp {

struct CompressorSettings {
    double threshold_db{};
    double ratio{1};
    double knee_db{};
    std::size_t attack_frames{};
    std::size_t release_frames{};
    double makeup_db{};
};

// Linked peak compression with its input as the detector.
class Compressor final {
public:
    Compressor() = default;
    Compressor(const Compressor&) = delete;
    Compressor& operator=(const Compressor&) = delete;

    // Reserve block scratch space and reset the envelope. Invalid settings return
    // false. Allocation failure propagates. Both preserve any prepared stream.
    bool prepare(ProcessSpec spec, CompressorSettings settings);
    void reset() noexcept;

    // Calls on one instance must be serialized. Process performs no allocation.
    // Failure preserves the audio buffers and envelope for the whole block.
    // A prepared instance accepts an empty null block.
    bool process(float* interleaved, std::size_t frames) noexcept;
    bool process_planar(float* const* buffers, std::size_t frames, std::size_t channels) noexcept;

    // An output may exactly match its own input. Other input/output overlap
    // and overlapping outputs are invalid. Each buffer contains frames samples.
    bool process_planar(const float* const* inputs, float* const* outputs,
                        std::size_t frames, std::size_t channels) noexcept;

private:
    template <typename Block>
    bool process_block(Block block, std::size_t frames) noexcept;
    double gain_for(double envelope) const noexcept;

    std::vector<float> output_;
    std::size_t channels_{};
    std::size_t max_block_frames_{};
    double envelope_{};
    double threshold_{};
    double slope_{};
    double half_knee_{};
    double knee_width_twice_{};
    double attack_{};
    double release_{};
    double makeup_{};
};

}  // namespace portable_dsp
