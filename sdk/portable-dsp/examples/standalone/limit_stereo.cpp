// SPDX-License-Identifier: MIT
#include <portable_dsp/sample_peak_limiter.hpp>

#include <array>
#include <cstdio>
#include <string_view>

static int run_lookahead() {
    portable_dsp::SamplePeakLimiter limiter;
    std::array<float, 6> prefix{0.5F, 0.25F, 0.5F, -0.25F, 4, 2};
    std::array<float, 4> tail{};
    std::size_t written = 0;
    if (!limiter.prepare_lookahead({48000, 3, 2}, {0, 0}, 2, 256) ||
        !limiter.process(prefix.data(), 3) || !limiter.drain(tail.data(), 2, written)) {
        return 1;
    }
    std::printf("latency %zu, tail %zu\n", limiter.latency_frames(), written);
    std::printf("prefix: %.3f %.3f %.3f %.3f %.3f %.4f\n", prefix[0], prefix[1], prefix[2], prefix[3], prefix[4], prefix[5]);
    std::printf("tail: %.3f %.4f %.3f %.3f\n", tail[0], tail[1], tail[2], tail[3]);
    return limiter.latency_frames() == 2 && written == 2 &&
           prefix == std::array<float, 6>{0, 0, 0, 0, 0.125F, 0.0625F} &&
           tail == std::array<float, 4>{0.125F, -0.0625F, 1, 0.5F} ? 0 : 1;
}

int main(int argc, char** argv) {
    if (argc == 2 && std::string_view(argv[1]) == "--lookahead") {
        return run_lookahead();
    }
    if (argc != 1) {
        return 2;
    }
    portable_dsp::SamplePeakLimiter limiter;
    std::array<float, 4> stereo{2.0F, -4.0F, 0.25F, -0.5F};
    if (!limiter.prepare({48000, 2, 2}, {0, 2}) || !limiter.process(stereo.data(), 2)) {
        return 1;
    }
    std::printf("%.6f %.6f\n%.6f %.6f\n", stereo[0], stereo[1], stereo[2], stereo[3]);
    return stereo[0] == 0.5F && stereo[1] == -1.0F && stereo[2] < 0.25F ? 0 : 1;
}
