// SPDX-License-Identifier: MIT
#include <portable_dsp/compressor.hpp>

#include <array>
#include <cmath>
#include <cstdio>

int main() {
    portable_dsp::Compressor compressor;
    const portable_dsp::ProcessSpec spec{48000, 2, 2};
    const portable_dsp::CompressorSettings settings{0, 2, 0, 0, 0, 0};
    std::array<float, 4> stereo{4.0f, -2.0f, 0.5f, -2.0f};
    if (!compressor.prepare(spec, settings) || !compressor.process(stereo.data(), 2)) {
        return 1;
    }
    for (std::size_t frame = 0; frame < 2; ++frame) {
        std::printf("%.7g %.7g\n", stereo[2 * frame], stereo[2 * frame + 1]);
    }
    return std::abs(stereo[0] - 2.0f) < 5e-7f && std::abs(stereo[1] + 1.0f) < 5e-7f &&
           std::abs(stereo[2] - 0.3535534f) < 5e-7f && std::abs(stereo[3] + 1.4142136f) < 5e-7f ? 0 : 1;
}
