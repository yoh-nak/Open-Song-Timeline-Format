// SPDX-License-Identifier: MIT
#pragma once
// Source compatibility for existing hosts. The DSP lives in the SDK.
#include "vocal_handoff.hpp"
#include "../../../../sdk/singing-dsp/include/ostf/singing/vocal_schedule.hpp"

namespace ostf_example {
using ostf::singing::VocalCue;
using ostf::singing::VocalSchedule;
using ostf::singing::VocalTransport;
}
