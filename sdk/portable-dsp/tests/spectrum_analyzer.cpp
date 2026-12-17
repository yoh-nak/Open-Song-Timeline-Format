// SPDX-License-Identifier: MIT
#include <portable_dsp/spectrum_analyzer.hpp>
#include <cstdio>
#include <numeric>

using Analyzer = portable_dsp::SpectrumAnalyzer;
using Status = Analyzer::Status;
constexpr double tau = 6.2831853071795864769;
#define CHECK(test) do { if (!(test)) { std::fprintf(stderr, "failed line %d: %s\n", __LINE__, #test); return 1; } } while (false)

int main() {
    Analyzer analyzer;
    Analyzer::Frame frame;
    CHECK(analyzer.push(0, frame) == Status::invalid);
    CHECK(analyzer.reset(48000, 73));
    CHECK(!analyzer.reset(0));
    CHECK(!analyzer.reset(48000, UINT64_MAX - 1023));
    std::array<float, 2048> pcm{};
    for (std::size_t i = 0; i < pcm.size(); ++i)
        pcm[i] = static_cast<float>(0.5 * std::sin(tau * 16 * i / 1024)
                                   + 0.25 * std::cos(tau * 64 * i / 1024));
    std::size_t reports = 0;
    for (std::size_t i = 0; i < pcm.size(); ++i) {
        if (i == 931) {
            CHECK(analyzer.push(NAN, frame) == Status::invalid);
            CHECK(analyzer.push(INFINITY, frame) == Status::invalid);
        }
        const auto status = analyzer.push(pcm[i], frame);
        if (i + 1 != 1024 + reports * 256) {
            CHECK(status == Status::collecting);
            CHECK(frame.end_frame_exclusive == (reports ? 73 + 1024 + (reports - 1) * 256 : 0));
            continue;
        }
        CHECK(status == Status::ready);
        CHECK(frame.start_frame == 73 + reports * 256 && frame.end_frame_exclusive == 74 + i);
        CHECK(frame.bin_hz == 46.875);
        CHECK(std::abs(frame.amplitude[16] - 0.5) < 1e-7);
        CHECK(std::abs(frame.amplitude[64] - 0.25) < 1e-7);
        CHECK(std::abs(frame.rms - std::sqrt(0.15625)) < 1e-7);
        CHECK(std::abs(frame.peak - 0.75) < 1e-7);
        const double power = std::accumulate(frame.power.begin(), frame.power.end(), 0.0);
        CHECK(std::abs(power - 0.15625) < 1e-7);
        ++reports;
    }
    CHECK(reports == 5);
    std::printf("%zu frames, 750 Hz %.6f, 3000 Hz %.6f, peak %.6f, RMS %.6f\n",
                reports, frame.amplitude[16], frame.amplitude[64], frame.peak, frame.rms);

    // Compare every complex bin against a direct DFT on a nonperiodic overlapping window.
    CHECK(analyzer.reset(44100));
    for (std::size_t i = 0; i < 1280; ++i) {
        pcm[i] = static_cast<float>(std::sin(0.00051 * i * i));
        const auto state = analyzer.push(pcm[i], frame);
        CHECK(state == ((i == 1023 || i == 1279) ? Status::ready : Status::collecting));
    }
    CHECK(frame.start_frame == 256 && frame.bin_hz == 44100.0 / 1024);
    double worst = 0;
    for (std::size_t k = 0; k <= 512; ++k) {
        std::complex<double> expected{};
        for (std::size_t i = 0; i < 1024; ++i) {
            const double phase = tau * i / 1024;
            expected += pcm[256 + i] * (0.5 - 0.5 * std::cos(phase))
                        * std::complex<double>(std::cos(k * phase), -std::sin(k * phase));
        }
        worst = std::max(worst, std::abs(expected - frame.spectrum[k]));
    }
    CHECK(worst < 1e-8);
    std::printf("maximum DFT error %.3g\n", worst);
    for (int mode = 0; mode < 3; ++mode) {
        CHECK(analyzer.reset(48000, UINT64_MAX - 1024));
        for (int i = 0; i < 1024; ++i) {
            const float x = mode == 0 ? 0.f : (mode == 2 && i % 2 ? -1.5f : 1.5f);
            CHECK(analyzer.push(x, frame) == (i == 1023 ? Status::ready : Status::collecting));
        }
        CHECK(frame.end_frame_exclusive == UINT64_MAX);
        CHECK(analyzer.push(0, frame) == Status::invalid);
        CHECK(std::abs(frame.amplitude[mode == 2 ? 512 : 0] - (mode ? 1.5 : 0)) < 1e-10);
        CHECK(frame.rms == (mode ? 1.5 : 0));
    }
}
