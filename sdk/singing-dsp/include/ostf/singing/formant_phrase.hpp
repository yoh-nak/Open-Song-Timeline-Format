// SPDX-License-Identifier: MIT
#pragma once
#include "formant_lyric.hpp"

namespace ostf::singing {

struct FormantUnit {
    std::string id;
    FormantLyric lyric;
};

struct FormantNote {
    std::int32_t id;
    unsigned key,velocity;
    std::uint64_t target,off; // absolute host frames
    std::string unitId{}; // omit on every note for ordered one-to-one assignment
    std::optional<unsigned> onsetFrames{}; // 48 kHz source, zero on continuations
    std::uint32_t seed=0;
};

struct PhraseDiagnostic {
    enum class Issue { none, invalidPart, invalidUnit, invalidNote, binding,
                       lyric, pickup, articulation, plan };
    Issue issue=Issue::none;
    std::int32_t noteId=-1;
    std::string unitId{};
    LyricIssue lyricIssue=LyricIssue::none;
    std::string phone{};
    bool ok() const noexcept { return issue==Issue::none; }
};

// One monophonic host lane. Prepare and destroy off the audio thread.
// The candidate owns every borrowed PCM source. Never edit a playing lane
// concurrently: build a separate instance for a block-boundary handoff.
class FormantPhrase {
    friend class FormantEnsemble;
    struct State {
        std::shared_ptr<const FormantInstrument> bank;
        std::vector<PreparedLyric> sounds;
        VocalPhrase lane;
    };
    std::unique_ptr<State> state;
public:
    PhraseDiagnostic prepare(std::shared_ptr<const FormantInstrument> bank,
            unsigned hz,unsigned channel,const std::vector<FormantNote>& notes,
            const std::vector<FormantUnit>& units,
            const std::vector<VocalBendPoint>& bends={}) {
        using Error=PhraseDiagnostic::Issue;
        VocalPlayer planner;
        if (!bank || !planner.reset(hz) || channel<1 || channel>16 ||
            notes.empty() || notes.size()>1024 || units.empty() || units.size()>notes.size() ||
            bends.size()>2048) return {Error::invalidPart};
        for (std::size_t i=0;i<bends.size();++i)
            if (!(std::abs(bends[i].semitones)<=24) || (i && bends[i-1].frame>bends[i].frame))
                return {Error::invalidPart};
        const bool positional=notes.front().unitId.empty();
        if (positional && units.size()!=notes.size()) return {Error::binding};
        for (std::size_t i=0;i<units.size();++i) {
            if (units[i].id.empty()) return {Error::invalidUnit};
            for (std::size_t j=0;j<i;++j)
                if (units[i].id==units[j].id) return {Error::invalidUnit,-1,units[i].id};
        }

        auto candidate=std::make_unique<State>();
        candidate->bank=std::move(bank);
        auto& sounds=candidate->sounds;
        sounds.reserve(notes.size());
        std::vector<VocalSyllable> gates;
        std::vector<std::size_t> mapping;
        std::vector<bool> used(units.size());
        for (std::size_t i=0;i<notes.size();++i) {
            const auto& n=notes[i];
            if (positional!=n.unitId.empty()) return {Error::binding,n.id,n.unitId};
            std::size_t u=i;
            if (!positional) {
                u=0;
                while (u<units.size() && units[u].id!=n.unitId) ++u;
                if (u==units.size()) return {Error::binding,n.id,n.unitId};
            }
            const auto& unit=units[u];
            const bool tied=i && mapping.back()==u;
            if (n.id<0 || n.target>=n.off || (i && n.target<notes[i-1].off) ||
                n.off-notes.front().target>60ULL*hz)
                return {Error::invalidNote,n.id,unit.id};
            for (std::size_t j=0;j<i;++j)
                if (notes[j].id==n.id) return {Error::invalidNote,n.id,unit.id};
            if (used[u] && (!tied || n.target!=notes[i-1].off || n.onsetFrames.value_or(0)))
                return {Error::binding,n.id,unit.id};
            used[u]=true;
            mapping.push_back(u);
            // The original lyric belongs to the unit. A continuation borrows
            // only the resolved nucleus, never a repeated consonant pickup.
            FormantLyric input=tied ? FormantLyric{"",{},unit.lyric.language,"ipa",
                                                   {sounds.back().nucleus}} : unit.lyric;
            const auto length=unsigned(((n.off-n.target)*48000+hz/2)/hz);
            sounds.push_back(prepareLyric(*candidate->bank,std::move(input),channel,n.key,
                                         n.velocity,n.onsetFrames,n.seed,length));
            auto& sound=sounds.back();
            if (sound.issue!=LyricIssue::none)
                return {Error::lyric,n.id,unit.id,sound.issue,
                        sound.issue==LyricIssue::unsupportedOnset?sound.onset:sound.nucleus};
            sound.on.noteId=n.id;
            std::uint64_t attack=0;
            if (!planner.planBentAttack(attack,sound.on,sound.vowelFrame,n.target,0,
                                        bends.data(),bends.size()) ||
                (i && attack<=notes[i-1].target))
                return {Error::pickup,n.id,unit.id};
            gates.push_back({sound.on,sound.vowelFrame,n.target,n.off});
        }
        for (std::size_t u=0;u<units.size();++u)
            if (!used[u]) return {Error::binding,-1,units[u].id};

        std::vector<NasalRun> runs;
        for (std::size_t i=0;i<notes.size();) {
            auto end=i+1;
            while (end<notes.size() && mapping[end]==mapping[i]) ++end;
            const auto nasal=sounds[i].nasalReading();
            if (!nasal.empty()) {
                const auto* next=end<notes.size()?sounds[end].cv.get():nullptr;
                if (end>i+1) {
                    for (auto j=i+1;j<end;++j)
                        if (notes[j].velocity!=notes[i].velocity)
                            return {Error::articulation,notes[j].id,units[mapping[i]].id};
                    runs.push_back({i,end-i,nasal,next,true});
                } else if (next && !next->linkNasal(*candidate->bank,nasal,gates[i],gates[end],
                                                     hz,bends.data(),bends.size()))
                    return {Error::articulation,notes[i].id,units[mapping[i]].id};
            }
            i=end;
        }
        VocalPart part{gates.data(),gates.size(),bends.data(),bends.size()};
        const bool ready=runs.empty()
            ? candidate->lane.prepare(hz,part.notes,part.count,part.bends,part.changes)
            : prepareNasalTies(candidate->lane,hz,*candidate->bank,part,runs.data(),runs.size());
        if (!ready) return {Error::plan};
        state.swap(candidate);
        return {};
    }

    // Strict one-to-one shortcut. Every supported precomposed kana is
    // exactly three UTF-8 bytes. Never drop or skip punctuation or spaces.
    PhraseDiagnostic prepareKana(std::shared_ptr<const FormantInstrument> bank,
            unsigned hz,unsigned channel,const std::vector<FormantNote>& notes,
            std::string_view kana,const std::vector<VocalBendPoint>& bends={}) {
        using Error=PhraseDiagnostic::Issue;
        if (notes.empty() || notes.size()>1024) return {Error::invalidPart};
        std::vector<FormantUnit> units;
        units.reserve(notes.size());
        for (std::size_t i=0;i<notes.size();++i) {
            const auto& note=notes[i];
            if (!note.unitId.empty()) return {Error::binding,note.id,note.unitId};
            if (kana.empty()) return {Error::binding,note.id};
            const auto text=kana.substr(0,3);
            std::string onset,nucleus;
            if (!lyric_detail::kana(text,onset,nucleus))
                return {Error::lyric,note.id,std::to_string(note.id),LyricIssue::unsupportedReading};
            units.push_back({std::to_string(note.id),{std::string(text),{},"ja"}});
            kana.remove_prefix(3);
        }
        if (!kana.empty()) return {Error::binding};
        return prepare(std::move(bank),hz,channel,notes,units,bends);
    }

    std::uint64_t frame() const noexcept { return state ? state->lane.frame() : 0; }
    bool seek(std::uint64_t frame) noexcept { return state && state->lane.seek(frame); }
    bool render(float* dst,unsigned frames) noexcept {
        return state && state->lane.render(dst,frames);
    }
};
} // namespace ostf::singing
