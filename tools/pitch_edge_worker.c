/* SPDX-License-Identifier: MIT */
/* Private offline study worker. Both ends are ordered from outside to inside.
   Input: two pairs of original and edited PCM16LE windows including one
   context sample. Output: step byte + 441 samples per end, only on success. */
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifdef _WIN32
#include <fcntl.h>
#include <io.h>
#endif

enum { EDGE = 441, GUARD = 1103, COUNT = GUARD + 1 };

static int peak(const int16_t *x, int width) {
    int result = 0;
    for (int i = 1; i <= width; ++i) {
        int step = abs((int)x[i] - x[i-1]);
        if (step > result) result = step;
    }
    return result;
}

static double energy(const int16_t *x) {
    double total = 0;
    for (int i = 1; i <= EDGE; ++i) total += (double)x[i] * x[i];
    return total;
}

static int protect(const int16_t *source, int16_t *base, int smooth) {
    if (source[0] != base[0] || source[1] != base[1]) return -1;
    const int limit = peak(source, EDGE);
    const double power = energy(base);
    if (!power || peak(base, EDGE) <= limit) return 0;

    int16_t trial[COUNT];
    memcpy(trial, base, sizeof trial);
    for (int step = 1; step <= 16; ++step) {
        for (int i = 1; i <= EDGE; ++i) {
            if (smooth) {
                /* Read only the verified first pass, never a preceding trial sample. */
                if (i == 1 || i == EDGE) continue;
                const double w = (1 - cos(2 * 3.141592653589793 * (i-1) / (EDGE-1))) / 2;
                const double delta = w * (base[i-1] - 2 * base[i] + base[i+1]) / 4;
                trial[i] = (int16_t)nearbyint(base[i] + (step / 16.0) * delta);
                continue;
            }
            const double mix = (step / 16.0) * (1 + cos(3.141592653589793 * (i-1) / EDGE)) / 2;
            /* The standalone process starts in round-to-nearest, ties-to-even. */
            trial[i] = (int16_t)nearbyint(base[i] + mix * (source[i] - base[i]));
        }
        if (peak(trial, EDGE) > limit || peak(trial, GUARD) > peak(base, GUARD)) continue;
        const double candidate = energy(trial);
        if (candidate && fabs(10 * log10(candidate / power)) <= 0.25) {
            memcpy(base, trial, sizeof trial);
            return step;
        }
    }
    return 0;
}

static int increase(const int16_t *source, const int16_t *samples) {
    int maximum = 0;
    for (int i = 1; i <= GUARD; ++i) {
        int delta = abs(samples[i] - samples[i-1]) - abs(source[i] - source[i-1]);
        if (delta > maximum) maximum = delta;
    }
    return maximum;
}

/* 44.1 kHz transition study. Index 1 is the first changed sample inward.
   The output flag is 1 for the selected fade, 0 for the unchanged render. */
static int transition(const int16_t *source, int16_t *base) {
    if (source[0] != base[0] || source[1] == base[1]) return -1;
    int16_t trial[COUNT];
    memcpy(trial, base, sizeof trial);
    for (int i = 1; i <= 44; ++i) {
        const double mix = (1 - cos(3.141592653589793 * i / 45)) / 2;
        trial[i] = (int16_t)nearbyint(source[i] + mix * (base[i] - source[i]));
    }
    int first = 1;
    while (first < COUNT && trial[first] == source[first]) ++first;
    if (first == COUNT || abs(trial[first] - source[first]) >= abs(base[1] - source[1])
        || peak(trial, GUARD) > peak(base, GUARD)
        || increase(source, trial) > increase(source, base)) return 0;
    const double old_power = energy(base), new_power = energy(trial);
    if (!old_power || !new_power || fabs(10 * log10(new_power / old_power)) > 0.25) return 0;
    memcpy(base, trial, sizeof trial);
    return 1;
}

static int read_window(int16_t *samples) {
    for (int i = 0; i < COUNT; ++i) {
        int lo = getchar();
        int hi = getchar();
        if (lo == EOF || hi == EOF) return 0;
        int bits = lo + 256 * hi;
        samples[i] = (int16_t)(bits >= 32768 ? bits - 65536 : bits);
    }
    return 1;
}

int main(int argc, char **argv) {
    const int smooth = argc == 2 && !strcmp(argv[1], "--smooth");
    const int fade = argc == 2 && !strcmp(argv[1], "--transition");
    if (argc != 1 && !smooth && !fade) return 2;
#ifdef _WIN32
    if (_setmode(_fileno(stdin), _O_BINARY) == -1 ||
        _setmode(_fileno(stdout), _O_BINARY) == -1) return 3;
#endif
    int16_t original[COUNT], edited[2][COUNT];
    int steps[2];
    for (int end = 0; end < 2; ++end) {
        if (!read_window(original) || !read_window(edited[end])) return 2;
        steps[end] = fade ? transition(original, edited[end]) : protect(original, edited[end], smooth);
        if (steps[end] < 0) return 2;
    }
    if (getchar() != EOF || ferror(stdin)) return 2;
    for (int end = 0; end < 2; ++end) {
        putchar(steps[end]);
        for (int i = 1; i <= EDGE; ++i) {
            uint16_t value = (uint16_t)edited[end][i];
            putchar(value & 255);
            putchar(value >> 8);
        }
    }
    return fflush(stdout) || ferror(stdout) ? 3 : 0;
}
