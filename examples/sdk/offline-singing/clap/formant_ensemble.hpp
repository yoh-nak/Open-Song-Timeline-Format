// SPDX-License-Identifier: MIT
#pragma once
// Source compatibility for existing hosts. The DSP lives in the SDK.
#include "formant_phrase.hpp"
#include "bank_note.hpp"
#include "../../../../sdk/singing-dsp/include/ostf/singing/formant_ensemble.hpp"

namespace ostf_example {
using ostf::singing::FormantStem;
using ostf::singing::BankEntry;
using ostf::singing::BankGate;
using ostf::singing::BankStem;
using ostf::singing::SingingStem;
using ostf::singing::StemGainPoint;
using ostf::singing::EnsembleDiagnostic;
using ostf::singing::FormantEnsemble;
}
