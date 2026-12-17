// SPDX-License-Identifier: MIT
// A synthetic instrument feeding a two-band track meter. Print only offline.
#include <portable_dsp/spectrum_analyzer.hpp>
#include <cstdio>
#include <numeric>

int main() {
    using Meter = portable_dsp::SpectrumAnalyzer;
    Meter meter;
    Meter::Frame frame;
    if (!meter.reset(48000)) return 1;
    constexpr double tau = 6.2831853071795864769;
    for (int i = 0; i < 2048; ++i) {
        const double t = i / 48000.0;
        const float sample = static_cast<float>(0.5 * std::sin(tau * 750 * t)
                                             + 0.25 * std::cos(tau * 3000 * t));
        const auto state = meter.push(sample, frame);
        if (state == Meter::Status::invalid) return 1;
        if (state != Meter::Status::ready) continue;
        // Split at bin 32 (1500 Hz). Sum powers before taking the square root.
        const auto split = frame.power.begin() + 32;
        const double low = std::sqrt(std::accumulate(frame.power.begin(), split, 0.0));
        const double high = std::sqrt(std::accumulate(split, frame.power.end(), 0.0));
        std::printf("[%llu, %llu) low %.6f high %.6f RMS %.6f\n",
                    static_cast<unsigned long long>(frame.start_frame),
                    static_cast<unsigned long long>(frame.end_frame_exclusive), low, high, frame.rms);
    }
}
