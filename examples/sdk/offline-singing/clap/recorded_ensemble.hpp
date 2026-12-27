// SPDX-License-Identifier: MIT
#pragma once
#include "formant_ensemble.hpp"
#include "recorded_host.hpp"

namespace ostf::singing {
using ostf_example::RecordedInput;
namespace recorded_detail = ostf_example::recorded_detail;

// One explicit source per stem: never play a recording and its replacement
// on the same lane. The host authenticates worker output and selects the
// score, voice IDs and recording maps. Receipts are not signatures.
class RecordedEnsemble {
public:
    using Stem=std::variant<RecordedInput,FormantStem>;
    static EnsembleDiagnostic prepare(FormantEnsemble& result,unsigned hz,
            const ostf::ByteSequence::Bytes& score,const std::vector<Stem>& stems) {
        using Error=EnsembleDiagnostic::Issue;
        using Binding=recorded_detail::Binding;
        if (hz!=44100 && hz!=48000 && hz!=96000) return {Error::invalidRate};
        if (stems.empty() || stems.size()>16) return {Error::invalidCount};
        auto candidate=std::make_unique<FormantEnsemble::State>();
        auto& owned=candidate->owned;
        owned.reserve(stems.size());
        std::vector<VocalPhrase> lanes;
        lanes.reserve(stems.size());
        std::uint64_t last=0;
        std::string source;
        for (const auto& stem:stems) {
            const auto* in=std::get_if<RecordedInput>(&stem);
            const auto& id=in?in->voice:std::get<FormantStem>(stem).id;
            if (id.empty()) return {Error::invalidId};
            for (const auto& prior:owned)
                if (prior.id==id) return {Error::duplicateId,id};
            if (!in) {
                const auto status=FormantEnsemble::append(*candidate,lanes,last,hz,
                                                          std::get<FormantStem>(stem));
                if (!status.ok()) return status;
                continue;
            }
            if (!(in->gain>=0 && in->gain<=1)) return {Error::invalidRecording,id};
            owned.push_back({id,nullptr,{},{}});
            auto& lane=lanes.emplace_back();
            try {
                if (source.empty()) source=Binding::identity(score,1048576);
                lane.recorded=Binding::verify(*in,source,owned.back().packet);
            } catch (const std::invalid_argument&) {
                return {Error::invalidRecording,id};
            }
            lane.rate=hz;
            lane.packetGain=in->gain;
            lane.position=lane.packetFirst=Binding::frame(lane.recorded.origin,hz);
            lane.packetEnd=Binding::frame(lane.recorded.origin+lane.recorded.frames,hz);
            if (lane.packetFirst>=lane.packetEnd) return {Error::invalidRecording,id};
            last=std::max(last,lane.packetEnd);
        }
        if (!candidate->transport.adopt(hz,lanes,last)) return {Error::span};
        candidate->start=candidate->transport.frame();
        candidate->hz=hz;
        result.state.swap(candidate);
        return {};
    }
};
} // namespace ostf::singing

namespace ostf_example { using ostf::singing::RecordedEnsemble; }
