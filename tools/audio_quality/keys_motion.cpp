// SPDX-License-Identifier: MIT
// One file per build. Frames contain full Keys, fundamental only and A4.
#include "keys.hpp"
#include <cmath>
#include <cstdio>
#include <cstdlib>

static void check(bool ok) { if (!ok) std::abort(); }

int main(int argc, char** argv) {
    check(argc == 2);
    auto file = std::fopen(argv[1], "wb");
    check(file != nullptr);
    for (int rate : {32000, 44100, 48000}) {
        const int key = rate == 32000 ? 119 : rate == 44100 ? 124 : 125;
        const double f = 440 * std::exp2((key - 69) / 12.);
        for (int stride : {16, 64, 128, 0}) {
            for (int direction : {1, -1}) {
                instrument::Keys full, base, control;
                check(full.prepare(rate) && base.prepare(rate) && control.prepare(rate));
                check(full.start(0, key, 1, 1) && base.start(0, key, 1, 0));
                check(control.start(0, 69, 1, 1));
                if (!stride) {
                    const double speed = direction > 0 ? 6 : 10;
                    check(full.setVibrato(speed, 100) && base.setVibrato(speed, 100));
                    check(full.setModulation(127) && base.setModulation(127));
                }
                for (int i = 0; i < 8192; ++i) {
                    if (!i || (stride && i % stride == 0)) {
                        const double u = (direction > 0 ? i : 8191-i) / 8191.;
                        const double target = stride ? .45 + .045*u : .47;
                        const double bend = 6 * std::log2(target*rate/(2*f));
                        const int value = 8192 + int(std::round(bend * (bend < 0 ? 8192 : 8191)));
                        check(full.setPitchBend(value) && base.setPitchBend(value));
                    }
                    float frame[3];
                    check(full.render(frame, 1) && base.render(frame+1, 1) && control.render(frame+2, 1));
                    check(std::fwrite(frame, sizeof(float), 3, file) == 3);
                }
            }
        }
    }
    check(std::fclose(file) == 0);
}
