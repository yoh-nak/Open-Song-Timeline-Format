#include "read_score_file.hpp"
#include <iostream>

int main(int argc, char** argv) {
    if (argc != 5) {
        std::cerr << "Usage: selection_frames SCORE START_TICK END_TICK SAMPLE_RATE_HZ\n";
        return 2;
    }
    try {
        const auto score = ostf_example::snapshot(argv[1], 8 * 1024 * 1024);
        const auto start = ostf_example::limit(argv[2]);
        const auto end = ostf_example::limit(argv[3]);
        const auto rate = ostf_example::limit(argv[4]);
        if (rate > 768000) throw ostf::ByteError("SDK.INVALID_ARGUMENT");
        const auto frames = ostf::ostfElapsedSourceSampleFrames(score, start, end, static_cast<std::uint32_t>(rate));
        std::cout << frames.numerator << '/' << frames.denominator << " frames\n";
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}
