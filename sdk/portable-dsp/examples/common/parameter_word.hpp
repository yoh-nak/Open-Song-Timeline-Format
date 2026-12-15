// SPDX-License-Identifier: MIT
#pragma once

#include <atomic>
#include <cstdint>

namespace portable_dsp_example {

class ParameterWord {
public:
    explicit ParameterWord(uint32_t value) noexcept : bits_(value) {}

    uint64_t snapshot() const noexcept { return bits_.load(std::memory_order_relaxed); }

    void apply_automation(uint64_t before, uint32_t value) noexcept {
        constexpr auto generation_mask = uint64_t{0xffffffff} << 32;
        const auto after = (before & generation_mask) | value;
        bits_.compare_exchange_strong(before, after, std::memory_order_relaxed);
    }

    void recall(uint32_t value) noexcept {
        auto before = snapshot();
        // A concurrent audio block must not store an old automation value after recall.
        while (!bits_.compare_exchange_weak(before, (((before >> 32) + 1) << 32) | value,
                                             std::memory_order_relaxed)) {}
    }

private:
    static_assert(std::atomic<uint64_t>::is_always_lock_free, "Expected lock-free parameter storage");
    std::atomic<uint64_t> bits_;
};

}  // namespace portable_dsp_example
