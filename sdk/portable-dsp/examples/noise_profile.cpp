// SPDX-License-Identifier: MIT
// Measure a repeatable background and a second take with an added instrument.
#include <portable_dsp/spectral_profile.hpp>
#include <cstdio>

using namespace portable_dsp;

bool capture(SpectralProfile& profile, bool with_note) {
    SpectrumAnalyzer analyzer;
    SpectrumAnalyzer::Frame frame;
    if (!analyzer.reset(48000, with_note ? 48000 : 0)) return false;
    std::uint32_t seed = 17;
    constexpr double tau = 6.2831853071795864769;
    for (int i = 0; i < 16384; ++i) {
        seed = seed * 1664525u + 1013904223u;
        const double noise = 0.01 * (static_cast<double>(seed) / 2147483648.0 - 1);
        const double note = with_note ? 0.125 * std::sin(tau * 750 * i / 48000) : 0;
        const auto state = analyzer.push(static_cast<float>(noise + note), frame);
        if (state == SpectrumAnalyzer::Status::invalid) return false;
        if (state == SpectrumAnalyzer::Status::ready && !profile.add(frame)) return false;
    }
    return true;
}

int main() {
    SpectralProfile room, take;
    if (!capture(room, false) || !capture(take, true)) return 1;
    for (std::size_t center : {16u, 64u}) {
        const auto band = room.compare(take, center - 1, center + 2);
        if (!band || !band->change_db) return 1;
        std::printf("%.0f Hz: %.9g -> %.9g (%+.4f dB)\n", center * room.bin_hz(),
                    band->reference_power, band->measured_power, *band->change_db);
    }
}
