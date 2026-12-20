// SPDX-License-Identifier: MIT
#include "ostf_separation.h"
#include <algorithm>
#include <cmath>
#include <memory>

namespace {
constexpr int min_cycles = 6;

// Resolve nearby partials on sustained notes, but bound context to 90 ms
// per side beyond the six-period minimum at low frequencies.
int context_cycles(double hz) {
    return std::clamp(static_cast<int>(std::ceil(0.09 * hz)), min_cycles, 24);
}

// Average equal phases across neighboring periods. Keep the integer frame
// index separate from the fractional delay, including beyond 2^53 frames.
float estimate(const float* pcm, size_t index, unsigned channels, uint64_t before,
               uint64_t after, double period, int cycles, unsigned fade) {
    double sum = cycles * double(pcm[index]);
    double weight = cycles;
    for (int step = 1; step < cycles; ++step) {
        const double delay = step * period;
        const auto whole = static_cast<size_t>(delay);
        const double fraction = delay - whole;
        const size_t reach = whole + (fraction > 0);
        const double gain = cycles - step;
        for (int direction : {-1, 1}) {
            if ((direction < 0 ? before : after) < reach) continue;
            const auto pos = direction < 0 ? index - whole * channels : index + whole * channels;
            double sample = pcm[pos];
            if (fraction > 0) {
                const auto next = direction < 0 ? pos - channels : pos + channels;
                sample += fraction * (pcm[next] - sample);
            }
            sum += gain * sample;
            weight += gain;
        }
    }
    const auto edge = std::min<uint64_t>(fade, std::min(before, after));
    return static_cast<float>((sum / weight) * (double(edge) / fade));
}
} // namespace

extern "C" int ostf_separation_run_pitch_v1(
    const ostf_pitch_span_v1* guide, size_t count, uint64_t origin, uint64_t frames,
    unsigned channels, unsigned rate, size_t block, void* user, ostf_hpss_read_v1 read_pcm,
    ostf_separation_write_v1 write_pcm, ostf_hpss_cancel_v1 cancel,
    ostf_separation_result_v1* result) {
    if (!result) return OSTF_HPSS_INVALID;
    const auto* info = ostf_separation_query_v1(OSTF_SEPARATION_PITCH, 0);
    *result = {info, OSTF_HPSS_INVALID, origin, frames, 0, channels, rate};
    if (!guide || !count || !frames || origin > UINT64_MAX - frames ||
        (channels != 1 && channels != 2) || rate < 8000 || rate > 192000 ||
        !block || block > 65536 || !read_pcm || !write_pcm) return result->status;

    uint64_t end = 0;
    size_t margin = 0;
    for (size_t i = 0; i < count; ++i) {
        const auto& note = guide[i];
        if (note.start_frame < end || note.start_frame > frames ||
            note.frames > frames - note.start_frame ||
            !(note.frequency_hz >= 50 && note.frequency_hz <= 1600)) return result->status;
        const double period = rate / note.frequency_hz;
        if (note.frames < static_cast<uint64_t>(std::ceil(min_cycles * period))) return result->status;
        margin = std::max(margin, static_cast<size_t>(std::ceil((context_cycles(note.frequency_hz) - 1) * period)));
        end = note.start_frame + note.frames;
    }
    const auto stopped = [&] { return cancel && cancel(user); };
    if (stopped()) return result->status = OSTF_HPSS_CANCELLED;
    try {
        const size_t capacity = block + 2 * margin;
        auto memory = std::make_unique<float[]>((capacity + 2 * block) * channels);
        float* input = memory.get();
        float* target = input + capacity * channels;
        float* residual = target + block * channels;
        const float* outputs[] = {target, residual};
        const unsigned fade = (rate * 3 + 999) / 1000;
        size_t note = 0;
        for (uint64_t start = 0; start < frames;) {
            const size_t take = static_cast<size_t>(std::min<uint64_t>(block, frames - start));
            const size_t skip = static_cast<size_t>(std::min<uint64_t>(start, margin));
            const size_t length = skip + take +
                static_cast<size_t>(std::min<uint64_t>(frames - start - take, margin));
            if (stopped()) return result->status = OSTF_HPSS_CANCELLED;
            if (read_pcm(user, start - skip, length, input) != length)
                return result->status = OSTF_HPSS_IO_ERROR;
            if (stopped()) return result->status = OSTF_HPSS_CANCELLED;
            for (size_t i = 0; i < length * channels; ++i)
                if (!(input[i] >= -1 && input[i] <= 1)) return result->status;
            for (size_t i = 0; i < take; ++i) {
                const uint64_t frame = start + i;
                while (note < count && frame >= guide[note].start_frame + guide[note].frames)
                    ++note;
                const bool active = note < count && frame >= guide[note].start_frame;
                for (unsigned c = 0; c < channels; ++c) {
                    const size_t out = i * channels + c;
                    const size_t at = skip * channels + out;
                    target[out] = 0;
                    if (active) {
                        const auto& span = guide[note];
                        const auto offset = frame - span.start_frame;
                        target[out] = estimate(input, at, channels, offset, span.frames - offset - 1,
                                               rate / span.frequency_hz, context_cycles(span.frequency_hz), fade);
                    }
                    residual[out] = input[at] - target[out];
                }
            }
            if (stopped()) return result->status = OSTF_HPSS_CANCELLED;
            if (write_pcm(user, start, take, outputs, 2)) return result->status = OSTF_HPSS_IO_ERROR;
            start += take;
            result->accepted_frames = start;
        }
        return result->status = OSTF_HPSS_OK;
    } catch (const std::bad_alloc&) {
        return result->status = OSTF_HPSS_NO_MEMORY;
    }
}
