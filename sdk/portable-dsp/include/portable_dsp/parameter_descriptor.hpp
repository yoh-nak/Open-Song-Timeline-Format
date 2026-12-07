// SPDX-License-Identifier: MIT
#pragma once

#include <string_view>

namespace portable_dsp {

enum class ParameterUnit { hertz, dbfs, frames };

// Describes the numeric boundaries of one processor's preparation parameter.
// The processor still validates the complete stream configuration.
template <typename Value>
struct ParameterDescriptor {
    std::string_view id;
    ParameterUnit unit;
    Value minimum;
    Value maximum;
    bool minimum_inclusive;
    bool maximum_inclusive;

    constexpr bool contains(Value value) const noexcept {
        return (minimum_inclusive ? value >= minimum : value > minimum) &&
               (maximum_inclusive ? value <= maximum : value < maximum);
    }
};

}  // namespace portable_dsp
