// SPDX-License-Identifier: MIT
#define WIN32_LEAN_AND_MEAN
#include <windows.h>
#include <mmsystem.h>
#include "winmm_ci_transport.hpp"

#include <array>
#include <atomic>
#include <charconv>
#include <chrono>
#include <iostream>
#include <sstream>
#include <string>
#include <string_view>
#include <thread>
#include <vector>

namespace {

using Clock = std::chrono::steady_clock;
using Microseconds = std::chrono::microseconds;
constexpr std::size_t capacity = 128;

struct Received {
    DWORD word{};
    DWORD driver_ms{};
    std::atomic_bool ready{};
};

struct Capture {
    std::array<Received, capacity> packets{};
    std::atomic_uint count{};
    std::atomic_bool error{};
};

static_assert(std::atomic_uint::is_always_lock_free && std::atomic_bool::is_always_lock_free);

void CALLBACK receive(HMIDIIN, UINT message, DWORD_PTR state, DWORD_PTR packed, DWORD_PTR timestamp) {
    auto& capture = *reinterpret_cast<Capture*>(state);
    if (message == MIM_ERROR || message == MIM_MOREDATA || message == MIM_LONGERROR) {
        capture.error.store(true, std::memory_order_relaxed);
    }
    if (message != MIM_DATA) return;
    const auto position = capture.count.fetch_add(1, std::memory_order_relaxed);
    if (position < capacity) {
        auto& packet = capture.packets[position];
        packet.word = static_cast<DWORD>(packed);
        packet.driver_ms = static_cast<DWORD>(timestamp);
        packet.ready.store(true, std::memory_order_release);
    }
}

struct Packet {
    unsigned position_us{};
    DWORD word{};
    long long sent_us{};
    long long returned_us{};
};

bool read_plan(std::vector<Packet>& plan) {
    unsigned previous = 0;
    std::array<bool, 2> active{};
    for (std::string line; std::getline(std::cin, line);) {
        std::istringstream fields(line);
        unsigned position{}, word{};
        if (plan.size() >= capacity || !(fields >> position >> word) ||
            position < previous || position > 1'000'000 || (fields >> std::ws && !fields.eof())) return false;
        const auto channel = word & 15;
        const auto opcode = (word >> 4) & 15;
        const auto first = (word >> 8) & 255;
        const auto second = word >> 16;
        if (channel < 1 || channel > 2 || first > 127 || second > 127) return false;
        auto& gate = active[channel - 1];
        if (opcode == 9 && first == 69 && second > 0 && !gate) {
            gate = true;
        } else if (opcode == 8 && first == 69 && second == 0 && gate) {
            gate = false;
        } else if (opcode != 13 || second != 0) {
            return false;
        }
        plan.push_back({position, word});
        previous = position;
    }
    return std::cin.eof() && !plan.empty() && !active[0] && !active[1];
}

bool device_id(std::string_view value, unsigned limit, unsigned& id) {
    const auto parsed = std::from_chars(value.data(), value.data() + value.size(), id);
    return parsed.ec == std::errc{} && parsed.ptr == value.data() + value.size() && id < limit;
}

template<typename Caps, typename GetCaps>
std::string port_name(UINT index, GetCaps get_caps) {
    Caps caps{};
    if (get_caps(index, &caps, sizeof caps) != MMSYSERR_NOERROR) return {};
    std::array<char, MAXPNAMELEN * 4> utf8{};
    if (!WideCharToMultiByte(CP_UTF8, 0, caps.szPname, -1, utf8.data(),
                             static_cast<int>(utf8.size()), nullptr, nullptr)) return {};
    return utf8.data();
}

template<typename Caps, typename GetCaps>
void list_ports(const char* direction, UINT count, GetCaps get_caps) {
    for (UINT index = 0; index < count; ++index) {
        const auto name = port_name<Caps>(index, get_caps);
        if (!name.empty()) std::cout << direction << '\t' << index << '\t' << name << '\n';
    }
}

bool matches_name(std::string_view name, std::string_view expected_hex) {
    constexpr char digits[] = "0123456789abcdef";
    if (name.empty() || name.size() * 2 != expected_hex.size()) return false;
    for (std::size_t i = 0; i < name.size(); ++i) {
        const auto byte = static_cast<unsigned char>(name[i]);
        if (expected_hex[2 * i] != digits[byte >> 4] || expected_hex[2 * i + 1] != digits[byte & 15]) return false;
    }
    return true;
}

bool ok(const char* operation, MMRESULT result) {
    if (result == MMSYSERR_NOERROR) return true;
    std::cerr << operation << " WinMM status " << result << '\n';
    return false;
}

int run(unsigned input_id, unsigned output_id, std::vector<Packet>& plan) {
    static Capture capture;
    HMIDIIN input{};
    HMIDIOUT output{};
    if (!ok("midiInOpen", midiInOpen(&input, input_id, reinterpret_cast<DWORD_PTR>(receive),
                                    reinterpret_cast<DWORD_PTR>(&capture), CALLBACK_FUNCTION | MIDI_IO_STATUS))) return 1;
    if (!ok("midiOutOpen", midiOutOpen(&output, output_id, 0, 0, CALLBACK_NULL))) {
        midiInClose(input);
        return 1;
    }
    constexpr auto lead = Microseconds(100'000);
    const auto epoch = Clock::now();
    bool success = ok("midiInStart", midiInStart(input));
    const auto start_return = std::chrono::duration_cast<Microseconds>(Clock::now() - epoch).count();
    if (success) {
        for (auto& packet : plan) {
            std::this_thread::sleep_until(epoch + lead + Microseconds(packet.position_us));
            packet.sent_us = std::chrono::duration_cast<Microseconds>(Clock::now() - epoch).count();
            const auto status = midiOutShortMsg(output, packet.word);
            packet.returned_us = std::chrono::duration_cast<Microseconds>(Clock::now() - epoch).count();
            if (!ok("midiOutShortMsg", status)) {
                success = false;
                midiOutReset(output);
                break;
            }
        }
        std::this_thread::sleep_for(std::chrono::milliseconds(150));
    }
    success = ok("midiInStop", midiInStop(input)) && success;
    success = ok("midiInClose", midiInClose(input)) && success;
    success = ok("midiOutClose", midiOutClose(output)) && success;
    const auto count = capture.count.load(std::memory_order_relaxed);
    if (!success || capture.error.load(std::memory_order_relaxed) || count > capacity) {
        std::cerr << "WinMM capture did not complete or overflowed.\n";
        return 1;
    }
    for (unsigned index = 0; index < count; ++index) {
        if (!capture.packets[index].ready.load(std::memory_order_acquire)) return 1;
    }
    std::cout << "start " << start_return << '\n';
    for (const auto& packet : plan) {
        std::cout << "send " << packet.word << ' ' << packet.position_us + lead.count()
                  << ' ' << packet.sent_us << ' ' << packet.returned_us << '\n';
    }
    for (unsigned index = 0; index < count; ++index) {
        const auto& packet = capture.packets[index];
        std::cout << "recv " << (packet.word & 0xffffff) << ' ' << packet.driver_ms << '\n';
    }
    return 0;
}

}  // namespace

int main(int argc, char** argv) {
    if (argc == 2 && std::string_view(argv[1]) == "--self-test-ci")
        return portable_dsp_example::winmm_ci_self_test() ? 0 : 1;
    if (argc == 2 && std::string_view(argv[1]) == "--list") {
        list_ports<MIDIINCAPSW>("in", midiInGetNumDevs(), midiInGetDevCapsW);
        list_ports<MIDIOUTCAPSW>("out", midiOutGetNumDevs(), midiOutGetDevCapsW);
        return 0;
    }
    unsigned input{}, output{};
    if (argc == 6 && std::string_view(argv[1]) == "--ci-session") {
        if (!device_id(argv[2], midiInGetNumDevs(), input) || !device_id(argv[3], midiOutGetNumDevs(), output) ||
            !matches_name(port_name<MIDIINCAPSW>(input, midiInGetDevCapsW), argv[4]) ||
            !matches_name(port_name<MIDIOUTCAPSW>(output, midiOutGetDevCapsW), argv[5])) {
            std::cerr << "The selected MIDI port identities did not match.\n";
            return 2;
        }
        return portable_dsp_example::run_winmm_ci(input, output);
    }
    std::vector<Packet> plan;
    if (argc != 4 || std::string_view(argv[1]) != "--dedicated-loopback" ||
        !device_id(argv[2], midiInGetNumDevs(), input) || !device_id(argv[3], midiOutGetNumDevs(), output) ||
        !read_plan(plan)) {
        std::cerr << "Use --list or --dedicated-loopback INPUT OUTPUT with a valid A4 member trace.\n";
        return 2;
    }
    return run(input, output, plan);
}
