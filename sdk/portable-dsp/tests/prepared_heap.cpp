// SPDX-License-Identifier: MIT
#include <portable_dsp/biquad.hpp>
#include <portable_dsp/compressor.hpp>
#include <portable_dsp/delay.hpp>
#include <portable_dsp/fir.hpp>
#include <portable_dsp/gain.hpp>
#include <portable_dsp/loudness_meter.hpp>
#include <string_view>
#include <portable_dsp/one_pole_low_pass.hpp>
#include <portable_dsp/sample_peak_limiter.hpp>
#include <portable_dsp/sine_voice_pool.hpp>

#include "../examples/common/prepared_chain_fixture.h"
#include "../examples/common/sidechain_source_handoff.hpp"

#include <algorithm>
#include <array>
#include <chrono>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <new>
#ifdef _WIN32
#include <malloc.h>
#endif

namespace {

thread_local bool observing{};
thread_local std::size_t allocations{};
thread_local std::size_t releases{};

void begin_observation() noexcept {
    allocations = releases = 0;
    observing = true;
}

void note_allocation() noexcept {
    if (observing) ++allocations;
}

void note_release(const void* pointer) noexcept {
    if (observing && pointer) ++releases;
}

template<class Process>
bool check(const char* name, Process process) {
    begin_observation();
    const bool valid = process();
    observing = false;
    if (valid && allocations == 0 && releases == 0) return true;
    std::fprintf(stderr, "%s: valid=%d, C++ allocations=%zu, frees=%zu\n", name, valid, allocations, releases);
    return false;
}

bool check_delay_bypass() {
    using namespace portable_dsp;
    Delay dry_delay;
    Delay wet_delay;
    GainSmoother gain;
    if (!dry_delay.prepare({48000, 4, 1}, 3) || !wet_delay.prepare({48000, 4, 1}, 3)) return false;

    constexpr GainRampEvent fade{0, 0.0f, 4};
    constexpr GainRampEvent step{3, 0.5f, 0};
    std::array<float, 4> wet{1, 1, 1, 1};
    auto dry = wet;
    if (!check("delay and gain callback before bypass", [&] {
            return gain.process(wet.data(), wet.size(), 1, &fade, 1) &&
                   wet_delay.process(wet.data(), wet.size()) &&
                   dry_delay.process(dry.data(), dry.size());
        }) || wet != std::array{0.0f, 0.0f, 0.0f, 0.75f}) return false;

    wet.fill(1);
    dry.fill(1);
    if (!check("delay and gain callback across bypass exit", [&] {
            if (!gain.process(wet.data(), wet.size(), 1, &step, 1) ||
                !wet_delay.process(wet.data(), wet.size()) ||
                !dry_delay.process(dry.data(), dry.size())) return false;
            wet[0] = dry[0];
            wet[1] = dry[1];
            return true;
        }) || wet != std::array{1.0f, 1.0f, 0.0f, 0.0f}) return false;

    wet.fill(0);
    if (!check("delay callback tail", [&] { return wet_delay.process(wet.data(), 3); }) ||
        wet != std::array{0.0f, 0.0f, 0.5f, 0.0f}) return false;

    // The host resets on its control path while processing is suspended.
    wet_delay.reset();
    dry_delay.reset();
    if (!gain.reset()) return false;
    wet.fill(1);
    dry.fill(1);
    return check("delay and gain first callback after reset", [&] {
               return gain.process(wet.data(), wet.size(), 1, nullptr, 0) &&
                      wet_delay.process(wet.data(), wet.size()) &&
                      dry_delay.process(dry.data(), dry.size());
           }) && wet == std::array{0.0f, 0.0f, 0.0f, 1.0f} && dry == wet;
}

bool check_gain_filter_delay_chain() {
    using namespace portable_dsp;
    constexpr std::size_t frames = chain_frames, channels = chain_channels, delay_frames = chain_delay_frames;
    float source[channels][frames], expected[channels][frames];
    fill_prepared_chain_fixture(source, expected);

    for (const auto rate : chain_rates) {
        for (const auto block_size : chain_partitions) {
            GainSmoother gain;
            OnePoleLowPass filter;
            Delay delay;
            const ProcessSpec spec{static_cast<double>(rate), block_size, channels};
            if (!filter.prepare(spec, rate / 4.0) || !delay.prepare(spec, delay_frames)) return false;
            float output[channels][frames];
            for (std::size_t channel = 0; channel < channels; ++channel)
                std::copy_n(source[channel], frames, output[channel]);
            for (std::size_t offset = 0; offset < frames; offset += block_size) {
                const auto count = std::min<std::size_t>(block_size, frames - offset);
                std::array<GainRampEvent, chain_step_count> block_events{};
                std::size_t event_count = 0;
                for (std::size_t event = 0; event < chain_step_count; ++event) {
                    const auto frame = chain_step_frames[event];
                    if (frame >= offset && frame < offset + count)
                        block_events[event_count++] = {frame - offset, chain_step_gains[event], 0};
                }
                float* planes[]{output[0] + offset, output[1] + offset};
                if (!check("prepared gain, filter and delay chain", [&] {
                        return gain.process_planar(planes, count, channels, block_events.data(), event_count) &&
                               filter.process_planar(planes, count, channels) &&
                               delay.process_planar(planes, count, channels);
                    })) return false;
            }
            for (std::size_t channel = 0; channel < channels; ++channel) {
                for (std::size_t frame = 0; frame < frames; ++frame) {
                    if (std::abs(output[channel][frame] - expected[channel][frame]) <= chain_tolerance) continue;
                    std::fprintf(stderr, "%u Hz, block %u: channel %zu frame %zu differs from the analytic chain.\n",
                                 rate, block_size, channel, frame);
                    return false;
                }
            }
            filter.reset();
            delay.reset();
            if (!gain.reset()) return false;
            for (std::size_t frame = 0; frame <= delay_frames; ++frame) {
                std::array<float, channels> silence{};
                float* planes[]{&silence[0], &silence[1]};
                if (!check("gain, filter and delay callback after reset", [&] {
                        return gain.process_planar(planes, 1, channels, nullptr, 0) &&
                               filter.process_planar(planes, 1, channels) &&
                               delay.process_planar(planes, 1, channels);
                    }) || silence != std::array<float, channels>{}) return false;
            }
        }
    }
    return true;
}

bool check_sidechain_handoff_partitions() {
    using portable_dsp::Compressor;
    using portable_dsp_example::SidechainSourceHandoff;
    using Frame = SidechainSourceHandoff::Frame;
    using Admission = SidechainSourceHandoff::Admission;
    using Clock = std::chrono::steady_clock;
    constexpr std::size_t frames = 3000, boundary = 1333;
    constexpr unsigned rate = 48000;
    constexpr portable_dsp::CompressorSettings settings{-24, 4, 6, 1, 2400, 0};
    std::array<float, frames * 2> program{}, reference{}, native{};
    std::array<float, frames> detector{};
    std::array<Frame, frames> retained{}, live{}, output{};
    for (std::size_t frame = 0; frame < frames; ++frame) {
        const auto value = static_cast<float>(frame % 17) * 0.03125f;
        program[frame * 2] = value;
        program[frame * 2 + 1] = -value * 0.5f;
        detector[frame] = frame % 333 < 90 ? 0.75f : 0.0f;
        retained[frame] = {value, -value};
    }
    Compressor oracle;
    reference = program;
    if (!oracle.prepare({rate, frames, 2}, settings) ||
        !oracle.process_sidechain(reference.data(), frames, detector.data(), 1)) return false;
    for (std::size_t partition : {144u, 1024u}) {
        Compressor processor;
        if (!processor.prepare({rate, partition, 2}, settings)) return false;
        long long slowest{};
        std::size_t callbacks{}, resumed_frames{};
        // Repeat the same selected path with fresh processor state. A stage report
        // is printed after the measured callbacks, never from inside the probe.
        for (unsigned repetition = 0; repetition < 32; ++repetition) {
            processor.reset();
            SidechainSourceHandoff handoff;
            constexpr portable_dsp_example::TransportStamp epoch{1, 1};
            if (!handoff.publish(epoch, boundary, 0)) return false;
            unsigned transitions{};
            for (std::size_t start = 0; start < frames; start += partition) {
                const auto size = std::min(frames - start, partition);
                std::copy_n(program.data() + start * 2, size * 2, native.data() + start * 2);
                const auto begin = Clock::now();
                SidechainSourceHandoff::Result result;
                const bool exact = check("prepared compressor and sidechain selector", [&] {
                    if (!processor.process_sidechain(native.data() + start * 2, size, detector.data() + start, 1))
                        return false;
                    for (std::size_t frame = start; frame < start + size; ++frame)
                        live[frame] = {native[frame * 2], native[frame * 2 + 1]};
                    result = handoff.render(epoch, start, retained.data() + start,
                                            live.data() + start, output.data() + start, size);
                    return result.rendered;
                });
                const auto elapsed = std::chrono::duration_cast<std::chrono::nanoseconds>(Clock::now() - begin).count();
                if (!exact) return false;
                slowest = std::max(slowest, static_cast<long long>(elapsed));
                callbacks++;
                resumed_frames += size - result.retained_frames;
                transitions += result.admission == Admission::switched ? 1 : 0;
            }
            if (transitions != 1) return false;
            for (std::size_t frame = 0; frame < frames; ++frame) {
                const auto expected = frame < boundary ? retained[frame] : Frame{reference[frame * 2], reference[frame * 2 + 1]};
                if (output[frame] != expected) return false;
            }
        }
        if (resumed_frames != 32 * (frames - boundary)) return false;
        std::printf("sidechain-handoff rate=%u block=%zu callbacks=%zu allocations=0 frees=0 max_ns=%lld\n",
                    rate, partition, callbacks, slowest);
    }

    SidechainSourceHandoff handoff;
    const auto render = [&](std::uint64_t generation, std::uint64_t start) {
        return handoff.render({1, generation}, start, retained.data(), live.data(), output.data(), 8);
    };
    const auto keeps_retained = [&](std::uint64_t generation, std::uint64_t start, Admission admission) {
        const auto result = render(generation, start);
        return result.rendered && result.admission == admission && result.retained_frames == 8 &&
               std::equal(output.begin(), output.begin() + 8, retained.begin());
    };
    return check("stale, invalidated, cancelled, and renewed native sidechain", [&] {
        if (!handoff.publish({1, 1}, 8, 0) || !keeps_retained(1, 0, Admission::queued)) return false;
        if (!handoff.publish({1, 1}, 4, 0) || !keeps_retained(1, 0, Admission::stale)) return false;
        if (!handoff.publish({1, 1}, 16, 12) || !keeps_retained(2, 12, Admission::stale)) return false;
        if (!handoff.publish({1, 2}, 22, 22) || !keeps_retained(2, 20, Admission::too_late)) return false;
        if (!handoff.publish({1, 2}, 30, 29) || !keeps_retained(2, 28, Admission::not_ready)) return false;
        if (!handoff.publish({1, 2}, 35, 34) || !keeps_retained(2, 36, Admission::missed)) return false;
        if (!handoff.publish({2, 2}, 45, 43) || !keeps_retained(2, 44, Admission::wrong_route)) return false;
        if (!handoff.publish({1, 2}, 84, 51) || !keeps_retained(2, 52, Admission::queued)) return false;
        if (!handoff.cancel({1, 1}) || !keeps_retained(2, 60, Admission::stale)) return false;
        if (!handoff.cancel({2, 2}) || !keeps_retained(2, 68, Admission::wrong_route)) return false;
        if (!handoff.cancel({1, 2}) || !keeps_retained(2, 76, Admission::cancelled) ||
            !keeps_retained(2, 84, Admission::none)) return false;
        if (!handoff.publish({1, 2}, 95, 91)) return false;
        const auto renewed = render(2, 92);
        if (!renewed.rendered || renewed.admission != Admission::switched || renewed.retained_frames != 3)
            return false;
        if (!handoff.cancel({1, 2})) return false;
        const auto after_switch = render(2, 100);
        return after_switch.rendered && after_switch.admission == Admission::cancelled &&
               after_switch.retained_frames == 0 && std::equal(output.begin(), output.begin() + 8, live.begin());
    });
}

} // namespace

// These replacements affect only this standalone executable and its linked static core.
void* operator new(std::size_t size) {
    note_allocation();
    if (auto* pointer = std::malloc(size == 0 ? 1 : size)) return pointer;
    throw std::bad_alloc();
}

void* operator new[](std::size_t size) { return ::operator new(size); }

void operator delete(void* pointer) noexcept {
    note_release(pointer);
    std::free(pointer);
}

void operator delete[](void* pointer) noexcept { ::operator delete(pointer); }
void operator delete(void* pointer, std::size_t) noexcept { ::operator delete(pointer); }
void operator delete[](void* pointer, std::size_t) noexcept { ::operator delete(pointer); }

void* operator new(std::size_t size, std::align_val_t alignment) {
    note_allocation();
    const auto align = static_cast<std::size_t>(alignment);
    if (size == 0) size = 1;
#ifdef _WIN32
    if (auto* pointer = _aligned_malloc(size, align)) return pointer;
#else
    void* pointer = nullptr;
    if (posix_memalign(&pointer, align, size) == 0) return pointer;
#endif
    throw std::bad_alloc();
}

void* operator new[](std::size_t size, std::align_val_t alignment) { return ::operator new(size, alignment); }

void operator delete(void* pointer, std::align_val_t) noexcept {
    note_release(pointer);
#ifdef _WIN32
    _aligned_free(pointer);
#else
    std::free(pointer);
#endif
}

void operator delete[](void* pointer, std::align_val_t alignment) noexcept { ::operator delete(pointer, alignment); }
void operator delete(void* pointer, std::size_t, std::align_val_t alignment) noexcept {
    ::operator delete(pointer, alignment);
}
void operator delete[](void* pointer, std::size_t, std::align_val_t alignment) noexcept {
    ::operator delete(pointer, alignment);
}

bool gain_callback(portable_dsp::GainSmoother&, float*, std::size_t,
                   const portable_dsp::GainRampEvent*, std::size_t) noexcept;
bool meter_callback(portable_dsp::LoudnessMeter&, const float*, std::size_t,
                    portable_dsp::LoudnessMeter::Reading&) noexcept;

namespace {
bool gain_contract() {
    using namespace portable_dsp;
    GainSmoother gain;
    std::array<float, 64> reference{}, split{};
    reference.fill(1);
    constexpr GainRampEvent events[]{{0,0,16},{7,1,5},{12,.5f,0},{31,0,4}};
    if (!gain.reset() || !gain_callback(gain,reference.data(),32,events,4)) return false;
    for (int pass=0; pass<2; ++pass) {
        // Seek back while a ramp is unfinished. Reapply absolute events.
        if (!gain.reset()) return false;
        split.fill(1);
        std::size_t base=0;
        for (unsigned frames : {1,0,3,3,5,17,3}) {
            GainRampEvent local[4]{};
            std::size_t count=0;
            for (auto e : events) if (e.frame_offset >= base && e.frame_offset < base+frames) {
                e.frame_offset -= base;
                local[count++] = e;
            }
            auto* audio = split.data()+2*base;
            if (!check("gain callback",[&] { return gain_callback(gain,audio,frames,local,count); })) return false;
            base += frames;
            const GainRampEvent invalid{1,0,0};
            float untouched[2]{1,1};
            if (gain_callback(gain,untouched,1,&invalid,1) || untouched[0]!=1 || untouched[1]!=1) return false;
        }
        if (split!=reference || split[0]!=.9375f || split[22]!=1 || split[24]!=.5f || split[62]!=.375f) return false;
    }
    return true;
}

bool meter_contract(unsigned rate, unsigned channels, bool live) {
    using Meter = portable_dsp::LoudnessMeter;
    const auto frames = 4*rate+13;
    std::vector<float> x(frames*channels);
    for (unsigned n=0;n<frames;++n)
        for (unsigned ch=0;ch<channels;++ch)
            x[n*channels+ch] = float((n<rate ? .8 : .1)*std::sin(6.283185307179586*997*n/rate)*(ch ? -.5 : 1));
    Meter fixed;
    if (fixed.push(x.data(),1) || fixed.read_live() || fixed.reset(96000,channels,frames) ||
        !fixed.reset_selection(rate,channels,97,frames) || !fixed.push(x.data(),frames)) return false;
    const auto full = fixed.read();
    const auto range = fixed.read_range();
    if (!full || !full->integrated_lufs || !full->short_term_lufs || !full->momentary_lufs ||
        full->blocks!=37 || !range.range_lu || range.windows!=11 || fixed.push(x.data(),1) ||
        fixed.progress()->processed_end!=97+frames || full->loudness_end_frame!=4*rate) return false;
    std::printf("%u Hz %u ch %s I=%.6f LRA=%.6f\n",rate,channels,live?"prefix reference":"fixed",
                *full->integrated_lufs,*range.range_lu);
    if (!live) return true;
    Meter meter;
    Meter::Reading snapshot;
    for (unsigned start : {97u, 900001u}) {
        if (!meter.reset_selection(rate,channels,start,frames) || meter.read_live()) return false;
        unsigned pos=0, block=0;
        constexpr unsigned lengths[]{1,7,64,127,512,3,257};
        while (pos<frames) {
            const unsigned n=std::min(lengths[block++%7],frames-pos);
            if (!check("meter callback",[&] {
                    return meter_callback(meter,x.data()+pos*channels,n,snapshot);
                })) return false;
            pos += n;
            const auto progress=meter.progress();
            if (!progress || progress->processed_end!=start+pos || snapshot.frames!=pos ||
                snapshot.integrated_lufs || snapshot.gated_blocks ||
                snapshot.momentary_lufs.has_value()!=(pos>=rate*4/10) ||
                snapshot.short_term_lufs.has_value()!=(pos>=rate*3) ||
                snapshot.loudness_end_frame!=pos/(rate/10)*(rate/10)) return false;
        }
        if (meter.push(x.data(),1) || meter.progress()->processed_end!=start+frames ||
            snapshot.true_peak!=full->true_peak || snapshot.sample_peak!=full->sample_peak ||
            snapshot.max_momentary_lufs!=full->max_momentary_lufs ||
            snapshot.max_short_term_lufs!=full->max_short_term_lufs ||
            snapshot.momentary_lufs!=full->momentary_lufs || snapshot.short_term_lufs!=full->short_term_lufs ||
            meter.read()->integrated_lufs!=full->integrated_lufs || meter.read_range().range_lu!=range.range_lu) return false;
    }
    // A fresh silent selection must not inherit maxima, peak history or the filter tail.
    std::fill(x.begin(),x.end(),0);
    return meter.reset(rate,channels,frames) && meter.push(x.data(),frames) &&
           !meter.read_live()->max_momentary_lufs && !meter.read_live()->true_peak && !meter.read()->integrated_lufs;
}
}

int main(int argc, char** argv) {
    using namespace portable_dsp;
    constexpr ProcessSpec spec{48000, 8, 2};
    Delay delay;
    if (!delay.prepare(spec, 1)) return 1;
    begin_observation();
    const bool delay_ready = delay.prepare(spec, 3);
    observing = false;
    if (!delay_ready || allocations == 0 || releases == 0) {
        std::fputs("Heap probe did not observe replacement of prepared Delay storage.\n", stderr);
        return 1;
    }

    if (argc==2) {
        const std::string_view mode(argv[1]);
        if (mode=="gain") return gain_contract() ? 0 : 4;
        if (mode!="fixed" && mode!="live") return 5;
        for (unsigned hz : {44100u,48000u})
            for (unsigned channels : {1u,2u})
                if (!meter_contract(hz,channels,mode=="live")) return 6;
        return 0;
    }
    Biquad filter;
    Fir fir;
    Compressor compressor;
    SamplePeakLimiter limiter;
    SineVoicePool voices;
    GainSmoother gain;
    const auto high_pass = design_first_order_high_pass(48000, 120);
    constexpr double taps[]{0.25, 0.5, 0.25};
    constexpr SineVoicePoolSettings pool{{0, 4}, 2, 5, 4096};
    if (!high_pass || !filter.prepare(spec, *high_pass) || !fir.prepare(spec, taps, 3) ||
        !compressor.prepare(spec, {-24, 4, 6, 1, 9, 0}) ||
        !limiter.prepare_lookahead(spec, {-3, 6}, 3, 4096) || !voices.prepare(spec, pool)) return 2;

    std::array<float, 16> interleaved{};
    std::array<float, 8> left{}, right{}, key{};
    interleaved.fill(0.5f);
    left.fill(1.0f);
    right.fill(-0.5f);
    key.fill(0.75f);
    float* planar[]{left.data(), right.data()};
    const float* input[]{left.data(), right.data()};
    const float* detector[]{key.data()};
    constexpr GainRampEvent ramp{0, 0.75f, 8};
    constexpr CompressorCurveEvent curve{2, -18, 3};
    constexpr SineVoiceEvent notes[]{{0, SineVoiceEventKind::note_on, 1, 440, 0.5f},
                                     {2, SineVoiceEventKind::note_on, 2, 660, 0.5f},
                                     {5, SineVoiceEventKind::note_off, 1}};
    std::size_t drained = 0;

    return check("gain ramp", [&] {
               return gain.process(interleaved.data(), 8, 2, &ramp, 1) &&
                      gain.process_planar(planar, 4, 2, nullptr, 0);
           }) &&
           check("fixed delay", [&] {
               return delay.process(interleaved.data(), 8) && delay.process_planar(planar, 4, 2) &&
                      !delay.process(interleaved.data(), 9);
           }) &&
           check("biquad and FIR", [&] {
               return filter.process(interleaved.data(), 8) && filter.process_planar(planar, 4, 2) &&
                      fir.process(interleaved.data(), 8) && fir.process_planar(planar, 4, 2);
           }) &&
           check("linked and sidechain compressor", [&] {
               return compressor.process(interleaved.data(), 8) &&
                      compressor.process_sidechain_planar(input, planar, 4, 2, detector, 1, &curve, 1);
           }) &&
           check("lookahead limiter and tail", [&] {
               return limiter.process(interleaved.data(), 8) && limiter.process_planar(planar, 4, 2) &&
                      limiter.drain_planar(planar, 8, 2, drained) && drained == 3;
           }) &&
           check_delay_bypass() &&
           check_gain_filter_delay_chain() &&
           check_sidechain_handoff_partitions() &&
           check("sine voice pool", [&] {
               return voices.process(interleaved.data(), 8, notes, 3) &&
                      voices.process_planar(planar, 4, 2);
           }) ? 0 : 3;
}
