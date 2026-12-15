// SPDX-License-Identifier: MIT
#include "note_audition.hpp"
#include "../common/ump_indexed_notes.hpp"

#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <limits>
#include <string_view>
#include <vector>

namespace {

using namespace note_audition;

// Preparation for one confirmed Group 4 / Channel 3 route. No score IDs cross this boundary.
bool prepare_events(std::vector<SineVoiceEvent>& events, std::size_t frame_count) {
    portable_dsp_example::UmpIndexedNotes notes;
    events.reserve(max_packets);
    std::size_t previous = 0;
    for (std::size_t packet = 0;; ++packet) {
        std::cin >> std::ws;
        if (std::cin.eof()) {
            return !events.empty() && notes.idle();
        }
        std::size_t frame{};
        std::uint32_t header{}, value{};
        if (packet == max_packets || !(std::cin >> std::dec >> frame >> std::hex >> header >> value) ||
            frame < previous || frame >= frame_count ||
            !notes.receive(frame, header, value, 1.0f, sample_rate / 2.0, [&](SineVoiceEvent event) {
                events.push_back(event);
                return true;
            })) {
            return false;
        }
        previous = frame;
    }
}

}  // namespace

template <std::size_t frame_count, std::size_t blocks>
int audition(const std::array<std::size_t, blocks>& endpoints) {
    std::vector<SineVoiceEvent> events;
    std::array<float, frame_count> output{};
    if (!prepare_events(events, frame_count) || events.front().kind != SineVoiceEventKind::note_on ||
        events.front().frame_offset != 0 || !render(events, output, endpoints)) {
        std::cerr << "The scoped UMP sequence or DSP verification failed.\n";
        return 1;
    }
    std::cout << std::setprecision(std::numeric_limits<float>::max_digits10);
    for (const auto sample : output) std::cout << sample << '\n';
    return 0;
}

int main(int argc, char** argv) {
    if (argc == 1) {
        return audition<frames>(rotation_endpoints);
    }
    if (argc == 2 && std::string_view(argv[1]) == "--addressed-audition") {
        return audition<8000>(std::array<std::size_t, 7>{511, 2400, 3600, 4800, 5999, 7200, 8000});
    }
    std::cerr << "Expected no options or --addressed-audition.\n";
    return 2;
}
