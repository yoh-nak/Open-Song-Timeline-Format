// SPDX-License-Identifier: MIT
// This consumer uses only the installed public API and the C++17 standard library.
#include <portable_dsp/offline_reverb.hpp>
#include <algorithm>
#include <cmath>
#include <cstring>
#include <fstream>
#include <iostream>
#include <iterator>
#include <limits>
#include <stdexcept>

namespace {
using namespace portable_dsp;
using Samples = std::vector<float>;
constexpr auto forward = ReverbDirection::forward, reverse = ReverbDirection::reverse;
constexpr std::size_t first = 97, count = 9601, center = 4800, gap = 1200, extension = 78030;
constexpr unsigned rate = 48000;

#define CHECK(condition) do { if (!(condition)) throw std::runtime_error(#condition); } while (false)

ReverbInput view(const Samples& s, unsigned channels = 1) {
    return {s.data(), s.size()/channels, channels, rate};
}
ReverbPlan plan(ReverbDirection direction) {
    return {first, count, direction, false, false, 150, 25, 650};
}
Samples impulse(std::size_t n = center) {
    Samples x(first + count + 37);
    x[first+n] = .5f;
    return x;
}
ReverbOutput run(ReverbPlan p, ReverbInput input, ReverbInput key = {}) {
    ReverbOutput out;
    CHECK(render_offline_reverb(p, input, out, key));
    return out;
}
void near(float a, double b) { CHECK(std::abs(a-b) < 1e-6); }

void io(ReverbDirection direction) {
    auto p = plan(direction);
    auto x = impulse();
    const auto reference = run(p, view(x));
    x[first-1] = 1;
    x[first+count] = -1;
    const auto original = x;
    CHECK(run(p, view(x)).stereo == reference.stereo && x == original);
    Samples pair(2*x.size());
    pair[2*(first+center)] = .5f;
    pair[2*(first+center)+1] = -.25f;
    auto out = run(p, view(pair, 2));
    const auto dry = 2*(out.dry_offset_frames+center);
    near(out.stereo[dry], .175);
    near(out.stereo[dry+1], -.0875);
    const auto old = out.stereo;
    auto bad = view(x);
    bad.rate_hz = 44100;
    CHECK(!render_offline_reverb(p, bad, out));
    bad = view(x);
    bad.channels = 3;
    CHECK(!render_offline_reverb(p, bad, out));
    bad = view(x);
    bad.frames = first+count-1;
    CHECK(!render_offline_reverb(p, bad, out));
    x[first] = std::numeric_limits<float>::quiet_NaN();
    CHECK(!render_offline_reverb(p, view(x), out));
    p.first_frame = UINT64_MAX;
    CHECK(!render_offline_reverb(p, view(original), out));
    CHECK(out.stereo == old);
}

void sidechain(ReverbDirection direction) {
    auto p = plan(direction);
    auto x = impulse();
    const auto echo = direction == reverse ? center-gap : center+gap;
    x[first+echo] = .25f;
    auto plain = run(p, view(x));
    Samples key(x.size());
    key[first+echo] = 1;
    ReverbOutput out;
    CHECK(!render_offline_reverb(p, view(x), out, view(key)));
    p.duck_wet = true;
    CHECK(!render_offline_reverb(p, view(x), out));
    auto bad = view(key);
    --bad.frames;
    CHECK(!render_offline_reverb(p, view(x), out, bad));
    bad = view(key);
    bad.rate_hz = 44100;
    CHECK(!render_offline_reverb(p, view(x), out, bad));
    auto ducked = run(p, view(x), view(key));
    const auto offset = 2*(ducked.dry_offset_frames + echo);
    const double dry = .25*.35, wet = .5*.32*.65;
    near(plain.stereo[offset], dry+wet);
    near(ducked.stereo[offset], dry+wet*std::pow(10., -18./20));
    for (std::size_t i=0; i<plain.stereo.size(); ++i)
        if (i != offset && i != offset+1) near(plain.stereo[i], ducked.stereo[i]);
    Samples stereo(2*x.size());
    stereo[2*(first+echo)+1] = -1;
    CHECK(run(p, view(x), view(stereo, 2)).stereo == ducked.stereo);
    std::cout << "key frame " << first+echo << ", dry " << dry << ", wet 0 dB to -18 dB"
              << ", mixed " << plain.stereo[offset] << " -> " << ducked.stereo[offset] << '\n';
}

void timing(ReverbDirection direction) {
    auto p = plan(direction);
    auto x = impulse();
    const auto offset = direction == reverse ? extension : 0;
    auto full = run(p, view(x));
    CHECK(full.latency_frames == 0 && full.dry_offset_frames == offset);
    CHECK(full.tail_frames == extension-offset && full.stereo.size() == 2*(count+extension));
    near(full.stereo[2*(offset+center)], .175);
    p.keep_length = true;
    const auto kept = run(p, view(x));
    CHECK(kept.dry_offset_frames == 0 && kept.tail_frames == 0 && kept.stereo.size() == 2*count);
    CHECK(std::equal(kept.stereo.begin(), kept.stereo.end(), full.stereo.begin()+2*offset));
    p.mix_permille = 1000;
    const auto wet = run(p, view(x));
    const auto echo = direction == reverse ? center-gap : center+gap;
    near(wet.stereo[2*echo], .16);
    for (std::size_t n=0; n<count; ++n)
        if (direction == reverse ? n>echo : n<echo) CHECK(wet.stereo[2*n] == 0);
    std::cout << "dry " << offset+center << ", nearest wet " << offset+echo
              << ", aligned dry " << center << ", algorithmic delay 0, pre-delay " << gap << '\n';
}

void tail(ReverbDirection direction) {
    auto p = plan(direction);
    p.mix_permille = 1000;
    const auto x = impulse(direction == reverse ? 0 : count-1);
    const auto out = run(p, view(x));
    const auto hit = direction == reverse ? extension : count-1;
    const auto sample = [&](std::size_t distance) {
        return out.stereo[2*(direction == reverse ? hit-distance : hit+distance)];
    };
    const auto rms = [&](std::size_t begin) {
        double sum = 0;
        for (std::size_t n=begin; n<begin+4800; ++n) sum += double(sample(n))*sample(n);
        return std::sqrt(sum/4800);
    };
    const auto early = rms(gap), late = rms(extension-4799);
    CHECK(late > 0 && late < early*.01);
    CHECK(out.stereo.size()/2 == count+extension);
    std::cout << "export extension " << extension << ", wet RMS near attack " << early
              << ", far edge " << late << '\n';
    p.decay_cs = 20;
    p.pre_ms = 0;
    CHECK(run(p, view(x)).stereo.size()/2 == count+9600+4830);
}

std::string read(const std::string& path) {
    std::ifstream file(path, std::ios::binary);
    CHECK(file.good());
    return {std::istreambuf_iterator<char>(file), {}};
}
void save(const std::string& path, const std::string& data) {
    std::ofstream file(path, std::ios::binary);
    file.write(data.data(), data.size());
    file.close();
    CHECK(file.good());
}
// Only used inside the private temporary directory created by listen.py.
void listen(ReverbDirection direction) {
    const auto raw = read("dry.f32");
    Samples x(240000);
    CHECK(raw.size() == x.size()*sizeof(float));
    std::memcpy(x.data(), raw.data(), raw.size());
    auto p = plan(direction);
    p.first_frame = 0;
    p.frame_count = x.size();
    const auto out = run(p, view(x));
    save(direction == reverse ? "reverse.f32" : "hall.f32",
         {reinterpret_cast<const char*>(out.stereo.data()), out.stereo.size()*sizeof(float)});
}

void replay(ReverbDirection direction, bool restore) {
    const std::string name = direction == reverse ? "reverse" : "hall";
    auto p = plan(direction);
    p.duck_wet = true;
    p.mix_permille = 437;
    const auto x = impulse();
    const auto key = impulse(direction == reverse ? center-gap : center+gap);
    std::string state;
    CHECK(save_reverb_plan(p, state));
    if (restore) {
        ReverbPlan loaded{};
        CHECK(restore_reverb_plan(read(name+".plan"), loaded));
        std::string copy;
        CHECK(save_reverb_plan(loaded, copy) && copy == state);
        for (auto invalid : std::vector<std::string>{state+" ", state+" junk", state.substr(1), "portable-dsp.offline-hall/2 0 1 0 0 0 150 25 650",
                             "portable-dsp.offline-hall/1 0 1 0 0 0 150 25 1001"}) {
            CHECK(!restore_reverb_plan(invalid, loaded));
            CHECK(save_reverb_plan(loaded, copy) && copy == state);
        }
        p = loaded;
    }
    const auto out = run(p, view(x), view(key));
    const std::string pcm(reinterpret_cast<const char*>(out.stereo.data()), out.stereo.size()*sizeof(float));
    if (restore) {
        CHECK(pcm == read(name+".f32"));
        std::cout << name << " restored " << pcm.size() << " identical bytes\n";
    } else {
        save(name+".plan", state);
        save(name+".f32", pcm);
    }
}
} // namespace

int main(int argc, char** argv) try {
    if (argc != 2) return 2;
    const std::string mode = argv[1];
    for (auto direction : {forward, reverse}) {
        std::cout << (direction == reverse ? "reverse " : "forward ") << mode << '\n';
        if (mode == "listen") listen(direction);
        else if (mode == "io") io(direction);
        else if (mode == "sidechain") sidechain(direction);
        else if (mode == "timing") timing(direction);
        else if (mode == "tail") tail(direction);
        else if (mode == "save" || mode == "restore") replay(direction, mode == "restore");
        else return 2;
    }
    return 0;
} catch (const std::exception& error) {
    std::cerr << error.what() << '\n';
    return 1;
}
