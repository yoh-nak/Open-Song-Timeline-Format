// SPDX-License-Identifier: MIT
// Private example transport: bounded decimal input, raw little-endian PCM16 output.
#include <portable_dsp/offline_pitch.hpp>
#include <cstdio>
#include <iostream>
#ifdef _WIN32
#include <fcntl.h>
#include <io.h>
#endif

int main() {
    using namespace portable_dsp;
    OfflinePitchPlan plan{};
    unsigned version, count, points, spans;
    if (!(std::cin >> version >> plan.rate_hz >> plan.first >> count >> points >> spans) ||
        version != 1 || !count || count > 96000 || points < 2 || points > 256 ||
        !spans || spans > 40) return 2;
    plan.curve.resize(points);
    for (auto& p : plan.curve)
        if (!(std::cin >> p.frame >> p.cents)) return 2;
    plan.voiced.resize(spans);
    unsigned remaining = count;
    for (auto& span : plan.voiced) {
        unsigned size;
        if (!(std::cin >> span.first >> span.end >> size) || !size || size > remaining) return 2;
        remaining -= size;
        span.contour.resize(size);
        for (auto& p : span.contour)
            if (!(std::cin >> p.frame >> p.hz)) return 2;
    }
    std::vector<std::int16_t> input(count), output;
    for (auto& sample : input)
        if (!(std::cin >> sample)) return 2;
    std::cin >> std::ws;
    if (!std::cin.eof() || !render_offline_pitch(plan, input, output)) return 2;
#ifdef _WIN32
    if (_setmode(_fileno(stdout), _O_BINARY) == -1) return 3;
#endif
    for (auto value : output) {
        const auto bits = static_cast<std::uint16_t>(value);
        std::putchar(bits & 255);
        std::putchar(bits >> 8);
    }
    return std::fflush(stdout) || std::ferror(stdout) ? 3 : 0;
}
