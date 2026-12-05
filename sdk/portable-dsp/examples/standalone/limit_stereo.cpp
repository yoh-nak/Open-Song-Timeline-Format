// SPDX-License-Identifier: MIT
#include <portable_dsp/sample_peak_limiter.hpp>

#include <array>
#include <cstdio>

int main() {
    portable_dsp::SamplePeakLimiter limiter;
    std::array<float, 4> stereo{2.0F, -4.0F, 0.25F, -0.5F};
    if (!limiter.prepare({48000, 2, 2}, {0, 2}) || !limiter.process(stereo.data(), 2)) {
        return 1;
    }
    std::printf("%.6f %.6f\n%.6f %.6f\n", stereo[0], stereo[1], stereo[2], stereo[3]);
    return stereo[0] == 0.5F && stereo[1] == -1.0F && stereo[2] < 0.25F ? 0 : 1;
}
