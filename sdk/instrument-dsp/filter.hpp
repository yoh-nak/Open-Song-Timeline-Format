#pragma once
#include <cmath>

namespace instrument {
enum class FilterMode { bypass, lowPass, bandPass, highPass };
struct FilterSettings {
    FilterMode mode{FilterMode::bypass};
    double frequencyHz{1000};
    double q{0.7071067811865476};
};

namespace detail {
// Two integrators with trapezoidal integration. One state per mono part.
class PartFilter {
    FilterSettings settings{};
    double a1{}, a2{}, a3{}, damping{}, s1{}, s2{};
public:
    FilterSettings configuration() const noexcept { return settings; }
    bool configure(double rate, FilterSettings next) noexcept {
        switch (next.mode) {
        case FilterMode::bypass:
            settings = {};
            reset();
            return true;
        case FilterMode::lowPass:
        case FilterMode::bandPass:
        case FilterMode::highPass:
            break;
        default:
            return false;
        }
        if (!(next.frequencyHz >= 20 && next.frequencyHz <= .45 * rate &&
              next.q >= .25 && next.q <= 12)) return false;
        const double g = std::tan(3.141592653589793 * next.frequencyHz / rate);
        damping = 1 / next.q;
        a1 = 1 / (1 + g * (g + damping));
        a2 = g * a1;
        a3 = g * a2;
        settings = next;
        reset();
        return true;
    }
    bool prepare(double rate) noexcept { return configure(rate, settings); }
    void reset() noexcept { s1 = s2 = 0; }

    double process(double x) noexcept {
        if (settings.mode == FilterMode::bypass) return x;
        const double v = x - s2;
        const double band = a1 * s1 + a2 * v;
        const double low = s2 + a2 * s1 + a3 * v;
        s1 = 2 * band - s1;
        s2 = 2 * low - s2;
        if (std::abs(s1) < 1e-24 && std::abs(s2) < 1e-24) reset();
        if (settings.mode == FilterMode::lowPass) return low;
        if (settings.mode == FilterMode::bandPass) return damping * band;
        return x - damping * band - low;
    }
};
} // namespace detail
} // namespace instrument
