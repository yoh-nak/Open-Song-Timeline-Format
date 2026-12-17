// SPDX-License-Identifier: MIT
#pragma once

#include <portable_dsp/spectrum_analyzer.hpp>
#include <optional>

namespace portable_dsp {

// One instance per stereo pair. Prepare before playback and reset on seeks.
class StereoAnalyzer {
public:
    using Status = SpectrumAnalyzer::Status;
    static constexpr auto size = SpectrumAnalyzer::size;
    static constexpr auto hop = SpectrumAnalyzer::hop;
    static constexpr auto bins = SpectrumAnalyzer::bins;
    static constexpr double phase_floor = 1e-6; // linear Hann-corrected peak amplitude

    struct Bin {
        double mid_power{}, side_power{};
        std::optional<double> phase_rad; // right minus left, [-pi, pi]
    };

    struct Frame {
        std::uint64_t start_frame{}, end_frame_exclusive{};
        double bin_hz{}, left_rms{}, right_rms{}, mid_rms{}, side_rms{};
        std::optional<double> correlation; // normalized zero-lag dot product, DC included
        std::array<Bin, bins> spectrum{};
    };

    [[nodiscard]] bool reset(std::uint32_t sample_rate_hz, std::uint64_t first_frame = 0) noexcept {
        if (!left_.reset(sample_rate_hz, first_frame)) return false;
        // Both analyzers have identical configuration limits.
        if (!right_.reset(sample_rate_hz, first_frame)) return false;
        sums_ = {};
        slot_ = used_ = 0;
        return true;
    }

    // Reject the whole pair before advancing either channel. Only ready writes output.
    [[nodiscard]] Status push(float left, float right, Frame& output) noexcept {
        if (!std::isfinite(left) || !std::isfinite(right)) return Status::invalid;
        const auto status = left_.push(left, l_);
        if (status == Status::invalid) return status;
        if (right_.push(right, r_) != status) return Status::invalid;

        auto& part = sums_[slot_];
        if (!used_) part = {};
        const double a = left, b = right;
        const double mid = (a + b) * 0.5, side = (a - b) * 0.5;
        part.mid += mid * mid;
        part.side += side * side;
        part.cross += a * b;
        if (++used_ == hop) {
            used_ = 0;
            slot_ = (slot_ + 1) % sums_.size();
        }
        if (status != Status::ready) return status;

        // Recombine four hop sums instead of subtracting old energy indefinitely.
        Sums total{};
        for (const auto& block : sums_) {
            total.mid += block.mid;
            total.side += block.side;
            total.cross += block.cross;
        }
        output.start_frame = l_.start_frame;
        output.end_frame_exclusive = l_.end_frame_exclusive;
        output.bin_hz = l_.bin_hz;
        output.left_rms = l_.rms;
        output.right_rms = r_.rms;
        output.mid_rms = std::sqrt(total.mid / size);
        output.side_rms = std::sqrt(total.side / size);
        const double denominator = size * l_.rms * r_.rms;
        output.correlation.reset();
        if (denominator > 0)
            output.correlation = std::clamp(total.cross / denominator, -1.0, 1.0);

        for (std::size_t k = 0; k < bins; ++k) {
            const auto x = l_.spectrum[k], y = r_.spectrum[k];
            auto& bin = output.spectrum[k];
            // Same one-sided power normalization as SpectrumAnalyzer (periodic Hann).
            const double scale = (k == 0 || k == size / 2 ? 1.0 : 2.0) / (size * size * 0.375);
            bin.mid_power = std::norm((x + y) * 0.5) * scale;
            bin.side_power = std::norm((x - y) * 0.5) * scale;
            bin.phase_rad.reset();
            if (l_.amplitude[k] >= phase_floor && r_.amplitude[k] >= phase_floor)
                bin.phase_rad = std::arg(y * std::conj(x));
        }
        return status;
    }

private:
    static_assert(size % hop == 0);
    struct Sums { double mid{}, side{}, cross{}; };
    std::array<Sums, size / hop> sums_{};
    std::size_t slot_{}, used_{};
    SpectrumAnalyzer left_, right_;
    SpectrumAnalyzer::Frame l_, r_;
};

}  // namespace portable_dsp
