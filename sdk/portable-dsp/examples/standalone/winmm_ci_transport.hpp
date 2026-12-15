// SPDX-License-Identifier: MIT
#pragma once

#include <windows.h>
#include <mmsystem.h>

#include <array>
#include <atomic>
#include <charconv>
#include <chrono>
#include <cstdlib>
#include <iostream>
#include <string>
#include <string_view>
#include <thread>

namespace portable_dsp_example {

constexpr std::size_t ci_packet_limit = 512;
constexpr std::size_t ci_input_buffers = 32;
static_assert(std::atomic_bool::is_always_lock_free);

struct CiPacket {
    std::array<unsigned char, ci_packet_limit> bytes{};
    std::size_t length{};

    bool append(unsigned char byte) {
        if (length == bytes.size() || complete()) return false;
        if (length == 0 ? byte != 0xf0 : byte >= 0x80 && byte != 0xf7) return false;
        bytes[length++] = byte;
        return true;
    }

    bool complete() const { return length >= 2 && bytes[length - 1] == 0xf7; }
};

inline bool parse_ci_packet(std::string_view hex, CiPacket& packet) {
    if (hex.empty() || hex.size() % 2 || hex.size() > 2 * ci_packet_limit) return false;
    for (std::size_t i = 0; i < hex.size(); i += 2) {
        unsigned byte{};
        const auto* end = hex.data() + i + 2;
        const auto parsed = std::from_chars(hex.data() + i, end, byte, 16);
        if (parsed.ec != std::errc{} || parsed.ptr != end || !packet.append(static_cast<unsigned char>(byte))) return false;
    }
    // This bridge handles MIDI-CI on the management path only.
    return packet.complete() && packet.length >= 15 && packet.bytes[1] == 0x7e && packet.bytes[3] == 0x0d;
}

struct CiInputBuffer {
    std::array<unsigned char, ci_packet_limit> storage{};
    MIDIHDR header{};
    std::atomic_bool ready{};
    bool prepared{};
};

struct CiInput {
    std::array<CiInputBuffer, ci_input_buffers> buffers{};
    std::atomic_bool error{};

    static void CALLBACK callback(HMIDIIN, UINT message, DWORD_PTR context, DWORD_PTR param, DWORD_PTR) {
        auto& input = *reinterpret_cast<CiInput*>(context);
        if (message == MIM_LONGDATA) {
            auto& header = *reinterpret_cast<MIDIHDR*>(param);
            auto& buffer = *reinterpret_cast<CiInputBuffer*>(header.dwUser);
            buffer.ready.store(true, std::memory_order_release);
        } else if (message == MIM_LONGERROR || message == MIM_ERROR || message == MIM_MOREDATA) {
            input.error.store(true, std::memory_order_release);
        }
    }
};

class WinmmCiTransport {
public:
    bool open(UINT input_id, UINT output_id) {
        if (!ok("midiInOpen", midiInOpen(&input_, input_id, reinterpret_cast<DWORD_PTR>(CiInput::callback),
                                        reinterpret_cast<DWORD_PTR>(&capture_), CALLBACK_FUNCTION)) ||
            !ok("midiOutOpen", midiOutOpen(&output_, output_id, 0, 0, CALLBACK_NULL))) return false;
        for (auto& buffer : capture_.buffers) {
            auto& header = buffer.header;
            header.lpData = reinterpret_cast<LPSTR>(buffer.storage.data());
            header.dwBufferLength = static_cast<DWORD>(buffer.storage.size());
            header.dwUser = reinterpret_cast<DWORD_PTR>(&buffer);
            if (!ok("midiInPrepareHeader", midiInPrepareHeader(input_, &header, sizeof header))) return false;
            buffer.prepared = true;
            if (!ok("midiInAddBuffer", midiInAddBuffer(input_, &header, sizeof header))) return false;
        }
        return ok("midiInStart", midiInStart(input_));
    }

    ~WinmmCiTransport() { close(); }

    bool close() {
        bool success = true;
        if (input_) {
            success = ok("midiInStop", midiInStop(input_)) && success;
            success = ok("midiInReset", midiInReset(input_)) && success;
            for (auto& buffer : capture_.buffers)
                if (buffer.prepared)
                    success = ok("midiInUnprepareHeader", midiInUnprepareHeader(input_, &buffer.header,
                                 sizeof buffer.header)) && success;
            if (!ok("midiInClose", midiInClose(input_))) std::_Exit(1);
            input_ = nullptr;
        }
        if (output_) {
            success = ok("midiOutClose", midiOutClose(output_)) && success;
            output_ = nullptr;
        }
        return success;
    }

    bool send(CiPacket& packet) {
        MIDIHDR header{};
        header.lpData = reinterpret_cast<LPSTR>(packet.bytes.data());
        header.dwBufferLength = static_cast<DWORD>(packet.length);
        if (!ok("midiOutPrepareHeader", midiOutPrepareHeader(output_, &header, sizeof header))) return false;
        const bool sent = ok("midiOutLongMsg", midiOutLongMsg(output_, &header, sizeof header));
        auto status = midiOutUnprepareHeader(output_, &header, sizeof header);
        const auto deadline = std::chrono::steady_clock::now() + std::chrono::seconds(2);
        while (status == MIDIERR_STILLPLAYING && std::chrono::steady_clock::now() < deadline) {
            std::this_thread::sleep_for(std::chrono::milliseconds(1));
            status = midiOutUnprepareHeader(output_, &header, sizeof header);
        }
        if (status == MIDIERR_STILLPLAYING) {
            // The driver still owns the buffer. Terminate the isolated probe
            // rather than reset an output shared with another application.
            std::cerr << "Timed out waiting for the WinMM output buffer.\n" << std::flush;
            std::_Exit(1);
        }
        if (!ok("midiOutUnprepareHeader", status)) std::_Exit(1);
        return sent;
    }

    // Return one packet, a timeout with no packet, or a terminal failure.
    bool receive(unsigned milliseconds, CiPacket& packet) {
        const auto deadline = std::chrono::steady_clock::now() + std::chrono::milliseconds(milliseconds);
        while (!capture_.error.load(std::memory_order_acquire)) {
            if (consumed_ == capture_.buffers.size()) return false;
            const auto& buffer = capture_.buffers[consumed_];
            if (buffer.ready.load(std::memory_order_acquire)) {
                ++consumed_;
                const auto count = buffer.header.dwBytesRecorded;
                if (!count || count > buffer.storage.size()) return false;
                for (DWORD i = 0; i < count; ++i)
                    if (!packet.append(buffer.storage[i])) return false;
                if (packet.complete()) return true;
            } else {
                if (std::chrono::steady_clock::now() >= deadline) return packet.length == 0;
                std::this_thread::sleep_for(std::chrono::milliseconds(1));
            }
        }
        return false;
    }

private:
    static bool ok(const char* name, MMRESULT result) {
        if (result == MMSYSERR_NOERROR) return true;
        std::cerr << name << " WinMM status " << result << '\n';
        return false;
    }

    HMIDIIN input_{};
    HMIDIOUT output_{};
    CiInput capture_{};
    std::size_t consumed_{};
};

inline int run_winmm_ci(UINT input, UINT output) {
    WinmmCiTransport transport;
    if (!transport.open(input, output)) return 1;
    constexpr char digits[] = "0123456789abcdef";
    std::cout << "ready\n" << std::flush;
    unsigned commands = 0;
    std::array<char, 5 + ci_packet_limit * 2 + 1> input_line{};
    while (std::cin.getline(input_line.data(), static_cast<std::streamsize>(input_line.size()))) {
        const std::string_view line(input_line.data());
        if (++commands > 64) return 2;
        CiPacket packet;
        if (line.rfind("send ", 0) == 0) {
            if (!parse_ci_packet(std::string_view(line).substr(5), packet)) return 2;
            if (!transport.send(packet)) return 1;
            std::cout << "sent\n" << std::flush;
        } else if (line.rfind("read ", 0) == 0) {
            unsigned timeout{};
            const auto* end = line.data() + line.size();
            const auto parsed = std::from_chars(line.data() + 5, end, timeout);
            if (parsed.ec != std::errc{} || parsed.ptr != end || timeout > 3500) return 2;
            if (!transport.receive(timeout, packet)) {
                std::cerr << "WinMM input errored, overflowed or returned an incomplete SysEx packet.\n";
                return 1;
            }
            if (packet.complete()) {
                for (std::size_t i = 0; i < packet.length; ++i)
                    std::cout << digits[packet.bytes[i] >> 4] << digits[packet.bytes[i] & 15];
            } else {
                std::cout << "timeout";
            }
            std::cout << '\n' << std::flush;
        } else {
            return 2;
        }
    }
    return std::cin.eof() && transport.close() ? 0 : 1;
}

inline bool winmm_ci_self_test() {
    CiPacket good, bad, incomplete, oversize;
    if (!parse_ci_packet("f07e000d20020100000002000000f7", good) ||
        parse_ci_packet("f07e000d20020100000002008000f7", bad) ||
        parse_ci_packet("f07e000d20020100000002000000", incomplete) ||
        !oversize.append(0xf0)) return false;
    for (std::size_t i = 1; i < ci_packet_limit; ++i)
        if (!oversize.append(0)) return false;
    return !oversize.append(0xf7);
}

} // namespace portable_dsp_example
