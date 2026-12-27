// SPDX-License-Identifier: MIT
#pragma once
#include "vocal_player.hpp"
#include <complex>
#include <stdexcept>

namespace ostf::singing {

// Worker only. Source and result are zero-origin 48 kHz mono OSTFPCM1.
// The caller authenticates the recording, supplies a measured tuning and
// retains the original. The target MIDI key travels separately from PCM.
namespace detail {
inline std::vector<unsigned char> transposeVowelImpl(
        const std::vector<unsigned char>& packet,double sourceMidi,unsigned vowel,int target,bool variable) {
    const auto src=VocalSample::prepareTuned(packet.data(),packet.size(),sourceMidi,false);
    if (!src.pcm || src.origin || src.frames>192000 || vowel>=src.frames ||
        src.frames-vowel<4800 || target<36 || target>96 || !(sourceMidi>=36 && sourceMidi<=96)
        || std::abs(target-sourceMidi)>12)
        throw std::invalid_argument("recorded vowel tuning or interval");
    constexpr double tau=6.283185307179586;
    constexpr unsigned hop=480,bins=128;
    const unsigned length=src.frames-vowel;
    const double hz=440.*std::exp2((target-69.)/12.);
    using Complex=std::complex<double>;
    using Spectrum=std::array<double,bins>;
    const auto analysis=detail::analyzeVowel(src,sourceMidi,vowel,variable);
    const auto& phase=analysis.phase;
    std::vector<Spectrum> envelope;
    for (const auto& frame:analysis.frames) {
        const auto& amplitude=frame.amplitude;
        const double period=frame.period,power=frame.power;
        // Sample the vocal tract envelope at the new harmonic frequencies.
        // Near-sinusoidal material has no measurable formant envelope.
        const double shape=frame.shape;
        auto& out=envelope.emplace_back();
        double total=0;
        for (unsigned h=1;h<bins && h*hz<24000;++h) {
            const double k=std::max(1.,h*hz*period/48000.);
            if (k>=bins-1) break;
            const unsigned i=unsigned(k);
            const double fixed=amplitude[i]+(amplitude[i+1]-amplitude[i])*(k-i);
            out[h]=amplitude[h]+shape*(fixed-amplitude[h]);
            total+=out[h]*out[h];
        }
        const double gain=std::min(2.,std::sqrt(power/std::max(1.e-12,total)));
        for (auto& v:out) v*=gain;
    }
    if (sourceMidi==target) return packet;
    std::vector<double> output(length);
    double peak=0;
    for (unsigned n=0;n<length;++n) {
        const auto& a=envelope[n/hop];
        const auto& b=envelope[n/hop+1];
        const double t=double(n%hop)/hop;
        const Complex step=std::polar(1.,tau*hz*n/48000.);
        Complex osc=step;
        double value=0;
        for (unsigned h=1;h<bins && h*hz<24000;++h) {
            value+=(a[h]+t*(b[h]-a[h]))*(osc*phase[h]).real();
            osc*=step;
        }
        peak=std::max(peak,std::abs(value));
        output[n]=value;
    }
    if (peak<1.e-5) throw std::invalid_argument("no usable target harmonics");
    const double gain=1./std::max(1.,peak);
    auto result=packet;
    for (unsigned n=0;n<length;++n) {
        const double t=std::min(1.,n/240.);
        const double dry=src.at(vowel+n);
        const double value=dry+t*t*(3-2*t)*(gain*output[n]-dry);
        const auto word=uint16_t(std::clamp(std::lround(value*32768),-32768L,32767L));
        result[24+2*(vowel+n)]=uint8_t(word);
        result[25+2*(vowel+n)]=uint8_t(word>>8);
    }
    return result;
}
} // namespace detail

inline std::vector<unsigned char> transposeRecordedVowel(
        const std::vector<unsigned char>& packet,double sourceMidi,unsigned vowel,int target) {
    return detail::transposeVowelImpl(packet,sourceMidi,vowel,target,false);
}

// For a host-confirmed monophonic recording with a moving fundamental.
// Preserve the periodicity threshold and dry prefix. No automatic fallback.
inline std::vector<unsigned char> transposeVariableVowel(
        const std::vector<unsigned char>& packet,double sourceMidi,unsigned vowel,int target) {
    return detail::transposeVowelImpl(packet,sourceMidi,vowel,target,true);
}
} // namespace ostf::singing
