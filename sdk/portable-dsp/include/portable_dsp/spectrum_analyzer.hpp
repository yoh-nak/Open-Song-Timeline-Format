// SPDX-License-Identifier: MIT
#pragma once

#include <algorithm>
#include <array>
#include <cmath>
#include <complex>
#include <cstdint>
#include <limits>

namespace portable_dsp {

// One continuous channel. Construct before processing and reset on seeks.
class SpectrumAnalyzer {
public:
    static constexpr std::size_t size = 1024, hop = 256, bins = size / 2 + 1;
    enum class Status { invalid, collecting, ready };
    struct Frame {
        std::uint64_t start_frame{}, end_frame_exclusive{};
        double bin_hz{}, peak{}, rms{};
        // Unscaled forward DFT, periodic Hann window, nonnegative frequencies.
        std::array<std::complex<double>, bins> spectrum{};
        std::array<double, bins> amplitude{}, power{};
    };

    SpectrumAnalyzer() noexcept {
        constexpr double tau = 6.2831853071795864769;
        for (std::size_t i = 0; i < size; ++i)
            window_[i] = 0.5 - 0.5 * std::cos(tau * i / size);
        for (std::size_t i = 0; i < size / 2; ++i)
            roots_[i] = std::polar(1.0, -tau * i / size);
    }

    // Invalid configuration leaves the current stream untouched.
    [[nodiscard]] bool reset(std::uint32_t sample_rate_hz, std::uint64_t first_frame = 0) noexcept {
        if (!sample_rate_hz || first_frame > max_frame - size) return false;
        rate_ = sample_rate_hz;
        next_ = first_frame;
        write_ = 0;
        remaining_ = size;
        return true;
    }

    // Only ready writes output. Invalid samples consume no time.
    [[nodiscard]] Status push(float sample, Frame& output) noexcept {
        if (!rate_ || !std::isfinite(sample) || next_ == max_frame) return Status::invalid;
        ring_[write_] = sample;
        write_ = (write_ + 1) % size;
        ++next_;
        if (--remaining_) return Status::collecting;
        remaining_ = hop;
        output.start_frame = next_ - size;
        output.end_frame_exclusive = next_;
        output.bin_hz = static_cast<double>(rate_) / size;
        output.peak = 0;
        double energy = 0;
        for (std::size_t i = 0; i < size; ++i) {
            const double x = ring_[(write_ + i) % size];
            output.peak = std::max(output.peak, std::abs(x));
            energy += x * x;
            work_[i] = x * window_[i];
        }
        output.rms = std::sqrt(energy / size);
        transform();
        for (std::size_t k = 0; k < bins; ++k) {
            const double sides = (k == 0 || k == size / 2) ? 1 : 2;
            output.spectrum[k] = work_[k];
            // Hann coherent gain 1/2 and mean square 3/8 have distinct uses.
            output.amplitude[k] = sides * std::abs(work_[k]) / (size * 0.5);
            output.power[k] = sides * std::norm(work_[k]) / (size * size * 0.375);
        }
        return Status::ready;
    }

private:
    void transform() noexcept {
        for (std::size_t i = 1, j = 0; i < size; ++i) {
            std::size_t bit = size / 2;
            while (j & bit) { j ^= bit; bit >>= 1; }
            j ^= bit;
            if (i < j) std::swap(work_[i], work_[j]);
        }
        for (std::size_t length = 2; length <= size; length *= 2) {
            const auto half = length / 2;
            for (std::size_t base = 0; base < size; base += length) {
                for (std::size_t j = 0; j < half; ++j) {
                    const auto a = work_[base + j];
                    const auto b = work_[base + j + half] * roots_[j * (size / length)];
                    work_[base + j] = a + b;
                    work_[base + j + half] = a - b;
                }
            }
        }
    }

    static constexpr auto max_frame = (std::numeric_limits<std::uint64_t>::max)();
    std::uint64_t next_{};
    std::uint32_t rate_{};
    std::size_t write_{}, remaining_{};
    std::array<double, size> ring_{}, window_{};
    std::array<std::complex<double>, size / 2> roots_{};
    std::array<std::complex<double>, size> work_{};
};

}  // namespace portable_dsp
