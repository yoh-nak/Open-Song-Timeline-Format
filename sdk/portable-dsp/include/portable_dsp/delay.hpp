// SPDX-License-Identifier: MIT
#pragma once

#include <cstddef>
#include <vector>

namespace portable_dsp {

struct ProcessSpec {
    double sample_rate_hz;
    std::size_t max_block_frames;
    std::size_t channels;
};

// A fixed causal delay for interleaved Float32 samples. One instance owns one
// stream. Serialize all calls to an instance on the host side.
class Delay final {
public:
    Delay() = default;
    Delay(const Delay&) = delete;
    Delay& operator=(const Delay&) = delete;

    // Allocates zero-filled history. Invalid sizes or sample rate return false.
    // Allocation failure propagates; both failures preserve the previous stream.
    // Call outside the processing callback. Delay is measured in whole frames.
    bool prepare(ProcessSpec spec, std::size_t delay_frames);

    // Clears history without changing the configuration. Call off the callback.
    void reset() noexcept;

    // Replaces input samples in place with delayed samples. The caller supplies
    // frames * channels samples. Invalid calls return false without writing or
    // advancing history. A prepared stream accepts an empty null block.
    bool process(float* interleaved, std::size_t frames) noexcept;

private:
    std::vector<float> history_;
    std::size_t max_block_frames_{};
    std::size_t channels_{};
    std::size_t cursor_{};
};

}  // namespace portable_dsp
