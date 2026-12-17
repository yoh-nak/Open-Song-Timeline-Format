// SPDX-License-Identifier: MIT
#pragma once

#include <portable_dsp/stereo_analyzer.hpp>

namespace portable_dsp {

// One independent meter per band and source. Prepare before processing.
class BandMeter {
public:
    enum class Source { mono, mid, side, stereo };
    struct Reading {
        std::uint64_t start_frame{}, end_frame_exclusive{}, peak_start_frame{};
        double rms{}, smoothed_rms{}, held_rms{};
    };

    // Half-open bin range. Time constants apply to power. Zero bypasses smoothing.
    [[nodiscard]] bool reset(std::uint32_t rate_hz, Source source, std::size_t first_bin,
                             std::size_t end_bin, double attack_ms = 10, double release_ms = 150,
                             std::uint32_t hold_ms = 500) noexcept {
        if (!rate_hz || first_bin >= end_bin || end_bin > SpectrumAnalyzer::bins ||
            !(attack_ms >= 0 && attack_ms <= 60000 && release_ms >= 0 && release_ms <= 60000) ||
            hold_ms > 60000) return false;
        switch (source) {
            case Source::mono: case Source::mid: case Source::side: case Source::stereo: break;
            default: return false;
        }
        source_ = source;
        first_ = first_bin;
        end_ = end_bin;
        bin_hz_ = static_cast<double>(rate_hz) / SpectrumAnalyzer::size;
        const double step_ms = 1000.0 * SpectrumAnalyzer::hop / rate_hz;
        attack_ = attack_ms == 0 ? 1 : -std::expm1(-step_ms / attack_ms);
        release_ = release_ms == 0 ? 1 : -std::expm1(-step_ms / release_ms);
        hold_frames_ = (std::uint64_t{rate_hz} * hold_ms + 999) / 1000;
        initialized_ = false;
        return true;
    }

    [[nodiscard]] bool push(const SpectrumAnalyzer::Frame& frame, Reading& out) noexcept {
        if (source_ != Source::mono || !accepts(frame)) return false;
        double power = 0;
        for (auto k = first_; k < end_; ++k) {
            if (!valid_power(frame.power[k])) return false;
            power += frame.power[k];
        }
        update(frame.start_frame, power, out);
        return true;
    }

    [[nodiscard]] bool push(const StereoAnalyzer::Frame& frame, Reading& out) noexcept {
        if (source_ == Source::mono || !accepts(frame)) return false;
        double power = 0;
        for (auto k = first_; k < end_; ++k) {
            const auto& bin = frame.spectrum[k];
            if (source_ != Source::side) {
                if (!valid_power(bin.mid_power)) return false;
                power += bin.mid_power;
            }
            if (source_ != Source::mid) {
                if (!valid_power(bin.side_power)) return false;
                power += bin.side_power;
            }
        }
        update(frame.start_frame, power, out);
        return true;
    }

private:
    static bool valid_power(double p) noexcept {
        constexpr double peak = (std::numeric_limits<float>::max)();
        return p >= 0 && p <= 2 * peak * peak;
    }

    template<class Frame>
    bool accepts(const Frame& frame) const noexcept {
        return bin_hz_ > 0 && frame.bin_hz == bin_hz_ &&
               frame.end_frame_exclusive >= frame.start_frame &&
               frame.end_frame_exclusive - frame.start_frame == SpectrumAnalyzer::size &&
               (!initialized_ || frame.start_frame == last_ + SpectrumAnalyzer::hop);
    }

    void update(std::uint64_t start, double power, Reading& out) noexcept {
        if (!initialized_) smooth_ = power;
        else {
            const double weight = power > smooth_ ? attack_ : release_;
            smooth_ = weight == 1 ? power : smooth_ + weight * (power - smooth_);
        }
        // Hold the unsmoothed band level. Equal peaks refresh the timer.
        if (!initialized_ || power >= peak_ || start - peak_start_ >= hold_frames_) {
            peak_ = power;
            peak_start_ = start;
        }
        last_ = start;
        initialized_ = true;
        out = {start, start + SpectrumAnalyzer::size, peak_start_,
               std::sqrt(power), std::sqrt(smooth_), std::sqrt(peak_)};
    }

    Source source_{Source::mono};
    std::size_t first_{}, end_{};
    double bin_hz_{}, attack_{}, release_{}, smooth_{}, peak_{};
    std::uint64_t hold_frames_{}, last_{}, peak_start_{};
    bool initialized_{};
};

}  // namespace portable_dsp
