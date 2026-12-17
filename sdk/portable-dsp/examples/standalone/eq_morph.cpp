// SPDX-License-Identifier: MIT
#include <portable_dsp/biquad.hpp>
#include "wave_output.hpp"

#include <algorithm>
#include <array>
#include <cmath>
#include <cstdio>
#include <vector>

namespace {
constexpr std::size_t rate = 48000, capacity = 512;
constexpr double tau = 6.283185307179586;
using Gains = std::array<double, 8>;
constexpr Gains dark{2, 2, 1, 0, -2, -5, -7, -5};
constexpr Gains bright{-2, -3, -4, -1, 1, 4, 5, 3};

struct Bank {
    std::array<portable_dsp::Biquad, 8> filters;

    bool prepare(const Gains& gains) {
        constexpr double hz[] = {80, 160, 320, 640, 1280, 2560, 5120, 10240};
        for (std::size_t i = 0; i < filters.size(); ++i) {
            const auto c = portable_dsp::design_peaking_eq(rate, hz[i], 1.0, gains[i]);
            if (!c || !filters[i].prepare({rate, capacity, 2}, *c)) return false;
        }
        return true;
    }

    bool process(float* audio, std::size_t frames) noexcept {
        for (auto& filter : filters)
            if (!filter.process(audio, frames)) return false;
        return true;
    }
};

// One stream per instance. Prepare once off the audio thread. Split at event
// offsets and call fade_to on the processing thread before the affected frame.
struct Morph {
    Bank a, b;
    std::array<float, capacity * 2> path_a{}, path_b{};
    double mix = 0, start = 0, target = 0;
    std::size_t elapsed = 0, duration = 0;
    bool ready = false;

    bool prepare() {
        ready = a.prepare(dark) && b.prepare(bright);
        return ready;
    }

    bool fade_to(double value, std::size_t frames) noexcept {
        if (!ready || !(value >= 0 && value <= 1) || !frames) return false;
        start = mix;
        target = value;
        elapsed = 0;
        duration = frames;
        return true;
    }

    bool process(float* audio, std::size_t frames) noexcept {
        if (!ready || frames > capacity || (!audio && frames)) return false;
        if (!frames) return true;
        std::copy_n(audio, frames * 2, path_a.begin());
        std::copy_n(audio, frames * 2, path_b.begin());
        // Both histories stay warm even when one bank is inaudible.
        if (!a.process(path_a.data(), frames) || !b.process(path_b.data(), frames)) {
            ready = false; // Partial histories are unusable. Discard this instance.
            return false;
        }
        for (std::size_t i = 0; i < frames; ++i) {
            if (elapsed < duration) {
                ++elapsed;
                mix = elapsed == duration ? target : start + (target - start) * elapsed / duration;
            }
            for (std::size_t j : {2 * i, 2 * i + 1})
                audio[j] = static_cast<float>((1 - mix) * path_a[j] + mix * path_b[j]);
        }
        return true;
    }
};

using Audio = std::vector<float>;
constexpr std::size_t first = 36013, reverse = 108019, resume = reverse + 6000;
constexpr std::size_t length = 24000, total = 4 * rate;

bool render(Audio& audio, std::size_t block) {
    Morph eq;
    if (!eq.prepare() || eq.fade_to(1, 0) || eq.fade_to(-1, 4) ||
        eq.process(nullptr, 1) || eq.process(audio.data(), capacity + 1)) return false;
    for (std::size_t i = 0; i < total;) {
        if (i == first && !eq.fade_to(1, length)) return false;
        if (i == reverse && !eq.fade_to(0, length)) return false;
        if (i == resume && !eq.fade_to(1, length)) return false;
        if (i == 3 * rate && !eq.fade_to(0, length)) return false;
        auto end = std::min(i + block, total);
        for (auto event : {first, reverse, resume, 3 * rate})
            if (event > i) end = std::min(end, event);
        if (!eq.process(audio.data() + 2 * i, end - i)) return false;
        i = end;
    }
    return true;
}

// Check against two uninterrupted renders and a closed-form envelope.
bool verify(Audio a, const Audio& out) {
    Audio b = a;
    Bank low, high;
    if (!low.prepare(dark) || !high.prepare(bright)) return false;
    for (std::size_t i = 0; i < total; i += 128) {
        if (!low.process(a.data() + 2 * i, 128) || !high.process(b.data() + 2 * i, 128)) return false;
    }
    const auto ramp = [](std::size_t i, std::size_t offset) {
        return std::clamp((double(i) + 1 - offset) / length, 0.0, 1.0);
    };
    for (std::size_t j = 0; j < out.size(); ++j) {
        const auto i = j / 2;
        const double m = i < reverse ? ramp(i, first) : i < resume ? 1 - ramp(i, reverse)
            : i < 3 * rate ? 0.75 + 0.25 * ramp(i, resume) : 1 - ramp(i, 3 * rate);
        if (!std::isfinite(out[j]) || std::abs(out[j] - (a[j] + m * (double(b[j]) - a[j]))) > 1e-7)
            return false;
    }
    return true;
}
} // namespace

int main(int argc, char** argv) {
    if (argc > 2) return 1;
    Audio input(total * 2);
    for (std::size_t i = 0; i < total; ++i) {
        const double t = double(i) / rate;
        for (int k = 1; k <= 24; ++k) {
            input[2*i] += static_cast<float>(0.12 * std::sin(tau * 220 * k * t) / k);
            input[2*i+1] += static_cast<float>(0.10 * std::sin(tau * 330 * k * t) / k);
        }
    }
    Audio out = input, other = input;
    if (!render(out, 37) || !render(other, 512) || out != other || !verify(input, out)) return 2;
    std::puts("192000 stereo frames matched at 37 and 512 frames and passed the envelope check.");
    if (argc == 2) {
        try {
            wave_output::write_new_wave(argv[1], [&](std::FILE* file) {
                wave_output::write_wave_header(file, 2, rate, 2, total * 4);
                for (float sample : out) {
                    const long pcm = std::lround(sample * 32768);
                    if (pcm < -32768 || pcm > 32767) throw wave_output::WaveError{"clip", "PCM overflow"};
                    wave_output::Byte bytes[2];
                    wave_output::write_le(bytes, 2, static_cast<std::uint16_t>(pcm));
                    wave_output::write_exact(file, bytes, 2);
                }
                return true;
            });
        } catch (const wave_output::WaveError& e) {
            std::fprintf(stderr, "%s\n", e.message);
            return 3;
        }
    }
}
