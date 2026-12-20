// SPDX-License-Identifier: MIT
// Windows x64 diagnostic for the installed Portable DSP headers.
// clang++ -O2 -std=c++17 -I<prefix>/include examples/probe_meter_cost.cpp -o probe.exe
#define NOMINMAX
#include <windows.h>
#include <portable_dsp/loudness_meter.hpp>
#include <algorithm>
#include <chrono>
#include <cmath>
#include <cstdio>
#include <stdexcept>
#include <vector>

namespace {
using Meter = portable_dsp::LoudnessMeter;
using Clock = std::chrono::steady_clock;
constexpr unsigned trials = 2048;
struct Sample { double us; ULONG64 cycles; };

void run(unsigned hz, unsigned channels, unsigned block, unsigned kind) {
    const unsigned warm = (4*hz+block-1)/block;
    const unsigned total = (trials+warm)*block;
    std::vector<float> input(total*channels);
    for (unsigned n=0; n<total; ++n) {
        float x = kind == 0 ? float(.5*std::sin(6.283185307179586*997*n/hz)) :
                  kind == 1 && n == 0 ? .5f : 0.f;
        input[n*channels] = x;
        if (channels==2) input[n*channels+1] = -.5f*x;
    }
    Meter meter;
    if (!meter.reset(hz,channels,total)) throw std::runtime_error("reset");
    std::vector<Sample> samples(trials);
    const auto thread = GetCurrentThread();
    double checksum = 0;
    for (unsigned i=0; i<warm+trials; ++i) {
        ULONG64 before{}, after{};
        if (!QueryThreadCycleTime(thread,&before)) throw std::runtime_error("cycle start");
        const auto start = Clock::now();
        if (!meter.push(input.data()+i*block*channels,block)) throw std::runtime_error("push");
        auto reading = meter.read_live();
        const auto stop = Clock::now();
        if (!QueryThreadCycleTime(thread,&after) || after < before) throw std::runtime_error("cycle end");
        if (!reading || reading->frames != (i+1)*block || reading->integrated_lufs)
            throw std::runtime_error("history");
        if (i<warm) continue;
        checksum += reading->true_peak + reading->momentary_lufs.value_or(0) +
                    reading->short_term_lufs.value_or(0) + reading->max_momentary_lufs.value_or(0);
        samples[i-warm] = {std::chrono::duration<double,std::micro>(stop-start).count(),after-before};
    }
    if (!std::isfinite(checksum) || (kind==2) != (checksum==0)) throw std::runtime_error("reading");
    std::vector<ULONG64> cycles;
    for (auto s:samples) cycles.push_back(s.cycles);
    std::sort(cycles.begin(),cycles.end());
    const auto median = cycles[trials/2];
    if (!median) throw std::runtime_error("unavailable thread cycle counter");
    unsigned late=0, lateLow=0;
    for (auto s:samples) if (s.us>1e6*block/hz) {
        ++late;
        if (s.cycles<=2*median) ++lateLow;
    }
    std::sort(samples.begin(),samples.end(),[](auto a,auto b){return a.us<b.us;});
    std::printf("%u,%u,%u,%s,%u,%.3f,%.3f,%.3f,%llu,%llu,%u,%u,%.17g\n",
                hz,channels,block,kind==0?"tone":kind==1?"after_hit":"silence",trials,
                samples[trials/2].us,samples[trials*99/100].us,samples.back().us,
                (unsigned long long)median,(unsigned long long)cycles[trials*99/100],
                late,lateLow,checksum);
}
}

int main() try {
    std::puts("hz,channels,frames,signal,trials,median_us,p99_us,max_us,median_cycles,p99_cycles,late,late_within_2x_median_cycles,checksum");
    for (auto hz:{44100u,48000u})
        for (auto channels:{1u,2u})
            for (auto block:{64u,256u})
                for (unsigned kind=0;kind<3;++kind) run(hz,channels,block,kind);
    return 0;
} catch (const std::exception& e) {
    std::fprintf(stderr,"%s\n",e.what());
    return 1;
}
