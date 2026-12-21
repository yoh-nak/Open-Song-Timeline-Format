#pragma once
#include <algorithm>
#include <cstdint>
#include <limits>
#include <map>
#include <string>

namespace singing_example {
struct PCM {
    std::int64_t start;
    std::string s16le;
    std::size_t frames() const noexcept { return s16le.size()/2; }

    // Absolute frame clock. Caller supplies count writable floats.
    std::size_t read(std::int64_t at, float* out, std::size_t count) const noexcept {
        std::size_t copied = 0;
        for (std::size_t i=0; i<count; ++i) {
            // Unsigned subtraction also handles negative pickup frames.
            const auto index = std::uint64_t(at) - std::uint64_t(start);
            if (at >= start && index < frames()) {
                const auto offset = std::size_t(index)*2;
                const int bits = static_cast<unsigned char>(s16le[offset]) +
                                 256*static_cast<unsigned char>(s16le[offset+1]);
                out[i] = float(bits >= 32768 ? bits-65536 : bits)/32768.f;
                ++copied;
            } else out[i] = 0;
            if (at == std::numeric_limits<std::int64_t>::max()) {
                std::fill(out+i+1,out+count,0.f);
                break;
            }
            ++at;
        }
        return copied;
    }
};
struct Audio { PCM mix; std::map<std::string,PCM> stems; };
} // namespace singing_example
