// SPDX-License-Identifier: MIT
#pragma once
#include "live_tempo.hpp"
#include "../../../../sdk/singing-dsp/include/ostf/singing/bank_note.hpp"

namespace ostf_example {

// Main thread, fresh inactive instance after clap.state load. The host resolves
// trusted assets. Discard the candidate on failure, never mutate a playing bank.
class LiveRecall {
public:
    struct Packet {
        const uint8_t* data=nullptr;
        uint32_t bytes=0;
    };
    struct Entry { int32_t cents=0; uint32_t frames48=0; bool atVowel=false; };
    enum class Spectrum { sample,direct,cached,tracking };
    struct Delivery { Spectrum spectrum=Spectrum::sample; bool alignVowel=false; uint32_t gate48=0,half48=0,stable48=0,last48=0; };
    struct Expression {
        uint32_t rate=0,begin=0,end=0;
        bool linear=false;
        std::vector<ostf_live_point_t> points{};
        uint32_t accentBegin=0,accentEnd=0;
        double intensity=0;
        bool scaleCurve=false,scaleAccent=false;
        bool layered=false;
        uint32_t elapsed=0;
    };
    struct Stress { uint32_t kind=0,begin48=0,duration48=0; bool join=false; };
    struct Fricative { uint32_t begin48=0,end48=0; };
    struct Stop { const char* onset=nullptr; uint32_t begin48=0,end48=0,frames48=0; bool generated=false,unvoiced=false; };
    struct Level {
        uint32_t rate=0,source=0,elapsed=0;
        std::vector<ostf_live_gain_point_t> points{};
    };
    struct Slot {
        std::vector<ostf_live_unit_t> lyrics;
        std::vector<ostf_live_recording_t> recordings;
        const ostf_live_bank_t* alternateSynth=nullptr;
        Packet inhale,exhale;
        std::vector<Entry> entries{}; // empty or parallel to lyrics, host-owned
        std::vector<Delivery> delivery{}; // host-owned, parallel to recorded lyrics
        std::vector<Expression> expression{}; // host frames from attack
        std::vector<Stress> stress{}; // empty or parallel to lyrics
        std::vector<Fricative> fricatives{};
        std::vector<Stop> stops{};
        std::vector<std::string> nasals{},voiced{};
        std::vector<Level> levels{};
        // Shared ownership keeps the borrowed recording pointers valid on copy.
        std::vector<std::shared_ptr<const ostf::singing::BankNote::Pickup>> fitted{};
    };
    using Parts=std::array<std::array<Slot,2>,16>;
    enum class Issue { ok, extension, bank, requirement, source, preparation,
                       identity, breath, program, midi, lyric, limit, timing };
    struct Result {
        Issue issue;
        unsigned channel=0,program=0;
        uint32_t row=UINT32_MAX,detail=0;
    };

    // Worker only, on a copy of the original slot before attaching
    // attack-relative host automation. Fail without changing the slot.
    static Issue fitPickup(Slot& slot,uint32_t row,unsigned first48,unsigned budget48,
                           bool allowCompression=false) {
        const auto n=slot.lyrics.size();
        if (n>1024 || row>=n || slot.recordings.size()!=n ||
            (!slot.delivery.empty() && slot.delivery.size()!=n) ||
            (!slot.stress.empty() && slot.stress.size()!=n) ||
            (!slot.fitted.empty() && (slot.fitted.size()!=n || slot.fitted[row])))
            return Issue::source;
        if (!slot.entries.empty() || !slot.expression.empty() || !slot.levels.empty() ||
            !slot.stops.empty() || !slot.fricatives.empty()) return Issue::timing;
        const auto& r=slot.recordings[row];
        const auto pickup=slot.lyrics[row].pickup;
        if (r.end>192000 || r.bytes!=24+2*r.end || !r.packet ||
            pickup< -1 || (pickup>=0 && unsigned(pickup)!=r.pre)) return Issue::source;
        if (r.overlap==1 || r.overlap>std::min(r.pre,budget48)) return Issue::timing;
        using Note=ostf::singing::BankNote;
        std::shared_ptr<const Note::Pickup> fitted;
        try {
            fitted=std::make_shared<Note::Pickup>(Note::fitPickup(r.packet,r.bytes,r.pre,r.vowel,
                                                  first48,budget48,allowCompression));
        } catch (const std::invalid_argument&) { return Issue::timing; }
        const auto removed=r.pre-fitted->pre;
        auto delivery=slot.delivery.empty()?Delivery{}:slot.delivery[row];
        auto stress=slot.stress.empty()?Stress{}:slot.stress[row];
        // Rebase only positions in the unmodified suffix. Half-time and
        // stress duration are intervals and keep their original length.
        for (auto* marker:{&delivery.stable48,&delivery.last48,&delivery.gate48}) {
            if (!*marker) continue;
            if (*marker<=r.pre) return Issue::timing;
            *marker-=removed;
        }
        if (stress.kind || stress.begin48 || stress.duration48 || stress.join) {
            if (stress.begin48<r.pre) return Issue::timing;
            stress.begin48-=removed;
        }
        if (slot.fitted.empty()) slot.fitted.resize(n);
        slot.fitted[row]=fitted;
        auto& out=slot.recordings[row];
        out.pre=fitted->pre;
        out.vowel=fitted->vowel;
        out.end=fitted->end;
        out.packet=fitted->packet.data();
        out.bytes=uint32_t(fitted->packet.size());
        if (pickup>=0) slot.lyrics[row].pickup=int32_t(out.pre);
        if (!slot.delivery.empty()) slot.delivery[row]=delivery;
        if (!slot.stress.empty()) slot.stress[row]=stress;
        return Issue::ok;
    }

    struct PickupRule { unsigned first48,minimum48; bool allowCompression=false; };
    // Fit one recorded monophonic MIDI channel on a worker before binding
    // controls. A rule belongs to the score row, not to the current program.
    static Result fitPhrase(Parts& parts,unsigned channel,const std::vector<LiveTempo::Event>& score,
                            const LiveTempo& tempo,const std::vector<PickupRule>& rules) {
        using Note=ostf::singing::BankNote;
        if (score.size()>4096 || rules.size()>1024) return {Issue::limit};
        if (!channel || channel>16 || rules.empty() || !tempo.sampleRate()) return {Issue::source,channel};
        auto& slots=parts[channel-1];
        if (slots[0].lyrics.size()!=rules.size()) return {Issue::lyric,channel};
        struct Row { unsigned program; uint64_t tick; int64_t floor48,hostFloor; };
        std::vector<Row> rows;
        std::vector<Note::PickupGate> gates;
        unsigned program=0,key=0;
        std::vector<LiveTempo::Event> lane;
        bool hasAir=false;
        int64_t previous=-1,floor=-1,hostFloor=-1;
        for (size_t i=0;i<score.size();++i) {
            const auto& e=score[i];
            if (unsigned(e.status&15)+1!=channel) continue;
            const auto k=uint32_t(rows.size());
            const auto type=e.status>>4;
            int64_t at=0;
            if (e.advance48 || e.sustain48 || e.endTick || e.closure || e.displaced ||
                tempo.sourceFrame(e.tick,at)!=LiveTempo::Result::ok || at<previous)
                return {Issue::timing,channel,program,k};
            previous=at;
            int64_t host=0;
            if (tempo.frame(e.tick,host)!=LiveTempo::Result::ok) return {Issue::timing,channel,program,k};
            if (e.a>127 || e.b>127) return {Issue::midi,channel,program,k};
            lane.push_back(e);
            const bool air=type==11 && (e.a==20 || e.a==21);
            if (air) {
                hasAir=true;
                if (e.linked() || e.gate48 || e.onset48 || e.vowelTick ||
                    (!e.b && (e.breathEnd || e.packetFrames || e.finishBreath || e.capBreathAtPickup)))
                    return {Issue::breath,channel,program,k,uint32_t(LiveTempo::Result::invalidBreath)};
                if (!e.b) continue; // Explicit stop. Never synthesize an implicit breath.
                int64_t end48=0,endHost=0;
                if (e.breathEnd<=e.tick || tempo.sourceFrame(e.breathEnd,end48)!=LiveTempo::Result::ok ||
                    tempo.frame(e.breathEnd,endHost)!=LiveTempo::Result::ok)
                    return {Issue::breath,channel,program,k,uint32_t(LiveTempo::Result::invalidBreath)};
                const auto& packet=e.a==20 ? slots[program].inhale : slots[program].exhale;
                const auto sample=ostf::singing::VocalSample::prepare(packet.data,packet.bytes,0,false);
                if (!sample.pcm || sample.origin || sample.frames<2 || sample.frames>480000)
                    return {Issue::breath,channel,program,k,uint32_t(LiveTempo::Result::missingBreath)};
                if (e.packetFrames && e.packetFrames!=sample.frames)
                    return {Issue::breath,channel,program,k,uint32_t(LiveTempo::Result::lengthMismatch)};
                lane.back().packetFrames=sample.frames;
                // A fixed breath reserves its full interval. For opt-in
                // capping, validate the actual fitted pickup below.
                if (!e.capBreathAtPickup) {
                    floor=std::max(floor,end48);
                    hostFloor=std::max(hostFloor,endHost);
                }
                continue;
            }
            if (type==12 && !e.linked()) {
                if (e.a>1 || slots[e.a].lyrics.size()!=rules.size()) return {Issue::program,channel,e.a,k};
                program=e.a;
                floor=std::max(floor,at);
                hostFloor=std::max(hostFloor,host);
                continue;
            }
            if (type==9 && e.b && !e.linked()) {
                const auto& slot=slots[program];
                if (key || !e.a || k>=rules.size() || slot.recordings.size()!=rules.size() ||
                    slot.lyrics[k].key!=e.a || slot.recordings[k].key!=e.a)
                    return {Issue::lyric,channel,program,k};
                const auto& r=slot.recordings[k];
                if (rules[k].first48>r.pre || (!slot.fitted.empty() &&
                    (slot.fitted.size()!=rules.size() || slot.fitted[k]))) return {Issue::source,channel,program,k};
                if (floor>at || hostFloor>host)
                    return {Issue::breath,channel,program,k,uint32_t(LiveTempo::Result::breathConflict)};
                rows.push_back({program,e.tick,floor,hostFloor});
                gates.push_back({uint64_t(at),0,r.pre,r.vowel,rules[k].minimum48});
                key=e.a;
            } else if (type==8 || (type==9 && !e.b)) {
                if (!key || key!=e.a || (e.linked() && (i+1==score.size() ||
                    e.pickupChannel!=channel || !e.follows(score[i+1])))) return {Issue::lyric,channel,program,k};
                gates.back().off48=uint64_t(at);
                gates.back().linked=e.linked();
                if (!e.linked()) {
                    floor=std::max(floor,at);
                    hostFloor=std::max(hostFloor,host);
                }
                key=0;
            } else return {Issue::midi,channel,program,k};
        }
        if (key || rows.size()!=rules.size()) return {Issue::lyric,channel,program,uint32_t(rows.size())};
        const auto plan=Note::planPickups(gates);
        if (plan.failed!=SIZE_MAX)
            return {Issue::timing,channel,rows[plan.failed].program,uint32_t(plan.failed)};
        auto candidate=slots;
        for (uint32_t k=0;k<rows.size();++k) {
            const auto& row=rows[k];
            auto budget=plan.budgets[k];
            if (row.floor48>=0) {
                const auto gap=gates[k].anchor48-uint64_t(row.floor48);
                if (gap<budget) budget=unsigned(gap);
            }
            // Independent rounding of tick and pickup can put the attack
            // one host sample before the release or program switch.
            if (row.hostFloor>=0) {
                int64_t attack=0;
                while (tempo.attackFrame(row.tick,budget,attack)==LiveTempo::Result::ok &&
                       attack<row.hostFloor && budget) --budget;
            }
            if (budget==gates[k].pre) continue;
            const auto issue=fitPickup(candidate[row.program],k,rules[k].first48,budget,rules[k].allowCompression);
            if (issue!=Issue::ok) return {issue,channel,row.program,k,budget};
        }
        if (hasAir) {
            size_t cursor=0;
            for (auto& e:lane) if ((e.status>>4)==9 && e.b) {
                e.advance48=candidate[rows[cursor].program].recordings[cursor].pre;
                ++cursor;
            }
            if (!LiveTempo::bindReleases(lane)) return {Issue::lyric,channel};
            std::vector<uint32_t> lengths;
            const auto status=tempo.measure(lane,lengths);
            if (status!=LiveTempo::Result::ok)
                return {Issue::breath,channel,0,UINT32_MAX,uint32_t(status)};
        }
        slots.swap(candidate);
        return {Issue::ok};
    }

    using EnsembleRules=std::array<std::array<std::vector<PickupRule>,2>,16>;
    // Worker only. Each populated singer slot has one rule per lyric.
    // Keep note/program order in each lane. Controller ticks stay absolute
    // even when an earlier pickup crosses a controller in the input.
    static Result fitEnsemble(Parts& parts,std::vector<LiveTempo::Event>& score,
                              const LiveTempo& tempo,const EnsembleRules& rules) {
        if (score.size()>4096) return {Issue::limit};
        if (!tempo.sampleRate() || tempo.ordering!=LiveTempo::Order::perChannel)
            return {Issue::timing};
        std::array<std::vector<PickupRule>,16> selected;
        std::array<unsigned,16> program{};
        std::array<size_t,16> pending;
        pending.fill(score.size());
        size_t total=0;
        for (unsigned i=0;i<16;++i) {
            const auto count=parts[i][0].lyrics.size();
            if (count>1024-total) return {Issue::limit,i+1};
            total+=count;
            for (unsigned j=0;j<2;++j) {
                const auto& slot=parts[i][j];
                if (rules[i][j].size()!=slot.lyrics.size() ||
                    (!slot.lyrics.empty() && slot.lyrics.size()!=count))
                    return {Issue::source,i+1,j};
            }
        }
        if (!total) return {Issue::requirement};
        std::vector<LiveTempo::Event> paired;
        paired.reserve(score.size());
        struct Control { size_t before; LiveTempo::Event event; };
        std::vector<Control> controls;
        std::array<uint64_t,16> lastTick{};
        size_t expanded=score.size();
        for (size_t index=0;index<score.size();++index) {
            const auto& event=score[index];
            const unsigned i=event.status&15,type=event.status>>4;
            if (parts[i][0].lyrics.empty()) return {Issue::requirement,i+1};
            auto& active=program[i];
            const auto row=uint32_t(selected[i].size());
            if (event.tick<lastTick[i]) return {Issue::timing,i+1,active,row};
            lastTick[i]=event.tick;
            if (type==14 || (type==11 && (event.a==11 || event.a==23 || event.a==64))) {
                if (event.a>127 || event.b>127) return {Issue::midi,i+1,active,row};
                if (event.advance48 || event.sustain48 || event.endTick || event.vowelTick ||
                    event.onset48 || event.gate48 || event.breathEnd || event.packetFrames ||
                    event.finishBreath || event.capBreathAtPickup || event.closure ||
                    event.displaced || event.displacedProgram || event.linked())
                    return {Issue::timing,i+1,active,row};
                controls.push_back({paired.size(),event});
                continue;
            }
            if (pending[i]!=score.size()) {
                const auto& off=score[pending[i]];
                if (!off.follows(event)) return {Issue::lyric,i+1,active,row};
                paired.push_back(off);
                pending[i]=score.size();
            }
            if (event.linked()) {
                if (event.pickupChannel!=i+1) return {Issue::lyric,i+1,active,row};
                pending[i]=index;
                continue;
            }
            if (type==12) {
                if (event.a>1 || rules[i][event.a].empty()) return {Issue::program,i+1,event.a,row};
                active=event.a;
            } else if (type==9 && event.b) {
                if (row>=rules[i][active].size()) return {Issue::lyric,i+1,active,row};
                selected[i].push_back(rules[i][active][row]);
            } else if (type==11 && (event.a==20 || event.a==21)) {
                if (event.b && ++expanded>4096) return {Issue::limit,i+1,active,row};
            } else if (type!=8 && type!=9) return {Issue::midi,i+1,active,row};
            paired.push_back(event);
        }
        auto candidate=parts;
        for (unsigned i=0;i<16;++i) {
            if (pending[i]!=score.size() || selected[i].size()!=parts[i][0].lyrics.size())
                return {Issue::lyric,i+1,program[i],uint32_t(selected[i].size())};
            if (selected[i].empty()) continue;
            const auto result=fitPhrase(candidate,i+1,paired,tempo,selected[i]);
            if (result.issue!=Issue::ok) return result;
        }
        if (!controls.empty()) {
            // Keep linked release/attack pairs adjacent. Insert each control
            // at its original position before the stable host-frame sort.
            struct Group { int64_t frame; size_t offset,count; };
            std::vector<Group> groups;
            std::vector<LiveTempo::Event> merged;
            merged.reserve(score.size());
            std::array<uint32_t,16> cursor{};
            std::array<int64_t,16> last{};
            last.fill(INT64_MIN);
            program.fill(0);
            size_t c=0;
            for (size_t n=0;n<=paired.size();) {
                while (c<controls.size() && controls[c].before==n) {
                    const auto& e=controls[c++].event;
                    int64_t frame=0;
                    if (tempo.frame(e.tick,frame)!=LiveTempo::Result::ok)
                        return {Issue::timing,unsigned(e.status&15)+1};
                    groups.push_back({frame,merged.size(),1});
                    merged.push_back(e);
                }
                if (n==paired.size()) break;
                const size_t count=paired[n].linked()?2:1;
                const auto& e=paired[n+count-1];
                const unsigned ch=e.status&15,type=e.status>>4;
                if (type==12) program[ch]=e.a;
                const auto pre=(type==9 && e.b) ?
                    candidate[ch][program[ch]].recordings[cursor[ch]++].pre : 0u;
                int64_t frame=0;
                if (tempo.attackFrame(e.tick,pre,frame)!=LiveTempo::Result::ok || frame<last[ch])
                    return {Issue::timing,ch+1,program[ch]};
                last[ch]=frame;
                groups.push_back({frame,merged.size(),count});
                for (size_t j=0;j<count;++j) merged.push_back(paired[n++]);
            }
            if (merged.size()!=score.size()) return {Issue::timing};
            std::stable_sort(groups.begin(),groups.end(),[](const Group& a,const Group& b) {
                return a.frame<b.frame;
            });
            paired.clear();
            for (const auto& group:groups)
                for (size_t j=0;j<group.count;++j) paired.push_back(merged[group.offset+j]);
        }
        parts.swap(candidate);
        score.swap(paired);
        return {Issue::ok};
    }

    // Input note-ons mark vowel targets. Supply switches before the pickup.
    // Output is published only on success. LiveTempo checks mapped order,
    // gate lengths and clock overflow for the target sample rate.
    static Result restore(const clap_plugin_t* p,const ostf_live_bank_t* base,
                          const Parts& parts,const std::vector<LiveTempo::Event>& score,
                          std::vector<LiveTempo::Event>& prepared) {
        return restoreImpl(p,base,parts,score,prepared,nullptr);
    }
    // Inactive worker only. Derive unpinned spectral lengths after resolving all pickups.
    static Result restoreTimed(const clap_plugin_t* p,const ostf_live_bank_t* base,
                               const Parts& parts,const std::vector<LiveTempo::Event>& score,
                               const LiveTempo& tempo,std::vector<LiveTempo::Event>& prepared) {
        return restoreImpl(p,base,parts,score,prepared,&tempo);
    }
private:
    static Result restoreImpl(const clap_plugin_t* p,const ostf_live_bank_t* base,
                              const Parts& parts,const std::vector<LiveTempo::Event>& score,
                              std::vector<LiveTempo::Event>& prepared,const LiveTempo* tempo) {
        if (!p || !p->get_extension) return {Issue::extension};
        if (score.size()>4096) return {Issue::limit};
        const auto ext=[&](const char* id){return p->get_extension(p,id);};
        const auto* pins=static_cast<const ostf_live_voice_requirements_t*>(ext(OSTF_LIVE_VOICE_REQUIREMENTS_V1));
        const auto* match=static_cast<const ostf_live_voice_match_t*>(ext(OSTF_LIVE_VOICE_MATCH_V1));
        const auto* bank=static_cast<const ostf_live_formants_t*>(ext(OSTF_LIVE_FORMANTS_V1));
        const auto* line=static_cast<const ostf_live_lyrics_t*>(ext(OSTF_LIVE_LYRICS_V1));
        const auto* samples=static_cast<const ostf_live_recordings_t*>(ext(OSTF_LIVE_RECORDINGS_V1));
        const auto* alt=static_cast<const ostf_live_programs_t*>(ext(OSTF_LIVE_PROGRAMS_V1));
        const auto* air=static_cast<const ostf_live_program_breaths_t*>(ext(OSTF_LIVE_PROGRAM_BREATHS_V1));
        if (!pins || !match || !bank || !line || !samples || !alt || !air) return {Issue::extension};
        if (base && !bank->select(p,base)) return {Issue::bank};
        struct Timed { size_t index; unsigned ch,program,row,mode; };
        std::vector<Timed> timed;
        unsigned total=0;
        uint32_t rate=0;
        for (unsigned i=0;i<16;++i) for (unsigned j=0;j<2;++j) {
            const auto ch=i+1;
            const auto& slot=parts[i][j];
            ostf_live_identity_t id{};
            const auto kind=pins->read(p,ch,j,&id);
            const auto& rows=slot.lyrics;
            const auto& packets=slot.recordings;
            if (kind==UINT32_MAX || (kind==0)!=rows.empty())
                return {Issue::requirement,ch,j};
            if (!slot.voiced.empty() && (slot.voiced.size()!=rows.size() || kind!=OSTF_VOICE_SYNTH))
                return {Issue::source,ch,j};
            if (!slot.nasals.empty() && (slot.nasals.size()!=rows.size() || kind!=OSTF_VOICE_SYNTH))
                return {Issue::source,ch,j};
            if (!slot.stops.empty() && slot.stops.size()!=rows.size()) return {Issue::source,ch,j};
            if (!slot.fricatives.empty() && slot.fricatives.size()!=rows.size()) return {Issue::source,ch,j};
            if (!slot.stress.empty() && slot.stress.size()!=rows.size()) return {Issue::source,ch,j};
            if (!slot.levels.empty() && slot.levels.size()!=rows.size()) return {Issue::source,ch,j};
            if (!slot.expression.empty() && slot.expression.size()!=rows.size()) return {Issue::source,ch,j};
            if (!slot.entries.empty() && slot.entries.size()!=rows.size()) return {Issue::source,ch,j};
            if (!slot.delivery.empty() && (kind!=OSTF_VOICE_RECORDED || slot.delivery.size()!=rows.size()))
                return {Issue::source,ch,j};
            if (!kind) {
                if (!packets.empty() || slot.alternateSynth || slot.inhale.data || slot.exhale.data ||
                    slot.inhale.bytes || slot.exhale.bytes) return {Issue::source,ch,j};
                continue;
            }
            if (rows.size()>1024 || (!j && rows.size()>1024-total)) return {Issue::limit,ch,j};
            const auto n=uint32_t(rows.size());
            if (!j) total+=n;
            const bool recorded=kind==OSTF_VOICE_RECORDED;
            if ((j && n!=parts[i][0].lyrics.size()) || (!j && slot.alternateSynth) ||
                (recorded ? (packets.size()!=n || slot.alternateSynth)
                          : (!packets.empty() || !(j?slot.alternateSynth:base))))
                return {Issue::source,ch,j};
            uint32_t row=UINT32_MAX,issue;
            if (j) issue=alt->prepare(p,ch,rows.data(),n,slot.alternateSynth,
                                       recorded?&id:nullptr,recorded?packets.data():nullptr,&row);
            else if (recorded) issue=samples->prepare(p,ch,&id,rows.data(),packets.data(),n,&row);
            else issue=line->prepare(p,ch,rows.data(),n,&row);
            if (issue) return {Issue::preparation,ch,j,row,issue};
            for (uint32_t k=0;k<slot.delivery.size();++k) {
                const auto& settings=slot.delivery[k];
                const char* name=nullptr;
                switch (settings.spectrum) {
                    case Spectrum::sample: break;
                    case Spectrum::direct: name=OSTF_LIVE_SPECTRUM_V1; break;
                    case Spectrum::cached: name=OSTF_LIVE_SPECTRUM_V2; break;
                    case Spectrum::tracking: name=OSTF_LIVE_SPECTRUM_V3; break;
                    default: return {Issue::source,ch,j,k};
                }
                if (settings.last48) {
                    if (!name || !settings.stable48 || settings.last48<=settings.stable48 ||
                        (settings.half48 && (settings.gate48 || settings.half48<480))) return {Issue::source,ch,j,k};
                    const auto* api=static_cast<const ostf_live_opening_v2_t*>(ext(OSTF_LIVE_OPENING_V2));
                    if (!api || !api->set) return {Issue::extension,ch,j,k};
                    issue=api->set(p,ch,j,k,uint32_t(settings.spectrum),settings.stable48,
                                   settings.gate48,settings.half48,settings.last48);
                    if (issue) return {Issue::preparation,ch,j,k,issue};
                } else if (settings.stable48) {
                    if (!name || (settings.half48 && (settings.gate48 || settings.half48<480)))
                        return {Issue::source,ch,j,k};
                    const auto* api=static_cast<const ostf_live_opening_t*>(ext(OSTF_LIVE_OPENING_V1));
                    if (!api || !api->set) return {Issue::extension,ch,j,k};
                    issue=api->set(p,ch,j,k,uint32_t(settings.spectrum),settings.stable48,
                                   settings.gate48,settings.half48);
                    if (issue) return {Issue::preparation,ch,j,k,issue};
                } else if (settings.half48) {
                    if (!name || settings.gate48 || settings.half48<480) return {Issue::source,ch,j,k};
                    const auto* api=static_cast<const ostf_live_hold_t*>(ext(OSTF_LIVE_HOLD_V1));
                    if (!api || !api->set) return {Issue::extension,ch,j,k};
                    issue=api->set(p,ch,j,k,uint32_t(settings.spectrum),settings.half48);
                    if (issue) return {Issue::preparation,ch,j,k,issue};
                } else if (settings.gate48) {
                    if (!name) return {Issue::source,ch,j,k};
                    const auto* api=static_cast<const ostf_live_sustain_t*>(ext(OSTF_LIVE_SUSTAIN_V1));
                    if (!api || !api->set) return {Issue::extension,ch,j,k};
                    issue=api->set(p,ch,j,k,uint32_t(settings.spectrum),settings.gate48);
                    if (issue) return {Issue::preparation,ch,j,k,issue};
                } else if (name) {
                    const auto* api=static_cast<const ostf_live_spectrum_t*>(ext(name));
                    if (!api) return {Issue::extension,ch,j,k};
                    issue=api->set(p,ch,j,k,true);
                    if (issue) return {Issue::preparation,ch,j,k,issue};
                }
                if (settings.alignVowel) {
                    const auto* phase=static_cast<const ostf_live_phase_t*>(ext(OSTF_LIVE_PHASE_V1));
                    if (!phase) return {Issue::extension,ch,j,k};
                    issue=phase->set(p,ch,j,k,true);
                    if (issue) return {Issue::preparation,ch,j,k,issue};
                }
            }
            for (uint32_t k=0;k<slot.nasals.size();++k) {
                const auto& name=slot.nasals[k];
                if (name.empty()) continue;
                if (name.find('\0')!=std::string::npos) return {Issue::source,ch,j,k};
                const auto* api=static_cast<const ostf_live_nasal_t*>(ext(OSTF_LIVE_NASAL_V1));
                if (!api) return {Issue::extension,ch,j,k};
                issue=api->set(p,ch,j,k,name.c_str());
                if (issue) return {Issue::preparation,ch,j,k,issue};
            }
            for (uint32_t k=0;k<slot.voiced.size();++k) {
                const auto& name=slot.voiced[k];
                if (name.empty()) continue;
                if (name.find('\0')!=std::string::npos) return {Issue::source,ch,j,k};
                const auto* api=static_cast<const ostf_live_voiced_t*>(ext(OSTF_LIVE_VOICED_V1));
                if (!api) return {Issue::extension,ch,j,k};
                issue=api->set(p,ch,j,k,name.c_str());
                if (issue) return {Issue::preparation,ch,j,k,issue};
            }
            for (uint32_t k=0;k<slot.stops.size();++k) {
                const auto& x=slot.stops[k];
                if (x.unvoiced) {
                    if (x.generated==recorded || (x.generated && (x.begin48 || x.end48)))
                        return {Issue::source,ch,j,k};
                    const auto* api=static_cast<const ostf_live_unvoiced_t*>(ext(OSTF_LIVE_UNVOICED_V1));
                    if (!api) return {Issue::extension,ch,j,k};
                    issue=api->set(p,ch,j,k,x.onset,x.generated,x.begin48,x.end48,x.frames48);
                    if (issue) return {Issue::preparation,ch,j,k,issue};
                    continue;
                }
                if (x.generated) {
                    if (x.begin48 || x.end48 || recorded) return {Issue::source,ch,j,k};
                    const auto* api=static_cast<const ostf_live_synth_stop_t*>(ext(OSTF_LIVE_SYNTH_STOP_V1));
                    if (!api) return {Issue::extension,ch,j,k};
                    issue=api->set(p,ch,j,k,x.onset,x.frames48);
                    if (issue) return {Issue::preparation,ch,j,k,issue};
                    continue;
                }
                if (!x.frames48 && !x.begin48 && !x.end48 && !x.onset) continue;
                const auto* api=static_cast<const ostf_live_stop_t*>(ext(OSTF_LIVE_STOP_V1));
                if (!api) return {Issue::extension,ch,j,k};
                issue=api->set(p,ch,j,k,x.onset,x.begin48,x.end48,x.frames48);
                if (issue) return {Issue::preparation,ch,j,k,issue};
            }
            for (uint32_t k=0;k<slot.fricatives.size();++k) {
                const auto& x=slot.fricatives[k];
                if (!x.begin48 && !x.end48) continue;
                const auto* api=static_cast<const ostf_live_fricative_t*>(ext(OSTF_LIVE_FRICATIVE_V1));
                if (!api) return {Issue::extension,ch,j,k};
                issue=api->set(p,ch,j,k,x.begin48,x.end48);
                if (issue) return {Issue::preparation,ch,j,k,issue};
            }
            for (uint32_t k=0;k<slot.stress.size();++k) {
                const auto& x=slot.stress[k];
                if (!x.join && !x.kind && !x.begin48 && !x.duration48) continue;
                const auto* api=static_cast<const ostf_live_stress_t*>(ext(x.join?OSTF_LIVE_STRESS_JOIN_V1:OSTF_LIVE_STRESS_V1));
                if (!api) return {Issue::extension,ch,j,k};
                issue=api->set(p,ch,j,k,x.kind,x.begin48,x.duration48);
                if (issue) return {Issue::preparation,ch,j,k,issue};
            }
            for (uint32_t k=0;k<slot.levels.size();++k) {
                const auto& x=slot.levels[k];
                if (!x.rate && !x.elapsed && !x.source && x.points.empty()) continue;
                if (!x.rate || (rate && rate!=x.rate) || x.points.size()>4096 ||
                    (x.elapsed ? (!x.points.empty() || x.source>=k) : (x.points.empty() || x.source!=k)))
                    return {Issue::source,ch,j,k};
                rate=x.rate;
                const auto* api=static_cast<const ostf_live_note_level_t*>(ext(OSTF_LIVE_NOTE_LEVEL_V1));
                if (!api || !api->set || !api->resume) return {Issue::extension,ch,j,k};
                issue=x.elapsed?api->resume(p,ch,j,k,x.source,x.elapsed):
                    api->set(p,ch,j,k,rate,x.points.data(),uint32_t(x.points.size()));
                if (issue) return {Issue::preparation,ch,j,k,issue};
            }
            for (uint32_t k=0;k<slot.expression.size();++k) {
                const auto& x=slot.expression[k];
                const bool pitch=!x.points.empty();
                const bool accent=x.accentBegin || x.accentEnd || x.intensity!=0;
                if ((x.scaleCurve && !pitch) || (x.scaleAccent && !accent) ||
                    (!pitch && (x.begin || x.end || x.linear)) ||
                    ((!pitch && !accent) != (x.rate==0)) ||
                    (x.rate && rate && x.rate!=rate)) return {Issue::source,ch,j,k};
                if (x.elapsed && (!x.layered || !accent)) return {Issue::source,ch,j,k};
                if (x.layered) {
                    if ((x.rate && !accent) || (!x.rate && x.scaleAccent)) return {Issue::source,ch,j,k};
                    const auto* api=static_cast<const ostf_live_note_accent_t*>(
                        ext(recorded?OSTF_LIVE_NOTE_ACCENT_V2:OSTF_LIVE_NOTE_ACCENT_V1));
                    if (!api || !api->set) return {Issue::extension,ch,j,k};
                    issue=api->set(p,ch,j,k,x.rate,x.accentBegin,x.accentEnd,x.intensity,x.elapsed);
                    if (issue) return {Issue::preparation,ch,j,k,issue};
                }
                if (!x.rate) continue;
                rate=x.rate;
                if (pitch) {
                    if (x.points.size()>4096) return {Issue::limit,ch,j,k};
                    const auto* api=static_cast<const ostf_live_pitch_t*>(ext(OSTF_LIVE_PITCH_V1));
                    if (!api) return {Issue::extension,ch,j,k};
                    issue=api->set(p,ch,j,k,rate,x.begin,x.end,x.linear,x.points.data(),uint32_t(x.points.size()));
                    if (issue) return {Issue::preparation,ch,j,k,issue};
                }
                if (accent && !x.layered) {
                    const auto* api=static_cast<const ostf_live_accent_t*>(ext(OSTF_LIVE_ACCENT_V1));
                    if (!api) return {Issue::extension,ch,j,k};
                    issue=api->set(p,ch,j,k,rate,x.accentBegin,x.accentEnd,x.intensity);
                    if (issue) return {Issue::preparation,ch,j,k,issue};
                }
                if (x.scaleCurve || x.scaleAccent) {
                    const auto* api=static_cast<const ostf_live_depth_t*>(ext(OSTF_LIVE_DEPTH_V1));
                    if (!api) return {Issue::extension,ch,j,k};
                    issue=api->set(p,ch,j,k,x.scaleCurve,x.scaleAccent);
                    if (issue) return {Issue::preparation,ch,j,k,issue};
                }
            }
            if (!slot.entries.empty()) {
                for (uint32_t k=0;k<n;++k) {
                    const auto& entry=slot.entries[k];
                    const auto* curve=static_cast<const ostf_live_entry_t*>(
                        ext(entry.atVowel ? OSTF_LIVE_ENTRY_V2 : OSTF_LIVE_ENTRY_V1));
                    if (!curve) return {Issue::extension,ch,j,k};
                    issue=curve->set(p,ch,j,k,entry.cents,entry.frames48);
                    if (issue) return {Issue::preparation,ch,j,k,issue};
                }
            }
            issue=match->check(p,ch,j,kind,&id);
            if (issue) return {Issue::identity,ch,j,UINT32_MAX,issue};
            if (!air->bind(p,ch,j,slot.inhale.data,slot.inhale.bytes,slot.exhale.data,slot.exhale.bytes))
                return {Issue::breath,ch,j};
        }
        if (!total) return {Issue::requirement};
        auto next=score;
        const bool poly=LiveTimeline::polyphonic(p);
        const bool replace=LiveTimeline::replacing(p);
        LiveKeys keys(poly,replace);
        uint16_t carry=0;
        std::array<unsigned,16> selected{},cursor{};
        std::array<bool,16> enabled{},closures{};
        for (auto& e:next) {
            if (e.sustain48) return {Issue::timing,0,0,UINT32_MAX,uint32_t(LiveTempo::Result::stale)};
            const unsigned i=e.status&15,ch=i+1,type=e.status>>4;
            const bool control=type==11 && (e.a==11 || e.a==20 || e.a==21 || e.a==22 || e.a==23 || e.a==24 || e.a==64 ||
                                               ((e.a==120 || e.a==123) && !e.b));
            if ((!control && type!=8 && type!=9 && type!=12 && type!=14) ||
                e.a>127 || e.b>127 || parts[i][0].lyrics.empty())
                return {Issue::midi,ch,selected[i],UINT32_MAX,e.status};
            if (type==12) {
                if (e.a>1 || parts[i][e.a].lyrics.empty()) return {Issue::program,ch,e.a};
                selected[i]=e.a;
            }
            if (e.finishBreath || e.capBreathAtPickup) {
                if (type!=11 || (e.a!=20 && e.a!=21) || !e.b || e.breathEnd<=e.tick)
                    return {Issue::breath,ch,selected[i]};
                if (e.finishBreath) carry|=uint16_t(1u<<i);
            }
            e.polyphonic=poly;
            e.replace=replace;
            if (e.linked() && (type!=8 || !e.a || keys.at(i,e.a).held!=e.a))
                return {Issue::lyric,ch,selected[i],cursor[i]};
            if (!keys.update(i,type,e.a,e.b)) return {Issue::lyric,ch,selected[i],cursor[i]};
            if (!e.bindDisplaced(keys)) return {Issue::lyric,ch,selected[i],cursor[i]};
            auto& note=keys.at(i,type==11?e.b:e.a);
            if (type==11 && e.a==24) {
                if (!note.held || note.finite || e.b!=note.held || note.closed || e.advance48 || e.endTick)
                    return {Issue::lyric,ch,note.owner,cursor[i]};
                const auto& windows=parts[i][note.owner].fricatives;
                note.friction=cursor[i]<windows.size() && windows[cursor[i]].end48;
                e.closure=true;
                closures[i]=note.closed=true;
                continue;
            }
            const bool continuation=type==11 && e.a==22;
            const auto j=continuation?note.owner:selected[i];
            const auto& slot=parts[i][j];
            if (type==11 && e.b && ((e.a==20 && !slot.inhale.data) || (e.a==21 && !slot.exhale.data)))
                return {Issue::breath,ch,j,UINT32_MAX,e.a};
            if (!continuation && (type!=9 || !e.b)) continue;
            const auto k=cursor[i]++;
            const auto key=continuation?e.b:e.a;
            if (k>=slot.lyrics.size() || key!=slot.lyrics[k].key || e.advance48 ||
                (continuation && (!note.held || key!=note.held ||
                                  (!slot.expression.empty() && slot.expression[k].rate) ||
                                  (!slot.entries.empty() && slot.entries[k].frames48))))
                return {Issue::lyric,ch,j,k};
            if (continuation && k<slot.levels.size() && slot.levels[k].rate) return {Issue::lyric,ch,j,k};
            if (k<slot.expression.size() && slot.expression[k].layered &&
                continuation==bool(slot.expression[k].rate)) return {Issue::lyric,ch,j,k};
            if (k<slot.stress.size() && slot.stress[k].join && !continuation)
                return {Issue::lyric,ch,j,k};
            const bool finite=k<slot.stops.size() && slot.stops[k].frames48;
            if (continuation && (finite || note.finite)) return {Issue::lyric,ch,j,k};
            note.finite=finite;
            const bool window=k<slot.fricatives.size() && slot.fricatives[k].end48;
            if (window!=note.friction || (window && (!note.held || note.owner!=j)))
                return {Issue::lyric,ch,j,k};
            note.friction=false;
            note.closed=false;
            if (continuation) enabled[i]=true;
            else { note.held=key; note.owner=j; note.deferred=false; }
            const auto pickup=j?alt->pickup(p,ch,k):line->pickup(p,ch,k);
            if (pickup==UINT32_MAX) return {Issue::lyric,ch,j,k};
            if (e.endTick) {
                if (!slot.recordings.empty() || pickup!=e.onset48 || slot.lyrics[k].gate_frames!=e.gate48)
                    return {Issue::lyric,ch,j,k,OSTF_LIVE_TIMING};
            } else e.advance48=pickup;
            if (tempo && !slot.delivery.empty()) {
                const auto& spec=slot.delivery[k];
                if (!spec.half48 && !spec.gate48 && spec.spectrum!=Spectrum::sample) {
                    e.sustain48=1; // pending, replaced with measured length before publication
                    timed.push_back({size_t(&e-next.data()),ch,j,k,uint32_t(spec.spectrum)});
                }
            }
        }
        for (unsigned i=0;i<16;++i)
            if (cursor[i]!=parts[i][0].lyrics.size())
                return {Issue::lyric,i+1,selected[i],cursor[i]};
        if (!LiveTempo::bindReleases(next)) return {Issue::lyric};
        if (tempo) {
            if (!tempo->sampleRate() || (rate && tempo->sampleRate()!=rate)) return {Issue::timing};
            std::vector<uint32_t> lengths;
            const auto status=tempo->measure(next,lengths);
            if (status!=LiveTempo::Result::ok) return {Issue::timing,0,0,UINT32_MAX,uint32_t(status)};
            const auto* api=static_cast<const ostf_live_sustain_t*>(ext(OSTF_LIVE_SUSTAIN_V1));
            for (const auto& t:timed) {
                const auto frames=lengths[t.index];
                if (!frames) return {Issue::timing,t.ch,t.program,t.row};
                const auto& delivery=parts[t.ch-1][t.program].delivery[t.row];
                const auto stable=delivery.stable48;
                uint32_t issue;
                if (delivery.last48) {
                    const auto* opening=static_cast<const ostf_live_opening_v2_t*>(ext(OSTF_LIVE_OPENING_V2));
                    if (!opening || !opening->set) return {Issue::extension,t.ch,t.program,t.row};
                    issue=opening->set(p,t.ch,t.program,t.row,t.mode,stable,frames,0,delivery.last48);
                } else if (stable) {
                    const auto* opening=static_cast<const ostf_live_opening_t*>(ext(OSTF_LIVE_OPENING_V1));
                    if (!opening || !opening->set) return {Issue::extension,t.ch,t.program,t.row};
                    issue=opening->set(p,t.ch,t.program,t.row,t.mode,stable,frames,0);
                } else {
                    if (!api || !api->set) return {Issue::extension,t.ch,t.program,t.row};
                    issue=api->set(p,t.ch,t.program,t.row,t.mode,frames);
                }
                if (issue) return {Issue::preparation,t.ch,t.program,t.row,issue};
                next[t.index].sustain48=frames;
            }
        }
        for (unsigned i=0;i<16;++i) if (enabled[i]) {
            const auto* phones=static_cast<const ostf_live_articulation_t*>(ext(OSTF_LIVE_ARTICULATION_V1));
            if (!phones || !phones->enable(p,i+1,true)) return {Issue::extension,i+1};
        }
        for (unsigned i=0;i<16;++i) if (closures[i]) {
            const auto* api=static_cast<const ostf_live_closure_t*>(ext(OSTF_LIVE_CLOSURE_V1));
            if (!api || !api->enable(p,i+1,true)) return {Issue::extension,i+1};
        }
        const auto* mode=static_cast<const ostf_live_breath_carry_t*>(ext(OSTF_LIVE_BREATH_CARRY_V1));
        if (mode) {
            if (!mode->set || !mode->read || !mode->set(p,carry) || mode->read(p)!=carry)
                return {Issue::extension};
        } else if (carry) return {Issue::extension};
        prepared.swap(next);
        return {Issue::ok};
    }
};
} // namespace ostf_example
