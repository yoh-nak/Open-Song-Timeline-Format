// SPDX-License-Identifier: MIT
#pragma once

#include <clap/clap.h>

#include <array>
#include <cmath>
#include <cstddef>
#include <cstdint>
#include <limits>
#include <type_traits>

namespace portable_dsp_example {

// Private state of the reference fixtures. The wire format uses little-endian binary64.
struct ScoreTuningRecord {
    uint32_t frame;
    uint16_t id;
    uint8_t kind;
    uint8_t pitch;
    double value;
};
static_assert(sizeof(ScoreTuningRecord) == 16 && offsetof(ScoreTuningRecord, value) == 8 &&
              std::numeric_limits<double>::is_iec559);

struct ScoreTuningState {
    static constexpr uint32_t limit = 128;
    static constexpr std::array<char, 8> magic{'O', 'S', 'T', 'F', 'T', 'U', 'N', '1'};
    std::array<ScoreTuningRecord, limit> records{};
    uint32_t count{};

    template <typename Stream, typename Buffer, typename Transfer>
    static bool transfer(const Stream* stream, Buffer* data, std::size_t size, Transfer operation) noexcept {
        auto* bytes = reinterpret_cast<std::conditional_t<std::is_const_v<Buffer>, const char, char>*>(data);
        while (size > 0) {
            const auto done = operation(stream, bytes, size);
            if (done <= 0 || static_cast<uint64_t>(done) > size) return false;
            bytes += done;
            size -= static_cast<std::size_t>(done);
        }
        return true;
    }

    bool save(const clap_ostream_t* stream) const noexcept {
        return stream && stream->write &&
               transfer(stream, magic.data(), magic.size(), stream->write) &&
               transfer(stream, &count, sizeof(count), stream->write) &&
               transfer(stream, records.data(), count * sizeof(records[0]), stream->write);
    }

    bool load(const clap_istream_t* stream) noexcept {
        std::array<char, magic.size()> tag{};
        char trailing{};
        return stream && stream->read &&
               transfer(stream, tag.data(), tag.size(), stream->read) && tag == magic &&
               transfer(stream, &count, sizeof(count), stream->read) && count <= limit &&
               transfer(stream, records.data(), count * sizeof(records[0]), stream->read) &&
               stream->read(stream, &trailing, 1) == 0 && valid();
    }

    bool valid() const noexcept {
        if (count > limit) return false;
        enum class Gate { unused, held, released };
        std::array<Gate, 8> gates{};
        std::array<uint8_t, 8> pitches{};
        std::array<uint32_t, 8> starts{};
        uint32_t previous = 0;
        for (uint32_t i = 0; i < count; ++i) {
            const auto& record = records[i];
            if (record.frame < previous || record.frame >= 48000 * 120 || record.id < 1 ||
                record.id > gates.size() || record.pitch > 127 || !std::isfinite(record.value)) return false;
            const auto voice = record.id - 1;
            previous = record.frame;
            switch (record.kind) {
            case 0:
                if (gates[voice] != Gate::unused || !(record.value > 0 && record.value <= 1)) return false;
                gates[voice] = Gate::held;
                pitches[voice] = record.pitch;
                starts[voice] = record.frame;
                break;
            case 1:
                if (gates[voice] != Gate::held || pitches[voice] != record.pitch || record.value != 0 ||
                    record.frame == starts[voice]) return false;
                gates[voice] = Gate::released;
                break;
            case 2:
                if (gates[voice] != Gate::held || pitches[voice] != record.pitch ||
                    !(record.value >= 0 && record.value <= 1) ||
                    440 * std::exp2((record.pitch - 69) / 12.0 + 20 * (record.value - .5)) >= 24000) return false;
                break;
            default:
                return false;
            }
        }
        for (auto gate : gates) if (gate == Gate::held) return false;
        return true;
    }
};

}  // namespace portable_dsp_example
