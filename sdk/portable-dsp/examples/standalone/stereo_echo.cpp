// SPDX-License-Identifier: MIT
#include <portable_dsp/delay.hpp>
#include <portable_dsp/one_pole_low_pass.hpp>
#include <portable_dsp/tanh_saturator.hpp>
#include "wave_output.hpp"

#include <algorithm>
#include <array>
#include <cmath>
#include <cstdio>
#include <cstdint>
#include <string_view>
#include <vector>

namespace {
constexpr std::size_t rate = 48000, capacity = 512;
using Frame = std::array<float, 2>;
using Audio = std::vector<Frame>;
enum class Mode { stereo, ping_pong };

// Parse decimal quarter notes per minute without locale or floating-point rounding.
unsigned milli_bpm(std::string_view text) {
    unsigned value = 0;
    int decimals = -1;
    for (char c : text) {
        if (c == '.' && decimals < 0 && value > 0) {
            decimals = 0;
            continue;
        }
        if (c < '0' || c > '9' || decimals == 3) return 0;
        value = value * 10 + static_cast<unsigned>(c - '0');
        if (value > 400000) return 0;
        if (decimals >= 0) ++decimals;
    }
    if (decimals == 0) return 0;
    for (int i = std::max(0, decimals); i < 3; ++i) value *= 10;
    return value >= 20000 && value <= 400000 ? value : 0;
}

std::size_t interval(unsigned tempo, std::string_view note) {
    if (!tempo || note.empty()) return 0;
    // A dotted note lasts 3/2 of the base value, a triplet note 2/3.
    const bool dotted = note.back() == '.';
    const bool triplet = note.back() == 't';
    if (dotted || triplet) note.remove_suffix(1);
    const unsigned divisor = note == "1/4" ? 4 : note == "1/8" ? 8 : note == "1/16" ? 16 : 0;
    if (!divisor) return 0;
    const auto numerator = std::uint64_t{rate} * 60000 * 4 * (dotted ? 3 : triplet ? 2 : 1);
    const auto denominator = tempo * divisor * (dotted ? 2 : triplet ? 3 : 1);
    return static_cast<std::size_t>((numerator + denominator / 2) / denominator);
}

int usage() {
    std::fputs("Usage: portable_dsp_stereo_echo dry|stereo|ping-pong NEW.wav [BPM NOTE [RIGHT]]\n"
               "       portable_dsp_stereo_echo tape NEW.wav BPM NOTE [FEEDBACK_PERCENT WET_PERCENT]\n"
               "Feedback 0..95, wet 0..100 (integer percentages, default 50 each).\n"
               "BPM 20..400, up to 3 decimal places. NOTE: 1/4, 1/8, 1/16; append . or t.\n"
               "Only stereo accepts RIGHT. Dry takes no timing arguments.\n", stderr);
    return 2;
}

// Each pending sample accounts for one frame of the requested delay. This
// makes both feedback taps available before either channel advances.
struct Echo {
    portable_dsp::Delay lines[2];
    Frame pending{};
    float feedback = 0, wet = 0;
    Mode mode = Mode::stereo;
    bool ready = false;

    bool prepare(Mode routing, std::size_t left, std::size_t right, float gain, float mix) {
        if (left < 2 || right < 2 || !(gain >= 0 && gain < 1) || !(mix >= 0 && mix <= 1))
            return false;
        ready = false;
        if (!lines[0].prepare({rate, 1, 1}, left - 1) ||
            !lines[1].prepare({rate, 1, 1}, right - 1)) return false;
        pending = {};
        feedback = gain;
        wet = mix;
        mode = routing;
        ready = true;
        return true;
    }

    void reset() noexcept {
        for (auto& line : lines) line.reset();
        pending = {};
    }

    bool process(Frame* audio, std::size_t frames) noexcept {
        if (!ready || frames > capacity || (!audio && frames)) return false;
        // Normalized input keeps the feedback sum bounded. Reject a bad block
        // before changing either the delay history or the caller's samples.
        for (std::size_t i = 0; i < frames; ++i)
            for (float x : audio[i])
                if (!(std::abs(x) <= 1)) return false;

        for (std::size_t i = 0; i < frames; ++i) {
            const Frame dry = audio[i];
            Frame echo = pending;
            if (mode == Mode::ping_pong) std::swap(echo[0], echo[1]);
            for (std::size_t ch = 0; ch < 2; ++ch) {
                float send = dry[ch] + feedback * echo[ch];
                if (!lines[ch].process(&send, 1)) return false;
                pending[ch] = send;
                audio[i][ch] = (1 - wet) * dry[ch] + wet * echo[ch];
            }
        }
        return true;
    }
};

// Percentages are whole numbers. Do not accept partial parses or signs.
int percent(std::string_view text) {
    if (text.empty() || text.size() > 3) return -1;
    int value = 0;
    for (char c : text) {
        if (c < '0' || c > '9') return -1;
        value = value * 10 + (c - '0');
    }
    return value;
}

struct Tape {
    Audio history;
    portable_dsp::OnePoleLowPass tone;
    std::size_t cursor = 0, phase = 0, center = 0;
    float feedback = 0, wet = 0;

    bool prepare(std::size_t frames, int gain, int mix) {
        if (frames < 64 || frames > 5 * rate || gain < 0 || gain > 95 || mix < 0 || mix > 100)
            return false;
        Audio buffer(frames + 64);
        if (!tone.prepare({rate, 1, 2}, 3200)) return false;
        history.swap(buffer);
        center = frames;
        cursor = phase = 0;
        feedback = gain / 100.0f;
        wet = mix / 100.0f;
        return true;
    }

    bool process(Frame* audio, std::size_t frames) noexcept {
        if (history.empty() || frames > capacity || (!audio && frames)) return false;
        for (std::size_t i = 0; i < frames; ++i)
            for (float x : audio[i])
                if (!(std::abs(x) <= 1)) return false;

        for (std::size_t i = 0; i < frames; ++i) {
            // Common transport, independent channels. Both LFOs repeat after 10 seconds.
            const double angle = 6.283185307179586 * phase / rate;
            const double delay = center + 48 * std::sin(0.7 * angle) + 4 * std::sin(6.1 * angle);
            const auto whole = static_cast<std::size_t>(delay);
            const double fraction = delay - whole;
            const auto newer = (cursor + history.size() - whole) % history.size();
            const auto older = newer ? newer - 1 : history.size() - 1;
            Frame echo{};
            for (std::size_t ch = 0; ch < 2; ++ch)
                echo[ch] = static_cast<float>((1 - fraction) * history[newer][ch] +
                                              fraction * history[older][ch]);
            // Unity small-signal gain keeps the loop stable. Only repeats are coloured.
            if (!portable_dsp::process_tanh_saturation(echo.data(), 2, {1, 0.24f, 1}) ||
                !tone.process(echo.data(), 1)) return false;
            for (std::size_t ch = 0; ch < 2; ++ch) {
                const float dry = audio[i][ch];
                history[cursor][ch] = dry + feedback * echo[ch];
                audio[i][ch] = (1 - wet) * dry + wet * echo[ch];
            }
            if (++cursor == history.size()) cursor = 0;
            if (++phase == 10 * rate) phase = 0;
        }
        return true;
    }
};

template <typename Processor>
bool run(Processor& echo, Audio& audio, std::size_t block) {
    for (std::size_t i = 0; i < audio.size(); i += block)
        if (!echo.process(audio.data() + i, std::min(block, audio.size() - i))) return false;
    return true;
}

bool check_tape() {
    Tape tape;
    Audio input(10 * rate + 5000);
    for (std::size_t i = 0; i < input.size(); i += 421) input[i][0] = 0.8f;
    Audio a = input, b = input;
    if (!tape.prepare(12000, 65, 100) || !run(tape, a, 37) ||
        !tape.prepare(12000, 65, 100) || !run(tape, b, 512) || a != b) return false;
    bool audible = false;
    for (std::size_t i = 0; i < a.size(); ++i) {
        if (a[i][1] != 0 || !(std::abs(a[i][0]) <= 0.24f)) return false;
        if (i < 12000 - 52 && a[i][0] != 0) return false;
        if (i >= 10 * rate && a[i][0] > 0.01f) audible = true;
    }
    return audible;
}

bool check(Mode mode) {
    const bool ping = mode == Mode::ping_pong;
    constexpr std::size_t left = 12000;
    const std::size_t right = ping ? left : 18000;
    Echo echo;
    if (echo.prepare(mode, left, right, 1, 0.5f) || echo.prepare(mode, 1, right, 0, 0) ||
        !echo.prepare(mode, left, right, 0.5f, 0.5f)) return false;
    for (std::size_t source = 0; source < 2; ++source) {
        Audio impulse(2 * rate + 1);
        impulse[0][source] = 1;
        Audio expected(impulse.size());
        expected[0][source] = 0.5f;
        const auto step = source == 0 ? left : right;
        float level = 0.5f;
        for (std::size_t n = 1; n * step < impulse.size(); ++n) {
            expected[n * step][source ^ (ping ? n % 2 : 0)] = level;
            level *= 0.5f;
        }
        for (auto block : {37, 512}) {
            echo.reset();
            Audio actual = impulse;
            Frame bad[] = {{1, 0}, {0, 2}};
            if (echo.process(bad, 2) || bad[0][0] != 1 || echo.process(nullptr, 1) ||
                !echo.process(nullptr, 0) || echo.process(actual.data(), capacity + 1) ||
                !run(echo, actual, block) || actual != expected) return false;
            if (source == 0 && block == 37) {
                for (std::size_t i = 0; i <= 3 * step; i += step)
                    std::printf("%s %zu L=%.3f R=%.3f\n", ping ? "ping-pong" : "stereo",
                                i, actual[i][0], actual[i][1]);
            }
        }
    }
    return true;
}

Audio phrase() {
    Audio audio(6 * rate);
    constexpr double notes[] = {329.63, 493.88, 659.26, 587.33, 440, 329.63};
    for (std::size_t n = 0; n < 6; ++n) {
        for (std::size_t i = 0; i < rate / 4; ++i) {
            const double t = double(i) / rate;
            const double angle = 6.283185307179586 * notes[n] * t;
            const double env = std::min({1.0, t * 500, (0.25 - t) * 100}) * std::exp(-17 * t);
            const float x = static_cast<float>(0.32 * env * (std::sin(angle) + 0.35 * std::sin(3 * angle)));
            auto& frame = audio[n * 3 * rate / 4 + i];
            frame[n % 2] = x;
            frame[1 - n % 2] = x * 0.15f;
        }
    }
    return audio;
}

void write(const char* path, const Audio& audio) {
    wave_output::write_new_wave(path, [&](std::FILE* file) {
        wave_output::write_wave_header(file, 2, rate, 2, static_cast<std::uint32_t>(audio.size() * 4));
        for (const auto& frame : audio) {
            for (float value : frame) {
                const long pcm = std::lround(value * 32768);
                if (pcm < -32768 || pcm > 32767) throw wave_output::WaveError{"clip", "PCM overflow"};
                wave_output::Byte bytes[2];
                wave_output::write_le(bytes, 2, static_cast<std::uint16_t>(pcm));
                wave_output::write_exact(file, bytes, 2);
            }
        }
        return true;
    });
}
} // namespace

int main(int argc, char** argv) {
    if (argc == 1) return check(Mode::stereo) && check(Mode::ping_pong) && check_tape() ? 0 : 1;
    if (argc < 3) return usage();
    const std::string_view name(argv[1]);
    const bool tape_mode = name == "tape";
    if (tape_mode) {
        if (argc != 5 && argc != 7) return usage();
    } else {
        if (name != "dry" && name != "stereo" && name != "ping-pong") return usage();
        if (argc != 3 && argc != 5 && argc != 6) return usage();
    }
    const bool ping = name == "ping-pong";
    std::size_t left = 12000, right = ping ? 12000 : 18000;
    if (argc > 3) {
        if (name == "dry" || (ping && argc == 6)) return usage();
        const auto tempo = milli_bpm(argv[3]);
        left = interval(tempo, argv[4]);
        right = argc == 6 ? interval(tempo, argv[5]) : left;
        if (!left || !right) return usage();
        std::printf("48 kHz delay frames: L=%zu R=%zu\n", left, right);
    }
    Audio audio = phrase();
    if (tape_mode) {
        Tape tape;
        if (!tape.prepare(left, argc == 7 ? percent(argv[5]) : 50,
                          argc == 7 ? percent(argv[6]) : 50)) return usage();
        if (!run(tape, audio, 256)) return 1;
    } else if (name != "dry") {
        Echo echo;
        if (!echo.prepare(ping ? Mode::ping_pong : Mode::stereo, left, right,
                          0.5f, 0.5f) || !run(echo, audio, 256)) return 1;
    }
    try {
        write(argv[2], audio);
    } catch (const wave_output::WaveError& e) {
        std::fprintf(stderr, "%s\n", e.message);
        return 3;
    }
}
