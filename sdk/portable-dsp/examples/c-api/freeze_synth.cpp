// SPDX-License-Identifier: MIT
// Offline mono helper. Native float32 pipe in and out, one capture per call.
#include <portable_dsp/spectrum_analyzer.hpp>
#include <charconv>
#include <cstdio>
#include <string_view>
#ifdef _WIN32
#include <fcntl.h>
#include <io.h>
#endif

namespace {
using Analyzer = portable_dsp::SpectrumAnalyzer;
using Complex = std::complex<double>;
constexpr auto N = Analyzer::size, H = Analyzer::hop;
constexpr double tau = 6.2831853071795864769;

bool number(std::string_view text, unsigned& value) {
    const auto end = text.data() + text.size();
    const auto result = std::from_chars(text.data(), end, value);
    return result.ec == std::errc{} && result.ptr == end;
}

void inverse(std::array<Complex, N>& x) {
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
}  // namespace

int main(int argc, char** argv) {
    unsigned rate{}, count{};
    if (argc != 3 || !number(argv[1], rate) || !number(argv[2], count) ||
        rate < 16000 || rate > 96000 || !count || count > 30*rate) return 1;
#ifdef _WIN32
    if (_setmode(_fileno(stdin), _O_BINARY) == -1 ||
        _setmode(_fileno(stdout), _O_BINARY) == -1) return 1;
#endif
    Analyzer analyzer;
    Analyzer::Frame frame;
    if (!analyzer.reset(rate)) return 1;
    decltype(frame.spectrum) previous{}, advance{};
    for (std::size_t i = 0; i < N+H; ++i) {
        float sample;
        if (std::fread(&sample, sizeof sample, 1, stdin) != 1) return 1;
        const auto status = analyzer.push(sample, frame);
        if (status == Analyzer::Status::invalid) return 1;
        if (i+1 == N) previous = frame.spectrum;
    }
    for (std::size_t k = 0; k < Analyzer::bins; ++k) {
        const auto delta = frame.spectrum[k] * std::conj(previous[k]);
        advance[k] = std::abs(delta) > 0 ? delta / std::abs(delta) : std::polar(1.0, tau*k*H/N);
    }
    std::array<double, N> overlap{}, window{};
    for (std::size_t i = 0; i < N; ++i)
        window[i] = .5 - .5*std::cos(tau*i/N);
    // Last captured window ends at time zero. Prime all overlapping windows
    // before emitting the first extrapolated frame.
    for (std::size_t start = 0; start < N+count; start += H) {
        std::array<Complex, N> x{};
        for (std::size_t k = 0; k < Analyzer::bins; ++k) {
            x[k] = frame.spectrum[k];
            if (k && k < N/2) x[N-k] = std::conj(x[k]);
            frame.spectrum[k] *= advance[k];
        }
        inverse(x);
        // Four overlapping periodic Hann windows have squared sum 3/2.
        for (std::size_t i = 0; i < N; ++i)
            overlap[(start+i)%N] += x[i].real()*window[i]/(1.5*N);
        std::array<float, H> block{};
        for (std::size_t i = 0; i < H; ++i) {
            auto& value = overlap[(start+i)%N];
            block[i] = static_cast<float>(value);
            value = 0;
        }
        if (start >= N) {
            const auto size = std::min(H, N+count-start);
            if (std::fwrite(block.data(), sizeof(float), size, stdout) != size) return 1;
        }
    }
    return std::fflush(stdout) != 0;
}
