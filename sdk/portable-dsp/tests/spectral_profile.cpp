// SPDX-License-Identifier: MIT
#include <portable_dsp/spectral_profile.hpp>
#include <cstdio>

using namespace portable_dsp;
#define CHECK(x) do { if (!(x)) { std::fprintf(stderr, "failure at %d: %s\n", __LINE__, #x); return 1; } } while (false)

int main() {
    SpectralProfile base, louder, silence;
    SpectrumAnalyzer analyzer;
    SpectrumAnalyzer::Frame f;
    CHECK(!base.bin(0) && !base.compare(louder, 0, 513));
    CHECK(!base.add(f));
    CHECK(analyzer.reset(48000, 91));
    for (int i = 0; i < 2048; ++i) {
        const float x = static_cast<float>(0.25 * std::sin(6.283185307179586 * i / 64));
        if (analyzer.push(x, f) != SpectrumAnalyzer::Status::ready) continue;
        CHECK(base.add(f));
        CHECK(!base.add(f)); // duplicate
        auto scaled = f;
        for (auto& power : scaled.power) power *= 4;
        CHECK(louder.add(scaled));
        scaled.power.fill(0);
        CHECK(silence.add(scaled));
    }
    CHECK(base.windows() == 5 && base.start_frame() == 91 && base.end_frame_exclusive() == 2139);
    CHECK(base.bin_hz() == 46.875 && !base.bin(513));
    const auto band = base.compare(louder, 15, 18);
    CHECK(band && band->change_db);
    CHECK(std::abs(band->reference_power - 0.03125) < 1e-8);
    CHECK(std::abs(*band->change_db - 6.02059991328) < 1e-9);
    const auto reverse = louder.compare(base, 0, 513);
    CHECK(reverse && reverse->change_db && std::abs(*reverse->change_db + *band->change_db) < 1e-9);
    const auto quiet = base.compare(silence, 0, 513);
    CHECK(quiet && !quiet->change_db && quiet->measured_power == 0);
    CHECK(!silence.compare(base, 0, 513)->change_db);
    CHECK(!base.compare(louder, 1, 1) && !base.compare(louder, 0, 514));

    // A bad last bin must not partially update the profile or consume the next hop.
    f.start_frame += 256;
    f.end_frame_exclusive += 256;
    f.power.fill(1);
    f.power.back() = NAN;
    CHECK(!base.add(f) && base.windows() == 5 && base.bin(0)->max_power < 1e-10);
    f.power.back() = -1;
    CHECK(!base.add(f));
    f.power.back() = INFINITY;
    CHECK(!base.add(f));
    f.power.back() = 1;
    auto gap = f;
    gap.start_frame += 256;
    gap.end_frame_exclusive += 256;
    CHECK(!base.add(gap));
    gap = f;
    gap.bin_hz = 44100.0 / 1024;
    CHECK(!base.add(gap));
    SpectralProfile other;
    CHECK(other.add(gap) && !base.compare(other, 0, 1));
    CHECK(base.add(f));
    CHECK(base.bin(0)->max_start_frame == f.start_frame);
    base.reset();
    CHECK(!base.windows() && !base.bin(0) && !base.bin_hz() && !base.start_frame());
    CHECK(base.add(f));
    for (double power : {4.0, 4.0, 3.0}) {
        f.start_frame += 256;
        f.end_frame_exclusive += 256;
        f.power[0] = power;
        CHECK(base.add(f));
    }
    CHECK(base.bin(0)->mean_power == 3 && base.bin(0)->max_power == 4);
    CHECK(base.bin(0)->max_start_frame == base.start_frame() + 256);
    CHECK(base.compare(louder, 0, 1)); // independent durations
    std::puts("profile: 5 windows, 3-bin power 0.03125, +6.020600 dB; invalid inputs rejected");
}
