// SPDX-License-Identifier: MIT
// One mono float32 stream. Each inverse transform contributes at its own sample offset.
#include "spectral_synthesis.hpp"
#include <vector>

using namespace spectral_example;

int main(int argc, char** argv) {
    // Rate, input length, two crossover frequencies (Hz), three delays (frames).
    std::array<unsigned, 7> args{};
    if (argc != 8) return 1;
    for (int i = 0; i < 7; ++i)
        if (!number(argv[i+1], args[i])) return 1;
    const auto [rate, count, low, high, bass, mid, treble] = args;
    const std::array<unsigned, 3> delays{bass, mid, treble};
    const auto longest = std::max({bass, mid, treble});
    if (rate < 16000 || rate > 96000 || !low || low >= high || high >= rate/2 ||
        longest > 3*rate || count > 0x7fffffffU) return 1;
#ifdef _WIN32
    if (_setmode(_fileno(stdin), _O_BINARY) == -1 ||
        _setmode(_fileno(stdout), _O_BINARY) == -1) return 1;
#endif
    Analyzer analyzer;
    Analyzer::Frame frame;
    if (!analyzer.reset(rate)) return 1;
    constexpr auto pad = N-H;
    const auto end = pad + count + longest + ((bass == mid && mid == treble) ? 0 : N-1);
    std::vector<double> ring(N + longest);
    std::array<double, N> window{};
    for (std::size_t i = 0; i < N; ++i)
        window[i] = (.5 - .5*std::cos(tau*i/N)) / (1.5*N);
    for (std::size_t i = 0; i < pad; ++i)
        if (analyzer.push(0, frame) == Analyzer::Status::invalid) return 1;
    for (std::size_t start = 0; start < end; start += H) {
        if (start < pad + count) {
            for (std::size_t i = 0; i < H; ++i) {
                float sample = 0;
                if (start+i < count && std::fread(&sample, sizeof sample, 1, stdin) != 1) return 1;
                if (analyzer.push(sample, frame) == Analyzer::Status::invalid) return 1;
            }
            for (unsigned band = 0; band < 3; ++band) {
                std::array<Complex, N> bins{};
                for (std::size_t k = 0; k < Analyzer::bins; ++k) {
                    const auto hz = k * frame.bin_hz;
                    if ((hz < low ? 0U : hz < high ? 1U : 2U) != band) continue;
                    bins[k] = frame.spectrum[k];
                    if (k && k < N/2) bins[N-k] = std::conj(bins[k]);
                }
                inverse(bins);
                for (std::size_t i = 0; i < N; ++i)
                    ring[(start + delays[band] + i) % ring.size()] += window[i]*bins[i].real();
            }
        }
        std::array<float, H> output{};
        for (std::size_t i = 0; i < H; ++i) {
            auto& value = ring[(start+i)%ring.size()];
            output[i] = static_cast<float>(value);
            value = 0;
        }
        if (start >= pad) {
            const auto n = std::min(H, end-start);
            if (std::fwrite(output.data(), sizeof(float), n, stdout) != n) return 1;
        }
    }
    return std::fflush(stdout) != 0;
}
