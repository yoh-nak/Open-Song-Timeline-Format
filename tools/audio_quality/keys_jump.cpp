// SPDX-License-Identifier: MIT
#include "keys.hpp"
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdio>
#include <cstdlib>

static void check(bool ok) { if (!ok) std::abort(); }

int main(int argc, char** argv) {
    check(argc == 2);
    auto file = std::fopen(argv[1], "wb");
    check(file != nullptr);
    std::printf("Keys bytes: %zu\n", sizeof(instrument::Keys));
    for (int rate : {32000,44100,48000,96000,192000}) {
        for (int partial = 2; partial <= 6; ++partial) {
            for (int offset = 0; offset < 16; ++offset) {
                const double f = .49*rate/partial;
                const int key = std::min(127, int(std::round(69+12*std::log2(f/440))));
                const double hz = 440*std::exp2((key-69)/12.);
                auto bend = [&](double r) {
                    const double value = std::log2(r*rate/(partial*hz))/4;
                    return 8192 + int(std::round(value*(value < 0 ? 8192 : 8191)));
                };
                instrument::Keys voice;
                check(voice.prepare(rate) && voice.setPitchBendRange(48));
                check(voice.setPitchBend(bend(.49)) && voice.start(0,key,1,1));
                std::array<float, 1024> warm{};
                check(voice.render(warm.data(),rate/200+offset));
                auto split = voice;
                std::array<float,64> a{}, b{};
                check(voice.setPitchBend(bend(.45)) && split.setPitchBend(bend(.45)));
                check(voice.render(a.data(),64));
                check(split.render(b.data(),3) && split.render(b.data()+3,5) &&
                      split.render(b.data()+8,56) && a==b);
                check(std::fwrite(a.data(),sizeof(float),64,file)==64);
                check(voice.setPitchBend(bend(.49)) && voice.render(a.data(),64));
                check(std::fwrite(a.data(),sizeof(float),64,file)==64);
            }
        }
    }
    check(std::fclose(file)==0);
}
