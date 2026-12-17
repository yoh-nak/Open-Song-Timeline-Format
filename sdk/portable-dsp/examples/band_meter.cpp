// SPDX-License-Identifier: MIT
// Monitor a gated 3 kHz Side tone above a continuous centered 750 Hz tone.
#include <portable_dsp/band_meter.hpp>
#include <cstdio>

int main() {
    using namespace portable_dsp;
    StereoAnalyzer analyzer;
    StereoAnalyzer::Frame frame;
    BandMeter meter;
    BandMeter::Reading level;
    if (!analyzer.reset(48000) || !meter.reset(48000, BandMeter::Source::side, 63, 66, 0, 40, 30))
        return 1;
    std::puts("start  current    smoothed   held       peak_start");
    for (int i = 0; i < 4096; ++i) {
        constexpr double tau = 6.2831853071795864769;
        const double mid = 0.5 * std::sin(tau * (i % 64) / 64);
        const double side = i < 2048 ? 0.25 * std::sin(tau * (i % 16) / 16) : 0;
        const auto state = analyzer.push(static_cast<float>(mid + side),
                                         static_cast<float>(mid - side), frame);
        if (state == StereoAnalyzer::Status::invalid) return 1;
        if (state != StereoAnalyzer::Status::ready) continue;
        if (!meter.push(frame, level)) return 1;
        std::printf("%5llu  %.6f   %.6f   %.6f   %5llu\n",
                    static_cast<unsigned long long>(level.start_frame), level.rms,
                    level.smoothed_rms, level.held_rms,
                    static_cast<unsigned long long>(level.peak_start_frame));
    }
}
