// SPDX-License-Identifier: MIT
#pragma once
// Source compatibility for existing hosts. The DSP lives in the SDK.
#include "../../../../sdk/singing-dsp/include/ostf/singing/vocal_player.hpp"

namespace ostf_example {
using ostf::singing::VocalSample;
using ostf::singing::VocalPitchCurve;
using ostf::singing::VocalAction;
using ostf::singing::VocalEvent;
using ostf::singing::vocalMidi;
using ostf::singing::VocalBendPoint;
using ostf::singing::VocalPlayer;
}
