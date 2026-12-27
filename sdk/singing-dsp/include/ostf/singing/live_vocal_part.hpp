// SPDX-License-Identifier: MIT
#pragma once
#include "connected_lyrics.hpp"
#include "recorded_english.hpp"
#include "recorded_cv_bank.hpp"
#include "live_vocal_score.hpp"
#include "live_vocal_keyboard.hpp"
#include <map>

namespace ostf::singing {

// Worker-owned projection of a single monophonic lane. Copies retain the
// sample and spectrum owners while each transport cursor advances separately.
class LiveVocalPart {
    using Score=LiveVocalScore;
    // Only the worker's finite consonant bank has a restricted key range.
    // Timed noise has no pitch. Sustained sounds carry their own root and
    // LiveFormantVoice receives the original MIDI key for every gate.
    static int materialKey(int key) noexcept {
        return std::clamp(key,36,96);
    }
public:
    struct ReleaseRegion { std::string vowel; unsigned first48,end48; std::optional<double> nasalRoot{}; };
    struct Singer {
        std::shared_ptr<const RecordedCVBank> cv{};
        std::shared_ptr<const ArpabetBank> english{};
        std::vector<FormantBank::Row> fallback{};
        bool approveMapping=false,allowCompression=false;
        std::shared_ptr<const FormantInstrument> consonants{};
        std::map<std::string,ReleaseRegion> releases{};
    };
    struct Onset {
        Score::Lead lead=Score::Lead::none;
        double consonant=0,vowel=0;
        std::string symbol{},nucleus{}; // authored IPA must match the sung reading
    };
    struct Note {
        ConnectedLyrics::Note span;
        int key;
        float velocity;
        std::vector<unsigned> written{};
        Onset onset{};
        LiveFormantVoice::Delivery delivery{}; // note-relative ms, independent of score ticks
    };
    struct Articulation {
        LiveFormantVoice::Glide glide=LiveFormantVoice::Glide::none;
        LexicalStress stress=LexicalStress::unspecified;
    };
    struct Input {
        std::string text;
        std::vector<FormantLyric> lyrics;
        std::vector<LyricAssignment::Item> units;
        std::vector<LyricAssignment::Link> links;
        std::vector<Note> notes;
        std::vector<Score::Tempo> tempos;
        std::vector<Score::Gesture> gestures{};
        std::vector<Score::Breath> breaths{};
        LexiconKey dictionary{};
        std::vector<LexiconEntry> entries{};
        std::string initial{};
        std::optional<FormantLyric> unassigned{}; // only notes with no lyric link
        std::map<std::string,std::string> recordingAliases{}; // manual unit ID to exact kana recording
        std::map<std::string,Articulation> articulation{}; // manual lyric unit ID
    };
    enum class Route { cv, shaped, formant, english, mapped, silence, release, synthesizedRelease };
    struct Event { unsigned note,part,slot; double first,end; Route route; bool compressed;
        Score::Placement placement=Score::Placement::unchanged;
        bool unassigned=false;
    };
    enum class Issue { ok, clock, note, lyrics, timing, missing, recording, mapping, score, limit, sourceDefault, phones, alias, articulation, delivery };
    struct Result {
        Issue issue;
        unsigned note=0,slot=0;
        Score::Result score{Score::Issue::ok};
        ConnectedLyrics::Issue lyrics=ConnectedLyrics::Issue::ok;
        RecordedMora::Issue mora=RecordedMora::Issue::ready;
        ArpabetMora::Issue mapping=ArpabetMora::Issue::ready;
        RecordedEnglishSyllable::Issue syllable=RecordedEnglishSyllable::Issue::ready;
        unsigned unit=UINT32_MAX; // offending phone-only or manual unit, if known
    };
private:
    struct Assets {
        Singer singer;
        std::deque<RecordedMora> moras;
        std::deque<VocalStop> releases;
        std::deque<RecordedEnglishSyllable> syllables;
        std::vector<Event> events;
    };
    std::shared_ptr<const Assets> assets;
    Score player;
public:
    const std::vector<Event>& events() const noexcept {
        static const std::vector<Event> empty;
        return assets?assets->events:empty;
    }
    bool render(float* dst,unsigned count,const Score::Block& block) noexcept {
        return player.render(dst,count,block);
    }
    std::uint64_t note() const noexcept { return player.note() & UINT32_MAX; }
    std::uint64_t attack() const noexcept { return player.attack(); }

    struct Binding {
        unsigned note,key; // original zero-based index and MIDI key
        double first,end; // absolute ticks, including a separate pre-beat attack
        bool pickup;
        LiveVocalKeyboard::Patch patch;
        std::uint64_t firstFrame,endFrame; // absolute, half-open on the prepared clock
    };
    // Worker only. Keep this snapshot alive through the last binding, voice
    // and checkpoint. The plan owns the score phone strings and singer assets.
    using Bindings=std::vector<Binding>;
    std::shared_ptr<const Bindings> keyboard() const {
        using Sequence=LiveVocalMixer::Sequence;
        struct Storage {
            std::shared_ptr<const Assets> assets;
            std::shared_ptr<const Score::Plan> plan;
            std::vector<Sequence::Step> steps;
            std::deque<Sequence> sequences;
            Bindings bindings;
        };
        if (!assets || !player.plan) return {};
        auto store=std::make_shared<Storage>();
        store->assets=assets;
        store->plan=player.plan;
        const auto& plan=*store->plan;
        const auto seconds=[&](double tick){return Score::secondsAt(plan.clock,plan.ppq,tick);};
        store->steps.reserve(plan.phones.size());
        double origin=0;
        unsigned previous=0;
        LiveFormantVoice probe;
        if (!probe.reset(plan.rate)) return {};
        for (unsigned i=0;i<plan.phones.size();++i) {
            const auto& row=plan.phones[i];
            const auto& p=row.input;
            if (!row.continuation) {
                origin=std::ceil(seconds(p.first)*plan.rate-1.e-8);
                if (!(origin>=0 && origin<9007199254740992.)) return {};
                previous=0;
                auto& seq=store->sequences.emplace_back();
                seq.rate=plan.rate;
                seq.key=p.key;
                store->bindings.push_back({assets->events[i].note,unsigned(p.key),p.first,p.end,
                                           p.note>UINT32_MAX,{nullptr,&seq,p.delivery},std::uint64_t(origin),0});
            }
            // Round cumulative edges once, not each duration independently.
            const double edge=std::ceil(seconds(p.end)*plan.rate-1.e-8);
            if (!(edge<9007199254740992. && edge>origin && edge-origin<=60.*plan.rate)) return {};
            const auto finish=unsigned(edge-origin);
            if (finish<=previous) return {};
            const unsigned frames=finish-previous;
            previous=finish;
            auto input=p.source;
            const auto ms=Sequence::milliseconds(frames,plan.rate);
            if (ms>16383) return {};
            if (input.recording) {
                input.frames=frames;
                if (row.continuation?!probe.articulateRecorded(*input.recording,frames):
                    !probe.startRecorded(p.key,1,*input.recording,frames)) return {};
            } else {
                input.phone.ms=ms;
                if (row.continuation?!probe.articulate(input.phone):!probe.start(p.key,1,input.phone)) return {};
            }
            if ((!row.continuation || p.replaceDelivery) && !probe.setDelivery(p.delivery)) return {};
            store->steps.push_back({input,frames,p.delivery,p.replaceDelivery});
            auto& seq=store->sequences.back();
            if (!seq.count) seq.steps=&store->steps.back();
            ++seq.count;
            store->bindings.back().end=p.end;
            store->bindings.back().endFrame=std::uint64_t(edge);
        }
        return std::shared_ptr<const Bindings>(store,&store->bindings);
    }

    // A sustained, pitch-independent source descriptor. MIDI supplies the
    // actual key and velocity. A finite consonant or multi-phone word is not
    // a reusable channel vowel. On failure leave the previous handle intact.
    using DefaultVoice=LiveVocalKeyboard::DefaultVoice;
    static Result prepareDefault(unsigned hz,const Singer& singer,const FormantLyric& vowel,
                                 unsigned durationMs,std::shared_ptr<const DefaultVoice>& out) {
        if (!durationMs || durationMs>16383) return {Issue::timing};
        Input input;
        input.notes.push_back({{"key",0,durationMs},60,1});
        input.tempos.push_back({0,60});
        input.unassigned=vowel;
        auto owner=std::make_shared<LiveVocalPart>();
        const auto r=owner->prepare(hz,1000,input,singer);
        if (r.issue!=Issue::ok) return r;
        const auto& rows=owner->player.plan->phones;
        if (rows.size()!=1) return {Issue::sourceDefault};
        auto source=rows.front().input.source;
        if (source.recording) {
            if (source.recording->mode==VocalLine::Mode::timed || source.recording->curve)
                return {Issue::sourceDefault};
        } else source.phone.ms=durationMs;
        out.reset(new DefaultVoice(hz,source,std::move(owner)));
        return {Issue::ok};
    }

    Result prepare(unsigned hz,unsigned ppq,const Input& in,const Singer& singer) {
        using I=Issue;
        using M=RecordedMora::Issue;
        using C=ConnectedLyrics::Issue;
        if (!ppq || (hz!=44100 && hz!=48000 && hz!=96000) || in.tempos.empty()) return {I::clock};
        if (in.tempos.size()>65536 || in.notes.size()>65536) return {I::limit};
        std::vector<Score::Mark> clock;
        const auto check=Score::buildClock(ppq,in.tempos,clock);
        if (check.issue!=Score::Issue::ok) return {I::clock,0,0,check};
        std::vector<ConnectedLyrics::Note> spans;
        for (unsigned n=0;n<in.notes.size();++n) {
            const auto& note=in.notes[n];
            const auto& t=note.span;
            if (!Score::span(t.first,t.end) || (n && t.first<spans.back().end) ||
                note.key<0 || note.key>127 || !(note.velocity>0 && note.velocity<=1)) return {I::note,n};
            const auto& d=note.delivery;
            if (!d.scoop.valid() || !d.vibrato.valid() || !d.fall.valid() || !d.accent.valid() ||
                d.elapsedMs>LiveFormantVoice::maxGestureMs) return {I::delivery,n};
            spans.push_back(t);
        }
        ConnectedLyrics line{ConnectedLyrics::Issue::ok};
        const bool airOnly=spans.empty() && !in.breaths.empty();
        if ((airOnly || in.unassigned) && in.text.empty() && in.lyrics.empty() && in.units.empty() &&
            in.links.empty() && in.initial.empty()) {
            // Keep the same ID checks as a linked score, without inventing lyric IDs.
            std::vector<LyricAssignment::Item> ids;
            for (const auto& t:spans) ids.push_back({t.id,t.first});
            line.assignment=assignLyricNotes(line.phrase,{},ids,{});
            if (line.assignment.issue!=LyricAssignment::Issue::ok) line.issue=ConnectedLyrics::Issue::assignment;
        } else {
            line=planConnectedLyrics(in.text,in.lyrics,in.dictionary,in.entries,in.units,
                                     spans,in.links,in.initial);
        }
        if (line.issue!=C::ok) {
            Result error{I::lyrics,line.note,0,{Score::Issue::ok},line.issue};
            if (line.issue==C::phrase && in.text.empty() && line.assignment.issue==LyricAssignment::Issue::reading &&
                line.assignment.index<in.lyrics.size() && line.phrase.issue==LyricPhrase::Issue::phones) {
                error.issue=I::phones;
                error.unit=line.assignment.index;
            }
            return error;
        }
        if (in.unassigned && !airOnly) {
            // A playback-only unit. Preserve the original labels and the
            // written vowel memory across gaps. Never cover a failed reading.
            const auto& vowel=*in.unassigned;
            LyricPhrase fallback;
            if (vowel.text.empty()) {
                if (!phrase_detail::directUnit(vowel,fallback)) return {I::phones};
            } else fallback=phrase_detail::align(vowel.text,{vowel},in.dictionary,in.entries,false);
            if (fallback.issue!=LyricPhrase::Issue::ok || fallback.units.size()!=1 ||
                fallback.units[0].render.syllables.size()!=1) return {I::lyrics,0,0,{Score::Issue::ok},C::phrase};
            const auto& unit=fallback.units[0];
            const auto& syllable=unit.render.syllables.front();
            const auto& tokens=syllable.symbols;
            const bool english=syllable.alphabet=="arpabet" && tokens.size()==1 &&
                word_detail::contains(word_detail::vowels,tokens.front());
            const bool kana=unit.kana.issue==KanaWord::Issue::ok && unit.kana.units.size()==1 &&
                !unit.kana.units.front().closureAfter && unit.kana.units.front().morae==1 &&
                tokens.size()==1 && phrase_detail::sustainSymbol(tokens.front()) && tokens.front()!="ɴ";
            const bool ipa=lyric_detail::manualMora(syllable) && tokens.size()==1 && tokens.front()!="ɴ";
            if (!english && !kana && !ipa) return {I::lyrics,0,0,{Score::Issue::ok},C::phrase};
            const unsigned index=unsigned(line.phrase.units.size());
            for (auto& row:line.assignment.rows) if (row.parts.empty() && row.labels.empty())
                row.parts.push_back({index,0,tokens,LexicalStress::unspecified,PhoneAllocation::Kind::vowel,1,false});
            line.phrase.units.push_back(std::move(fallback.units.front()));
        }
        using Glide=LiveFormantVoice::Glide;
        using Stress=LexicalStress;
        std::map<unsigned,Articulation> controls;
        if (!in.articulation.empty()) {
            if (in.articulation.size()>in.units.size()) return {I::articulation};
            for (unsigned i=0;i<in.units.size();++i) {
                const auto found=in.articulation.find(in.units[i].id);
                if (found==in.articulation.end()) continue;
                const auto& control=found->second;
                const auto& unit=line.phrase.units[i].render;
                Result error{I::articulation};
                error.unit=i;
                if (unit.source!=WordPronunciation::Source::manual || unit.syllables.size()!=1 ||
                    control.stress<Stress::unspecified || control.stress>Stress::secondary ||
                    control.glide<Glide::none || control.glide>Glide::labial) return error;
                const auto& src=unit.syllables.front();
                if (control.glide!=Glide::none) {
                    if (!lyric_detail::manualMora(src) || src.symbols.size()!=2) return error;
                    const auto& head=src.symbols.front();
                    const bool loan=head=="w" && control.glide==Glide::labial && src.symbols.back()=="o";
                    if (!loan && !lyric_detail::liveOnset(head+(control.glide==Glide::palatal?"ʲ":"ʷ")))
                        return error;
                }
                if (control.stress!=Stress::unspecified &&
                    (src.alphabet!="arpabet" || lyric_detail::isolatedConsonant(unit,src))) return error;
                controls.emplace(i,control);
            }
            if (controls.size()!=in.articulation.size()) return {I::articulation};
            for (auto& row:line.assignment.rows) for (auto& part:row.parts) {
                const auto found=controls.find(part.unit);
                if (found==controls.end() || found->second.stress==Stress::unspecified) continue;
                part.stress=found->second.stress;
                if (part.stress==Stress::primary || part.stress==Stress::secondary)
                    part.kind=PhoneAllocation::Kind::stressed;
            }
        }
        auto glideFor=[&](unsigned unit) {
            const auto it=controls.find(unit);
            return it==controls.end()?Glide::none:it->second.glide;
        };
        // Only the selected bank's lookup key is compacted. Keep the
        // source tokens intact for the resonator and ARPAbet projection.
        auto cvHead=[](const std::string& h,Glide glide) {
            if (glide==Glide::none || h=="w") return h;
            return h+(glide==Glide::palatal?"ʲ":"ʷ");
        };
        std::map<unsigned,CVRecording> pinned;
        if (!in.recordingAliases.empty()) {
            if (in.recordingAliases.size()>in.units.size()) return {I::alias};
            for (unsigned i=0;i<in.units.size();++i) {
                const auto found=in.recordingAliases.find(in.units[i].id);
                if (found==in.recordingAliases.end()) continue;
                const auto& unit=line.phrase.units[i].render;
                Result error{I::alias};
                error.unit=i;
                if (found->second.empty() || found->second.size()>12 ||
                    unit.source!=WordPronunciation::Source::manual || unit.syllables.size()!=1 ||
                    !lyric_detail::manualMora(unit.syllables.front())) return error;
                const FormantLyric alias{found->second,{},"ja"};
                const auto reading=readKanaWord(alias);
                auto expected=unit.syllables.front().symbols;
                expected.front()=cvHead(expected.front(),glideFor(i));
                if (reading.issue!=KanaWord::Issue::ok || reading.units.size()!=1 ||
                    reading.units.front().morae!=1 ||
                    reading.render.syllables.front().symbols!=expected) return error;
                const auto clip=singer.cv?singer.cv->exact(alias):CVRecording{};
                if (!clip.packet) {
                    error.issue=I::missing;
                    return error;
                }
                pinned.emplace(i,clip);
            }
            if (pinned.size()!=in.recordingAliases.size()) return {I::alias};
        }
        using Lead=Score::Lead;
        using Placement=Score::Placement;
        std::vector<Score::Entry> entries;
        std::vector<Score::Split> splits;
        for (unsigned n=0;n<spans.size();++n) {
            const auto& request=in.notes[n].onset;
            const auto& parts=line.assignment.rows[n].parts;
            auto lead=request.lead;
            if (lead==Lead::automatic || lead==Lead::authored) {
                const bool eligible=!parts.empty() &&
                    (lead==Lead::automatic || (parts.size()==1 && !parts.front().closureAfter)) &&
                    parts.front().symbols.size()==2 && (parts.front().symbols[0]=="s" || parts.front().symbols[0]=="ɕ");
                if (!eligible || (lead==Lead::authored && (request.symbol!=parts.front().symbols[0] ||
                                                           request.nucleus!=parts.front().symbols[1])))
                    lead=lead==Lead::automatic?Lead::none:Lead::suppressed;
            }
            if (lead==Lead::automatic && !parts.empty() && pinned.count(parts.front().unit))
                lead=Lead::suppressed;
            if (lead==Lead::authored && !parts.empty() && pinned.count(parts.front().unit))
                return {I::alias,n};
            entries.push_back({double(spans[n].first),double(spans[n].end),lead,request.consonant,request.vowel});
        }
        const auto onsetResult=Score::planOnsets(ppq,in.tempos,entries,splits);
        if (onsetResult.issue!=Score::Issue::ok) return {I::timing,onsetResult.index,0,onsetResult};
        // Keep the pre-beat attack independent of expression on the written note.
        constexpr std::uint64_t prefix=std::uint64_t(1)<<32;
        for (unsigned i=0;i<in.gestures.size();++i)
            if (in.gestures[i].note>=prefix) return {I::score,0,0,{Score::Issue::gesture,i}};
        // Resolve only explicitly approved regions of the selected bank.
        // The plan retains the bank for pitched nasal regions.
        std::map<std::string,VocalStop::Burst,std::less<>> bursts;
        for (const auto& row:singer.releases) {
            const auto& head=row.first;
            const auto& region=row.second;
            if (!singer.cv || (head!="p" && head!="t" && head!="k" && head!="s" &&
                head!="ɕ" && head!="h" && head!="ç" && head!="ɸ" && head!="t͡s" &&
                head!="t͡ɕ" && head!="b" && head!="d" && head!="ɡ" && head!="m" && head!="n"))
                return {I::recording};
            if (region.nasalRoot && ((head!="m" && head!="n") ||
                !(*region.nasalRoot>=36 && *region.nasalRoot<=96))) return {I::recording};
            const auto clip=(*singer.cv)(head,region.vowel,{});
            const auto end=clip.markers.voiced48;
            if (!clip.packet || region.first48>=region.end48 || region.end48>end ||
                region.end48-region.first48<((head=="m" || head=="n")?1440u:144u) || region.end48-region.first48>14400)
                return {I::recording};
            bursts.emplace(head,VocalStop::Burst{clip.markers.sample,region.first48,region.end48,end,head,head=="m" || head=="n",region.nasalRoot});
        }
        auto release=[&](unsigned,std::string_view head)->std::optional<VocalStop::Burst>{
            const auto hit=bursts.find(head);
            if (hit==bursts.end()) return {};
            return hit->second;
        };
        auto next=std::make_shared<Assets>();
        next->singer=singer;
        std::deque<VocalLine::Sound> sounds;
        std::vector<Score::Phone> phones;
        auto sibilant=[&](bool sh,std::string_view vowel,unsigned n,unsigned frames) -> std::optional<Route> {
            auto& sound=sounds.emplace_back();
            if (singer.english && singer.english->resolve(sh?"SH":"S",sound)) return Route::release;
            const auto burst=release(0,sh?"ɕ":"s");
            if (!burst && !singer.consonants) return {};
            auto& stop=next->releases.emplace_back();
            // Build the noise at the material rate. The timed source stretches
            // this finite sample to the exact gate, including after tempo edits.
            const auto size=std::clamp(unsigned((48000ULL*frames+hz/2)/hz),480u,14400u);
            const int key=materialKey(in.notes[n].key);
            const auto result=burst?stop.prepareUnvoiced(sh?"ɕ":"s",key,size,*burst):
                stop.synthesizeUnvoiced(*singer.consonants,sh?"ɕ":"s",vowel=="ɯ"?"u":vowel,key,size,n+1);
            if (result!=VocalStop::Issue::applied) return {};
            sound={stop.sample(),nullptr,VocalLine::Mode::timed};
            sound.join=VocalLine::Join::consonant;
            return burst?Route::release:Route::synthesizedRelease;
        };
        for (unsigned n=0;n<spans.size();++n) {
            const auto& note=in.notes[n];
            const auto& t=spans[n];
            const auto& row=line.assignment.rows[n];
            const auto& split=splits[n];
            const bool pickup=split.placement==Placement::early || split.placement==Placement::inside;
            const double start=Score::secondsAt(clock,ppq,split.vowel);
            if (split.placement==Placement::inside && !note.written.empty()) return {I::timing,n};
            if (pickup) {
                const double seconds=start-Score::secondsAt(clock,ppq,split.first);
                if (!(seconds>=.5/hz && seconds<=60)) return {I::timing,n};
                const auto size=unsigned(std::lround(seconds*hz));
                const auto& symbols=row.parts.front().symbols;
                const auto route=sibilant(symbols.front()=="ɕ",symbols.back(),n,size);
                if (!route) return {I::missing,n};
                const auto owner=(split.placement==Placement::early?prefix:0)+n+1;
                phones.push_back({split.first,split.vowel,owner,note.key,note.velocity,{{},&sounds.back(),size}});
                next->events.push_back({n,0,0,split.first,split.vowel,*route,false,split.placement});
            }
            const double length=Score::secondsAt(clock,ppq,t.end)-start;
            if (!(length>=.5/hz && length<=60) || row.parts.empty()) return {I::timing,n};
            const unsigned frames=unsigned(std::lround(length*hz));
            const auto plan=planLyricFrames(hz,frames,line.phrase,row,note.written);
            if (plan.timing.issue!=PhoneAllocation::Issue::none) {
                if (plan.timing.issue==PhoneAllocation::Issue::sequence) {
                    for (const auto& part:row.parts) {
                        const auto& render=line.phrase.units[part.unit].render;
                        if (render.source==WordPronunciation::Source::manual &&
                            render.syllables[part.syllable].alphabet=="ipa" &&
                            !lyric_detail::manualMora(render.syllables[part.syllable])) {
                            Result error{I::phones,n};
                            error.unit=part.unit;
                            return error;
                        }
                    }
                }
                return {I::timing,n};
            }
            auto tick=[&](unsigned f) {
                return !f?split.vowel:f==frames?double(t.end):Score::tickAt(clock,ppq,start+double(f)/hz);
            };
            for (unsigned j=0;j<plan.slots.size();++j) {
                const auto slot=plan.slots[j];
                const auto& p=row.parts[slot.part];
                const auto first=plan.timing.edges[j], count=plan.timing.edges[j+1]-first;
                if (phones.size()>=65536) return {I::limit,n,j};
                auto emit=[&](Route route,unsigned a,unsigned b,LiveVocalMixer::Source source,bool compressed=false) {
                    if (phones.size()>65536) return; // one overflow row flags the limit
                    const double from=tick(first+a),to=tick(first+b);
                    phones.push_back({from,to,n+1,note.key,note.velocity,source});
                    next->events.push_back({n,slot.part,j,from,to,route,compressed,split.placement,row.labels.empty()});
                };
                auto sample=[&](Route route,unsigned a,unsigned b,bool compressed=false) {
                    emit(route,a,b,{{},&sounds.back(),b-a},compressed);
                };
                if (slot.closure) {
                    if (p.release==LyricAssignment::Release::none) {
                        LiveVocalMixer::Source silent;
                        silent.phone.hz={500,1500,2500};
                        silent.phone.closure=true;
                        emit(Route::silence,0,count,silent);
                    } else {
                        // ConnectedLyrics only links a closure to the next touching mora.
                        const auto* following=slot.part+1<row.parts.size()?&row.parts[slot.part+1]:
                            n+1<spans.size() && !line.assignment.rows[n+1].parts.empty()?
                            &line.assignment.rows[n+1].parts.front():nullptr;
                        if (!following || following->symbols.empty()) return {I::missing,n,j};
                        const auto route=sibilant(p.release==LyricAssignment::Release::sh,
                                                  following->symbols.back(),n,count);
                        if (!route) return {I::missing,n,j};
                        sample(*route,0,count);
                    }
                    continue;
                }
                auto src=p.mark==LyricPhrase::Mark::length?FormantLyric{"ー",{},"ja","ipa",{}}:
                         line.phrase.units[p.unit].render.syllables[p.syllable];
                src.symbols=p.symbols;
                if (pickup && !j) src.symbols.erase(src.symbols.begin());
                auto english=[&](const std::string& token,unsigned a,unsigned b,Route route) {
                    auto& sound=sounds.emplace_back();
                    if (!singer.english || !singer.english->resolve(token,sound)) return false;
                    if (sound.join==VocalLine::Join::vowel) sound.stress=p.stress;
                    sample(route,a,b);
                    return true;
                };
                if (src.alphabet=="arpabet" && !singer.english && singer.cv && singer.approveMapping) {
                    unsigned nucleus=0;
                    if (!lyric_detail::isolatedConsonant(line.phrase.units[p.unit].render,src)) {
                        const auto word=splitEnglishWord({"timing","1","unit"},src.language,"unit",p.symbols);
                        if (word.issue!=EnglishWord::Issue::ok || word.spans.size()!=1) return {I::mapping,n,j};
                        nucleus=word.spans.front().nucleus;
                    }
                    auto phrase=planMelisma(src,nucleus,{{t.id,t.first}});
                    phrase.stress=p.stress;
                    std::vector<unsigned> boundaries{0};
                    for (unsigned k=1;k<=p.symbols.size();++k)
                        boundaries.push_back(plan.timing.edges[j+k]-first);
                    auto& syllable=next->syllables.emplace_back();
                    auto lookup=[&](const std::string& head,const std::string& v){return (*singer.cv)(head,v,src);};
                    const bool linked=first || (n && spans[n-1].end==t.first);
                    const auto r=syllable.prepare(phrase,0,hz,boundaries.back(),materialKey(note.key),lookup,release,
                        {true,singer.allowCompression,linked,singer.consonants.get(),0,false},boundaries);
                    if (r.issue!=RecordedEnglishSyllable::Issue::ready)
                        return {I::mapping,n,j+r.phone,{Score::Issue::ok},C::ok,r.detail,ArpabetMora::Issue::ready,r.issue};
                    const auto gate=syllable.gate(0,note.velocity);
                    const auto& edges=gate.timing.edges;
                    const auto base=j;
                    for (unsigned k=1;k<edges.size();++k) {
                        while (j+1<base+p.symbols.size() && edges[k-1]>=boundaries[j+1-base]) ++j;
                        if (!syllable(0,gate,k-1,sounds.emplace_back())) return {I::recording,n,j};
                        sample(Route::mapped,edges[k-1],edges[k]);
                    }
                    j=base+unsigned(p.symbols.size())-1;
                    continue;
                }
                if (src.alphabet=="arpabet") {
                    if (!english(p.symbols[slot.first],0,count,Route::english)) return {I::missing,n,j};
                    continue;
                }
                const MelismaPlan::Note id{t.id,t.first};
                const auto glide=src.symbols.size()==2?glideFor(p.unit):Glide::none;
                if (singer.cv) {
                    auto& mora=next->moras.emplace_back();
                    const bool linked=pickup || first || (n && spans[n-1].end==t.first);
                    // The recorded aliases for を and ウォ may differ even
                    // when their projected IPA is identical. Only consult
                    // the spelling of this mora for kana-derived input.
                    const auto& kana=line.phrase.units[p.unit].kana;
                    const auto pin=pinned.find(p.unit);
                    const bool exact=pin!=pinned.end() &&
                        src.symbols==line.phrase.units[p.unit].render.syllables.front().symbols;
                    if (glide!=Glide::none) src.symbols.front()=cvHead(src.symbols.front(),glide);
                    auto lookup=[&](const std::string& head,const std::string& v) {
                        if (exact) return pin->second;
                        if (head=="w" && glide==Glide::labial) return (*singer.cv)(head,v,{"うぉ",{},"ja"});
                        if (head=="w" && v=="o" && kana.issue==KanaWord::Issue::ok &&
                            p.syllable<kana.units.size()) {
                            const auto& m=kana.units[p.syllable];
                            const auto& text=src.pronunciation?*src.pronunciation:src.text;
                            if (m.byteOffset<=text.size() && m.bytes>=6)
                                return (*singer.cv)(head,v,{text.substr(m.byteOffset,6),{},"ja"});
                        }
                        return (*singer.cv)(head,v,src);
                    };
                    const auto r=mora.prepare(src,id,hz,count,note.key,lookup,
                        {singer.approveMapping,singer.allowCompression,linked,nullptr,0,true});
                    if (r.issue==M::ready) {
                        const auto gate=mora.gate(0,note.velocity);
                        const auto& edges=gate.timing.edges;
                        for (unsigned k=1;k<edges.size();++k) {
                            if (!mora(0,gate,k-1,sounds.emplace_back())) return {I::recording,n,j};
                            sample(r.entry==VowelSpectrum::Entry::splice?Route::cv:Route::shaped,
                                   edges[k-1],edges[k],r.compressed);
                        }
                        continue;
                    }
                    if (r.issue!=M::missing) return {I::recording,n,j,{Score::Issue::ok},C::ok,r.issue};
                } else if (!singer.cv && singer.english && singer.approveMapping) {
                    if (glide!=Glide::none)
                        src.symbols.insert(src.symbols.begin()+1,glide==Glide::palatal?"j":"w");
                    const auto mapped=planArpabetMora(src,id,hz,count,true);
                    if (mapped.issue!=ArpabetMora::Issue::ready)
                        return {I::mapping,n,j,{Score::Issue::ok},C::ok,M::ready,mapped.issue};
                    for (unsigned k=0;k<mapped.tokens.size();++k)
                        if (!english(mapped.tokens[k],mapped.timing.edges[k],mapped.timing.edges[k+1],Route::mapped))
                            return {I::missing,n,j};
                    continue;
                }
                const auto& vowel=p.symbols.back();
                const auto& rows=singer.fallback;
                auto it=std::find_if(rows.begin(),rows.end(),[&](const auto& v){return v.ipa==vowel;});
                if (it==rows.end() || p.symbols.size()>2) return {I::missing,n,j};
                LiveVocalMixer::Source generated;
                generated.phone.hz=it->hz;
                generated.phone.glide=glide;
                if ((!pickup || j) && (p.symbols.size()==2 || vowel=="ɴ")) generated.phone.onset=p.symbols.front();
                emit(Route::formant,0,count,generated);
            }
        }
        if (phones.size()>65536) return {I::limit};
        for (unsigned i=0;i<phones.size();++i) {
            auto& phone=phones[i];
            if (phone.note>=prefix) continue; // no expression on a pre-beat pickup
            phone.delivery=in.notes[next->events[i].note].delivery;
            phone.replaceDelivery=i && phones[i-1].note==phone.note;
            if (!phone.delivery.fall.endMs && i+1<phones.size() && phones[i+1].note==phone.note)
                phone.delivery.fall={};
        }
        auto r=Score::planDelivery(ppq,in.tempos,phones,in.gestures);
        if (r.issue==Score::Issue::ok) {
            for (unsigned i=0;i<phones.size();++i) {
                const auto& e=next->events[i];
                if (e.placement==Placement::inside && e.first==spans[e.note].first) {
                    const auto accent=phones[i].delivery.accent;
                    const auto elapsed=phones[i].delivery.elapsedMs;
                    phones[i].delivery={};
                    phones[i].delivery.elapsedMs=elapsed;
                    phones[i].delivery.accent=accent;
                }
            }
        }
        Score cursor;
        if (r.issue==Score::Issue::ok) r=cursor.prepare(hz,ppq,phones,in.breaths,in.tempos);
        if (r.issue!=Score::Issue::ok) return {I::score,0,0,r};
        player=std::move(cursor);
        assets=std::move(next);
        return {I::ok};
    }
};
} // namespace ostf::singing
