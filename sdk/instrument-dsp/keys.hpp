#pragma once
#include "envelope.hpp"
#include "filter.hpp"
#include <array>
#include <cmath>
#include <cstddef>
#include <cstdint>

namespace instrument {
struct Vibrato {
    double hz{5}, maxCents{50};
    bool valid() const noexcept {
        return hz >= .1 && hz <= 12 && maxCents >= 0 && maxCents <= 100;
    }
};

struct Portamento {
    bool enabled{};
    double milliseconds{100};
    bool valid() const noexcept { return milliseconds >= 0 && milliseconds <= 5000; }
};

class Keys {
    friend class SharedSetup;
    friend class StateTransfer;
    friend class SharedKeys;
    static constexpr double tau = 6.283185307179586;
    // Roll off upper partials before the existing cutoff. The fundamental
    // keeps its original range even under extreme pitch bends.
    static double bandGain(double increment) noexcept {
        if (increment <= tau*.46) return 1;
        const double x = (tau*.48-increment)/(tau*.02);
        // Integrate a smoothstep over each outer fifth. A constant slope
        // in the middle limits gain jumps for sparse wheel messages.
        const double edge = x < .5 ? x : 1-x;
        if (edge >= .2) return (x-.1)*1.25;
        const double u = edge*5;
        const double gain = .25*u*u*u*(1-.5*u);
        return x < .5 ? gain : 1-gain;
    }
    struct Partial {
        double phase{}, step{}, gain{}, decay{};
        void advance(double increment) noexcept {
            phase += increment;
            if (phase >= tau) {
                phase -= tau;
                // Below two periods, fmod is exactly one subtraction.
                if (phase >= tau)
                    phase = phase < 2*tau ? phase-tau : std::fmod(phase,tau);
            }
        }
    };
    struct Voice {
        std::array<Partial, 6> tones{};
        double attack{}, tail{1};
        std::size_t track{}, glideLeft{};
        double glide{1}, glideStep{1};
        bool sounded{};
        bool active{}, released{}, pending{}, bound{};
        // Keep the counters in the two padding gaps of the x64 voice.
        // Each overtone can re-enter independently on consecutive bends.
        std::uint8_t lower[3]{};
        std::uint32_t id{};
        bool custom{};
        std::uint8_t upper[2]{};
        bool guardUsed{};

        static constexpr std::uint8_t ramp = 16;
        double overtoneGain(std::size_t index, double increment) noexcept {
            auto& left = index < 3 ? lower[index] : upper[index-3];
            if (increment >= tau*.48) {
                left = ramp;
                return 0;
            }
            const double target = bandGain(increment);
            if (!left) return target;
            // Gradual crossings already have a frequency taper.
            if (left == ramp && increment > tau*.46) {
                left = 0;
                return target;
            }
            const double x = (ramp-left)/double(ramp);
            --left;
            return target*x*x*(3-2*x);
        }
        // The third partial and all higher ones are above the cutoff.
        // Preserve their phase (direct mode), natural decay and re-entry.
        double renderHigh(double ratio) noexcept {
            auto& base = tones[0];
            auto& second = tones[1];
            const double step = base.step*ratio;
            const double wave = base.gain >= 1e-12 && step < tau*.48 ? std::sin(base.phase) : 0;
            double sample = wave*base.gain;
            if (second.gain >= 1e-12) {
                const double gain = overtoneGain(0, second.step*ratio);
                if (gain) {
#ifdef INSTRUMENT_KEYS_FAST_SINE
                    const double harmonic = (2*std::cos(base.phase))*wave;
#else
                    const double harmonic = std::sin(second.phase);
#endif
                    sample += harmonic*second.gain*gain;
                }
            }
            lower[1] = lower[2] = upper[0] = upper[1] = ramp;
            base.advance(step);
            base.gain *= base.decay;
            for (std::size_t i=1; i<tones.size(); ++i) {
                auto& t = tones[i];
                if (t.gain < 1e-12) break;
#ifndef INSTRUMENT_KEYS_FAST_SINE
                t.advance(t.step*ratio);
#endif
                t.gain *= t.decay;
            }
            return sample;
        }
        detail::Envelope envelope;
        void release() noexcept {
            pending = false;
            released = true;
            if (custom) {
                envelope.release();
                if (envelope.done()) active = false;
            }
        }
    };
    std::array<Voice, 16> voices{};
    struct Fade {
        Voice voice{};
        std::size_t remaining{};
    };
    std::array<Fade,4> fades{};
    std::size_t fadeFrames{};
    bool reuseReleased{};
    bool pedal{}, custom{}, glideEnabled{};
    double glideMs{100};
    Adsr shape{};
    detail::PartFilter filter;
    double rate{}, attackStep{}, releaseFactor{};
    double pitchRatio{1};
    int bendValue{8192}, bendSemitones{2}, bendCents{};
    double vibratoHz{5}, maxCents{50}, lfoPhase{}, lfoStep{};
    int wheel{};
    double cents{}, targetCents{}, centsStep{};
    std::size_t rampLeft{};

    void updateDepth() noexcept {
        const double target = maxCents*wheel/127.;
        if (target == targetCents) return;
        targetCents = target;
        rampLeft = static_cast<std::size_t>(std::round(rate*.005));
        centsStep = (targetCents-cents)/static_cast<double>(rampLeft);
    }
    double nextRatio() noexcept {
        if (rampLeft) cents = --rampLeft ? cents+centsStep : targetCents;
        double ratio = pitchRatio;
        if (cents != 0) ratio *= std::exp2(cents*std::sin(lfoPhase)/1200.);
        lfoPhase += lfoStep;
        if (lfoPhase >= tau) lfoPhase -= tau;
        return ratio;
    }
public:
    bool prepare(double hz) noexcept {
        if (!std::isfinite(hz) || hz < 32000 || hz > 192000) return false;
        if (!filter.prepare(hz)) return false;
        rate = hz;
        lfoStep = tau*vibratoHz/rate;
        attackStep = 1.0 / (rate * .004);
        releaseFactor = std::exp(-1.0 / (rate * .055));
        reset();
        return true;
    }
    void reset() noexcept {
        voices = {};
        fades = {};
        reuseReleased = false;
        fadeFrames = static_cast<std::size_t>(std::round(rate*.005));
        pedal = false;
        glideEnabled = false;
        glideMs = 100;
        bendValue = 8192;
        bendSemitones = 2;
        bendCents = 0;
        pitchRatio = 1;
        filter.reset();
        wheel = 0;
        lfoPhase = cents = targetCents = centsStep = 0;
        rampLeft = 0;
    }

    // Changes affect future attacks only.
    bool setPortamento(bool enabled, double milliseconds) noexcept {
        if (!rate || !Portamento{enabled,milliseconds}.valid()) return false;
        glideEnabled = enabled;
        glideMs = milliseconds;
        return true;
    }

    bool setVibrato(double hz, double depthCents) noexcept {
        if (!Vibrato{hz,depthCents}.valid()) return false;
        vibratoHz = hz;
        maxCents = depthCents;
        if (rate) lfoStep = tau*hz/rate;
        return true;
    }
    bool setModulation(int value) noexcept {
        if (!rate || value < 0 || value > 127) return false;
        wheel = value;
        return true;
    }

    // Re-evaluate the current wheel immediately, without restarting the voice.
    bool setPitchBendRange(int semitones, int fineCents = 0) noexcept {
        if (semitones < 0 || semitones > 127 || fineCents < 0 || fineCents > 99) return false;
        bendSemitones = semitones;
        bendCents = fineCents;
        return setPitchBend(bendValue);
    }
    bool setPitchBend(int value) noexcept {
        if (value < 0 || value > 16383) return false;
        const double normalized = (value-8192) / (value < 8192 ? 8192.0 : 8191.0);
        bendValue = value;
        const int range = bendSemitones*100 + bendCents;
        // Preserve rounding of the original two-semitone path.
        pitchRatio = std::exp2(range == 200 ? normalized / 6.0 : normalized * range / 1200.0);
        return true;
    }

    // Shared by the voices of this instance. Configure between phrases.
    bool setFilter(FilterSettings settings) noexcept {
        return rate > 0 && filter.configure(rate, settings);
    }

    // Changes apply only to new notes, including after reset/prepare.
    bool setAdsr(Adsr value) noexcept {
        if (!value.valid()) return false;
        shape = value;
        custom = true;
        return true;
    }
    void useDefaultEnvelope() noexcept { custom = false; }

    // IDs identify key presses, independent of pitch and physical slot.
    bool noteOn(std::uint32_t id, int key, double velocity, double brightness) noexcept {
        return noteOnTrack(0,id,key,velocity,brightness);
    }
private:
    // Transport release bypasses sustain for this track only.
    void releaseTrack(std::size_t track) noexcept {
        for (auto& v : voices) {
            if (!v.active || v.track != track || v.released) continue;
            v.bound = false;
            v.release();
        }
    }
    bool noteOnTrack(std::size_t track, std::uint32_t id, int key, double velocity,
                     double brightness) noexcept {
        auto freeSlot = voices.size();
        for (std::size_t i = 0; i < voices.size(); ++i) {
            const auto& v = voices[i];
            if (v.active && v.bound && v.id == id) return false;
            if (!v.active && freeSlot == voices.size()) freeSlot = i;
        }
        if (freeSlot == voices.size() && reuseReleased) {
            // Only a released voice owned by the requesting track is eligible.
            // SharedKeys stages the whole block, including the fade slots.
            for (std::size_t i=0; i<voices.size(); ++i) {
                auto& old = voices[i];
                if (old.track != track || !old.released) continue;
                for (auto& fade : fades) {
                    if (fade.remaining) continue;
                    fade = {old,fadeFrames};
                    old.active = false;
                    freeSlot = i;
                    break;
                }
                break;
            }
        }
        if (!startOnTrack(track,freeSlot,key,velocity,brightness)) return false;
        voices[freeSlot].bound = true;
        voices[freeSlot].id = id;
        return true;
    }
public:
    bool noteOff(std::uint32_t id) noexcept {
        for (std::size_t i = 0; i < voices.size(); ++i) {
            const auto& v = voices[i];
            if (v.active && v.bound && v.id == id) return stop(i);
        }
        return false;
    }
    void setSustain(bool down) noexcept {
        pedal = down;
        if (!down) {
            for (auto& v : voices) {
                if (!v.pending) continue;
                v.release();
            }
        }
    }

    // A slot remains occupied through release. Never cut another note.
    bool start(std::size_t slot, int key, double velocity, double brightness) noexcept {
        return startOnTrack(0,slot,key,velocity,brightness);
    }
private:
    bool startOnTrack(std::size_t track, std::size_t slot, int key, double velocity,
                      double brightness) noexcept {
        if (!rate || slot >= voices.size() || voices[slot].active ||
            key < 0 || key > 127 || !(velocity > 0 && velocity <= 1) ||
            !(brightness >= 0 && brightness <= 1)) return false;
        auto& v = voices[slot];
        v = {};
        v.active = true;
        v.track = track;
        v.custom = custom;
        if (custom) {
            v.envelope.start(rate, shape);
            if (v.envelope.done()) v.active = false;
        }
        const double f = 440 * std::exp2((key - 69) / 12.0);
        if (glideEnabled && glideMs > 0) {
            // A chord has no unique source. Ignore simultaneous attacks and pedal tails.
            const Voice* source = nullptr;
            for (const auto& prior : voices) {
                if (!prior.active || !prior.sounded || prior.track != track ||
                    prior.released || prior.pending) continue;
                if (source) { source = nullptr; break; }
                source = &prior;
            }
            const auto frames = static_cast<std::size_t>(std::round(rate*glideMs/1000));
            if (source && frames) {
                v.glideLeft = frames;
                v.glide = (source->tones[0].step / (tau*f/rate))*source->glide;
                v.glideStep = std::pow(1.0/v.glide,1.0/static_cast<double>(frames));
            }
        }
        constexpr double weights[] = {1, .48, .32, .16, .10, .07};
        for (std::size_t i = 0; i < v.tones.size(); ++i) {
            const double harmonic = double(i + 1);
            // A later range change can bring any of the six partials into band.
            auto& t = v.tones[i];
            t.step = tau * harmonic * f / rate;
            t.gain = .17 * velocity * weights[i] * (i ? velocity * brightness : 1);
            t.decay = std::exp(-harmonic * harmonic / (rate * 1.65));
        }
        return true;
    }
public:
    bool stop(std::size_t slot) noexcept {
        if (slot >= voices.size() || !voices[slot].active) return false;
        auto& v = voices[slot];
        v.bound = false;
        if (!v.released) {
            if (pedal) v.pending = true;
            else v.release();
        }
        return true;
    }
    bool render(float* out, std::size_t frames) noexcept {
        if (!rate || !out) return false;
        // Evaluate the final wheel and preset once per nonempty span. An
        // intermediate target at the same frame must not restart a ramp.
        if (frames) updateDepth();
        for (std::size_t n = 0; n < frames; ++n) {
            const double ratio = nextRatio();
            double mix = 0;
            auto renderVoice = [&](Voice& v) {
                v.sounded = true;
                const double voiceRatio = ratio*v.glide;
                if (v.glideLeft) v.glide = --v.glideLeft ? v.glide*v.glideStep : 1.0;
                double sample = 0;
                // Most notes never reach the guard band. After the first
                // crossing, keep checking until voice reuse so a re-entry
                // ramp cannot be skipped by a second pitch change.
                if (v.tones.back().step*voiceRatio > tau*.46) v.guardUsed = true;
                if (v.tones[2].step*voiceRatio >= tau*.48) {
                    sample = v.renderHigh(voiceRatio);
                } else {
#ifdef INSTRUMENT_KEYS_FAST_SINE
                    // All six partials start in phase and share the pitch trajectory.
                    // sin((k+1)x) = 2 cos(x) sin(kx) - sin((k-1)x).
                    auto& base = v.tones[0];
                    const double step = base.step*voiceRatio;
                    const double twiceCos = 2*std::cos(base.phase);
                    double previous = 0, wave = std::sin(base.phase);
                    for (auto& t : v.tones) {
                        // Gains decrease with harmonic number. Keep decaying
                        // muted harmonics so a downward bend can bring them back.
                        if (t.gain < 1e-12) break;
                        const double increment = t.step*voiceRatio;
                        if (!v.guardUsed) sample += wave*t.gain;
                        else if (&t == &base) {
                            if (increment < tau*.48) sample += wave*t.gain;
                        } else {
                            const double gain = v.overtoneGain(&t - v.tones.data() - 1, increment);
                            if (gain) sample += wave*t.gain*gain;
                        }
                        t.gain *= t.decay;
                        const double next = twiceCos*wave-previous;
                        previous = wave;
                        wave = next;
                    }
                    base.advance(step);
#else
                    for (auto& t : v.tones) {
                        if (t.gain < 1e-12) continue;
                        const double increment = t.step * voiceRatio;
                        // Advance inaudible partials too, preserving phase on re-entry.
                        if (!v.guardUsed) sample += std::sin(t.phase)*t.gain;
                        else {
                            const double gain = &t == &v.tones[0] ? double(increment < tau*.48)
                                : v.overtoneGain(&t - v.tones.data() - 1, increment);
                            if (gain) sample += std::sin(t.phase)*t.gain*gain;
                        }
                        t.advance(increment);
                        t.gain *= t.decay;
                    }
#endif
                }
                if (v.custom) {
                    const double value = sample * v.envelope.next();
                    if (v.envelope.done() || v.tones[0].gain < 1e-8) v.active = false;
                    return value;
                }
                const double value = sample * v.attack * v.tail;
                if (v.attack < 1) v.attack = std::fmin(1., v.attack + attackStep);
                if (v.released) v.tail *= releaseFactor;
                if (v.tones[0].gain * v.tail < 1e-8) v.active = false;
                return value;
            };
            for (auto& v : voices)
                if (v.active) mix += renderVoice(v);
            for (auto& fade : fades) {
                if (!fade.remaining) continue;
                const double gain = static_cast<double>(fade.remaining)/static_cast<double>(fadeFrames);
                mix += renderVoice(fade.voice)*gain;
                --fade.remaining;
                if (!fade.voice.active) fade.remaining = 0;
            }
            out[n] = static_cast<float>(filter.process(mix));
        }
        return true;
    }
};
} // namespace instrument
