// SPDX-License-Identifier: MIT
#pragma once

#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <optional>
#include <vector>

namespace portable_dsp {

// 48 kHz mono/stereo preview. ITU-R BS.1770-5, Annexes 1 and 2.
// Prepare outside playback. read() scans the whole programme on the calling thread.
class LoudnessMeter {
public:
    struct Reading {
        std::uint32_t frames{}, loudness_end_frame{}, blocks{}, gated_blocks{};
        std::optional<double> momentary_lufs, short_term_lufs, integrated_lufs;
        double sample_peak{}, true_peak{};
        std::optional<double> true_peak_dbtp;
    };

    // Preallocate one power value per 100 ms. Allocation failure propagates.
    [[nodiscard]] bool reset(std::uint32_t rate_hz, unsigned channels, std::uint32_t max_frames) {
        if (rate_hz != 48000 || (channels != 1 && channels != 2) || !max_frames) return false;
        powers_.assign(max_frames / step, 0.0);
        channels_ = channels;
        limit_ = max_frames;
        frames_ = 0;
        states_ = {};
        sample_peak_ = energy_ = 0;
        return true;
    }

    // Interleaved normalized float PCM, including headroom above unity.
    [[nodiscard]] bool push(const float* pcm, std::size_t frames) noexcept {
        if (!channels_ || !pcm || !frames || frames > limit_ - frames_ || frames > SIZE_MAX / channels_ ||
            powers_.size() != limit_ / step) return false;
        for (std::size_t i = 0; i < frames * channels_; ++i)
            if (!std::isfinite(pcm[i])) return false;
        for (std::size_t i = 0; i < frames; ++i) {
            for (unsigned ch = 0; ch < channels_; ++ch) {
                const double x = *pcm++;
                sample_peak_ = std::max(sample_peak_, std::abs(x));
                auto& state = states_[ch];
                state.interpolate(x);
                const double weighted = state.weight(x);
                energy_ += weighted * weighted;
            }
            if (++frames_ % step == 0) {
                powers_[frames_ / step - 1] = energy_ / step;
                energy_ = 0;
            }
        }
        return true;
    }

    // The selected programme ends here. Flush only a copy of each FIR, never the K filters.
    [[nodiscard]] std::optional<Reading> read() const noexcept {
        if (!frames_ || powers_.size() != limit_ / step) return std::nullopt;
        Reading result{};
        result.frames = frames_;
        result.sample_peak = sample_peak_;
        for (unsigned ch = 0; ch < channels_; ++ch) {
            auto tail = states_[ch];
            for (int i = 0; i < 11; ++i) tail.interpolate(0);
            result.true_peak = std::max(result.true_peak, tail.peak);
        }
        if (result.true_peak > 0) result.true_peak_dbtp = 20 * std::log10(result.true_peak);
        const auto count = frames_ / step;
        result.loudness_end_frame = count * step;
        if (count < 4) return result;
        result.blocks = count - 3;
        result.momentary_lufs = loudness(mean(count - 4, 4));
        if (count >= 30) result.short_term_lufs = loudness(mean(count - 30, 30));

        // 400 ms blocks at 75% overlap. The relative gate is 10 LU below
        // the loudness of blocks strictly above the absolute -70 LUFS gate.
        const double absolute = std::pow(10.0, (-70.0 + 0.691) / 10);
        double sum = 0;
        std::uint32_t passed = 0;
        for (std::uint32_t i = 0; i < result.blocks; ++i) {
            const double power = mean(i, 4);
            if (power > absolute) { sum += power; ++passed; }
        }
        if (!passed) return result;
        const double gate = std::max(absolute, sum / passed / 10);
        sum = 0;
        for (std::uint32_t i = 0; i < result.blocks; ++i) {
            const double power = mean(i, 4);
            if (power > gate) { sum += power; ++result.gated_blocks; }
        }
        if (result.gated_blocks) result.integrated_lufs = loudness(sum / result.gated_blocks);
        return result;
    }

private:
    static constexpr std::uint32_t step = 4800;
    struct Filter {
        double z1{}, z2{};
        double apply(double x, double b0, double b1, double b2, double a1, double a2) noexcept {
            const double y = b0*x + z1;
            z1 = b1*x - a1*y + z2;
            z2 = b2*x - a2*y;
            return y;
        }
    };
    struct Channel {
        Filter shelf{}, high_pass{};
        std::array<double, 12> history{};
        double peak{};

        double weight(double x) noexcept {
            const double y = shelf.apply(x, 1.53512485958697, -2.69169618940638, 1.19839281085285,
                                         -1.69065929318241, 0.73248077421585);
            return high_pass.apply(y, 1, -2, 1, -1.99004745483398, 0.99007225036621);
        }

        void interpolate(double x) noexcept {
            // First half of the symmetric four-phase Annex 2 FIR, exact units of 1/8192.
            static constexpr int taps[6][4] = {
                {14, -239, -155, -68}, {90, 240, 271, 122},
                {-161, -424, -477, -218}, {272, 730, 832, 390},
                {-487, -1364, -1641, -838}, {1125, 3810, 6388, 7964}
            };
            for (std::size_t i = 11; i > 0; --i) history[i] = history[i-1];
            history[0] = x;
            for (int phase = 0; phase < 4; ++phase) {
                double value = 0;
                for (int i = 0; i < 6; ++i)
                    value += history[i]*taps[i][phase] + history[11-i]*taps[i][3-phase];
                peak = std::max(peak, std::abs(value) / 8192);
            }
        }
    };

    double mean(std::uint32_t first, std::uint32_t length) const noexcept {
        double sum = 0;
        for (std::uint32_t i = 0; i < length; ++i) sum += powers_[first+i];
        return sum / length;
    }
    static std::optional<double> loudness(double power) noexcept {
        if (power <= 0) return std::nullopt;
        return -0.691 + 10 * std::log10(power);
    }

    unsigned channels_{};
    std::uint32_t limit_{}, frames_{};
    std::vector<double> powers_;
    std::array<Channel, 2> states_{};
    double energy_{}, sample_peak_{};
};

}  // namespace portable_dsp
