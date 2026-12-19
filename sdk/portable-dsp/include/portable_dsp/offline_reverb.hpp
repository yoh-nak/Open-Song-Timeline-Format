// SPDX-License-Identifier: MIT
#pragma once
#include <cstddef>
#include <cstdint>
#include <string>
#include <string_view>
#include <vector>

namespace portable_dsp {

// Offline only. Input views describe complete synchronized files, not callbacks.
struct ReverbInput {
    const float* samples{};
    std::size_t frames{};
    unsigned channels{};
    unsigned rate_hz{};
};

enum class ReverbDirection { forward, reverse };
enum class ReverbSpace { hall, room, plate };
struct ReverbPlan {
    std::uint64_t first_frame{}, frame_count{}; // zero-based, end exclusive
    ReverbDirection direction{ReverbDirection::forward};
    bool keep_length{}, duck_wet{};
    unsigned decay_cs{150}, pre_ms{25}, mix_permille{650};
    ReverbSpace space{ReverbSpace::hall};
};

struct ReverbOutput {
    std::vector<float> stereo; // interleaved, 48 kHz, unclipped
    std::size_t dry_offset_frames{}, tail_frames{}, latency_frames{};
};

// No stream state is retained. Failure leaves the destination unchanged.
// With duck_wet supply a separate, synchronized mono or stereo key.
// Allocation failures propagate. Output may exceed unity.
[[nodiscard]] bool render_offline_reverb(const ReverbPlan&, ReverbInput source,
                                         ReverbOutput&, ReverbInput key = {});

// Canonical ASCII v1. Save the render plan, not PCM or a live delay line.
[[nodiscard]] bool save_reverb_plan(const ReverbPlan&, std::string&);
[[nodiscard]] bool restore_reverb_plan(std::string_view, ReverbPlan&);

} // namespace portable_dsp
