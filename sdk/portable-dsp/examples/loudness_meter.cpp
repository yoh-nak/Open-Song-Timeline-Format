// SPDX-License-Identifier: MIT
#include <portable_dsp/loudness_meter.hpp>
#include <cstdio>
#include <charconv>
#include <cstring>
#include <iomanip>
#include <iostream>
#ifdef _WIN32
#include <fcntl.h>
#include <io.h>
#endif

namespace {
void field(const char* name, std::optional<double> value) {
    std::cout << ",\"" << name << "\":";
    if (value) std::cout << *value;
    else std::cout << "null";
}

// Native float pipe for the companion WAV reader on this machine.
int from_pipe(const char* channels, const char* frames, bool trace, unsigned rate, const char* origin) {
    const unsigned step = rate / 10;
    if (std::strcmp(channels, "1") && std::strcmp(channels, "2")) return 2;
    const unsigned count = channels[0] - '0';
    std::uint32_t length{};
    const char* end = frames + std::strlen(frames);
    const auto parsed = std::from_chars(frames, end, length);
    portable_dsp::LoudnessMeter meter;
    std::uint64_t start{};
    if (origin) {
        const auto last = origin + std::strlen(origin);
        const auto value = std::from_chars(origin, last, start);
        if (value.ec != std::errc{} || value.ptr != last || start > 9007199254740991ULL - length) return 2;
    }
    if (parsed.ec != std::errc{} || parsed.ptr != end || !meter.reset_selection(rate, count, start, length)) return 2;
#ifdef _WIN32
    if (_setmode(_fileno(stdin), _O_BINARY) == -1) return 2;
#endif
    std::array<float, 8192> buffer{};
    std::vector<portable_dsp::LoudnessMeter::Reading> history;
    if (trace && length > 120 * rate) return 2;
    for (std::uint32_t left = length; left;) {
        auto n = std::min<std::uint32_t>(4096, left);
        if (trace) n = std::min(n, step - (length-left) % step);
        if (std::fread(buffer.data(), sizeof(float), n*count, stdin) != n*count ||
            !meter.push(buffer.data(), n)) return 2;
        left -= n;
        if (trace && (length-left) % step == 0) history.push_back(*meter.read());
    }
    if (std::fgetc(stdin) != EOF || std::ferror(stdin)) return 2;
    const auto r = meter.read();
    if (!r) return 2;
    std::cout << std::setprecision(17) << "{\"sampleRateHz\":" << rate << ",\"channels\":" << count
              << ",\"frames\":" << r->frames << ",\"loudnessEndFrame\":" << r->loudness_end_frame
              << ",\"blocks\":" << r->blocks << ",\"gatedBlocks\":" << r->gated_blocks
              << ",\"samplePeak\":" << r->sample_peak << ",\"truePeak\":" << r->true_peak;
    if (origin) {
        const auto p = *meter.progress();
        const auto caps = meter.capabilities(rate, count);
        std::cout << R"(,"contract":")" << meter.contract << R"(","mode":"offline","layout":")"
                  << (count == 1 ? "M" : "LR") << R"(","requested":[)" << start << ',' << p.limit_end
                  << R"(],"processed":[)" << start << ',' << p.processed_end
                  << R"(],"grid100msEnd":)" << p.loudness_end << R"(,"grid10msEnd":)" << p.maxima_end
                  << R"(,"playbackMask":)" << caps.playback << R"(,"offlineMask":)" << caps.offline
                  << R"(,"units":{"time":"frame","loudness":"LUFS","range":"LU","peak":"linearFS","truePeakDbtp":"dBTP"})";
    }
    const auto range = meter.read_range();
    std::cout << R"(,"lraWindows":)" << range.windows << R"(,"lraGatedWindows":)" << range.gated_windows;
    field("lraLowLufs", range.low_lufs);
    field("lraHighLufs", range.high_lufs);
    field("loudnessRangeLu", range.range_lu);
    field("momentaryLufs", r->momentary_lufs);
    field("shortTermLufs", r->short_term_lufs);
    field("integratedLufs", r->integrated_lufs);
    field("maxMomentaryLufs", r->max_momentary_lufs);
    field("maxMomentaryStartFrame", r->max_momentary_start_frame);
    field("maxShortTermLufs", r->max_short_term_lufs);
    field("maxShortTermStartFrame", r->max_short_term_start_frame);
    field("truePeakDbtp", r->true_peak_dbtp);
    if (trace) {
        std::cout << R"(,"trace":[)";
        bool first = true;
        for (const auto& row : history) {
            std::cout << (first ? "[" : ",[");
            first = false;
            bool comma = false;
            for (auto v : {row.momentary_lufs, row.short_term_lufs, row.max_momentary_lufs, row.max_short_term_lufs}) {
                if (comma) std::cout << ',';
                comma = true;
                if (v) std::cout << *v;
                else std::cout << "null";
            }
            std::cout << ']';
        }
        std::cout << ']';
    }
    std::cout << "}\n";
    return 0;
}
}  // namespace

int main(int argc, char** argv) {
    const bool report = argc == 6 && std::strcmp(argv[1], "--report") == 0;
    if (report || argc == 4 || argc == 5) {
        const bool trace = std::strcmp(argv[1], "--trace") == 0;
        if (!report && !trace && std::strcmp(argv[1], "--native-float") != 0) return 2;
        // Legacy calls without an explicit rate always mean 48 kHz.
        const char* rate = argc >= 5 ? argv[4] : "48000";
        if (std::strcmp(rate, "44100") && std::strcmp(rate, "48000")) return 2;
        return from_pipe(argv[2], argv[3], trace, std::strcmp(rate, "44100") == 0 ? 44100 : 48000, report ? argv[5] : nullptr);
    }
    if (argc != 1) return 2;
    portable_dsp::LoudnessMeter meter;
    constexpr double tau = 6.2831853071795864769;
    constexpr unsigned n = 48000 * 3;
    std::vector<float> pcm(n);
    // Reduce a 997 Hz mono tone by 40 dB for the final second.
    for (unsigned i = 0; i < n; ++i)
        pcm[i] = static_cast<float>(std::sin(tau*997*i/48000) * (i < 96000 ? 0.1 : 0.001));
    if (!meter.reset(48000, 1, n) || !meter.push(pcm.data(), n)) return 1;
    const auto programme = meter.read();
    if (!programme || !programme->momentary_lufs || !programme->short_term_lufs ||
        !programme->integrated_lufs) return 1;
    std::printf("M %.4f, S %.4f, I %.4f LUFS, %u/%u blocks\n",
                *programme->momentary_lufs, *programme->short_term_lufs,
                *programme->integrated_lufs, programme->gated_blocks, programme->blocks);

    // Unit-peak 12 kHz sine, 45 degree initial phase and short fades.
    for (unsigned i = 0; i < n; ++i) {
        const double fade = std::min({1.0, i/4800.0, (n-1-i)/4800.0});
        pcm[i] = static_cast<float>(fade * std::sin(tau*(0.25*i+0.125)));
    }
    if (!meter.reset(48000, 1, n) || !meter.push(pcm.data(), n)) return 1;
    const auto peak = meter.read();
    if (!peak || !peak->true_peak_dbtp) return 1;
    std::printf("Sample %.4f dBFS, 4x true peak %.4f dBTP\n",
                20*std::log10(peak->sample_peak), *peak->true_peak_dbtp);
}
