// SPDX-License-Identifier: MIT
#include <portable_dsp/delay.hpp>
#include <portable_dsp/one_pole_low_pass.hpp>
#include <portable_dsp/tanh_saturator.hpp>
#include "wave_output.hpp"
#include "stereo_reverb.hpp"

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
using reverb_example::Space;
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

struct Period {
    std::uint64_t numerator = 0, denominator = 1;
};

Period note_period(unsigned tempo, std::string_view note) {
    if (!tempo || note.empty()) return {};
    // A dotted note lasts 3/2 of the base value, a triplet note 2/3.
    const bool dotted = note.back() == '.';
    const bool triplet = note.back() == 't';
    if (dotted || triplet) note.remove_suffix(1);
    const unsigned divisor = note == "1/4" ? 4 : note == "1/8" ? 8 : note == "1/16" ? 16 : 0;
    if (!divisor) return {};
    const auto numerator = std::uint64_t{rate} * 60000 * 4 * (dotted ? 3 : triplet ? 2 : 1);
    const auto denominator = tempo * divisor * (dotted ? 2 : triplet ? 3 : 1);
    return {numerator, denominator};
}

std::size_t interval(unsigned tempo, std::string_view note) {
    const auto [numerator, denominator] = note_period(tempo, note);
    return static_cast<std::size_t>((numerator + denominator / 2) / denominator);
}

int usage() {
    std::fputs("Usage: portable_dsp_stereo_echo dry|stereo|ping-pong NEW.wav [BPM NOTE [RIGHT]]\n"
               "       portable_dsp_stereo_echo tape NEW.wav BPM NOTE [FEEDBACK_PERCENT WET_PERCENT]\n"
               "Feedback 0..95, wet 0..100 (integer percentages, default 50 each).\n"
               "       portable_dsp_stereo_echo chorus NEW.wav [RATE_CENTIHZ DEPTH_MS PHASE_DEG WET_PERCENT]\n"
               "Chorus: 1..500, 0..10, 0..180, 0..100 (integers; defaults 40 3 90 40).\n"
               "       portable_dsp_stereo_echo flanger NEW.wav [RATE_CENTIHZ DEPTH_TENTH_MS PHASE_DEG FEEDBACK_PERCENT WET_PERCENT]\n"
               "Flanger: 1..500, 0..24, 0..180, -95..95, 0..100 (integers; defaults 25 20 90 55 50).\n"
               "       portable_dsp_stereo_echo phaser NEW.wav [STAGES RATE_CENTIHZ DEPTH_SEMITONES PHASE_DEG FEEDBACK_PERCENT WET_PERCENT]\n"
               "Phaser: 2/4/6/8, 1..500, 0..36, 0..180, -90..90, 0..100 (defaults 4 30 24 90 25 50).\n"
               "       portable_dsp_stereo_echo tremolo|auto-pan NEW.wav [sine|triangle DEPTH_PERCENT RATE_CENTIHZ]\n"
               "       portable_dsp_stereo_echo tremolo|auto-pan NEW.wav sine|triangle DEPTH_PERCENT BPM NOTE\n"
               "Depth 0..100, rate 1..999. Defaults: sine 75 400 (tremolo), sine 100 50 (auto-pan).\n"
               "       portable_dsp_stereo_echo room|hall|plate|room-ir|hall-ir|plate-ir NEW.wav [PRE_MS DECAY_CS CUTOFF_KHZ WIDTH WET]\n"
               "Reverb: 0..200, 20..600, 1..20, 0..100, 0..100. IR uses a left impulse, default 100% wet.\n"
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

// Control values are whole numbers. Do not accept partial parses or signs.
int unsigned_setting(std::string_view text) {
    if (text.empty() || text.size() > 3) return -1;
    int value = 0;
    for (char c : text) {
        if (c < '0' || c > '9') return -1;
        value = value * 10 + (c - '0');
    }
    return value;
}

int feedback_setting(std::string_view text) {
    const bool negative = !text.empty() && text.front() == '-';
    if (negative) text.remove_prefix(1);
    const int value = unsigned_setting(text);
    if (value < 0) return 101; // Invalid input must not become a valid negative gain.
    return negative ? -value : value;
}

// All processors reserve at least one frame beyond the longest tap.
float tap(const Audio& history, std::size_t cursor, std::size_t ch, double delay) noexcept {
    const auto whole = static_cast<std::size_t>(delay);
    const double fraction = delay - whole;
    const auto newer = (cursor + history.size() - whole) % history.size();
    const auto older = newer ? newer - 1 : history.size() - 1;
    return static_cast<float>((1 - fraction) * history[newer][ch] + fraction * history[older][ch]);
}

struct ModulatedDelay {
    Audio history;
    std::size_t cursor = 0, phase = 0, speed = 0;
    double center = 0, depth = 0, offset = 0;
    float feedback = 0;
    float wet = 0;

    bool prepare(int centihz, int depth_ms, int degrees, int mix) {
        if (depth_ms < 0 || depth_ms > 10) return false;
        return configure(centihz, 15.0, depth_ms, degrees, 0, mix);
    }

    bool prepare_flanger(int centihz, int tenths, int degrees, int gain, int mix) {
        if (tenths < 0 || tenths > 24 || gain < -95 || gain > 95) return false;
        return configure(centihz, 2.5, tenths / 10.0, degrees, gain, mix);
    }

private:
    bool configure(int centihz, double center_ms, double depth_ms, int degrees, int gain, int mix) {
        if (centihz < 1 || centihz > 500 ||
            degrees < 0 || degrees > 180 || mix < 0 || mix > 100) return false;
        history.assign(25 * rate / 1000 + 2, Frame{});
        cursor = phase = 0;
        speed = static_cast<std::size_t>(centihz);
        center = center_ms * rate / 1000.0;
        depth = depth_ms * rate / 1000.0;
        feedback = gain / 100.0f;
        offset = degrees * 3.141592653589793 / 180;
        wet = mix / 100.0f;
        return true;
    }

public:
    bool process(Frame* audio, std::size_t frames) noexcept {
        if (history.empty() || frames > capacity || (!audio && frames)) return false;
        for (std::size_t i = 0; i < frames; ++i)
            for (float x : audio[i])
                if (!(std::abs(x) <= 1)) return false;

        // Integer phase units avoid drift. Normalize the send to bound the loop for either sign.
        constexpr std::size_t cycle = 100 * rate;
        for (std::size_t i = 0; i < frames; ++i) {
            const double angle = 6.283185307179586 * phase / cycle;
            for (std::size_t ch = 0; ch < 2; ++ch) {
                const double delay = center + depth * std::sin(angle + ch * offset);
                const float voice = tap(history, cursor, ch, delay);
                const float dry = audio[i][ch];
                history[cursor][ch] = (1 - std::abs(feedback)) * dry + feedback * voice;
                audio[i][ch] = (1 - wet) * dry + wet * voice;
            }
            if (++cursor == history.size()) cursor = 0;
            phase = (phase + speed) % cycle;
        }
        return true;
    }
};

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
            Frame echo{};
            for (std::size_t ch = 0; ch < 2; ++ch)
                echo[ch] = tap(history, cursor, ch, delay);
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

// A normalized first-order all-pass lattice rotates the input and stored
// sample together. Each stage preserves their combined energy during sweeps.
class Phaser {
    struct Channel {
        std::array<double, 8> state{};
        double previous = 0;
    };
    std::array<Channel, 2> channels{};
    unsigned phase = 0, speed = 0;
    int stages = 0;
    double octaves = 0, offset = 0, feedback = 0, wet = 0;

public:
    bool prepare(int count, int centihz, int semitones, int degrees, int gain, int mix) {
        if (count < 2 || count > 8 || count % 2 || centihz < 1 || centihz > 500 ||
            semitones < 0 || semitones > 36 || degrees < 0 || degrees > 180 ||
            gain < -90 || gain > 90 || mix < 0 || mix > 100) return false;
        channels = {};
        phase = 0;
        stages = count;
        speed = static_cast<unsigned>(centihz);
        octaves = semitones / 12.0;
        offset = degrees * 3.141592653589793 / 180;
        feedback = gain / 100.0;
        wet = mix / 100.0;
        return true;
    }

    bool process(Frame* audio, std::size_t frames) noexcept {
        if (!stages || frames > capacity || (!audio && frames)) return false;
        for (std::size_t i = 0; i < frames; ++i)
            for (float x : audio[i])
                if (!(std::abs(x) <= 1)) return false;

        constexpr unsigned cycle = 100 * rate;
        constexpr double pi = 3.141592653589793;
        for (std::size_t i = 0; i < frames; ++i) {
            const double angle = 2 * pi * phase / cycle;
            for (std::size_t ch = 0; ch < 2; ++ch) {
                auto& channel = channels[ch];
                const double hz = 1000 * std::exp2(octaves * std::sin(angle + ch * offset));
                const double g = std::tan(pi * hz / rate);
                const double a = (g - 1) / (g + 1);
                const double b = std::sqrt(1 - a * a);
                const double dry = audio[i][ch];
                double x = (1 - std::abs(feedback)) * dry + feedback * channel.previous;
                for (int j = 0; j < stages; ++j) {
                    const double old = channel.state[j];
                    channel.state[j] = b * x - a * old;
                    x = a * x + b * old;
                }
                channel.previous = x;
                audio[i][ch] = static_cast<float>((1 - wet) * dry + wet * x);
            }
            phase = (phase + speed) % cycle;
        }
        return true;
    }
};

class LevelModulation {
    Period period{};
    std::uint64_t phase = 0;
    double depth = 0;
    bool pan = false, triangle = false;

public:
    bool prepare(bool panning, std::string_view shape, int amount, Period length) {
        if ((shape != "sine" && shape != "triangle") || amount < 0 || amount > 100 ||
            !length.denominator || length.numerator <= length.denominator) return false;
        period = length;
        phase = 0;
        depth = amount / 100.0;
        pan = panning;
        triangle = shape == "triangle";
        return true;
    }

    bool process(Frame* audio, std::size_t frames) noexcept {
        if (!period.numerator || frames > capacity || (!audio && frames)) return false;
        for (std::size_t i = 0; i < frames; ++i)
            for (float x : audio[i])
                if (!(std::abs(x) <= 1)) return false;

        // Advance by an exact fraction of a cycle, even for non-integral beat lengths.
        for (std::size_t i = 0; i < frames; ++i) {
            const double t = double(phase) / period.numerator;
            if (pan) {
                // Center first, then right. Preserve power for identical L/R input.
                const double wave = triangle ? (t < 0.25 ? 4*t : t < 0.75 ? 2 - 4*t : 4*t - 4)
                                             : std::sin(6.283185307179586 * t);
                audio[i][0] *= static_cast<float>(std::sqrt(1 - depth * wave));
                audio[i][1] *= static_cast<float>(std::sqrt(1 + depth * wave));
            } else {
                // Start at unity. Both channels reach 1 - depth half a cycle later.
                const double wave = triangle ? 4 * std::abs(t - 0.5) - 1 : std::cos(6.283185307179586 * t);
                const float gain = static_cast<float>(1 - depth * (1 - wave) * 0.5);
                for (float& x : audio[i]) x *= gain;
            }
            phase += period.denominator;
            if (phase >= period.numerator) phase -= period.numerator;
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

bool check_reverb() {
    for (auto mode : {Space::room, Space::hall, Space::plate}) {
        reverb_example::Reverb fx;
        Audio a(rate * 2);
        a[0][0] = 1;
        Audio b = a;
        if (!fx.prepare(mode, 10, 150, 6, 100, 100) || !run(fx, a, 37) ||
            !fx.prepare(mode, 10, 150, 6, 100, 100) || !run(fx, b, 512) || a != b) return false;
        for (std::size_t i = 0; i < 480; ++i)
            if (a[i] != Frame{}) return false;
        if (mode == Space::plate) {
            if (!(a[480][0] > a[480][1] && a[480][1] > 0)) return false;
        } else if (a[480] != Frame{0.32f, 0} || a[480 + 2 * (mode == Space::hall ? 197 : 73)][1] != 0.21f)
            return false;
    }
    return true;
}

bool check_modulation() {
    LevelModulation fx;
    for (bool pan : {false, true}) {
        for (auto shape : {"sine", "triangle"}) {
            Audio a(rate, Frame{0.5f, 0.5f}), b = a;
            const auto beat = note_period(120000, "1/4");
            if (!fx.prepare(pan, shape, 100, beat) || !run(fx, a, 37) ||
                !fx.prepare(pan, shape, 100, beat) || !run(fx, b, 512) || a != b) return false;
            if (a[0] != Frame{0.5f, 0.5f} || a[24000] != a[0]) return false;
            if (pan) {
                if (a[6000][0] != 0 || a[18000][1] != 0) return false;
                for (const auto& f : a)
                    if (std::abs(f[0]*f[0] + f[1]*f[1] - 0.5f) > 2e-7f) return false;
            } else if (a[12000] != Frame{} || a[6000] != Frame{0.25f, 0.25f}) return false;
        }
    }
    return true;
}

bool check_phaser() {
    Phaser fx;
    Audio impulse(rate);
    impulse[0][0] = 1;
    for (int count : {2, 4, 6, 8}) {
        Audio a = impulse, b = impulse;
        if (!fx.prepare(count, 500, 36, 180, 0, 100) || !run(fx, a, 37) ||
            !fx.prepare(count, 500, 36, 180, 0, 100) || !run(fx, b, 512) || a != b) return false;
        double energy = 0;
        for (const auto& frame : a) {
            if (frame[1] != 0) return false;
            energy += double(frame[0]) * frame[0];
        }
        if (!(std::abs(energy - 1) < 1e-6)) return false;
    }
    // Each stage shifts a 1 kHz sine by 90 degrees at the fixed 1 kHz setting.
    for (int count : {2, 4, 6, 8}) {
        Audio tone(rate);
        for (std::size_t i = 0; i < tone.size(); ++i)
            tone[i][0] = static_cast<float>(std::sin(6.283185307179586 * i / 48));
        if (!fx.prepare(count, 30, 0, 0, 0, 50) || !run(fx, tone, 256)) return false;
        double peak = 0;
        for (std::size_t i = 4800; i < tone.size(); ++i)
            peak = std::max(peak, std::abs(double(tone[i][0])));
        std::printf("Static phaser %d stages: 1 kHz peak %.9g\n", count, peak);
        if (!(std::abs(peak - (count % 4 == 0 ? 1 : 0)) < 1e-6)) return false;
    }
    return true;
}

bool check_flanger() {
    ModulatedDelay fx;
    for (int gain : {-95, 95}) {
        Audio a(rate * 2);
        for (std::size_t i = 0; i < a.size(); i += 79) a[i][0] = 1;
        Audio b = a;
        if (!fx.prepare_flanger(500, 24, 180, gain, 100) || !run(fx, a, 37) ||
            !fx.prepare_flanger(500, 24, 180, gain, 100) || !run(fx, b, 512) || a != b) return false;
        for (const auto& frame : a)
            if (frame[1] != 0 || !(std::abs(frame[0]) <= 1)) return false;
    }
    // At 120 frames the first 50/50 comb null is 200 Hz, the next peak is 400 Hz.
    Audio tones(rate);
    for (std::size_t i = 0; i < tones.size(); ++i) {
        const double angle = 6.283185307179586 * 200 * i / rate;
        tones[i] = {static_cast<float>(std::sin(angle)), static_cast<float>(std::sin(2 * angle))};
    }
    if (!fx.prepare_flanger(25, 0, 0, 0, 50) || !run(fx, tones, 256)) return false;
    double null_peak = 0, pass_peak = 0;
    for (std::size_t i = 120; i < tones.size(); ++i) {
        null_peak = std::max(null_peak, std::abs(double(tones[i][0])));
        pass_peak = std::max(pass_peak, std::abs(double(tones[i][1])));
    }
    std::printf("Static flanger peak: 200 Hz %.9g, 400 Hz %.9g\n", null_peak, pass_peak);
    return null_peak < 1e-6 && pass_peak > 0.999;
}

bool check_chorus() {
    Audio source(rate * 3);
    for (std::size_t i = 0; i < source.size(); i += 173) source[i][0] = 0.75f;
    Audio a = source, b = source;
    ModulatedDelay chorus;
    if (!chorus.prepare(500, 10, 180, 100) || !run(chorus, a, 37) ||
        !chorus.prepare(500, 10, 180, 100) || !run(chorus, b, 512) || a != b) return false;
    bool audible = false;
    for (const auto& frame : a) {
        if (frame[1] != 0 || !(std::abs(frame[0]) <= 0.75f)) return false;
        if (frame[0] > 0.25f) audible = true;
    }
    if (!audible || !chorus.prepare(1, 0, 0, 100) || !run(chorus, source, 256)) return false;
    for (std::size_t i = 0; i < source.size(); ++i)
        if (source[i][0] != (i >= 720 && (i - 720) % 173 == 0 ? 0.75f : 0.0f)) return false;
    return true;
}

// Identical input on both sides makes the effect of phase offset audible.
Audio chords() {
    constexpr int notes[][3] = {{57, 60, 64}, {53, 57, 60}, {55, 59, 62}, {52, 55, 60}};
    constexpr std::size_t length = rate * 3 / 2;
    Audio audio(length * 4);
    for (std::size_t i = 0; i < audio.size(); ++i) {
        const double t = double(i % length) / rate;
        const double envelope = std::clamp(std::min(t * 20, (1.45 - t) * 4), 0.0, 1.0);
        double sum = 0;
        for (int note : notes[i / length]) {
            const double angle = 6.283185307179586 * 440 * std::exp2((note - 69) / 12.0) * t;
            sum += std::sin(angle) + 0.35 * std::sin(2 * angle) + 0.15 * std::sin(3 * angle);
        }
        audio[i].fill(static_cast<float>(0.12 * envelope * sum));
    }
    return audio;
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

int save(const char* path, const Audio& audio) {
    try {
        write(path, audio);
    } catch (const wave_output::WaveError& e) {
        std::fprintf(stderr, "%s\n", e.message);
        return 3;
    }
    return 0;
}
} // namespace

int main(int argc, char** argv) {
    if (argc == 1)
        return check(Mode::stereo) && check(Mode::ping_pong) && check_tape() &&
               check_chorus() && check_flanger() && check_phaser() && check_modulation() && check_reverb() ? 0 : 1;
    if (argc < 3) return usage();
    const std::string_view name(argv[1]);
    const bool impulse = name.size() >= 3 && name.substr(name.size() - 3) == "-ir";
    const auto space = impulse ? name.substr(0, name.size() - 3) : name;
    if (space == "room" || space == "hall" || space == "plate") {
        if (argc != 3 && argc != 8) return usage();
        struct Defaults { Space mode; int pre_ms, decay_cs, cutoff_khz; };
        const auto preset = space == "plate" ? Defaults{Space::plate, 15, 220, 12}
                          : space == "hall" ? Defaults{Space::hall, 35, 300, 6}
                                            : Defaults{Space::room, 8, 90, 9};
        reverb_example::Reverb fx;
        const int decay = argc == 8 ? unsigned_setting(argv[4]) : preset.decay_cs;
        const bool ok = argc == 3
            ? fx.prepare(preset.mode, preset.pre_ms, decay, preset.cutoff_khz, 100, impulse ? 100 : 40)
            : fx.prepare(preset.mode, unsigned_setting(argv[3]), decay, unsigned_setting(argv[5]),
                         unsigned_setting(argv[6]), unsigned_setting(argv[7]));
        if (!ok) return usage();
        Audio audio = impulse ? Audio(1, Frame{0.5f, 0}) : phrase();
        // Keep the full source, then allow one nominal decay plus pre-delay margin.
        audio.resize((impulse ? 0 : 6 * rate) + decay * 480 + rate / 2);
        if (!run(fx, audio, 256)) return 1;
        return save(argv[2], audio);
    }
    if (name == "tremolo" || name == "auto-pan") {
        if (argc != 3 && argc != 6 && argc != 7) return usage();
        const bool pan = name == "auto-pan";
        Period period;
        if (argc == 7) {
            period = note_period(milli_bpm(argv[5]), argv[6]);
        } else {
            const int speed = argc == 3 ? (pan ? 50 : 400) : unsigned_setting(argv[5]);
            if (speed < 1) return usage();
            period = {100 * rate, static_cast<unsigned>(speed)};
        }
        LevelModulation fx;
        if (!fx.prepare(pan, argc == 3 ? "sine" : argv[3],
                        argc == 3 ? (pan ? 100 : 75) : unsigned_setting(argv[4]), period)) return usage();
        Audio audio = chords();
        if (!run(fx, audio, 256)) return 1;
        return save(argv[2], audio);
    }
    if (name == "phaser") {
        if (argc != 3 && argc != 9) return usage();
        Phaser fx;
        const bool ok = argc == 3 ? fx.prepare(4, 30, 24, 90, 25, 50)
            : fx.prepare(unsigned_setting(argv[3]), unsigned_setting(argv[4]), unsigned_setting(argv[5]),
                         unsigned_setting(argv[6]), feedback_setting(argv[7]), unsigned_setting(argv[8]));
        if (!ok) return usage();
        Audio audio = chords();
        if (!run(fx, audio, 256)) return 1;
        return save(argv[2], audio);
    }
    if (name == "chorus" || name == "flanger") {
        ModulatedDelay fx;
        if (name == "flanger") {
            if (argc != 3 && argc != 8) return usage();
            if (!(argc == 3 ? fx.prepare_flanger(25, 20, 90, 55, 50)
                            : fx.prepare_flanger(unsigned_setting(argv[3]), unsigned_setting(argv[4]),
                                                 unsigned_setting(argv[5]), feedback_setting(argv[6]),
                                                 unsigned_setting(argv[7])))) return usage();
        } else {
            if (argc != 3 && argc != 7) return usage();
            if (!(argc == 3 ? fx.prepare(40, 3, 90, 40)
                            : fx.prepare(unsigned_setting(argv[3]), unsigned_setting(argv[4]),
                                         unsigned_setting(argv[5]), unsigned_setting(argv[6])))) return usage();
        }
        Audio audio = chords();
        if (!run(fx, audio, 256)) return 1;
        return save(argv[2], audio);
    }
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
        if (!tape.prepare(left, argc == 7 ? unsigned_setting(argv[5]) : 50,
                          argc == 7 ? unsigned_setting(argv[6]) : 50)) return usage();
        if (!run(tape, audio, 256)) return 1;
    } else if (name != "dry") {
        Echo echo;
        if (!echo.prepare(ping ? Mode::ping_pong : Mode::stereo, left, right,
                          0.5f, 0.5f) || !run(echo, audio, 256)) return 1;
    }
    return save(argv[2], audio);
}
