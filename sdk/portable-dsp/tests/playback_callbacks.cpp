// SPDX-License-Identifier: MIT
// Keep the two measured callback paths isolated from setup, logging and clocks.
#include <portable_dsp/gain.hpp>
#include <portable_dsp/loudness_meter.hpp>

using namespace portable_dsp;
bool gain_callback(GainSmoother& gain, float* audio, std::size_t frames,
                   const GainRampEvent* events, std::size_t count) noexcept {
    return gain.process(audio, frames, 2, events, count);
}
bool meter_callback(LoudnessMeter& meter, const float* audio, std::size_t frames,
                    LoudnessMeter::Reading& result) noexcept {
    if (!meter.push(audio, frames)) return false;
    const auto live = meter.read_live();
    if (!live) return false;
    result = *live;
    return true;
}
