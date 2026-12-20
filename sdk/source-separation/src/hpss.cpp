// SPDX-License-Identifier: MIT
#include "ostf_hpss.h"
#include <algorithm>
#include <array>
#include <cmath>
#include <complex>
#include <functional>
#include <memory>
#include <cstring>

namespace {
constexpr int n = 1024, hop = n / 4, bins = n / 2 + 1;
constexpr int radius = 4, width = 2 * radius + 1;
constexpr double tau = 6.2831853071795864769;
using Complex = std::complex<double>;
using Spectrum = std::array<Complex, n>;
using Neighborhood = std::array<double, width>;

double median(Neighborhood values) {
    auto mid = values.begin() + radius;
    std::nth_element(values.begin(), mid, values.end());
    return *mid;
}

struct Frame {
    Spectrum channel[2];
    std::array<double, bins> power;
};

struct Analyzer {
    std::array<Frame, width> ring;
    std::array<Complex, n / 2> roots;
    std::array<double, n> window;

    Analyzer() {
        for (int i = 0; i < n / 2; ++i) roots[i] = std::polar(1.0, -tau * i / n);
        for (int i = 0; i < n; ++i) window[i] = 0.5 - 0.5 * std::cos(tau * i / n);
    }

    void fft(Spectrum& a, bool inverse) const {
        for (int i = 1, j = 0; i < n; ++i) {
            int bit = n / 2;
            while (j & bit) { j ^= bit; bit >>= 1; }
            j ^= bit;
            if (i < j) std::swap(a[i], a[j]);
        }
        for (int len = 2; len <= n; len *= 2) {
            for (int i = 0; i < n; i += len) {
                for (int j = 0; j < len / 2; ++j) {
                    const auto w = roots[j * (n / len)];
                    const auto u = a[i + j];
                    const auto v = a[i + j + len / 2] * (inverse ? std::conj(w) : w);
                    a[i + j] = u + v;
                    a[i + j + len / 2] = u - v;
                }
            }
        }
    }

    void run(const float* input, size_t frames, unsigned channels, float* h, float* p) {
        std::fill_n(h, frames * channels, 0.f);
        // Three hops of left padding give every input sample four windows.
        constexpr size_t pad = n - hop;
        const size_t count = (frames + pad + hop - 1) / hop;
        size_t loaded = 0;
        for (size_t t = 0; t < count; ++t) {
            while (loaded < count && loaded <= t + radius) {
                auto& f = ring[loaded % width];
                f.power.fill(0);
                for (unsigned c = 0; c < channels; ++c) {
                    auto& a = f.channel[c];
                    for (int i = 0; i < n; ++i) {
                        const size_t pos = loaded * hop + i;
                        a[i] = pos >= pad && pos - pad < frames
                            ? input[(pos - pad) * channels + c] * window[i] : 0;
                    }
                    fft(a, false);
                    for (int k = 0; k < bins; ++k) f.power[k] += std::norm(a[k]);
                }
                ++loaded;
            }
            auto& f = ring[t % width];
            for (int k = 0; k < bins; ++k) {
                Neighborhood time, frequency;
                for (int j = 0; j < width; ++j) {
                    const auto index = std::clamp<size_t>(t + j, radius, count - 1 + radius) - radius;
                    time[j] = ring[index % width].power[k];
                    frequency[j] = f.power[std::clamp(k + j - radius, 0, bins - 1)];
                }
                // A few loud windows can raise the median during a decaying hit.
                // Use the lower quartile only for strong changes with full context.
                const double mid = median(time);
                std::nth_element(time.begin(), time.begin() + 2, time.end());
                const bool transient = t >= radius && t + radius < count && mid > 8 * time[2];
                const double sustain = transient ? time[2] : mid;
                // Keep stable partials, even when neighboring bins are also strong.
                const double excess = std::max(0.0, f.power[k] - 4 * sustain);
                const double attack = std::max(0.25 * median(frequency), excess);
                const double mask = sustain + attack > 0 ? sustain / (sustain + attack) : 0.5;
                for (unsigned c = 0; c < channels; ++c) {
                    auto& a = f.channel[c];
                    a[k] *= mask;
                    if (k > 0 && k < n / 2) a[n - k] = std::conj(a[k]);
                }
            }
            for (unsigned c = 0; c < channels; ++c) {
                auto& a = f.channel[c];
                fft(a, true);
                // Four squared periodic Hann windows sum to 1.5.
                for (int i = 0; i < n; ++i) {
                    const size_t pos = t * hop + i;
                    if (pos >= pad && pos - pad < frames)
                        h[(pos - pad) * channels + c] += float(a[i].real() * window[i] / (1.5 * n));
                }
            }
        }
        for (size_t i = 0; i < frames * channels; ++i) p[i] = input[i] - h[i];
    }
};

bool overlap(const float* a, const float* b, size_t size) {
    const std::less<const float*> before;
    return before(a, b + size) && before(b, a + size);
}
} // namespace

extern "C" int ostf_hpss_v1(const float* input, size_t frames, unsigned channels,
                             unsigned rate, float* h, float* p) {
    if (!input || !h || !p || !frames || (channels != 1 && channels != 2) ||
        !rate || frames > size_t(-1) / sizeof(float) / channels) return OSTF_HPSS_INVALID;
    const size_t size = frames * channels;
    if (overlap(input, h, size) || overlap(input, p, size) || overlap(h, p, size))
        return OSTF_HPSS_INVALID;
    for (size_t i = 0; i < size; ++i)
        if (!(input[i] >= -1 && input[i] <= 1)) return OSTF_HPSS_INVALID;
    try {
        std::make_unique<Analyzer>()->run(input, frames, channels, h, p);
        return OSTF_HPSS_OK;
    } catch (const std::bad_alloc&) {
        return OSTF_HPSS_NO_MEMORY;
    }
}

extern "C" const char* ostf_separation_method_v1(size_t index) {
    return index == 0 ? "hpss" : nullptr;
}

extern "C" const char* ostf_separation_role_v1(const char* method, size_t output) {
    if (!method || std::strcmp(method, "hpss") != 0) return nullptr;
    return output == 0 ? "harmonic" : output == 1 ? "percussive" : nullptr;
}

extern "C" int ostf_hpss_blocks_v1(uint64_t frames, unsigned channels, unsigned rate,
                                    size_t block, void* user, ostf_hpss_read_v1 read_pcm,
                                    ostf_hpss_write_v1 write_pcm, ostf_hpss_cancel_v1 cancel,
                                    uint64_t* written) {
    if (!written) return OSTF_HPSS_INVALID;
    *written = 0;
    if (!frames || (channels != 1 && channels != 2) || !rate || !block ||
        block > 65536 || !read_pcm || !write_pcm) return OSTF_HPSS_INVALID;

    // An output sample depends on all touching windows plus the median
    // neighborhood. Align the local FFT grid with the original clip.
    constexpr uint64_t context = n + radius * hop;
    const size_t capacity = (block + 2 * context + hop) * channels;
    const auto stopped = [&] { return cancel && cancel(user); };
    if (stopped()) return OSTF_HPSS_CANCELLED;
    try {
        auto scratch = std::make_unique<float[]>(3 * capacity);
        auto analyzer = std::make_unique<Analyzer>();
        float* x = scratch.get();
        float* h = x + capacity;
        float* p = h + capacity;
        while (*written < frames) {
            const uint64_t start = *written;
            const size_t take = size_t(std::min<uint64_t>(block, frames - start));
            const uint64_t left = start > context ? (start - context) / hop * hop : 0;
            const size_t skip = size_t(start - left);
            const size_t length = skip + take + size_t(std::min(context, frames - start - take));
            if (stopped()) return OSTF_HPSS_CANCELLED;
            if (read_pcm(user, left, length, x) != length) return OSTF_HPSS_IO_ERROR;
            if (stopped()) return OSTF_HPSS_CANCELLED;
            for (size_t i = 0; i < length * channels; ++i)
                if (!(x[i] >= -1 && x[i] <= 1)) return OSTF_HPSS_INVALID;
            analyzer->run(x, length, channels, h, p);
            if (stopped()) return OSTF_HPSS_CANCELLED;
            if (write_pcm(user, start, take, h + skip * channels, p + skip * channels))
                return OSTF_HPSS_IO_ERROR;
            *written = start + take;
        }
        return OSTF_HPSS_OK;
    } catch (const std::bad_alloc&) {
        return OSTF_HPSS_NO_MEMORY;
    }
}
