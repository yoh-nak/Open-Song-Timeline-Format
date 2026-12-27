// SPDX-License-Identifier: MIT
#pragma once
// Source compatibility for existing hosts. The DSP lives in the SDK.
#include "formant_syllable.hpp"
#include "../../../../sdk/singing-dsp/include/ostf/singing/formant_lyric.hpp"

namespace ostf_example {
using ostf::singing::FormantLyric;
using ostf::singing::LyricIssue;
using ostf::singing::PreparedLyric;
using ostf::singing::resolveLyric;
using ostf::singing::prepareLyric;
namespace lyric_detail = ostf::singing::lyric_detail;
}
