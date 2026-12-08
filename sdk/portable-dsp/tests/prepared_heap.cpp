// SPDX-License-Identifier: MIT
#include <portable_dsp/biquad.hpp>
#include <portable_dsp/compressor.hpp>
#include <portable_dsp/delay.hpp>
#include <portable_dsp/fir.hpp>
#include <portable_dsp/gain.hpp>
#include <portable_dsp/sample_peak_limiter.hpp>
#include <portable_dsp/sine_voice_pool.hpp>

#include <array>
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

int main() {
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
           check("sine voice pool", [&] {
               return voices.process(interleaved.data(), 8, notes, 3) &&
                      voices.process_planar(planar, 4, 2);
           }) ? 0 : 3;
}
