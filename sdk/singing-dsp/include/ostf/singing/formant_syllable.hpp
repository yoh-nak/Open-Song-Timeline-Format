// SPDX-License-Identifier: MIT
#pragma once
#include "formant_instrument.hpp"
#include "vocal_phrase.hpp"

namespace ostf::singing {

// One prepared consonant followed by a sustainable vowel. All
// source coordinates are 48 kHz frames. Only the vowel enters the loop.
class FormantSyllable {
    friend class VocalStop;
    struct Band {
        double a=0,b=0,gain=0,last=0,prior=0;
        void set(double hz,double width,double level,double scale) {
            constexpr double pi=3.141592653589793;
            const double radius=std::exp(-pi*width/48000.);
            a=2*radius*std::cos(2*pi*hz*scale/48000.);
            b=radius*radius;
            gain=level*std::sqrt((1-b*b)/2);
        }
        double next(double excitation) {
            const double y=gain*excitation+a*last-b*prior;
            prior=last;
            last=y;
            return y;
        }
    };
    static double smooth(double x) {
        x=std::clamp(x,0.,1.);
        return x*x*(3-2*x);
    }

    std::vector<unsigned char> pcm;
    VocalSample view{};
    unsigned boundary=0;
    int nasalIndex=-1;
    FormantSyllable()=default;
    void write(unsigned i,double value) {
        const auto x=std::uint16_t(std::lround(32768.*std::clamp(value,-1.,32767./32768)));
        pcm[2*i]=x&255;
        pcm[2*i+1]=x>>8;
    }

    using Tract=FormantInstrument::Tract;
    static const Tract* closureFor(std::string_view phone) noexcept {
        // First four entries have a spectral dip. The last three are voiced stops.
        static constexpr Tract rows[]={
            {{255,900,2180},760,260,.91,.46,.46},
            {{280,1660,2620},1350,240,.86,.50,.40},
            {{420,1190,2920},1880,290,.66,.65,.29},
            {{470,1550,2600},1950,290,.35,.62,.52},
            {{300,880,2450},0,0,0,.16,.39},
            {{340,1650,2700},0,0,0,.16,.36},
            {{310,1750,2250},0,0,0,.16,.43}
        };
        static constexpr std::string_view phones[]={"m","n","l","\xc9\xbe","b","d","\xc9\xa1"};
        for (unsigned i=0;i<7;++i) if (phones[i]==phone) return &rows[i];
        return nullptr;
    }

    // Keep the oscillator phase locked to the first vowel sample. No separate
    // attack at the vowel boundary, even when the onset spans several cycles.
    void voiced(const Tract& tract,std::string_view phone,const FormantBank::Row& row,
                const FormantBank& bank,const VocalSample& base,unsigned period) {
        std::array<FormantInstrument::Tone,4> tables;
        std::array<VocalSample,5> views{};
        for (unsigned j=0;j<4;++j) {
            tables[j]=FormantInstrument::synthesize(row,base.root,bank.scale,bank.slope,&tract,j*.25);
            views[j]=base;
            views[j].pcm=tables[j].pcm.data();
        }
        views[4]=base;
        VocalSample burst{pcm.data(),boundary};
        const unsigned shift=(period-boundary%period)%period;
        for (unsigned i=0;i<boundary;++i) {
            const double t=double(i)/boundary;
            const double opening=smooth((t-tract.hold)/(1-tract.hold));
            const double x=opening*4;
            const unsigned j=std::min(3u,unsigned(x));
            const unsigned pos=(i+shift)%period;
            const double a=views[j].at(pos), b=views[j+1].at(pos);
            double level=tract.level;
            if (phone=="\xc9\xbe") level*=1-.91*smooth(1-std::abs(t-.42)/.19);
            if (!tract.depth) level+=.38*opening;
            const double closed=level*(a+(b-a)*(x-j))+burst.at(i);
            write(i,(closed+(base.at(pos)-closed)*opening)*smooth(double(i)/144.));
        }
    }

    // SDK _air_filter, _affricate_onset and _stop_onset adapted
    // to 48 kHz and the selected bank. A new noise state starts per gate.
    unsigned onset(std::string_view phone,const FormantBank::Row& row,double scale,
               std::uint32_t seed) {
        constexpr auto sh="\xc9\x95"; // ɕ
        Band tract[3],jet[2];
        tract[0].set(row.hz[0],300,.65,scale);
        tract[1].set(row.hz[1],440,.56,scale);
        tract[2].set(row.hz[2],580,.34,scale);
        double closure=0,drive=0,decay=0;
        if (phone=="t\xcd\xa1s") { closure=.20; phone="s"; }
        if (phone=="t\xcd\xa1\xc9\x95") { closure=.22; phone=sh; }
        if (phone==sh) {
            drive=.205;
            jet[0].set(4200,1250,.83,scale);
            jet[1].set(6500,2050,.47,scale);
        } else if (phone=="\xc3\xa7") { // ç
            drive=.165;
            jet[0].set(2950,1050,.75,scale);
            jet[1].set(4850,1950,.33,scale);
        } else if (phone=="\xc9\xb8") { // ɸ
            drive=.145;
            jet[0].set(1350,1300,.58,scale);
            jet[1].set(3200,3050,.36,scale);
        } else if (phone=="p") {
            closure=.18; decay=.066; jet[0].set(1050,1150,1,scale);
        } else if (phone=="t") {
            closure=.15; decay=.093; jet[0].set(5800,2050,1,scale);
        } else if (phone=="k") {
            closure=.22; decay=.115;
            jet[0].set(2550+.55*(row.hz[1]-1500),920,1,scale);
        } else if (phone=="b") {
            closure=.36; decay=.045; jet[0].set(1050,1150,1,scale);
        } else if (phone=="d") {
            closure=.33; decay=.055; jet[0].set(5800,2050,1,scale);
        } else if (phone=="\xc9\xa1") {
            closure=.39; decay=.075;
            jet[0].set(2550+.55*(row.hz[1]-1500),920,1,scale);
        } else if (phone!="s" && phone!="h") {
            throw std::invalid_argument("unsupported IPA onset: "+std::string(phone));
        }
        const bool voicedStop=closureFor(phone)!=nullptr;
        const auto closed=unsigned(std::round(closure*boundary));
        double last=0,older=0;
        for (unsigned i=closed;i<boundary;++i) {
            seed=1664525u*seed+1013904223u;
            const double noise=double(seed)/2147483648.-1;
            const double excitation=noise-older;
            const double time=double(i-closed)/(boundary-closed);
            const double breath=.16*std::tanh(tract[0].next(excitation)+
                                tract[1].next(excitation)+tract[2].next(excitation));
            double y=breath;
            if (decay) {
                const double age=double(i-closed)/boundary;
                const double burst=std::tanh(jet[0].next(excitation))*std::exp(-age/decay);
                y=std::min(1.,age/.02)*(voicedStop ? .16*burst+.19*breath : .26*burst+.58*breath);
            } else {
                if (phone=="s") y=.18*(noise-2*last+older)/std::sqrt(6.);
                if (drive) {
                    const double mix=.12+.65*smooth((time-.38)/.62);
                    y=(1-mix)*drive*std::tanh(jet[0].next(excitation)+jet[1].next(excitation))
                      +mix*breath;
                }
                if (closure) {
                    const double shade=.30*time*time;
                    y=smooth(time/.025)*(.88+.72*std::exp(-time/.075))*
                      ((1-shade)*y+shade*breath);
                } else y*=smooth(double(i)/96.);
            }
            write(i,y*smooth(double(boundary-1-i)/48.));
            older=last;
            last=noise;
        }
        return closed;
    }
public:
    FormantSyllable(const FormantSyllable&)=delete;
    FormantSyllable& operator=(const FormantSyllable&)=delete;

    // Worker only. One isolated voiced consonant without a vowel. The
    // affricate closure and burst precede the repeatable voiced section.
    static std::unique_ptr<FormantSyllable> prepareVoiced(const FormantInstrument& bank,
            unsigned key,std::string_view phone,std::uint32_t seed) {
        struct Shape { const char* ipa; std::array<int,3> hz; int center,width; double drive; };
        static constexpr Shape shapes[]={
            {"ð",{340,1600,2600},4500,3000,.038},
            {"dʒ",{320,1850,2700},3200,1450,.085},
            {"l",{380,1160,2850},0,0,0},
            {"ɹ",{420,1320,1680},0,0,0},
            {"v",{290,1050,2300},1650,1600,.048},
            {"w",{290,740,2200},0,0,0},
            {"j",{275,2240,3050},0,0,0},
            {"z",{325,1720,2600},5900,1900,.10},
            {"ʒ",{330,1880,2750},3150,1300,.075}
        };
        const Shape* shape=nullptr;
        for (const auto& row:shapes) if (phone==row.ipa) shape=&row;
        if (!shape || key<FormantInstrument::first || key>FormantInstrument::last)
            throw std::invalid_argument("unsupported voiced phone or key");
        const auto& source=bank.bank();
        const FormantBank::Row row{shape->ipa,shape->hz};
        auto tone=FormantInstrument::synthesize(row,key,source.scale,source.slope+
            (shape->drive?.42:.18),nullptr,1.,shape->drive?.51:.72);
        VocalSample base{tone.pcm.data(),tone.period,0,int(key)};
        const bool affricate=phone=="dʒ";
        const unsigned start=affricate?2400:480, blend=240, end=start+6*tone.period+blend;
        std::unique_ptr<FormantSyllable> out(new FormantSyllable);
        out->pcm.resize(2*(end+1440));
        out->view={out->pcm.data(),end+1440,0,int(key),false,start,end,blend,tone.correction};
        Band jet;
        if (shape->drive) jet.set(shape->center,shape->width,shape->drive,source.scale);
        double previous=0;
        for (unsigned i=0;i<end+1440;++i) {
            double voice=base.at(i%tone.period),air=0;
            if (shape->drive) {
                seed=1664525u*seed+1013904223u;
                const double noise=double(seed)/2147483648.-1;
                air=jet.next(noise-previous);
                previous=noise;
            }
            if (affricate && i<start) {
                voice*=.18+.82*smooth((double(i)-960)/1120);
                air*=smooth((double(i)-960)/48)*(1.+1.3*std::exp(-std::max(0.,double(i)-1008)/170));
            }
            out->write(i,(voice+air)*smooth(i/240.)*smooth((end+1439-i)/1439.));
        }
        return out;
    }

    // Worker only. Isolated IPA nasal, no following vowel and no pickup.
    // Own the loop so a prepared syllable can outlive the source bank.
    static std::unique_ptr<FormantSyllable> prepareNasal(const FormantInstrument& bank,
            unsigned key,std::string_view phone) {
        if (key<FormantInstrument::first || key>FormantInstrument::last)
            throw std::invalid_argument("key outside bank");
        if (phone!="m" && phone!="n" && phone!="ŋ")
            throw std::invalid_argument("unsupported isolated nasal");
        std::unique_ptr<FormantSyllable> result(new FormantSyllable);
        const auto index=key-FormantInstrument::first;
        if (phone=="n") {
            const auto* closed=closureFor(phone);
            const FormantBank::Row row{"n",closed->closed};
            auto tone=FormantInstrument::synthesize(row,key,bank.bank().scale,
                bank.bank().slope+.38,closed,0.,.67);
            result->pcm=std::move(tone.pcm);
        } else {
            result->pcm=bank.nasalTargets[phone=="m"?0:1][index].pcm;
        }
        // All three share the bank's period, pitch correction and release.
        VocalEvent base{};
        if (bank.midi(base,0,0x90,key,127,FormantInstrument::nasal)!=FormantInstrument::Result::ok ||
            result->pcm.size()!=2*base.sample.frames)
            throw std::invalid_argument("inconsistent nasal bank");
        result->view=base.sample;
        result->view.pcm=result->pcm.data();
        return result;
    }

    // Control thread. No implicit IPA splitting or guessed duration.
    static std::unique_ptr<FormantSyllable> prepare(const FormantInstrument& bank,
            unsigned key,std::string_view consonant,std::string_view vowel,
            unsigned frames,std::uint32_t seed) {
        if (frames<480 || frames>14400) throw std::invalid_argument("onset outside 10..300 ms");
        VocalEvent e{};
        if (key<36 || key>96) throw std::invalid_argument("key outside bank");
        if (vowel==FormantInstrument::nasal || bank.midi(e,0,0x90,key,127,vowel)!=FormantInstrument::Result::ok)
            throw std::invalid_argument("unsupported IPA vowel: "+std::string(vowel));
        const auto& rows=bank.bank().vowels;
        const auto row=std::find_if(rows.begin(),rows.end(),[&](const auto& r){return r.ipa==vowel;});
        const auto& base=e.sample;
        const unsigned period=base.loopEnd-base.blend;
        const unsigned prefix=frames+period;
        std::unique_ptr<FormantSyllable> result(new FormantSyllable);
        result->boundary=frames;
        if (consonant=="p" || consonant=="b" || consonant=="m") result->nasalIndex=0;
        if (consonant=="k" || consonant=="\xc9\xa1") result->nasalIndex=1;
        result->pcm.resize(2*(prefix+base.frames));
        const auto* tract=closureFor(consonant);
        if (!tract || !tract->depth) result->onset(consonant,*row,bank.bank().scale,seed);
        if (tract) result->voiced(*tract,consonant,*row,bank.bank(),base,period);
        // An extra vowel cycle keeps the 5 ms attack out of the sustain loop.
        for (unsigned i=0;i<period;++i)
            result->write(frames+i,base.at(i)*(tract ? 1. : smooth(double(i)/240.)));
        std::memcpy(result->pcm.data()+2*prefix,base.pcm,2*base.frames);
        result->view=base;
        result->view.pcm=result->pcm.data();
        result->view.frames+=prefix;
        result->view.loopStart+=prefix;
        result->view.loopEnd+=prefix;
        return result;
    }
    // Worker only. Call on the prepared following CV with a fresh neutral
    // event. Supply resolved kana only in the absence of explicit phonetics.
    // A successful no-op preserves the neutral articulation.
    bool linkNasal(const FormantInstrument& bank,std::string_view reading,
                   VocalSyllable& left,const VocalSyllable& next,unsigned hz,
                   const VocalBendPoint* bends=nullptr,std::size_t count=0) const noexcept {
        auto& on=left.on;
        VocalEvent neutral{};
        if (bank.midi(neutral,0,0x90,on.key,127,FormantInstrument::nasal)
                !=FormantInstrument::Result::ok ||
            on.sample.pcm!=neutral.sample.pcm || on.action!=VocalAction::on ||
            on.elapsed || on.targetLoop.pcm || left.sourceVowel || left.target>=left.off ||
            next.on.sample.pcm!=view.pcm || next.sourceVowel!=boundary) return false;
        if (reading==FormantInstrument::nasal) return true;
        if (reading!="\xe3\x82\x93" && reading!="\xe3\x83\xb3") return false; // ん, ン
        if (nasalIndex<0 || left.off!=next.target || on.channel!=next.on.channel) return true;
        VocalPlayer planner;
        std::uint64_t attack;
        if (!planner.reset(hz) ||
            !planner.planBentAttack(attack,next.on,boundary,next.target,0,bends,count) ||
            attack<=left.target || attack-left.target>60ULL*hz) return false;
        const unsigned span=unsigned(attack-left.target);
        const unsigned length=std::min(span/3,hz*80/1000);
        if (length<2) return true;
        const auto& tone=bank.nasalTargets[nasalIndex][on.key-FormantInstrument::first];
        on.targetLoop=neutral.sample;
        on.targetLoop.pcm=tone.pcm.data();
        on.delayFrames=span-length;
        on.blendFrames=length;
        return true;
    }
    unsigned vowelFrame() const noexcept { return boundary; }
    VocalSample sample() const noexcept { return view; }
};

// One host-confirmed lyric unit. Do not infer ties from equal text or pitch.
// Optional following CV must be the actual prepared syllable at first+count.
struct NasalRun {
    std::size_t first,count;
    std::string_view reading; // ん, ン or explicit IPA U+0274
    const FormantSyllable* following=nullptr;
    bool useKeyTables=false; // opt in to a separate spectrum per MIDI key
};

// Worker only. By default transpose the first loop. With useKeyTables,
// switch phase-aligned tables while keeping a single articulation clock.
// The host retains the original note identities and input arrays.
inline bool prepareNasalTies(VocalPhrase& phrase,unsigned hz,const FormantInstrument& bank,
                             const VocalPart& part,const NasalRun* runs,std::size_t count) {
    VocalPlayer clock;
    if (!clock.reset(hz) || !part.notes || !part.count || part.count>1024 ||
        !runs || !count || count>part.count || part.changes>2048 ||
        (part.changes && !part.bends)) return false;
    // Validate every original gate, including IDs which will disappear in the
    // playback copy. A pickup must not consume an entire continuation.
    std::vector<std::uint64_t> attacks(part.count);
    for (std::size_t i=0;i<part.count;++i) {
        const auto& n=part.notes[i];
        if (n.on.channel!=part.notes[0].on.channel || n.on.noteId<0 ||
            !n.on.sample.blend || n.target>=n.off ||
            !clock.planBentAttack(attacks[i],n.on,n.sourceVowel,n.target,0,part.bends,part.changes) ||
            (i && (n.target<part.notes[i-1].off || attacks[i]<=part.notes[i-1].target)))
            return false;
        for (std::size_t j=0;j<i;++j)
            if (part.notes[j].on.noteId==n.on.noteId) return false;
    }
    std::vector<VocalSyllable> notes;
    std::vector<VocalBendPoint> shifts;
    std::size_t cursor=0;
    for (std::size_t r=0;r<count;++r) {
        const auto& run=runs[r];
        if (run.first<cursor || run.first>=part.count || run.count<2 ||
            run.count>part.count-run.first ||
            (run.reading!="\xe3\x82\x93" && run.reading!="\xe3\x83\xb3" &&
             run.reading!="\xc9\xb4")) return false;
        const auto end=run.first+run.count;
        notes.insert(notes.end(),part.notes+cursor,part.notes+run.first);
        auto held=part.notes[run.first];
        int offset=0;
        for (auto i=run.first;i<end;++i) {
            const auto& n=part.notes[i];
            VocalEvent expected{};
            if (bank.midi(expected,0,0x90,n.on.key,127,"\xc9\xb4")!=FormantInstrument::Result::ok ||
                n.on.sample.pcm!=expected.sample.pcm || n.on.sample.frames!=expected.sample.frames ||
                n.on.sample.root!=expected.sample.root || n.on.sample.rootOffset!=expected.sample.rootOffset ||
                n.on.sample.loopEnd!=expected.sample.loopEnd || n.on.sample.blend!=expected.sample.blend ||
                n.on.sample.loopStart || n.on.sample.includesAir || n.on.elapsed || n.sourceVowel ||
                n.on.targetLoop.pcm || n.on.currentCycles || n.on.value!=held.on.value ||
                (i>run.first && n.target!=part.notes[i-1].off)) return false;
            const int delta=n.on.key-held.on.key;
            if (!run.useKeyTables && offset!=delta) shifts.push_back({n.target,float(delta)});
            offset=delta;
            held.off=n.off;
        }
        if (run.useKeyTables) {
            if (run.following && end==part.count) return false;
            const auto cycles=[](int key) {
                return unsigned(std::ceil(440*std::exp2((key-69)/12.)*.04));
            };
            // Reuse the whole run's timing for every key's nasal target.
            for (auto i=run.first;i<end;) {
                auto segment=part.notes[i];
                auto j=i+1;
                while (j<end && part.notes[j].on.key==segment.on.key) ++j;
                auto& on=segment.on;
                if (i!=run.first) {
                    on.previousCycles=cycles(part.notes[i-1].on.key);
                    on.currentCycles=cycles(on.key);
                }
                if (run.following) {
                    segment.target=held.target;
                    segment.off=held.off;
                    if (!run.following->linkNasal(bank,run.reading,segment,part.notes[end],
                                                   hz,part.bends,part.changes)) return false;
                    segment.target=part.notes[i].target;
                    if (on.blendFrames) {
                        const auto elapsed=segment.target-held.target;
                        if (elapsed>=on.delayFrames+on.blendFrames) return false;
                        if (elapsed>on.delayFrames) {
                            on.blendElapsed=unsigned(elapsed-on.delayFrames);
                            on.delayFrames=0;
                        } else on.delayFrames-=unsigned(elapsed);
                    }
                }
                segment.off=part.notes[j-1].off;
                notes.push_back(segment);
                i=j;
            }
            cursor=end;
            continue;
        }
        if (end<part.count && offset) shifts.push_back({attacks[end],0});
        if (run.following && (end==part.count ||
            !run.following->linkNasal(bank,run.reading,held,part.notes[end],hz,
                                      part.bends,part.changes))) return false;
        notes.push_back(held);
        cursor=end;
    }
    notes.insert(notes.end(),part.notes+cursor,part.notes+part.count);
    return phrase.prepareWithPitchOffsets(hz,notes.data(),notes.size(),part.bends,part.changes,
                                          shifts.data(),shifts.size());
}
} // namespace ostf::singing
