// SPDX-License-Identifier: MIT
#include <portable_dsp/hard_clip.hpp>

#include <array>
#include <cstdio>

int main() {
    // Three stereo frames. Clip the wet signal to +/-0.5 and blend it equally with the dry signal.
    std::array<float, 6> samples{-1, 1, -.25f, .25f, -.125f, .125f};
    if (!portable_dsp::process_hard_clip(samples.data(), samples.size(), {2, .5f, .5f})) return 1;
    const std::array<float, 6> expected{-.75f, .75f, -.375f, .375f, -.1875f, .1875f};
    if (samples != expected) return 2;
    for (std::size_t frame = 0; frame < 3; ++frame) {
        std::printf("%.4f %.4f\n", samples[2 * frame], samples[2 * frame + 1]);
    }
}
