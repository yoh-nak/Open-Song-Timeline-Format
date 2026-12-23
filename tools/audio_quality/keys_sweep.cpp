// SPDX-License-Identifier: MIT
// Build twice with the old and new Keys headers on the include path.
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
        int key = rate == 32000 ? 119 : rate == 44100 ? 124 : 125;
        double f = 440 * std::exp2((key - 69) / 12.);
        for (int direction : {1, -1}) {
            instrument::Keys full, base, control;
            check(full.prepare(rate) && base.prepare(rate) && control.prepare(rate));
            check(full.start(0, key, 1, 1) && base.start(0, key, 1, 0));
            check(control.start(0, 69, 1, 1));
            for (int i = 0; i < 2048; ++i) {
                double u = (direction > 0 ? i : 2047-i) / 2047.;
                double bend = 6 * std::log2((.45 + .045*u)*rate/(2*f));
                int value = 8192 + int(std::round(bend * (bend < 0 ? 8192 : 8191)));
                float frame[3];
                check(full.setPitchBend(value) && base.setPitchBend(value));
                check(full.render(frame, 1) && base.render(frame+1, 1) && control.render(frame+2, 1));
                check(std::fwrite(frame, sizeof(float), 3, file) == 3);
            }
        }
    }
    check(std::fclose(file) == 0);
}
