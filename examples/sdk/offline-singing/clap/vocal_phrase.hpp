// SPDX-License-Identifier: MIT
#pragma once
// Source compatibility for existing hosts. The DSP lives in the SDK.
#include "vocal_player.hpp"
#include "../../../../sdk/singing-dsp/include/ostf/singing/vocal_phrase.hpp"

namespace ostf_example {
using ostf::singing::VocalSyllable;
using ostf::singing::VocalPhrase;
using ostf::singing::VocalPart;
using ostf::singing::VocalEnsemble;
}
