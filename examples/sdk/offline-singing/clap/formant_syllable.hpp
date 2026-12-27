// SPDX-License-Identifier: MIT
#pragma once
// Source compatibility for existing hosts. The DSP lives in the SDK.
#include "formant_instrument.hpp"
#include "vocal_phrase.hpp"
#include "../../../../sdk/singing-dsp/include/ostf/singing/formant_syllable.hpp"

namespace ostf_example {
using ostf::singing::FormantSyllable;
using ostf::singing::NasalRun;
using ostf::singing::prepareNasalTies;
}
