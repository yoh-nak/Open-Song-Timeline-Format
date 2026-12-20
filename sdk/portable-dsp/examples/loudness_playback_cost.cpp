// SPDX-License-Identifier: MIT
// Standalone timing probe. No audio device, scheduler tuning or DAW assumptions.
#include <portable_dsp/loudness_meter.hpp>
#include <algorithm>
#include <chrono>
#include <cmath>
#include <cstdio>
#include <vector>

namespace {
using Clock = std::chrono::steady_clock;
using Meter = portable_dsp::LoudnessMeter;

bool measure(unsigned hz, unsigned channels, unsigned block) {
    // Warm up past the first complete 3 s window, then time 4096 full blocks.
    constexpr unsigned trials = 4096;
    const unsigned warm = (3*hz + block - 1)/block;
    const unsigned total = (warm + trials)*block;
    Meter meter;
    if (!meter.reset(hz, channels, total)) return false;
    std::vector<float> input(total*channels);
    std::vector<double> elapsed(trials);
    for (unsigned i = 0; i < total; ++i) {
        const double t = static_cast<double>(i)/hz;
        input[i*channels] = static_cast<float>(0.6*std::sin(6.283185307179586*997*t));
        if (channels == 2) input[i*channels+1] = static_cast<float>(0.2*std::sin(6.283185307179586*211*t));
    }
    double checksum = 0;
    for (unsigned i = 0; i < warm + trials; ++i) {
        const auto* pcm = input.data() + i*block*channels;
        const auto start = Clock::now();
        if (!meter.push(pcm, block)) return false;
        const auto r = meter.read_live();
        const auto end = Clock::now();
        if (!r || r->frames != (i+1)*block || r->integrated_lufs) return false;
        if (i < warm) continue;
        if (!r->momentary_lufs || !r->short_term_lufs || !r->true_peak_dbtp ||
            !r->max_momentary_lufs || !r->max_short_term_lufs) return false;
        checksum += *r->momentary_lufs + *r->short_term_lufs + *r->true_peak_dbtp
                  + *r->max_momentary_lufs + *r->max_short_term_lufs + r->sample_peak;
        elapsed[i-warm] = std::chrono::duration<double, std::micro>(end-start).count();
    }
    if (!std::isfinite(checksum) || meter.progress()->processed_end != total) return false;
    std::sort(elapsed.begin(), elapsed.end());
    const double interval = 1e6*block/hz;
    const auto late = elapsed.end() - std::upper_bound(elapsed.begin(), elapsed.end(), interval);
    const double p99 = elapsed[(99*trials+99)/100-1];
    std::printf("%u,%u,%u,%u,%.3f,%.3f,%.3f,%.3f,%.4f,%u,%.6f\n",
                hz, channels, block, trials, interval, elapsed[trials/2-1], p99,
                elapsed.back(), 100*p99/interval, static_cast<unsigned>(late), checksum);
    return true;
}
} // namespace

int main() {
    std::puts("rate_hz,channels,block_frames,trials,interval_us,p50_us,p99_us,max_us,p99_percent,over_interval,checksum");
    for (unsigned hz : {44100u, 48000u})
        for (unsigned channels : {1u, 2u})
            for (unsigned block : {32u, 64u, 128u, 256u, 512u})
                if (!measure(hz, channels, block)) return 1;
}
