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

struct CompressorCurveEvent {
    std::size_t frame_offset{};
    double threshold_db{};
    double ratio{1};
};

// Linked peak compression with a program or external detector.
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

    // Apply one gain per frame to every program channel, using the linked peak
    // from a separate, frame-aligned mono or stereo detector. The two buffers
    // must be disjoint and contain frames times their respective channel counts.
    // The detector is read-only. Calls share the prepared envelope and clock.
    bool process_sidechain(float* interleaved, std::size_t frames, const float* detector,
                           std::size_t detector_channels) noexcept;

    // Process channel-separated program and mono or stereo detector planes.
    // The program uses the same routing rules as process_planar. Detector
    // planes are read-only and may not overlap any program output plane.
    bool process_sidechain_planar(const float* const* inputs, float* const* outputs,
                                  std::size_t frames, std::size_t channels,
                                  const float* const* detector, std::size_t detector_channels) noexcept;

    // Curve events apply before their frame. Offsets must be strictly increasing
    // within the block. A successful block retains its final curve and envelope.
    // Invalid routing, events or samples preserve the previous curve and envelope.
    bool process_sidechain_planar(const float* const* inputs, float* const* outputs,
                                  std::size_t frames, std::size_t channels,
                                  const float* const* detector, std::size_t detector_channels,
                                  const CompressorCurveEvent* events, std::size_t event_count) noexcept;

    // An output may exactly match its own input. Other input/output overlap
    // and overlapping outputs are invalid. Each buffer contains frames samples.
    bool process_planar(const float* const* inputs, float* const* outputs,
                        std::size_t frames, std::size_t channels) noexcept;

private:
    template <typename Block, typename Detector>
    bool process_block(Block block, Detector detector, std::size_t detector_channels, std::size_t frames,
                       const CompressorCurveEvent* events = nullptr, std::size_t event_count = 0) noexcept;
    double gain_for(double envelope, double threshold, double slope) const noexcept;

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
