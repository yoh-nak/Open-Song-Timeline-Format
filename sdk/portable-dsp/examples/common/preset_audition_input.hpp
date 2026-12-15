// SPDX-License-Identifier: MIT
#pragma once

#include <array>
#include <cstdint>
#include <fstream>

namespace portable_dsp_example::preset_audition {

constexpr std::uint32_t frames = 10240, rate = 48000, note_on = 1000, note_off = 4075;
constexpr int pcm_scale = 1 << 23;

struct Input {
    std::array<unsigned char, 12> state{};
    std::array<float, frames> left{};
    std::array<float, frames> right{};

    bool read(const char* path) {
        std::array<unsigned char, frames * 6> pcm{};
        std::ifstream input(path, std::ios::binary);
        if (!input.read(reinterpret_cast<char*>(state.data()), state.size()) ||
            !input.read(reinterpret_cast<char*>(pcm.data()), pcm.size()) ||
            input.peek() != std::char_traits<char>::eof()) return false;
        const auto sample = [&](std::size_t byte) {
            int value = pcm[byte] | (static_cast<int>(pcm[byte + 1]) << 8) | (static_cast<int>(pcm[byte + 2]) << 16);
            if (value >= pcm_scale) value -= 2 * pcm_scale;
            return static_cast<float>(value) / pcm_scale;
        };
        for (std::size_t frame = 0; frame < frames; ++frame) {
            left[frame] = sample(frame * 6);
            right[frame] = sample(frame * 6 + 3);
        }
        return true;
    }
};

struct RoutedPeer {
    Input audio;
    double lead_gain{}, peer_gain{};

    bool read(const char* path) {
        // Reuse the PCM loader. The first 12 bytes of this companion input are two
        // little-endian unsigned Q16.16 gains followed by four reserved zero bytes.
        if (!audio.read(path)) return false;
        const auto& header = audio.state;
        const auto gain = [&](std::size_t offset) {
            std::uint32_t raw{};
            for (unsigned i = 0; i < 4; ++i)
                raw |= static_cast<std::uint32_t>(header[offset + i]) << (8 * i);
            return static_cast<double>(raw) / 65536.0;
        };
        lead_gain = gain(0);
        peer_gain = gain(4);
        return header[8] == 0 && header[9] == 0 && header[10] == 0 && header[11] == 0;
    }

    void mix(std::size_t offset, std::size_t count, float* left, float* right) const noexcept {
        for (std::size_t i = 0; i < count; ++i) {
            left[i] = static_cast<float>(left[i] * lead_gain + audio.left[offset + i] * peer_gain);
            right[i] = static_cast<float>(right[i] * lead_gain + audio.right[offset + i] * peer_gain);
        }
    }
};

} // namespace portable_dsp_example::preset_audition
