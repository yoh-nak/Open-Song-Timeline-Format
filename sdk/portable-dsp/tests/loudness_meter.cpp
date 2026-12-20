// SPDX-License-Identifier: MIT
#include <portable_dsp/loudness_meter.hpp>
#include <cstdio>
#include <initializer_list>

using Meter = portable_dsp::LoudnessMeter;
constexpr double tau = 6.2831853071795864769;
#define CHECK(x) do { if (!(x)) { std::fprintf(stderr, "failure at line %d: %s\n", __LINE__, #x); return 1; } } while (false)

int main() {
    static_assert(Meter::capabilities(44100, 2).playback == 31);
    static_assert(Meter::capabilities(48000, 1).offline == 127);
    static_assert(!Meter::capabilities(96000, 2).offline && !Meter::capabilities(44100, 3).playback);
    Meter meter;
    CHECK(!meter.progress() && !meter.read_live());
    // A hit followed by long silence must retain programme peaks, then
    // recover a quiet signal even at the lower end of normal binary32.
    for (unsigned rate : {44100u,48000u}) for (unsigned channels : {1u,2u}) {
        const unsigned quiet = rate*4/10;
        std::vector<float> gap(rate*8*channels);
        gap[0] = .5f;
        std::vector<float> signal(quiet*channels);
        for (unsigned i=0; i<quiet; ++i)
            signal[i*channels] = (i%2 ? -1.f : 1.f)*0x1p-120f;
        Meter fresh;
        CHECK(meter.reset(rate,channels,rate*8+quiet) && fresh.reset(rate,channels,quiet));
        CHECK(meter.push(gap.data(),rate*8));
        const auto silence = meter.read_live();
        CHECK(silence && !silence->momentary_lufs && !silence->short_term_lufs);
        CHECK(silence->sample_peak==.5 && silence->max_momentary_lufs);
        CHECK(fresh.push(signal.data(),quiet));
        for (unsigned n=0; n<quiet; n+=127)
            CHECK(meter.push(signal.data()+n*channels,std::min(127u,quiet-n)));
        const auto resumed = meter.read_live();
        CHECK(resumed && resumed->momentary_lufs && resumed->momentary_lufs==fresh.read_live()->momentary_lufs);
        CHECK(resumed->true_peak==silence->true_peak && meter.read()->integrated_lufs);
    }
    meter = Meter{};
    for (unsigned hz : {44100u, 48000u}) {
        const std::uint64_t start = (1ULL << 33) + 19;
        const auto size = hz*4;
        CHECK(meter.reset_selection(hz, 2, start, size));
        CHECK(!meter.read_live() && meter.progress()->processed_end == start);
        std::vector<float> data(2*size);
        for (unsigned i = 0; i < size; ++i)
            data[2*i+1] = static_cast<float>(0.25*std::sin(tau*997*i/hz));
        const auto prefix = 3*hz + hz/100 + 7;
        CHECK(meter.push(data.data(), prefix));
        CHECK(!meter.reset_selection(hz, 2, UINT64_MAX-1, 2));
        CHECK(!meter.push(data.data(), size-prefix+1));
        const float invalid[] = {0, NAN};
        CHECK(!meter.push(invalid, 1));
        const auto pos = *meter.progress();
        CHECK(pos.rate_hz == hz && pos.channels == 2 && pos.start_frame == start);
        CHECK(pos.limit_end == start+size && pos.processed_end == start+prefix);
        CHECK(pos.loudness_end == start+3*hz && pos.maxima_end == start+prefix-7);
        const auto live = *meter.read_live();
        const auto final = *meter.read();
        CHECK(!live.integrated_lufs && !live.gated_blocks && final.integrated_lufs);
        CHECK(live.momentary_lufs == final.momentary_lufs && live.short_term_lufs == final.short_term_lufs);
        CHECK(live.true_peak == final.true_peak && live.max_momentary_lufs == final.max_momentary_lufs);
        CHECK(meter.push(data.data()+2*prefix, size-prefix));
        CHECK(meter.progress()->processed_end == start+size);
        const auto split = *meter.read();
        CHECK(meter.reset(hz, 2, size) && meter.push(data.data(), size));
        CHECK(meter.progress()->start_frame == 0 && meter.read()->true_peak == split.true_peak);
        CHECK(meter.read()->integrated_lufs == split.integrated_lufs);
    }
    meter = Meter{};
    constexpr unsigned n = 48000 * 3;
    std::vector<float> mono(n), pair(2*n);
    for (unsigned i = 0; i < n; ++i) {
        mono[i] = static_cast<float>(std::sin(tau*997*i/48000));
        pair[2*i] = mono[i];
        pair[2*i+1] = -mono[i];
    }
    CHECK(!meter.read() && !meter.push(mono.data(), 1));
    CHECK(!meter.reset(32000, 1, n) && !meter.reset(48000, 3, n) && !meter.reset(48000, 1, 0));
    CHECK(meter.reset(48000, 1, n) && meter.push(mono.data(), n));
    auto ref = *meter.read();
    CHECK(ref.frames == n && ref.loudness_end_frame == n && ref.blocks == 27 && ref.gated_blocks == 27);
    CHECK(ref.integrated_lufs && std::abs(*ref.integrated_lufs + 3.01) < 0.02);
    CHECK(ref.short_term_lufs && std::abs(*ref.short_term_lufs + 3.01) < 0.02);
    CHECK(ref.momentary_lufs && std::abs(*ref.momentary_lufs + 3.01) < 0.03);
    CHECK(!meter.push(mono.data(), 1));

    CHECK(meter.reset(48000, 1, n));
    CHECK(meter.push(mono.data(), 19199));
    CHECK(!meter.read()->momentary_lufs && !meter.read()->integrated_lufs);
    CHECK(meter.push(mono.data()+19199, 1));
    CHECK(meter.read()->momentary_lufs && !meter.read()->short_term_lufs);
    for (unsigned i = 19200; i < n; i += 317) {
        CHECK(meter.push(mono.data()+i, std::min(317u, n-i)));
    }
    auto split = *meter.read();
    CHECK(split.max_momentary_lufs == ref.max_momentary_lufs && split.max_short_term_lufs == ref.max_short_term_lufs);
    CHECK(split.max_momentary_start_frame == ref.max_momentary_start_frame && split.max_short_term_start_frame == 0);
    CHECK(split.integrated_lufs == ref.integrated_lufs && split.true_peak == ref.true_peak);
    CHECK(split.short_term_lufs == ref.short_term_lufs && split.momentary_lufs == ref.momentary_lufs);

    CHECK(meter.reset(48000, 2, n));
    float broken[] = {1, 1, 0, NAN};
    CHECK(!meter.push(broken, 2) && !meter.read());
    CHECK(!meter.push(nullptr, 1) && !meter.push(broken, 0));
    CHECK(meter.push(pair.data(), n));
    CHECK(!meter.reset(48000, 0, 1));
    auto stereo = *meter.read();
    CHECK(stereo.integrated_lufs && std::abs(*stereo.integrated_lufs) < 0.02);
    CHECK(std::abs(*stereo.integrated_lufs - *ref.integrated_lufs - 10*std::log10(2.0)) < 1e-9);

    // Two seconds loud, one quiet but above the absolute gate. Only the 7
    // wholly quiet blocks fail the relative gate, three straddling blocks pass.
    for (unsigned i = 96000; i < n; ++i) mono[i] *= 0.01f;
    CHECK(meter.reset(48000, 1, n) && meter.push(mono.data(), n));
    auto mixed = *meter.read();
    CHECK(mixed.blocks == 27 && mixed.gated_blocks == 20);
    CHECK(mixed.integrated_lufs && std::abs(*mixed.integrated_lufs + 3.35) < 0.03);
    for (auto& x : mono) x *= 0.0001f;
    CHECK(meter.reset(48000, 1, n) && meter.push(mono.data(), n));
    CHECK(!meter.read()->integrated_lufs && meter.read()->short_term_lufs);
    std::fill(mono.begin(), mono.end(), 0);
    CHECK(meter.reset(48000, 1, n) && meter.push(mono.data(), n));
    auto zero = *meter.read();
    const auto empty = meter.read_range();
    CHECK(empty.windows == 1 && !empty.gated_windows && !empty.range_lu && !empty.low_lufs && !empty.high_lufs);
    CHECK(!zero.integrated_lufs && !zero.short_term_lufs && !zero.momentary_lufs);
    CHECK(!zero.max_momentary_lufs && !zero.max_short_term_lufs);
    CHECK(!zero.max_momentary_start_frame && !zero.max_short_term_start_frame);
    CHECK(!zero.true_peak_dbtp && zero.sample_peak == 0 && zero.true_peak == 0);

    // Shift stereo bursts between 100 ms readings, including after ring wrap.
    for (unsigned length : {19200u, 144000u}) {
        for (unsigned offset : {0u, 480u, 1920u, 151200u}) {
            const unsigned total = offset + length + 4800;
            pair.assign(2 * total, 0);
            for (unsigned i = 0; i < length; ++i)
                pair[2*(offset+i)] = pair[2*(offset+i)+1] =
                    static_cast<float>(std::pow(10.0, -23.0/20) * std::sin(tau*(i%48)/48));
            CHECK(meter.reset(48000, 2, total));
            CHECK(meter.push(pair.data(), offset + length - 1));
            if (offset == 0) {
                CHECK(length == 19200 ? !meter.read()->max_momentary_lufs : !meter.read()->max_short_term_lufs);
            }
            CHECK(meter.push(pair.data()+2*(offset+length-1), 4801));
            const auto r = *meter.read();
            const auto peak = length == 19200 ? r.max_momentary_lufs : r.max_short_term_lufs;
            CHECK(peak && std::abs(*peak + 23) < 0.1);
            CHECK((length == 19200 ? r.max_momentary_start_frame : r.max_short_term_start_frame) == offset);
        }
    }

    // Independent stereo signals from EBU Tech 3342 Table 1, cases 1-4.
    // Periodic 1 kHz, 20 s per segment, with no phase discontinuity.
    auto check_range = [&](std::initializer_list<int> gains, double expected) {
        const auto total = static_cast<unsigned>(gains.size()) * 20 * 48000;
        if (!meter.reset(48000, 2, total) || meter.read_range().range_lu) return false;
        std::array<float, 2 * 4800> block{};
        for (int db : gains) {
            const double gain = std::pow(10.0, db / 20.0);
            for (unsigned i = 0; i < 4800; ++i)
                block[2*i] = block[2*i+1] = static_cast<float>(gain * std::sin(tau*(i%48)/48));
            for (unsigned i = 0; i < 200; ++i)
                if (!meter.push(block.data(), 4800)) return false;
            if (!meter.read_range().range_lu) return false;
        }
        const auto r = meter.read_range();
        if (!r.range_lu || !r.low_lufs || !r.high_lufs || r.windows != total/4800-29) return false;
        std::printf("LRA %.5f LU [%.5f, %.5f] LUFS %u/%u windows\n",
                    *r.range_lu, *r.low_lufs, *r.high_lufs, r.gated_windows, r.windows);
        return std::abs(*r.range_lu - expected) < 0.01 &&
               (gains.size() == 5 ? r.gated_windows < r.windows : r.gated_windows == r.windows);
    };
    CHECK(check_range({-20, -30}, 10));
    CHECK(check_range({-20, -15}, 5));
    CHECK(check_range({-40, -20}, 20));
    CHECK(check_range({-50, -35, -20, -35, -50}, 15));

    // Compare percentile rounding against separately sampled short-term readings.
    CHECK(meter.reset(48000, 1, 40*4800));
    std::array<float, 4800> ramp{};
    std::vector<double> windows;
    for (unsigned j = 0; j < 40; ++j) {
        for (unsigned i = 0; i < ramp.size(); ++i)
            ramp[i] = static_cast<float>((j+1)*0.01 * std::sin(tau*(i%48)/48));
        CHECK(meter.push(ramp.data(), ramp.size()));
        const auto current = meter.read()->short_term_lufs;
        if (current) windows.push_back(*current);
        if (j == 34) CHECK(meter.read_range().low_lufs == windows[1]); // 0.5 rounds up
    }
    const auto spread = meter.read_range();
    CHECK(spread.windows == 11 && spread.gated_windows == 11);
    CHECK(spread.low_lufs == windows[1] && spread.high_lufs == windows[10]);
    CHECK(meter.read_range().range_lu == spread.range_lu);

    // Compare steady-state K weighting at equal physical frequencies.
    for (unsigned hz : {40u, 997u, 1682u, 10000u}) {
        double reference = 0;
        for (unsigned rate : {48000u, 44100u}) {
            std::vector<float> tone(rate*4);
            for (unsigned i = 0; i < tone.size(); ++i)
                tone[i] = static_cast<float>(0.1*std::sin(tau*hz*i/rate));
            CHECK(meter.reset(rate, 1, rate*4));
            CHECK(meter.push(tone.data(), rate*3-1));
            CHECK(!meter.read()->short_term_lufs && !meter.read_range().windows);
            CHECK(!meter.reset(22050, 1, 1));
            CHECK(meter.push(tone.data()+rate*3-1, rate+1));
            const auto r = *meter.read();
            CHECK(r.short_term_lufs && r.blocks == 37 && meter.read_range().windows == 11);
            if (rate == 48000) reference = *r.short_term_lufs;
            else {
                std::printf("%u Hz: 44.1 kHz %.6f, 48 kHz %.6f LUFS\n", hz, *r.short_term_lufs, reference);
                CHECK(std::abs(*r.short_term_lufs-reference) < 0.01);
            }
        }
    }

    // Analytic peak of a faded sine at Fs/4, between adjacent samples.
    constexpr unsigned rate = 44100;
    std::vector<float> burst(rate);
    for (unsigned i = 0; i < rate; ++i) {
        const double fade = std::min({1.0, i/441.0, (rate-1-i)/441.0});
        burst[i] = static_cast<float>(fade * std::sin(tau*(0.25*i + 0.125)));
    }
    CHECK(meter.reset(rate, 1, rate) && meter.push(burst.data(), rate));
    const auto tp = *meter.read();
    CHECK(tp.true_peak_dbtp && std::abs(*tp.true_peak_dbtp) < 0.1);
    CHECK(std::abs(tp.sample_peak-std::sqrt(0.5)) < 1e-7);
    std::printf("11025 Hz: %.6f dBTP\n", *tp.true_peak_dbtp);
    CHECK(meter.reset(rate, 1, rate));
    for (unsigned i = 0; i < rate; i += 317)
        CHECK(meter.push(burst.data()+i, std::min(317u, rate-i)));
    CHECK(meter.read()->true_peak == tp.true_peak && meter.read()->integrated_lufs == tp.integrated_lufs);

    // Additional analytic probes (Tech 3341 Table 1 frequency/phase pairs).
    // At 44.1 kHz Fs/6 is 7350 Hz and Fs/8 is 5512.5 Hz.
    struct Probe { unsigned period; double degrees; };
    for (const auto probe : {Probe{4, 0}, Probe{6, 60}, Probe{8, 67.5}}) {
        for (unsigned i = 0; i < rate; ++i) {
            const double fade = std::min({1.0, i/441.0, (rate-1-i)/441.0});
            burst[i] = static_cast<float>(fade * std::sin(tau * (
                static_cast<double>(i % probe.period) / probe.period + probe.degrees / 360)));
        }
        CHECK(meter.reset(rate, 1, rate) && meter.push(burst.data(), rate));
        const auto peak_db = meter.read()->true_peak_dbtp;
        CHECK(peak_db);
        std::printf("Fs/%u, %.1f degrees: %.6f dBTP\n", probe.period, probe.degrees, *peak_db);
        CHECK(*peak_db >= -0.4 && *peak_db <= 0.2);
    }

    // At 44.1 kHz, two ten-second stereo plateaus 10 LU apart.
    // Check the 400 ms boundary, both gates and the percentile span.
    std::array<float, 8820> stereo_tick{};
    CHECK(meter.reset(rate, 2, 20*rate));
    for (unsigned j = 0; j < 200; ++j) {
        for (unsigned i = 0; i < rate/10; ++i)
            stereo_tick[2*i] = stereo_tick[2*i+1] = static_cast<float>(
                (j < 100 ? 0.1 : std::sqrt(0.001)) * std::sin(tau*1000*i/rate));
        if (j == 3) {
            CHECK(meter.push(stereo_tick.data(), 4409));
            CHECK(!meter.read()->momentary_lufs && !meter.read()->max_momentary_lufs);
            CHECK(meter.push(stereo_tick.data()+8818, 1));
            CHECK(meter.read()->momentary_lufs && meter.read()->max_momentary_start_frame == 0);
        } else {
            CHECK(meter.push(stereo_tick.data(), rate/10));
        }
    }
    const auto dual = meter.read_range();
    CHECK(dual.range_lu && std::abs(*dual.range_lu - 10.0) < 0.01);
    CHECK(dual.windows == 171 && dual.gated_windows == 171);
    CHECK(meter.read()->integrated_lufs && meter.read()->gated_blocks == 197);
    CHECK(std::abs(*meter.read()->integrated_lufs + 22.5964) < 0.03);

    // Last-frame impulse exercises the FIR tail without inventing a loudness block.
    float impulse[] = {0, -1.25f};
    CHECK(meter.reset(48000, 2, 1) && meter.push(impulse, 1));
    CHECK(meter.read()->sample_peak == 1.25 && meter.read()->true_peak == 1.25 * 0.97216796875);
    CHECK(meter.read()->loudness_end_frame == 0);
    // A 12 kHz sine shifted by 45 degrees has unit continuous peak.
    for (unsigned i = 0; i < n; ++i) {
        const double fade = std::min({1.0, i/4800.0, (n-1-i)/4800.0});
        mono[i] = static_cast<float>((i%4 < 2 ? 1 : -1) * std::sqrt(0.5) * fade);
    }
    CHECK(meter.reset(48000, 1, n) && meter.push(mono.data(), n));
    const auto high = *meter.read();
    CHECK(std::abs(high.sample_peak - std::sqrt(0.5)) < 1e-7);
    CHECK(high.true_peak_dbtp && std::abs(*high.true_peak_dbtp) < 0.3);
    std::printf("997 Hz mono %.5f, stereo %.5f, gated %.5f LUFS, 12 kHz %.5f dBTP\n",
                *ref.integrated_lufs, *stereo.integrated_lufs, *mixed.integrated_lufs, *high.true_peak_dbtp);
}
