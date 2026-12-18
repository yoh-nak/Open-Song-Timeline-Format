#pragma once
#include <cmath>
#include <cstdint>

namespace instrument {
struct Adsr {
    double attackMs, decayMs, sustain, releaseMs;

    bool valid() const noexcept {
        return attackMs >= 0 && attackMs <= 30000 &&
               decayMs >= 0 && decayMs <= 30000 &&
               sustain >= 0 && sustain <= 1 &&
               releaseMs >= 0 && releaseMs <= 30000;
    }
};

namespace detail {
// Segment endpoints are reached after exactly N samples. Zero-length
// segments are resolved before the next sample is read.
class Envelope {
    enum class Stage { attack, decay, hold, release, done };
    Stage stage{Stage::done};
    double level{}, step{}, sustain{};
    std::uint32_t remaining{}, decayFrames{}, releaseFrames{};

    void hold() noexcept {
        level = sustain;
        stage = level > 0 ? Stage::hold : Stage::done;
    }
    void decay() noexcept {
        level = 1;
        if (!decayFrames) return hold();
        stage = Stage::decay;
        remaining = decayFrames;
        step = (sustain - 1) / remaining;
    }
public:
    void start(double rate, Adsr shape) noexcept {
        const auto frames = [rate](double ms) {
            return static_cast<std::uint32_t>(std::round(rate * ms / 1000));
        };
        sustain = shape.sustain;
        decayFrames = frames(shape.decayMs);
        releaseFrames = frames(shape.releaseMs);
        remaining = frames(shape.attackMs);
        if (!remaining) return decay();
        stage = Stage::attack;
        level = 0;
        step = 1.0 / remaining;
    }
    void release() noexcept {
        if (stage == Stage::release || done()) return;
        if (!releaseFrames || level <= 0) {
            level = 0;
            stage = Stage::done;
            return;
        }
        stage = Stage::release;
        remaining = releaseFrames;
        step = -level / remaining;
    }
    bool done() const noexcept { return stage == Stage::done; }
    double next() noexcept {
        const double sample = level;
        if (stage == Stage::hold || done()) return sample;
        level += step;
        if (--remaining == 0) {
            if (stage == Stage::attack) decay();
            else if (stage == Stage::decay) hold();
            else {
                level = 0;
                stage = Stage::done;
            }
        }
        return sample;
    }
};
} // namespace detail
} // namespace instrument
