// SPDX-License-Identifier: MIT
#include "note_audition.hpp"
#include "../common/mpe_member_notes.hpp"
#include <iomanip>
#include <iostream>
#include <limits>
#include <sstream>
#include <string>

namespace {

using namespace note_audition;

// This receiver is configured for Manager 1 and Members 2 and 3. It receives
// frame positions and MIDI bytes, with no OSTF IDs or fixture note labels.
bool prepare_events(std::vector<SineVoiceEvent>& events) {
    portable_dsp_example::MpeMemberNotes notes;
    std::size_t previous_frame = 0;
    std::size_t packet_count = 0;
    for (std::string line; std::getline(std::cin, line);) {
        std::istringstream packet(line);
        std::size_t frame{};
        unsigned status{}, first{}, second{};
        if (++packet_count > max_packets || !(packet >> frame >> status >> first) ||
            frame < previous_frame || frame >= frames || status > 255 || first > 127) return false;
        previous_frame = frame;
        if ((status >> 4) != 0xd && !(packet >> second)) return false;
        if (packet >> std::ws && !packet.eof()) return false;
        if (!notes.receive(frame, status, first, second, 1, [&](SineVoiceEvent event) {
                events.push_back(event);
                return true;
            })) return false;
    }
    return std::cin.eof() && !events.empty() && notes.ended();
}

}  // namespace

int main() {
    std::vector<SineVoiceEvent> events;
    std::array<float, frames> output{};
    if (!prepare_events(events) || events.front().kind != SineVoiceEventKind::note_on ||
        events.front().frame_offset != 0 || !render(events, output)) {
        std::cerr << "The scoped MPE sequence or DSP verification failed.\n";
        return 1;
    }
    std::cout << std::setprecision(std::numeric_limits<float>::max_digits10);
    for (const auto sample : output) std::cout << sample << '\n';
}
