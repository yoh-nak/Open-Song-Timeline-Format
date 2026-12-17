// SPDX-License-Identifier: MIT
// A centered 750 Hz tone and a quieter 3000 Hz tone with reversed polarity.
#include <portable_dsp/stereo_analyzer.hpp>
#include <cstdio>

int main() {
    using Meter = portable_dsp::StereoAnalyzer;
    Meter meter;
    Meter::Frame frame;
    if (!meter.reset(48000)) return 1;
    constexpr double tau = 6.2831853071795864769;
    for (std::size_t i = 0; i < Meter::size; ++i) {
        const double mid = 0.5 * std::sin(tau * 750 * i / 48000);
        const double side = 0.25 * std::sin(tau * 3000 * i / 48000);
        const auto status = meter.push(static_cast<float>(mid + side),
                                       static_cast<float>(mid - side), frame);
        if (status == Meter::Status::invalid) return 1;
        if (status != Meter::Status::ready) continue;
        if (!frame.correlation) return 1;
        std::printf("correlation %.6f, Mid RMS %.6f, Side RMS %.6f\n",
                    *frame.correlation, frame.mid_rms, frame.side_rms);
        for (std::size_t k : {16u, 64u}) {
            const auto& bin = frame.spectrum[k];
            if (!bin.phase_rad) return 1;
            std::printf("%.0f Hz: |phase| %.2f deg, Mid power %.8f, Side power %.8f\n",
                        k * frame.bin_hz, std::abs(*bin.phase_rad) * 360 / tau,
                        bin.mid_power, bin.side_power);
        }
    }
}
