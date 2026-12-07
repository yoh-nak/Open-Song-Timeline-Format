// SPDX-License-Identifier: MIT
#include <portable_dsp/compressor.hpp>

#include <array>
#include <cmath>
#include <cstdio>

int main() {
    // Program and key are aligned on the same frame clock.
    std::array<float, 6> music{0.5f, -0.25f, 0.5f, -0.25f, 0.5f, -0.25f};
    constexpr std::array<float, 3> key{0.0f, 1.0f, 0.0f};
    portable_dsp::Compressor compressor;
    const double threshold = 20 * std::log10(0.25);
    if (!compressor.prepare({48000, key.size(), 2}, {threshold, 2, 0, 0, 0, 0}) ||
        !compressor.process_sidechain(music.data(), key.size(), key.data(), 1)) {
        return 1;
    }
    for (std::size_t frame = 0; frame < key.size(); ++frame) {
        std::printf("%.3f %.3f %.3f\n", key[frame], music[frame * 2], music[frame * 2 + 1]);
    }
    return music == std::array<float, 6>{0.5f, -0.25f, 0.25f, -0.125f, 0.5f, -0.25f} ? 0 : 1;
}
