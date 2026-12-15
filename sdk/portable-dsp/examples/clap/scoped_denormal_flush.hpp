// SPDX-License-Identifier: MIT
#pragma once

#if defined(__x86_64__) || defined(_M_X64)
#include <xmmintrin.h>

namespace portable_dsp_clap {

struct ScopedDenormalFlush {
    const unsigned original = _mm_getcsr();

    ScopedDenormalFlush() noexcept {
        constexpr unsigned flush_mask = 0x8040;  // Flush underflows and treat subnormal operands as zero.
        _mm_setcsr(original | flush_mask);
    }
    ~ScopedDenormalFlush() { _mm_setcsr(original); }
    ScopedDenormalFlush(const ScopedDenormalFlush&) = delete;
    ScopedDenormalFlush& operator=(const ScopedDenormalFlush&) = delete;
};

}  // namespace portable_dsp_clap
#endif
