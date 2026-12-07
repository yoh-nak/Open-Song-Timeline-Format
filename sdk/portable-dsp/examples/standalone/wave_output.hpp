// SPDX-License-Identifier: MIT
#pragma once

#include <array>
#include <cstdint>
#include <cstdio>
#include <cstring>
#include <filesystem>
#include <memory>

namespace wave_output {

using Byte = unsigned char;

struct WaveError {
    const char* code;
    const char* message;
};

inline void write_le(Byte* bytes, unsigned count, std::uint32_t value) {
    for (unsigned i = 0; i < count; ++i) bytes[i] = static_cast<Byte>(value >> (8 * i));
}

inline void write_exact(std::FILE* output, const Byte* bytes, std::size_t size) {
    if (std::fwrite(bytes, 1, size, output) != size) throw WaveError{"output_write", "Cannot write output WAVE."};
}

inline void write_wave_header(std::FILE* output, std::uint32_t channels, std::uint32_t rate,
                              std::uint32_t sample_bytes, std::uint32_t data_size) {
    std::array<Byte, 44> header{};
    const auto frame_size = sample_bytes * channels;
    std::memcpy(header.data(), "RIFF", 4);
    write_le(header.data() + 4, 4, 36 + data_size + (data_size & 1u));
    std::memcpy(header.data() + 8, "WAVEfmt ", 8);
    write_le(header.data() + 16, 4, 16);
    write_le(header.data() + 20, 2, 1);
    write_le(header.data() + 22, 2, channels);
    write_le(header.data() + 24, 4, rate);
    write_le(header.data() + 28, 4, rate * frame_size);
    write_le(header.data() + 32, 2, frame_size);
    write_le(header.data() + 34, 2, sample_bytes * 8);
    std::memcpy(header.data() + 36, "data", 4);
    write_le(header.data() + 40, 4, data_size);
    write_exact(output, header.data(), header.size());
}

template <typename Write>
auto write_new_wave(const std::filesystem::path& path, Write write) {
#ifdef _WIN32
    auto* file = _wfopen(path.c_str(), L"wbx");
#else
    auto* file = std::fopen(path.c_str(), "wbx");
#endif
    if (!file) throw WaveError{"output_open", "Cannot create a new output WAVE. Check the path and use an unused name."};
    const auto close_file = [](std::FILE* handle) { std::fclose(handle); };
    std::unique_ptr<std::FILE, decltype(close_file)> output(file, close_file);
    try {
        const auto result = write(output.get());
        if (std::fclose(output.release()) != 0) throw WaveError{"output_write", "Cannot finish writing the output WAVE."};
        return result;
    } catch (...) {
        output.reset();
        std::error_code ignored;
        std::filesystem::remove(path, ignored);
        throw;
    }
}

}  // namespace wave_output
