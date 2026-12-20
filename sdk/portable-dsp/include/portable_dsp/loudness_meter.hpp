// SPDX-License-Identifier: MIT
#pragma once

#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <optional>
#include <vector>

namespace portable_dsp {

// 44.1 and 48 kHz mono/stereo preview. ITU-R BS.1770-5, Annexes 1 and 2.
// Prepare outside playback. read() scans the whole programme on the calling thread.
class LoudnessMeter {
public:
    // Public comparison contract. Bit masks describe available metrics, not
    // whether the current prefix contains enough signal to measure them.
    static constexpr const char* contract = "portable-dsp.loudness/1";
    enum Metric : unsigned {
        momentary = 1, short_term = 2, maxima = 4, sample_peak = 8,
        true_peak = 16, integrated = 32, loudness_range = 64
    };
    struct Capabilities { unsigned playback, offline; };
    [[nodiscard]] static constexpr Capabilities capabilities(std::uint32_t hz, unsigned channels) noexcept {
        constexpr unsigned live = momentary | short_term | maxima | sample_peak | true_peak;
        return (hz == 44100 || hz == 48000) && (channels == 1 || channels == 2)
            ? Capabilities{live, live | integrated | loudness_range} : Capabilities{};
    }

    // All offsets here are absolute, exclusive ends on the input frame clock.
    // Grid ends describe elapsed complete hops, even before the first full window.
    struct Progress {
        std::uint32_t rate_hz;
        unsigned channels;
        std::uint64_t start_frame, limit_end, processed_end, loudness_end, maxima_end;
    };
    [[nodiscard]] std::optional<Progress> progress() const noexcept {
        if (!channels_ || powers_.size() != limit_ / step) return std::nullopt;
        return Progress{step*10, channels_, start_, start_+limit_, start_+frames_,
                        start_+frames_/step*step, start_+frames_/tick*tick};
    }

    struct Reading {
        std::uint32_t frames{}, loudness_end_frame{}, blocks{}, gated_blocks{};
        std::optional<double> momentary_lufs, short_term_lufs, integrated_lufs;
        double sample_peak{}, true_peak{};
        std::optional<double> true_peak_dbtp;
        // Complete windows on a 10 ms grid. Frame offsets are relative to reset().
        std::optional<double> max_momentary_lufs, max_short_term_lufs;
        std::optional<std::uint32_t> max_momentary_start_frame, max_short_term_start_frame;
    };

    struct Range {
        std::uint32_t windows{}, gated_windows{};
        std::optional<double> low_lufs, high_lufs, range_lu;
    };

    // EBU Tech 3342 (2023), sections 3 and 5. Offline only: allocates and sorts a
    // snapshot. Never modify history or use the integrated loudness gate.
    [[nodiscard]] Range read_range() const {
        Range result{};
        const auto count = frames_ / step;
        if (count < 30 || powers_.size() != limit_ / step) return result;
        result.windows = count - 29;
        std::vector<double> levels;
        levels.reserve(result.windows);
        const double absolute = std::pow(10.0, (-70.0 + 0.691) / 10);
        double sum = 0;
        for (std::uint32_t i = 0; i < result.windows; ++i) {
            const double power = mean(i, 30);
            if (power >= absolute) {
                levels.push_back(power);
                sum += power;
            }
        }
        if (levels.empty()) return result;
        const double relative = sum / levels.size() / 100; // -20 LU in power
        std::sort(levels.begin(), levels.end());
        const auto first = std::lower_bound(levels.begin(), levels.end(), relative);
        result.gated_windows = static_cast<std::uint32_t>(levels.end() - first);
        if (!result.gated_windows) return result;
        // Round the zero-based percentile index to nearest, ties upwards.
        const auto last = result.gated_windows - 1;
        result.low_lufs = loudness(first[(last * 10 + 50) / 100]);
        result.high_lufs = loudness(first[(last * 95 + 50) / 100]);
        result.range_lu = *result.high_lufs - *result.low_lufs;
        return result;
    }

    // Preallocate one power value per 100 ms. Allocation failure propagates.
    [[nodiscard]] bool reset(std::uint32_t rate_hz, unsigned channels, std::uint32_t max_frames) {
        return reset_selection(rate_hz, channels, 0, max_frames);
    }

    [[nodiscard]] bool reset_selection(std::uint32_t rate_hz, unsigned channels,
                                       std::uint64_t start_frame, std::uint32_t max_frames) {
        if (!capabilities(rate_hz, channels).offline || !max_frames ||
            start_frame > UINT64_MAX - max_frames) return false;
        powers_.assign(max_frames / (rate_hz / 10), 0.0);
        start_ = start_frame;
        step = rate_hz / 10;
        tick = step / 10;
        coefficients_ = rate_hz == 44100 ? k44100 : k48000;
        channels_ = channels;
        limit_ = max_frames;
        frames_ = 0;
        states_ = {};
        ticks_ = {};
        tick_energy_ = max_m_ = max_s_ = 0;
        max_m_start_ = max_s_start_ = 0;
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
                const double weighted = state.weight(x, coefficients_);
                energy_ += weighted * weighted;
                tick_energy_ += weighted * weighted;
            }
            ++frames_;
            if (frames_ % tick == 0) update_maxima();
            if (frames_ % step == 0) {
                powers_[frames_ / step - 1] = energy_ / step;
                energy_ = 0;
            }
        }
        return true;
    }

    // The selected programme ends here. Flush only a copy of each FIR, never the K filters.
    // Bounded prefix snapshot. No history scan, allocation or integrated gate.
    // Peaks include the hypothetical end of this prefix, never committed padding.
    [[nodiscard]] std::optional<Reading> read_live() const noexcept {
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
        result.max_momentary_lufs = loudness(max_m_);
        result.max_short_term_lufs = loudness(max_s_);
        if (result.max_momentary_lufs) result.max_momentary_start_frame = max_m_start_;
        if (result.max_short_term_lufs) result.max_short_term_start_frame = max_s_start_;
        const auto count = frames_ / step;
        result.loudness_end_frame = count * step;
        if (count < 4) return result;
        result.blocks = count - 3;
        result.momentary_lufs = loudness(mean(count - 4, 4));
        if (count >= 30) result.short_term_lufs = loudness(mean(count - 30, 30));

        return result;
    }

    [[nodiscard]] std::optional<Reading> read() const noexcept {
        const auto live = read_live();
        if (!live || !live->blocks) return live;
        auto result = *live;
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
    std::uint32_t step = 4800, tick = 480;
    struct Weighting {
        double b0, b1, b2, a1, a2, hp1, hp2;
    };
    static constexpr Weighting k48000{
        1.53512485958697, -2.69169618940638, 1.19839281085285,
        -1.69065929318241, 0.73248077421585, -1.99004745483398, 0.99007225036621
    };
    // Prewarped K shelf (1681.97445 Hz) and RLB high-pass (38.13547 Hz).
    // As in the 48 kHz reference, the high-pass numerator is [1, -2, 1].
    static constexpr Weighting k44100{
        1.5308412300503478, -2.6509799951547297, 1.169079079921587,
        -1.6636551132560204, 0.7125954280732254, -1.989169673629796, 0.9891990357870393
    };
    Weighting coefficients_ = k48000;
    std::array<double, 300> ticks_{};
    double tick_energy_{}, max_m_{}, max_s_{};
    std::uint32_t max_m_start_{}, max_s_start_{};

    void update_maxima() noexcept {
        const auto count = frames_ / tick;
        ticks_[(count - 1) % ticks_.size()] = tick_energy_;
        tick_energy_ = 0;
        if (count < 40) return;
        // Re-sum bounded history so subtracting loud ticks cannot erase quiet passages.
        double sum = 0;
        for (unsigned i = 0; i < 40; ++i) sum += ticks_[(count-1-i) % ticks_.size()];
        const double m = sum / (40 * tick);
        if (m > max_m_) {
            max_m_ = m;
            max_m_start_ = frames_ - 40 * tick;
        }
        if (count < ticks_.size()) return;
        for (unsigned i = 40; i < ticks_.size(); ++i) sum += ticks_[(count-1-i) % ticks_.size()];
        const double s = sum / (300 * tick);
        if (s > max_s_) {
            max_s_ = s;
            max_s_start_ = frames_ - 300 * tick;
        }
    }

    struct Filter {
        double z1{}, z2{};
        double apply(double x, double b0, double b1, double b2, double a1, double a2) noexcept {
            // On digital silence the recursive tail can stick at subnormal
            // doubles. Both states must be far below even the squared-energy
            // floor. Never change the host floating-point mode or gate input.
            if (x == 0 && std::abs(z1) < 1e-200 && std::abs(z2) < 1e-200) {
                z1 = z2 = 0;
                return 0;
            }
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

        double weight(double x, const Weighting& k) noexcept {
            const double y = shelf.apply(x, k.b0, k.b1, k.b2, k.a1, k.a2);
            return high_pass.apply(y, 1, -2, 1, k.hp1, k.hp2);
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

    std::uint64_t start_{};
    unsigned channels_{};
    std::uint32_t limit_{}, frames_{};
    std::vector<double> powers_;
    std::array<Channel, 2> states_{};
    double energy_{}, sample_peak_{};
};

}  // namespace portable_dsp
