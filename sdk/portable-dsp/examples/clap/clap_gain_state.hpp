// SPDX-License-Identifier: MIT
#pragma once

#include <clap/clap.h>

#include <array>
#include <atomic>
#include <cstring>
#include <limits>

namespace portable_dsp_clap {

static_assert(sizeof(float) == sizeof(uint32_t) && std::numeric_limits<float>::is_iec559,
              "CLAP gain state requires IEEE binary32");

inline uint32_t gain_bits(float gain) noexcept {
    uint32_t bits;
    std::memcpy(&bits, &gain, sizeof(bits));
    return bits;
}

inline float gain_value(uint32_t bits) noexcept {
    float gain;
    std::memcpy(&gain, &bits, sizeof(gain));
    return gain;
}

class ParameterWord {
public:
    explicit ParameterWord(uint32_t value) noexcept : bits_(value) {}

    uint64_t snapshot() const noexcept { return bits_.load(std::memory_order_relaxed); }

    void apply_automation(uint64_t before, uint32_t value) noexcept {
        constexpr auto generation_mask = uint64_t{0xffffffff} << 32;
        const auto after = (before & generation_mask) | value;
        bits_.compare_exchange_strong(before, after, std::memory_order_relaxed);
    }

    void recall(uint32_t value) noexcept {
        auto before = snapshot();
        // A concurrent audio block must not store an old automation value after recall.
        while (!bits_.compare_exchange_weak(before, (((before >> 32) + 1) << 32) | value,
                                             std::memory_order_relaxed)) {}
    }

private:
    static_assert(std::atomic<uint64_t>::is_always_lock_free, "Expected lock-free parameter storage");
    std::atomic<uint64_t> bits_;
};

class GainParameter {
public:
    explicit GainParameter(float value) noexcept : word_(gain_bits(value)) {}
    uint64_t snapshot() const noexcept { return word_.snapshot(); }
    static float value(uint64_t snapshot) noexcept { return gain_value(static_cast<uint32_t>(snapshot)); }
    void apply_automation(uint64_t before, float value) noexcept { word_.apply_automation(before, gain_bits(value)); }
    void recall(float value) noexcept { word_.recall(gain_bits(value)); }

private:
    ParameterWord word_;
};

using GainStateHeader = std::array<unsigned char, 8>;

inline bool write_state_word(const clap_ostream_t* stream, const GainStateHeader& header, uint32_t bits) noexcept {
    if (!stream || !stream->write) return false;
    std::array<unsigned char, 12> record{};
    std::memcpy(record.data(), header.data(), header.size());
    for (std::size_t i = 0; i < 4; ++i) record[header.size() + i] = static_cast<unsigned char>(bits >> (i * 8));
    for (std::size_t offset = 0; offset < record.size();) {
        const auto remaining = record.size() - offset;
        const auto written = stream->write(stream, record.data() + offset, remaining);
        if (written <= 0 || static_cast<uint64_t>(written) > remaining) return false;
        offset += static_cast<std::size_t>(written);
    }
    return true;
}

inline bool read_state_word(const clap_istream_t* stream, const GainStateHeader& header, uint32_t& value) noexcept {
    if (!stream || !stream->read) return false;
    std::array<unsigned char, 12> record{};
    for (std::size_t offset = 0; offset < record.size();) {
        const auto remaining = record.size() - offset;
        const auto read = stream->read(stream, record.data() + offset, remaining);
        if (read <= 0 || static_cast<uint64_t>(read) > remaining) return false;
        offset += static_cast<std::size_t>(read);
    }
    unsigned char trailing{};
    if (std::memcmp(record.data(), header.data(), header.size()) != 0 ||
        stream->read(stream, &trailing, 1) != 0) return false;
    uint32_t bits = 0;
    for (std::size_t i = 0; i < 4; ++i) bits |= static_cast<uint32_t>(record[header.size() + i]) << (i * 8);
    value = bits;
    return true;
}

inline bool write_gain_state(const clap_ostream_t* stream, const GainStateHeader& header, float value) noexcept {
    return write_state_word(stream, header, gain_bits(value));
}

inline bool read_gain_state(const clap_istream_t* stream, const GainStateHeader& header, float& value) noexcept {
    uint32_t bits = 0;
    if (!read_state_word(stream, header, bits)) return false;
    value = gain_value(bits);
    return true;
}

}  // namespace portable_dsp_clap
