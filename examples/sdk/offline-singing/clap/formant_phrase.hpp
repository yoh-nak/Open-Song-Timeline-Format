// SPDX-License-Identifier: MIT
#pragma once
// Source compatibility for existing hosts. The DSP lives in the SDK.
#include "formant_lyric.hpp"
#include "../../../../sdk/singing-dsp/include/ostf/singing/formant_phrase.hpp"

namespace ostf_example {
using ostf::singing::FormantUnit;
using ostf::singing::FormantNote;
using ostf::singing::PhraseDiagnostic;
using ostf::singing::FormantPhrase;
}
