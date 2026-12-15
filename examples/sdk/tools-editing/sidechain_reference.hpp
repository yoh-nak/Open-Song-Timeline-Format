// SPDX-License-Identifier: MIT
#pragma once

#include <array>
#include <cmath>

namespace ostf_adoption_example {

// Scalar implementation of the 48 kHz, -18 dBFS, 4:1 adoption fixture.
class SidechainReference {
public:
    void reset() noexcept { envelope_ = 0.0; }

    std::array<float, 2> process(float left, float right, float detector) noexcept {
        const double peak = std::abs(static_cast<double>(detector));
        if (peak >= envelope_) {
            envelope_ = peak;
        } else {
            envelope_ += (peak - envelope_) * release_step_;
        }
        const double gain = envelope_ <= threshold_
            ? 1.0
            : std::pow(threshold_ / envelope_, 0.75);
        return {static_cast<float>(left * gain), static_cast<float>(right * gain)};
    }

private:
    const double threshold_ = std::pow(10.0, -18.0 / 20.0);
    const double release_step_ = -std::expm1(-1.0 / 2400.0);
    double envelope_ = 0.0;
};

} // namespace ostf_adoption_example
