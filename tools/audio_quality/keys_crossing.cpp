// SPDX-License-Identifier: MIT
// Exercise multiple simultaneous returns, partly completed ramps and very large steps.
#include "keys.hpp"
#include <array>
#include <cstdio>
#include <cstdlib>
#include <cmath>

static void check(bool ok) { if (!ok) std::abort(); }

int main(int argc, char** argv) {
    check(argc == 2);
    auto file = std::fopen(argv[1], "wb");
    check(file != nullptr);
    for (int rate : {32000,44100,48000,96000,192000}) {
        for (int key : {60,96,108,116,120,127}) {
            for (int range : {2,12,48,127}) {
                instrument::Keys voice;
                check(voice.prepare(rate) && voice.setPitchBendRange(range));
                check(voice.start(0,key,1,1));
                std::array<float,1024> out{};
                check(voice.render(out.data(),rate/200));
                for (int bend : {16383,0,16383,8192,4096,15000,8192,0}) {
                    check(voice.setPitchBend(bend));
                    const int count = bend == 0 ? 7 : 127;
                    check(voice.render(out.data(),count));
                    for (int i=0; i<count; ++i) check(std::isfinite(out[i]));
                    check(std::fwrite(out.data(),sizeof(float),count,file)==std::size_t(count));
                }
            }
        }
    }
    check(std::fclose(file)==0);
}
