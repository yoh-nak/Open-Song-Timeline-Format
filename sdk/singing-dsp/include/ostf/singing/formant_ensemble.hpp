// SPDX-License-Identifier: MIT
#pragma once
#include "formant_phrase.hpp"
#include "bank_note.hpp"
#include <map>
#include <tuple>
#include <set>
#include <variant>

namespace ostf::singing {

// One host-selected singer per mono stem. Note IDs and MIDI channels
// are local to the stem. All target/off and bend frames share one clock.
struct FormantStem {
    std::string id;
    std::shared_ptr<const FormantInstrument> bank;
    unsigned channel;
    std::vector<FormantNote> notes;
    std::variant<std::vector<FormantUnit>,std::string> lyrics;
    std::vector<VocalBendPoint> bends{};
};

// The worker binds these fields to its trusted prepare_bank_note result.
// Samples are pre-tuned. Never substitute another pitch, singer or language.
struct BankEntry {
    std::string singer,version,language;
    std::vector<std::string> ipa;
    std::shared_ptr<const BankNote> sample;
};
struct BankGate {
    std::int32_t id;
    unsigned key,velocity;
    std::uint64_t target,off;
    FormantUnit unit;
    // Opt in only: adjacent repeated lyrics remain distinct attacks by default.
    bool continuation=false;
};
struct BankStem {
    std::string id,singer,version;
    unsigned channel;
    std::vector<BankGate> notes;
    std::vector<BankEntry> entries;
    std::vector<VocalBendPoint> bends{};
};
using SingingStem=std::variant<FormantStem,BankStem>;

struct StemGainPoint {
    std::uint64_t frame; // absolute host frame, not a packet offset
    float gain;          // linear amplitude multiplier
};

struct EnsembleDiagnostic {
    enum class Issue { none, invalidCount, invalidId, duplicateId, phrase, span, invalidRate, invalidRecording, missingSample, ambiguousSample, invalidGainCurve };
    Issue issue=Issue::none;
    std::string stemId{};
    PhraseDiagnostic detail{};
    bool ok() const noexcept { return issue==Issue::none; }
};

class FormantEnsemble {
    friend class FormantTransport;
    friend class RecordedEnsemble;
    struct Resources {
        std::string id;
        std::shared_ptr<const FormantInstrument> bank;
        std::vector<PreparedLyric> sounds;
        std::vector<std::uint8_t> packet{};
        std::vector<std::shared_ptr<const BankNote>> held{};
        std::string singer{},version{};
        std::vector<StemGainPoint> curve{};
    };
    struct State {
        std::vector<Resources> owned;
        VocalEnsemble transport;
        std::uint64_t start=0;
        unsigned hz=0;
    };
    std::unique_ptr<State> state;
    static EnsembleDiagnostic append(State& candidate,std::vector<VocalPhrase>& lanes,
                                     std::uint64_t& last,unsigned hz,const FormantStem& stem) {
        FormantPhrase voice;
        const auto* text=std::get_if<std::string>(&stem.lyrics);
        const auto status=text
            ? voice.prepareKana(stem.bank,hz,stem.channel,stem.notes,*text,stem.bends)
            : voice.prepare(stem.bank,hz,stem.channel,stem.notes,
                            std::get<std::vector<FormantUnit>>(stem.lyrics),stem.bends);
        if (!status.ok()) return {EnsembleDiagnostic::Issue::phrase,stem.id,status};
        last=std::max(last,stem.notes.back().off);
        auto& prepared=*voice.state;
        candidate.owned.push_back({stem.id,std::move(prepared.bank),std::move(prepared.sounds)});
        lanes.push_back(std::move(prepared.lane));
        return {};
    }

    static EnsembleDiagnostic append(State& candidate,std::vector<VocalPhrase>& lanes,
                                     std::uint64_t& last,unsigned hz,const BankStem& stem) {
        using Error=EnsembleDiagnostic::Issue;
        using Detail=PhraseDiagnostic::Issue;
        if (stem.singer.empty() || stem.version.empty() || !stem.channel || stem.channel>16 ||
            stem.notes.empty() || stem.notes.size()>1024 || stem.entries.size()>4096 ||
            stem.bends.size()>2048) return {Error::invalidRecording,stem.id};
        using Key=std::tuple<int,std::string,std::vector<std::string>>;
        std::map<Key,const BankEntry*> index;
        for (const auto& entry:stem.entries) {
            if (entry.singer!=stem.singer || entry.version!=stem.version) continue;
            if (!entry.sample || entry.language.empty() || entry.ipa.empty() ||
                entry.ipa.size()>2 || entry.ipa.front().empty() || entry.ipa.back().empty())
                return {Error::invalidRecording,stem.id};
            const auto inserted=index.emplace(Key{entry.sample->key(),entry.language,entry.ipa},&entry);
            if (!inserted.second) inserted.first->second=nullptr;
        }
        auto& owned=candidate.owned.emplace_back();
        owned.id=stem.id;
        owned.singer=stem.singer;
        owned.version=stem.version;
        std::vector<VocalSyllable> gates;
        std::set<std::int32_t> ids;
        std::vector<VocalBendPoint> shifts;
        std::vector<VocalPhrase::Item> levels;
        const BankGate* previous=nullptr;
        int offset=0;
        VocalPlayer clock;
        if (!clock.reset(hz)) return {Error::invalidRate,stem.id};
        for (const auto& n:stem.notes) {
            const auto& unit=n.unit;
            if (unit.id.empty() || n.id<0 || n.key>127 || !n.velocity || n.velocity>127 ||
                n.off<=n.target || (!gates.empty() && n.target<gates.back().off))
                return {Error::phrase,stem.id,{Detail::invalidNote,n.id,unit.id}};
            if (!ids.insert(n.id).second)
                return {Error::phrase,stem.id,{Detail::invalidNote,n.id,unit.id}};
            if (n.continuation) {
                if (!previous || n.target!=previous->off || unit.id!=previous->unit.id)
                    return {Error::phrase,stem.id,{Detail::binding,n.id,unit.id}};
                const auto& a=unit.lyric;
                const auto& b=previous->unit.lyric;
                if (a.text!=b.text || a.pronunciation!=b.pronunciation ||
                    a.language!=b.language || a.alphabet!=b.alphabet || a.symbols!=b.symbols)
                    return {Error::phrase,stem.id,{Detail::binding,n.id,unit.id}};
                // Sustain the first packet, including its loop phase. The note
                // delta is absolute relative to that packet, never cumulative.
                auto& held=gates.back();
                const int delta=int(n.key)-held.on.key;
                if (std::abs(delta)>24)
                    return {Error::phrase,stem.id,{Detail::articulation,n.id,unit.id}};
                if (n.velocity!=previous->velocity)
                    levels.push_back({n.target,{0,stem.channel,VocalAction::noteLevel,
                                      held.on.key,n.velocity/127.f,{},0,held.on.noteId}});
                if (delta!=offset) shifts.push_back({n.target,float(delta)});
                offset=delta;
                held.off=n.off;
                previous=&n;
                continue;
            }
            const auto phones=resolveLyric(unit.lyric);
            if (phones.issue!=LyricIssue::none)
                return {Error::phrase,stem.id,{Detail::lyric,n.id,unit.id,phones.issue}};
            const auto& lang=unit.lyric.language;
            if (lang.empty() && phones.source==PreparedLyric::Source::explicitPhones)
                return {Error::phrase,stem.id,{Detail::lyric,n.id,unit.id,LyricIssue::unsupportedLanguage}};
            std::vector<std::string> ipa;
            if (!phones.onset.empty()) ipa.push_back(phones.onset);
            ipa.push_back(phones.nucleus);
            const auto it=index.find({int(n.key),lang.empty()?"ja":lang,ipa});
            if (it==index.end() || !it->second)
                return {it==index.end()?Error::missingSample:Error::ambiguousSample,stem.id,
                        {Detail::binding,n.id,unit.id}};
            auto sample=it->second->sample;
            auto gate=sample->note(n.id,stem.channel,n.velocity,n.target,n.off);
            std::uint64_t attack=0;
            if (!clock.planBentAttack(attack,gate.on,gate.sourceVowel,gate.target,0,
                                      stem.bends.data(),stem.bends.size()) ||
                (previous && attack<=previous->target))
                return {Error::phrase,stem.id,{Detail::pickup,n.id,unit.id}};
            // A new consonant can start before the held note ends. Its
            // pickup must follow only the host bend, even across a rest.
            // Keep the final pitch through the release tail.
            if (offset) shifts.push_back({attack,0});
            offset=0;
            previous=&n;
            owned.held.push_back(std::move(sample));
            gates.push_back(gate);
        }
        auto& lane=lanes.emplace_back();
        if (!lane.preparePlan(hz,gates.data(),gates.size(),
                stem.bends.data(),stem.bends.size(),shifts.data(),shifts.size(),levels))
            return {Error::phrase,stem.id,{Detail::plan}};
        last=std::max(last,gates.back().off);
        return {};
    }

    static const std::string& idOf(const FormantStem& stem) { return stem.id; }
    static const std::string& idOf(const SingingStem& stem) {
        return std::visit([](const auto& value)->const std::string& {return value.id;},stem);
    }
    static EnsembleDiagnostic appendSource(State& state,std::vector<VocalPhrase>& lanes,
            std::uint64_t& last,unsigned hz,const FormantStem& stem) {
        return append(state,lanes,last,hz,stem);
    }
    static EnsembleDiagnostic appendSource(State& state,std::vector<VocalPhrase>& lanes,
            std::uint64_t& last,unsigned hz,const SingingStem& stem) {
        return std::visit([&](const auto& value){return append(state,lanes,last,hz,value);},stem);
    }
    template<class Stem>
    EnsembleDiagnostic build(unsigned hz,const std::vector<Stem>& stems) {
        using Error=EnsembleDiagnostic::Issue;
        if (stems.empty() || stems.size()>16) return {Error::invalidCount};
        for (std::size_t i=0;i<stems.size();++i) {
            if (idOf(stems[i]).empty()) return {Error::invalidId};
            for (std::size_t j=0;j<i;++j)
                if (idOf(stems[i])==idOf(stems[j])) return {Error::duplicateId,idOf(stems[i])};
        }
        auto candidate=std::make_unique<State>();
        std::vector<VocalPhrase> lanes;
        lanes.reserve(stems.size());
        candidate->owned.reserve(stems.size());
        std::uint64_t last=0;
        for (const auto& stem:stems) {
            const auto status=appendSource(*candidate,lanes,last,hz,stem);
            if (!status.ok()) return status;
        }
        if (!candidate->transport.adopt(hz,lanes,last)) return {Error::span};
        candidate->start=candidate->transport.frame();
        candidate->hz=hz;
        state.swap(candidate);
        return {};
    }

public:
    // Worker only. Never mutate or release an instance concurrently with
    // render. Publish a separately prepared instance at a host block boundary.
    EnsembleDiagnostic prepare(unsigned hz,const std::vector<FormantStem>& stems) {
        return build(hz,stems);
    }
    EnsembleDiagnostic prepareVoices(unsigned hz,const std::vector<SingingStem>& stems) {
        return build(hz,stems);
    }

    unsigned sampleRate() const noexcept { return state ? state->hz : 0; }
    std::size_t stems() const noexcept { return state ? state->owned.size() : 0; }
    // Borrowed until successful preparation or destruction.
    std::string_view stemId(std::size_t i) const noexcept {
        if (i>=stems()) return {};
        return state->owned[i].id;
    }
    std::string_view singerId(std::size_t i) const noexcept {
        if (i>=stems()) return {};
        const auto& resource=state->owned[i];
        return resource.bank ? resource.bank->bank().singer : resource.singer;
    }
    std::string_view singerVersion(std::size_t i) const noexcept {
        if (i>=stems()) return {};
        const auto& resource=state->owned[i];
        return resource.bank ? resource.bank->bank().singerVersion : resource.version;
    }
    const FormantBank* bank(std::size_t i) const noexcept {
        return i<stems() && state->owned[i].bank ? &state->owned[i].bank->bank() : nullptr;
    }
    std::uint64_t startFrame() const noexcept { return state ? state->start : 0; }
    std::uint64_t frame() const noexcept { return state ? state->transport.frame() : 0; }

    // Worker. Preserve all cursors on failure.
    bool seek(std::uint64_t target) { return state && state->transport.seek(target); }

    // Worker only, after preparation and before handing ownership to audio.
    // A failed edit keeps both the previous curve and the transport position.
    EnsembleDiagnostic setGainCurve(std::string_view id,const std::vector<StemGainPoint>& points) {
        using Error=EnsembleDiagnostic::Issue;
        if (state) for (auto& stem:state->owned) {
            if (stem.id!=id) continue;
            if (points.size()>2048) return {Error::invalidGainCurve,stem.id};
            for (std::size_t i=0;i<points.size();++i) {
                const auto& p=points[i];
                if (!(p.gain>=0 && p.gain<=1) || (i && points[i-1].frame>=p.frame))
                    return {Error::invalidGainCurve,stem.id};
            }
            stem.curve=points;
            return {};
        }
        return {Error::invalidId,std::string(id)};
    }

private:
    // No running phase: a range, seek or loop starts on the same sample.
    // Subtract integer frame positions before converting to floating point.
    void applyGain(std::uint64_t first,float* dst,std::size_t stride,unsigned frames) const noexcept {
        for (std::size_t i=0;i<stems();++i) {
            const auto& curve=state->owned[i].curve;
            if (curve.empty()) continue;
            auto right=std::upper_bound(curve.begin(),curve.end(),first,
                [](std::uint64_t f,const StemGainPoint& p){return f<p.frame;});
            auto* plane=dst+i*stride;
            for (unsigned j=0;j<frames;++j) {
                const auto f=first+j;
                if (right!=curve.end() && f==right->frame) ++right;
                if (right==curve.begin()) plane[j]*=curve.front().gain;
                else if (right==curve.end()) plane[j]*=curve.back().gain;
                else {
                    const auto& left=*(right-1);
                    const double t=double(f-left.frame)/double(right->frame-left.frame);
                    plane[j]*=float(left.gain+(double(right->gain)-left.gain)*t);
                }
            }
        }
    }

public:
    // Callback. One mono plane per input stem, stride and capacity in floats.
    bool render(float* dst,std::size_t capacity,std::size_t stride,unsigned frames) noexcept {
        const auto first=frame();
        if (!state || !state->transport.render(dst,capacity,stride,frames)) return false;
        applyGain(first,dst,stride,frames);
        return true;
    }

    // Worker only. Absolute half-open range, independent of the live cursor.
    // Share immutable samples and replay only temporary transport state.
    bool renderRange(std::uint64_t first,float* dst,std::size_t capacity,
                     std::size_t stride,unsigned frames) const {
        if (!state || !dst || !frames || stride<frames || capacity<frames ||
            stems()-1>(capacity-frames)/stride || first>UINT64_MAX-frames) return false;
        auto copy=state->transport;
        for (auto& lane:copy.parts) if (!lane.seek(first)) return false;
        if (!copy.render(dst,capacity,stride,frames)) return false;
        applyGain(first,dst,stride,frames);
        return true;
    }
};
} // namespace ostf::singing
