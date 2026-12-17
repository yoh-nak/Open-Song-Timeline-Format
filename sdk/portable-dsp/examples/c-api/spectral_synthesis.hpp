// SPDX-License-Identifier: MIT
#pragma once
#include <portable_dsp/spectrum_analyzer.hpp>
#include <charconv>
#include <cstdio>
#include <string_view>
#ifdef _WIN32
#include <fcntl.h>
#include <io.h>
#endif

namespace spectral_example {
using Analyzer = portable_dsp::SpectrumAnalyzer;
using Complex = std::complex<double>;
constexpr auto N = Analyzer::size, H = Analyzer::hop;
constexpr double tau = 6.2831853071795864769;

inline bool number(std::string_view text, unsigned& value) {
    const auto end = text.data() + text.size();
    const auto result = std::from_chars(text.data(), end, value);
    return result.ec == std::errc{} && result.ptr == end;
}

inline void inverse(std::array<Complex, N>& x) {
    for (std::size_t i = 1, j = 0; i < N; ++i) {
        auto bit = N / 2;
        while (j & bit) { j ^= bit; bit >>= 1; }
        j ^= bit;
        if (i < j) std::swap(x[i], x[j]);
    }
    for (std::size_t length = 2; length <= N; length *= 2) {
        const auto step = std::polar(1.0, tau / length);
        for (std::size_t base = 0; base < N; base += length) {
            Complex root = 1;
            for (std::size_t j = 0; j < length/2; ++j) {
                const auto a = x[base+j], b = root * x[base+j+length/2];
                x[base+j] = a + b;
                x[base+j+length/2] = a - b;
                root *= step;
            }
        }
    }
}
}  // namespace spectral_example
