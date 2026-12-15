// SPDX-License-Identifier: MIT
#pragma once

#include <array>
#include <cstddef>
#include <cstdint>
#include <cstdio>
#include <cstring>
#include <limits>

namespace ostf_adoption_example {

// Call record from one audio thread and write after processing has stopped.
// Record raw/effective detector pairs or left/right output pairs at the same project frames.
template<std::size_t Capacity>
class SidechainDetectorTap {
public:
    bool begin(std::uint64_t origin, std::size_t frames) noexcept {
        origin_ = origin;
        frames_ = frames;
        used_ = 0;
        valid_ = frames > 0 && frames <= Capacity &&
                 origin <= std::numeric_limits<std::uint64_t>::max() - frames;
        return valid_;
    }

    bool record(std::uint64_t project_frame, const float* raw, const float* effective, std::size_t frames) noexcept {
        if (!valid_ || project_frame != origin_ + used_ || !raw || !effective || frames == 0 || frames > frames_ - used_) {
            valid_ = false;
            return false;
        }
        for (std::size_t i = 0; i < frames; ++i) {
            samples_[2 * (used_ + i)] = raw[i];
            samples_[2 * (used_ + i) + 1] = effective[i];
        }
        used_ += frames;
        return true;
    }

    bool write(const char* path) const noexcept {
        static_assert(sizeof(float) == 4 && std::numeric_limits<float>::is_iec559, "Float32 is required.");
        if (!valid_ || used_ != frames_ || !path) return false;
        auto* file = std::fopen(path, "wb");
        if (!file) return false;
        bool written = true;
        for (std::size_t i = 0; i < 2 * used_ && written; ++i) {
            std::uint32_t bits{};
            std::memcpy(&bits, &samples_[i], sizeof(bits));
            const std::array<unsigned char, 4> bytes{
                static_cast<unsigned char>(bits), static_cast<unsigned char>(bits >> 8),
                static_cast<unsigned char>(bits >> 16), static_cast<unsigned char>(bits >> 24)};
            written = std::fwrite(bytes.data(), 1, bytes.size(), file) == bytes.size();
        }
        return std::fclose(file) == 0 && written;
    }

private:
    std::uint64_t origin_{};
    std::size_t frames_{};
    std::size_t used_{};
    bool valid_{};
    std::array<float, 2 * Capacity> samples_{};
};

} // namespace ostf_adoption_example
