// SPDX-License-Identifier: MIT
#pragma once

#include <portable_dsp/spectrum_analyzer.hpp>
#include <optional>

namespace portable_dsp {

// Accumulate one caller-selected, continuous run of ready frames per channel.
// The caller chooses which recording is a noise reference. No signal is modified.
class SpectralProfile {
public:
    struct Bin {
        double mean_power{};
        double max_power{};
        std::uint64_t max_start_frame{}; // first window on ties
    };
    struct Band {
        double reference_power{};
        double measured_power{};
        std::optional<double> change_db; // absent when either band is silent
    };

    void reset() noexcept { count_ = 0; }

    [[nodiscard]] bool add(const SpectrumAnalyzer::Frame& frame) noexcept {
        // Validate everything before updating any running statistics.
        const double rate = frame.bin_hz * SpectrumAnalyzer::size;
        if (!(rate >= 1 && rate <= UINT32_MAX) || std::floor(rate) != rate ||
            frame.end_frame_exclusive < frame.start_frame ||
            frame.end_frame_exclusive - frame.start_frame != SpectrumAnalyzer::size ||
            (count_ && (frame.bin_hz != bin_hz_ ||
                        frame.start_frame != end_ - SpectrumAnalyzer::size + SpectrumAnalyzer::hop)))
            return false;
        // Finite float PCM and a unit-gain Hann window bound every bin well below this.
        constexpr double peak = (std::numeric_limits<float>::max)();
        for (const double power : frame.power)
            if (!(power >= 0 && power <= 2 * peak * peak)) return false;

        if (!count_) {
            first_ = frame.start_frame;
            bin_hz_ = frame.bin_hz;
        }
        ++count_;
        end_ = frame.end_frame_exclusive;
        for (std::size_t k = 0; k < bins_.size(); ++k) {
            auto& bin = bins_[k];
            const double power = frame.power[k];
            if (count_ == 1) bin = {power, power, frame.start_frame};
            else {
                bin.mean_power += (power - bin.mean_power) / static_cast<double>(count_);
                if (power > bin.max_power) {
                    bin.max_power = power;
                    bin.max_start_frame = frame.start_frame;
                }
            }
        }
        return true;
    }

    std::uint64_t windows() const noexcept { return count_; }
    std::uint64_t start_frame() const noexcept { return count_ ? first_ : 0; }
    std::uint64_t end_frame_exclusive() const noexcept { return count_ ? end_ : 0; }
    double bin_hz() const noexcept { return count_ ? bin_hz_ : 0; }

    std::optional<Bin> bin(std::size_t index) const noexcept {
        if (!count_ || index >= bins_.size()) return std::nullopt;
        return bins_[index];
    }

    // Compare integrated mean power over [first_bin, end_bin), not the mean of dB values.
    std::optional<Band> compare(const SpectralProfile& measured, std::size_t first_bin,
                                std::size_t end_bin) const noexcept {
        if (!count_ || !measured.count_ || bin_hz_ != measured.bin_hz_ ||
            first_bin >= end_bin || end_bin > bins_.size()) return std::nullopt;
        Band band{};
        for (auto k = first_bin; k < end_bin; ++k) {
            band.reference_power += bins_[k].mean_power;
            band.measured_power += measured.bins_[k].mean_power;
        }
        if (band.reference_power > 0 && band.measured_power > 0)
            band.change_db = 10 * (std::log10(band.measured_power) - std::log10(band.reference_power));
        return band;
    }

private:
    std::array<Bin, SpectrumAnalyzer::bins> bins_{};
    std::uint64_t count_{}, first_{}, end_{};
    double bin_hz_{};
};

}  // namespace portable_dsp
