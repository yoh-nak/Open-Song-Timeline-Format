// SPDX-License-Identifier: MIT
#include "keys.hpp"
#include <algorithm>
#include <array>
#include <chrono>
#include <cstdio>
#include <cstdlib>

int main() {
    using Clock = std::chrono::steady_clock;
    for (int key : {36, 48}) {
        instrument::Keys initial;
        if (!initial.prepare(48000)) return 1;
        for (int i=0; i<16; ++i)
            if (!initial.start(i,key + (key == 36 ? 6*i : 4*i),.8,1)) return 1;
        std::array<float,256> samples{};
        std::array<double,101> elapsed{};
        volatile float sink = 0;
        for (int n=-10; n<101; ++n) {
            auto keys = initial;
            auto start = Clock::now();
            for (int i=0; i<4; ++i) {
                if (!keys.setPitchBend(i%2 ? 8192 : 16383) ||
                    !keys.render(samples.data(),samples.size())) return 1;
                sink += samples[255];
            }
            auto stop = Clock::now();
            if (n>=0) elapsed[n]=std::chrono::duration<double,std::micro>(stop-start).count();
        }
        std::sort(elapsed.begin(),elapsed.end());
        std::printf("%d %.3f %.3f\n", key, elapsed[50], elapsed[95]);
    }
}
