// SPDX-License-Identifier: MIT
#include "live_formants.h"
#include "formant_lyric.hpp"
#include "bank_note.hpp"
#include "../../../../sdk/singing-dsp/include/ostf/singing/vocal_stop.hpp"
#include "../../../../sdk/singing-dsp/include/ostf/singing/vocal_polyphony.hpp"
#include <cstring>
#include <type_traits>

namespace {
using namespace ostf_example;
const char* features[]={CLAP_PLUGIN_FEATURE_INSTRUMENT,CLAP_PLUGIN_FEATURE_MONO,nullptr};
const clap_plugin_descriptor_t descriptor={
    CLAP_VERSION,"org.ostf.example.live-formants","OSTF Live Formants","OSTF examples",
    "","","","0.94.0","Held-note articulation, saved singer requirements and host seek checkpoints",features
};
struct Unit {
    PreparedLyric sound;
    uint32_t seed,gate48;
    std::unique_ptr<BankNote> recording{};
    int32_t entryCents=0;
    uint32_t entry48=0, recordedVowel=0;
    bool atVowel=false;
    VocalPitchCurve curve{};
    ostf::singing::VocalAccent accent{};
    std::unique_ptr<ostf::singing::VowelSpectrum> spectrum{};
    bool scaleCurve=false,scaleAccent=false;
    ostf::singing::VocalStress stress{};
    ostf::singing::VocalFricative fricative{};
    uint32_t frictionBegin=0,frictionEnd=0;
    std::unique_ptr<ostf::singing::VocalStop> stop{};
    uint32_t stopBegin=0,stopEnd=0;
    bool unvoiced=false;
    std::string isolated{};
    bool voicedBinding=false,stressJoin=false;
    bool layered=false;
    uint32_t accentElapsed=0;
    struct Level {
        std::shared_ptr<const ostf::singing::VocalLevelCurve> curve{};
        uint32_t rate=0,end=0,elapsed=0;
    } level{};
    uint32_t runRate=0,runCount=0;
    ostf_live_transition_t step{};
    uint32_t bindIsolated(const FormantInstrument& bank,std::string_view phone,bool voiced=false) {
        if (recording || stop || !isolated.empty() || sound.source!=PreparedLyric::Source::explicitPhones ||
            !sound.onset.empty() || sound.nucleus!="ɴ" || sound.vowelFrame) return OSTF_LIVE_ARGUMENT;
        if (!voiced && phone!="m" && phone!="n" && phone!="ŋ") return OSTF_LIVE_ONSET;
        using S=ostf::singing::FormantSyllable;
        auto next=voiced?S::prepareVoiced(bank,sound.on.key,phone,seed):S::prepareNasal(bank,sound.on.key,phone);
        voicedBinding=voiced;
        isolated=phone;
        sound.on.sample=next->sample();
        sound.cv=std::move(next);
        return OSTF_LIVE_OK;
    }
    uint32_t synthesizeStop(const FormantInstrument& bank,unsigned frames,bool noise=false) {
        using Stop=ostf::singing::VocalStop;
        auto next=std::make_unique<Stop>();
        auto& on=sound.on;
        auto status=noise?next->synthesizeUnvoiced(bank,sound.onset,sound.nucleus,on.key,frames,seed):
                          next->synthesize(bank,sound.onset,sound.nucleus,on.key,frames,seed);
        if (status==Stop::Issue::phone) return OSTF_LIVE_ONSET;
        if (status==Stop::Issue::context) return OSTF_LIVE_NUCLEUS;
        if (status!=Stop::Issue::applied) return OSTF_LIVE_TIMING;
        on.sample=next->sample();
        on.overlap=sound.vowelFrame=0;
        unvoiced=noise;
        stop=std::move(next);
        return OSTF_LIVE_OK;
    }
    void configureAttack(VocalEvent& event,unsigned hz) const noexcept {
        if (!layered) event.accent=accent;
        event.scaleCurve=scaleCurve;
        event.scaleAccent=!layered && scaleAccent;
        if (curve.rate) event.curve=&curve;
        if (entry48) {
            event.entryCents=entryCents;
            if (atVowel) event.entrySource=recording ? recordedVowel : sound.vowelFrame;
            event.glideFrames=std::max(1u,unsigned((uint64_t(entry48)*hz+24000)/48000));
        }
    }
    VocalEvent attack() const noexcept {
        auto event=sound.on;
        event.stress=stress;
        event.spectrum=spectrum.get();
        event.curveSource=recording ? recordedVowel : sound.vowelFrame;
        return event;
    }
};
using Lines=std::array<std::vector<Unit>,16>;
// The player borrows bank PCM. No pointer is exported and the slots are
// invalidated before deactivation permits any bank or lyric replacement.
static_assert(std::is_trivially_copyable_v<VocalPlayer>);
static_assert(std::is_trivially_copyable_v<ostf::singing::VocalPolyphony>);
using Owners=std::array<std::array<uint8_t,128>,16>;
// Pending transitions are independent of the channel's next lyric row.
// Reserve a whole group on note-on. Automatic events use only their
// private cursor, even when another key starts on the same channel.
struct Run : ostf::singing::VocalMidiRun {
    unsigned channel=0,next=0;
    bool consume(const std::vector<Unit>& line) noexcept {
        ++next;
        return advance(next,next<end?line[next].step.delay:0);
    }
};
struct Runs : std::array<Run,16> {
    Run* find(unsigned channel,unsigned key) noexcept {
        for (auto& r:*this)
            if (r.pending() && r.channel==channel && r.key==key) return &r;
        return nullptr;
    }
    Run* available() noexcept {
        for (auto& r:*this) if (!r.pending()) return &r;
        return nullptr;
    }
    void release(unsigned channel,unsigned key) noexcept {
        if (auto* r=find(channel,key)) *r={};
    }
};
using Selections=std::array<ostf::singing::VocalKeyChoices::Selection,16>;
struct Checkpoint {
    Selections selected{};
    Runs runs{};
    VocalPlayer player;
    ostf::singing::VocalPolyphony voices;
    ostf_live_position_t position{};
    Owners heldProgram{},heldVelocity{};
    uint64_t generation=0,revision=0;
    int64_t frame=0;
};
struct Identity {
    std::string singer,version,bank,edition;
    ostf_live_identity_t view() const noexcept {
        return {singer.c_str(),version.c_str(),bank.c_str(),edition.c_str()};
    }
    static Identity copy(const ostf_live_identity_t& id) {
        return {id.singer,id.singer_version,id.bank,id.bank_version};
    }
};
struct Requirement {
    Identity expected;
    uint32_t kind=0;
};
// Rebuild at the actual key. A sampled CV cannot be retuned by changing
// the MIDI number without also changing its pitch and consonant timing.
bool rebuild(std::vector<Unit>& rows,const FormantInstrument& bank,const Unit& unit,
             unsigned channel,unsigned key) {
    const auto& old=unit.sound;
    auto next=prepareLyric(bank,old.input,channel,key,127,unit.stop?480u:old.vowelFrame,unit.seed);
    if (next.issue!=LyricIssue::none) return false;
    rows.push_back({std::move(next),unit.seed,unit.gate48,{},unit.entryCents,unit.entry48,0,unit.atVowel,unit.curve,unit.accent,{},unit.scaleCurve,unit.scaleAccent,unit.stress});
    rows.back().runRate=unit.runRate;
    rows.back().runCount=unit.runCount;
    rows.back().step=unit.step;
    rows.back().level=unit.level;
    rows.back().stressJoin=unit.stressJoin;
    rows.back().layered=unit.layered;
    rows.back().accentElapsed=unit.accentElapsed;
    if (!unit.isolated.empty() && rows.back().bindIsolated(bank,unit.isolated,unit.voicedBinding)) return false;
    if (unit.stop && rows.back().synthesizeStop(bank,old.on.sample.frames,unit.unvoiced)) return false;
    return true;
}
struct Voice {
    Selections selected{};
    Runs runs{};
    std::array<ostf::singing::VocalWheel,16> wheels{};
    std::array<Checkpoint,OSTF_LIVE_SEEK_SLOTS> checkpoints{};
    uint64_t generation=0;
    Lines lines,alternate;
    struct Range {
        uint32_t low=0,high=0;
        std::vector<Unit> rows[2];
        bool indexed=false;
        unsigned choices=0;
        ostf::singing::VocalKeyChoices alternatives{};
        ostf::singing::VocalKeyMap map[2];
        bool accepts(unsigned key) const noexcept { return !low || (low<=key && key<=high); }
    };
    std::array<Range,16> keyboard{};
    const Unit& played(unsigned ch,unsigned program,unsigned key,unsigned row) const noexcept {
        const auto& line=(program?alternate:lines)[ch];
        const auto& range=keyboard[ch];
        return range.low?range.rows[program][(key-range.low)*line.size()+row]:line[row];
    }
    bool prepareKeys() noexcept {
        try {
            size_t remaining=1024;
            for (unsigned ch=0;ch<16;++ch) {
                auto& range=keyboard[ch];
                if (range.indexed) {
                    if (range.low || lines[ch].empty()) return false;
                    range.alternatives={};
                    for (unsigned j=0;j<2;++j) {
                        auto& table=range.map[j];
                        table={};
                        const auto& line=(j?alternate:lines)[ch];
                        unsigned row=0;
                        while (row<line.size()) {
                            const auto& head=line[row];
                            const unsigned count=head.runCount?head.runCount:1;
                            if ((head.runRate && !head.runCount) || head.stressJoin ||
                                (head.layered && !head.accent.rate) || count>line.size()-row) return false;
                            if (range.choices) {
                                if (j) {
                                    if (lines[ch][row].runCount!=head.runCount ||
                                        range.alternatives.keyAt(row)!=unsigned(head.sound.on.key)) return false;
                                } else if (!range.alternatives.append(head.sound.on.key,count)) return false;
                            } else if (!table.append(head.sound.on.key,count)) return false;
                            row+=count;
                        }
                    }
                    continue;
                }
                if (!range.low) continue;
                if (lines[ch].empty()) return false;
                for (unsigned j=0;j<2;++j) {
                    const auto& line=(j?alternate:lines)[ch];
                    if (line.empty()) continue;
                    const auto& instrument=j?alternateBank[ch]:bank;
                    const auto keys=range.high-range.low+1;
                    if (!instrument || line.size()>remaining/keys) return false;
                    remaining-=keys*line.size();
                    auto& rows=range.rows[j];
                    rows.clear();
                    rows.reserve(keys*line.size());
                    for (unsigned key=range.low;key<=range.high;++key)
                        for (const auto& u:line)
                            if (u.recording || !rebuild(rows,*instrument,u,ch+1,key)) return false;
                }
            }
            return true;
        } catch (...) { return false; }
    }
    void clearKeys() noexcept {
        for (auto& range:keyboard)
            for (auto& rows:range.rows) rows.clear();
    }

    std::array<std::array<Identity,2>,16> recordings{};
    std::array<std::array<Requirement,2>,16> requirements{};
    struct Air {
        Air()=default;
        Air(const Air&)=delete;
        Air& operator=(const Air&)=delete;
        Air(Air&&) noexcept=default;
        Air& operator=(Air&&) noexcept=default;
        std::vector<uint8_t> packet;
        VocalSample sample{};
    };
    using Pair=std::array<Air,2>;
    struct BreathBank {
        std::array<Pair,2> programs{};
        bool strict=false;
    };
    std::array<BreathBank,16> air{};
    uint16_t carryAir=0;
    std::array<uint32_t,16> missing{};
    std::array<std::unique_ptr<FormantInstrument>,16> alternateBank;
    std::array<uint32_t,16> program{},rejected{};
    Owners heldProgram{},heldVelocity{};
    bool poly=false,replaceFirst=false;
    uint32_t replacedKeys=0,replacedChannel=0,replacedKey=0;
    uint32_t rejectedKeys=0;
    bool resetPlayer(unsigned rate) noexcept {
        rejectedKeys=replacedKeys=replacedChannel=replacedKey=0;
        return poly?voices.reset(rate):player.reset(rate);
    }
    std::array<bool,16> articulation{},closure{};
    std::array<uint32_t,16> closed{},refused{};
    std::array<uint32_t,16> glide48{};
    struct Phrasing { uint32_t gap,shortGate,shortGap,divisor; };
    std::array<Phrasing,16> phrasing{};
    void glide(VocalEvent& event,unsigned ch,uint32_t gate=0) const noexcept {
        if (!glide48[ch] || event.action!=VocalAction::on || !event.value || !event.sample.blend) return;
        const auto& rule=phrasing[ch];
        const auto gap=gate && gate<=rule.shortGate ? rule.shortGap : rule.gap;
        event.releaseGap=gap*unsigned(hz)/48000;
        const uint64_t divisor=gate && rule.divisor ? rule.divisor : 1;
        const uint64_t limit=glide48[ch]*divisor;
        const uint64_t ticks=gate && rule.divisor ? std::min<uint64_t>(gate,limit) : limit;
        event.glideFrames=std::max(1u,unsigned((ticks*unsigned(hz)+24000*divisor)/(48000*divisor)));
    }
    std::array<uint32_t,16> continued{},denied{};
    void clearPhones() noexcept { selected={}; runs={}; heldProgram={}; heldVelocity={}; continued={}; denied={}; closed={}; refused={}; }
    std::array<ostf_live_progress_t,16> progress{};
    clap_plugin_t plugin{};
    const clap_host_t* host=nullptr;
    const clap_host_state_t* hostState=nullptr;
    void dirty() const noexcept {
        if (hostState && hostState->mark_dirty) hostState->mark_dirty(host);
    }
    std::unique_ptr<FormantInstrument> bank;
    std::array<std::string,16> ipa;
    VocalPlayer player;
    ostf::singing::VocalPolyphony voices;
    std::array<VocalEvent,4096> events;
    unsigned hz=0,limit=0,outside=0;
};
Voice& voice(const clap_plugin_t* p) { return *static_cast<Voice*>(p->plugin_data); }

void applyPosition(Voice& v,const ostf_live_position_t& pos) noexcept {
    v.progress={};
    v.clearPhones();
    v.missing={};
    v.outside=0;
    v.rejected={};
    for (unsigned i=0;i<16;++i) {
        v.program[i]=pos.program[i];
        v.progress[i].next=pos.next[i];
    }
}

const ostf_live_seek_t seekApi={
    [](const clap_plugin_t* p,const ostf_live_position_t* pos) {
        auto& v=voice(p);
        if (!v.hz || !pos) return false;
        for (unsigned i=0;i<16;++i) {
            if (pos->next[i]>v.lines[i].size() || pos->program[i]>1 ||
                (pos->program[i] && v.alternate[i].empty())) return false;
        }
        v.resetPlayer(v.hz);
        applyPosition(v,*pos);
        return true;
    },
    [](const clap_plugin_t* p,uint32_t slot,uint64_t revision,int64_t frame,
       ostf_live_checkpoint_t* token) {
        auto& v=voice(p);
        if (!v.hz || !token || slot>=v.checkpoints.size() || v.generation==UINT64_MAX) return false;
        auto& c=v.checkpoints[slot];
        if (v.poly) c.voices=v.voices; else c.player=v.player;
        c.selected=v.selected;
        c.runs=v.runs;
        c.heldProgram=v.heldProgram;
        c.heldVelocity=v.heldVelocity;
        for (unsigned i=0;i<16;++i) {
            c.position.next[i]=v.progress[i].next;
            c.position.program[i]=v.program[i];
        }
        c.revision=revision;
        c.frame=frame;
        c.generation=++v.generation;
        *token={p,c.generation,slot};
        return true;
    },
    [](const clap_plugin_t* p,const ostf_live_checkpoint_t* token,uint64_t revision,int64_t frame) {
        auto& v=voice(p);
        if (!v.hz || !token || token->owner!=p || !token->generation ||
            token->slot>=v.checkpoints.size()) return false;
        const auto& c=v.checkpoints[token->slot];
        if (token->generation!=c.generation || revision!=c.revision || frame!=c.frame) return false;
        if (v.poly) v.voices=c.voices; else v.player=c.player;
        applyPosition(v,c.position);
        v.selected=c.selected;
        v.runs=c.runs;
        v.heldProgram=c.heldProgram;
        v.heldVelocity=c.heldVelocity;
        return true;
    }};

std::unique_ptr<FormantInstrument> makeBank(const ostf_live_bank_t* in,
                                            std::array<std::string,16>& names) {
    if (!in || !in->singer || !in->singer_version || !in->bank || !in->bank_version ||
    !in->rows || in->count<5 || in->count>9) return nullptr;
    FormantBank spec{in->singer,in->singer_version,in->bank,in->bank_version,{},in->scale,in->slope};
    for (unsigned i=0;i<in->count;++i) {
        const auto& row=in->rows[i];
        if (!row.ipa) return nullptr;
        spec.vowels.push_back({row.ipa,{row.hz[0],row.hz[1],row.hz[2]}});
    }
    auto bank=FormantInstrument::prepare(spec);
    for (unsigned i=0;i<16;++i) {
        VocalEvent probe{};
        if (!in->ipa[i] || bank->midi(probe,0,0x90+i,60,100,in->ipa[i])!=FormantInstrument::Result::ok)
            return nullptr;
        names[i]=in->ipa[i];
    }
    return bank;
}
bool CLAP_ABI selectBank(const clap_plugin_t* p,const ostf_live_bank_t* in) noexcept {
    auto& v=voice(p);
    if (v.hz) return false;
    try {
        std::array<std::string,16> names;
        auto bank=makeBank(in,names);
        if (!bank) return false;
        // Rebuild against the candidate before invalidating any borrowed samples.
        Lines refreshed;
        for (unsigned i=0;i<16;++i) for (const auto& unit:v.lines[i]) {
            if (unit.recording) continue;
            if (!rebuild(refreshed[i],*bank,unit,i+1,unit.sound.on.key)) return false;
        }
        for (unsigned i=0;i<16;++i)
            if (!refreshed[i].empty()) v.lines[i].swap(refreshed[i]);
        for (unsigned i=0;i<16;++i)
            if (v.air[i].strict && (v.lines[i].empty() || !v.lines[i].front().recording))
                v.air[i].programs[0]={};
        v.bank=std::move(bank);
        v.ipa.swap(names);
        return true;
    } catch (...) {return false;}
}

uint32_t issueCode(LyricIssue issue) {
    switch (issue) {
    case LyricIssue::none: return OSTF_LIVE_OK;
    case LyricIssue::unsupportedLanguage: return OSTF_LIVE_LANGUAGE;
    case LyricIssue::unsupportedReading: return OSTF_LIVE_READING;
    case LyricIssue::unsupportedAlphabet:
    case LyricIssue::invalidSequence: return OSTF_LIVE_SEQUENCE;
    case LyricIssue::unsupportedOnset: return OSTF_LIVE_ONSET;
    case LyricIssue::unsupportedNucleus: return OSTF_LIVE_NUCLEUS;
    case LyricIssue::missingBankPhone: return OSTF_LIVE_MISSING;
    case LyricIssue::invalidTiming: return OSTF_LIVE_TIMING;
    case LyricIssue::invalidNote: return OSTF_LIVE_KEY;
    }
    return OSTF_LIVE_INTERNAL;
}
bool sameField(const char* a,const char* b) {
    return a && *a && b && !std::strcmp(a,b);
}
uint32_t matchVoice(const Voice& v,uint32_t ch,uint32_t program,uint32_t kind,
                    const ostf_live_identity_t* expected) noexcept {
    if (v.hz) return OSTF_VOICE_ACTIVE;
    if (!ch || ch>16 || program>1 || (kind!=OSTF_VOICE_SYNTH && kind!=OSTF_VOICE_RECORDED) ||
        !expected || !expected->singer || !*expected->singer ||
        !expected->singer_version || !*expected->singer_version ||
        !expected->bank || !*expected->bank || !expected->bank_version || !*expected->bank_version)
        return OSTF_VOICE_ARGUMENT;
    const auto index=ch-1;
    const auto& line=(program?v.alternate:v.lines)[index];
    if (program && line.empty()) return OSTF_VOICE_ABSENT;
    const bool recorded=!line.empty() && line.front().recording;
    ostf_live_identity_t actual{};
    if (recorded) actual=v.recordings[index][program].view();
    else {
        const auto& instrument=program?v.alternateBank[index]:v.bank;
        if (!instrument) return OSTF_VOICE_ABSENT;
        const auto& bank=instrument->bank();
        actual={bank.singer.c_str(),bank.singerVersion.c_str(),bank.bank.c_str(),bank.bankVersion.c_str()};
    }
    uint32_t mask=0;
    if (kind!=(recorded?OSTF_VOICE_RECORDED:OSTF_VOICE_SYNTH)) mask|=OSTF_VOICE_KIND;
    if (!sameField(expected->singer,actual.singer)) mask|=OSTF_VOICE_SINGER;
    if (!sameField(expected->singer_version,actual.singer_version)) mask|=OSTF_VOICE_SINGER_VERSION;
    if (!sameField(expected->bank,actual.bank)) mask|=OSTF_VOICE_BANK;
    if (!sameField(expected->bank_version,actual.bank_version)) mask|=OSTF_VOICE_BANK_VERSION;
    return mask;
}
const ostf_live_voice_match_t voiceMatch={
    [](const clap_plugin_t* p,uint32_t ch,uint32_t program,uint32_t kind,const ostf_live_identity_t* id) {
        return matchVoice(voice(p),ch,program,kind,id);
    },
    [](const clap_plugin_t* p,uint32_t ch,uint32_t program,uint32_t kind,const ostf_live_identity_t* id)->uint32_t {
        auto& v=voice(p);
        const auto issue=matchVoice(v,ch,program,kind,id);
        if (issue) return issue;
        try {
            v.requirements[ch-1][program]={Identity::copy(*id),kind};
            v.dirty();
            return 0;
        } catch (...) {return OSTF_VOICE_INTERNAL;}
    },
    [](const clap_plugin_t* p,uint32_t ch,uint32_t program) {
        auto& v=voice(p);
        if (v.hz || !ch || ch>16 || program>1) return false;
        if (!v.requirements[ch-1][program].kind) return true;
        v.requirements[ch-1][program]={};
        v.dirty();
        return true;
    }
};
// Compare only immutable resource inputs. Timing of synthesized phones is
// intentionally variable across tempo revisions. No C++ object crosses the ABI.
const ostf_live_resources_t resourcesApi={
    [](const clap_plugin_t* p,void* context,ostf_live_receive_t receive) {
        const auto& v=voice(p);
        if (!v.hz || !receive) return false;
        for (unsigned i=0;i<16;++i) for (unsigned j=0;j<2;++j) {
            const auto& line=(j?v.alternate:v.lines)[i];
            const bool recorded=!line.empty() && line.front().recording;
            const auto& bank=j?v.alternateBank[i]:v.bank;
            const auto& air=v.air[i];
            uint32_t row=UINT32_MAX;
            auto send=[&](unsigned field,const void* data,size_t n) {
                return n<=UINT32_MAX && receive(context,i+1,j,row,field,n?data:nullptr,uint32_t(n));
            };
            auto text=[&](unsigned field,const std::string& value) {
                return send(field,value.data(),value.size());
            };
            const uint8_t kind=recorded?OSTF_VOICE_RECORDED:(bank?OSTF_VOICE_SYNTH:0);
            if (!send(OSTF_RESOURCE_ID,&kind,1)) return false;
            if (!j && (v.wheels[i].symmetric || v.wheels[i].range!=2)) {
                const double policy[]={v.wheels[i].range,v.wheels[i].symmetric?1.:0.};
                if (!text(OSTF_RESOURCE_BANK,"wheel/1") ||
                    !send(OSTF_RESOURCE_BANK,policy,sizeof policy)) return false;
            }
            if (recorded) {
                const auto& id=v.recordings[i][j];
                for (auto* x:{&id.singer,&id.version,&id.bank,&id.edition})
                    if (!text(OSTF_RESOURCE_ID,*x)) return false;
            } else if (bank) {
                const auto& spec=bank->bank();
                for (auto* x:{&spec.singer,&spec.singerVersion,&spec.bank,&spec.bankVersion})
                    if (!text(OSTF_RESOURCE_ID,*x)) return false;
                const double controls[]={spec.scale,spec.slope};
                if (!send(OSTF_RESOURCE_BANK,controls,sizeof controls)) return false;
                for (const auto& vowel:spec.vowels) {
                    const int32_t hz[]={vowel.hz[0],vowel.hz[1],vowel.hz[2]};
                    if (!text(OSTF_RESOURCE_BANK,vowel.ipa) ||
                        !send(OSTF_RESOURCE_BANK,hz,sizeof hz)) return false;
                }
                if (!j && !text(OSTF_RESOURCE_BANK,v.ipa[i])) return false;
            }
            // An extra field only in chord mode keeps single-line snapshots identical.
            if (v.poly && !text(OSTF_RESOURCE_BANK,"polyphony/1")) return false;
            if (v.keyboard[i].choices &&
                !text(OSTF_RESOURCE_BANK,v.keyboard[i].choices==4?"key-choices/4":
                      v.keyboard[i].choices==3?"key-choices/3":v.keyboard[i].choices==2?"key-choices/2":"key-choices/1")) return false;
            if (v.keyboard[i].indexed && !text(OSTF_RESOURCE_BANK,"key-map/1")) return false;
            if (v.keyboard[i].low) {
                const uint32_t keys[]={v.keyboard[i].low,v.keyboard[i].high};
                if (!text(OSTF_RESOURCE_BANK,"keyboard/1") || !send(OSTF_RESOURCE_BANK,keys,sizeof keys)) return false;
            }
            if (v.replaceFirst && !text(OSTF_RESOURCE_BANK,"replace-first/2")) return false;
            if ((v.carryAir&(1u<<i)) && !text(OSTF_RESOURCE_BANK,"breath-carry/1")) return false;
            const uint8_t strict=air.strict;
            if (!send(OSTF_RESOURCE_BANK,&strict,1)) return false;
            for (unsigned side=0;side<2;++side) {
                const auto& packet=air.programs[j][side].packet;
                if (!send(side?OSTF_RESOURCE_EXHALE:OSTF_RESOURCE_INHALE,
                          packet.data(),packet.size())) return false;
            }
            for (row=0;row<line.size();++row) {
                const auto& unit=line[row];
                const auto& s=unit.sound;
                const uint32_t meta[]={uint32_t(s.on.key),unit.seed};
                if (!send(OSTF_RESOURCE_PHONE,meta,sizeof meta) ||
                    !text(OSTF_RESOURCE_PHONE,s.input.language) ||
                    !text(OSTF_RESOURCE_PHONE,s.onset) || !text(OSTF_RESOURCE_PHONE,s.nucleus)) return false;
                if (unit.runRate) {
                    const uint32_t run[]={unit.runRate,unit.runCount,unit.step.delay,unsigned(unit.step.attack)};
                    if (!text(OSTF_RESOURCE_PHONE,"midi-run/1") ||
                        !send(OSTF_RESOURCE_PHONE,run,sizeof run)) return false;
                }
                if (!unit.isolated.empty() && (!text(OSTF_RESOURCE_PHONE,unit.voicedBinding?"voiced/1":"nasal/1") ||
                    !text(OSTF_RESOURCE_PHONE,unit.isolated))) return false;
                if (!recorded && unit.stop) {
                    const auto& sample=s.on.sample;
                    if (!text(OSTF_RESOURCE_PHONE,unit.unvoiced?"synth-unvoiced/1":"synth-stop/1") ||
                        !send(OSTF_RESOURCE_PHONE,&sample.frames,sizeof sample.frames) ||
                        !send(OSTF_RESOURCE_PHONE,sample.pcm,2*sample.frames)) return false;
                }
                if (recorded) {
                    if (unit.stop) {
                        const uint32_t bounds[]={unit.stopBegin,unit.stopEnd,s.on.sample.frames};
                        if (!text(OSTF_RESOURCE_PHONE,unit.unvoiced?"unvoiced/1":"stop/1") ||
                            !send(OSTF_RESOURCE_RECORDING,bounds,sizeof bounds)) return false;
                    }
                    if (unit.fricative.ready()) {
                        const uint32_t window[]={unit.frictionBegin,unit.frictionEnd};
                        if (!send(OSTF_RESOURCE_RECORDING,window,sizeof window)) return false;
                    }
                    const auto& sample=s.on.sample;
                    if (unit.spectrum && unit.spectrum->lastFrame48()) {
                        const uint32_t end=unit.spectrum->lastFrame48();
                        if (!text(OSTF_RESOURCE_PHONE,"stable-end/1") ||
                            !send(OSTF_RESOURCE_RECORDING,&end,sizeof end)) return false;
                    }
                    if (unit.spectrum && unit.spectrum->stableFrame48()) {
                        const uint32_t bounds[]={unit.spectrum->stableFrame48(),unit.spectrum->arrivalFrame48()};
                        if (!text(OSTF_RESOURCE_PHONE,"opening/1") ||
                            !send(OSTF_RESOURCE_RECORDING,bounds,sizeof bounds)) return false;
                    }
                    if (unit.spectrum && unit.spectrum->holdHalf48()) {
                        const uint32_t half=unit.spectrum->holdHalf48();
                        if (!text(OSTF_RESOURCE_PHONE,"hold/1") ||
                            !send(OSTF_RESOURCE_RECORDING,&half,sizeof half)) return false;
                    }
                    if (unit.spectrum && unit.spectrum->sustainEnd48()) {
                        const uint32_t gate=unit.spectrum->sustainEnd48();
                        if (!text(OSTF_RESOURCE_PHONE,"sustain/1") ||
                            !send(OSTF_RESOURCE_RECORDING,&gate,sizeof gate)) return false;
                    }
                    const uint32_t markers[]={s.vowelFrame,unit.recordedVowel,s.on.overlap,
                        sample.loopStart,sample.loopEnd,sample.blend,uint32_t(s.on.alignVowel),
                        unit.spectrum ? 1u+uint32_t(unit.spectrum->mode()) : 0u};
                    if (!send(OSTF_RESOURCE_RECORDING,markers,sizeof markers) ||
                        !send(OSTF_RESOURCE_RECORDING,sample.pcm,2*sample.frames)) return false;
                }
            }
        }
        return true;
    }
};
const ostf_live_closure_routes_t closureRoutesApi={
    [](const clap_plugin_t* p,uint32_t ch,uint32_t program,uint32_t i,
       bool* enabled,uint32_t* begin,uint32_t* end) {
        const auto& v=voice(p);
        if (!enabled || !begin || !end || !v.hz || !ch || ch>16 || program>1) return false;
        const auto& line=(program?v.alternate:v.lines)[ch-1];
        if (i>=line.size()) return false;
        *enabled=v.closure[ch-1];
        *begin=line[i].frictionBegin;
        *end=line[i].frictionEnd;
        return true;
    }
};
const ostf_live_routing_t routingApi={
    [](const clap_plugin_t* p,uint32_t ch,uint32_t program,ostf_live_route_t* out) {
        const auto& v=voice(p);
        if (!out || !v.hz || !ch || ch>16 || program>1) return false;
        const auto& line=(program?v.alternate:v.lines)[ch-1];
        *out={};
        if (line.empty()) return true;
        out->count=uint32_t(line.size());
        const auto& air=v.air[ch-1];
        const auto& pair=air.programs[air.strict?program:0];
        out->breaths=(pair[0].sample.pcm?1u:0u)|(pair[1].sample.pcm?2u:0u);
        if (line.front().recording) {
            out->kind=OSTF_VOICE_RECORDED;
            out->identity=v.recordings[ch-1][program].view();
        } else {
            const auto& bank=program?v.alternateBank[ch-1]:v.bank;
            if (!bank) return false;
            const auto& spec=bank->bank();
            out->kind=OSTF_VOICE_SYNTH;
            out->identity={spec.singer.c_str(),spec.singerVersion.c_str(),
                           spec.bank.c_str(),spec.bankVersion.c_str()};
        }
        return true;
    },
    [](const clap_plugin_t* p,uint32_t ch,uint32_t program,uint32_t i,ostf_live_route_row_t* out) {
        const auto& v=voice(p);
        if (!out || !v.hz || !ch || ch>16 || program>1) return false;
        const auto& line=(program?v.alternate:v.lines)[ch-1];
        if (i>=line.size()) return false;
        const auto& u=line[i];
        *out={uint32_t(u.sound.on.key),u.sound.vowelFrame,u.gate48,
              v.articulation[ch-1] && !u.level.curve && !u.entry48 && !u.curve.rate && !u.accent.rate};
        return true;
    }
};
const ostf_live_voice_requirements_t voiceRequirements={
    [](const clap_plugin_t* p,uint32_t ch,uint32_t program,ostf_live_identity_t* out)->uint32_t {
        const auto& v=voice(p);
        if (!out || v.hz || !ch || ch>16 || program>1) return UINT32_MAX;
        const auto& slot=v.requirements[ch-1][program];
        *out=slot.kind?slot.expected.view():ostf_live_identity_t{};
        return slot.kind;
    }
};

// CLAP state is a versioned pin table only. PCM, paths, project events and
// activation-local pointers never cross the stream boundary.
namespace pins {
constexpr size_t maxField=4096;
constexpr size_t maxBytes=8+32*(1+4*(2+maxField))+4;
bool valid(const std::string& s) noexcept {
    if (s.empty() || s.size()>maxField) return false;
    for (size_t i=0;i<s.size();) {
        const auto c=uint8_t(s[i++]);
        if (!c) return false;
        if (c<128) continue;
        if (c<0xc2 || c>0xf4) return false;
        const size_t n=c<0xe0?1:c<0xf0?2:3;
        if (s.size()-i<n) return false;
        const auto first=uint8_t(s[i]);
        if ((c==0xe0 && first<0xa0) || (c==0xed && first>=0xa0) ||
            (c==0xf0 && first<0x90) || (c==0xf4 && first>=0x90)) return false;
        for (size_t j=0;j<n;++j) if ((uint8_t(s[i++])&0xc0)!=0x80) return false;
    }
    return true;
}
uint32_t crc(const uint8_t* bytes,size_t count) noexcept {
    uint32_t value=UINT32_MAX;
    for (size_t i=0;i<count;++i) {
        value^=bytes[i];
        for (unsigned bit=0;bit<8;++bit) value=(value>>1)^((value&1)?0xedb88320u:0u);
    }
    return ~value;
}
const clap_plugin_state_t state={
    [](const clap_plugin_t* p,const clap_ostream_t* stream) {
        if (!stream || !stream->write) return false;
        try {
            std::vector<uint8_t> data{'O','S','T','F','V','P','0','1'};
            for (const auto& channel:voice(p).requirements) for (const auto& r:channel) {
                data.push_back(uint8_t(r.kind));
                if (!r.kind) continue;
                const auto& id=r.expected;
                for (const auto* field:{&id.singer,&id.version,&id.bank,&id.edition}) {
                    if (!valid(*field)) return false;
                    data.push_back(uint8_t(field->size()));
                    data.push_back(uint8_t(field->size()>>8));
                    data.insert(data.end(),field->begin(),field->end());
                }
            }
            const auto sum=crc(data.data(),data.size());
            for (unsigned i=0;i<4;++i) data.push_back(uint8_t(sum>>(8*i)));
            for (size_t pos=0;pos<data.size();) {
                const auto left=data.size()-pos;
                const auto n=stream->write(stream,data.data()+pos,left);
                if (n<=0 || uint64_t(n)>left) return false;
                pos+=size_t(n);
            }
            return true;
        } catch (...) {return false;}
    },
    [](const clap_plugin_t* p,const clap_istream_t* stream) {
        auto& v=voice(p);
        if (v.hz || !stream || !stream->read) return false;
        try {
            std::vector<uint8_t> data;
            std::array<uint8_t,4096> chunk{};
            for (;;) {
                const auto n=stream->read(stream,chunk.data(),chunk.size());
                if (!n) break;
                if (n<0 || uint64_t(n)>chunk.size() || size_t(n)>maxBytes-data.size()) return false;
                data.insert(data.end(),chunk.begin(),chunk.begin()+n);
            }
            if (data.size()<44 || std::memcmp(data.data(),"OSTFVP01",8)) return false;
            const auto end=data.size()-4;
            const auto sum=crc(data.data(),end);
            for (unsigned i=0;i<4;++i) if (data[end+i]!=uint8_t(sum>>(8*i))) return false;
            decltype(v.requirements) next{};
            size_t pos=8;
            for (auto& channel:next) for (auto& r:channel) {
                if (pos==end) return false;
                r.kind=data[pos++];
                if (!r.kind) continue;
                if (r.kind!=OSTF_VOICE_SYNTH && r.kind!=OSTF_VOICE_RECORDED) return false;
                auto& id=r.expected;
                for (auto* field:{&id.singer,&id.version,&id.bank,&id.edition}) {
                    if (end-pos<2) return false;
                    const size_t len=data[pos]+256u*data[pos+1];
                    pos+=2;
                    if (len>maxField || len>end-pos) return false;
                    field->assign(reinterpret_cast<const char*>(data.data()+pos),len);
                    if (!valid(*field)) return false;
                    pos+=len;
                }
            }
            if (pos!=end) return false;
            v.requirements.swap(next);
            return true;
        } catch (...) {return false;}
    }
};
} // namespace pins

bool matchesRequirements(const Voice& v) noexcept {
    for (unsigned i=0;i<16;++i) for (unsigned j=0;j<2;++j) {
        const auto& requirement=v.requirements[i][j];
        if (!requirement.kind) continue;
        const auto expected=requirement.expected.view();
        if (matchVoice(v,i+1,j,requirement.kind,&expected)) return false;
    }
    return true;
}

uint32_t buildLine(const clap_plugin_t* p,uint32_t channel,
        const ostf_live_unit_t* rows,uint32_t count,uint32_t* failed,
        const ostf_live_identity_t* selected,const ostf_live_recording_t* packets,
        bool alternate=false,const ostf_live_bank_t* synth=nullptr) noexcept {
    if (failed) *failed=UINT32_MAX;
    auto& v=voice(p);
    if (v.hz) return OSTF_LIVE_ACTIVE;
    if (!v.bank || !channel || channel>16 || (count && !rows)) return OSTF_LIVE_ARGUMENT;
    const auto index=channel-1;
    if (alternate && count && count!=v.lines[index].size()) return OSTF_LIVE_SEQUENCE;
    unsigned available=1024;
    for (unsigned i=0;i<16;++i) if (i!=index) available-=unsigned(v.lines[i].size());
    if (count>available) return OSTF_LIVE_LIMIT;
    try {
        std::unique_ptr<FormantInstrument> bank;
        if (synth) {
            std::array<std::string,16> names;
            try {bank=makeBank(synth,names);}
            catch (const std::invalid_argument&) {return OSTF_LIVE_ARGUMENT;}
            if (!bank) return OSTF_LIVE_ARGUMENT;
        }
        std::vector<Unit> candidate;
        candidate.reserve(count);
        for (unsigned i=0;i<count;++i) {
            if (failed) *failed=i;
            const auto& row=rows[i];
            if (!row.text) return OSTF_LIVE_ARGUMENT;
            if (row.pickup< -1) return OSTF_LIVE_TIMING;
            if (row.onset && !row.nucleus) return OSTF_LIVE_SEQUENCE;
            FormantLyric lyric{row.text};
            if (row.reading) lyric.pronunciation=row.reading;
            if (row.language) lyric.language=row.language;
            if (row.nucleus) {
                lyric.alphabet="ipa";
                if (row.onset) lyric.symbols.push_back(row.onset);
                lyric.symbols.push_back(row.nucleus);
            }
            if (packets) {
                const auto& sample=packets[i];
                const auto& id=sample.identity;
                if (!sameField(selected->singer,id.singer) ||
                    !sameField(selected->singer_version,id.singer_version) ||
                    !sameField(selected->bank,id.bank) ||
                    !sameField(selected->bank_version,id.bank_version)) return OSTF_RECORDING_IDENTITY;
                if (row.key<36 || row.key>96 || sample.key!=row.key) return OSTF_LIVE_KEY;
                auto sound=resolveLyric(std::move(lyric));
                if (sound.issue!=LyricIssue::none) return issueCode(sound.issue);
                const auto& lang=sound.input.language;
                if ((lang.empty() && row.nucleus) ||
                    !sameField(lang.empty()?"ja":lang.c_str(),sample.language)) return OSTF_LIVE_LANGUAGE;
                if (!sameField(sound.nucleus.c_str(),sample.nucleus) ||
                    (sound.onset.empty()?sample.onset!=nullptr:!sameField(sound.onset.c_str(),sample.onset)))
                    return OSTF_RECORDING_PHONE;
                if (row.pickup>=0 && unsigned(row.pickup)!=sample.pre) return OSTF_LIVE_TIMING;
                if (!sample.packet) return OSTF_LIVE_MISSING;
                if (sample.end>192000 || sample.bytes!=24+2*sample.end) return OSTF_RECORDING_PACKET;
                std::unique_ptr<BankNote> packet;
                try {
                    packet=BankNote::prepare({sample.packet,sample.packet+sample.bytes},
                        row.key,sample.vowel,sample.end,sample.pre,sample.overlap);
                } catch (const std::invalid_argument&) {return OSTF_RECORDING_PACKET;}
                sound.vowelFrame=sample.pre;
                sound.on=packet->note(0,channel,127,0,1).on;
                sound.on.noteId=-1; // MIDI 1.0 note-offs are untagged
                if (!i) sound.on.overlap=0;
                candidate.push_back({std::move(sound),row.seed,row.gate_frames,std::move(packet),0,0,sample.vowel});
                continue;
            }
            std::optional<unsigned> pickup;
            if (row.pickup>=0) pickup=unsigned(row.pickup);
            auto sound=prepareLyric(bank?*bank:*v.bank,std::move(lyric),channel,row.key,127,pickup,row.seed,row.gate_frames);
            if (sound.issue!=LyricIssue::none) return issueCode(sound.issue);
            candidate.push_back({std::move(sound),row.seed,row.gate_frames});
        }
        // Copy only after every packet passed validation. No allocating
        // operation may follow the first swap into the existing program.
        auto identity=packets && count?Identity::copy(*selected):Identity{};
        if (alternate) {
            for (unsigned i=0;i<count;++i) {
                const auto& a=v.lines[index][i].sound;
                const auto& b=candidate[i].sound;
                if (failed) *failed=i;
                if (a.on.key!=b.on.key) return OSTF_LIVE_KEY;
                if (a.input.language!=b.input.language) return OSTF_LIVE_LANGUAGE;
                if (a.onset!=b.onset || a.nucleus!=b.nucleus) return OSTF_LIVE_SEQUENCE;
            }
            v.alternate[index].swap(candidate);
            v.alternateBank[index].swap(bank);
            v.recordings[index][1]=std::move(identity);
            if (v.air[index].strict) v.air[index].programs[1]={};
        } else {
            v.lines[index].swap(candidate);
            v.alternate[index].clear();
            v.alternateBank[index].reset();
            v.recordings[index][0]=std::move(identity);
            v.recordings[index][1]={};
            if (v.air[index].strict) v.air[index].programs={};
        }
        if (failed) *failed=UINT32_MAX;
        return OSTF_LIVE_OK;
    } catch (...) {return OSTF_LIVE_INTERNAL;}
}
const ostf_live_programs_t programs={
    [](const clap_plugin_t* p,uint32_t ch,const ostf_live_unit_t* rows,uint32_t count,
       const ostf_live_bank_t* synth,const ostf_live_identity_t* id,
       const ostf_live_recording_t* packets,uint32_t* failed)->uint32_t {
        if (failed) *failed=UINT32_MAX;
        if (count ? (synth ? (id || packets) : (!id || !packets)) : (synth || id || packets))
            return OSTF_LIVE_ARGUMENT;
        return buildLine(p,ch,rows,count,failed,id,packets,true,synth);
    },
    [](const clap_plugin_t* p,uint32_t ch,uint32_t i)->uint32_t {
        const auto& v=voice(p);
        if (v.hz || !ch || ch>16 || i>=v.alternate[ch-1].size()) return UINT32_MAX;
        return v.alternate[ch-1][i].sound.vowelFrame;
    },
    [](const clap_plugin_t* p,uint32_t ch,uint32_t* program,uint32_t* rejected) {
        if (!ch || ch>16 || !program || !rejected) return false;
        *program=voice(p).program[ch-1];
        *rejected=voice(p).rejected[ch-1];
        return true;
    }};
const ostf_live_recordings_t recordings={
    [](const clap_plugin_t* p,uint32_t ch,const ostf_live_identity_t* id,
       const ostf_live_unit_t* rows,const ostf_live_recording_t* packets,
       uint32_t count,uint32_t* failed)->uint32_t {
        if (failed) *failed=UINT32_MAX;
        if (!id || !packets || !count) return OSTF_LIVE_ARGUMENT;
        return buildLine(p,ch,rows,count,failed,id,packets);
    }};
const ostf_live_lyrics_t lyrics={
    [](const clap_plugin_t* p,uint32_t ch,const ostf_live_unit_t* rows,uint32_t count,uint32_t* failed) {
        return buildLine(p,ch,rows,count,failed,nullptr,nullptr);
    },
    [](const clap_plugin_t* p,uint32_t ch,uint32_t i)->uint32_t {
        const auto& v=voice(p);
        if (v.hz || !ch || ch>16 || i>=v.lines[ch-1].size()) return UINT32_MAX;
        return v.lines[ch-1][i].sound.vowelFrame;
    },
    [](const clap_plugin_t* p,uint32_t ch,ostf_live_progress_t* out) {
        if (!out || !ch || ch>16) return false;
        *out=voice(p).progress[ch-1];
        return true;
    }};
const ostf_live_formants_t selection={selectBank,[](const clap_plugin_t* p){return voice(p).outside;}};
const clap_plugin_note_ports_t notes={
    [](const clap_plugin_t*,bool input)->uint32_t {return input?1:0;},
    [](const clap_plugin_t*,uint32_t i,bool input,clap_note_port_info_t* info) {
        if (!input || i || !info) return false;
        *info={};
        info->preferred_dialect=info->supported_dialects=CLAP_NOTE_DIALECT_MIDI;
        std::strcpy(info->name,"Singing MIDI");
        return true;
    }
};
const clap_plugin_audio_ports_t ports = {
    [](const clap_plugin_t *,bool input)->uint32_t { return input ? 0 : 1; },
    [](const clap_plugin_t *,uint32_t index,bool input,clap_audio_port_info_t *info) {
        if (input || index) return false;
        *info = {};
        info->id = 0;
        std::strcpy(info->name,"Voice");
        info->flags = CLAP_AUDIO_PORT_IS_MAIN;
        info->channel_count = 1;
        info->port_type = CLAP_PORT_MONO;
        info->in_place_pair = CLAP_INVALID_ID;
        return true;
    }
};

// Inactive only. The vector owns the storage borrowed by the cached sample.
// Moves transfer its allocation. Never copy a populated slot.
bool prepareAir(Voice::Air& slot,const uint8_t* packet,uint32_t bytes) noexcept {
    if (!packet && !bytes) { slot={}; return true; }
    if (!packet || bytes<28 || bytes>24+2*480000) return false;
    try {
        std::vector<uint8_t> copy(packet,packet+bytes);
        auto sample=VocalSample::prepare(copy.data(),copy.size(),0,false);
        if (!sample.pcm || sample.origin) return false;
        slot.packet.swap(copy);
        slot.sample=sample;
        return true;
    } catch (...) { return false; }
}
const ostf_live_breaths_t breaths={
    [](const clap_plugin_t* p,uint32_t ch,uint32_t cc,const uint8_t* packet,uint32_t bytes)->bool {
        auto& v=voice(p);
        if (v.hz || !ch || ch>16 || cc<20 || cc>21 || v.air[ch-1].strict) return false;
        return prepareAir(v.air[ch-1].programs[0][cc-20],packet,bytes);
    }
};
const ostf_live_program_breaths_t programBreaths={
    [](const clap_plugin_t* p,uint32_t ch,uint32_t program,const uint8_t* in,uint32_t inBytes,
       const uint8_t* out,uint32_t outBytes) {
        auto& v=voice(p);
        if (v.hz || !ch || ch>16 || program>1 || (program && v.alternate[ch-1].empty())) return false;
        Voice::Pair pair{};
        if (!prepareAir(pair[0],in,inBytes) || !prepareAir(pair[1],out,outBytes)) return false;
        auto& bank=v.air[ch-1];
        if (!bank.strict) bank.programs={};
        bank.strict=true;
        bank.programs[program]=std::move(pair);
        return true;
    },
    [](const clap_plugin_t* p,uint32_t ch) {
        auto& v=voice(p);
        if (v.hz || !ch || ch>16) return false;
        v.air[ch-1]={};
        return true;
    },
    [](const clap_plugin_t* p,uint32_t ch)->uint32_t {
        const auto& v=voice(p);
        return v.hz && ch && ch<=16 ? v.missing[ch-1] : UINT32_MAX;
    }
};

const ostf_live_breath_carry_t carryApi={
    [](const clap_plugin_t* p,uint16_t mask) {
        auto& v=voice(p);
        if (v.hz) return false;
        v.carryAir=mask;
        return true;
    },
    [](const clap_plugin_t* p){return voice(p).carryAir;}
};
const ostf_live_breath_query_t breathQuery={
    [](const clap_plugin_t* p,ostf_live_breath_info_t* out) {
        const auto& v=voice(p);
        if (!out || !v.hz) return false;
        out->rate=v.hz;
        for (unsigned ch=0;ch<16;++ch) {
            const auto& bank=v.air[ch];
            for (unsigned program=0;program<2;++program)
                for (unsigned cc=0;cc<2;++cc)
                    out->frames48[ch][program][cc]=(program && v.alternate[ch].empty())
                        ? UINT32_MAX : bank.programs[bank.strict?program:0][cc].sample.frames;
        }
        return true;
    }
};

template<bool AtVowel>
const ostf_live_entry_t entryApi={
    [](const clap_plugin_t* p,uint32_t ch,uint32_t program,uint32_t row,
       int32_t cents,uint32_t frames48)->uint32_t {
        auto& v=voice(p);
        if (v.hz) return OSTF_LIVE_ACTIVE;
        if (!ch || ch>16 || program>1) return OSTF_LIVE_ARGUMENT;
        auto& line=(program?v.alternate:v.lines)[ch-1];
        if (row>=line.size()) return OSTF_LIVE_MISSING;
        auto& unit=line[row];
        if (cents < -1200 || cents>1200 || frames48>48000 || (!cents)!=(!frames48))
            return OSTF_LIVE_ARGUMENT;
        // Source-time pickups and overlaps must not migrate with the pitch.
        const auto marker=AtVowel ? (unit.recording ? unit.recordedVowel : unit.sound.vowelFrame) : 0;
        if (frames48 && (marker<unit.sound.vowelFrame || marker<unit.sound.on.overlap ||
                         (marker && marker>=unit.sound.on.sample.loopStart) ||
                         !unit.sound.on.sample.blend || (unit.gate48 && frames48>unit.gate48)))
            return OSTF_LIVE_TIMING;
        unit.entryCents=cents;
        unit.entry48=frames48;
        unit.atVowel=AtVowel;
        return OSTF_LIVE_OK;
    }
};
using SpectrumMode=ostf::singing::VowelSpectrum::Mode;
template<class Timing>
uint32_t configureSpectrum(const clap_plugin_t* p,uint32_t ch,uint32_t program,uint32_t row,
                           bool enabled,SpectrumMode mode,Timing timing) {
    auto& v=voice(p);
    if (v.hz) return OSTF_LIVE_ACTIVE;
    if (!ch || ch>16 || program>1) return OSTF_LIVE_ARGUMENT;
    auto& line=(program?v.alternate:v.lines)[ch-1];
    if (row>=line.size()) return OSTF_LIVE_MISSING;
    auto& unit=line[row];
    if (!enabled) { unit.spectrum.reset();return OSTF_LIVE_OK; }
    if (!unit.recording || unit.stop) return OSTF_LIVE_ARGUMENT;
    try {
        unit.spectrum=std::make_unique<ostf::singing::VowelSpectrum>(
            unit.sound.on.sample,unit.recordedVowel,mode,timing);
        return OSTF_LIVE_OK;
    } catch (const std::invalid_argument&) { return OSTF_RECORDING_PACKET; }
    catch (...) { return OSTF_LIVE_INTERNAL; }
}
template<SpectrumMode Mode>
const ostf_live_spectrum_t spectrumApi={
    [](const clap_plugin_t* p,uint32_t ch,uint32_t program,uint32_t row,bool enabled)->uint32_t {
        return configureSpectrum(p,ch,program,row,enabled,Mode,0);
    }
};
const ostf_live_opening_v2_t openingApi2={
    [](const clap_plugin_t* p,uint32_t ch,uint32_t program,uint32_t row,uint32_t mode,
       uint32_t stable48,uint32_t gate48,uint32_t half48,uint32_t last48)->uint32_t {
        if (mode<1 || mode>3 || !stable48 || last48<=stable48 || (half48 && (gate48 || half48<480)))
            return OSTF_LIVE_ARGUMENT;
        return configureSpectrum(p,ch,program,row,true,SpectrumMode(mode-1),
                                 ostf::singing::VowelSpectrum::Opening{stable48,gate48,half48,last48});
    }
};
const ostf_live_opening_t openingApi={
    [](const clap_plugin_t* p,uint32_t ch,uint32_t program,uint32_t row,uint32_t mode,
       uint32_t stable48,uint32_t gate48,uint32_t half48)->uint32_t {
        if (mode<1 || mode>3 || !stable48 || (half48 && (gate48 || half48<480))) return OSTF_LIVE_ARGUMENT;
        return configureSpectrum(p,ch,program,row,true,SpectrumMode(mode-1),
                                 ostf::singing::VowelSpectrum::Opening{stable48,gate48,half48});
    }
};
const ostf_live_hold_t holdApi={
    [](const clap_plugin_t* p,uint32_t ch,uint32_t program,uint32_t row,uint32_t mode,uint32_t half48)->uint32_t {
        if (mode<1 || mode>3 || half48<480) return OSTF_LIVE_ARGUMENT;
        return configureSpectrum(p,ch,program,row,true,SpectrumMode(mode-1),
                                 ostf::singing::VowelSpectrum::Hold{half48});
    }
};
const ostf_live_sustain_t sustainApi={
    [](const clap_plugin_t* p,uint32_t ch,uint32_t program,uint32_t row,uint32_t mode,uint32_t gate48)->uint32_t {
        if (mode<1 || mode>3) return OSTF_LIVE_ARGUMENT;
        return configureSpectrum(p,ch,program,row,true,SpectrumMode(mode-1),gate48);
    }
};
const ostf_live_phase_t phaseApi={
    [](const clap_plugin_t* p,uint32_t ch,uint32_t program,uint32_t row,bool enabled)->uint32_t {
        auto& v=voice(p);
        if (v.hz) return OSTF_LIVE_ACTIVE;
        if (!ch || ch>16 || program>1) return OSTF_LIVE_ARGUMENT;
        auto& line=(program?v.alternate:v.lines)[ch-1];
        if (row>=line.size()) return OSTF_LIVE_MISSING;
        auto& unit=line[row];
        if (enabled && (!unit.recording || unit.recordedVowel || unit.sound.vowelFrame ||
                        unit.sound.on.overlap || !unit.sound.onset.empty() ||
                        unit.sound.on.sample.loopStart<1600)) return OSTF_LIVE_TIMING;
        unit.sound.on.alignVowel=enabled;
        return OSTF_LIVE_OK;
    }
};
const ostf_live_stress_t stressApi={
    [](const clap_plugin_t* p,uint32_t ch,uint32_t program,uint32_t row,uint32_t kind,
       uint32_t begin,uint32_t duration)->uint32_t {
        auto& v=voice(p);
        if (v.hz) return OSTF_LIVE_ACTIVE;
        if (!ch || ch>16 || program>1 || kind>3) return OSTF_LIVE_ARGUMENT;
        auto& line=(program?v.alternate:v.lines)[ch-1];
        if (row>=line.size()) return OSTF_LIVE_MISSING;
        const ostf::singing::VocalStress next{ostf::singing::LexicalStress(kind),begin,duration};
        if (!next.valid() || (kind && (line[row].accent.rate || !line[row].sound.on.sample.blend)))
            return OSTF_LIVE_ARGUMENT;
        if (line[row].stressJoin || (row+1<line.size() && line[row+1].stressJoin)) return OSTF_LIVE_ARGUMENT;
        line[row].stress=next;
        return OSTF_LIVE_OK;
    }
};
const ostf_live_stress_t stressJoinApi={
    [](const clap_plugin_t* p,uint32_t ch,uint32_t program,uint32_t row,uint32_t kind,
       uint32_t begin,uint32_t duration)->uint32_t {
        auto& v=voice(p);
        if (v.hz) return OSTF_LIVE_ACTIVE;
        if (!ch || ch>16 || program>1 || !row || !kind || begin) return OSTF_LIVE_ARGUMENT;
        auto& line=(program?v.alternate:v.lines)[ch-1];
        if (row>=line.size()) return OSTF_LIVE_MISSING;
        const auto& head=line[row-1];
        auto& tail=line[row];
        const auto vowel=[](const Unit& u) {
            return u.gate48 && !u.recording && !u.stop && u.sound.on.sample.blend &&
                   !u.stressJoin && !u.sound.vowelFrame && u.sound.nucleus!="ɴ";
        };
        if (!vowel(head) || !vowel(tail) || head.sound.on.key!=tail.sound.on.key ||
            tail.entry48 || tail.curve.rate || tail.accent.rate || tail.stress.duration48 ||
            uint32_t(head.stress.kind)!=kind || head.stress.begin48) return OSTF_LIVE_ARGUMENT;
        if (head.stress.duration48!=duration || uint64_t(head.gate48)+tail.gate48!=duration)
            return OSTF_LIVE_TIMING;
        tail.stress=head.stress;
        tail.stressJoin=true;
        return OSTF_LIVE_OK;
    }
};
template<unsigned Version>
uint32_t CLAP_ABI enableChoices(const clap_plugin_t* p,uint32_t ch,bool enabled) {
    auto& v=voice(p);
    if (v.hz) return OSTF_LIVE_ACTIVE;
    if (!ch || ch>16 || (enabled && !v.keyboard[ch-1].indexed)) return OSTF_LIVE_ARGUMENT;
    v.keyboard[ch-1].choices=enabled?Version:0;
    return OSTF_LIVE_OK;
}
const ostf_live_key_choices_t choicesApi={enableChoices<1>};
const ostf_live_key_choices_t replaceChoicesApi={enableChoices<2>};
const ostf_live_key_choices_t finiteChoicesApi={enableChoices<3>};
const ostf_live_key_choices_t expressiveChoicesApi={enableChoices<4>};
const ostf_live_key_map_t keyMapApi={
    [](const clap_plugin_t* p,uint32_t ch,bool enabled)->uint32_t {
        auto& v=voice(p);
        if (v.hz) return OSTF_LIVE_ACTIVE;
        if (!ch || ch>16 || (enabled && v.keyboard[ch-1].low)) return OSTF_LIVE_ARGUMENT;
        if (!enabled) v.keyboard[ch-1].choices=0;
        v.keyboard[ch-1].indexed=enabled;
        return OSTF_LIVE_OK;
    }
};
const ostf_live_keyboard_t keyboardApi={
    [](const clap_plugin_t* p,uint32_t ch,uint32_t low,uint32_t high)->uint32_t {
        auto& v=voice(p);
        if (v.hz) return OSTF_LIVE_ACTIVE;
        if (!ch || ch>16 || ((low || high) && (low<36 || high>96 || low>high))) return OSTF_LIVE_ARGUMENT;
        if (low && v.keyboard[ch-1].indexed) return OSTF_LIVE_ARGUMENT;
        v.keyboard[ch-1].low=low;
        v.keyboard[ch-1].high=high;
        return OSTF_LIVE_OK;
    }
};
const ostf_live_midi_run_t midiRunApi={
    [](const clap_plugin_t* p,uint32_t ch,float range,bool symmetric)->uint32_t {
        auto& v=voice(p);
        if (v.hz) return OSTF_LIVE_ACTIVE;
        if (!ch || ch>16 || !(range>=0 && range<=24)) return OSTF_LIVE_ARGUMENT;
        v.wheels[ch-1]={range,symmetric};
        return OSTF_LIVE_OK;
    },
    [](const clap_plugin_t* p,uint32_t ch,uint32_t program,uint32_t first,uint32_t rate,
       const ostf_live_transition_t* steps,uint32_t count)->uint32_t {
        auto& v=voice(p);
        if (v.hz) return OSTF_LIVE_ACTIVE;
        if (!ch || ch>16 || program>1 || !steps || count<2 || count>1024 ||
            (rate!=44100 && rate!=48000 && rate!=96000)) return OSTF_LIVE_ARGUMENT;
        auto& line=(program?v.alternate:v.lines)[ch-1];
        if (first>=line.size() || count>line.size()-first) return OSTF_LIVE_MISSING;
        for (unsigned i=0;i<count;++i) {
            const auto& u=line[first+i];
            if (u.runRate || u.sound.on.key!=line[first].sound.on.key ||
                (steps[i].attack && (u.stressJoin || (u.layered && !u.accent.rate))) ||
                (!steps[i].attack && (!i || u.stop || u.entry48 || u.level.curve ||
                    u.curve.rate || u.accent.rate || line[first+i-1].stop))) return OSTF_LIVE_ARGUMENT;
            if (bool(i)!=bool(steps[i].delay)) return OSTF_LIVE_TIMING;
        }
        for (unsigned i=0;i<count;++i) {
            auto& u=line[first+i];
            u.runRate=rate;
            u.runCount=i?0:count;
            u.step=steps[i];
        }
        v.articulation[ch-1]=true;
        return OSTF_LIVE_OK;
    }
};
const ostf_live_note_level_t noteLevelApi={
    [](const clap_plugin_t* p,uint32_t ch,uint32_t program,uint32_t row,uint32_t rate,
       const ostf_live_gain_point_t* points,uint32_t count)->uint32_t {
        auto& v=voice(p);
        if (v.hz) return OSTF_LIVE_ACTIVE;
        if (!ch || ch>16 || program>1 || !points || count<2 || count>4096) return OSTF_LIVE_ARGUMENT;
        auto& line=(program?v.alternate:v.lines)[ch-1];
        if (row>=line.size()) return OSTF_LIVE_MISSING;
        auto& u=line[row];
        if (u.level.curve || u.stressJoin || (u.layered && !u.accent.rate)) return OSTF_LIVE_ARGUMENT;
        try {
            using Curve=ostf::singing::VocalLevelCurve;
            std::vector<Curve::Point> data;
            for (unsigned i=0;i<count;++i) data.push_back({points[i].frame,points[i].gain});
            auto next=Curve::prepare(rate,data);
            if (!next) return OSTF_LIVE_TIMING;
            u.level={std::move(next),rate,data.back().frame,0};
            return OSTF_LIVE_OK;
        } catch (...) {return OSTF_LIVE_INTERNAL;}
    },
    [](const clap_plugin_t* p,uint32_t ch,uint32_t program,uint32_t row,uint32_t source,
       uint32_t elapsed)->uint32_t {
        auto& v=voice(p);
        if (v.hz) return OSTF_LIVE_ACTIVE;
        if (!ch || ch>16 || program>1 || source>=row) return OSTF_LIVE_ARGUMENT;
        auto& line=(program?v.alternate:v.lines)[ch-1];
        if (row>=line.size()) return OSTF_LIVE_MISSING;
        auto& u=line[row];
        const auto& first=line[source];
        if (!first.level.curve || first.level.elapsed || first.sound.on.key!=u.sound.on.key ||
            u.level.curve || u.stressJoin || (u.layered && !u.accent.rate)) return OSTF_LIVE_ARGUMENT;
        if (!elapsed || elapsed>=first.level.end) return OSTF_LIVE_TIMING;
        u.level=first.level;
        u.level.elapsed=elapsed;
        return OSTF_LIVE_OK;
    }
};
template<bool AllowRecording>
const ostf_live_note_accent_t noteAccentApi={
    [](const clap_plugin_t* p,uint32_t ch,uint32_t program,uint32_t row,uint32_t rate,
       uint32_t begin,uint32_t end,double intensity,uint32_t elapsed)->uint32_t {
        auto& v=voice(p);
        if (v.hz) return OSTF_LIVE_ACTIVE;
        if (!ch || ch>16 || program>1) return OSTF_LIVE_ARGUMENT;
        auto& line=(program?v.alternate:v.lines)[ch-1];
        if (row>=line.size()) return OSTF_LIVE_MISSING;
        auto& u=line[row];
        if (u.layered || u.accent.rate || (u.recording && !AllowRecording) || (rate && u.stressJoin) ||
            (u.recording && !rate && u.level.curve) ||
            (!rate && (!row || u.stop || u.curve.rate || u.entry48))) return OSTF_LIVE_ARGUMENT;
        const ostf::singing::VocalAccent next{rate,begin,end,intensity};
        if (!next.valid() || (rate?elapsed>=end:elapsed!=0)) return OSTF_LIVE_TIMING;
        u.layered=true;
        u.accent=next;
        u.accentElapsed=elapsed;
        return OSTF_LIVE_OK;
    }
};
const ostf_live_accent_t accentApi={
    [](const clap_plugin_t* p,uint32_t ch,uint32_t program,uint32_t row,uint32_t rate,
       uint32_t begin,uint32_t end,double intensity)->uint32_t {
        auto& v=voice(p);
        if (v.hz) return OSTF_LIVE_ACTIVE;
        if (!ch || ch>16 || program>1) return OSTF_LIVE_ARGUMENT;
        auto& line=(program?v.alternate:v.lines)[ch-1];
        if (row>=line.size()) return OSTF_LIVE_MISSING;
        const ostf::singing::VocalAccent next{rate,begin,end,intensity};
        if (line[row].layered || !next.valid() || (rate && (line[row].stress.duration48 || !line[row].sound.on.sample.blend))) return OSTF_LIVE_ARGUMENT;
        line[row].accent=next;
        if (!rate) line[row].scaleAccent=false;
        return OSTF_LIVE_OK;
    }
};
const ostf_live_accent_edits_t accentEditsApi={
    [](const clap_plugin_t* p,uint32_t ch,uint32_t program,uint32_t row,uint32_t rate,
       uint32_t begin,uint32_t end,double intensity,const ostf_live_accent_edit_t* edits,
       uint32_t count)->uint32_t {
        auto& v=voice(p);
        if (v.hz) return OSTF_LIVE_ACTIVE;
        if (!ch || ch>16 || program>1 || !edits || !count) return OSTF_LIVE_ARGUMENT;
        auto& line=(program?v.alternate:v.lines)[ch-1];
        if (row>=line.size()) return OSTF_LIVE_MISSING;
        ostf::singing::VocalAccent next{rate,begin,end,intensity};
        if (count>next.releases.size()) return OSTF_LIVE_ARGUMENT;
        next.count=count;
        for (uint32_t i=0;i<count;++i) next.releases[i]={edits[i].cut,edits[i].previous_end};
        if (line[row].layered || !next.valid() || line[row].stress.duration48 || !line[row].sound.on.sample.blend)
            return OSTF_LIVE_ARGUMENT;
        line[row].accent=next;
        return OSTF_LIVE_OK;
    }
};
const ostf_live_depth_t depthApi={
    [](const clap_plugin_t* p,uint32_t ch,uint32_t program,uint32_t row,bool pitch,bool accent)->uint32_t {
        auto& v=voice(p);
        if (v.hz) return OSTF_LIVE_ACTIVE;
        if (!ch || ch>16 || program>1) return OSTF_LIVE_ARGUMENT;
        auto& line=(program?v.alternate:v.lines)[ch-1];
        if (row>=line.size()) return OSTF_LIVE_MISSING;
        auto& unit=line[row];
        if ((pitch && !unit.curve.rate) || (accent && !unit.accent.rate)) return OSTF_LIVE_MISSING;
        unit.scaleCurve=pitch;
        unit.scaleAccent=accent;
        return OSTF_LIVE_OK;
    }
};
const ostf_live_pitch_t pitchApi={
    [](const clap_plugin_t* p,uint32_t ch,uint32_t program,uint32_t row,uint32_t rate,
       uint32_t begin,uint32_t end,bool linear,const ostf_live_point_t* points,uint32_t count)->uint32_t {
        auto& v=voice(p);
        if (v.hz) return OSTF_LIVE_ACTIVE;
        if (!ch || ch>16 || program>1) return OSTF_LIVE_ARGUMENT;
        auto& line=(program?v.alternate:v.lines)[ch-1];
        if (row>=line.size()) return OSTF_LIVE_MISSING;
        if (!count && !points) { line[row].curve={}; line[row].scaleCurve=false; return OSTF_LIVE_OK; }
        if (!points || !count || count>4096 || (rate!=44100 && rate!=48000 && rate!=96000))
            return OSTF_LIVE_ARGUMENT;
        if (begin>=end || !line[row].sound.on.sample.blend) return OSTF_LIVE_TIMING;
        try {
            VocalPitchCurve next{{},rate,begin,end,linear};
            for (unsigned i=0;i<count;++i) {
                const auto& x=points[i];
                if (x.frame<begin || x.frame>end || (i && x.frame<=points[i-1].frame))
                    return OSTF_LIVE_TIMING;
                if (!(std::abs(x.cents)<=2400)) return OSTF_LIVE_ARGUMENT;
                next.points.push_back({x.frame,x.cents});
            }
            line[row].curve=std::move(next);
            return OSTF_LIVE_OK;
        } catch (...) {return OSTF_LIVE_INTERNAL;}
    }
};
const ostf_live_phrasing_t phrasingApi={
    [](const clap_plugin_t* p,uint32_t ch,uint32_t gap,uint32_t threshold,uint32_t fast,uint32_t divisor) {
        auto& v=voice(p);
        if (v.hz || !ch || ch>16 || gap>4800 || fast>4800 || divisor>64) return false;
        v.phrasing[ch-1]={gap,threshold,fast,divisor};
        return true;
    }
};
const ostf_live_glide_t glideApi={
    [](const clap_plugin_t* p,uint32_t ch,uint32_t frames48) {
        auto& v=voice(p);
        if (v.hz || !ch || ch>16 || frames48>4800) return false;
        v.glide48[ch-1]=frames48;
        return true;
    },
    [](const clap_plugin_t* p,uint32_t ch,double* midi,uint32_t* remaining) {
        const auto& v=voice(p);
        return v.hz && midi && remaining && (v.poly?v.voices.pitch(ch,*midi,*remaining):v.player.pitch(ch,*midi,*remaining));
    }
};

const ostf_live_synth_stop_t synthStopApi={
    [](const clap_plugin_t* p,uint32_t ch,uint32_t program,uint32_t row,const char* onset,
       uint32_t frames)->uint32_t {
        auto& v=voice(p);
        if (v.hz) return OSTF_LIVE_ACTIVE;
        if (!ch || ch>16 || program>1 || !onset) return OSTF_LIVE_ARGUMENT;
        auto& line=(program?v.alternate:v.lines)[ch-1];
        if (row>=line.size()) return OSTF_LIVE_MISSING;
        auto& u=line[row];
        const auto& bank=program?v.alternateBank[ch-1]:v.bank;
        if (!bank || u.recording || u.stop || u.entry48 || u.stress.duration48 ||
            u.accent.rate || u.curve.rate) return OSTF_LIVE_ARGUMENT;
        if (u.sound.onset!=onset) return OSTF_LIVE_ONSET;
        try { return u.synthesizeStop(*bank,frames); }
        catch (...) { return OSTF_LIVE_INTERNAL; }
    }
};
uint32_t bindRecordedStop(Unit& u,const char* onset,unsigned begin,unsigned end,unsigned frames,bool unvoiced) {
    using Stop=ostf::singing::VocalStop;
    if (!u.recording) return OSTF_LIVE_ARGUMENT;
    auto stop=std::make_unique<Stop>();
    auto& on=u.sound.on;
    Stop::Burst burst{on.sample,begin,end,u.sound.vowelFrame,u.sound.onset};
    auto issue=unvoiced?stop->prepareUnvoiced(onset,on.key,frames,burst):
                         stop->prepare(onset,on.key,frames,burst);
    if (issue==Stop::Issue::phone) return OSTF_LIVE_ONSET;
    if (issue==Stop::Issue::silent) return OSTF_LIVE_MISSING;
    if (issue!=Stop::Issue::applied) return OSTF_LIVE_TIMING;
    on.sample=stop->sample();
    on.overlap=u.sound.vowelFrame=u.recordedVowel=0;
    u.unvoiced=unvoiced;u.stopBegin=begin;u.stopEnd=end;
    u.stop=std::move(stop);
    return OSTF_LIVE_OK;
}
const ostf_live_nasal_t nasalApi={
    [](const clap_plugin_t* p,uint32_t ch,uint32_t program,uint32_t row,const char* phone)->uint32_t {
        auto& v=voice(p);
        if (v.hz) return OSTF_LIVE_ACTIVE;
        if (!ch || ch>16 || program>1 || !phone) return OSTF_LIVE_ARGUMENT;
        auto& line=(program?v.alternate:v.lines)[ch-1];
        if (row>=line.size()) return OSTF_LIVE_MISSING;
        const auto& bank=program?v.alternateBank[ch-1]:v.bank;
        if (!bank) return OSTF_LIVE_ARGUMENT;
        try { return line[row].bindIsolated(*bank,phone); }
        catch (...) {return OSTF_LIVE_INTERNAL;}
    }
};
const ostf_live_voiced_t voicedApi={
    [](const clap_plugin_t* p,uint32_t ch,uint32_t program,uint32_t row,const char* phone)->uint32_t {
        auto& v=voice(p);
        if (v.hz) return OSTF_LIVE_ACTIVE;
        if (!ch || ch>16 || program>1 || !phone) return OSTF_LIVE_ARGUMENT;
        auto& line=(program?v.alternate:v.lines)[ch-1];
        if (row>=line.size()) return OSTF_LIVE_MISSING;
        const auto& bank=program?v.alternateBank[ch-1]:v.bank;
        if (!bank) return OSTF_LIVE_ARGUMENT;
        try { return line[row].bindIsolated(*bank,phone,true); }
        catch (const std::invalid_argument&) {return OSTF_LIVE_ONSET;}
        catch (...) {return OSTF_LIVE_INTERNAL;}
    }
};
const ostf_live_unvoiced_t unvoicedApi={
    [](const clap_plugin_t* p,uint32_t ch,uint32_t program,uint32_t row,const char* onset,
       bool generated,uint32_t begin,uint32_t end,uint32_t frames)->uint32_t {
        auto& v=voice(p);
        if (v.hz) return OSTF_LIVE_ACTIVE;
        if (!ch || ch>16 || program>1 || !onset) return OSTF_LIVE_ARGUMENT;
        auto& line=(program?v.alternate:v.lines)[ch-1];
        if (row>=line.size()) return OSTF_LIVE_MISSING;
        auto& u=line[row];
        if (u.stop || u.entry48 || u.stress.duration48 || u.accent.rate || u.curve.rate ||
            u.spectrum || u.fricative.ready() || u.sound.on.alignVowel) return OSTF_LIVE_ARGUMENT;
        if (u.sound.onset!=onset) return OSTF_LIVE_ONSET;
        try {
            if (!generated) return bindRecordedStop(u,onset,begin,end,frames,true);
            const auto& bank=program?v.alternateBank[ch-1]:v.bank;
            if (begin || end || !bank || u.recording) return OSTF_LIVE_ARGUMENT;
            return u.synthesizeStop(*bank,frames,true);
        } catch (...) {return OSTF_LIVE_INTERNAL;}
    }
};
const ostf_live_stop_t stopApi={
    [](const clap_plugin_t* p,uint32_t ch,uint32_t program,uint32_t row,const char* onset,
       uint32_t begin,uint32_t end,uint32_t frames)->uint32_t {
        auto& v=voice(p);
        if (v.hz) return OSTF_LIVE_ACTIVE;
        if (!ch || ch>16 || program>1 || !onset) return OSTF_LIVE_ARGUMENT;
        auto& line=(program?v.alternate:v.lines)[ch-1];
        if (row>=line.size()) return OSTF_LIVE_MISSING;
        auto& u=line[row];
        if (!u.recording || u.stop || u.spectrum || u.entry48 || u.stress.duration48 ||
            u.accent.rate || u.curve.rate || u.fricative.ready() || u.sound.on.alignVowel)
            return OSTF_LIVE_ARGUMENT;
        try {
            return bindRecordedStop(u,onset,begin,end,frames,false);
        } catch (...) { return OSTF_LIVE_INTERNAL; }
    }
};
const ostf_live_fricative_t fricativeApi={
    [](const clap_plugin_t* p,uint32_t ch,uint32_t program,uint32_t row,
       uint32_t begin,uint32_t end)->uint32_t {
        auto& v=voice(p);
        if (v.hz) return OSTF_LIVE_ACTIVE;
        if (!ch || ch>16 || program>1 || !row) return OSTF_LIVE_ARGUMENT;
        auto& line=(program?v.alternate:v.lines)[ch-1];
        if (row>=line.size()) return OSTF_LIVE_MISSING;
        auto& u=line[row];
        if (!begin && !end) { u.fricative={}; u.frictionBegin=u.frictionEnd=0; return OSTF_LIVE_OK; }
        if (!u.recording || (u.sound.onset!="s" && u.sound.onset!="ɕ"))
            return OSTF_LIVE_ONSET;
        auto next=ostf::singing::VocalFricative::prepare(u.sound.on.sample,begin,end,u.sound.vowelFrame);
        if (!next.ready()) return OSTF_LIVE_TIMING;
        u.fricative=next;
        u.frictionBegin=begin;
        u.frictionEnd=end;
        return OSTF_LIVE_OK;
    }
};
const ostf_live_key_mode_t keyModeApi={
    [](const clap_plugin_t* p){return voice(p).poly;}
};
const ostf_live_polyphony_t polyApi={
    [](const clap_plugin_t* p,bool enable) {
        auto& v=voice(p);
        if (v.hz) return false;
        v.poly=enable;
        if (!enable) v.replaceFirst=false;
        return true;
    },
    [](const clap_plugin_t* p,uint32_t* count) {
        auto& v=voice(p);
        if (!count || !v.hz || !v.poly) return false;
        *count=v.rejectedKeys;
        return true;
    }
};
const ostf_live_replacement_mode_t replacementModeApi={
    [](const clap_plugin_t* p){return voice(p).replaceFirst;}
};
const ostf_live_replacement_t replacementApi={
    [](const clap_plugin_t* p,bool enable) {
        auto& v=voice(p);
        if (v.hz || (enable && !v.poly)) return false;
        v.replaceFirst=enable;
        return true;
    },
    [](const clap_plugin_t* p,uint32_t* count,uint32_t* channel,uint32_t* key) {
        const auto& v=voice(p);
        if (!v.hz || !v.replaceFirst || !count || !channel || !key) return false;
        *count=v.replacedKeys;
        *channel=v.replacedChannel;
        *key=v.replacedKey;
        return true;
    }
};
const ostf_live_closure_t closureApi={
    [](const clap_plugin_t* p,uint32_t ch,bool enabled) {
        auto& v=voice(p);
        if (v.hz || !ch || ch>16) return false;
        v.closure[ch-1]=enabled;
        return true;
    },
    [](const clap_plugin_t* p,uint32_t ch,uint32_t* accepted,uint32_t* rejected) {
        const auto& v=voice(p);
        if (!v.hz || !ch || ch>16 || !accepted || !rejected) return false;
        *accepted=v.closed[ch-1];
        *rejected=v.refused[ch-1];
        return true;
    }
};
const ostf_live_articulation_t articulationApi={
    [](const clap_plugin_t* p,uint32_t ch,bool enabled) {
        auto& v=voice(p);
        if (v.hz || !ch || ch>16) return false;
        v.articulation[ch-1]=enabled;
        return true;
    },
    [](const clap_plugin_t* p,uint32_t ch,uint32_t* accepted,uint32_t* rejected) {
        const auto& v=voice(p);
        if (!v.hz || !ch || ch>16 || !accepted || !rejected) return false;
        *accepted=v.continued[ch-1];
        *rejected=v.denied[ch-1];
        return true;
    }
};

clap_process_status CLAP_ABI process(const clap_plugin_t* p,const clap_process_t* block) {
    auto& v=voice(p);
    v.outside=0;
    v.missing={};
    v.rejected={};
    for (auto& state:v.progress) state.mismatched=state.exhausted=0;
    if (!v.hz || !block || block->frames_count>v.limit || block->audio_outputs_count!=1 ||
        !block->audio_outputs) return CLAP_PROCESS_ERROR;
    auto& bus=block->audio_outputs[0];
    if (bus.channel_count!=1 || !bus.data32 || !bus.data32[0]) return CLAP_PROCESS_ERROR;
    bus.constant_mask=0;
    auto* out=bus.data32[0];
    const auto fail=[&](){
        std::fill_n(out,block->frames_count,0.f);
        v.resetPlayer(v.hz);
        v.outside=0;
        return CLAP_PROCESS_ERROR;
    };
    const auto* list=block->in_events;
    if (list && (!list->size || !list->get)) return fail();
    const auto count=list?list->size(list):0;
    if (count>v.events.size()) return fail();
    auto runs=v.runs;
    auto progress=v.progress;
    auto program=v.program;
    std::array<uint32_t,16> rejected{};
    std::array<uint32_t,16> missing{};
    auto selected=v.selected;
    auto held=v.heldProgram;
    auto velocity=v.heldVelocity;
    std::array<uint32_t,16> continued{},denied{};
    std::array<uint32_t,16> closed{},refused{};
    unsigned used=0,last=0,rendered=0;
    v.rejectedKeys=v.replacedKeys=v.replacedChannel=v.replacedKey=0;
    const auto dispatchKey=[&](VocalEvent event) {
        if (!v.replaceFirst) return v.voices.dispatch(event);
        ostf::singing::VocalPolyphony::Displaced displaced;
        if (!v.voices.dispatchReplacingFirst(event,displaced)) return false;
        if (displaced.channel) {
            ++v.replacedKeys;
            v.replacedChannel=displaced.channel;
            v.replacedKey=uint32_t(displaced.key);
            runs.release(displaced.channel-1,unsigned(displaced.key));
            held[displaced.channel-1][displaced.key]=0;
        }
        return true;
    };
    // Evaluate the actual lane at each articulation boundary, including
    // prior events at the same frame. Each input event is visited once here.
    const auto flush=[&](unsigned end) {
        if (v.poly) {
            for (unsigned j=0;j<used;++j) {
                auto e=v.events[j];
                if (e.offset>rendered && !v.voices.render(out+rendered,e.offset-rendered)) return false;
                rendered=e.offset;
                e.offset=0;
                if (!dispatchKey(e)) {
                    if (e.action!=VocalAction::on || !e.value) return false;
                    ++v.rejectedKeys;
                }
            }
            if (end>rendered && !v.voices.render(out+rendered,end-rendered)) return false;
            rendered=end;
            used=0;
            return true;
        }
        unsigned earlier=0;
        while (earlier<used && v.events[earlier].offset<end) {
            v.events[earlier].offset-=rendered;
            ++earlier;
        }
        if (end>rendered && !v.player.process(out+rendered,end-rendered,v.events.data(),earlier))
            return false;
        for (unsigned j=earlier;j<used;++j) {
            v.events[j].offset=0;
            if (!v.player.dispatch(v.events[j])) return false;
        }
        rendered=end;
        used=0;
        return true;
    };
    for (unsigned i=0;;) {
        const auto* h=i<count?list->get(list,i):nullptr;
        if (i<count && (!h || h->size<sizeof(*h) || h->time<last || h->time>=block->frames_count))
            return fail();
        // Host messages win ties, so a release exactly on a boundary
        // suppresses the pending phone. Each generated row is consumed once.
        uint64_t next=h?h->time:block->frames_count;
        unsigned lane=16;
        for (unsigned j=0;j<16;++j) if (runs[j].pending() && runs[j].due<next) {
            next=runs[j].due;
            lane=j;
        }
        if (!h && lane==16) break;
        last=unsigned(next);
        uint8_t generated[3]{};
        const uint8_t* bytes=generated;
        const bool automatic=lane<16;
        if (automatic) {
            auto& run=runs[lane];
            const auto& line=(run.program?v.alternate:v.lines)[run.channel];
            const auto row=run.next;
            if (row>=run.end || run.end>line.size() || !line[row].runRate) return fail();
            const bool on=line[row].step.attack;
            generated[0]=uint8_t((on?0x90:0xb0)+run.channel);
            generated[1]=uint8_t(on?run.key:22);
            generated[2]=uint8_t(on?run.velocity:run.key);
        } else {
            ++i;
            if (h->space_id!=CLAP_CORE_EVENT_SPACE_ID || h->type!=CLAP_EVENT_MIDI) continue;
            if (h->size<sizeof(clap_event_midi_t)) return fail();
            const auto& m=*reinterpret_cast<const clap_event_midi_t*>(h);
            if (m.port_index!=0) return fail();
            bytes=m.data;
        }
        const auto ch=bytes[0]&15;
        auto& run=runs[automatic?lane:ch];
        const auto type=bytes[0]>>4;
        if (used==v.events.size() && !flush(last)) return fail();
        if (type==14) {
            if (!v.wheels[ch].decode(v.events[used],last,bytes[0],bytes[1],bytes[2])) return fail();
            ++used;
            continue;
        }
        const auto& mapping=v.keyboard[ch];
        if (mapping.choices && type==11 && bytes[1]>=102 && bytes[1]<=117) {
            if (bytes[2]>127) return fail();
            const bool live=bytes[1]>=110;
            const unsigned row=(bytes[1]-(live?110:102))*128u+bytes[2];
            const auto key=mapping.alternatives.keyAt(row);
            if (key==ostf::singing::VocalKeyMap::missing) { ++denied[ch]; continue; }
            if (live) {
                if (!flush(last)) return fail();
                const auto owner=held[ch][v.poly?key:0];
                const auto& line=(owner?v.alternate:v.lines)[ch];
                const auto& u=line[row];
                auto* slot=runs.find(ch,key);
                // Prepare a detached cursor before touching the sounding key.
                // At equal offsets the host change supersedes the old deadline.
                Run candidate{};
                if (mapping.choices>=2 && u.runCount) {
                    if (!slot) slot=v.poly?runs.available():&runs[ch];
                    if (!slot || !candidate.arm(row,u.runCount,key,velocity[ch][v.poly?key:0],
                                                 owner,last,line[row+1].step.delay)) {
                        ++denied[ch];
                        continue;
                    }
                    candidate.channel=ch;
                    candidate.next=row+1;
                }
                const auto change=[&](auto& player) {
                    auto attack=u.attack();
                    const bool expressive=u.layered || u.entry48 || u.level.curve || u.curve.rate || u.accent.rate;
                    if (!expressive && !u.stop) return player.articulate(attack,!u.sound.vowelFrame);
                    if (mapping.choices<(expressive?4u:3u)) return false;
                    attack.value=velocity[ch][v.poly?key:0]/127.f;
                    attack.join=true;
                    if (!expressive) return player.retriggerHeld(attack);
                    u.configureAttack(attack,v.hz);
                    if (!u.entry48 && !u.sound.vowelFrame) v.glide(attack,ch,u.gate48);
                    ostf::singing::VocalAttackControls controls{u.level.curve.get(),u.level.elapsed};
                    if (u.layered) {
                        controls.accent=u.accent;
                        controls.accentElapsed=u.accentElapsed;
                        controls.scaleAccent=u.scaleAccent;
                    }
                    return player.retriggerExpressive(attack,controls);
                };
                if ((mapping.choices==1 && (slot || u.runCount)) ||
                    !(v.poly?change(v.voices):change(v.player))) {
                    ++denied[ch];
                    continue;
                }
                if (slot) *slot=candidate; // an empty candidate cancels pending rows
            }
            mapping.alternatives.select(selected[ch],row);
            ++continued[ch];
            continue;
        }
        if (!automatic && mapping.indexed && type==11 && (bytes[1]==22 || bytes[1]==24)) {
            if (bytes[2]>127) return fail();
            if (bytes[1]==22) ++denied[ch]; else ++refused[ch];
            continue;
        }
        if (!automatic && v.poly) {
            if (type==11 && (bytes[1]==22 || bytes[1]==24) && runs.find(ch,bytes[2])) {
                ++denied[ch];
                continue;
            }
            if (type==8 || (type==9 && !bytes[2])) runs.release(ch,bytes[1]);
            if (type==11 && (bytes[1]==120 || bytes[1]==123) && !bytes[2])
                for (auto& r:runs) if (r.channel==unsigned(ch)) r={};
        } else if (!automatic && run.pending()) {
            if (type==11 && (bytes[1]==22 || bytes[1]==24)) { ++denied[ch]; continue; }
            if (((type==8 || (type==9 && !bytes[2])) && bytes[1]==run.key) ||
                (type==11 && (bytes[1]==120 || bytes[1]==123) && !bytes[2]))
                progress[ch].next=run.cancel(progress[ch].next);
        }
        if ((bytes[0]>>4)==11 && bytes[1]==23) {
            if (bytes[2]>127) return fail();
            auto& depth=v.events[used++];
            depth={last,unsigned(ch+1),VocalAction::gestureDepth,0,bytes[2]/127.f};
            depth.depthFrames=unsigned(v.hz)*15/1000;
            continue;
        }
        if ((bytes[0]>>4)==11 && bytes[1]==24 && v.closure[ch]) {
            if (bytes[2]>127 || !flush(last)) return fail();
            const auto& line=(held[ch][v.poly?bytes[2]:0]?v.alternate:v.lines)[ch];
            const auto row=progress[ch].next;
            const bool hold=row<line.size() && line[row].fricative.ready();
            const auto close=[&](auto& player) {
                return hold?player.holdFricative(ch+1,bytes[2],line[row].fricative):
                            player.closeVowel(ch+1,bytes[2]);
            };
            if (v.poly?close(v.voices):close(v.player)) ++closed[ch];
            else ++refused[ch];
            continue;
        }
        if ((bytes[0]>>4)==11 && bytes[1]==22 && (automatic || v.articulation[ch])) {
            if (bytes[2]>127 || !flush(last)) return fail();
            auto& state=progress[ch];
            const auto owner=held[ch][v.poly?bytes[2]:0];
            const auto& line=(owner?v.alternate:v.lines)[ch];
            if (!v.keyboard[ch].accepts(bytes[2])) { ++denied[ch]; continue; }
            const auto row=automatic?run.next:state.next;
            auto change=[&](auto& player) {
                const auto& u=v.played(ch,owner,bytes[2],row);
                if (u.layered) return player.articulateLayered(u.attack(),u.stressJoin,!u.sound.vowelFrame);
                return u.stressJoin?player.articulateStressed(u.attack()):
                    player.articulate(u.attack(),!u.sound.vowelFrame);
            };
            if (row>=line.size() || line[row].stop || line[row].level.curve || line[row].entry48 || line[row].curve.rate || line[row].accent.rate || v.played(ch,owner,bytes[2],row).sound.on.key!=bytes[2] ||
                !(v.poly?change(v.voices):change(v.player))) {
                if (automatic) return fail();
                ++denied[ch];
            } else {
                ++continued[ch];
                if (!automatic || !v.poly) ++state.next;
                if (automatic && !run.consume(line)) return fail();
            }
            continue;
        }
        if ((bytes[0]>>4)==11 && (bytes[1]==20 || bytes[1]==21)) {
            const auto& bank=v.air[ch];
            const auto& air=bank.programs[bank.strict?program[ch]:0][bytes[1]-20];
            if (bank.strict || air.sample.pcm) {
                if (bytes[2]>127) return fail();
                if (bytes[2] && !air.sample.pcm) {
                    missing[ch]|=1u<<(2*program[ch]+bytes[1]-20);
                    continue;
                }
                auto& event=v.events[used++];
                event={last,unsigned(ch+1),bytes[2]?VocalAction::air:VocalAction::airStop};
                event.sample=air.sample;
                event.value=bytes[2]/127.f;
                continue;
            }
        }
        // A program change affects only subsequent attacks, even at the
        // same sample. No PCM is retired or prepared on the audio thread.
        if ((bytes[0]>>4)==12) {
            if (bytes[1]>127) return fail();
            if (bytes[1]==0 || (bytes[1]==1 && !v.alternate[ch].empty())) {
                if (v.air[ch].strict && program[ch]!=bytes[1] && !(v.carryAir&(1u<<ch)))
                    v.events[used++]={last,unsigned(ch+1),VocalAction::airStop};
                program[ch]=bytes[1];
            } else ++rejected[ch];
            continue;
        }
        if ((bytes[0]>>4)==9 && bytes[2] && bytes[2]<=127 && bytes[1]<=127 && !v.lines[ch].empty()) {
            auto& state=progress[ch];
            if (bytes[1]<36 || bytes[1]>96 || !v.keyboard[ch].accepts(bytes[1])) { ++v.outside; continue; }
            const unsigned owner=automatic?run.program:program[ch];
            const auto& line=(owner?v.alternate:v.lines)[ch];
            const unsigned row=automatic?run.next:mapping.choices?mapping.alternatives.first(selected[ch],bytes[1]):
                mapping.indexed?mapping.map[owner].first(bytes[1]):
                (!v.poly && run.pending()?run.end:state.next);
            if (row==ostf::singing::VocalKeyMap::missing) { ++state.mismatched; continue; }
            if (row>=line.size()) { if (automatic) return fail(); ++state.exhausted; continue; }
            const auto& unit=v.played(ch,owner,bytes[1],row);
            if (!automatic && unit.runRate && !unit.runCount) { ++state.mismatched; continue; }
            const auto& sound=unit.sound;
            if ((unit.layered && !unit.accent.rate) || unit.stressJoin || sound.on.key!=bytes[1]) { if (automatic) return fail(); ++state.mismatched; continue; }
            if (!automatic && !v.poly && run.pending()) state.next=run.cancel(state.next);
            auto& event=v.events[used++];
            event=unit.attack();
            event.offset=last;
            event.value=bytes[2]/127.f;
            event.join=mapping.indexed?automatic:row!=0;
            unit.configureAttack(event,v.hz);
            if (!unit.entry48 && event.join && !sound.vowelFrame && held[ch][v.poly?bytes[1]:0]==owner) {
                v.glide(event,ch,unit.gate48);
            }
            if (v.poly || unit.layered || unit.level.curve) {
                // Only advance lyrics for an accepted attack.
                --used;
                if (!flush(last)) return fail();
                event.offset=0;
                if (v.poly) {
                    if (!automatic && unit.runCount && !runs.find(ch,bytes[1]) && !runs.available()) {
                        ostf::singing::VocalPolyphony::Displaced old;
                        if (!v.replaceFirst || !v.voices.previewReplacement(event,old) ||
                            !old.channel || !runs.find(old.channel-1,unsigned(old.key))) {
                            ++v.rejectedKeys;
                            continue;
                        }
                    }
                    if (!dispatchKey(event)) {
                        if (automatic) run={};
                        ++v.rejectedKeys;
                        continue;
                    }
                } else if (!v.player.dispatch(event)) return fail();
                if (unit.level.curve) {
                    auto bind=[&](auto& player) {
                        return player.setNoteLevelCurve(ch+1,event.key,event.noteId,*unit.level.curve,unit.level.elapsed);
                    };
                    if (!(v.poly?bind(v.voices):bind(v.player))) return fail();
                }
                if (unit.layered) {
                    auto apply=[&](auto& player) {
                        return player.setNoteAccent(ch+1,event.key,event.noteId,unit.accent,
                                                    unit.accentElapsed,unit.scaleAccent);
                    };
                    if (!(v.poly?apply(v.voices):apply(v.player))) return fail();
                }
            }
            held[ch][v.poly?bytes[1]:0]=uint8_t(owner);
            velocity[ch][v.poly?bytes[1]:0]=bytes[2];
            if (automatic) {
                if (!v.poly) ++state.next;
                if (!run.consume(line)) return fail();
            } else {
                if (v.poly) runs.release(ch,bytes[1]);
                state.next=row+1;
                if (unit.runCount) {
                    auto* target=v.poly?runs.available():&run;
                    if (!target || !target->arm(row,unit.runCount,bytes[1],bytes[2],owner,last,
                                                line[state.next].step.delay)) return fail();
                    target->channel=ch;
                    target->next=state.next;
                    if (v.poly) state.next=target->end;
                }
            }
            continue;
        }
        const auto result=v.bank->midi(v.events[used],last,bytes[0],bytes[1],bytes[2],v.ipa[bytes[0]&15]);
        if (result==FormantInstrument::Result::ok) {
            v.glide(v.events[used],ch);
            ++used;
        }
        else if (result==FormantInstrument::Result::keyOutsideBank) ++v.outside;
        else if (bytes[0]<128 || bytes[1]>127 || bytes[2]>127) return fail();
        // Unmapped MIDI controls do not invalidate unrelated notes.
    }
    if (!flush(block->frames_count)) return fail();
    v.selected=selected;
    v.heldProgram=held;
    v.heldVelocity=velocity;
    v.continued=continued;
    v.denied=denied;
    v.closed=closed;
    v.refused=refused;
    for (auto& run:runs) if (!run.finishBlock(block->frames_count)) return fail();
    v.runs=runs;
    // Indexed channels borrow the cursor only while assembling a group.
    // Never publish a lyric advance to the host or a seek checkpoint.
    for (unsigned i=0;i<16;++i)
        if (v.keyboard[i].indexed) progress[i].next=v.progress[i].next;
    v.progress=progress;
    v.program=program;
    v.rejected=rejected;
    v.missing=missing;
    return CLAP_PROCESS_CONTINUE;
}

const clap_plugin_factory_t factory={
    [](const clap_plugin_factory_t*)->uint32_t{return 1;},
    [](const clap_plugin_factory_t*,uint32_t i){return i?nullptr:&descriptor;},
    [](const clap_plugin_factory_t*,const clap_host_t* host,const char* id)->const clap_plugin_t* {
        if (!host || !clap_version_is_compatible(host->clap_version) || !id || std::strcmp(id,descriptor.id)) return nullptr;
        auto* v=new(std::nothrow) Voice;
        if (!v) return nullptr;
        v->host=host;
        v->plugin={&descriptor,v,
            [](const clap_plugin_t* p) {
                auto& v=voice(p);
                if (v.host->get_extension)
                    v.hostState=static_cast<const clap_host_state_t*>(v.host->get_extension(v.host,CLAP_EXT_STATE));
                const ostf_live_vowel_t rows[]={{"a",{770,1230,2650}},{"i",{300,2250,3050}},
                    {"u",{330,860,2300}},{"e",{490,1960,2800}},{"o",{500,940,2490}}};
                ostf_live_bank_t basic{"example","1","vowels","1",1,1,rows,5,{}};
                for (auto& ipa:basic.ipa) ipa="a";
                return selectBank(p,&basic);
            },
            [](const clap_plugin_t* p){delete &voice(p);},
            [](const clap_plugin_t* p,double hz,uint32_t low,uint32_t high){
                auto& v=voice(p);
                if (v.hz || !v.bank || !low || low>high || (hz!=44100 && hz!=48000 && hz!=96000)) return false;
                for (const auto* lines:{&v.lines,&v.alternate})
                    for (const auto& line:*lines) for (const auto& unit:line)
                        if ((unit.runRate && unit.runRate!=hz) ||
                            (unit.level.rate && unit.level.rate!=hz) ||
                            (unit.curve.rate && unit.curve.rate!=hz) ||
                            (unit.accent.rate && unit.accent.rate!=hz)) return false;
                if (!matchesRequirements(v) || !v.resetPlayer(unsigned(hz))) return false;
                if (!v.prepareKeys()) { v.clearKeys(); return false; }
                v.hz=unsigned(hz); v.limit=high; v.outside=0; v.progress={};v.program={};v.rejected={};v.missing={};v.clearPhones();
                return true;
            },
            [](const clap_plugin_t* p){
                auto& v=voice(p);
                for (auto& c:v.checkpoints) c.generation=0;
                v.resetPlayer(v.hz);
                v.clearKeys();
                v.hz=0;
            },
            [](const clap_plugin_t* p){return voice(p).hz!=0;},
            [](const clap_plugin_t*){},
            [](const clap_plugin_t* p){auto& v=voice(p);v.resetPlayer(v.hz);v.outside=0;v.progress={};v.program={};v.rejected={};v.missing={};v.clearPhones();},
            process,
            [](const clap_plugin_t*,const char* id)->const void* {
                if (!std::strcmp(id,CLAP_EXT_AUDIO_PORTS)) return &ports;
                if (!std::strcmp(id,CLAP_EXT_NOTE_PORTS)) return &notes;
                if (!std::strcmp(id,CLAP_EXT_STATE)) return &pins::state;
                if (!std::strcmp(id,OSTF_LIVE_SPECTRUM_V1)) return &spectrumApi<SpectrumMode::direct>;
                if (!std::strcmp(id,OSTF_LIVE_SPECTRUM_V2)) return &spectrumApi<SpectrumMode::cached>;
                if (!std::strcmp(id,OSTF_LIVE_OPENING_V2)) return &openingApi2;
                if (!std::strcmp(id,OSTF_LIVE_OPENING_V1)) return &openingApi;
                if (!std::strcmp(id,OSTF_LIVE_HOLD_V1)) return &holdApi;
                if (!std::strcmp(id,OSTF_LIVE_SUSTAIN_V1)) return &sustainApi;
                if (!std::strcmp(id,OSTF_LIVE_SPECTRUM_V3)) return &spectrumApi<SpectrumMode::tracking>;
                if (!std::strcmp(id,OSTF_LIVE_PHASE_V1)) return &phaseApi;
                if (!std::strcmp(id,OSTF_LIVE_DEPTH_V1)) return &depthApi;
                if (!std::strcmp(id,OSTF_LIVE_STRESS_V1)) return &stressApi;
                if (!std::strcmp(id,OSTF_LIVE_STRESS_JOIN_V1)) return &stressJoinApi;
                if (!std::strcmp(id,OSTF_LIVE_ACCENT_EDITS_V1)) return &accentEditsApi;
                if (!std::strcmp(id,OSTF_LIVE_ACCENT_V1)) return &accentApi;
                if (!std::strcmp(id,OSTF_LIVE_NOTE_ACCENT_V1)) return &noteAccentApi<false>;
                if (!std::strcmp(id,OSTF_LIVE_NOTE_ACCENT_V2)) return &noteAccentApi<true>;
                if (!std::strcmp(id,OSTF_LIVE_NOTE_LEVEL_V1)) return &noteLevelApi;
                if (!std::strcmp(id,OSTF_LIVE_KEY_CHOICES_V4)) return &expressiveChoicesApi;
                if (!std::strcmp(id,OSTF_LIVE_KEY_CHOICES_V3)) return &finiteChoicesApi;
                if (!std::strcmp(id,OSTF_LIVE_KEY_CHOICES_V2)) return &replaceChoicesApi;
                if (!std::strcmp(id,OSTF_LIVE_KEY_CHOICES_V1)) return &choicesApi;
                if (!std::strcmp(id,OSTF_LIVE_KEY_MAP_V1)) return &keyMapApi;
                if (!std::strcmp(id,OSTF_LIVE_KEYBOARD_V1)) return &keyboardApi;
                if (!std::strcmp(id,OSTF_LIVE_MIDI_RUN_V1)) return &midiRunApi;
                if (!std::strcmp(id,OSTF_LIVE_PITCH_V1)) return &pitchApi;
                if (!std::strcmp(id,OSTF_LIVE_ENTRY_V1)) return &entryApi<false>;
                if (!std::strcmp(id,OSTF_LIVE_ENTRY_V2)) return &entryApi<true>;
                if (!std::strcmp(id,OSTF_LIVE_PHRASING_V1)) return &phrasingApi;
                if (!std::strcmp(id,OSTF_LIVE_GLIDE_V1)) return &glideApi;
                if (!std::strcmp(id,OSTF_LIVE_SYNTH_STOP_V1)) return &synthStopApi;
                if (!std::strcmp(id,OSTF_LIVE_NASAL_V1)) return &nasalApi;
                if (!std::strcmp(id,OSTF_LIVE_VOICED_V1)) return &voicedApi;
                if (!std::strcmp(id,OSTF_LIVE_UNVOICED_V1)) return &unvoicedApi;
                if (!std::strcmp(id,OSTF_LIVE_STOP_V1)) return &stopApi;
                if (!std::strcmp(id,OSTF_LIVE_FRICATIVE_V1)) return &fricativeApi;
                if (!std::strcmp(id,OSTF_LIVE_KEY_MODE_V1)) return &keyModeApi;
                if (!std::strcmp(id,OSTF_LIVE_REPLACEMENT_MODE_V1)) return &replacementModeApi;
                if (!std::strcmp(id,OSTF_LIVE_REPLACEMENT_V1)) return &replacementApi;
                if (!std::strcmp(id,OSTF_LIVE_POLYPHONY_V1)) return &polyApi;
                if (!std::strcmp(id,OSTF_LIVE_CLOSURE_V1)) return &closureApi;
                if (!std::strcmp(id,OSTF_LIVE_ARTICULATION_V1)) return &articulationApi;
                if (!std::strcmp(id,OSTF_LIVE_CLOSURE_ROUTES_V1)) return &closureRoutesApi;
                if (!std::strcmp(id,OSTF_LIVE_ROUTING_V1)) return &routingApi;
                if (!std::strcmp(id,OSTF_LIVE_RESOURCES_V1)) return &resourcesApi;
                if (!std::strcmp(id,OSTF_LIVE_VOICE_REQUIREMENTS_V1)) return &voiceRequirements;
                if (!std::strcmp(id,OSTF_LIVE_VOICE_MATCH_V1)) return &voiceMatch;
                if (!std::strcmp(id,OSTF_LIVE_BREATH_CARRY_V1)) return &carryApi;
                if (!std::strcmp(id,OSTF_LIVE_BREATH_INFO_V1)) return &breathQuery;
                if (!std::strcmp(id,OSTF_LIVE_PROGRAM_BREATHS_V1)) return &programBreaths;
                if (!std::strcmp(id,OSTF_LIVE_BREATHS_V1)) return &breaths;
                if (!std::strcmp(id,OSTF_LIVE_SEEK_V1)) return &seekApi;
                if (!std::strcmp(id,OSTF_LIVE_PROGRAMS_V1)) return &programs;
                if (!std::strcmp(id,OSTF_LIVE_RECORDINGS_V1)) return &recordings;
                if (!std::strcmp(id,OSTF_LIVE_LYRICS_V1)) return &lyrics;
                if (!std::strcmp(id,OSTF_LIVE_FORMANTS_V1)) return &selection;
                return nullptr;
            },
            [](const clap_plugin_t*){}
        };
        return &v->plugin;
    }
};
}
extern "C" CLAP_EXPORT const clap_plugin_entry_t clap_entry = {
    CLAP_VERSION, [](const char *){return true;}, [](){},
    [](const char *id)->const void * {return std::strcmp(id,CLAP_PLUGIN_FACTORY_ID) ? nullptr : &factory;}
};
