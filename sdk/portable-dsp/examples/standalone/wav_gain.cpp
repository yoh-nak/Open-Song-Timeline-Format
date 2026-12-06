// SPDX-License-Identifier: MIT
#include <portable_dsp/gain.hpp>
#include <portable_dsp/gain_timeline.hpp>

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
#include <optional>
#include <sstream>
#include <string_view>
#include <type_traits>
#include <vector>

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

std::int32_t read_pcm16(const Byte* bytes) {
    const auto encoded = static_cast<std::int32_t>(read_le(bytes, 2));
    return encoded < 32768 ? encoded : encoded - 65536;
}

std::int32_t read_pcm24(const Byte* bytes) {
    const auto encoded = static_cast<std::int32_t>(read_le(bytes, 3));
    return encoded < 8388608 ? encoded : encoded - 16777216;
}

std::int32_t read_pcm24_in_32(const Byte* bytes) {
    if (bytes[0] != 0) throw WaveError{"invalid_wave", "Nonzero padding bits in a 24-in-32 PCM sample."};
    return read_pcm24(bytes + 1);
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
    std::uint32_t sample_bytes{2};
};

constexpr auto operation = "gain";
constexpr auto inspection_operation = "inspect";
constexpr auto extraction_operation = "extract";
constexpr auto normalization_operation = "normalize";
constexpr auto fade_operation = "fade";
constexpr auto downmix_operation = "downmix";
constexpr auto select_channel_operation = "selectChannel";
constexpr auto join_stereo_operation = "joinStereo";
constexpr auto concatenate_operation = "concatenate";
constexpr auto reverse_operation = "reverse";
constexpr auto padding_operation = "padSilence";
constexpr auto polarity_operation = "invertPolarity";
constexpr auto dc_removal_operation = "removeDcOffset";
constexpr auto trim_operation = "trim";
constexpr auto frame_range_parameters =
    R"("startFrame":{"type":"integer","unit":"frames","minimum":0,"maximum":4294967295},)"
    R"("frameCount":{"type":"integer","unit":"frames","minimum":0,"maximum":4294967295})";
constexpr std::uint32_t max_inspection_windows = 4096;
constexpr auto import_pcm_audio_format =
    R"("audio":{"container":"riff-wave","encoding":"pcm-s16le","encodings":["pcm-s16le","pcm-s24le"],)"
    R"("inputOnlyEncodings":["pcm-s24-in-s32le"],"channels":[1,2],"extensibleChannelMasks":{"1":[4],"2":[3]},)"
    R"("extensibleValidBitsByContainerBits":{"16":[16],"24":[24],"32":[24]}})";
constexpr auto import_mono_pcm_audio_format =
    R"("audio":{"container":"riff-wave","encoding":"pcm-s16le","encodings":["pcm-s16le","pcm-s24le"],)"
    R"("inputOnlyEncodings":["pcm-s24-in-s32le"],"channels":[1],"extensibleChannelMasks":{"1":[4]},)"
    R"("extensibleValidBitsByContainerBits":{"16":[16],"24":[24],"32":[24]}})";
constexpr auto import_stereo_pcm_audio_format =
    R"("audio":{"container":"riff-wave","encoding":"pcm-s16le","encodings":["pcm-s16le","pcm-s24le"],)"
    R"("inputOnlyEncodings":["pcm-s24-in-s32le"],"channels":[2],"extensibleChannelMasks":{"2":[3]},)"
    R"("extensibleValidBitsByContainerBits":{"16":[16],"24":[24],"32":[24]}})";
constexpr unsigned result_version = 1;
constexpr float minimum_gain = 0;

std::ostream& describe_pcm_output(std::string_view channels) {
    return std::cout
        << R"(,"outputAudio":{"container":"riff-wave","encoding":"pcm-s16le","encodings":["pcm-s16le","pcm-s24le"],)"
        << R"("waveFormatTag":1,"encodingByInputEncoding":{"pcm-s16le":"pcm-s16le","pcm-s24le":"pcm-s24le",)"
        << R"("pcm-s24-in-s32le":"pcm-s24le"},"channels":)" << channels << '}';
}

void describe() {
    std::cout.imbue(std::locale::classic());
    std::cout << "{\"descriptorVersion\":1,\"operation\":\"" << operation
              << "\",\"resultVersion\":" << result_version << ",\"errorVersion\":" << error_version
              << ',' << import_pcm_audio_format;
    describe_pcm_output("[1,2]")
              << R"(,"parameters":{"linearGain":{"type":"number","representation":"float32",)"
              << R"("unit":"linear-amplitude","required":true,"minimum":)" << minimum_gain
              << ",\"maximum\":" << std::setprecision(std::numeric_limits<double>::max_digits10)
              << static_cast<double>(std::numeric_limits<float>::max())
              << "}}}\n";
}

void describe_inspection() {
    std::cout << "{\"descriptorVersion\":1,\"operation\":\"" << inspection_operation
              << "\",\"resultVersion\":" << result_version << ",\"errorVersion\":" << error_version
              << ',' << import_pcm_audio_format
              << ",\"parameters\":{" << frame_range_parameters
              << R"(,"framesPerWindow":{"type":"integer","unit":"frames","minimum":1,"maximum":4294967295})"
              << R"(,"includeDcOffset":{"type":"boolean","default":false})"
              << R"(,"includeCrestFactor":{"type":"boolean","default":false})"
              << R"(,"includePcm16Limits":{"type":"boolean","default":false})"
              << R"(,"includeStereoSimilarity":{"type":"boolean","default":false})"
              << R"(,"includeMidSideRms":{"type":"boolean","default":false})"
              << R"(,"includeMidSidePeak":{"type":"boolean","default":false})"
              << R"(,"includeMidSidePeakFrames":{"type":"boolean","default":false})"
              << R"(,"includeMidSideWindowPeaks":{"type":"boolean","default":false})"
              << R"(,"includeMidSideWindowRms":{"type":"boolean","default":false})"
              << R"(,"includeStereoWindowSimilarity":{"type":"boolean","default":false})"
              << R"(,"includeWindowDcOffset":{"type":"boolean","default":false})"
              << R"(,"includeWindowRms":{"type":"boolean","default":false})"
              << R"(,"includeWindowCrestFactor":{"type":"boolean","default":false})"
              << R"(,"includeWindowPcm16Limits":{"type":"boolean","default":false})"
              << R"(,"includeWindowPeakFrames":{"type":"boolean","default":false}},)"
              << "\"maxWindows\":" << max_inspection_windows << '}'
              << '\n';
}

void describe_extraction() {
    std::cout << "{\"descriptorVersion\":1,\"operation\":\"" << extraction_operation
              << "\",\"resultVersion\":" << result_version << ",\"errorVersion\":" << error_version
              << ',' << import_pcm_audio_format;
    describe_pcm_output("[1,2]") << ",\"parameters\":{" << frame_range_parameters << "}}\n";
}

void describe_normalization() {
    std::cout << "{\"descriptorVersion\":1,\"operation\":\"" << normalization_operation
              << "\",\"resultVersion\":" << result_version << ",\"errorVersion\":" << error_version
              << ',' << import_pcm_audio_format;
    describe_pcm_output("[1,2]")
              << R"(,"parameters":{"targetPeakLinear":{"type":"number","unit":"linear-amplitude","minimum":0,"maximum":1}}})"
              << '\n';
}

void describe_fade() {
    std::cout << "{\"descriptorVersion\":1,\"operation\":\"" << fade_operation
              << "\",\"resultVersion\":" << result_version << ",\"errorVersion\":" << error_version
              << ',' << import_pcm_audio_format;
    describe_pcm_output("[1,2]")
              << R"(,"parameters":{"fadeInFrames":{"type":"integer","unit":"frames","minimum":0,"maximum":4294967295,"not":{"const":1}},)"
              << R"("fadeOutFrames":{"type":"integer","unit":"frames","minimum":0,"maximum":4294967295,"not":{"const":1}}}})"
              << '\n';
}

void describe_downmix() {
    std::cout << "{\"descriptorVersion\":1,\"operation\":\"" << downmix_operation
              << "\",\"resultVersion\":" << result_version << ",\"errorVersion\":" << error_version
              << ',' << import_stereo_pcm_audio_format;
    describe_pcm_output("[1]") << ",\"parameters\":{}}\n";
}

void describe_channel_selection() {
    std::cout << "{\"descriptorVersion\":1,\"operation\":\"" << select_channel_operation
              << "\",\"resultVersion\":" << result_version << ",\"errorVersion\":" << error_version
              << ',' << import_stereo_pcm_audio_format;
    describe_pcm_output("[1]")
              << R"(,"parameters":{"sourceChannel":{"type":"string","enum":["left","right"]}}})" << '\n';
}

void describe_stereo_join() {
    std::cout << "{\"descriptorVersion\":1,\"operation\":\"" << join_stereo_operation
              << "\",\"resultVersion\":" << result_version << ",\"errorVersion\":" << error_version
              << ',' << import_mono_pcm_audio_format;
    describe_pcm_output("[2]")
        << R"(,"inputCompatibility":{"equal":["sampleRateHz","sampleBits","frames"],"defaults":{"sampleBits":16}},)"
        << "\"parameters\":{}}\n";
}

void describe_concatenation() {
    std::cout << "{\"descriptorVersion\":1,\"operation\":\"" << concatenate_operation
              << "\",\"resultVersion\":" << result_version << ",\"errorVersion\":" << error_version
              << ',' << import_pcm_audio_format;
    describe_pcm_output("[1,2]")
        << R"(,"inputCompatibility":{"equal":["sampleRateHz","sampleBits","channels"],"defaults":{"sampleBits":16}},)"
        << "\"parameters\":{}}\n";
}

void describe_reverse() {
    std::cout << "{\"descriptorVersion\":1,\"operation\":\"" << reverse_operation
              << "\",\"resultVersion\":" << result_version << ",\"errorVersion\":" << error_version
              << ',' << import_pcm_audio_format;
    describe_pcm_output("[1,2]") << ",\"parameters\":{}}\n";
}

void describe_padding() {
    std::cout << "{\"descriptorVersion\":1,\"operation\":\"" << padding_operation
              << "\",\"resultVersion\":" << result_version << ",\"errorVersion\":" << error_version
              << ',' << import_pcm_audio_format;
    describe_pcm_output("[1,2]")
              << R"(,"parameters":{"prefixFrames":{"type":"integer","unit":"frames","minimum":0,"maximum":4294967295},)"
              << R"("suffixFrames":{"type":"integer","unit":"frames","minimum":0,"maximum":4294967295}}})" << '\n';
}

void describe_polarity_inversion() {
    std::cout << "{\"descriptorVersion\":1,\"operation\":\"" << polarity_operation
              << "\",\"resultVersion\":" << result_version << ",\"errorVersion\":" << error_version
              << ',' << import_pcm_audio_format;
    describe_pcm_output("[1,2]")
              << R"(,"parameters":{"sourceChannel":{"type":"string","enum":["all","left","right"]}}})" << '\n';
}

void describe_dc_removal() {
    std::cout << "{\"descriptorVersion\":1,\"operation\":\"" << dc_removal_operation
              << "\",\"resultVersion\":" << result_version << ",\"errorVersion\":" << error_version
              << ',' << import_pcm_audio_format;
    describe_pcm_output("[1,2]") << ",\"parameters\":{}}\n";
}

void describe_trim() {
    std::cout << "{\"descriptorVersion\":1,\"operation\":\"" << trim_operation
              << "\",\"resultVersion\":" << result_version << ",\"errorVersion\":" << error_version
              << ',' << import_pcm_audio_format;
    describe_pcm_output("[1,2]")
              << R"(,"parameters":{"thresholdLinear":{"type":"number","unit":"linear-amplitude","minimum":0,"maximum":1}}})"
              << '\n';
}

Wave inspect_wave(std::ifstream& input) {
    constexpr auto pcm_tag = 1u;
    constexpr auto extensible_tag = 0xfffeu;
    constexpr auto header_size = 16u;
    constexpr auto extension_offset = 18u;
    constexpr auto extension_size = 22u;
    // KSDATAFORMAT_SUBTYPE_PCM serialized with RIFF's little-endian GUID fields.
    constexpr std::array<Byte, 16> pcm_subformat{
        0x01, 0x00, 0x00, 0x00, 0x00, 0x00, 0x10, 0x00,
        0x80, 0x00, 0x00, 0xaa, 0x00, 0x38, 0x9b, 0x71,
    };
    std::array<Byte, extension_offset + extension_size> bytes{};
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
            if (wave.rate || size < header_size) throw WaveError{"invalid_wave", "Missing or duplicate PCM format fields."};
            read_exact(input, bytes.data(), header_size);
            const auto tag = read_le(bytes.data(), 2);
            wave.channels = read_le(bytes.data() + 2, 2);
            wave.rate = read_le(bytes.data() + 4, 4);
            const auto bits = read_le(bytes.data() + 14, 2);
            bool pcm24_in_32 = false;
            if (tag == extensible_tag) {
                if (size < bytes.size()) throw WaveError{"invalid_wave", "Incomplete extensible WAVE format."};
                read_exact(input, bytes.data() + header_size, bytes.size() - header_size);
                const auto extra = read_le(bytes.data() + header_size, 2);
                if (extra < extension_size || extra > size - extension_offset) {
                    throw WaveError{"invalid_wave", "Extensible WAVE format size does not match the fmt chunk."};
                }
                const auto valid_bits = read_le(bytes.data() + extension_offset, 2);
                pcm24_in_32 = bits == 32 && valid_bits == 24;
                if (!std::equal(pcm_subformat.begin(), pcm_subformat.end(), bytes.data() + 24) ||
                    (valid_bits != bits && !pcm24_in_32)) {
                    throw WaveError{"unsupported_wave", "Unsupported extensible WAVE integer PCM layout."};
                }
                const auto mask = read_le(bytes.data() + 20, 4);
                constexpr auto front_center = 0x4u;
                constexpr auto front_left_right = 0x3u;
                if (!((wave.channels == 1 && mask == front_center) ||
                      (wave.channels == 2 && mask == front_left_right))) {
                    throw WaveError{"unsupported_wave", "Extensible WAVE requires front-center mono or front-left/right stereo."};
                }
            } else if (tag != pcm_tag) {
                throw WaveError{"unsupported_wave", "Expected integer PCM WAVE."};
            }
            if ((wave.channels != 1 && wave.channels != 2) || (bits != 16 && bits != 24 && !pcm24_in_32)) {
                throw WaveError{"unsupported_wave", "Expected mono or stereo PCM16, packed PCM24 or extensible 24-in-32."};
            }
            wave.sample_bytes = bits / 8;
            const auto align = wave.sample_bytes * wave.channels;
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
    if (!wave.rate || !wave.data_offset || wave.data_size % (wave.sample_bytes * wave.channels)) {
        throw WaveError{"invalid_wave", "Expected a format chunk and complete PCM frames."};
    }
    input.seekg(wave.data_offset);
    return wave;
}

std::ifstream open_wave(const std::filesystem::path& path) {
    std::ifstream input(path, std::ios::binary | std::ios::ate);
    if (!input) throw WaveError{"input_open", "Cannot open input WAVE."};
    return input;
}

struct FrameRange {
    std::uint32_t start, count;
};

void seek_frame_range(std::ifstream& input, const Wave& wave, FrameRange range) {
    const auto frame_size = wave.sample_bytes * wave.channels;
    const auto source_frames = wave.data_size / frame_size;
    if (range.start > source_frames || range.count > source_frames - range.start) {
        throw WaveError{"invalid_frame_range", "Frame range exceeds the WAVE data."};
    }
    input.seekg(static_cast<std::streamoff>(wave.data_offset + std::uint64_t{range.start} * frame_size));
    if (!input) throw WaveError{"invalid_wave", "Cannot seek to the WAVE frame range."};
}

template <typename Char>
std::uint32_t parse_frame(std::basic_string_view<Char> text, const char* error_code = "invalid_frame_range") {
    std::uint32_t value = 0;
    if (text.empty()) throw WaveError{error_code, "Expected an unsigned frame value."};
    for (const auto character : text) {
        if (character < '0' || character > '9' ||
            value > (std::numeric_limits<std::uint32_t>::max() - static_cast<unsigned>(character - '0')) / 10) {
            throw WaveError{error_code, "Expected an unsigned 32-bit frame value."};
        }
        value = value * 10 + static_cast<unsigned>(character - '0');
    }
    return value;
}

double mean_linear(std::int64_t sum, std::uint32_t frames, double full_scale = 32768.0) {
    return frames ? static_cast<double>(sum) / (full_scale * frames) : 0;
}

template <typename Char>
double parse_unit_amplitude(const Char* text, const char* error_code, const char* message) {
    std::basic_istringstream<Char> parameter(text);
    parameter.imbue(std::locale::classic());
    double value;
    if (!(parameter >> value) || !(parameter >> std::ws).eof() || !std::isfinite(value) || value < 0 || value > 1) {
        throw WaveError{error_code, message};
    }
    return value;
}

struct InspectionFlags {
    bool dc_offset{};
    bool crest_factor{};
    bool pcm16_limits{};
    bool stereo_similarity{};
    bool mid_side_rms{};
    bool mid_side_peak{};
    bool mid_side_peak_frames{};
    bool mid_side_window_peaks{};
    bool mid_side_window_rms{};
    bool stereo_window_similarity{};
    bool window_dc_offset{};
    bool window_rms{};
    bool window_crest_factor{};
    bool window_pcm16_limits{};
    bool window_peak_frames{};
};

template <bool Pcm24>
void print_levels(std::ifstream& input, const Wave& wave, std::optional<FrameRange> requested,
                  std::optional<std::uint32_t> frames_per_window, InspectionFlags flags) {
    // A full-length PCM24 RIFF can exceed the 64-bit PCM16 energy accumulators.
    using Energy = std::conditional_t<Pcm24, long double, std::uint64_t>;
    using SignedEnergy = std::conditional_t<Pcm24, long double, std::int64_t>;
    constexpr std::size_t block_frames = 4096;
    const auto sample_bytes = wave.sample_bytes;
    const auto read_sample = Pcm24 ? (sample_bytes == 4 ? read_pcm24_in_32 : read_pcm24) : read_pcm16;
    static constexpr double full_scale = Pcm24 ? 8388608.0 : 32768.0;
    static constexpr auto mid_side_scale = 2 * full_scale;
    struct Pcm16Limits {
        std::uint32_t negative_samples{};
        std::uint32_t positive_samples{};

        void observe(std::int32_t sample) {
            negative_samples += sample == -32768;
            positive_samples += sample == 32767;
        }
    };
    struct Level {
        std::int32_t peak{};
        Energy squares{};
        std::int64_t sum{};
        Pcm16Limits limits;
    };
    std::array<Level, 2> levels{};
    const bool stereo = wave.channels == 2;
    const bool accumulate_dot = stereo && flags.stereo_similarity;
    const bool measure_mid_side_rms = stereo && flags.mid_side_rms;
    const bool measure_mid_side_peak = stereo && (flags.mid_side_peak || flags.mid_side_peak_frames);
    const bool measure_window_peaks = stereo && flags.mid_side_window_peaks;
    const bool measure_window_rms = stereo && flags.mid_side_window_rms;
    const bool measure_window_similarity = stereo && flags.stereo_window_similarity;
    const bool collect_window_squares = flags.window_rms || flags.window_crest_factor;
    SignedEnergy stereo_dot{};
    std::array<Energy, 2> mid_side_energy{};
    struct Peak {
        std::int32_t magnitude{};
        std::uint32_t frame{};

        void observe(std::int32_t sample, std::uint32_t source_frame) {
            const auto absolute = std::abs(sample);
            if (absolute > magnitude) {
                magnitude = absolute;
                frame = source_frame;
            }
        }
    };
    Peak mid_peak;
    Peak side_peak;
    std::array<Byte, block_frames * 8> bytes{};
    const auto frame_size = sample_bytes * wave.channels;
    const auto source_frames = wave.data_size / frame_size;
    const auto range = requested.value_or(FrameRange{0, source_frames});
    if (requested) seek_frame_range(input, wave, range);
    std::vector<std::array<std::int32_t, 2>> peaks;
    std::vector<std::array<std::int32_t, 2>> mid_side_window_peaks;
    std::vector<std::array<Energy, 2>> mid_side_window_energy;
    struct StereoEnergy {
        Energy left{};
        Energy right{};
        SignedEnergy dot{};
    };
    std::vector<StereoEnergy> stereo_window_energy;
    std::vector<std::array<std::int64_t, 2>> window_sums;
    std::vector<std::array<Energy, 2>> window_squares;
    std::vector<std::array<Pcm16Limits, 2>> window_limits;
    std::vector<std::array<std::uint32_t, 2>> window_peak_frames;
    if ((flags.mid_side_window_peaks || flags.mid_side_window_rms || flags.stereo_window_similarity
         || flags.window_dc_offset || collect_window_squares || flags.window_pcm16_limits || flags.window_peak_frames)
        && !frames_per_window) {
        throw WaveError{"invalid_window_size", "Optional window measurements require --frames-per-window."};
    }
    if (frames_per_window) {
        const auto width = *frames_per_window;
        if (width == 0) throw WaveError{"invalid_window_size", "Expected at least one frame per window."};
        const auto window_count = range.count / width + (range.count % width != 0);
        if (window_count > max_inspection_windows) {
            throw WaveError{"window_limit", "Choose more frames per window or a shorter frame range."};
        }
        peaks.resize(window_count);
        if (measure_window_peaks) mid_side_window_peaks.resize(window_count);
        if (measure_window_rms) mid_side_window_energy.resize(window_count);
        if (measure_window_similarity) stereo_window_energy.resize(window_count);
        if (flags.window_dc_offset) window_sums.resize(window_count);
        if (collect_window_squares) window_squares.resize(window_count);
        if (flags.window_pcm16_limits) window_limits.resize(window_count);
        if (flags.window_peak_frames) window_peak_frames.resize(window_count);
    }
    std::uint32_t position = 0;
    for (std::size_t remaining = std::size_t{range.count} * frame_size; remaining > 0;) {
        const auto size = std::min(remaining, block_frames * frame_size);
        read_exact(input, bytes.data(), size);
        for (std::size_t offset = 0; offset < size; offset += frame_size, ++position) {
            if (accumulate_dot || measure_mid_side_rms || measure_mid_side_peak || measure_window_peaks || measure_window_rms
                || measure_window_similarity) {
                const auto left = read_sample(bytes.data() + offset);
                const auto right = read_sample(bytes.data() + offset + sample_bytes);
                const auto mid = left + right;
                const auto side = left - right;
                if (accumulate_dot) stereo_dot += std::int64_t{left} * right;
                if (flags.mid_side_rms) {
                    // Accumulate the difference directly to retain very small Side signals.
                    mid_side_energy[0] += std::int64_t{mid} * mid;
                    mid_side_energy[1] += std::int64_t{side} * side;
                }
                if (measure_mid_side_peak) {
                    mid_peak.observe(mid, range.start + position);
                    side_peak.observe(side, range.start + position);
                }
                if (measure_window_peaks) {
                    auto& window = mid_side_window_peaks[position / *frames_per_window];
                    window[0] = std::max(window[0], std::abs(mid));
                    window[1] = std::max(window[1], std::abs(side));
                }
                if (measure_window_rms) {
                    auto& energy = mid_side_window_energy[position / *frames_per_window];
                    // Squaring a full-scale sum needs more than 32 bits.
                    energy[0] += std::int64_t{mid} * mid;
                    energy[1] += std::int64_t{side} * side;
                }
                if (measure_window_similarity) {
                    auto& energy = stereo_window_energy[position / *frames_per_window];
                    energy.left += std::int64_t{left} * left;
                    energy.right += std::int64_t{right} * right;
                    energy.dot += std::int64_t{left} * right;
                }
            }
            for (std::size_t channel = 0; channel < wave.channels; ++channel) {
                const auto sample = read_sample(bytes.data() + offset + channel * sample_bytes);
                const auto magnitude = std::abs(sample);
                const auto squared = static_cast<std::uint64_t>(magnitude) * magnitude;
                auto& level = levels[channel];
                level.peak = std::max(level.peak, magnitude);
                if (frames_per_window) {
                    const auto index = position / *frames_per_window;
                    auto& peak = peaks[index][channel];
                    if (magnitude > peak) {
                        peak = magnitude;
                        if (flags.window_peak_frames) window_peak_frames[index][channel] = range.start + position;
                    }
                    if (flags.window_dc_offset) window_sums[index][channel] += sample;
                    if (collect_window_squares) window_squares[index][channel] += squared;
                    if (flags.window_pcm16_limits) window_limits[index][channel].observe(sample);
                }
                level.squares += squared;
                if (flags.dc_offset) level.sum += sample;
                if (flags.pcm16_limits) level.limits.observe(sample);
            }
        }
        remaining -= size;
    }
    std::cout.imbue(std::locale::classic());
    std::cout << std::setprecision(std::numeric_limits<double>::max_digits10)
              << "{\"operation\":\"" << inspection_operation << "\",\"resultVersion\":" << result_version
              << ",\"sampleRateHz\":" << wave.rate << ",\"channels\":" << wave.channels
              << ",\"frames\":" << range.count;
    if constexpr (Pcm24) std::cout << ",\"sampleBits\":24";
    if (sample_bytes == 4) std::cout << ",\"sourceContainerBits\":32";
    if (requested) std::cout << ",\"startFrame\":" << range.start << ",\"sourceFrames\":" << source_frames;
    const auto rms_linear = [](Energy squares, std::uint32_t count) {
        return count ? std::sqrt(static_cast<double>(squares) / count) / full_scale : 0.0;
    };
    const auto print_crest_factor = [](std::int32_t peak, Energy squares, std::uint32_t count) {
        if (squares == 0) {
            std::cout << "null";
            return;
        }
        const auto peak_energy = static_cast<Energy>(std::int64_t{peak} * peak) * count;
        std::cout << std::max(1.0, std::sqrt(static_cast<double>(peak_energy) / static_cast<double>(squares)));
    };
    const auto print_limits = [](const Pcm16Limits& limits) {
        std::cout << "{\"negativeSamples\":" << limits.negative_samples
                  << ",\"positiveSamples\":" << limits.positive_samples << '}';
    };
    std::cout << ",\"levels\":[";
    for (std::size_t channel = 0; channel < wave.channels; ++channel) {
        const auto& level = levels[channel];
        const auto rms = rms_linear(level.squares, range.count);
        if (channel) std::cout << ',';
        std::cout << "{\"peakLinear\":" << level.peak / full_scale << ",\"rmsLinear\":" << rms;
        if (flags.crest_factor) {
            std::cout << ",\"crestFactorLinear\":";
            print_crest_factor(level.peak, level.squares, range.count);
        }
        if (flags.dc_offset) {
            std::cout << ",\"dcOffsetLinear\":" << mean_linear(level.sum, range.count, full_scale);
        }
        if (flags.pcm16_limits) {
            std::cout << ",\"pcm16Limits\":";
            print_limits(level.limits);
        }
        std::cout << '}';
    }
    std::cout << ']';
    const auto print_similarity = [](const StereoEnergy& sums) {
        if (sums.left != 0 && sums.right != 0) {
            const auto energy = static_cast<double>(sums.left) * static_cast<double>(sums.right);
            const auto similarity = static_cast<double>(sums.dot) / std::sqrt(energy);
            std::cout << std::clamp(similarity, -1.0, 1.0);
        } else {
            std::cout << "null";
        }
    };
    if (flags.stereo_similarity) {
        std::cout << ",\"stereoSimilarity\":";
        print_similarity({levels[0].squares, levels[1].squares, stereo_dot});
    }
    const auto mid_side_rms = [](Energy squares, std::uint32_t count) {
        return count ? std::sqrt(static_cast<double>(squares) / count) / mid_side_scale : 0.0;
    };
    if (flags.mid_side_rms) {
        std::cout << ",\"midSideRms\":";
        if (stereo) {
            std::cout << "{\"midLinear\":" << mid_side_rms(mid_side_energy[0], range.count)
                      << ",\"sideLinear\":" << mid_side_rms(mid_side_energy[1], range.count) << '}';
        } else {
            std::cout << "null";
        }
    }
    if (flags.mid_side_peak) {
        std::cout << ",\"midSidePeak\":";
        if (stereo) {
            std::cout << "{\"midLinear\":" << mid_peak.magnitude / mid_side_scale
                      << ",\"sideLinear\":" << side_peak.magnitude / mid_side_scale << '}';
        } else {
            std::cout << "null";
        }
    }
    if (flags.mid_side_peak_frames) {
        std::cout << ",\"midSidePeakFrames\":";
        if (stereo) {
            const auto print_frame = [](const Peak& peak) {
                if (peak.magnitude != 0) std::cout << peak.frame;
                else std::cout << "null";
            };
            std::cout << "{\"midFrame\":";
            print_frame(mid_peak);
            std::cout << ",\"sideFrame\":";
            print_frame(side_peak);
            std::cout << '}';
        } else {
            std::cout << "null";
        }
    }
    if (frames_per_window) {
        std::cout << ",\"framesPerWindow\":" << *frames_per_window << ",\"windows\":[";
        std::uint32_t first = 0;
        for (std::size_t index = 0; index < peaks.size(); ++index) {
            const auto& window = peaks[index];
            const auto count = std::min(*frames_per_window, range.count - first);
            if (first) std::cout << ',';
            std::cout << "{\"startFrame\":" << range.start + first << ",\"frames\":" << count << ",\"peakLinear\":[";
            for (std::size_t channel = 0; channel < wave.channels; ++channel) {
                if (channel) std::cout << ',';
                std::cout << window[channel] / full_scale;
            }
            std::cout << ']';
            if (flags.mid_side_window_peaks) {
                std::cout << ",\"midSidePeak\":";
                if (measure_window_peaks) {
                    const auto& mid_side = mid_side_window_peaks[index];
                    std::cout << "{\"midLinear\":" << mid_side[0] / mid_side_scale
                              << ",\"sideLinear\":" << mid_side[1] / mid_side_scale << '}';
                } else {
                    std::cout << "null";
                }
            }
            if (flags.mid_side_window_rms) {
                std::cout << ",\"midSideRms\":";
                if (measure_window_rms) {
                    const auto& energy = mid_side_window_energy[index];
                    std::cout << "{\"midLinear\":" << mid_side_rms(energy[0], count)
                              << ",\"sideLinear\":" << mid_side_rms(energy[1], count) << '}';
                } else {
                    std::cout << "null";
                }
            }
            if (flags.stereo_window_similarity) {
                std::cout << ",\"stereoSimilarity\":";
                print_similarity(measure_window_similarity ? stereo_window_energy[index] : StereoEnergy{});
            }
            if (flags.window_dc_offset) {
                std::cout << ",\"dcOffsetLinear\":[";
                for (std::size_t channel = 0; channel < wave.channels; ++channel) {
                    if (channel) std::cout << ',';
                    std::cout << mean_linear(window_sums[index][channel], count, full_scale);
                }
                std::cout << ']';
            }
            if (flags.window_rms) {
                std::cout << ",\"rmsLinear\":[";
                for (std::size_t channel = 0; channel < wave.channels; ++channel) {
                    if (channel) std::cout << ',';
                    std::cout << rms_linear(window_squares[index][channel], count);
                }
                std::cout << ']';
            }
            if (flags.window_crest_factor) {
                std::cout << ",\"crestFactorLinear\":[";
                for (std::size_t channel = 0; channel < wave.channels; ++channel) {
                    if (channel) std::cout << ',';
                    print_crest_factor(window[channel], window_squares[index][channel], count);
                }
                std::cout << ']';
            }
            if (flags.window_pcm16_limits) {
                std::cout << ",\"pcm16Limits\":[";
                for (std::size_t channel = 0; channel < wave.channels; ++channel) {
                    if (channel) std::cout << ',';
                    print_limits(window_limits[index][channel]);
                }
                std::cout << ']';
            }
            if (flags.window_peak_frames) {
                std::cout << ",\"peakFrames\":[";
                for (std::size_t channel = 0; channel < wave.channels; ++channel) {
                    if (channel) std::cout << ',';
                    if (window[channel] != 0) std::cout << window_peak_frames[index][channel];
                    else std::cout << "null";
                }
                std::cout << ']';
            }
            std::cout << '}';
            first += count;
        }
        std::cout << ']';
    }
    std::cout << "}\n";
}

void write_exact(std::FILE* output, const Byte* bytes, std::size_t size) {
    if (std::fwrite(bytes, 1, size, output) != size) throw WaveError{"output_write", "Cannot write output WAVE."};
}

void write_data_padding(std::FILE* output, std::uint32_t data_size) {
    if (data_size & 1u) {
        const Byte padding = 0;
        write_exact(output, &padding, 1);
    }
}

void pack_pcm24_in_place(Byte* bytes, std::size_t samples) {
    for (std::size_t sample = 0; sample < samples; ++sample) {
        const auto value = read_pcm24_in_32(bytes + 4 * sample);
        write_le(bytes + 3 * sample, 3, static_cast<std::uint32_t>(value));
    }
}

void copy_pcm(std::ifstream& input, std::FILE* output, std::size_t remaining, bool pcm24_in_32 = false) {
    std::array<Byte, 4096 * 4> bytes{};
    while (remaining > 0) {
        const auto size = std::min(remaining, bytes.size());
        read_exact(input, bytes.data(), size);
        if (pcm24_in_32) pack_pcm24_in_place(bytes.data(), size / 4);
        write_exact(output, bytes.data(), pcm24_in_32 ? (size / 4) * 3 : size);
        remaining -= size;
    }
}

void write_wave_header(std::FILE* output, const Wave& wave) {
    std::array<Byte, 44> header{};
    const auto frame_size = wave.sample_bytes * wave.channels;
    std::memcpy(header.data(), "RIFF", 4);
    write_le(header.data() + 4, 4, 36 + wave.data_size + (wave.data_size & 1u));
    std::memcpy(header.data() + 8, "WAVEfmt ", 8);
    write_le(header.data() + 16, 4, 16);
    write_le(header.data() + 20, 2, 1);
    write_le(header.data() + 22, 2, wave.channels);
    write_le(header.data() + 24, 4, wave.rate);
    write_le(header.data() + 28, 4, wave.rate * frame_size);
    write_le(header.data() + 32, 2, frame_size);
    write_le(header.data() + 34, 2, wave.sample_bytes * 8);
    std::memcpy(header.data() + 36, "data", 4);
    write_le(header.data() + 40, 4, wave.data_size);
    write_exact(output, header.data(), header.size());
}

struct WriteResult {
    std::uint64_t clipped_samples{};
    std::int32_t peak{};
};

struct FadeProcessor {
    portable_dsp::GainTimeline timeline;
    portable_dsp::GainSmoother smoother;
    std::uint64_t frame{};

    bool process(float* samples, std::size_t frames, std::size_t channels) {
        std::array<portable_dsp::GainRampEvent, 2> events{};
        const auto block = timeline.events_for_block(frame, frames, events.data(), events.size());
        if (block.status != portable_dsp::GainBlockStatus::ok ||
            !smoother.process(samples, frames, channels, events.data(), block.event_count)) {
            return false;
        }
        frame += frames;
        return true;
    }
};

template <typename Process>
void process_pcm(Byte* bytes, std::size_t count, std::uint32_t sample_bytes, float* samples, WriteResult& result,
                 Process process) {
    const auto read_sample = sample_bytes == 3 ? read_pcm24 : read_pcm16;
    const float scale = sample_bytes == 3 ? 8388608.0f : 32768.0f;
    const double minimum = -scale;
    const double maximum = static_cast<double>(scale) - 1;
    for (std::size_t i = 0; i < count; ++i) {
        samples[i] = read_sample(bytes + sample_bytes * i) / scale;
    }
    if (!process(samples)) {
        throw WaveError{"processing_failed", "Portable DSP rejected gain processing."};
    }
    for (std::size_t i = 0; i < count; ++i) {
        const double rounded = std::round(static_cast<double>(samples[i]) * scale);
        result.clipped_samples += rounded < minimum || rounded > maximum;
        const auto pcm = static_cast<std::int32_t>(std::clamp(rounded, minimum, maximum));
        result.peak = std::max(result.peak, std::abs(pcm));
        write_le(bytes + sample_bytes * i, sample_bytes, static_cast<std::uint32_t>(pcm));
    }
}

WriteResult render(std::ifstream& input, std::FILE* output, const Wave& wave, std::optional<float> gain,
                   FadeProcessor* fade) {
    const bool pcm24_in_32 = wave.sample_bytes == 4;
    auto destination_wave = wave;
    if (pcm24_in_32) {
        destination_wave.sample_bytes = 3;
        destination_wave.data_size = (wave.data_size / wave.sample_bytes) * destination_wave.sample_bytes;
    }
    write_wave_header(output, destination_wave);
    if (!gain && !fade) {
        copy_pcm(input, output, wave.data_size, pcm24_in_32);
        write_data_padding(output, destination_wave.data_size);
        return {};
    }
    std::array<Byte, 4096 * 8> bytes{};
    std::array<float, 4096 * 2> samples{};
    WriteResult result;
    const std::size_t frame_size = wave.sample_bytes * wave.channels;
    for (std::size_t remaining = wave.data_size; remaining > 0;) {
        const auto size = std::min(remaining, 4096 * frame_size);
        read_exact(input, bytes.data(), size);
        const auto count = size / wave.sample_bytes;
        if (pcm24_in_32) pack_pcm24_in_place(bytes.data(), count);
        process_pcm(bytes.data(), count, destination_wave.sample_bytes, samples.data(), result, [&](float* block) {
            if (fade) return fade->process(block, size / frame_size, wave.channels);
            return portable_dsp::process_gain(block, count, *gain);
        });
        write_exact(output, bytes.data(), count * destination_wave.sample_bytes);
        remaining -= size;
    }
    write_data_padding(output, destination_wave.data_size);
    return result;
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

WriteResult write_wave(std::ifstream& input, const std::filesystem::path& path, const Wave& wave,
                       std::optional<float> gain, FadeProcessor* fade = nullptr) {
    return write_new_wave(path, [&](std::FILE* output) { return render(input, output, wave, gain, fade); });
}

void extract_wave(std::ifstream& input, Wave wave, const std::filesystem::path& path, FrameRange range) {
    const auto frame_size = wave.sample_bytes * wave.channels;
    const auto source_frames = wave.data_size / frame_size;
    seek_frame_range(input, wave, range);
    wave.data_size = range.count * frame_size;
    write_wave(input, path, wave, std::nullopt);
    std::cout.imbue(std::locale::classic());
    std::cout << "{\"operation\":\"" << extraction_operation << "\",\"resultVersion\":" << result_version
              << ",\"sampleRateHz\":" << wave.rate << ",\"channels\":" << wave.channels
              << ",\"frames\":" << range.count << ",\"startFrame\":" << range.start
              << ",\"sourceFrames\":" << source_frames;
    if (wave.sample_bytes >= 3) std::cout << ",\"sampleBits\":24";
    if (wave.sample_bytes == 4) std::cout << ",\"sourceContainerBits\":32";
    std::cout << "}\n";
}

void normalize_wave(std::ifstream& input, const Wave& wave, const std::filesystem::path& destination, double target) {
    std::int32_t peak = 0;
    std::array<Byte, 4096 * 8> bytes{};
    const auto sample_bytes = wave.sample_bytes;
    const bool pcm24 = sample_bytes >= 3;
    const auto read_sample = pcm24 ? (sample_bytes == 4 ? read_pcm24_in_32 : read_pcm24) : read_pcm16;
    const double scale = pcm24 ? 8388608.0 : 32768.0;
    const auto frame_size = sample_bytes * wave.channels;
    for (std::size_t remaining = wave.data_size; remaining > 0;) {
        const auto size = std::min(remaining, std::size_t{4096} * frame_size);
        read_exact(input, bytes.data(), size);
        for (std::size_t offset = 0; offset < size; offset += sample_bytes) {
            peak = std::max(peak, std::abs(read_sample(bytes.data() + offset)));
        }
        remaining -= size;
    }
    const auto source_peak = peak / scale;
    const auto gain = peak ? static_cast<float>(target / source_peak) : 1.0f;
    const auto frames = wave.data_size / frame_size;
    seek_frame_range(input, wave, {0, frames});
    const auto result = write_wave(input, destination, wave, gain);
    std::cout.imbue(std::locale::classic());
    std::cout << std::setprecision(std::numeric_limits<double>::max_digits10)
              << "{\"operation\":\"" << normalization_operation << "\",\"resultVersion\":" << result_version
              << ",\"sampleRateHz\":" << wave.rate << ",\"channels\":" << wave.channels << ",\"frames\":" << frames
              << ",\"targetPeakLinear\":" << target << ",\"sourcePeakLinear\":" << source_peak
              << ",\"outputPeakLinear\":" << result.peak / scale << ",\"linearGain\":" << gain
              << ",\"clippedSamples\":" << result.clipped_samples;
    if (pcm24) std::cout << ",\"sampleBits\":24";
    if (sample_bytes == 4) std::cout << ",\"sourceContainerBits\":32";
    std::cout << "}\n";
}

void fade_wave(std::ifstream& input, const Wave& wave, const std::filesystem::path& destination,
               std::uint32_t fade_in, std::uint32_t fade_out) {
    const auto frames = wave.data_size / (wave.sample_bytes * wave.channels);
    const bool pcm24 = wave.sample_bytes >= 3;
    if (fade_in == 1 || fade_out == 1 || std::uint64_t{fade_in} + fade_out > frames) {
        throw WaveError{"invalid_fade_frames", "Each fade needs zero or at least two frames, without overlap."};
    }
    std::array<portable_dsp::GainPoint, 2> points{};
    std::size_t count = 0;
    if (fade_in) points[count++] = {1, 1.0f, fade_in - 1};
    if (fade_out) points[count++] = {frames - fade_out + 1, 0.0f, fade_out - 1};
    FadeProcessor fade;
    if (!fade.smoother.reset(fade_in ? 0.0f : 1.0f) || !fade.timeline.set_points(points.data(), count)) {
        throw WaveError{"processing_failed", "Portable DSP rejected the fade schedule."};
    }
    const auto result = write_wave(input, destination, wave, std::nullopt, &fade);
    std::cout.imbue(std::locale::classic());
    std::cout << std::setprecision(std::numeric_limits<double>::max_digits10)
              << "{\"operation\":\"" << fade_operation << "\",\"resultVersion\":" << result_version
              << ",\"sampleRateHz\":" << wave.rate << ",\"channels\":" << wave.channels << ",\"frames\":" << frames
              << ",\"fadeInFrames\":" << fade_in << ",\"fadeOutFrames\":" << fade_out
              << ",\"outputPeakLinear\":" << result.peak / (pcm24 ? 8388608.0 : 32768.0);
    if (pcm24) std::cout << ",\"sampleBits\":24";
    if (wave.sample_bytes == 4) std::cout << ",\"sourceContainerBits\":32";
    std::cout << "}\n";
}

enum class StereoChannel { left, right };

void write_stereo_as_mono(std::ifstream& input, const Wave& wave, const std::filesystem::path& destination,
                          std::optional<StereoChannel> channel = std::nullopt) {
    if (wave.channels != 2) throw WaveError{"unsupported_wave", "Expected stereo integer PCM."};
    const auto sample_bytes = wave.sample_bytes;
    const auto frame_size = 2 * sample_bytes;
    const bool pcm24 = sample_bytes >= 3;
    const auto read_sample = pcm24 ? (sample_bytes == 4 ? read_pcm24_in_32 : read_pcm24) : read_pcm16;
    const auto frames = wave.data_size / frame_size;
    auto mono = wave;
    mono.channels = 1;
    mono.sample_bytes = pcm24 ? 3 : 2;
    mono.data_size = frames * mono.sample_bytes;
    const auto mono_sample = [channel, sample_bytes, read_sample](const Byte* stereo_frame) {
        const auto left = read_sample(stereo_frame);
        const auto right = read_sample(stereo_frame + sample_bytes);
        if (channel) return *channel == StereoChannel::right ? right : left;
        const auto sum = left + right;
        // Integer division truncates toward zero. Adjust half ties away from zero.
        return sum / 2 + sum % 2;
    };
    const auto peak = write_new_wave(destination, [&](std::FILE* output) {
        constexpr std::size_t block_frames = 4096;
        write_wave_header(output, mono);
        std::array<Byte, block_frames * 8> block{};
        std::int32_t output_peak = 0;
        for (std::size_t remaining = wave.data_size; remaining > 0;) {
            const auto size = std::min(remaining, block_frames * frame_size);
            read_exact(input, block.data(), size);
            const auto count = size / frame_size;
            for (std::size_t frame = 0; frame < count; ++frame) {
                const auto sample = mono_sample(block.data() + frame_size * frame);
                output_peak = std::max(output_peak, std::abs(sample));
                write_le(block.data() + mono.sample_bytes * frame, mono.sample_bytes, static_cast<std::uint32_t>(sample));
            }
            write_exact(output, block.data(), count * mono.sample_bytes);
            remaining -= size;
        }
        write_data_padding(output, mono.data_size);
        return output_peak;
    });
    std::cout.imbue(std::locale::classic());
    std::cout << std::setprecision(std::numeric_limits<double>::max_digits10)
              << "{\"operation\":\"" << (channel ? select_channel_operation : downmix_operation)
              << "\",\"resultVersion\":" << result_version
              << ",\"sampleRateHz\":" << mono.rate << ",\"sourceChannels\":" << wave.channels
              << ",\"channels\":" << mono.channels << ",\"frames\":" << frames
              << ",\"outputPeakLinear\":" << peak / (pcm24 ? 8388608.0 : 32768.0);
    if (channel) std::cout << ",\"sourceChannel\":\"" << (*channel == StereoChannel::right ? "right" : "left") << '"';
    if (pcm24) std::cout << ",\"sampleBits\":24";
    if (sample_bytes == 4) std::cout << ",\"sourceContainerBits\":32";
    std::cout << "}\n";
}

void join_stereo(std::ifstream& left, std::ifstream& right, const std::filesystem::path& destination) {
    const auto left_wave = inspect_wave(left);
    const auto right_wave = inspect_wave(right);
    if (left_wave.channels != 1 || right_wave.channels != 1) {
        throw WaveError{"unsupported_wave", "Expected two mono integer PCM inputs."};
    }
    const auto left_frames = left_wave.data_size / left_wave.sample_bytes;
    const auto right_frames = right_wave.data_size / right_wave.sample_bytes;
    const bool pcm24 = left_wave.sample_bytes >= 3;
    if (left_wave.rate != right_wave.rate || left_frames != right_frames || pcm24 != (right_wave.sample_bytes >= 3)) {
        throw WaveError{"incompatible_waves", "Both mono inputs need the same sample rate, frame count and bit depth."};
    }
    constexpr auto riff_limit = std::numeric_limits<std::uint32_t>::max();
    const auto sample_bytes = pcm24 ? 3u : 2u;
    const auto frame_size = 2 * sample_bytes;
    if (left_wave.rate > riff_limit / frame_size || left_frames > (riff_limit - 36) / frame_size) {
        throw WaveError{"output_limit", "The stereo output exceeds a RIFF WAVE header limit."};
    }
    const Wave stereo{2, left_wave.rate, left_frames * frame_size, 0, sample_bytes};
    const auto copy_sample = [sample_bytes](Byte* output, const Byte* input, unsigned input_bytes) {
        if (input_bytes == 4) {
            write_le(output, sample_bytes, static_cast<std::uint32_t>(read_pcm24_in_32(input)));
        } else {
            std::memcpy(output, input, sample_bytes);
        }
    };
    const auto frames = write_new_wave(destination, [&](std::FILE* output) {
        constexpr std::size_t block_frames = 4096;
        write_wave_header(output, stereo);
        std::array<Byte, block_frames * 4> left_block{}, right_block{};
        std::array<Byte, block_frames * 6> stereo_block{};
        for (std::size_t remaining = left_frames; remaining > 0;) {
            const auto count = std::min(remaining, block_frames);
            read_exact(left, left_block.data(), count * left_wave.sample_bytes);
            read_exact(right, right_block.data(), count * right_wave.sample_bytes);
            for (std::size_t frame = 0; frame < count; ++frame) {
                auto* stereo_frame = stereo_block.data() + frame_size * frame;
                copy_sample(stereo_frame, left_block.data() + left_wave.sample_bytes * frame, left_wave.sample_bytes);
                copy_sample(stereo_frame + sample_bytes, right_block.data() + right_wave.sample_bytes * frame,
                            right_wave.sample_bytes);
            }
            write_exact(output, stereo_block.data(), count * frame_size);
            remaining -= count;
        }
        return stereo.data_size / frame_size;
    });
    std::cout.imbue(std::locale::classic());
    std::cout << "{\"operation\":\"" << join_stereo_operation << "\",\"resultVersion\":" << result_version
              << ",\"sampleRateHz\":" << stereo.rate << ",\"channels\":" << stereo.channels
              << ",\"frames\":" << frames;
    if (pcm24) std::cout << ",\"sampleBits\":24";
    if (left_wave.sample_bytes == 4) std::cout << ",\"leftSourceContainerBits\":32";
    if (right_wave.sample_bytes == 4) std::cout << ",\"rightSourceContainerBits\":32";
    std::cout << "}\n";
}

void concatenate_waves(std::ifstream& first, std::ifstream& second, const std::filesystem::path& destination) {
    const auto first_wave = inspect_wave(first);
    const auto second_wave = inspect_wave(second);
    const bool pcm24 = first_wave.sample_bytes >= 3;
    if (first_wave.rate != second_wave.rate || first_wave.channels != second_wave.channels ||
        pcm24 != (second_wave.sample_bytes >= 3)) {
        throw WaveError{"incompatible_waves", "Both inputs need the same sample rate, channel count and bit depth."};
    }
    const auto first_frames = first_wave.data_size / (first_wave.sample_bytes * first_wave.channels);
    const auto second_frames = second_wave.data_size / (second_wave.sample_bytes * second_wave.channels);
    auto combined = first_wave;
    combined.sample_bytes = pcm24 ? 3 : 2;
    const auto frame_size = combined.sample_bytes * combined.channels;
    const auto size = (std::uint64_t{first_frames} + second_frames) * frame_size;
    if (size + (size & 1u) > std::numeric_limits<std::uint32_t>::max() - 36) {
        throw WaveError{"output_limit", "The concatenated output exceeds a RIFF WAVE header limit."};
    }
    combined.data_size = static_cast<std::uint32_t>(size);
    const auto frames = write_new_wave(destination, [&](std::FILE* output) {
        write_wave_header(output, combined);
        copy_pcm(first, output, first_wave.data_size, first_wave.sample_bytes == 4);
        copy_pcm(second, output, second_wave.data_size, second_wave.sample_bytes == 4);
        write_data_padding(output, combined.data_size);
        return combined.data_size / frame_size;
    });
    std::cout.imbue(std::locale::classic());
    std::cout << "{\"operation\":\"" << concatenate_operation << "\",\"resultVersion\":" << result_version
              << ",\"sampleRateHz\":" << combined.rate << ",\"channels\":" << combined.channels
              << ",\"frames\":" << frames << ",\"firstFrames\":" << first_frames
              << ",\"secondFrames\":" << second_frames;
    if (combined.sample_bytes == 3) std::cout << ",\"sampleBits\":24";
    if (first_wave.sample_bytes == 4) std::cout << ",\"firstSourceContainerBits\":32";
    if (second_wave.sample_bytes == 4) std::cout << ",\"secondSourceContainerBits\":32";
    std::cout << "}\n";
}

void reverse_wave(std::ifstream& input, const Wave& wave, const std::filesystem::path& destination) {
    const auto frame_size = wave.sample_bytes * wave.channels;
    const auto frames = wave.data_size / frame_size;
    const bool pcm24_in_32 = wave.sample_bytes == 4;
    auto reversed = wave;
    if (pcm24_in_32) reversed.sample_bytes = 3;
    const auto output_frame_size = reversed.sample_bytes * reversed.channels;
    reversed.data_size = frames * output_frame_size;
    const auto written = write_new_wave(destination, [&](std::FILE* output) {
        constexpr std::uint32_t block_frames = 4096;
        write_wave_header(output, reversed);
        std::array<Byte, block_frames * 2 * 4> block{};
        for (auto end = frames; end > 0;) {
            const auto count = std::min(end, block_frames);
            seek_frame_range(input, wave, {end - count, count});
            const auto bytes = count * frame_size;
            read_exact(input, block.data(), bytes);
            for (std::uint32_t index = 0; index < count / 2; ++index) {
                auto* first = block.data() + index * frame_size;
                auto* last = block.data() + (count - index - 1) * frame_size;
                std::swap_ranges(first, first + frame_size, last);
            }
            if (pcm24_in_32) pack_pcm24_in_place(block.data(), count * wave.channels);
            write_exact(output, block.data(), count * output_frame_size);
            end -= count;
        }
        write_data_padding(output, reversed.data_size);
        return frames;
    });
    std::cout.imbue(std::locale::classic());
    std::cout << "{\"operation\":\"" << reverse_operation << "\",\"resultVersion\":" << result_version
              << ",\"sampleRateHz\":" << wave.rate << ",\"channels\":" << wave.channels
              << ",\"frames\":" << written;
    if (reversed.sample_bytes == 3) std::cout << ",\"sampleBits\":24";
    if (pcm24_in_32) std::cout << ",\"sourceContainerBits\":32";
    std::cout << "}\n";
}

void pad_silence(std::ifstream& input, Wave wave, const std::filesystem::path& destination,
                 std::uint32_t prefix, std::uint32_t suffix) {
    const auto source_size = wave.data_size;
    const auto source_frames = source_size / (wave.sample_bytes * wave.channels);
    const bool pcm24_in_32 = wave.sample_bytes == 4;
    if (pcm24_in_32) wave.sample_bytes = 3;
    const auto frame_size = wave.sample_bytes * wave.channels;
    const auto size = (std::uint64_t{source_frames} + prefix + suffix) * frame_size;
    if (size + (size & 1u) > std::numeric_limits<std::uint32_t>::max() - 36) {
        throw WaveError{"output_limit", "The padded output exceeds a RIFF WAVE header limit."};
    }
    wave.data_size = static_cast<std::uint32_t>(size);
    const auto frames = write_new_wave(destination, [&](std::FILE* output) {
        write_wave_header(output, wave);
        const std::array<Byte, 4096 * 4> zeros{};
        const auto write_silence = [&](std::size_t remaining) {
            while (remaining > 0) {
                const auto count = std::min(remaining, zeros.size());
                write_exact(output, zeros.data(), count);
                remaining -= count;
            }
        };
        write_silence(prefix * frame_size);
        copy_pcm(input, output, source_size, pcm24_in_32);
        write_silence(suffix * frame_size);
        write_data_padding(output, wave.data_size);
        return wave.data_size / frame_size;
    });
    std::cout.imbue(std::locale::classic());
    std::cout << "{\"operation\":\"" << padding_operation << "\",\"resultVersion\":" << result_version
              << ",\"sampleRateHz\":" << wave.rate << ",\"channels\":" << wave.channels
              << ",\"frames\":" << frames << ",\"sourceFrames\":" << source_frames
              << ",\"prefixFrames\":" << prefix << ",\"suffixFrames\":" << suffix;
    if (wave.sample_bytes == 3) std::cout << ",\"sampleBits\":24";
    if (pcm24_in_32) std::cout << ",\"sourceContainerBits\":32";
    std::cout << "}\n";
}

void invert_polarity(std::ifstream& input, const Wave& wave, const std::filesystem::path& destination,
                     std::optional<StereoChannel> channel) {
    if (channel && wave.channels != 2) {
        throw WaveError{"unsupported_wave", "Select all for a mono input."};
    }
    const auto input_frame_size = wave.sample_bytes * wave.channels;
    const bool pcm24 = wave.sample_bytes >= 3;
    const bool pcm24_in_32 = wave.sample_bytes == 4;
    auto inverted_wave = wave;
    if (pcm24_in_32) inverted_wave.sample_bytes = 3;
    const auto sample_bytes = inverted_wave.sample_bytes;
    const auto frame_size = sample_bytes * wave.channels;
    const auto frames = wave.data_size / input_frame_size;
    inverted_wave.data_size = frames * frame_size;
    const auto read_sample = pcm24 ? read_pcm24 : read_pcm16;
    const std::int32_t maximum = pcm24 ? 8388607 : 32767;
    const auto first_channel = channel == StereoChannel::right ? 1u : 0u;
    const auto end_channel = first_channel + (channel ? 1u : wave.channels);
    const auto saturated = write_new_wave(destination, [&](std::FILE* output) {
        constexpr std::size_t block_frames = 4096;
        write_wave_header(output, inverted_wave);
        std::array<Byte, block_frames * 8> block{};
        std::uint64_t saturated_samples = 0;
        for (std::size_t remaining = wave.data_size; remaining > 0;) {
            const auto size = std::min(remaining, block_frames * input_frame_size);
            read_exact(input, block.data(), size);
            const auto count = size / input_frame_size;
            if (pcm24_in_32) pack_pcm24_in_place(block.data(), count * wave.channels);
            const auto output_size = count * frame_size;
            for (std::size_t frame = 0; frame < output_size; frame += frame_size) {
                for (auto index = first_channel; index < end_channel; ++index) {
                    auto* bytes = block.data() + frame + index * sample_bytes;
                    const auto inverted = -read_sample(bytes);
                    saturated_samples += inverted > maximum;
                    write_le(bytes, sample_bytes, static_cast<std::uint32_t>(std::min(inverted, maximum)));
                }
            }
            write_exact(output, block.data(), output_size);
            remaining -= size;
        }
        write_data_padding(output, inverted_wave.data_size);
        return saturated_samples;
    });
    const auto side = !channel ? "all" : (*channel == StereoChannel::left ? "left" : "right");
    std::cout.imbue(std::locale::classic());
    std::cout << "{\"operation\":\"" << polarity_operation << "\",\"resultVersion\":" << result_version
              << ",\"sampleRateHz\":" << wave.rate << ",\"channels\":" << wave.channels
              << ",\"frames\":" << frames << ",\"sourceChannel\":\"" << side
              << "\",\"saturatedSamples\":" << saturated;
    if (pcm24) std::cout << ",\"sampleBits\":24";
    if (pcm24_in_32) std::cout << ",\"sourceContainerBits\":32";
    std::cout << "}\n";
}

void remove_dc_offset(std::ifstream& input, const Wave& wave, const std::filesystem::path& destination) {
    constexpr std::size_t block_frames = 4096;
    const bool pcm24_in_32 = wave.sample_bytes == 4;
    const bool pcm24 = wave.sample_bytes >= 3;
    const auto read_sample = pcm24 ? read_pcm24 : read_pcm16;
    const auto read_source_sample = pcm24_in_32 ? read_pcm24_in_32 : read_sample;
    const std::int32_t scale = pcm24 ? 8388608 : 32768;
    const std::size_t input_frame_size = wave.sample_bytes * wave.channels;
    const auto frames = static_cast<std::uint32_t>(wave.data_size / input_frame_size);
    auto centered_wave = wave;
    const auto sample_bytes = pcm24 ? 3u : 2u;
    const auto frame_size = sample_bytes * wave.channels;
    centered_wave.sample_bytes = sample_bytes;
    centered_wave.data_size = frames * frame_size;
    std::array<std::int64_t, 2> source_sums{};
    std::array<Byte, block_frames * 8> block{};
    for (std::size_t remaining = wave.data_size; remaining > 0;) {
        const auto size = std::min(remaining, block_frames * input_frame_size);
        read_exact(input, block.data(), size);
        for (std::size_t frame = 0; frame < size; frame += input_frame_size) {
            for (std::size_t channel = 0; channel < wave.channels; ++channel) {
                source_sums[channel] += read_source_sample(block.data() + frame + wave.sample_bytes * channel);
            }
        }
        remaining -= size;
    }
    seek_frame_range(input, wave, {0, frames});
    std::array<std::int64_t, 2> output_sums{};
    const auto clipped_samples = write_new_wave(destination, [&](std::FILE* output) {
        write_wave_header(output, centered_wave);
        std::uint64_t clipped = 0;
        for (std::size_t remaining = wave.data_size; remaining > 0;) {
            const auto size = std::min(remaining, block_frames * input_frame_size);
            read_exact(input, block.data(), size);
            const auto count = size / input_frame_size;
            if (pcm24_in_32) pack_pcm24_in_place(block.data(), count * wave.channels);
            const auto output_size = count * frame_size;
            for (std::size_t frame = 0; frame < output_size; frame += frame_size) {
                for (std::size_t channel = 0; channel < wave.channels; ++channel) {
                    auto* sample = block.data() + frame + sample_bytes * channel;
                    // Subtract the exact rational mean and round half ties away from zero.
                    // RIFF bounds keep this numerator within a signed 64-bit integer.
                    const auto centered = std::int64_t{read_sample(sample)} * frames - source_sums[channel];
                    const auto magnitude = (std::abs(centered) + frames / 2) / frames;
                    const auto rounded = static_cast<std::int32_t>(centered < 0 ? -magnitude : magnitude);
                    const auto limited = std::clamp(rounded, -scale, scale - 1);
                    clipped += limited != rounded;
                    output_sums[channel] += limited;
                    write_le(sample, sample_bytes, static_cast<std::uint32_t>(limited));
                }
            }
            write_exact(output, block.data(), output_size);
            remaining -= size;
        }
        write_data_padding(output, centered_wave.data_size);
        return clipped;
    });
    const auto write_offsets = [&](const auto& sums) {
        std::cout << '[';
        for (std::size_t channel = 0; channel < wave.channels; ++channel) {
            if (channel) std::cout << ',';
            std::cout << mean_linear(sums[channel], frames, scale);
        }
        std::cout << ']';
    };
    std::cout.imbue(std::locale::classic());
    std::cout << std::setprecision(std::numeric_limits<double>::max_digits10)
              << "{\"operation\":\"" << dc_removal_operation << "\",\"resultVersion\":" << result_version
              << ",\"sampleRateHz\":" << wave.rate << ",\"channels\":" << wave.channels << ",\"frames\":" << frames
              << ",\"clippedSamples\":" << clipped_samples << ",\"sourceDcOffsetLinear\":";
    write_offsets(source_sums);
    std::cout << ",\"outputDcOffsetLinear\":";
    write_offsets(output_sums);
    if (pcm24) std::cout << ",\"sampleBits\":24";
    if (pcm24_in_32) std::cout << ",\"sourceContainerBits\":32";
    std::cout << "}\n";
}

void trim_wave(std::ifstream& input, Wave wave, const std::filesystem::path& destination, double threshold) {
    constexpr std::size_t block_frames = 4096;
    const auto sample_bytes = wave.sample_bytes;
    const bool pcm24 = sample_bytes >= 3;
    const auto read_sample = pcm24 ? (sample_bytes == 4 ? read_pcm24_in_32 : read_pcm24) : read_pcm16;
    const std::size_t frame_size = sample_bytes * wave.channels;
    const auto source_frames = static_cast<std::uint32_t>(wave.data_size / frame_size);
    const auto pcm_threshold = threshold * (pcm24 ? 8388608.0 : 32768.0);
    std::uint32_t first = source_frames;
    std::uint32_t end = source_frames;
    std::uint32_t frame = 0;
    std::array<Byte, block_frames * 8> block{};
    for (std::size_t remaining = wave.data_size; remaining > 0;) {
        const auto size = std::min(remaining, block_frames * frame_size);
        read_exact(input, block.data(), size);
        for (std::size_t offset = 0; offset < size; offset += frame_size, ++frame) {
            std::int32_t frame_peak = 0;
            for (std::size_t channel = 0; channel < wave.channels; ++channel) {
                frame_peak = std::max(frame_peak, std::abs(read_sample(block.data() + offset + sample_bytes * channel)));
            }
            if (frame_peak > pcm_threshold) {
                first = std::min(first, frame);
                end = frame + 1;
            }
        }
        remaining -= size;
    }
    const FrameRange range{first, end - first};
    seek_frame_range(input, wave, range);
    wave.data_size = range.count * frame_size;
    write_wave(input, destination, wave, std::nullopt);
    std::cout.imbue(std::locale::classic());
    std::cout << std::setprecision(std::numeric_limits<double>::max_digits10)
              << "{\"operation\":\"" << trim_operation << "\",\"resultVersion\":" << result_version
              << ",\"sampleRateHz\":" << wave.rate << ",\"channels\":" << wave.channels << ",\"frames\":" << range.count
              << ",\"startFrame\":" << range.start << ",\"sourceFrames\":" << source_frames
              << ",\"thresholdLinear\":" << threshold;
    if (pcm24) std::cout << ",\"sampleBits\":24";
    if (sample_bytes == 4) std::cout << ",\"sourceContainerBits\":32";
    std::cout << "}\n";
}

}  // namespace

#ifdef _WIN32
int wmain(int argc, wchar_t** argv) {
    using Char = wchar_t;
    constexpr auto json_errors_option = L"--json-errors";
    constexpr auto describe_option = L"--describe";
    constexpr auto describe_inspection_option = L"--describe-inspection";
    constexpr auto inspect_option = L"--inspect";
    constexpr auto extract_option = L"--extract";
    constexpr auto describe_extraction_option = L"--describe-extraction";
    constexpr auto normalize_option = L"--normalize";
    constexpr auto describe_normalization_option = L"--describe-normalization";
    constexpr auto fade_option = L"--fade";
    constexpr auto describe_fade_option = L"--describe-fade";
    constexpr auto downmix_option = L"--downmix";
    constexpr auto describe_downmix_option = L"--describe-downmix";
    constexpr auto select_channel_option = L"--select-channel";
    constexpr auto describe_channel_selection_option = L"--describe-channel-selection";
    constexpr auto join_stereo_option = L"--join-stereo";
    constexpr auto describe_stereo_join_option = L"--describe-stereo-join";
    constexpr auto concatenate_option = L"--concatenate";
    constexpr auto describe_concatenation_option = L"--describe-concatenation";
    constexpr auto reverse_option = L"--reverse";
    constexpr auto describe_reverse_option = L"--describe-reverse";
    constexpr auto pad_option = L"--pad-silence";
    constexpr auto describe_padding_option = L"--describe-padding";
    constexpr auto invert_polarity_option = L"--invert-polarity";
    constexpr auto describe_polarity_option = L"--describe-polarity";
    constexpr auto all_channels = L"all";
    constexpr auto left_channel = L"left";
    constexpr auto right_channel = L"right";
    constexpr auto dc_removal_option = L"--remove-dc-offset";
    constexpr auto describe_dc_removal_option = L"--describe-dc-removal";
    constexpr auto trim_option = L"--trim";
    constexpr auto describe_trim_option = L"--describe-trim";
    constexpr auto window_option = L"--frames-per-window";
    constexpr auto dc_offset_option = L"--include-dc-offset";
    constexpr auto crest_factor_option = L"--include-crest-factor";
    constexpr auto pcm16_limits_option = L"--include-pcm16-limits";
    constexpr auto stereo_similarity_option = L"--include-stereo-similarity";
    constexpr auto mid_side_rms_option = L"--include-mid-side-rms";
    constexpr auto mid_side_peak_option = L"--include-mid-side-peak";
    constexpr auto mid_side_peak_frames_option = L"--include-mid-side-peak-frames";
    constexpr auto mid_side_window_peaks_option = L"--include-mid-side-window-peaks";
    constexpr auto mid_side_window_rms_option = L"--include-mid-side-window-rms";
    constexpr auto stereo_window_similarity_option = L"--include-stereo-window-similarity";
    constexpr auto window_dc_offset_option = L"--include-window-dc-offset";
    constexpr auto window_rms_option = L"--include-window-rms";
    constexpr auto window_crest_factor_option = L"--include-window-crest-factor";
    constexpr auto window_pcm16_limits_option = L"--include-window-pcm16-limits";
    constexpr auto window_peak_frames_option = L"--include-window-peak-frames";
#else
int main(int argc, char** argv) {
    using Char = char;
    constexpr auto json_errors_option = "--json-errors";
    constexpr auto describe_option = "--describe";
    constexpr auto describe_inspection_option = "--describe-inspection";
    constexpr auto inspect_option = "--inspect";
    constexpr auto extract_option = "--extract";
    constexpr auto describe_extraction_option = "--describe-extraction";
    constexpr auto normalize_option = "--normalize";
    constexpr auto describe_normalization_option = "--describe-normalization";
    constexpr auto fade_option = "--fade";
    constexpr auto describe_fade_option = "--describe-fade";
    constexpr auto downmix_option = "--downmix";
    constexpr auto describe_downmix_option = "--describe-downmix";
    constexpr auto select_channel_option = "--select-channel";
    constexpr auto describe_channel_selection_option = "--describe-channel-selection";
    constexpr auto join_stereo_option = "--join-stereo";
    constexpr auto describe_stereo_join_option = "--describe-stereo-join";
    constexpr auto concatenate_option = "--concatenate";
    constexpr auto describe_concatenation_option = "--describe-concatenation";
    constexpr auto reverse_option = "--reverse";
    constexpr auto describe_reverse_option = "--describe-reverse";
    constexpr auto pad_option = "--pad-silence";
    constexpr auto describe_padding_option = "--describe-padding";
    constexpr auto invert_polarity_option = "--invert-polarity";
    constexpr auto describe_polarity_option = "--describe-polarity";
    constexpr auto all_channels = "all";
    constexpr auto left_channel = "left";
    constexpr auto right_channel = "right";
    constexpr auto dc_removal_option = "--remove-dc-offset";
    constexpr auto describe_dc_removal_option = "--describe-dc-removal";
    constexpr auto trim_option = "--trim";
    constexpr auto describe_trim_option = "--describe-trim";
    constexpr auto window_option = "--frames-per-window";
    constexpr auto dc_offset_option = "--include-dc-offset";
    constexpr auto crest_factor_option = "--include-crest-factor";
    constexpr auto pcm16_limits_option = "--include-pcm16-limits";
    constexpr auto stereo_similarity_option = "--include-stereo-similarity";
    constexpr auto mid_side_rms_option = "--include-mid-side-rms";
    constexpr auto mid_side_peak_option = "--include-mid-side-peak";
    constexpr auto mid_side_peak_frames_option = "--include-mid-side-peak-frames";
    constexpr auto mid_side_window_peaks_option = "--include-mid-side-window-peaks";
    constexpr auto mid_side_window_rms_option = "--include-mid-side-window-rms";
    constexpr auto stereo_window_similarity_option = "--include-stereo-window-similarity";
    constexpr auto window_dc_offset_option = "--include-window-dc-offset";
    constexpr auto window_rms_option = "--include-window-rms";
    constexpr auto window_crest_factor_option = "--include-window-crest-factor";
    constexpr auto window_pcm16_limits_option = "--include-window-pcm16-limits";
    constexpr auto window_peak_frames_option = "--include-window-peak-frames";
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
    if (argc == 2 && std::basic_string_view<Char>(argv[1]) == describe_inspection_option) {
        describe_inspection();
        return 0;
    }
    if (argc == 2 && std::basic_string_view<Char>(argv[1]) == describe_extraction_option) {
        describe_extraction();
        return 0;
    }
    if (argc == 2 && std::basic_string_view<Char>(argv[1]) == describe_normalization_option) {
        describe_normalization();
        return 0;
    }
    if (argc == 2 && std::basic_string_view<Char>(argv[1]) == describe_fade_option) {
        describe_fade();
        return 0;
    }
    if (argc == 2 && std::basic_string_view<Char>(argv[1]) == describe_downmix_option) {
        describe_downmix();
        return 0;
    }
    if (argc == 2 && std::basic_string_view<Char>(argv[1]) == describe_channel_selection_option) {
        describe_channel_selection();
        return 0;
    }
    if (argc == 2 && std::basic_string_view<Char>(argv[1]) == describe_stereo_join_option) {
        describe_stereo_join();
        return 0;
    }
    if (argc == 2 && std::basic_string_view<Char>(argv[1]) == describe_concatenation_option) {
        describe_concatenation();
        return 0;
    }
    if (argc == 2 && std::basic_string_view<Char>(argv[1]) == describe_reverse_option) {
        describe_reverse();
        return 0;
    }
    if (argc == 2 && std::basic_string_view<Char>(argv[1]) == describe_padding_option) {
        describe_padding();
        return 0;
    }
    if (argc == 2 && std::basic_string_view<Char>(argv[1]) == describe_polarity_option) {
        describe_polarity_inversion();
        return 0;
    }
    if (argc == 2 && std::basic_string_view<Char>(argv[1]) == describe_dc_removal_option) {
        describe_dc_removal();
        return 0;
    }
    if (argc == 2 && std::basic_string_view<Char>(argv[1]) == describe_trim_option) {
        describe_trim();
        return 0;
    }
    const bool inspect = argc > 1 && std::basic_string_view<Char>(argv[1]) == inspect_option;
    const bool extract = argc > 1 && std::basic_string_view<Char>(argv[1]) == extract_option;
    const bool normalize = argc > 1 && std::basic_string_view<Char>(argv[1]) == normalize_option;
    const bool fade = argc > 1 && std::basic_string_view<Char>(argv[1]) == fade_option;
    const bool downmix = argc > 1 && std::basic_string_view<Char>(argv[1]) == downmix_option;
    const bool select_channel = argc > 1 && std::basic_string_view<Char>(argv[1]) == select_channel_option;
    const bool join = argc > 1 && std::basic_string_view<Char>(argv[1]) == join_stereo_option;
    const bool concatenate = argc > 1 && std::basic_string_view<Char>(argv[1]) == concatenate_option;
    const bool reverse = argc > 1 && std::basic_string_view<Char>(argv[1]) == reverse_option;
    const bool invert = argc > 1 && std::basic_string_view<Char>(argv[1]) == invert_polarity_option;
    const bool pad = argc > 1 && std::basic_string_view<Char>(argv[1]) == pad_option;
    const bool dc_removal = argc > 1 && std::basic_string_view<Char>(argv[1]) == dc_removal_option;
    const bool trim = argc > 1 && std::basic_string_view<Char>(argv[1]) == trim_option;
    InspectionFlags inspection_flags;
    auto end = argc;
    while (inspect && end >= 4) {
        const std::basic_string_view<Char> option(argv[end - 1]);
        if (option == dc_offset_option && !inspection_flags.dc_offset) {
            inspection_flags.dc_offset = true;
        } else if (option == crest_factor_option && !inspection_flags.crest_factor) {
            inspection_flags.crest_factor = true;
        } else if (option == pcm16_limits_option && !inspection_flags.pcm16_limits) {
            inspection_flags.pcm16_limits = true;
        } else if (option == stereo_similarity_option && !inspection_flags.stereo_similarity) {
            inspection_flags.stereo_similarity = true;
        } else if (option == mid_side_rms_option && !inspection_flags.mid_side_rms) {
            inspection_flags.mid_side_rms = true;
        } else if (option == mid_side_peak_option && !inspection_flags.mid_side_peak) {
            inspection_flags.mid_side_peak = true;
        } else if (option == mid_side_peak_frames_option && !inspection_flags.mid_side_peak_frames) {
            inspection_flags.mid_side_peak_frames = true;
        } else if (option == mid_side_window_peaks_option && !inspection_flags.mid_side_window_peaks) {
            inspection_flags.mid_side_window_peaks = true;
        } else if (option == mid_side_window_rms_option && !inspection_flags.mid_side_window_rms) {
            inspection_flags.mid_side_window_rms = true;
        } else if (option == stereo_window_similarity_option && !inspection_flags.stereo_window_similarity) {
            inspection_flags.stereo_window_similarity = true;
        } else if (option == window_dc_offset_option && !inspection_flags.window_dc_offset) {
            inspection_flags.window_dc_offset = true;
        } else if (option == window_rms_option && !inspection_flags.window_rms) {
            inspection_flags.window_rms = true;
        } else if (option == window_crest_factor_option && !inspection_flags.window_crest_factor) {
            inspection_flags.window_crest_factor = true;
        } else if (option == window_pcm16_limits_option && !inspection_flags.window_pcm16_limits) {
            inspection_flags.window_pcm16_limits = true;
        } else if (option == window_peak_frames_option && !inspection_flags.window_peak_frames) {
            inspection_flags.window_peak_frames = true;
        } else {
            break;
        }
        --end;
    }
    const bool windowed = inspect && end >= 5 && std::basic_string_view<Char>(argv[end - 2]) == window_option;
    const auto positional = end - (windowed ? 2 : 0);
    if ((inspect && positional != 3 && positional != 5) || ((extract || fade || pad) && argc != 6) ||
        ((normalize || trim || select_channel || join || concatenate || invert) && argc != 5) ||
        (!inspect && !extract && !normalize && !fade && !trim && !select_channel && !join && !concatenate &&
         !pad && !invert && argc != 4)) {
        report_error(json_errors, {"usage", "Usage: portable_dsp_wav_gain [--json-errors] INPUT.wav OUTPUT.wav LINEAR_GAIN\n"
                                             "       portable_dsp_wav_gain [--json-errors] --inspect INPUT.wav [START_FRAME FRAME_COUNT]\n"
                                             "            [--frames-per-window COUNT] [--include-dc-offset] [--include-pcm16-limits]\n"
                                             "            [--include-stereo-similarity] [--include-mid-side-rms] [--include-mid-side-peak]\n"
                                             "            [--include-mid-side-peak-frames] [--include-mid-side-window-peaks]\n"
                                             "            [--include-mid-side-window-rms] [--include-stereo-window-similarity]\n"
                                             "            [--include-window-dc-offset] [--include-window-rms]\n"
                                             "            [--include-crest-factor] [--include-window-crest-factor]\n"
                                             "            [--include-window-pcm16-limits] [--include-window-peak-frames]\n"
                                             "       portable_dsp_wav_gain [--json-errors] --extract INPUT.wav OUTPUT.wav START_FRAME FRAME_COUNT\n"
                                             "       portable_dsp_wav_gain [--json-errors] --normalize INPUT.wav OUTPUT.wav TARGET_PEAK\n"
                                             "       portable_dsp_wav_gain [--json-errors] --fade INPUT.wav OUTPUT.wav IN_FRAMES OUT_FRAMES\n"
                                             "       portable_dsp_wav_gain [--json-errors] --downmix INPUT.wav OUTPUT.wav\n"
                                             "       portable_dsp_wav_gain [--json-errors] --select-channel INPUT.wav OUTPUT.wav left|right\n"
                                             "       portable_dsp_wav_gain [--json-errors] --join-stereo LEFT.wav RIGHT.wav OUTPUT.wav\n"
                                             "       portable_dsp_wav_gain [--json-errors] --concatenate FIRST.wav SECOND.wav OUTPUT.wav\n"
                                             "       portable_dsp_wav_gain [--json-errors] --reverse INPUT.wav OUTPUT.wav\n"
                                             "       portable_dsp_wav_gain [--json-errors] --pad-silence INPUT.wav OUTPUT.wav PREFIX_FRAMES SUFFIX_FRAMES\n"
                                             "       portable_dsp_wav_gain [--json-errors] --invert-polarity INPUT.wav OUTPUT.wav all|left|right\n"
                                             "       portable_dsp_wav_gain [--json-errors] --remove-dc-offset INPUT.wav OUTPUT.wav\n"
                                             "       portable_dsp_wav_gain [--json-errors] --trim INPUT.wav OUTPUT.wav THRESHOLD\n"
                                             "       portable_dsp_wav_gain --describe | --describe-inspection | --describe-extraction | --describe-normalization | --describe-fade | --describe-downmix | --describe-channel-selection | --describe-stereo-join | --describe-concatenation | --describe-reverse | --describe-padding | --describe-polarity | --describe-dc-removal | --describe-trim"});
        return 2;
    }
    try {
        if (pad) {
            const auto prefix = parse_frame(std::basic_string_view<Char>(argv[4]), "invalid_padding_frames");
            const auto suffix = parse_frame(std::basic_string_view<Char>(argv[5]), "invalid_padding_frames");
            auto input = open_wave(argv[2]);
            pad_silence(input, inspect_wave(input), argv[3], prefix, suffix);
            return 0;
        }
        if (reverse) {
            auto input = open_wave(argv[2]);
            reverse_wave(input, inspect_wave(input), argv[3]);
            return 0;
        }
        if (concatenate) {
            auto first = open_wave(argv[2]);
            auto second = open_wave(argv[3]);
            concatenate_waves(first, second, argv[4]);
            return 0;
        }
        if (join) {
            auto left = open_wave(argv[2]);
            auto right = open_wave(argv[3]);
            join_stereo(left, right, argv[4]);
            return 0;
        }
        if (trim) {
            const auto threshold = parse_unit_amplitude(
                argv[4], "invalid_threshold", "Expected a finite linear threshold from 0 to 1.");
            auto input = open_wave(argv[2]);
            trim_wave(input, inspect_wave(input), argv[3], threshold);
            return 0;
        }
        if (dc_removal) {
            auto input = open_wave(argv[2]);
            remove_dc_offset(input, inspect_wave(input), argv[3]);
            return 0;
        }
        if (downmix || select_channel || invert) {
            std::optional<StereoChannel> channel;
            if (select_channel || invert) {
                const std::basic_string_view<Char> name(argv[4]);
                if (name == left_channel) {
                    channel = StereoChannel::left;
                } else if (name == right_channel) {
                    channel = StereoChannel::right;
                } else if (!invert || name != all_channels) {
                    throw WaveError{"invalid_channel", invert ? "Expected all, left or right."
                                                              : "Expected the stereo channel name left or right."};
                }
            }
            auto input = open_wave(argv[2]);
            const auto wave = inspect_wave(input);
            if (invert) {
                invert_polarity(input, wave, argv[3], channel);
            } else {
                write_stereo_as_mono(input, wave, argv[3], channel);
            }
            return 0;
        }
        if (fade) {
            const auto fade_in = parse_frame(std::basic_string_view<Char>(argv[4]), "invalid_fade_frames");
            const auto fade_out = parse_frame(std::basic_string_view<Char>(argv[5]), "invalid_fade_frames");
            auto input = open_wave(argv[2]);
            fade_wave(input, inspect_wave(input), argv[3], fade_in, fade_out);
            return 0;
        }
        if (normalize) {
            const auto target = parse_unit_amplitude(
                argv[4], "invalid_target_peak", "Expected a finite linear target peak from 0 to 1.");
            auto input = open_wave(argv[2]);
            normalize_wave(input, inspect_wave(input), argv[3], target);
            return 0;
        }
        if (extract) {
            const FrameRange range{parse_frame(std::basic_string_view<Char>(argv[4])),
                                   parse_frame(std::basic_string_view<Char>(argv[5]))};
            auto input = open_wave(argv[2]);
            extract_wave(input, inspect_wave(input), argv[3], range);
            return 0;
        }
        if (inspect) {
            std::optional<FrameRange> requested;
            if (positional == 5) {
                requested = FrameRange{parse_frame(std::basic_string_view<Char>(argv[3])),
                                       parse_frame(std::basic_string_view<Char>(argv[4]))};
            }
            std::optional<std::uint32_t> frames_per_window;
            if (windowed) {
                frames_per_window = parse_frame(std::basic_string_view<Char>(argv[end - 1]), "invalid_window_size");
            }
            auto input = open_wave(argv[2]);
            const auto wave = inspect_wave(input);
            if (wave.sample_bytes >= 3) {
                if (inspection_flags.pcm16_limits || inspection_flags.window_pcm16_limits) {
                    throw WaveError{"unsupported_wave", "PCM16 limit counts require 16-bit PCM."};
                }
                print_levels<true>(input, wave, requested, frames_per_window, inspection_flags);
            } else {
                print_levels<false>(input, wave, requested, frames_per_window, inspection_flags);
            }
            return 0;
        }
        std::basic_istringstream<Char> parameter(argv[3]);
        parameter.imbue(std::locale::classic());
        float gain;
        if (!(parameter >> gain) || !(parameter >> std::ws).eof() || !std::isfinite(gain) || gain < minimum_gain) {
            throw WaveError{"invalid_gain", "Gain must be a finite nonnegative linear multiplier."};
        }
        auto input = open_wave(argv[1]);
        const auto wave = inspect_wave(input);
        const auto written = write_wave(input, std::filesystem::path(argv[2]), wave, gain);
        std::cout.imbue(std::locale::classic());
        std::cout << "{\"operation\":\"" << operation << "\",\"resultVersion\":" << result_version << ",\"linearGain\":"
                  << std::setprecision(std::numeric_limits<float>::max_digits10) << gain
                  << ",\"sampleRateHz\":" << wave.rate << ",\"channels\":" << wave.channels
                  << ",\"frames\":" << wave.data_size / (wave.sample_bytes * wave.channels)
                  << ",\"clippedSamples\":" << written.clipped_samples;
        if (wave.sample_bytes >= 3) std::cout << ",\"sampleBits\":24";
        if (wave.sample_bytes == 4) std::cout << ",\"sourceContainerBits\":32";
        std::cout << "}\n";
    } catch (const WaveError& error) {
        report_error(json_errors, error);
        return 1;
    } catch (const std::exception& error) {
        report_error(json_errors, {"internal_error", error.what()});
        return 1;
    }
}
