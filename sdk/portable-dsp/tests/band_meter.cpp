// SPDX-License-Identifier: MIT
#include <portable_dsp/band_meter.hpp>
#include <cstdio>

using namespace portable_dsp;
using Source = BandMeter::Source;
#define CHECK(x) do { if (!(x)) { std::fprintf(stderr, "failure at line %d: %s\n", __LINE__, #x); return 1; } } while (false)

int main() {
    BandMeter meter;
    BandMeter::Reading out;
    SpectrumAnalyzer::Frame f;
    StereoAnalyzer::Frame pair;
    f.bin_hz = 25; // 25600 Hz, exactly 10 ms between windows
    auto at = [&](std::uint64_t start) {
        f.start_frame = start;
        f.end_frame_exclusive = start + 1024;
    };
    at(73);
    CHECK(!meter.push(f, out));
    CHECK(!meter.reset(0, Source::mono, 0, 1));
    CHECK(!meter.reset(25600, Source::mono, 3, 3));
    CHECK(!meter.reset(25600, Source::mono, 3, 514));
    CHECK(!meter.reset(25600, Source::mono, 0, 513, NAN));
    CHECK(!meter.reset(25600, Source::mono, 0, 513, 0, -1));
    CHECK(!meter.reset(25600, Source::mono, 0, 513, 0, 0, 60001));
    CHECK(meter.reset(25600, Source::mono, 3, 5, 10, 20, 20));
    f.power[2] = f.power[5] = 100;
    CHECK(meter.push(f, out) && out.rms == 0);
    at(329);
    f.power[3] = 0.25;
    f.power[4] = 0.75;
    CHECK(meter.push(f, out) && out.rms == 1 && out.held_rms == 1);
    const double up = 1 - std::exp(-1.0);
    CHECK(std::abs(out.smoothed_rms - std::sqrt(up)) < 1e-12);
    CHECK(!meter.push(f, out)); // duplicate
    CHECK(!meter.reset(0, Source::side, 0, 1));
    at(841);
    CHECK(!meter.push(f, out)); // gap
    at(585);
    f.bin_hz = 46.875;
    CHECK(!meter.push(f, out));
    f.bin_hz = 25;
    f.power[3] = 0;
    for (double invalid : {-1.0, static_cast<double>(NAN), static_cast<double>(INFINITY)}) {
        f.power[4] = invalid;
        CHECK(!meter.push(f, out) && out.start_frame == 329 && out.held_rms == 1);
    }
    f.power[4] = 0;
    CHECK(meter.push(f, out) && out.rms == 0 && out.held_rms == 1 && out.peak_start_frame == 329);
    CHECK(std::abs(out.smoothed_rms - std::sqrt(up * std::exp(-0.5))) < 1e-12);
    at(841);
    CHECK(meter.push(f, out) && out.held_rms == 0 && out.peak_start_frame == 841);

    // Hold 12 ms at 44.1 kHz: two hops are short, three are enough.
    CHECK(meter.reset(44100, Source::mono, 512, 513, 0, 0, 12));
    f.bin_hz = 44100.0 / 1024;
    for (int i = 0; i < 5; ++i) {
        at(UINT64_MAX - 2048 + 256*i);
        f.power[512] = i < 2 ? 1 : 0;
        CHECK(meter.push(f, out) && out.smoothed_rms == out.rms);
        CHECK(out.held_rms == (i < 4 ? 1 : 0));
    }
    CHECK(out.end_frame_exclusive == UINT64_MAX);

    StereoAnalyzer analyzer;
    CHECK(analyzer.reset(48000));
    for (int i = 0; i < 1024; ++i) {
        const double phase = 6.2831853071795864769 * i / 1024;
        const double mid = 0.5 * std::sin(16 * phase), side = 0.25 * std::cos(64 * phase);
        const auto status = analyzer.push(static_cast<float>(mid+side), static_cast<float>(mid-side), pair);
        CHECK(status == (i == 1023 ? StereoAnalyzer::Status::ready : StereoAnalyzer::Status::collecting));
    }
    CHECK(!meter.push(pair, out));
    for (auto source : {Source::mid, Source::side, Source::stereo}) {
        CHECK(meter.reset(48000, source, 0, 513, 0, 0, 0));
        CHECK(!meter.push(f, out));
        CHECK(meter.push(pair, out));
        const double expected = source == Source::mid ? 0.125 : source == Source::side ? 0.03125 : 0.15625;
        CHECK(std::abs(out.rms * out.rms - expected) < 1e-8);
        CHECK(out.rms == out.smoothed_rms && out.rms == out.held_rms);
    }
    CHECK(meter.reset(48000, Source::side, 63, 66));
    CHECK(meter.push(pair, out) && std::abs(out.rms - std::sqrt(0.03125)) < 1e-7);
    CHECK(meter.reset(48000, Source::side, 63, 66, 0, 0, 0));
    CHECK(meter.push(pair, out) && out.held_rms > 0);
    pair.start_frame += 256;
    pair.end_frame_exclusive += 256;
    for (auto& bin : pair.spectrum) bin.side_power = 0;
    CHECK(meter.push(pair, out) && out.rms == 0 && out.held_rms == 0 && out.smoothed_rms == 0);
    pair.start_frame += 256;
    pair.end_frame_exclusive += 256;
    pair.spectrum[65].side_power = NAN;
    CHECK(!meter.push(pair, out) && out.start_frame == 256);
    std::puts("Band boundaries, smoothing, hold, rollback, clock limits and stereo energy passed");
}
