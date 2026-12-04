// SPDX-License-Identifier: MIT
#include <portable_dsp/gain.hpp>

#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstring>
#include <exception>
#include <filesystem>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <limits>
#include <locale>
#include <memory>
#include <sstream>
#include <string_view>

namespace {

using Byte = unsigned char;

struct WaveError {
    const char* code;
    const char* message;
};

constexpr unsigned error_version = 1;

void report_error(bool as_json, const WaveError& error) {
    if (as_json) {
        std::cerr << "{\"errorVersion\":" << error_version << ",\"code\":\"" << error.code << "\"}\n";
    } else {
        std::cerr << error.message << '\n';
    }
}

std::uint32_t read_le(const Byte* bytes, unsigned count) {
    std::uint32_t value = 0;
    for (unsigned i = 0; i < count; ++i) value |= std::uint32_t{bytes[i]} << (8 * i);
    return value;
}

void write_le(Byte* bytes, unsigned count, std::uint32_t value) {
    for (unsigned i = 0; i < count; ++i) bytes[i] = static_cast<Byte>(value >> (8 * i));
}

void read_exact(std::ifstream& input, Byte* buffer, std::size_t size) {
    if (!input.read(reinterpret_cast<char*>(buffer), size)) throw WaveError{"invalid_wave", "Incomplete WAVE input."};
}

bool is_tag(const Byte* bytes, const char* tag) {
    return std::memcmp(bytes, tag, 4) == 0;
}

struct Wave {
    std::uint32_t channels{}, rate{}, data_size{};
    std::uint64_t data_offset{};
};

constexpr auto operation = "gain";
constexpr unsigned result_version = 1;
constexpr float minimum_gain = 0;

void describe() {
    std::cout.imbue(std::locale::classic());
    std::cout << "{\"descriptorVersion\":1,\"operation\":\"" << operation
              << "\",\"resultVersion\":" << result_version << ",\"errorVersion\":" << error_version
              << R"(,"audio":{"container":"riff-wave","encoding":"pcm-s16le","channels":[1,2]},)"
              << R"("parameters":{"linearGain":{"type":"number","representation":"float32",)"
              << R"("unit":"linear-amplitude","required":true,"minimum":)" << minimum_gain
              << ",\"maximum\":" << std::setprecision(std::numeric_limits<double>::max_digits10)
              << static_cast<double>(std::numeric_limits<float>::max())
              << "}}}\n";
}

Wave inspect_wave(std::ifstream& input) {
    std::array<Byte, 16> bytes{};
    const auto file_size = input.tellg();
    input.seekg(0);
    read_exact(input, bytes.data(), 12);
    const auto riff_end = std::uint64_t{read_le(bytes.data() + 4, 4)} + 8;
    if (!is_tag(bytes.data(), "RIFF") || !is_tag(bytes.data() + 8, "WAVE") ||
        file_size < 0 || riff_end != static_cast<std::uint64_t>(file_size)) {
        throw WaveError{"invalid_wave", "Expected a complete RIFF WAVE file."};
    }
    Wave wave;
    for (std::uint64_t offset = 12; offset < riff_end;) {
        if (riff_end - offset < 8) throw WaveError{"invalid_wave", "Incomplete WAVE chunk header."};
        input.seekg(offset);
        read_exact(input, bytes.data(), 8);
        const auto size = read_le(bytes.data() + 4, 4);
        const auto payload = offset + 8;
        offset = payload + size + (size & 1u);
        if (offset > riff_end) throw WaveError{"invalid_wave", "WAVE chunk exceeds the RIFF size."};
        if (is_tag(bytes.data(), "fmt ")) {
            if (wave.rate || size < 16) throw WaveError{"invalid_wave", "Missing or duplicate PCM format fields."};
            read_exact(input, bytes.data(), 16);
            wave.channels = read_le(bytes.data() + 2, 2);
            wave.rate = read_le(bytes.data() + 4, 4);
            const auto align = 2 * wave.channels;
            if (read_le(bytes.data(), 2) != 1 || (wave.channels != 1 && wave.channels != 2) ||
                read_le(bytes.data() + 14, 2) != 16) {
                throw WaveError{"unsupported_wave", "Expected mono or stereo 16-bit integer PCM."};
            }
            if (read_le(bytes.data() + 12, 2) != align || wave.rate == 0 ||
                std::uint64_t{wave.rate} * align != read_le(bytes.data() + 8, 4)) {
                throw WaveError{"invalid_wave", "Invalid WAVE frame alignment or sample rate."};
            }
        } else if (is_tag(bytes.data(), "data")) {
            if (wave.data_offset) throw WaveError{"invalid_wave", "Duplicate WAVE data chunk."};
            wave.data_offset = payload;
            wave.data_size = size;
        }
    }
    if (!wave.rate || !wave.data_offset || wave.data_size % (2 * wave.channels)) {
        throw WaveError{"invalid_wave", "Expected a format chunk and complete PCM frames."};
    }
    input.seekg(wave.data_offset);
    return wave;
}

void write_exact(std::FILE* output, const Byte* bytes, std::size_t size) {
    if (std::fwrite(bytes, 1, size, output) != size) throw WaveError{"output_write", "Cannot write output WAVE."};
}

std::uint64_t render(std::ifstream& input, std::FILE* output, const Wave& wave, float gain) {
    std::array<Byte, 44> header{};
    std::memcpy(header.data(), "RIFF", 4);
    write_le(header.data() + 4, 4, 36 + wave.data_size);
    std::memcpy(header.data() + 8, "WAVEfmt ", 8);
    write_le(header.data() + 16, 4, 16);
    write_le(header.data() + 20, 2, 1);
    write_le(header.data() + 22, 2, wave.channels);
    write_le(header.data() + 24, 4, wave.rate);
    write_le(header.data() + 28, 4, wave.rate * 2 * wave.channels);
    write_le(header.data() + 32, 2, 2 * wave.channels);
    write_le(header.data() + 34, 2, 16);
    std::memcpy(header.data() + 36, "data", 4);
    write_le(header.data() + 40, 4, wave.data_size);
    write_exact(output, header.data(), header.size());

    std::array<Byte, 4096 * 4> bytes{};
    std::array<float, 4096 * 2> samples{};
    std::uint64_t clipped = 0;
    for (std::size_t remaining = wave.data_size; remaining > 0;) {
        const auto size = std::min(remaining, bytes.size());
        read_exact(input, bytes.data(), size);
        const auto count = size / 2;
        for (std::size_t i = 0; i < count; ++i) {
            const auto encoded = static_cast<int>(read_le(bytes.data() + 2 * i, 2));
            samples[i] = (encoded < 32768 ? encoded : encoded - 65536) / 32768.0f;
        }
        if (!portable_dsp::process_gain(samples.data(), count, gain)) {
            throw WaveError{"processing_failed", "Portable DSP rejected gain processing."};
        }
        for (std::size_t i = 0; i < count; ++i) {
            const double rounded = std::round(static_cast<double>(samples[i]) * 32768.0);
            clipped += rounded < -32768 || rounded > 32767;
            const auto pcm = static_cast<std::int32_t>(std::clamp(rounded, -32768.0, 32767.0));
            write_le(bytes.data() + 2 * i, 2, static_cast<std::uint32_t>(pcm));
        }
        write_exact(output, bytes.data(), size);
        remaining -= size;
    }
    return clipped;
}

std::uint64_t write_wave(std::ifstream& input, const std::filesystem::path& path, const Wave& wave, float gain) {
#ifdef _WIN32
    auto* file = _wfopen(path.c_str(), L"wbx");
#else
    auto* file = std::fopen(path.c_str(), "wbx");
#endif
    if (!file) throw WaveError{"output_open", "Cannot create a new output WAVE. Check the path and use an unused name."};
    const auto close_file = [](std::FILE* handle) { std::fclose(handle); };
    std::unique_ptr<std::FILE, decltype(close_file)> output(file, close_file);
    try {
        const auto clipped = render(input, output.get(), wave, gain);
        if (std::fclose(output.release()) != 0) throw WaveError{"output_write", "Cannot finish writing the output WAVE."};
        return clipped;
    } catch (...) {
        output.reset();
        std::error_code ignored;
        std::filesystem::remove(path, ignored);
        throw;
    }
}

}  // namespace

#ifdef _WIN32
int wmain(int argc, wchar_t** argv) {
    using Char = wchar_t;
    constexpr auto json_errors_option = L"--json-errors";
    constexpr auto describe_option = L"--describe";
#else
int main(int argc, char** argv) {
    using Char = char;
    constexpr auto json_errors_option = "--json-errors";
    constexpr auto describe_option = "--describe";
#endif
    const bool json_errors = argc > 1 && std::basic_string_view<Char>(argv[1]) == json_errors_option;
    if (json_errors) {
        --argc;
        ++argv;
    }
    if (argc == 2 && std::basic_string_view<Char>(argv[1]) == describe_option) {
        describe();
        return 0;
    }
    if (argc != 4) {
        report_error(json_errors, {"usage", "Usage: portable_dsp_wav_gain [--json-errors] INPUT.wav OUTPUT.wav LINEAR_GAIN\n"
                                             "       portable_dsp_wav_gain --describe"});
        return 2;
    }
    try {
        std::basic_istringstream<Char> parameter(argv[3]);
        parameter.imbue(std::locale::classic());
        float gain;
        if (!(parameter >> gain) || !(parameter >> std::ws).eof() || !std::isfinite(gain) || gain < minimum_gain) {
            throw WaveError{"invalid_gain", "Gain must be a finite nonnegative linear multiplier."};
        }
        std::ifstream input(std::filesystem::path(argv[1]), std::ios::binary | std::ios::ate);
        if (!input) throw WaveError{"input_open", "Cannot open input WAVE."};
        const auto wave = inspect_wave(input);
        const auto clipped = write_wave(input, std::filesystem::path(argv[2]), wave, gain);
        std::cout.imbue(std::locale::classic());
        std::cout << "{\"operation\":\"" << operation << "\",\"resultVersion\":" << result_version << ",\"linearGain\":"
                  << std::setprecision(std::numeric_limits<float>::max_digits10) << gain
                  << ",\"sampleRateHz\":" << wave.rate << ",\"channels\":" << wave.channels
                  << ",\"frames\":" << wave.data_size / (2 * wave.channels)
                  << ",\"clippedSamples\":" << clipped << "}\n";
    } catch (const WaveError& error) {
        report_error(json_errors, error);
        return 1;
    } catch (const std::exception& error) {
        report_error(json_errors, {"internal_error", error.what()});
        return 1;
    }
}
