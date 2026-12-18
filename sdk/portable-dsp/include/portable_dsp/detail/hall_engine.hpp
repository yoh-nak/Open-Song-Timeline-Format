// SPDX-License-Identifier: MIT
#pragma once

#include <portable_dsp/one_pole_low_pass.hpp>
#include <array>
#include <cmath>
#include <vector>

namespace portable_dsp::detail::hall {

enum class Space { room, hall, plate };

// Room and hall use discrete reflections. Plate diffuses the input before
// the eight-line feedback network, with no wall-reflection pattern.
// All times below use the standalone example's 48 kHz clock.
class Reverb {
    using Frame = std::array<float, 2>;
    struct Line {
        std::vector<float> samples;
        std::size_t cursor = 0;
        float gain = 0;
    };
    struct Diffuser {
        std::vector<float> delay;
        std::size_t index = 0;

        float process(float x) noexcept {
            constexpr float gain = 0.65f;
            const float y = delay[index] - gain * x;
            delay[index] = x + gain * y;
            if (++index == delay.size()) index = 0;
            return y;
        }
    };
    using Diffusers = std::array<std::array<Diffuser, 6>, 2>;
    Diffusers diffusers;
    Space space = Space::room;
    std::array<Line, 8> lines;
    portable_dsp::OnePoleLowPass damping;
    std::vector<Frame> input;
    std::size_t cursor = 0, pre = 0, spacing = 0;
    float width = 0, wet = 0;

    const Frame& reflection(std::size_t offset) const noexcept {
        return input[(cursor + input.size() - pre - offset) % input.size()];
    }

    // The normalized Hadamard transform redistributes energy without gain.
    static void scatter(std::array<float, 8>& x) noexcept {
        for (std::size_t stride = 1; stride < x.size(); stride *= 2) {
            for (std::size_t i = 0; i < x.size(); ++i) {
                if (i & stride) continue;
                const float a = x[i], b = x[i + stride];
                x[i] = a + b;
                x[i + stride] = a - b;
            }
        }
        for (auto& v : x) v *= 0.3535533905932738f;
    }

public:
    bool prepare(Space mode, int pre_ms, int decay_cs, int cutoff_khz, int spread, int mix) {
        if (pre_ms < 0 || pre_ms > 200 || decay_cs < 20 || decay_cs > 600 ||
            cutoff_khz < 1 || cutoff_khz > 20 || spread < 0 || spread > 100 ||
            mix < 0 || mix > 100) return false;
        constexpr int small[] = {557, 683, 809, 947, 1087, 1213, 1327, 1481};
        constexpr int large[] = {1493, 1669, 1877, 2063, 2281, 2477, 2683, 2909};
        constexpr int plate[] = {743, 887, 1013, 1151, 1289, 1429, 1597, 1747};
        constexpr int lengths[2][6] = {{17, 31, 53, 83, 137, 211}, {19, 37, 59, 97, 149, 223}};
        Diffusers stages;
        if (mode == Space::plate) {
            for (std::size_t ch = 0; ch < stages.size(); ++ch)
                for (std::size_t j = 0; j < stages[ch].size(); ++j)
                    stages[ch][j].delay.resize(lengths[ch][j]);
        }
        std::array<Line, 8> fresh;
        for (std::size_t i = 0; i < fresh.size(); ++i) {
            const int n = mode == Space::plate ? plate[i] : mode == Space::hall ? large[i] : small[i];
            fresh[i].samples.resize(n);
            // Nominal low-frequency amplitude loss of 60 dB over decay_cs.
            fresh[i].gain = static_cast<float>(std::pow(0.001, n / (480.0 * decay_cs)));
        }
        const std::size_t gap = mode == Space::plate ? 0 : mode == Space::hall ? 197 : 73;
        std::vector<Frame> buffer(pre_ms * 48 + 1 + 7 * gap);
        if (!damping.prepare({48000, 1, 8}, cutoff_khz * 1000.0)) return false;
        space = mode;
        diffusers.swap(stages);
        lines.swap(fresh);
        input.swap(buffer);
        cursor = 0;
        pre = pre_ms * 48;
        spacing = gap;
        width = spread / 100.0f;
        wet = mix / 100.0f;
        return true;
    }

    bool process(Frame* audio, std::size_t frames) noexcept {
        if (input.empty() || frames > 512 || (!audio && frames)) return false;
        for (std::size_t i = 0; i < frames; ++i)
            for (float x : audio[i])
                if (!(std::abs(x) <= 1)) return false;

        for (std::size_t i = 0; i < frames; ++i) {
            input[cursor] = audio[i];
            Frame send = reflection(0);
            Frame values{};
            if (space == Space::plate) {
                const Frame source = send;
                for (std::size_t ch = 0; ch < 2; ++ch) {
                    // A shared plate excites both sides, even for a one-sided impulse.
                    send[ch] = 0.8f * source[ch] + 0.2f * source[1-ch];
                    for (auto& stage : diffusers[ch]) send[ch] = stage.process(send[ch]);
                    values[ch] = 0.45f * send[ch];
                }
            } else {
                const auto& cross = reflection(2 * spacing);
                const auto& side = reflection(5 * spacing);
                const auto& back = reflection(7 * spacing);
                for (std::size_t ch = 0; ch < 2; ++ch)
                    values[ch] = 0.32f * send[ch] + 0.21f * cross[1-ch] -
                                 0.15f * side[ch] + 0.11f * back[1-ch];
            }

            std::array<float, 8> taps{};
            for (std::size_t j = 0; j < lines.size(); ++j) {
                const auto& line = lines[j];
                taps[j] = line.samples[line.cursor];
                values[j % 2] += (j & 2 ? -0.22f : 0.22f) * taps[j];
            }
            if (!damping.process(taps.data(), 1)) return false;
            scatter(taps);
            for (std::size_t j = 0; j < lines.size(); ++j) {
                auto& line = lines[j];
                line.samples[line.cursor] = 0.5f * send[j % 2] + line.gain * taps[j];
                if (++line.cursor == line.samples.size()) line.cursor = 0;
            }
            const float mid = (values[0] + values[1]) * 0.5f;
            for (std::size_t ch = 0; ch < 2; ++ch)
                audio[i][ch] = (1 - wet) * audio[i][ch] + wet * (mid + width * (values[ch] - mid));
            if (++cursor == input.size()) cursor = 0;
        }
        return true;
    }
};
} // namespace portable_dsp::detail::hall
