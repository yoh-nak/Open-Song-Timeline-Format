// SPDX-License-Identifier: MIT
#include <portable_dsp/stereo_analyzer.hpp>
#include <cstdio>

using Meter = portable_dsp::StereoAnalyzer;
using Status = Meter::Status;
constexpr double pi = 3.14159265358979323846;
#define CHECK(x) do { if (!(x)) { std::fprintf(stderr, "failure at line %d: %s\n", __LINE__, #x); return 1; } } while (false)

int main() {
    Meter meter;
    Meter::Frame f;
    CHECK(meter.push(0, 0, f) == Status::invalid);
    for (int mode = 0; mode < 6; ++mode) {
        CHECK(meter.reset(48000, 73));
        for (int i = 0; i < 1024; ++i) {
            const float a = static_cast<float>(std::sin(2 * pi * i / 64));
            const float b = static_cast<float>(std::cos(2 * pi * i / 64));
            const float right[] = {a, -a, b, -b, 0, a * 1e-7f};
            CHECK(meter.push(a, right[mode], f) == (i == 1023 ? Status::ready : Status::collecting));
        }
        CHECK(f.start_frame == 73 && f.end_frame_exclusive == 1097 && f.bin_hz == 46.875);
        const auto phase = f.spectrum[16].phase_rad;
        CHECK(!f.spectrum[100].phase_rad);
        if (mode == 4) {
            CHECK(!f.correlation && !phase && f.mid_rms == f.side_rms);
        } else if (mode == 5) {
            CHECK(f.correlation && *f.correlation > 0.999999 && !phase);
        } else {
            CHECK(f.correlation && phase);
            if (mode == 0) CHECK(*f.correlation > 0.999999 && f.side_rms == 0 && std::abs(*phase) < 1e-10);
            if (mode == 1) CHECK(*f.correlation < -0.999999 && f.mid_rms == 0 && std::abs(std::abs(*phase)-pi) < 1e-10);
            if (mode >= 2) {
                CHECK(std::abs(*f.correlation) < 1e-8);
                CHECK(std::abs(*phase - (mode == 2 ? pi/2 : -pi/2)) < 1e-8);
            }
        }
    }

    // Independent time-domain sums and a direct Hann DFT on overlapping windows.
    CHECK(meter.reset(44100, 91));
    std::array<float, 3072> left{}, right{};
    int reports = 0;
    for (std::size_t i = 0; i < left.size(); ++i) {
        left[i] = static_cast<float>(0.1 + std::sin(i * 0.023) * (i < 1400 ? 1.7 : 0.2));
        right[i] = static_cast<float>(0.4 * std::cos(i * 0.137) - left[i] * 0.3);
        if (i == 1023 || i == 1601) {
            const auto old = f.end_frame_exclusive;
            CHECK(!meter.reset(0) && !meter.reset(48000, UINT64_MAX - 1023));
            CHECK(meter.push(0, NAN, f) == Status::invalid);
            CHECK(meter.push(INFINITY, 0, f) == Status::invalid && f.end_frame_exclusive == old);
        }
        const auto status = meter.push(left[i], right[i], f);
        if (i + 1 != 1024 + reports * 256u) {
            CHECK(status == Status::collecting);
            continue;
        }
        CHECK(status == Status::ready);
        const auto offset = i + 1 - 1024;
        CHECK(f.start_frame == 91 + offset && f.end_frame_exclusive == 92 + i);
        double ll = 0, rr = 0, lr = 0, mm = 0, ss = 0;
        std::complex<double> mid{}, side{};
        for (std::size_t j = 0; j < 1024; ++j) {
            const double a = left[offset+j], b = right[offset+j];
            ll += a*a;
            rr += b*b;
            lr += a*b;
            mm += (a+b)*(a+b)/4;
            ss += (a-b)*(a-b)/4;
            const double t = 2*pi*j/1024;
            const auto phasor = std::polar(0.5-0.5*std::cos(t), -22*t);
            mid += (a+b)*0.5*phasor;
            side += (a-b)*0.5*phasor;
        }
        CHECK(f.correlation && std::abs(*f.correlation - lr/std::sqrt(ll*rr)) < 1e-11);
        CHECK(std::abs(f.mid_rms - std::sqrt(mm/1024)) < 1e-11);
        CHECK(std::abs(f.side_rms - std::sqrt(ss/1024)) < 1e-11);
        CHECK(std::abs(f.spectrum[22].mid_power - std::norm(mid)/196608) < 1e-11);
        CHECK(std::abs(f.spectrum[22].side_power - std::norm(side)/196608) < 1e-11);
        ++reports;
    }
    CHECK(reports == 9);
    CHECK(meter.reset(48000, UINT64_MAX - 1024));
    for (int i = 0; i < 1024; ++i)
        CHECK(meter.push(0, 0, f) == (i == 1023 ? Status::ready : Status::collecting));
    CHECK(!f.correlation && !f.spectrum[22].phase_rad && f.mid_rms == 0 && f.side_rms == 0);
    CHECK(meter.push(0, 0, f) == Status::invalid && f.end_frame_exclusive == UINT64_MAX);
    std::puts("Stereo: 6 channel pairs, 9 overlapping windows, invalid pairs, silence and clock limit passed");
}
