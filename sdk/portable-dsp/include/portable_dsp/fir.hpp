// SPDX-License-Identifier: MIT
#pragma once

#include <portable_dsp/process_spec.hpp>

#include <cstddef>
#include <vector>

namespace portable_dsp {

class Fir final {
public:
    Fir() = default;
    Fir(const Fir&) = delete;
    Fir& operator=(const Fir&) = delete;

    // Copy one nonempty finite kernel in ascending lag order, shared by all
    // channels. A failed configuration leaves the prepared stream intact.
    // The caller supplies tap_count readable doubles. Prepare off the callback.
    bool prepare(ProcessSpec spec, const double* coefficients, std::size_t tap_count);

    // Clear the independent channel histories while retaining the kernel.
    void reset() noexcept;

    // Process Float32 in place, without allocation after preparation. Invalid
    // blocks and numerical failures leave both audio and stream state intact.
    // Serialize processing and reset calls. An empty block may use null buffers.
    bool process(float* interleaved, std::size_t frames) noexcept;
    bool process_planar(float* const* buffers, std::size_t frames, std::size_t channels) noexcept;

    // Inputs and outputs may be separate or exactly aliased per channel.
    // Other input/output overlap and overlapping outputs are invalid.
    bool process_planar(const float* const* inputs, float* const* outputs,
                        std::size_t frames, std::size_t channels) noexcept;

private:
    template <typename Block>
    bool process_block(Block block, std::size_t frames) noexcept;

    std::vector<double> coefficients_;
    std::vector<double> history_;
    std::vector<double> next_history_;
    std::vector<float> output_;
    std::size_t channels_{};
    std::size_t max_block_frames_{};
    std::size_t cursor_{};
};

}  // namespace portable_dsp
