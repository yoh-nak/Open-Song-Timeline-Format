// SPDX-License-Identifier: MIT
// Stereo float32 pipe at 48 kHz. The caller supplies silence for the decay.
#include "../standalone/stereo_reverb.hpp"
#include <charconv>
#include <cstdio>
#include <string_view>
#ifdef _WIN32
#include <fcntl.h>
#include <io.h>
#endif

namespace {
using Frame = std::array<float, 2>;
constexpr double pi = 3.14159265358979323846;

class Octave {
    static constexpr int span = 4800;
    std::array<Frame, 31> input{};
    std::array<double, 31> taps{};
    std::array<Frame, span> history{};
    std::array<float, span/2> fade{};
    int cursor = 0, head = 0;

public:
    Octave() {
        // Windowed sinc at 10 kHz before reading at twice the write rate.
        double total = 0;
        for (int n = -15; n <= 15; ++n) {
            const double sinc = n ? std::sin(2*pi*10000*n/48000)/(pi*n) : 20000.0/48000;
            taps[n+15] = sinc*(.5 + .5*std::cos(pi*n/15));
            total += taps[n+15];
        }
        for (auto& tap : taps) tap /= total;
        for (int i = 0; i < span/2; ++i)
            fade[i] = static_cast<float>(.5 - .5*std::cos(2*pi*i/span));
    }

    Frame process(Frame x) {
        input[head] = x;
        Frame shifted{};
        const int age = cursor % (span/2);
        // The two read heads are half a grain apart. Each wraps at zero weight.
        const int a = (cursor + age) % span;
        const int b = (a + span/2) % span;
        for (int ch = 0; ch < 2; ++ch) {
            double filtered = 0;
            for (int i = 0; i < 31; ++i)
                filtered += taps[i]*input[(head + 31 - i)%31][ch];
            shifted[ch] = fade[age]*history[a][ch] + (1-fade[age])*history[b][ch];
            history[cursor][ch] = static_cast<float>(filtered);
        }
        head = (head+1)%31;
        cursor = (cursor+1)%span;
        return shifted;
    }
};

bool parse(std::string_view s, int& value) {
    const auto end = s.data()+s.size();
    const auto r = std::from_chars(s.data(), end, value);
    return r.ec == std::errc{} && r.ptr == end;
}
}  // namespace

int main(int argc, char** argv) {
    int amount{}, decay{}, pre{};
    if (argc != 4 || !parse(argv[1], amount) || !parse(argv[2], decay) ||
        !parse(argv[3], pre) || amount < 0 || amount > 100) return 1;
#ifdef _WIN32
    if (_setmode(_fileno(stdin), _O_BINARY) == -1 ||
        _setmode(_fileno(stdout), _O_BINARY) == -1) return 1;
#endif
    reverb_example::Reverb hall;
    if (!hall.prepare(reverb_example::Space::hall, pre, decay, 8, 100, 100)) return 1;
    Octave octave;
    std::array<Frame, 512> block{};
    while (const auto count = std::fread(block.data(), sizeof(Frame), block.size(), stdin)) {
        for (std::size_t i = 0; i < count && amount; ++i) {
            const auto up = octave.process(block[i]);
            // Half level leaves headroom for the low-pass impulse response.
            for (int ch = 0; ch < 2; ++ch)
                block[i][ch] = .5f*((100-amount)*block[i][ch] + amount*up[ch])/100;
        }
        if (!hall.process(block.data(), count)) return 1;
        if (amount)
            for (std::size_t i = 0; i < count; ++i)
                for (auto& x : block[i]) x *= 2;
        if (std::fwrite(block.data(), sizeof(Frame), count, stdout) != count) return 1;
    }
    return std::ferror(stdin) || std::fflush(stdout) != 0;
}
