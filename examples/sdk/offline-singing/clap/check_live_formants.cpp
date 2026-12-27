// SPDX-License-Identifier: MIT
// Windows test host. Only the CLAP C interface crosses the module boundary.
#define NOMINMAX
#include <windows.h>
#include "live_formants.h"
#include "live_recall.hpp"
#include "live_phrase.hpp"
#include "recorded_glide.hpp"
#include "recorded_words.hpp"
#include "recorded_cast.hpp"
#include "recorded_pitch_bank.hpp"
#include "recorded_onset.hpp"
#include "recorded_nasal_link.hpp"
#include "synthetic_words.hpp"
#include "live_history.hpp"
#include "live_score.hpp"
#include <algorithm>
#include <cassert>
#include <chrono>
#include <memory>
#include <cstring>
#include <thread>
#include <cmath>
#include <iostream>
#include <sstream>
#include <fcntl.h>
#include <io.h>
#include <vector>

struct Input {
    std::vector<clap_event_midi_t> events;
    clap_input_events_t list{this,
        [](const clap_input_events_t* l)->uint32_t{return static_cast<Input*>(l->ctx)->events.size();},
        [](const clap_input_events_t* l,uint32_t i){return &static_cast<const Input*>(l->ctx)->events[i].header;}};
    void add(unsigned frame,uint8_t status,uint8_t key,uint8_t value) {
        clap_event_midi_t m{};
        m.header={sizeof(m),frame,CLAP_CORE_EVENT_SPACE_ID,CLAP_EVENT_MIDI,0};
        m.data[0]=status;m.data[1]=key;m.data[2]=value;
        events.push_back(m);
    }
};

// Deliberately fragment state streams across field and UTF-8 boundaries.
struct StateBytes {
    std::vector<uint8_t> bytes;
    size_t pos=0;
    int fault=0;
    clap_ostream_t out{this,[](const clap_ostream_t* st,const void* buffer,uint64_t count)->int64_t {
        auto& b=*static_cast<StateBytes*>(st->ctx);
        if (b.fault) return b.fault==1?0:-1;
        const auto* p=static_cast<const uint8_t*>(buffer);
        const auto n=std::min<uint64_t>(count,3);
        b.bytes.insert(b.bytes.end(),p,p+n);
        return int64_t(n);
    }};
    clap_istream_t in{this,[](const clap_istream_t* st,void* buffer,uint64_t count)->int64_t {
        auto& b=*static_cast<StateBytes*>(st->ctx);
        if (b.fault && b.pos>=8) return -1;
        if (!count || b.pos==b.bytes.size()) return 0;
        *static_cast<uint8_t*>(buffer)=b.bytes[b.pos++];
        return 1;
    }};
    StateBytes()=default;
    StateBytes(const StateBytes&)=delete;
    StateBytes& operator=(const StateBytes&)=delete;
};
const clap_plugin_state_t* stateOf(const clap_plugin_t* p) {
    return static_cast<const clap_plugin_state_t*>(p->get_extension(p,CLAP_EXT_STATE));
}

int main(int argc,char** argv) {
    const bool legacy=argc==3 && std::string(argv[2])=="--legacy-breaths";
    const bool scoreInput=argc==3 && std::string(argv[2])=="--score";
    const bool phaseInput=argc==3 && std::string(argv[2])=="--phase";
    const bool alveolar=argc==3 && std::string(argv[2])=="--nasal-n";
    const bool prefixInput=alveolar || (argc==3 && std::string(argv[2])=="--nasal-m");
    const bool nasalInput=prefixInput || (argc==3 && std::string(argv[2])=="--nasal");
    const bool synthNoise=argc==3 && std::string(argv[2])=="--generated-unvoiced";
    const bool unvoiced=synthNoise || (argc==3 && std::string(argv[2])=="--unvoiced");
    const bool generatedStops=synthNoise || (argc==3 && std::string(argv[2])=="--generated-stops");
    const bool stopInput=unvoiced || generatedStops || (argc==3 && std::string(argv[2])=="--stops");
    const bool englishNasals=argc==3 && std::string(argv[2])=="--english-nasals";
    const bool syntheticNasals=argc==3 && std::string(argv[2])=="--synthetic-nasals";
    const bool voicedInput=argc==3 && std::string(argv[2])=="--isolated-voiced";
    const bool wordInput=argc==3 && std::string(argv[2])=="--synthetic-words";
    const bool spectrumInput=wordInput || voicedInput || syntheticNasals || englishNasals || stopInput || nasalInput || (argc==3 && std::string(argv[2])=="--spectrum");
    const bool tracking=argc==3 && std::string(argv[2])=="--recordings-tracking";
    const bool recordedSpectrum=tracking || (argc==3 && std::string(argv[2])=="--recordings-spectrum");
    const bool recallTracking=argc==3 && std::string(argv[2])=="--recordings-tracking-air";
    assert(argc==2 || recallTracking || legacy || recordedSpectrum || spectrumInput || phaseInput || scoreInput || (argc==3 && (std::string(argv[2])=="--recordings" || std::string(argv[2])=="--recordings-air" || std::string(argv[2])=="--breaths")));
    const auto dll=LoadLibraryA(argv[1]);
    assert(dll);
    auto* entry=reinterpret_cast<const clap_plugin_entry_t*>(GetProcAddress(dll,"clap_entry"));
    assert(entry && entry->init(argv[1]));
    auto* factory=static_cast<const clap_plugin_factory_t*>(entry->get_factory(CLAP_PLUGIN_FACTORY_ID));
    assert(factory && factory->get_plugin_count(factory)==1);
    const auto* desc=factory->get_plugin_descriptor(factory,0);
    unsigned dirty=0;
    const clap_host_t host{CLAP_VERSION,&dirty,"Independent test","Example","","1",
        [](const clap_host_t*,const char* name)->const void*{
            static const clap_host_state_t state{[](const clap_host_t* h){++*static_cast<unsigned*>(h->host_data);}};
            return std::strcmp(name,CLAP_EXT_STATE)?nullptr:&state;
        },
        [](const clap_host_t*){},[](const clap_host_t*){},[](const clap_host_t*){}};
    const auto* p=factory->create_plugin(factory,&host,desc->id);
    assert(p && p->init(p));
    const auto ext=[&](const char* name){return p->get_extension(p,name);};
    const auto* api=static_cast<const ostf_live_formants_t*>(ext(OSTF_LIVE_FORMANTS_V1));
    const auto* lyrics=static_cast<const ostf_live_lyrics_t*>(ext(OSTF_LIVE_LYRICS_V1));
    const auto* programs=static_cast<const ostf_live_programs_t*>(ext(OSTF_LIVE_PROGRAMS_V1));
    const auto* seek=static_cast<const ostf_live_seek_t*>(ext(OSTF_LIVE_SEEK_V1));
    assert(lyrics && programs && seek);
    const auto* notes=static_cast<const clap_plugin_note_ports_t*>(ext(CLAP_EXT_NOTE_PORTS));
    const auto* ports=static_cast<const clap_plugin_audio_ports_t*>(ext(CLAP_EXT_AUDIO_PORTS));
    clap_note_port_info_t note{};
    clap_audio_port_info_t bus{};
    assert(api && notes && ports && notes->get(p,0,true,&note) && ports->get(p,0,false,&bus));
    assert(note.supported_dialects==CLAP_NOTE_DIALECT_MIDI && bus.channel_count==1);
    const ostf_live_vowel_t rows[]={{"a",{770,1230,2650}},{"i",{300,2250,3050}},
        {"u",{330,860,2300}},{"e",{490,1960,2800}},{"o",{500,940,2490}}};
    ostf_live_bank_t config{"lead","1","vowels","1",.94,1.23,rows,5,{}};
    for (auto& ipa:config.ipa) ipa="a";
    config.ipa[1]="i";
    const auto* match=static_cast<const ostf_live_voice_match_t*>(ext(OSTF_LIVE_VOICE_MATCH_V1));
    const ostf_live_identity_t lead{"lead","1","vowels","1"};
    if (!legacy) assert(match);
    if (scoreInput) {
        using namespace ostf_example;
        _setmode(_fileno(stdin),_O_BINARY);
        try {
            LiveScore source(std::cin);
            for (unsigned hz:{44100,48000,96000}) {
                LiveTempo clock;
                assert(clock.prepare(hz,source.ppq,source.tempo)==LiveTempo::Result::ok);
                LivePhrase line;
                assert(line.prepare(clock,1,source.notes).issue==LivePhrase::Issue::ok);
                LiveRecall::Parts parts{};
                parts[0][0].lyrics=line.rows;
                std::vector<LiveTempo::Event> events;
                assert(api->select(p,&config) && !match->pin(p,1,0,OSTF_VOICE_SYNTH,&lead));
                auto result=LiveRecall::restore(p,&config,parts,line.events,events);
                if (result.issue!=LiveRecall::Issue::ok) {
                    std::cerr<<"score row "<<result.row<<" detail "<<result.detail<<"\n";
                    throw std::invalid_argument("score preparation rejected");
                }
                if (source.bindPitch(p,1,0,hz)!=OSTF_LIVE_OK)
                    throw std::invalid_argument("pitch binding rejected");
                const auto* query=static_cast<const ostf_live_glide_t*>(ext(OSTF_LIVE_GLIDE_V1));
                const auto* pitchApi=static_cast<const ostf_live_pitch_t*>(ext(OSTF_LIVE_PITCH_V1));
                const auto* accentApi=static_cast<const ostf_live_accent_t*>(ext(OSTF_LIVE_ACCENT_V1));
                if (source.curves.front().active()) {
                    assert(accentApi && accentApi->set(p,1,0,0,hz,0,10,1)==OSTF_LIVE_ARGUMENT);
                    assert(!p->activate(p,hz==48000?44100:48000,1,8192));
                    const ostf_live_point_t duplicate[]={{0,0},{0,100}};
                    assert(pitchApi->set(p,1,0,0,hz,0,512,true,duplicate,2)==OSTF_LIVE_TIMING);
                }
                assert(p->activate(p,hz,1,8192) && p->start_processing(p));
                assert(pitchApi->set(p,1,0,0,hz,0,0,false,nullptr,0)==OSTF_LIVE_ACTIVE);
                LiveTimeline timeline(p);
                const auto anchor=source.notes.front().start;
                const auto middle=anchor+(source.notes.front().end-anchor)/2;
                assert(anchor && clock.prime(timeline,1,events,{0,anchor,middle})==LiveTempo::Result::ok);
                int64_t start,end;
                assert(clock.frame(anchor,start)==LiveTempo::Result::ok);
                assert(clock.frame(source.notes.back().end,end)==LiveTempo::Result::ok);
                assert(end>start+2048 && end<10*hz);
                std::vector<float> pcm(end);
                auto render=[&](unsigned at,float* dst,unsigned n){
                    clap_event_transport_t t{};
                    t.flags=CLAP_TRANSPORT_IS_PLAYING|CLAP_TRANSPORT_HAS_SECONDS_TIMELINE;
                    t.song_pos_seconds=clap_sectime(at)*CLAP_SECTIME_FACTOR/hz;
                    assert(timeline.render(&t,1,dst,n,0)==LiveTimeline::Result::ok);
                };
                unsigned pos=0;
                auto until=[&](unsigned stop) {
                    while (pos<stop) {
                        const unsigned n=std::min(113u,stop-pos);
                        render(pos,pcm.data()+pos,n);
                        pos+=n;
                    }
                };
                const auto& first=source.notes.front();
                for (unsigned part:{1,2,3}) {
                    int64_t sample;
                    assert(clock.frame(first.start+(first.end-first.start)*part/4,sample)==LiveTempo::Result::ok);
                    until(unsigned(sample));
                    double midi=0;
                    uint32_t left=0;
                    assert(query->pitch(p,1,&midi,&left));
                    std::cout<<"PITCH "<<hz<<" "<<part<<" "<<(midi-line.rows.front().key)*100<<"\n";
                }
                until(unsigned(end));
                ostf_live_progress_t status{};
                assert(lyrics->progress(p,1,&status) && status.next==line.rows.size());
                std::array<float,2048> tail{};
                render(unsigned(start),tail.data(),tail.size());
                assert(std::equal(tail.begin(),tail.end(),pcm.begin()+start));
                assert(std::any_of(tail.begin(),tail.end(),[](float x){return x!=0;}));
                int64_t inside=0;
                assert(clock.frame(middle,inside)==LiveTempo::Result::ok && inside+2048<=end);
                render(unsigned(inside),tail.data(),tail.size());
                assert(std::equal(tail.begin(),tail.end(),pcm.begin()+inside));
                std::cout<<"PASS score "<<hz<<" "<<line.rows.size()<<" "<<line.rows[0].key
                         <<" "<<line.rows[0].pickup<<" "<<end<<"\n";
                p->stop_processing(p);p->deactivate(p);
                if (source.curves.front().active()) {
                    const bool accent=source.curves.front().accent!=0;
                    if (accent) {
                        assert(accentApi->set(p,1,0,0,0,0,0,0)==OSTF_LIVE_OK);
                    } else {
                        assert(pitchApi->set(p,1,0,0,hz,0,0,false,nullptr,0)==OSTF_LIVE_OK);
                    }
                    assert(p->activate(p,hz,1,8192) && p->start_processing(p));
                    LiveTimeline dry(p);
                    assert(clock.prime(dry,1,events,{0})==LiveTempo::Result::ok);
                    std::vector<float> reference(end);
                    for (unsigned i=0;i<reference.size();i+=257) {
                        clap_event_transport_t t{};
                        t.flags=CLAP_TRANSPORT_IS_PLAYING|CLAP_TRANSPORT_HAS_SECONDS_TIMELINE;
                        t.song_pos_seconds=clap_sectime(i)*CLAP_SECTIME_FACTOR/hz;
                        assert(dry.render(&t,1,reference.data()+i,std::min(257u,unsigned(reference.size())-i),0)
                               ==LiveTimeline::Result::ok);
                    }
                    assert(std::equal(pcm.begin(),pcm.begin()+start,reference.begin()));
                    if (accent) {
                        int64_t a,b;
                        assert(clock.frame(source.curves.front().accentBegin,a)==LiveTempo::Result::ok);
                        assert(clock.frame(source.curves.front().accentEnd,b)==LiveTempo::Result::ok);
                        assert(std::equal(pcm.begin(),pcm.begin()+a,reference.begin()));
                        assert(std::equal(pcm.begin()+b,pcm.end(),reference.begin()+b));
                    }
                    std::cout<<"CHANGED "<<hz<<" "<<(pcm!=reference)<<"\n";
                    p->stop_processing(p);p->deactivate(p);
                }
                assert(match->unpin(p,1,0));
            }
        } catch (const std::invalid_argument& e) {
            std::cerr<<e.what()<<"\n";
            p->destroy(p);entry->deinit();FreeLibrary(dll);
            return 2;
        }
        p->destroy(p);entry->deinit();FreeLibrary(dll);
        return 0;
    }
    if (argc==2) {
        assert(api->select(p,&config));
        assert(!match->check(p,16,0,OSTF_VOICE_SYNTH,&lead));
        assert(match->check(p,16,1,OSTF_VOICE_SYNTH,&lead)==OSTF_VOICE_ABSENT);
        assert(match->check(p,17,0,OSTF_VOICE_SYNTH,&lead)==OSTF_VOICE_ARGUMENT);
        assert(match->check(p,1,0,0,&lead)==OSTF_VOICE_ARGUMENT);
        assert(match->check(p,1,0,OSTF_VOICE_SYNTH,nullptr)==OSTF_VOICE_ARGUMENT);
        auto expected=lead;
        expected.bank_version="";
        assert(match->pin(p,1,0,OSTF_VOICE_SYNTH,&expected)==OSTF_VOICE_ARGUMENT);
        char name[]="lead";
        expected=lead;
        expected.singer=name;
        assert(!match->pin(p,1,0,OSTF_VOICE_SYNTH,&expected));
        name[0]='L'; // the pin must own a copy
        assert(match->check(p,1,0,OSTF_VOICE_SYNTH,&expected)==OSTF_VOICE_SINGER);
        expected={"other","2","other-bank","2"};
        assert(match->pin(p,1,0,OSTF_VOICE_RECORDED,&expected)==31);
        assert(p->activate(p,48000,1,256));
        assert(match->check(p,1,0,OSTF_VOICE_SYNTH,&lead)==OSTF_VOICE_ACTIVE);
        assert(!match->unpin(p,1,0));
        p->deactivate(p);
        auto replacement=config;
        replacement.bank_version="2";
        assert(api->select(p,&replacement));
        assert(match->check(p,1,0,OSTF_VOICE_SYNTH,&lead)==OSTF_VOICE_BANK_VERSION);
        assert(!p->activate(p,48000,1,256));
        assert(api->select(p,&config) && p->activate(p,48000,1,256));
        p->deactivate(p);
        assert(match->unpin(p,1,0));
        assert(dirty==2);
        const auto* state=stateOf(p);
        assert(state);
        StateBytes empty,stored;
        assert(state->save(p,&empty.out) && empty.bytes.size()==44);
        auto named=config;
        named.singer="singer-voz";
        assert(api->select(p,&named));
        auto spec=lead;
        spec.singer=named.singer;
        assert(!match->pin(p,16,0,OSTF_VOICE_SYNTH,&spec));
        assert(state->save(p,&stored.out));
        assert(state->load(p,&empty.in));
        assert(state->load(p,&stored.in));
        assert(dirty==3);
        for (unsigned hz:{44100,48000,96000}) {
            using Plan=ostf_example::LiveTimeline;
            auto* keys=factory->create_plugin(factory,&host,desc->id);
            assert(keys && keys->init(keys) && api->select(keys,&config));
            const auto* mode=static_cast<const ostf_live_polyphony_t*>(keys->get_extension(keys,OSTF_LIVE_POLYPHONY_V1));
            const auto* close=static_cast<const ostf_live_closure_t*>(keys->get_extension(keys,OSTF_LIVE_CLOSURE_V1));
            assert(mode && close && mode->enable(keys,true) && close->enable(keys,1,true));
            assert(keys->activate(keys,hz,1,8192) && keys->start_processing(keys));
            assert(!mode->enable(keys,false));
            auto plan=std::make_unique<Plan>(keys);
            auto play=[&](unsigned version,const std::vector<Plan::Midi>& score){
                assert(plan->prime(hz,version,score,{0,3200}));
                clap_event_transport_t t{};
                t.flags=CLAP_TRANSPORT_IS_PLAYING|CLAP_TRANSPORT_HAS_SECONDS_TIMELINE;
                std::vector<float> audio(8192),seek(2048);
                assert(plan->render(&t,version,audio.data(),8192,0)==Plan::Result::ok);
                t.song_pos_seconds=clap_sectime(3200)*CLAP_SECTIME_FACTOR/hz;
                assert(plan->render(&t,version,seek.data(),2048,0)==Plan::Result::ok);
                assert(std::equal(seek.begin(),seek.end(),audio.begin()+3200));
                return audio;
            };
            const auto lower=play(1,{{0,0x90,60,62},{1200,0xb0,11,87},{1600,0xe0,0,74},
                                    {2400,0xb0,24,60},{4500,0x80,60,0}});
            const auto upper=play(2,{{700,0x90,67,63},{1200,0xb0,11,87},{1600,0xe0,0,74},
                                    {5700,0xb0,120,0}});
            const auto both=play(3,{{0,0x90,60,62},{700,0x90,67,63},{1200,0xb0,11,87},
                                   {1600,0xe0,0,74},{2400,0xb0,24,60},{4500,0x80,60,0},{5700,0xb0,120,0}});
            assert(std::any_of(lower.begin()+1000,lower.begin()+2300,[](float x){return x!=0;}));
            assert(std::any_of(upper.begin()+3200,upper.begin()+5500,[](float x){return x!=0;}));
            for (unsigned j=0;j<both.size();++j)
                assert(both[j]==std::clamp(lower[j]+upper[j],-1.f,1.f));
            uint32_t rejected=99;
            assert(mode->rejected(keys,&rejected) && !rejected);
            plan.reset();
            const auto* replacement=static_cast<const ostf_live_replacement_t*>(
                keys->get_extension(keys,OSTF_LIVE_REPLACEMENT_V1));
            assert(replacement && !replacement->enable(keys,true));
            Input chords;
            for (unsigned key=50;key<66;++key) chords.add(0,0x90,uint8_t(key),24);
            chords.add(3100,0x91,70,85);
            chords.add(3201,0x80,50,0);
            chords.add(3210,0xb0,120,0);
            std::vector<float> buffer(8192);
            float* dst=buffer.data();
            clap_audio_buffer_t bus{};
            bus.data32=&dst;bus.channel_count=1;
            clap_process_t block{};
            block.frames_count=8192;block.audio_outputs_count=1;block.audio_outputs=&bus;
            block.in_events=&chords.list;
            keys->reset(keys);
            assert(keys->process(keys,&block)!=CLAP_PROCESS_ERROR);
            assert(mode->rejected(keys,&rejected) && rejected==1);
            assert(std::all_of(buffer.begin()+4000,buffer.end(),[](float x){return x==0;}));
            using Resources=ostf_example::LiveResources;
            Resources::Reference strict;
            assert(Resources::capture(strict,keys,65536).issue==Resources::Issue::ok);
            keys->stop_processing(keys);keys->deactivate(keys);
            assert(mode->enable(keys,false) && !replacement->enable(keys,true));
            assert(mode->enable(keys,true) && replacement->enable(keys,true));
            assert(keys->activate(keys,hz,1,8192) && keys->start_processing(keys));
            assert(strict->check(keys).issue==Resources::Issue::mismatch);
            assert(keys->process(keys,&block)!=CLAP_PROCESS_ERROR);
            uint32_t taken=0,owner=0,key=0;
            assert(replacement->read(keys,&taken,&owner,&key) && taken==1 && owner==1 && key==50);
            assert(mode->rejected(keys,&rejected) && rejected==0);
            assert(std::any_of(buffer.begin()+4000,buffer.end(),[](float x){return x!=0;}));
            std::vector<Plan::Midi> crowded;
            for (const auto& m:chords.events)
                crowded.push_back({m.header.time,m.data[0],m.data[1],m.data[2]});
            plan=std::make_unique<Plan>(keys);
            assert(play(4,crowded)==buffer);
            plan.reset();
            keys->stop_processing(keys);keys->deactivate(keys);
            const ostf_live_unit_t lastRow{70,"next",nullptr,"ja",nullptr,"i",-1,0,0};
            assert(lyrics->prepare(keys,2,&lastRow,1,nullptr)==OSTF_LIVE_OK);
            assert(keys->activate(keys,hz,1,8192) && keys->start_processing(keys));
            assert(keys->process(keys,&block)!=CLAP_PROCESS_ERROR);
            ostf_live_progress_t consumed{};
            assert(lyrics->progress(keys,2,&consumed) && consumed.next==1);
            assert(replacement->read(keys,&taken,&owner,&key) && taken==1 && owner==1 && key==50);
            chords.events.clear();
            assert(keys->process(keys,&block)!=CLAP_PROCESS_ERROR);
            assert(replacement->read(keys,&taken,&owner,&key) && !taken && !owner && !key);
            std::cout<<"PASS replacement "<<hz<<" default, channel, seek, lyric and identity"<<std::endl;
            keys->stop_processing(keys);keys->deactivate(keys);
            using Recall=ostf_example::LiveRecall;
            using Clock=ostf_example::LiveTempo;
            using Code=Clock::Result;
            assert(!match->pin(keys,1,0,OSTF_VOICE_SYNTH,&lead));
            assert(!match->pin(keys,2,0,OSTF_VOICE_SYNTH,&lead));
            Recall::Parts parts{};
            std::vector<Clock::Event> saved,ready;
            for (unsigned n=50;n<66;++n) {
                parts[0][0].lyrics.push_back({n,"held",nullptr,"ja",nullptr,"a",-1,0,0});
                saved.push_back({0,0x90,uint8_t(n),24});
            }
            parts[1][0].lyrics={lastRow,{71,"new",nullptr,"ja",nullptr,"u",-1,0,0},
                                        {71,"next",nullptr,"ja",nullptr,"a",-1,0,0}};
            saved.insert(saved.end(),{{16,0x80,50,0},{17,0x91,70,85},{24,0x91,71,88},
                {25,0x81,70,0},{26,0xb0,120,0},{32,0xb1,22,71},{60,0x81,71,0}});
            assert(replacement->enable(keys,false));
            assert(Recall::restore(keys,&config,parts,saved,ready).issue==Recall::Issue::lyric);
            assert(replacement->enable(keys,true));
            auto bad=saved;
            bad[21].b=70;
            auto staleParts=parts;
            staleParts[1][0].lyrics.back().key=70;
            assert(Recall::restore(keys,&config,staleParts,bad,ready).issue==Recall::Issue::lyric);
            assert(Recall::restore(keys,&config,parts,saved,ready).issue==Recall::Issue::ok);
            assert(!ready[17].displaced && ready[18].displaced==128+70+1);
            Clock tempo;
            assert(tempo.prepare(hz,480,{{0,120},{20,80}})==Code::ok);
            assert(keys->activate(keys,hz,1,8192) && keys->start_processing(keys));
            auto frame=[&](uint64_t tick) {
                int64_t f;
                assert(tempo.frame(tick,f)==Code::ok);
                return unsigned(f);
            };
            for (const auto& e:saved) chords.add(frame(e.tick),e.status,e.a,e.b);
            assert(keys->process(keys,&block)!=CLAP_PROCESS_ERROR);
            assert(replacement->read(keys,&taken,&owner,&key) && taken==1 && owner==2 && key==70);
            assert(lyrics->progress(keys,2,&consumed) && consumed.next==3);
            assert(std::any_of(buffer.begin()+frame(40),buffer.begin()+frame(56),[](float x){return x!=0;}));
            plan=std::make_unique<Plan>(keys);
            auto stale=ready;
            stale[18].displaced=51;
            assert(tempo.prime(*plan,1,stale,{0})==Code::lyric);
            stale=ready;
            stale[0].replace=false;
            assert(tempo.prime(*plan,1,stale,{0})==Code::unavailable);
            Clock merged(Clock::Order::perChannel);
            assert(merged.prepare(hz,480,{{0,120},{20,80}})==Code::ok);
            stale=ready;
            stale[17].advance48=600; // crosses the other channel's release
            assert(merged.prime(*plan,1,stale,{0})==Code::lyric);
            assert(tempo.prime(*plan,1,ready,{0,23,27,34})==Code::ok);
            clap_event_transport_t transport{};
            transport.flags=CLAP_TRANSPORT_IS_PLAYING|CLAP_TRANSPORT_HAS_SECONDS_TIMELINE;
            std::vector<float> restored(8192);
            assert(plan->render(&transport,1,restored.data(),8192,0)==Plan::Result::ok);
            assert(restored==buffer);
            for (unsigned tick:{23,27,34}) {
                const auto start=frame(tick);
                transport.song_pos_seconds=clap_sectime(start)*CLAP_SECTIME_FACTOR/hz;
                std::array<float,2048> clip{};
                assert(plan->render(&transport,1,clip.data(),clip.size(),0)==Plan::Result::ok);
                assert(std::equal(clip.begin(),clip.end(),buffer.begin()+start));
            }
            plan.reset();
            std::cout<<"PASS saved takeover "<<hz<<" release, CC22, tempo, ownership and seeks"<<std::endl;
            keys->stop_processing(keys);keys->deactivate(keys);keys->destroy(keys);
            std::cout<<"PASS polyphony "<<hz<<" same-channel sum, closure, bend, expression and seek"<<std::endl;
        }
        StateBytes broken;
        broken.fault=1;
        assert(!state->save(p,&broken.out));
        broken.fault=2;
        assert(!state->save(p,&broken.out));
        for (int test=0;test<5;++test) {
            broken.bytes=stored.bytes;
            broken.pos=0;
            broken.fault=0;
            if (test==0) broken.bytes.pop_back();
            if (test==1) broken.bytes[7]='2';
            if (test==2) broken.bytes[42]^=1;
            if (test==3) broken.bytes.push_back(7);
            if (test==4) broken.fault=1;
            assert(!state->load(p,&broken.in));
            StateBytes intact;
            assert(state->save(p,&intact.out) && intact.bytes==stored.bytes);
        }
        assert(match->unpin(p,16,0) && api->select(p,&config));
        std::cout<<"PASS state short streams, dirty, errors and rollback\n";
        std::cout<<"PASS voice match synth, copied pin, mismatch mask, refusal and recovery\n";
    }
    Input input;
    clap_audio_buffer_t output{};
    output.channel_count=1;
    clap_process_t block{};
    block.steady_time=-1;
    block.audio_outputs=&output;
    block.audio_outputs_count=1;
    block.in_events=&input.list;
    auto process=[&](float* dst,unsigned n){
        output.data32=&dst;
        block.frames_count=n;
        return p->process(p,&block);
    };
    if (wordInput) {
        using namespace ostf::singing;
        using Words=ostf_example::SyntheticWords;
        using Recall=ostf_example::LiveRecall;
        using Map=ostf_example::LiveTempo;
        using Plan=ostf_example::LiveTimeline;
        const LexiconKey dict{"english","1","main"};
        auto voice=splitEnglishWord(dict,"en","voice",{"V","OY1","S"});
        auto rain=splitEnglishWord(dict,"en","rain",{"R","EY1","N"});
        assert(voice.issue==EnglishWord::Issue::ok && rain.issue==EnglishWord::Issue::ok);
        std::vector<LexiconEntry> entries{voice.entry,rain.entry};
        std::vector<Words::Word> words{
            {{"声","voice","en"},dict,{{0,360,65,108,10,{60,300},{{1,"OY","o i"}}}}},
            {{"rain",{},"en"},dict,{{360,660,67,100,11,{420,600},{{1,"EY","e i"}}}}},
            {{"this",{},"en","ipa",{"ð","ɪ","z"}},{},{{780,1020,65,108,12,{},{{1,"ɪ","i"}}}}}};
        for (unsigned hz:{44100,48000,96000}) {
            Map map;
            assert(map.prepare(hz,480,{{0,120},{480,80}})==Map::Result::ok);
            Words line;
            auto plural=splitEnglishWord(dict,"en","voices",{"V","OY1","S","IH0","Z"});
            assert(plural.issue==EnglishWord::Issue::ok);
            Words::Word multi{{"voices",{},"en"},dict,
                {{0,300,65,108,1,{},{{1,"OY","o i"}}},{300,540,67,107,2,{},{{1,"IH","i"}}}}};
            assert(line.prepare(map,1,{multi},{plural.entry}).issue==Words::Issue::ok);
            assert(line.positions().size()==6 && line.positions()[3].syllable==1 &&
                   line.slot().stops[3].frames48 && line.slot().voiced[5]=="z");
            multi.notes.pop_back();
            assert(line.prepare(map,1,{multi},{plural.entry}).issue==Words::Issue::assignment);
            assert(line.prepare(map,1,words,entries).issue==Words::Issue::ok);
            assert(line.readings()[0].source==WordPronunciation::Source::reading &&
                   line.readings()[0].stress[0]==LexicalStress::primary &&
                   line.readings()[1].source==WordPronunciation::Source::display &&
                   line.readings()[2].source==WordPronunciation::Source::manual);
            auto bad=words;
            bad[0].notes[0].approvals.clear();
            auto r=line.prepare(map,1,bad,entries);
            assert(r.issue==Words::Issue::proposal && r.index==1 && r.target=="o i");
            bad=words;bad[0].notes[0].approvals[0].source="AW";
            assert(line.prepare(map,1,bad,entries).issue==Words::Issue::stale);
            bad=words;bad[0].dictionary.version="2";
            assert(line.prepare(map,1,bad,entries).lookup==WordPronunciation::Issue::version);
            bad=words;bad[0].notes[0].cuts={60,355};
            assert(line.prepare(map,1,bad,entries).issue==Words::Issue::timing);
            bad=words;bad[2].lyric.symbols[2]="?";
            assert(line.prepare(map,1,bad,entries).issue==Words::Issue::phone);
            auto& slot=line.slot();
            assert(slot.lyrics.size()==11 && slot.stops[3].frames48==3000 &&
                   !std::strcmp(slot.lyrics[0].text,"声") && !std::strcmp(slot.lyrics[3].reading,"voice"));
            assert(slot.voiced[0]=="v" && slot.voiced[4]=="ɹ" && slot.nasals[7]=="n" &&
                   slot.voiced[8]=="ð" && slot.voiced[10]=="z");
            const unsigned ticks[]={0,60,220,300,360,420,547,600,780,818,982};
            for (unsigned i=0;i<11;++i) assert(line.positions()[i].start==ticks[i]);
            Recall::Parts parts{};
            assert(api->select(p,&config));
            assert(!lyrics->prepare(p,1,slot.lyrics.data(),uint32_t(slot.lyrics.size()),nullptr));
            assert(!match->pin(p,1,0,OSTF_VOICE_SYNTH,&lead));
            parts[0][0]=slot;
            std::vector<Map::Event> ready;
            auto at=[&](unsigned tick) {return unsigned(std::nearbyint(
                double(tick<=480?50*tick:24000+75*(tick-480))*hz/48000));};
            Words marked;
            auto markedWords=words;
            markedWords[0].applyStress=markedWords[1].applyStress=true;
            markedWords[1].notes[0].stress=LexicalStress::unspecified;
            assert(marked.prepare(map,1,markedWords,entries).issue==Words::Issue::ok);
            assert(!marked.slot().stress[5].kind);
            markedWords[1].notes[0].stress=LexicalStress::secondary;
            markedWords[2].notes[0].stress=LexicalStress::unstressed;
            auto shortWord=markedWords;
            shortWord[2].notes[0].cuts={820,830};
            assert(marked.prepare(map,1,shortWord,entries).issue==Words::Issue::stress);
            assert(marked.prepare(map,1,markedWords,entries).issue==Words::Issue::ok);
            const auto& marks=marked.slot().stress;
            assert(slot.stress.empty() && marks.size()==11 && marks[1].duration48==12000 &&
                   marks[1].kind==2 && marks[2].join && marks[5].duration48==12000 &&
                   marks[5].kind==3 && marks[6].join && marks[9].kind==1 && !marks[9].join);
            parts[0][0]=marked.slot();
            auto incorrect=line.events();
            incorrect[2].status=0x90; incorrect[2].a=65; incorrect[2].b=108;
            assert(Recall::restore(p,&config,parts,incorrect,ready).issue==Recall::Issue::lyric);
            parts[0][0].stress[2].duration48--;
            assert(Recall::restore(p,&config,parts,line.events(),ready).detail==OSTF_LIVE_TIMING);
            parts[0][0]=slot;
            std::vector<float> dry(at(1080));
            std::vector<float> reference(at(1080)),actual(reference.size());
            for (unsigned mode:{0,1,2}) {
                if (mode==1) parts[0][0]=marked.slot();
                const auto restored=Recall::restore(p,&config,parts,line.events(),ready);
                if (restored.issue!=Recall::Issue::ok)
                    std::cerr<<"restore "<<int(restored.issue)<<" row "<<restored.row<<" issue "<<restored.detail<<std::endl;
                assert(restored.issue==Recall::Issue::ok);
                assert(p->activate(p,hz,1,8192) && p->start_processing(p));
                auto plan=std::make_unique<Plan>(p);
                auto read=[&](unsigned pos,float* dst,unsigned n) {
                    clap_event_transport_t tr{};
                    tr.flags=CLAP_TRANSPORT_IS_PLAYING|CLAP_TRANSPORT_HAS_SECONDS_TIMELINE;
                    tr.song_pos_seconds=clap_sectime(pos)*CLAP_SECTIME_FACTOR/hz;
                    assert(plan->render(&tr,plan->planRevision(),dst,n,0)==Plan::Result::ok);
                };
                if (mode!=2) {
                    std::vector<Plan::Midi> manual{
                        {0,0x90,65,108},{at(60),0xb0,22,65},{at(220),0xb0,22,65},{at(300),0x90,65,108},
                        {at(360),0x80,65,0},{at(360),0x90,67,100},{at(420),0xb0,22,67},
                        {at(547),0xb0,22,67},{at(600),0xb0,22,67},{at(660),0x80,67,0},
                        {at(780),0x90,65,108},{at(818),0xb0,22,65},{at(982),0xb0,22,65},{at(1020),0x80,65,0}};
                    assert(plan->prime(hz,1,manual,{0}));
                    read(0,mode?reference.data():dry.data(),unsigned(reference.size()));
                } else {
                    Map stale;
                    assert(stale.prepare(hz,480,{{0,120}})==Map::Result::ok);
                    assert(stale.prime(*plan,1,ready,{0})==Map::Result::stale);
                    assert(map.prime(*plan,2,ready,{0,60,300,360,480,547,720,905})==Map::Result::ok);
                    for (unsigned i=0;i<actual.size();i+=113)
                        read(i,actual.data()+i,std::min(113u,unsigned(actual.size())-i));
                    assert(actual==reference);
                    for (auto pos:line.positions()) {
                        const unsigned a=at(unsigned(pos.start)),b=at(unsigned(pos.end));
                        assert(std::any_of(actual.begin()+a+(b-a)/3,actual.begin()+b,
                            [](float x){return std::abs(x)>.001f;}));
                    }
                    assert(std::all_of(actual.begin()+at(720),actual.begin()+at(780),[](float x){return !x;}));
                    for (unsigned tick:{60,300,360,480,547,720,905}) {
                        std::array<float,512> clip{};
                        read(at(tick),clip.data(),clip.size());
                        assert(std::equal(clip.begin(),clip.end(),reference.begin()+at(tick)));
                    }
                }
                p->stop_processing(p);p->deactivate(p);
            }
            // Past the crossfade both packets must follow one stress clock.
            double worst=0;
            auto compare=[&](unsigned begin,unsigned end,LexicalStress kind,unsigned duration) {
                const VocalStress stress{kind,0,duration};
                unsigned checked=0;
                for (unsigned i=at(begin)+hz/50;i<at(end)-hz/100;++i) {
                    if (std::abs(dry[i])<.01f) continue;
                    const auto local=double(i-at(begin))*48000./hz;
                    const auto expected=dry[i]*stress.gain(local);
                    worst=std::max(worst,std::abs(actual[i]-expected));
                    ++checked;
                }
                assert(checked>hz/50);
            };
            compare(60,300,LexicalStress::primary,12000);
            compare(420,600,LexicalStress::secondary,12000);
            compare(818,982,LexicalStress::unstressed,12300);
            assert(worst<.00001);
            assert(std::equal(actual.begin(),actual.begin()+at(60),dry.begin()));
            assert(std::equal(actual.begin()+at(720),actual.begin()+at(818),dry.begin()+at(720)));
            assert(!std::equal(actual.begin()+at(244),actual.begin()+at(282),dry.begin()+at(244)));
            std::cout<<"PASS connected stress "<<hz<<" worst "<<worst<<std::endl;
            // Sustain through CC22. The finite /s/ is outside the loop,
            // but consumes time on the original note's pitch curve.
            using Kind=PitchGesture::Kind;
            auto pitched=markedWords;
            pitched[2].lyric={"sing",{},"en","ipa",{"s","ɪ","ŋ"}};
            auto& v=pitched[0].notes[0].pitch;
            v.points={{0,-30},{60,0},{150,65},{290,-40}};
            auto& rainCurve=pitched[1].notes[0].pitch;
            rainCurve.linear=true;
            rainCurve.spans={{Kind::vibrato,360,660,.75}};
            auto& sing=pitched[2].notes[0].pitch;
            sing.linear=true;
            sing.points={{780,-100},{900,80},{1020,10}};
            Words tuned;
            assert(tuned.prepare(map,1,pitched,entries).issue==Words::Issue::ok);
            auto invalid=pitched;
            invalid[1].notes[0].pitch.points={{360,10}};
            assert(tuned.prepare(map,1,invalid,entries).issue==Words::Issue::pitch);
            invalid=pitched;
            invalid[0].notes[0].pitch.points={{1,0},{1,100}};
            assert(tuned.prepare(map,1,invalid,entries).issue==Words::Issue::pitch);
            invalid[0].notes[0].pitch.points={{0,2401}};
            assert(tuned.prepare(map,1,invalid,entries).issue==Words::Issue::pitch);
            const auto& lane=tuned.slot().expression;
            assert(lane.size()==11 && lane[0].end==at(300) && !lane[0].linear &&
                   lane[4].linear && lane[4].end==at(660)-at(360) && lane[8].rate==0);
            for (unsigned j:{1,2,3,5,6,7,10}) assert(!lane[j].rate);
            const auto after=-100.+180.*(at(818)-at(780))/(at(900)-at(780));
            assert(lane[9].points.front().cents==after);
            auto expected=tuned.slot();
            expected.expression.clear();
            expected.expression.resize(11);
            auto& a=expected.expression[0];
            a.rate=hz;a.end=at(300);
            a.points={{0,-30},{at(60),0},{at(150),65},{at(290),-40}};
            auto& b=expected.expression[4];
            b.rate=hz;b.linear=true;b.end=at(660)-at(360);
            VocalPitchCurve vib;
            assert(preparePitchGestures(vib,hz,0,b.end,{{Kind::vibrato,0,b.end,.75}})==GestureIssue::ok);
            for (const auto& pt:vib.points) b.points.push_back({pt.frame,pt.cents});
            auto& c=expected.expression[9];
            c.rate=hz;c.linear=true;c.end=at(1020)-at(818);
            c.points={{0,after},{at(900)-at(818),80},{c.end,10}};
            std::vector<float> plain(actual.size()),manualPitch(actual.size());
            for (unsigned mode:{0,1,2}) {
                parts[0][0]=mode==1?expected:tuned.slot();
                if (!mode) parts[0][0].expression.clear();
                const auto restored=Recall::restore(p,&config,parts,tuned.events(),ready);
                if (restored.issue!=Recall::Issue::ok)
                    std::cerr<<"restore "<<int(restored.issue)<<" row "<<restored.row<<" issue "<<restored.detail<<std::endl;
                assert(restored.issue==Recall::Issue::ok);
                assert(p->activate(p,hz,1,8192) && p->start_processing(p));
                auto plan=std::make_unique<Plan>(p);
                auto read=[&](unsigned pos,float* dst,unsigned n) {
                    clap_event_transport_t tr{};
                    tr.flags=CLAP_TRANSPORT_IS_PLAYING|CLAP_TRANSPORT_HAS_SECONDS_TIMELINE;
                    tr.song_pos_seconds=clap_sectime(pos)*CLAP_SECTIME_FACTOR/hz;
                    assert(plan->render(&tr,plan->planRevision(),dst,n,0)==Plan::Result::ok);
                };
                if (mode!=2) {
                    std::vector<Plan::Midi> manual{
                        {0,0x90,65,108},{at(60),0xb0,22,65},{at(220),0xb0,22,65},{at(300),0x90,65,108},
                        {at(360),0x80,65,0},{at(360),0x90,67,100},{at(420),0xb0,22,67},
                        {at(547),0xb0,22,67},{at(600),0xb0,22,67},{at(660),0x80,67,0},
                        {at(780),0x90,65,108},{at(818),0x90,65,108},{at(982),0xb0,22,65},{at(1020),0x80,65,0}};
                    assert(plan->prime(hz,1,manual,{0}));
                    read(0,mode?manualPitch.data():plain.data(),unsigned(reference.size()));
                } else {
                    Map stale;
                    assert(stale.prepare(hz,480,{{0,120}})==Map::Result::ok);
                    assert(stale.prime(*plan,1,ready,{0})==Map::Result::stale);
                    assert(map.prime(*plan,2,ready,{0,60,220,480,547,818,905,982})==Map::Result::ok);
                    for (unsigned i=0;i<actual.size();i+=113)
                        read(i,actual.data()+i,std::min(113u,unsigned(actual.size())-i));
                    assert(actual==manualPitch);
                    for (auto pos:tuned.positions()) {
                        const unsigned a=at(unsigned(pos.start)),b=at(unsigned(pos.end));
                        assert(std::any_of(actual.begin()+a+(b-a)/3,actual.begin()+b,
                            [](float x){return std::abs(x)>.001f;}));
                    }
                    assert(std::all_of(actual.begin()+at(720),actual.begin()+at(780),[](float x){return !x;}));
                    for (unsigned tick:{60,220,480,547,818,905,982}) {
                        std::array<float,512> clip{};
                        read(at(tick),clip.data(),clip.size());
                        assert(std::equal(clip.begin(),clip.end(),manualPitch.begin()+at(tick)));
                    }
                }
                p->stop_processing(p);p->deactivate(p);
            }
            assert(std::equal(actual.begin()+at(780),actual.begin()+at(818),plain.begin()+at(780)));
            for (auto tick:{30,200,250,455,555,850,995})
                assert(!std::equal(actual.begin()+at(tick),actual.begin()+at(tick+18),plain.begin()+at(tick)));
            std::cout<<"PASS connected pitch "<<hz<<" step, vibrato, linear, finite s and 7 seeks"<<std::endl;
            Words accented;
            pitched[0].notes[0].accent=Words::Accent{0,360,.85};
            pitched[1].notes[0].accent=Words::Accent{402,630,.65};
            pitched[2].notes[0].accent=Words::Accent{780,1020,.9};
            assert(accented.prepare(map,1,pitched,entries).issue==Words::Issue::ok);
            pitched[0].notes[0].accent=Words::Accent{0,10,.85};
            assert(accented.prepare(map,1,pitched,entries).issue==Words::Issue::accent);
            pitched[0].notes[0].accent=Words::Accent{0,361,.85};
            assert(accented.prepare(map,1,pitched,entries).issue==Words::Issue::accent);
            parts[0][0]=accented.slot();
            auto& x=parts[0][0].expression;
            assert(x[3].elapsed==at(300) && x[9].elapsed==at(818)-at(780) && x[6].layered);
            x[3].elapsed=x[3].accentEnd;
            assert(Recall::restore(p,&config,parts,accented.events(),ready).detail==OSTF_LIVE_TIMING);
            parts[0][0]=accented.slot();
            assert(Recall::restore(p,&config,parts,accented.events(),ready).issue==Recall::Issue::ok);
            assert(api->select(p,&config));
            assert(p->activate(p,hz,1,8192) && p->start_processing(p));
            auto plan=std::make_unique<Plan>(p);
            assert(map.prime(*plan,3,ready,{0,60,220,300,480,547,818,982})==Map::Result::ok);
            auto render=[&](unsigned pos,float* dst,unsigned n) {
                clap_event_transport_t tr{};
                tr.flags=CLAP_TRANSPORT_IS_PLAYING|CLAP_TRANSPORT_HAS_SECONDS_TIMELINE;
                tr.song_pos_seconds=clap_sectime(pos)*CLAP_SECTIME_FACTOR/hz;
                assert(plan->render(&tr,plan->planRevision(),dst,n,0)==Plan::Result::ok);
            };
            for (unsigned i=0;i<actual.size();i+=113)
                render(i,actual.data()+i,std::min(113u,unsigned(actual.size())-i));
            double error=0;
            for (auto env:{VocalAccent{hz,0,at(360),.85},VocalAccent{hz,at(402),at(630),.65},
                           VocalAccent{hz,at(780),at(1020),.9}}) {
                for (unsigned i=env.begin;i<env.end;++i)
                    error=std::max(error,std::abs(actual[i]-manualPitch[i]*env.gain(i)));
            }
            std::cout<<"Layered error "<<hz<<" "<<error<<std::endl;
            assert(error<1.e-6);
            assert(std::equal(actual.begin()+at(360),actual.begin()+at(402),manualPitch.begin()+at(360)));
            assert(std::equal(actual.begin()+at(630),actual.begin()+at(780),manualPitch.begin()+at(630)));
            for (unsigned tick:{60,220,300,480,547,818,982}) {
                std::array<float,512> clip{};
                render(at(tick),clip.data(),clip.size());
                assert(std::equal(clip.begin(),clip.end(),actual.begin()+at(tick)));
            }
            p->stop_processing(p);p->deactivate(p);
            std::cout<<"PASS layered accent "<<hz<<" stress, pitch, finite consonants and 7 seeks"<<std::endl;
            plan.reset();
            pitched[0].notes[0].accent=Words::Accent{0,360,.85};
            pitched[0].notes[0].levels={{0,.2},{180,1},{360,.35}};
            pitched[1].notes[0].levels={{360,1},{450,0},{520,0},{660,.75}};
            pitched[2].notes[0].levels={{780,.1},{945,.9},{1020,0}};
            Words automated;
            assert(automated.prepare(map,1,pitched,entries).issue==Words::Issue::ok);
            auto wrong=pitched;
            wrong[1].notes[0].levels[2].tick=450;
            assert(automated.prepare(map,1,wrong,entries).issue==Words::Issue::level);
            wrong=pitched;wrong[0].notes[0].levels[0].gain=1.01;
            assert(automated.prepare(map,1,wrong,entries).issue==Words::Issue::level);
            parts[0][0]=automated.slot();
            auto& levels=parts[0][0].levels;
            assert(levels[9].source==8 && levels[9].elapsed==at(818)-at(780));
            levels[9].elapsed=at(1020)-at(780);
            assert(Recall::restore(p,&config,parts,automated.events(),ready).detail==OSTF_LIVE_TIMING);
            parts[0][0]=automated.slot();
            assert(Recall::restore(p,&config,parts,automated.events(),ready).issue==Recall::Issue::ok);
            assert(api->select(p,&config));
            assert(p->activate(p,hz,1,8192) && p->start_processing(p));
            plan=std::make_unique<Plan>(p);
            assert(map.prime(*plan,4,ready,{0,60,220,300,480,547,818,982})==Map::Result::ok);
            std::vector<float> mixed(actual.size());
            for (unsigned i=0;i<mixed.size();i+=37)
                render(i,mixed.data()+i,std::min(37u,unsigned(mixed.size())-i));
            double maxError=0;
            auto checkGain=[&](unsigned from,unsigned to,double start,double end) {
                const auto lo=at(from),hi=at(to);
                for (unsigned i=lo;i<hi;++i) {
                    const double gain=start+(end-start)*(i-lo)/(hi-lo);
                    maxError=std::max(maxError,std::abs(mixed[i]-actual[i]*gain));
                }
            };
            checkGain(0,180,.2,1);checkGain(180,360,1,.35);
            checkGain(360,450,1,0);checkGain(450,520,0,0);checkGain(520,660,0,.75);
            checkGain(660,780,.75,.75);
            checkGain(780,945,.1,.9);checkGain(945,1020,.9,0);checkGain(1020,1080,0,0);
            std::cout<<"Level error "<<hz<<" "<<maxError<<std::endl;
            assert(maxError<1.e-6);
            assert(std::all_of(mixed.begin()+at(450),mixed.begin()+at(520),[](float x){return !x;}));
            for (unsigned tick:{60,220,300,480,547,818,982}) {
                std::array<float,512> clip{};
                render(at(tick),clip.data(),clip.size());
                assert(std::equal(clip.begin(),clip.end(),mixed.begin()+at(tick)));
            }
            p->stop_processing(p);p->deactivate(p);
            std::cout<<"PASS level curve "<<hz<<" tempo, release and 7 seeks"<<std::endl;
            plan.reset();
            const auto* midiRun=static_cast<const ostf_live_midi_run_t*>(ext(OSTF_LIVE_MIDI_RUN_V1));
            assert(midiRun && midiRun->wheel(p,1,25,true)==OSTF_LIVE_ARGUMENT);
            assert(midiRun->wheel(p,1,2,true)==OSTF_LIVE_OK);
            assert(automated.armMidi(p)==OSTF_LIVE_OK);
            assert(automated.armMidi(p)==OSTF_LIVE_ARGUMENT);
            assert(p->activate(p,hz,1,8192) && p->start_processing(p));
            assert(midiRun->wheel(p,1,2,false)==OSTF_LIVE_ACTIVE);
            plan=std::make_unique<Plan>(p);
            std::vector<Plan::Midi> gates{{0,0x90,65,108},{at(360),0x80,65,0},
                {at(360),0x90,67,100},{at(660),0x80,67,0},
                {at(780),0x90,65,108},{at(1020),0x80,65,0}};
            assert(plan->prime(hz,5,gates,{0,at(58),at(218),at(299),at(480),at(546),at(817),at(981)}));
            std::vector<float> keyboard(actual.size());
            for (unsigned i=0;i<keyboard.size();i+=113)
                render(i,keyboard.data()+i,std::min(113u,unsigned(keyboard.size())-i));
            assert(keyboard==mixed);
            for (unsigned tick:{58,218,299,480,546,817,981}) {
                std::array<float,512> clip{};
                render(at(tick),clip.data(),clip.size());
                assert(std::equal(clip.begin(),clip.end(),mixed.begin()+at(tick)));
            }
            // Release at the exact first transition. The next word must
            // consume its own rows, even with the preceding word truncated.
            gates[1].frame=at(60);
            assert(plan->prime(hz,6,gates,{0,at(61)}));
            render(0,keyboard.data(),unsigned(keyboard.size()));
            assert(std::all_of(keyboard.begin()+at(160),keyboard.begin()+at(360),[](float x){return !x;}));
            assert(std::equal(keyboard.begin()+at(420),keyboard.end(),mixed.begin()+at(420)));
            plan.reset();
            p->reset(p);
            input.events.clear();
            input.add(0,0x90,65,108);
            input.add(0,0xe0,127,127);
            std::array<float,64> probe{};
            assert(process(probe.data(),64)==CLAP_PROCESS_CONTINUE);
            const auto* wheelQuery=static_cast<const ostf_live_glide_t*>(ext(OSTF_LIVE_GLIDE_V1));
            double midi=0;uint32_t remaining=0;
            assert(wheelQuery && wheelQuery->pitch(p,1,&midi,&remaining));
            assert(std::abs(midi-(65.+2.*8191/8192-.3))<1.e-6);
            input.events.clear();
            p->stop_processing(p);p->deactivate(p);
            const auto* polyMode=static_cast<const ostf_live_polyphony_t*>(ext(OSTF_LIVE_POLYPHONY_V1));
            const auto* change=static_cast<const ostf_live_articulation_t*>(ext(OSTF_LIVE_ARTICULATION_V1));
            const auto* replaceMode=static_cast<const ostf_live_replacement_t*>(ext(OSTF_LIVE_REPLACEMENT_V1));
            assert(polyMode && change && replaceMode && polyMode->enable(p,true));
            assert(Recall::restore(p,&config,parts,automated.events(),ready).issue==Recall::Issue::ok);
            assert(automated.armMidi(p)==OSTF_LIVE_OK);
            assert(p->activate(p,hz,1,8192) && p->start_processing(p));
            auto solo=[&](unsigned row,unsigned key,unsigned velocity,unsigned start,unsigned stop,unsigned singer=0) {
                ostf_live_position_t cursor{};
                cursor.program[0]=singer;
                cursor.next[0]=row;
                assert(seek->position(p,&cursor));
                std::vector<float> pcm(at(780));
                for (unsigned i=0;i<pcm.size();i+=191) {
                    input.events.clear();
                    const auto n=std::min(191u,unsigned(pcm.size())-i);
                    if (start>=i && start<i+n) input.add(start-i,0x90,key,velocity);
                    if (stop>=i && stop<i+n) input.add(stop-i,0x80,key,0);
                    assert(process(pcm.data()+i,n)==CLAP_PROCESS_CONTINUE);
                }
                input.events.clear();
                return pcm;
            };
            const auto secondStart=at(100),secondEnd=secondStart+at(660)-at(360);
            for (unsigned variant:{0,1,2}) {
                const auto firstEnd=variant==1?at(220):at(360);
                const auto otherEnd=variant==2?secondStart+at(420)-at(360):secondEnd;
                auto first=solo(0,65,108,0,firstEnd);
                auto second=solo(4,67,100,secondStart,otherEnd);
                for (unsigned i=0;i<first.size();++i) first[i]+=second[i];
                std::vector<Plan::Midi> pair{{0,0x90,65,108},{secondStart,0x90,67,100},
                    {firstEnd,0x80,65,0},{otherEnd,0x80,67,0}};
                if (otherEnd<firstEnd) std::swap(pair[2],pair[3]);
                plan=std::make_unique<Plan>(p);
                assert(plan->prime(hz,10+variant,pair,{0,at(115),at(200),at(255),at(299)}));
                std::vector<float> combined(first.size());
                for (unsigned i=0;i<combined.size();i+=113)
                    render(i,combined.data()+i,std::min(113u,unsigned(combined.size())-i));
                assert(combined==first);
                for (auto tick:{115,200,255,299}) {
                    std::array<float,512> clip{};
                    render(at(tick),clip.data(),clip.size());
                    assert(std::equal(clip.begin(),clip.end(),combined.begin()+at(tick)));
                }
                plan.reset();
            }
            p->stop_processing(p);p->deactivate(p);
            // Direct overlapping score input. Reserve lyric groups by attack
            // order, but schedule the gates by the shared absolute tempo map.
            auto chord=words;
            chord.resize(2);
            chord[1].notes[0]={100,560,67,100,11,{160,515},{{1,"EY","e i"}}};
            Words polyWords;
            assert(polyWords.prepare(map,1,chord,entries).issue==Words::Issue::assignment);
            assert(polyWords.preparePolyMidi(map,1,chord,entries).issue==Words::Issue::ok);
            chord[1].notes[0].key=65;
            assert(polyWords.preparePolyMidi(map,1,chord,entries).issue==Words::Issue::assignment);
            const auto& sorted=polyWords.midiGates();
            assert(sorted.size()==4 && sorted[1].frame==at(100) && sorted[1].a==67 &&
                   sorted[2].frame==at(360) && sorted[2].a==65 && sorted[3].frame==at(560));
            parts[0][0]=polyWords.slot();
            assert(Recall::restore(p,&config,parts,polyWords.events(),ready).issue==Recall::Issue::ok);
            assert(!polyWords.armMidi(p));
            assert(p->activate(p,hz,1,8192) && p->start_processing(p));
            auto sum=solo(0,65,108,0,at(360));
            auto harmony=solo(4,67,100,at(100),at(560));
            for (unsigned i=0;i<sum.size();++i) sum[i]+=harmony[i];
            plan=std::make_unique<Plan>(p);
            assert(plan->prime(hz,14,sorted,{0,at(215),at(481)}));
            render(0,keyboard.data(),unsigned(sum.size()));
            assert(std::equal(sum.begin(),sum.end(),keyboard.begin()));
            plan.reset();
            p->stop_processing(p);p->deactivate(p);
            // A switch between attacks must not redirect either key's later phones.
            auto guest=config;
            guest.singer="guest";
            guest.scale=1.15;
            const ostf_live_identity_t wanted{guest.singer,guest.singer_version,guest.bank,guest.bank_version};
            chord[1].notes[0].key=67;
            chord[1].notes[0].program=1;
            Words cast;
            assert(cast.prepare(map,1,chord,entries).issue==Words::Issue::program);
            assert(cast.preparePolyMidi(map,1,chord,entries).issue==Words::Issue::ok);
            chord[1].notes[0].program=2;
            assert(cast.preparePolyMidi(map,1,chord,entries).issue==Words::Issue::program);
            assert(cast.midiGates().size()==5 && cast.midiGates()[1].status==0xc0);
            parts[0][0]=cast.slot();
            assert(Recall::restore(p,&config,parts,cast.events(),ready).issue==Recall::Issue::program);
            auto& alt=parts[0][1];
            alt=cast.slot();
            alt.alternateSynth=&guest;
            assert(!programs->prepare(p,1,alt.lyrics.data(),uint32_t(alt.lyrics.size()),&guest,nullptr,nullptr,nullptr));
            assert(!match->pin(p,1,1,OSTF_VOICE_SYNTH,&wanted));
            assert(Recall::restore(p,&config,parts,cast.events(),ready).issue==Recall::Issue::ok);
            assert(!cast.armMidi(p,0) && !cast.armMidi(p,1));
            assert(p->activate(p,hz,1,8192) && p->start_processing(p));
            auto other=solo(4,67,100,at(100),at(560),1);
            assert(other!=harmony);
            auto leadOnly=solo(0,65,108,0,at(360));
            for (unsigned i=0;i<other.size();++i) other[i]+=leadOnly[i];
            auto switches=cast.midiGates();
            switches.insert(switches.begin()+3,{at(125),0xc0,0,0});
            plan=std::make_unique<Plan>(p);
            assert(plan->prime(hz,15,switches,{0,at(110),at(130),at(215),at(481)}));
            render(0,keyboard.data(),unsigned(other.size()));
            assert(std::equal(other.begin(),other.end(),keyboard.begin()));
            for (auto tick:{110,130,215,481}) {
                std::array<float,512> clip{};
                render(at(tick),clip.data(),clip.size());
                assert(std::equal(clip.begin(),clip.end(),other.begin()+at(tick)));
            }
            plan.reset();
            p->stop_processing(p);p->deactivate(p);
            const auto* keyMap=static_cast<const ostf_live_key_map_t*>(ext(OSTF_LIVE_KEY_MAP_V1));
            const auto* range=static_cast<const ostf_live_keyboard_t*>(ext(OSTF_LIVE_KEYBOARD_V1));
            assert(keyMap && range && !keyMap->enable(p,1,true));
            assert(range->range(p,1,65,67)==OSTF_LIVE_ARGUMENT);
            assert(p->activate(p,hz,1,8192) && p->start_processing(p));
            assert(solo(0,67,100,at(100),at(560),1)==solo(4,67,100,at(100),at(560),1));
            auto repeated=switches;
            const auto repeatAt=at(780);
            for (auto e:switches) { e.frame+=repeatAt; repeated.push_back(e); }
            plan=std::make_unique<Plan>(p);
            assert(plan->prime(hz,17,repeated,{0,at(130),repeatAt+at(215)}));
            std::vector<float> twice(2*repeatAt);
            for (unsigned i=0;i<twice.size();i+=113)
                render(i,twice.data()+i,std::min(113u,unsigned(twice.size())-i));
            assert(std::equal(other.begin(),other.end(),twice.begin()));
            assert(std::equal(other.begin(),other.end(),twice.begin()+repeatAt));
            std::array<float,512> resumed{};
            render(repeatAt+at(215),resumed.data(),resumed.size());
            assert(std::equal(resumed.begin(),resumed.end(),other.begin()+at(215)));
            plan.reset();
            p->stop_processing(p);p->deactivate(p);
            assert(!keyMap->enable(p,1,false));
            std::cout<<"PASS mapped singers "<<hz<<" two programs, repeated groups and seek"<<std::endl;
            // The host has the words and timings before it knows the keys.
            // Compare against the two pinned, exact-key singers above.
            const auto* keys=static_cast<const ostf_live_keyboard_t*>(ext(OSTF_LIVE_KEYBOARD_V1));
            assert(keys && keys->range && keys->range(p,0,65,67)==OSTF_LIVE_ARGUMENT);
            assert(keys->range(p,1,0,67)==OSTF_LIVE_ARGUMENT);
            assert(keys->range(p,1,67,65)==OSTF_LIVE_ARGUMENT);
            assert(keys->range(p,1,36,97)==OSTF_LIVE_ARGUMENT);
            auto unknown=chord;
            unknown[0].notes[0].key=60;
            unknown[1].notes[0].key=61;
            unknown[1].notes[0].program=1;
            Words live;
            assert(live.preparePolyMidi(map,1,unknown,entries).issue==Words::Issue::ok);
            parts[0][0]=alt=live.slot();
            alt.alternateSynth=&guest;
            assert(Recall::restore(p,&config,parts,live.events(),ready).issue==Recall::Issue::ok);
            assert(!live.armMidi(p,0) && !live.armMidi(p,1));
            assert(!keys->range(p,1,65,67));
            assert(p->activate(p,hz,1,8192) && p->start_processing(p));
            assert(keys->range(p,1,0,0)==OSTF_LIVE_ACTIVE);
            auto playedKeys=switches;
            playedKeys.insert(playedKeys.begin(),{0,0x90,64,100});
            playedKeys.insert(playedKeys.begin()+1,{0,0x80,64,0});
            plan=std::make_unique<Plan>(p);
            assert(plan->prime(hz,16,playedKeys,{0,at(110),at(130),at(215),at(481)}));
            render(0,keyboard.data(),unsigned(other.size()));
            assert(std::equal(other.begin(),other.end(),keyboard.begin()));
            for (auto tick:{110,130,215,481}) {
                std::array<float,512> clip{};
                render(at(tick),clip.data(),clip.size());
                assert(std::equal(clip.begin(),clip.end(),other.begin()+at(tick)));
            }
            plan.reset();
            p->stop_processing(p);p->deactivate(p);
            assert(!keys->range(p,1,0,0));
            assert(p->activate(p,hz,1,8192) && p->start_processing(p));
            const auto silent=solo(0,65,108,0,at(360));
            assert(std::all_of(silent.begin(),silent.end(),[](float x){return x==0;}));
            p->stop_processing(p);p->deactivate(p);
            std::cout<<"PASS keyboard range "<<hz<<" two singers, off-range, strict restore and four seeks"<<std::endl;
            assert(match->unpin(p,1,1));
            chord[0].notes[0].program=1;
            chord[1].notes[0].start=0;
            chord[1].notes[0].program=0;
            Words simultaneous;
            assert(simultaneous.preparePolyMidi(map,1,chord,entries).issue==Words::Issue::ok);
            const auto& tied=simultaneous.midiGates();
            assert(tied.size()==6 && tied[0].status==0xc0 && tied[0].a==1 &&
                   tied[1].status==0x90 && tied[1].a==65 && tied[2].status==0xc0 &&
                   tied[2].a==0 && tied[3].status==0x90 && tied[3].a==67);
            std::cout<<"PASS held singer "<<hz<<" two keys, two switches and four seeks"<<std::endl;
            // Saturate both voice and transition pools before the first change.
            std::vector<ostf_live_unit_t> rows17;
            for (unsigned k=48;k<65;++k)
                for (const auto* token:{"a","i"}) rows17.push_back({k,"a",nullptr,"ja",nullptr,token,0,1,2400});
            assert(!lyrics->prepare(p,1,rows17.data(),unsigned(rows17.size()),nullptr));
            const ostf_live_transition_t steps[]={{0,true},{256,false}};
            for (unsigned i=0;i<17;++i) assert(!midiRun->arm(p,1,0,2*i,hz,steps,2));
            for (bool replace:{false,true}) {
                assert(replaceMode->enable(p,replace));
                assert(p->activate(p,hz,1,8192) && p->start_processing(p));
                for (unsigned k=48;k<65;++k) input.add(0,0x90,k,100);
                std::array<float,512> audio{};
                assert(process(audio.data(),512)==CLAP_PROCESS_CONTINUE);
                uint32_t accepted=0,denied=0,rejected=0;
                assert(change->status(p,1,&accepted,&denied) && accepted==16 && !denied);
                assert(polyMode->rejected(p,&rejected) && rejected==(replace?0u:1u));
                if (replace) {
                    uint32_t count,ch,key;
                    assert(replaceMode->read(p,&count,&ch,&key) && count==1 && ch==1 && key==48);
                }
                input.events.clear();
                p->stop_processing(p);p->deactivate(p);
            }
            const auto* choices=static_cast<const ostf_live_key_choices_t*>(ext(OSTF_LIVE_KEY_CHOICES_V1));
            assert(choices && choices->enable(p,1,true)==OSTF_LIVE_ARGUMENT);
            assert(!keyMap->enable(p,1,true) && !choices->enable(p,1,true));
            std::vector<ostf_live_unit_t> options(130,{60,"a",nullptr,"ja",nullptr,"a",0,1,2400});
            options[1].nucleus="i";
            options[128].nucleus="o";
            options[129].nucleus="u";
            assert(!lyrics->prepare(p,1,options.data(),unsigned(options.size()),nullptr));
            assert(!midiRun->arm(p,1,0,0,hz,steps,2));
            assert(!midiRun->arm(p,1,0,128,hz,steps,2));
            assert(p->activate(p,hz,1,8192) && p->start_processing(p));
            auto selectRow=[&](bool second,bool reject) {
                p->reset(p);
                std::array<float,1024> result{};
                input.events.clear();
                if (second) input.add(0,0xb0,103,0);
                if (reject) input.add(0,0xb0,102,1); // interior row
                input.add(0,0x90,60,108);
                if (reject) input.add(128,0xb0,110,2); // pending group
                assert(process(result.data(),1024)==CLAP_PROCESS_CONTINUE);
                uint32_t accepted,denied;
                assert(change->status(p,1,&accepted,&denied) && accepted==1+unsigned(second) &&
                       denied==(reject?2u:0u));
                input.events.clear();
                return result;
            };
            const auto primary=selectRow(false,false),variant=selectRow(true,false);
            assert(primary!=variant && variant==selectRow(true,true) && primary==selectRow(false,true));
            p->stop_processing(p);p->deactivate(p);
            assert(!keyMap->enable(p,1,false));
            std::cout<<"PASS choices synth "<<hz<<" high row, reset, pending and interior"<<std::endl;
            // Compare each live substitution against one pre-authored run.
            // Frame 256 is both a block boundary and the original i deadline.
            const auto* replaceChoices=static_cast<const ostf_live_key_choices_t*>(
                ext(OSTF_LIVE_KEY_CHOICES_V2));
            assert(replaceChoices && !keyMap->enable(p,1,true));
            std::vector<ostf_live_unit_t> groups;
            for (const char* vowel:{"a","i", "o","u","e", "o", "a","o","u","e",
                                    "a","o", "i","a", "a"})
                groups.push_back({groups.size()==12 || groups.size()==13?64u:60u,
                                  vowel,nullptr,"ja",nullptr,vowel,0,1,2400});
            assert(!lyrics->prepare(p,1,groups.data(),unsigned(groups.size()),nullptr));
            const ostf_live_transition_t authored[]={{0,true},{256,false},{123,false},{173,true}};
            const ostf_live_transition_t incoming[]={{0,true},{123,false},{173,true}};
            assert(!programs->prepare(p,1,groups.data(),unsigned(groups.size()),&guest,nullptr,nullptr,nullptr));
            assert(!match->pin(p,1,1,OSTF_VOICE_SYNTH,&wanted));
            for (unsigned singer:{0,1}) {
                assert(!midiRun->arm(p,1,singer,0,hz,steps,2));
                assert(!midiRun->arm(p,1,singer,2,hz,incoming,3));
                assert(!midiRun->arm(p,1,singer,6,hz,authored,4));
                assert(!midiRun->arm(p,1,singer,10,hz,steps,2));
                assert(!midiRun->arm(p,1,singer,12,hz,steps,2));
            }
            for (bool poly:{true,false}) {
                assert(polyMode->enable(p,poly));
                for (bool v2:{true,false}) {
                    assert(!(v2?replaceChoices:choices)->enable(p,1,true));
                    assert(p->activate(p,hz,1,8192) && p->start_processing(p));
                    auto replaceAt=[&](unsigned first,int target,unsigned width,bool early=false) {
                        std::vector<Plan::Midi> events{{0,0xb0,102,uint8_t(first)},{0,0x90,60,53}};
                        // The held key must keep its original singer after the program change.
                        events.push_back({32,0xc0,1,0});
                        if (poly) events.push_back({51,0x90,64,107});
                        if (target>=0) events.push_back({256,0xb0,110,uint8_t(target)});
                        if (early) events.push_back({379,0x80,60,0});
                        plan=std::make_unique<Plan>(p);
                        assert(plan->prime(hz,18,events,{0,193,256,307,420}));
                        std::array<float,1536> result{};
                        for (unsigned i=0;i<result.size();i+=width)
                            render(i,result.data()+i,std::min(width,unsigned(result.size())-i));
                        for (unsigned pos:{193,256,307,420}) {
                            std::array<float,768> saved{};
                            render(pos,saved.data(),saved.size());
                            assert(std::equal(saved.begin(),saved.end(),result.begin()+pos));
                        }
                        plan.reset();
                        return result;
                    };
                    const auto base=replaceAt(0,-1,113),expected=replaceAt(6,-1,113);
                    assert(base!=expected);
                    assert(replaceAt(0,2,256)==(v2?expected:base));
                    assert(replaceAt(0,3,113)==base); // rejected interior keeps i
                    if (v2) {
                        assert(replaceAt(0,2,113)==expected);
                        assert(replaceAt(14,2,113)==expected); // no previous cursor
                        assert(replaceAt(0,5,113)==replaceAt(10,-1,256)); // cancel old run
                        assert(replaceAt(0,2,256,true)==replaceAt(6,-1,113,true));
                    }
                    p->stop_processing(p);p->deactivate(p);
                }
            }
            assert(!keyMap->enable(p,1,false));
            std::cout<<"PASS held replacement "<<hz<<" mono, poly, release, V1 and four seeks"<<std::endl;
            assert(polyMode->enable(p,false));
            assert(match->unpin(p,1,1));
            const auto* expressive=static_cast<const ostf_live_key_choices_t*>(ext(OSTF_LIVE_KEY_CHOICES_V4));
            const auto* legacy=static_cast<const ostf_live_key_choices_t*>(ext(OSTF_LIVE_KEY_CHOICES_V3));
            const auto* entryCtl=static_cast<const ostf_live_entry_t*>(ext(OSTF_LIVE_ENTRY_V1));
            const auto* pitchCtl=static_cast<const ostf_live_pitch_t*>(ext(OSTF_LIVE_PITCH_V1));
            const auto* gainCtl=static_cast<const ostf_live_note_level_t*>(ext(OSTF_LIVE_NOTE_LEVEL_V1));
            const auto* accentCtl=static_cast<const ostf_live_note_accent_t*>(ext(OSTF_LIVE_NOTE_ACCENT_V1));
            assert(expressive && legacy && entryCtl && pitchCtl && gainCtl && accentCtl);
            assert(!keyMap->enable(p,1,true));
            std::vector<ostf_live_unit_t> phrases;
            for (const char* token:{"a","i","o","u","a","o","u"})
                phrases.push_back({60,token,nullptr,"ja",nullptr,token,0,7,4800});
            for (bool poly:{false,true}) {
                assert(polyMode->enable(p,poly));
                auto compare=[&](unsigned flags,bool v4,bool edit,bool reference,unsigned width) {
                    assert(!lyrics->prepare(p,1,phrases.data(),unsigned(phrases.size()),nullptr));
                    assert(!(v4?expressive:legacy)->enable(p,1,true));
                    const ostf_live_point_t pitch[]={{0,18},{800,-28},{3600,32}};
                    const ostf_live_gain_point_t gain[]={{0,.52},{1600,.8},{4000,.4}};
                    for (unsigned row:{2,5}) {
                        if (flags&1) assert(!entryCtl->set(p,1,0,row,-82,1200));
                        if (flags&2) assert(!pitchCtl->set(p,1,0,row,hz,0,3600,true,pitch,3));
                        if (flags&4) assert(!accentCtl->set(p,1,0,row,hz,0,4000,.8,127));
                        if (flags&8) assert(!gainCtl->set(p,1,0,row,hz,gain,3));
                    }
                    const ostf_live_transition_t planned[]={{0,true},{256,true},{1800,false}};
                    const ostf_live_transition_t updated[]={{0,true},{1800,false}};
                    assert(!midiRun->arm(p,1,0,0,hz,steps,2));
                    assert(!midiRun->arm(p,1,0,2,hz,updated,2));
                    assert(!midiRun->arm(p,1,0,4,hz,planned,3));
                    assert(p->activate(p,hz,1,8192) && p->start_processing(p));
                    std::vector<Plan::Midi> seq{{0,0xb0,102,uint8_t(reference?4:0)},{0,0x90,60,79}};
                    if (edit) seq.push_back({256,0xb0,110,2});
                    plan=std::make_unique<Plan>(p);
                    assert(plan->prime(hz,20,seq,{0,256,367,1900,2100}));
                    std::array<float,4608> out{};
                    for (unsigned i=0;i<out.size();i+=width)
                        render(i,out.data()+i,std::min(width,unsigned(out.size())-i));
                    for (unsigned i:{256,367,1900,2100}) {
                        std::array<float,512> clip{};
                        render(i,clip.data(),clip.size());
                        assert(std::equal(clip.begin(),clip.end(),out.begin()+i));
                    }
                    plan.reset();
                    p->stop_processing(p);p->deactivate(p);
                    return out;
                };
                const auto expected=compare(15,true,false,true,256);
                assert(compare(15,true,true,false,113)==expected);
                for (unsigned omit:{1,2,4,8}) assert(compare(15^omit,true,true,false,113)!=expected);
                const auto unchanged=compare(15,false,false,false,256);
                assert(unchanged!=expected && compare(15,false,true,false,113)==unchanged);
            }
            assert(!keyMap->enable(p,1,false) && polyMode->enable(p,false));
            std::cout<<"PASS expressive choice "<<hz<<" entry, pitch, accent, level and 4 seeks"<<std::endl;
            assert(!lyrics->prepare(p,1,rows17.data(),unsigned(rows17.size()),nullptr));
            assert(!keys->range(p,1,36,96));
            assert(!p->activate(p,hz,1,8192)); // 34 rows x 61 keys exceeds budget
            auto kanaKey=[&](unsigned key,bool keyboardMode) {
                ostf_live_unit_t syllable{keyboardMode?60u:key,"か",nullptr,"ja",nullptr,nullptr,-1,31,8000};
                assert(!lyrics->prepare(p,1,&syllable,1,nullptr));
                assert(!keys->range(p,1,keyboardMode?36:0,keyboardMode?96:0));
                assert(p->activate(p,hz,1,8192) && p->start_processing(p));
                auto audio=solo(0,key,100,0,at(360));
                assert(std::any_of(audio.begin(),audio.end(),[](float x){return x!=0;}));
                p->stop_processing(p);p->deactivate(p);
                return audio;
            };
            for (unsigned key:{36,96}) {
                auto reference=kanaKey(key,false);
                assert(kanaKey(key,true)==reference);
            }
            assert(!keys->range(p,1,0,0));
            std::cout<<"PASS keyboard range kana "<<hz<<" 36, 96 and capacity"<<std::endl;
            std::cout<<"PASS poly MIDI runs "<<hz<<" sum, independent releases, seeks and 17th key"<<std::endl;
            std::cout<<"PASS auto MIDI "<<hz<<" gates, early off, wheel, 7 seeks"<<std::endl;
            std::cout<<"PASS synthetic words "<<hz<<" voice, rain, this, 11 units, tempo and 7 seeks"<<std::endl;
        }
        p->destroy(p);entry->deinit();FreeLibrary(dll);
        return 0;
    }
    if (syntheticNasals || voicedInput) {
        using Line=ostf_example::IsolatedLine;
        using Recall=ostf_example::LiveRecall;
        using Map=ostf_example::LiveTempo;
        using Plan=ostf_example::LiveTimeline;
        using Resources=ostf_example::LiveResources;
        const auto* nasal=static_cast<const ostf_live_nasal_t*>(ext(OSTF_LIVE_NASAL_V1));
        assert(nasal && api->select(p,&config));
        std::vector<Line::Row> inputRows{
            {{"sum","sum","en","arpabet",{"S","AH","M"}},2,65,"ɴ",9000,1},
            {{"back","back","en-GB","ipa",{"b","æ","k"}},2,65,"a",3120,2},
            {{"sun","sun","en-US","ipa",{"s","ʌ","n"}},2,65,"ɴ",9000,3},
            {{"sing","sing","en-US","arpabet",{"S","IH","NG"}},2,65,"ɴ",9000,4}};
        const char* ipa[]={"ð","dʒ","l","ɹ","v","w","j","z","ʒ"};
        const char* arpa[]={"DH","JH","L","R","V","W","Y","Z","ZH"};
        const auto* voiced=static_cast<const ostf_live_voiced_t*>(ext(OSTF_LIVE_VOICED_V1));
        assert(voiced);
        for (unsigned batch=0;batch<(voicedInput?3u:1u);++batch) {
        if (voicedInput) {
            for (unsigned i=0;i<3;++i) {
                const unsigned k=batch*3+i;
                auto& row=inputRows[i?i+1:0];
                row.context="";
                row.lyric={"token",arpa[k],"en-US",i==1?"ipa":"arpabet",{i==1?ipa[k]:arpa[k]}};
                row.index=0;
            }
        }
        Line line;
        assert(line.prepareSynthetic(inputRows).issue==Line::Issue::ok);
        if (voicedInput) {
            auto invalid=inputRows;
            invalid[0].context="a";
            assert(line.prepareSynthetic(invalid).issue==Line::Issue::argument);
            assert(line.prepare(inputRows,true,{}).issue==Line::Issue::mapping);
            assert(line.slot().voiced==std::vector<std::string>({ipa[batch*3],"",ipa[batch*3+1],ipa[batch*3+2]}));
        } else {
        assert(line.bindings()[3].issue==Line::Plan::Issue::exact &&
               !std::strcmp(line.bindings()[3].target,"ŋ"));
        inputRows[3].approved={"ŋ","ɴ"};
        assert(line.prepareSynthetic(inputRows).issue==Line::Issue::stale);
        inputRows[3].approved={};inputRows[2].prefix48=1248;
        assert(line.prepareSynthetic(inputRows).issue==Line::Issue::timing);
        assert(line.slot().nasals==std::vector<std::string>({"m","","n","ŋ"}));
        }
        auto guest=config;
        guest.singer="guest";guest.scale=1.15;
        ostf_live_identity_t other{"guest","1","vowels","1"};
        Recall::Parts parts{};
        auto& slot=parts[0][0];
        slot=line.slot();
        parts[0][1]=slot;
        parts[0][1].alternateSynth=&guest;
        assert(!lyrics->prepare(p,1,slot.lyrics.data(),4,nullptr));
        assert(!programs->prepare(p,1,slot.lyrics.data(),4,&guest,nullptr,nullptr,nullptr));
        assert(!match->pin(p,1,0,OSTF_VOICE_SYNTH,&lead));
        assert(!match->pin(p,1,1,OSTF_VOICE_SYNTH,&other));
        assert(nasal->set(p,1,0,1,"m")==OSTF_LIVE_ARGUMENT);
        assert(nasal->set(p,1,0,0,"ɴ")==OSTF_LIVE_ONSET);
        assert(voiced->set(p,1,0,0,"m")==OSTF_LIVE_ONSET);
        assert(!nasal->set(p,1,0,0,"m"));
        assert(nasal->set(p,1,0,0,"n")==OSTF_LIVE_ARGUMENT);
        std::vector<Map::Event> events{{0,0x90,65,110},{180,0x80,65,0},{240,0x90,65,110},
            {420,0x80,65,0},{470,0xc0,1,0},{480,0x90,65,110},{500,0xe0,0,80},
            {600,0xe0,0,64},{660,0x80,65,0},{710,0xc0,0,0},{720,0x90,65,110},{900,0x80,65,0}};
        std::vector<Map::Event> resolved;
        auto restore=[&]() {
            return Recall::restore(p,&config,parts,events,resolved).issue;
        };
        assert(restore()==Recall::Issue::ok);
        Resources::Reference saved;
        assert(p->activate(p,48000,1,8192));
        assert(Resources::capture(saved,p,1u<<20).issue==Resources::Issue::ok);
        assert(nasal->set(p,1,0,0,"n")==OSTF_LIVE_ACTIVE);
        p->deactivate(p);
        if (voicedInput) slot.voiced[3]="v"; else slot.nasals[3]="n";
        assert(restore()==Recall::Issue::ok && p->activate(p,48000,1,8192));
        assert(saved->check(p).issue==Resources::Issue::mismatch);
        p->deactivate(p);
        slot=line.slot();
        for (unsigned hz:{44100,48000,96000}) {
            auto at=[&](unsigned tick) {
                auto t=tick<=488?tick*50:24400+(tick-488)*75;
                return unsigned(std::nearbyint(double(t)*hz/48000));
            };
            std::vector<float> reference(at(960)),actual(reference.size()),single(reference.size());
            for (unsigned mode:{0,1,2}) {
                assert(restore()==Recall::Issue::ok);
                if (mode) assert(api->select(p,&config));
                assert(p->activate(p,hz,1,8192));
                assert(saved->check(p).issue==Resources::Issue::ok);
                assert(p->start_processing(p));
                auto plan=std::make_unique<Plan>(p);
                auto read=[&](unsigned pos,float* dst,unsigned n) {
                    clap_event_transport_t tr{};
                    tr.flags=CLAP_TRANSPORT_IS_PLAYING|CLAP_TRANSPORT_HAS_SECONDS_TIMELINE;
                    tr.song_pos_seconds=clap_sectime(pos)*CLAP_SECTIME_FACTOR/hz;
                    assert(plan->render(&tr,plan->planRevision(),dst,n,0)==Plan::Result::ok);
                };
                if (mode!=1) {
                    std::vector<Plan::Midi> raw;
                    for (const auto& e:events) if (!mode || e.status!=0xc0)
                        raw.push_back({at(unsigned(e.tick)),e.status,e.a,e.b});
                    assert(plan->prime(hz,1,raw,{0}));
                    read(0,mode?single.data():reference.data(),unsigned(reference.size()));
                } else {
                    Map map;
                    assert(map.prepare(hz,480,{{0,120},{488,80}})==Map::Result::ok);
                    assert(map.prime(*plan,2,resolved,{0,12,240,480,488,520,720,810})==Map::Result::ok);
                    for (unsigned i=0;i<actual.size();i+=113)
                        read(i,actual.data()+i,std::min(113u,unsigned(actual.size())-i));
                    assert(actual==reference);
                    for (unsigned tick:{12,240,480,488,520,720,810}) {
                        std::array<float,512> clip{};
                        read(at(tick),clip.data(),clip.size());
                        assert(std::equal(clip.begin(),clip.end(),reference.begin()+at(tick)));
                    }
                    for (unsigned tick:{0,480,720})
                        assert(std::any_of(actual.begin()+at(tick+40),actual.begin()+at(tick+160),
                                           [](float x){return std::abs(x)>.001f;}));
                }
                p->stop_processing(p);p->deactivate(p);
            }
            assert(std::equal(single.begin(),single.begin()+at(480),reference.begin()));
            assert(!std::equal(single.begin()+at(480),single.begin()+at(660),reference.begin()+at(480)));
            assert(std::equal(single.begin()+at(720),single.end(),reference.begin()+at(720)));
            if (voicedInput) std::cout<<"PASS voiced batch "<<batch<<" "<<hz<<" switch, bend, tempo and 7 seeks"<<std::endl;
            else std::cout<<"PASS synthetic nasal "<<hz<<" M k n NG, switch, bend, tempo and 7 seeks"<<std::endl;
        }
        }
        p->destroy(p);entry->deinit();FreeLibrary(dll);
        return 0;
    }
    if (englishNasals) {
        using Line=ostf_example::IsolatedLine;
        using Recall=ostf_example::LiveRecall;
        using Map=ostf_example::LiveTempo;
        using Plan=ostf_example::LiveTimeline;
        using Join=ostf::singing::RecordedNasal;
        _setmode(_fileno(stdin),_O_BINARY);
        const auto* bank=static_cast<const ostf_live_recordings_t*>(ext(OSTF_LIVE_RECORDINGS_V1));
        ostf_live_identity_t id{"test","1","nasals","1"};
        std::array<std::vector<uint8_t>,4> bytes;
        std::array<ostf_live_recording_t,4> cv{};
        const char* names[]={"m","n","k",nullptr};
        for (unsigned i=0;i<4;++i) {
            unsigned v,n,pre,cross;
            assert(std::cin>>v>>n>>pre>>cross);
            assert(std::cin.get()=='\n' && n<=192000 && pre<=v && v<n);
            bytes[i].resize(24+2*n);
            assert(std::cin.read(reinterpret_cast<char*>(bytes[i].data()),bytes[i].size()));
            cv[i]={id,"ja",names[i],i==3?"ɴ":"a",65,v,n,pre,cross,bytes[i].data(),uint32_t(bytes[i].size())};
        }
        std::vector<Line::Row> rowsIn{
            {{"sum","sum","en","arpabet",{"S","AH","M"}},2,65,"ɴ",9000,1,960,2880,{},1248},
            {{"back","back","en-GB","ipa",{"b","æ","k"}},2,65,"a",3120,2,0,cv[2].pre},
            {{"sun","sun","en-US","ipa",{"s","ʌ","n"}},2,65,"ɴ",9000,3,2160,4080,{},1248},
            {{"sing","sing","en-US","arpabet",{"S","IH","NG"}},2,65,"ɴ",9000,4}};
        std::vector<ostf_live_recording_t> bodies{cv[3],cv[2],cv[3],cv[3]};
        std::vector<const ostf_live_recording_t*> heads{&cv[0],nullptr,&cv[1],nullptr};
        Line draft;
        auto bind=[&](size_t budget=1u<<20) {return draft.prepareRecorded(id,rowsIn,bodies,heads,budget);};
        auto offer=bind();
        assert(offer.issue==Line::Issue::proposal && offer.row==3 && draft.rows().empty());
        rowsIn[3].approved={"ŋ","ɴ"};
        assert(bind().issue==Line::Issue::ok);
        const auto* saved=draft.slot().recordings[0].packet;
        rowsIn[3].approved={"n","ɴ"};
        assert(bind().issue==Line::Issue::stale);
        rowsIn[3].approved={"ŋ","ɴ"};
        assert(bind(16).issue==Line::Issue::limit);
        heads[2]=nullptr;
        assert(bind().issue==Line::Issue::nasal);
        heads[2]=&cv[0];
        assert(bind().detail.issue==Line::Link::Issue::phone);
        heads[2]=&cv[1];
        cv[1].identity.bank_version="old";
        assert(bind().detail.issue==Line::Link::Issue::identity);
        cv[1].identity=id;
        bodies[3].identity.singer="other";
        assert(bind().issue==Line::Issue::identity);
        bodies[3].identity=id;
        heads[3]=&cv[1];
        assert(bind().issue==Line::Issue::argument);
        rowsIn.clear();
        Line line=std::move(draft);
        assert(line.slot().recordings[0].packet==saved && line.rows()[3].lyric.symbols[2]=="NG" &&
               !std::strcmp(line.slot().lyrics[2].text,"sun") && !std::strcmp(line.slot().lyrics[2].reading,"sun"));
        Recall::Parts direct{},mapped{};
        mapped[0][0]=line.slot();
        auto& slot=direct[0][0];
        std::array<Join,4> sounds;
        Join::Span body{cv[3].packet,cv[3].bytes,65,cv[3].vowel,cv[3].end};
        for (unsigned i:{0u,2u,3u}) {
            if (i==3) assert(sounds[i].prepare(body)==Join::Issue::applied);
            else {
                const auto& packet=cv[i/2];
                auto result=ostf::singing::RecordedNasalAttack::prepare(sounds[i],body,
                    {packet.packet,packet.bytes,i?2160u:960u,i?4080u:2880u},1248);
                assert(result.issue==ostf::singing::RecordedNasalAttack::Issue::applied);
            }
        }
        std::vector<Map::Event> events,resolved;
        for (unsigned i=0;i<4;++i) {
            if (i==1) {
                slot.recordings.push_back(cv[2]);
                slot.lyrics.push_back({65,"か",nullptr,"ja","k","a",-1,2,3120});
                slot.stops.push_back({"k",0,cv[2].pre,3120,false,true});
            } else {
                const auto& n=sounds[i];
                slot.recordings.push_back({id,"ja",nullptr,"ɴ",65,n.vowel,n.end,0,0,n.packet.data(),uint32_t(n.packet.size())});
                slot.lyrics.push_back({65,"ん",nullptr,"ja",nullptr,"ɴ",0,i+1,9000});
                slot.stops.push_back({});
            }
            events.push_back({240*i,0x90,65,110});
            events.push_back({240*i+180,0x80,65,0});
        }
        assert(bank && !bank->prepare(p,1,&id,slot.lyrics.data(),slot.recordings.data(),4,nullptr));
        assert(!match->pin(p,1,0,OSTF_VOICE_RECORDED,&id));
        for (unsigned hz:{44100,48000,96000}) {
            auto at=[&](unsigned tick) {
                auto t=tick<=488?tick*50:24400+(tick-488)*75;
                return unsigned(std::nearbyint(double(t)*hz/48000));
            };
            std::vector<float> reference(at(960)),actual(reference.size());
            for (bool adapted:{false,true}) {
                assert(Recall::restore(p,&config,adapted?mapped:direct,events,resolved).issue==Recall::Issue::ok);
                assert(p->activate(p,hz,1,8192) && p->start_processing(p));
                auto plan=std::make_unique<Plan>(p);
                auto read=[&](unsigned pos,float* dst,unsigned n) {
                    clap_event_transport_t tr{};
                    tr.flags=CLAP_TRANSPORT_IS_PLAYING|CLAP_TRANSPORT_HAS_SECONDS_TIMELINE;
                    tr.song_pos_seconds=clap_sectime(pos)*CLAP_SECTIME_FACTOR/hz;
                    assert(plan->render(&tr,plan->planRevision(),dst,n,0)==Plan::Result::ok);
                };
                if (!adapted) {
                    std::vector<Plan::Midi> raw;
                    for (const auto& e:events) raw.push_back({at(unsigned(e.tick)),e.status,e.a,e.b});
                    assert(plan->prime(hz,1,raw,{0}));
                    read(0,reference.data(),unsigned(reference.size()));
                } else {
                    Map map;
                    assert(map.prepare(hz,480,{{0,120},{488,80}})==Map::Result::ok);
                    assert(map.prime(*plan,2,resolved,{0,12,240,480,488,494,720,810})==Map::Result::ok);
                    for (unsigned i=0;i<actual.size();i+=113)
                        read(i,actual.data()+i,std::min(113u,unsigned(actual.size())-i));
                    assert(actual==reference);
                    for (unsigned tick:{12,240,480,488,494,720,810}) {
                        std::array<float,512> clip{};
                        read(at(tick),clip.data(),clip.size());
                        assert(std::equal(clip.begin(),clip.end(),reference.begin()+at(tick)));
                    }
                    for (unsigned tick:{0,480,720})
                        assert(std::any_of(actual.begin()+at(tick+40),actual.begin()+at(tick+160),
                                           [](float x){return std::abs(x)>.001f;}));
                    assert(std::all_of(actual.begin()+at(340),actual.begin()+at(410),[](float x){return x==0;}));
                }
                p->stop_processing(p);p->deactivate(p);
            }
            std::cout<<"PASS mixed nasal "<<hz<<" M k n NG, tempo, 7 seeks, consent"<<std::endl;
        }
        p->destroy(p);entry->deinit();FreeLibrary(dll);
        return 0;
    }
    if (stopInput) {
        using Recall=ostf_example::LiveRecall;
        using Map=ostf_example::LiveTempo;
        using Plan=ostf_example::LiveTimeline;
        _setmode(_fileno(stdin),_O_BINARY);
        const auto* bank=static_cast<const ostf_live_recordings_t*>(ext(OSTF_LIVE_RECORDINGS_V1));
        const auto* stops=static_cast<const ostf_live_stop_t*>(ext(OSTF_LIVE_STOP_V1));
        const auto* gen=static_cast<const ostf_live_synth_stop_t*>(ext(OSTF_LIVE_SYNTH_STOP_V1));
        assert(bank && stops);
        ostf_live_identity_t singer{"test","1","stops","1"};
        Recall::Parts parts{};
        auto& slot=parts[0][0];
        std::array<std::vector<uint8_t>,3> packets;
        const auto* noise=static_cast<const ostf_live_unvoiced_t*>(ext(OSTF_LIVE_UNVOICED_V1));
        assert(noise);
        const char* names[]={unvoiced?"s":"b",unvoiced?"k":"d",unvoiced?"h":"ɡ"};
        const char* kana[]={unvoiced?"さ":"ば",unvoiced?"か":"だ",unvoiced?"は":"が"};
        std::vector<Map::Event> events,resolved;
        for (unsigned i=0;i<3;++i) {
            if (generatedStops) {
                slot.lyrics.push_back({65,kana[i],nullptr,"ja",names[i],"a",-1,71+i,3120});
                slot.stops.push_back({names[i],0,0,3120,true,unvoiced});
            } else {
                unsigned v,n,pre,cross;
                assert(std::cin>>v>>n>>pre>>cross);
                assert(std::cin.get()=='\n' && n<=192000 && pre>=96 && pre<=v);
                auto& buf=packets[i];
                buf.resize(24+2*n);
                assert(std::cin.read(reinterpret_cast<char*>(buf.data()),buf.size()));
                slot.lyrics.push_back({65,kana[i],nullptr,"ja",names[i],"a",-1,0,0});
                slot.recordings.push_back({singer,"ja",names[i],"a",65,v,n,pre,cross,buf.data(),uint32_t(buf.size())});
                slot.stops.push_back({names[i],unvoiced?0u:pre-96,pre,3120,false,unvoiced});
            }
            events.push_back({240*i,0x90,65,110});
            events.push_back({240*i+180,0x80,65,0});
        }
        auto guest=config;
        guest.singer="guest";guest.scale=1.15;
        if (generatedStops) {
            auto& alt=parts[0][1];
            alt=slot;alt.alternateSynth=&guest;
            ostf_live_identity_t second{"guest","1","vowels","1"};
            assert(api->select(p,&config));
            assert(!lyrics->prepare(p,1,slot.lyrics.data(),3,nullptr));
            assert(!programs->prepare(p,1,alt.lyrics.data(),3,&guest,nullptr,nullptr,nullptr));
            assert(!match->pin(p,1,0,OSTF_VOICE_SYNTH,&lead));
            assert(!match->pin(p,1,1,OSTF_VOICE_SYNTH,&second));
            assert(gen && gen->set(p,1,0,0,"d",3120)==OSTF_LIVE_ONSET);
            if (unvoiced) {
                assert(noise->set(p,1,1,1,"k",true,0,0,479)==OSTF_LIVE_TIMING);
                assert(noise->set(p,1,0,0,"s",false,0,240,3120)==OSTF_LIVE_ARGUMENT);
                assert(noise->set(p,1,0,0,"s",true,0,240,3120)==OSTF_LIVE_ARGUMENT);
            } else assert(gen->set(p,1,1,1,"d",479)==OSTF_LIVE_TIMING);
            assert(stops->set(p,1,0,0,"b",0,96,3120)==OSTF_LIVE_ARGUMENT);
            events.insert(events.begin()+4,{470,0xc0,0,0});
            events.insert(events.begin()+2,{230,0xc0,1,0});
        } else {
            assert(!bank->prepare(p,1,&singer,slot.lyrics.data(),slot.recordings.data(),3,nullptr));
            assert(!match->pin(p,1,0,OSTF_VOICE_RECORDED,&singer));
            assert(stops->set(p,1,0,0,"d",0,96,3120)==OSTF_LIVE_ONSET);
            if (unvoiced) {
                assert(noise->set(p,1,0,1,"k",false,0,slot.recordings[1].pre+1,3120)==OSTF_LIVE_TIMING);
                assert(noise->set(p,1,0,1,"k",true,0,0,3120)==OSTF_LIVE_ARGUMENT);
                assert(noise->set(p,1,0,0,"h",false,0,240,3120)==OSTF_LIVE_ONSET);
            } else {
                assert(stops->set(p,1,0,1,"d",1,97,3120)==OSTF_LIVE_TIMING);
                assert(stops->set(p,1,0,1,"d",0,96,479)==OSTF_LIVE_TIMING);
            }
            assert(gen && gen->set(p,1,0,0,"b",3120)==OSTF_LIVE_ARGUMENT);
        }
        assert(Recall::restore(p,&config,parts,events,resolved).issue==Recall::Issue::ok);
        if (generatedStops) {
            using Resources=ostf_example::LiveResources;
            Resources::Reference saved;
            assert(p->activate(p,48000,1,8192));
            assert(Resources::capture(saved,p,1u<<20).issue==Resources::Issue::ok);
            p->deactivate(p);
            auto checkResources=[&]() {
                assert(p->activate(p,48000,1,8192));
                auto issue=saved->check(p).issue;
                p->deactivate(p);
                return issue;
            };
            assert(api->select(p,&config) && checkResources()==Resources::Issue::ok);
            auto changed=config;
            changed.scale=1.12;
            assert(api->select(p,&changed) && checkResources()==Resources::Issue::mismatch);
            assert(api->select(p,&config) && checkResources()==Resources::Issue::ok);
            ++slot.lyrics[0].seed;
            assert(Recall::restore(p,&config,parts,events,resolved).issue==Recall::Issue::ok);
            assert(checkResources()==Resources::Issue::mismatch);
            --slot.lyrics[0].seed;
            assert(Recall::restore(p,&config,parts,events,resolved).issue==Recall::Issue::ok);
            assert(checkResources()==Resources::Issue::ok);
        }
        using Line=ostf_example::IsolatedLine;
        Line staged;
        std::vector<Line::Row> english;
        for (unsigned i=0;i<3;++i) {
            const auto& input=slot.lyrics[i];
            const auto& stop=slot.stops[i];
            const char* token=unvoiced?(i==0?"TH":i==1?"k":"HH"):(i==0?"B":i==1?"d":"G");
            ostf::singing::FormantLyric source{"display","reading",i==1?"en-GB":"en-US",
                                               i==1?"ipa":"arpabet",{i==1?"ɑ":"AA",token}};
            english.push_back({source,1,input.key,"a",stop.frames48,input.seed,stop.begin48,stop.end48});
        }
        auto bindEnglish=[&]() {return staged.prepare(english,generatedStops,slot.recordings);};
        if (unvoiced) {
            auto proposal=bindEnglish();
            assert(proposal.issue==Line::Issue::proposal && !proposal.row && staged.rows().empty());
            assert(!std::strcmp(proposal.plan.sourceIpa,"θ") && !std::strcmp(proposal.plan.target,"s"));
            english[0].approved={"θ","s"};
        }
        assert(bindEnglish().issue==Line::Issue::ok);
        const auto* prior=staged.slot().lyrics[1].text;
        english[1].lyric.symbols[1]="ð";
        auto failedLine=bindEnglish();
        assert(failedLine.issue==Line::Issue::mapping && failedLine.row==1 &&
               failedLine.plan.issue==Line::Plan::Issue::unsupported);
        english[1].lyric.symbols[1]="ŋ";
        assert(bindEnglish().issue==Line::Issue::nasal);
        english[1].lyric.symbols[1]=unvoiced?"k":"d";
        english[0].approved={"ʃ","ɕ"};
        assert(bindEnglish().issue==Line::Issue::stale && prior==staged.slot().lyrics[1].text);
        english.clear();
        Line mapped=std::move(staged);
        assert(mapped.rows()[0].lyric.symbols[1]==(unvoiced?"TH":"B") &&
               mapped.rows()[1].lyric.alphabet=="ipa" && mapped.bindings()[1].index==1 &&
               !std::strcmp(mapped.slot().lyrics[0].text,"display") &&
               !std::strcmp(mapped.slot().lyrics[0].reading,"reading"));
        auto EnglishParts=parts;
        EnglishParts[0][0]=mapped.slot();
        if (generatedStops) {
            EnglishParts[0][1]=mapped.slot();
            EnglishParts[0][1].alternateSynth=&guest;
        }
        for (const auto& e:resolved) assert(!e.advance48);
        for (unsigned hz:{44100,48000,96000}) {
            assert(p->activate(p,hz,1,8192) && p->start_processing(p));
            assert(stops->set(p,1,0,1,"d",0,96,3120)==OSTF_LIVE_ACTIVE);
            assert(gen->set(p,1,0,1,"d",3120)==OSTF_LIVE_ACTIVE);
            auto timeline=std::make_unique<Plan>(p);
            Map map;
            assert(map.prepare(hz,480,{{0,120},{250,80}})==Map::Result::ok);
            auto at=[&](unsigned tick) {
                auto source=tick<=250?50*tick:12500+75*(tick-250);
                return unsigned(std::nearbyint(double(source)*hz/48000));
            };
            auto read=[&](unsigned pos,float* dst,unsigned n) {
                clap_event_transport_t tr{};
                tr.flags=CLAP_TRANSPORT_IS_PLAYING|CLAP_TRANSPORT_HAS_SECONDS_TIMELINE;
                tr.song_pos_seconds=clap_sectime(pos)*CLAP_SECTIME_FACTOR/hz;
                assert(timeline->render(&tr,timeline->planRevision(),dst,n,0)==Plan::Result::ok);
            };
            std::vector<Plan::Midi> raw;
            for (const auto& e:events) raw.push_back({at(unsigned(e.tick)),e.status,e.a,e.b});
            assert(timeline->prime(hz,1,raw,{0}));
            std::vector<float> reference(hz),actual(hz);
            read(0,reference.data(),hz);
            timeline.reset();
            p->stop_processing(p);p->deactivate(p);
            assert(Recall::restore(p,&config,EnglishParts,events,resolved).issue==Recall::Issue::ok);
            assert(p->activate(p,hz,1,8192) && p->start_processing(p));
            timeline=std::make_unique<Plan>(p);
            assert(map.prime(*timeline,2,resolved,{0,60,240,250,284,480,522})==Map::Result::ok);
            for (unsigned n=0;n<hz;n+=113) read(n,actual.data()+n,std::min(113u,hz-n));
            assert(reference==actual);
            for (auto tick:{0,240,480}) {
                auto start=actual.begin()+at(tick);
                if (unvoiced && tick==240)
                    assert(std::all_of(start,start+hz/20,[](float x){return x==0;}));
                else if (unvoiced)
                    assert(std::any_of(start,start+hz/20,[](float x){return std::abs(x)>.0001f;}));
                else assert(std::any_of(start,start+hz/20,[](float x){return std::abs(x)>.01f;}));
                assert(std::any_of(start+hz*63/1000+2,start+hz*65/1000-2,[](float x){return x!=0;}));
                assert(std::all_of(start+hz*8/100,actual.begin()+at(tick+180),[](float x){return x==0;}));
            }
            for (unsigned tick:{60,240,250,284,480,522}) {
                std::array<float,512> clip{};
                read(at(tick),clip.data(),clip.size());
                assert(std::equal(clip.begin(),clip.end(),actual.begin()+at(tick)));
            }
            if (generatedStops) {
                raw.erase(std::remove_if(raw.begin(),raw.end(),[](auto e){return e.status==0xc0;}),raw.end());
                assert(timeline->prime(hz,3,raw,{0}));
                read(0,actual.data(),hz);
                assert(std::equal(actual.begin(),actual.begin()+at(240),reference.begin()));
                assert(!std::equal(actual.begin()+at(240),actual.begin()+at(420),reference.begin()+at(240)));
                assert(std::equal(actual.begin()+at(480),actual.end(),reference.begin()+at(480)));
            }
            p->stop_processing(p);p->deactivate(p);
            assert(Recall::restore(p,&config,parts,events,resolved).issue==Recall::Issue::ok);
            std::cout<<"PASS English isolated "<<hz<<(unvoiced?" TH k HH":" B d G")
                     <<(generatedStops?" synth":" recorded")<<" direct PCM match"<<std::endl;
            std::cout<<(unvoiced?(synthNoise?"PASS generated unvoiced ":"PASS recorded unvoiced "):
                                   (generatedStops?"PASS generated stops ":"PASS finite stops "))
                     <<hz<<" silence, tempo, six seeks"<<std::endl;
        }
        const auto* midiRun=static_cast<const ostf_live_midi_run_t*>(ext(OSTF_LIVE_MIDI_RUN_V1));
        // Follow the isolated consonant with a vowel, without another onset.
        // Compare replacing a held key with pre-scheduling all three attacks.
        const auto* index=static_cast<const ostf_live_key_map_t*>(ext(OSTF_LIVE_KEY_MAP_V1));
        const auto* priorChoices=static_cast<const ostf_live_key_choices_t*>(ext(OSTF_LIVE_KEY_CHOICES_V2));
        const auto* choices=static_cast<const ostf_live_key_choices_t*>(ext(OSTF_LIVE_KEY_CHOICES_V3));
        const auto* mode=static_cast<const ostf_live_polyphony_t*>(ext(OSTF_LIVE_POLYPHONY_V1));
        assert(index && priorChoices && choices && mode && midiRun && !index->enable(p,1,true));
        if (!generatedStops) {
            const auto* v4=static_cast<const ostf_live_key_choices_t*>(ext(OSTF_LIVE_KEY_CHOICES_V4));
            const auto* old=static_cast<const ostf_live_note_accent_t*>(ext(OSTF_LIVE_NOTE_ACCENT_V1));
            const auto* current=static_cast<const ostf_live_note_accent_t*>(ext(OSTF_LIVE_NOTE_ACCENT_V2));
            assert(v4 && old && current && !v4->enable(p,1,true));
            const auto vowel=slot.recordings[1].vowel;
            assert(vowel && slot.recordings[1].pre<=vowel);
            for (unsigned hz:{44100,48000,96000}) for (bool poly:{false,true}) {
                assert(mode->enable(p,poly));
                const unsigned cut=hz/5;
                const unsigned prefix=unsigned(uint64_t(vowel)*hz/48000);
                auto perform=[&](unsigned mask,bool direct,bool spectral=false,unsigned gate=0,unsigned half=0,unsigned stable=0,unsigned last=0,bool shorten=false) {
                    auto prepared=parts;
                    auto& line=prepared[0][0];
                    line.stops.clear();
                    if (spectral) {
                        line.delivery.resize(3);
                        line.delivery[1]={Recall::Spectrum::tracking,false,gate,half,stable,last};
                    }
                    if (shorten) {
                        const auto pre=line.recordings[1].pre;
                        const auto budget=std::max(pre*3/4,line.recordings[1].overlap);
                        assert(budget<pre && Recall::fitPickup(line,1,0,budget,true)==Recall::Issue::ok);
                        const auto& fitted=line.recordings[1];
                        const auto& orig=slot.recordings[1];
                        assert(fitted.vowel==vowel-(pre-budget) && fitted.pre==budget);
                        assert(std::equal(orig.packet+24+2*pre,orig.packet+orig.bytes,fitted.packet+24+2*budget));
                    }
                    const auto prefix=unsigned(uint64_t(line.recordings[1].vowel)*hz/48000);
                    const auto duration=prefix+hz/5;
                    line.expression.resize(3);
                    auto& x=line.expression[1];
                    if (mask&1) {
                        line.entries.resize(3);
                        line.entries[1]={-88,2400,true};
                    }
                    if (mask&2) {
                        x.rate=hz;
                        x.linear=true;
                        x.end=duration;
                        x.points={{0,30},{prefix+hz/20,-40},{duration,20}};
                    }
                    if (mask&4) {
                        x.rate=hz;
                        x.accentEnd=duration;
                        x.intensity=.8;
                        x.layered=true;
                        x.elapsed=71;
                    }
                    if (mask&8) {
                        line.levels.resize(3);
                        line.levels[1]={hz,1,0,{{0,.43},{duration,.95}}};
                    }
                    if (mask&16) {
                        line.stress.resize(3);
                        line.stress[1]={2,line.recordings[1].vowel,4800,false};
                    }
                    assert(Recall::restore(p,&config,prepared,events,resolved).issue==Recall::Issue::ok);
                    assert(old->set(p,1,0,0,hz,0,duration,.8,0)==OSTF_LIVE_ARGUMENT);
                    assert(current->set(p,1,0,0,hz,0,duration,.8,duration)==OSTF_LIVE_TIMING);
                    const ostf_live_transition_t sequence[]={{0,true},{cut,true}};
                    if (direct) assert(!midiRun->arm(p,1,0,0,hz,sequence,2));
                    assert(p->activate(p,hz,1,8192) && p->start_processing(p));
                    auto plan=std::make_unique<Plan>(p);
                    std::vector<Plan::Midi> midi{{0,0x90,65,86}};
                    if (!direct) midi.push_back({cut,0xb0,110,1});
                    assert(plan->prime(hz,24,midi,{0,cut,cut+prefix/2,cut+prefix,cut+prefix+hz/20}));
                    auto read=[&](unsigned pos,float* dst,unsigned n) {
                        clap_event_transport_t tr{};
                        tr.flags=CLAP_TRANSPORT_IS_PLAYING|CLAP_TRANSPORT_HAS_SECONDS_TIMELINE;
                        tr.song_pos_seconds=clap_sectime(pos)*CLAP_SECTIME_FACTOR/hz;
                        assert(plan->render(&tr,24,dst,n,0)==Plan::Result::ok);
                    };
                    std::vector<float> audio(cut+duration);
                    const unsigned width=direct?256:113;
                    for (unsigned i=0;i<audio.size();i+=width)
                        read(i,audio.data()+i,std::min(width,unsigned(audio.size())-i));
                    for (unsigned pos:{cut,cut+prefix/2,cut+prefix,cut+prefix+hz/20}) {
                        std::array<float,512> clip{};
                        read(pos,clip.data(),clip.size());
                        assert(std::equal(clip.begin(),clip.end(),audio.begin()+pos));
                    }
                    plan.reset();
                    p->stop_processing(p);p->deactivate(p);
                    return audio;
                };
                const auto native=perform(31,false,true);
                // Host-supplied test marker, not phonetic annotation of this bank.
                const auto transition=perform(31,false,true,vowel+4800,0,vowel+7200);
                assert(transition==perform(31,true,true,vowel+4800,0,vowel+7200));
                assert(transition!=native && std::equal(native.begin(),native.begin()+cut+prefix,transition.begin()));
                std::cout<<"PASS voiced opening "<<hz<<(poly?" poly ":" mono ")<<names[1]
                         <<" held controls, prefix and four seeks"<<std::endl;
                const auto limited=perform(31,false,true,vowel+4800,0,vowel+7200,vowel+10800);
                assert(limited==perform(31,true,true,vowel+4800,0,vowel+7200,vowel+10800));
                assert(limited!=transition && std::equal(transition.begin(),transition.begin()+cut+prefix,limited.begin()));
                std::cout<<"PASS stable end "<<hz<<(poly?" poly ":" mono ")<<names[1]
                         <<" held controls, prefix and four seeks"<<std::endl;
                const auto fitted=perform(31,false,true,vowel+4800,0,vowel+7200,vowel+10800,true);
                assert(fitted==perform(31,true,true,vowel+4800,0,vowel+7200,vowel+10800,true));
                assert(fitted.size()<limited.size() && std::equal(fitted.begin(),fitted.begin()+cut,limited.begin()));
                std::cout<<"PASS pickup budget "<<hz<<(poly?" poly ":" mono ")<<names[1]
                         <<" saved "<<limited.size()-fitted.size()<<" frames and four seeks"<<std::endl;
                const auto held=perform(31,false,true,0,11040);
                assert(held==perform(31,true,true,0,11040) && held!=native);
                assert(std::equal(native.begin(),native.begin()+cut+prefix,held.begin()));
                std::cout<<"PASS open hold "<<hz<<(poly?" poly ":" mono ")<<names[1]
                         <<" held controls, prefix and four seeks"<<std::endl;
                const auto length=slot.recordings[1].end*2;
                const auto stretched=perform(31,false,true,length);
                assert(stretched==perform(31,true,true,length) && native!=stretched);
                assert(std::equal(native.begin(),native.begin()+cut+prefix,stretched.begin()));
                std::cout<<"PASS timed sustain "<<hz<<(poly?" poly ":" mono ")<<names[1]
                         <<" gate48 "<<length<<" held controls, prefix and four seeks"<<std::endl;
                const auto complete=perform(31,true);
                assert(perform(31,false)==complete);
                for (unsigned omit:{1,2,4,8,16}) {
                    const auto less=perform(31^omit,false);
                    assert(less!=complete);
                    if (omit<=2) assert(std::equal(less.begin(),less.begin()+cut+prefix,complete.begin()));
                }
                std::cout<<"PASS recorded controls "<<hz<<(poly?" poly ":" mono ")<<names[1]
                         <<" prefix "<<prefix<<" entry, pitch, accent, level, stress and 4 seeks"<<std::endl;
            }
        }
        for (auto& part:parts[0]) if (!part.lyrics.empty()) {
            part.stops[0]={};
            part.stops[2]={};
        }
        // Keep only the marked vowel from the final CV in this private test.
        // Copy complete 16-bit frames and adjust the packet length in LE.
        std::vector<uint8_t> vowelPacket;
        for (auto& part:parts[0]) if (!part.lyrics.empty()) {
            part.lyrics[2]={65,"あ",nullptr,"ja",nullptr,"a",0,73,0};
            if (!part.recordings.empty()) {
                auto& last=part.recordings[2];
                assert(last.end>last.vowel && last.bytes==24+2*last.end);
                const auto frames=last.end-last.vowel;
                vowelPacket.assign(last.packet,last.packet+24);
                vowelPacket.insert(vowelPacket.end(),last.packet+24+2*last.vowel,last.packet+last.bytes);
                for (unsigned i=0;i<4;++i) vowelPacket[12+i]=uint8_t(frames>>(8*i));
                last={singer,"ja",nullptr,"a",65,0,frames,0,0,vowelPacket.data(),uint32_t(vowelPacket.size())};
            }
        }
        for (unsigned hz:{44100,48000,96000}) for (bool poly:{false,true}) {
            const unsigned cut=hz/5,span=unsigned(std::nearbyint(3120.*hz/48000));
            auto replay=[&](unsigned version,bool early,bool late) {
                assert(mode->enable(p,poly));
                assert(Recall::restore(p,&config,parts,events,resolved).issue==Recall::Issue::ok);
                assert(!(version==2?priorChoices:choices)->enable(p,1,true));
                const ostf_live_transition_t direct[]={{0,true},{cut,true},{span,true}};
                const ostf_live_transition_t group[]={{0,true},{span,true}};
                for (unsigned j=0;j<(generatedStops?2u:1u);++j) {
                    if (!version) assert(!midiRun->arm(p,1,j,0,hz,direct,3));
                    else assert(!midiRun->arm(p,1,j,1,hz,group,2));
                }
                assert(p->activate(p,hz,1,8192) && p->start_processing(p));
                auto plan=std::make_unique<Plan>(p);
                std::vector<Plan::Midi> input{{0,0x90,65,79}};
                if (generatedStops) input.push_back({cut/2,0xc0,1,0});
                if (late) input.push_back({cut-1,0x80,65,0});
                if (version>1) input.push_back({cut,0xb0,110,1});
                if (early) input.push_back({cut+span,0x80,65,0});
                assert(plan->prime(hz,19,input,{0,cut,cut+span/2,cut+span}));
                auto read=[&](unsigned pos,float* dst,unsigned n) {
                    clap_event_transport_t tr{};
                    tr.flags=CLAP_TRANSPORT_IS_PLAYING|CLAP_TRANSPORT_HAS_SECONDS_TIMELINE;
                    tr.song_pos_seconds=clap_sectime(pos)*CLAP_SECTIME_FACTOR/hz;
                    assert(plan->render(&tr,19,dst,n,0)==Plan::Result::ok);
                };
                std::vector<float> audio(hz/2);
                read(0,audio.data(),unsigned(audio.size()));
                for (unsigned pos:{cut,cut+span/2,cut+span}) {
                    std::array<float,768> clip{};
                    read(pos,clip.data(),clip.size());
                    assert(std::equal(clip.begin(),clip.end(),audio.begin()+pos));
                }
                plan.reset();
                p->stop_processing(p);p->deactivate(p);
                return audio;
            };
            const auto original=replay(1,false,false),expected=replay(0,false,false);
            assert(expected!=original && replay(3,false,false)==expected);
            assert(std::any_of(expected.begin()+cut+span+hz/100,expected.end(),
                               [](float x){return std::abs(x)>1.e-5f;}));
            assert(replay(2,false,false)==original);
            assert(replay(3,true,false)==replay(0,true,false));
            assert(replay(3,false,true)==replay(1,false,true));
            std::cout<<"PASS finite choice "<<hz<<(poly?" poly":" mono")
                     <<(generatedStops?" synthetic ":" recorded ")<<names[1]
                     <<" to vowel, early off, late refusal, V2 and 3 seeks"<<std::endl;
        }
        p->destroy(p);entry->deinit();FreeLibrary(dll);
        return 0;
    }
    if (spectrumInput) {
        const auto* spectrum=static_cast<const ostf_live_spectrum_t*>(ext(OSTF_LIVE_SPECTRUM_V2));
        const auto* bank=static_cast<const ostf_live_recordings_t*>(ext(OSTF_LIVE_RECORDINGS_V1));
        const auto* pitch=static_cast<const ostf_live_pitch_t*>(ext(OSTF_LIVE_PITCH_V1));
        assert(spectrum && bank && pitch);
        const ostf_live_identity_t id{"test","1","spectrum","1"};
        constexpr unsigned frames=26400,lead=2400;
        constexpr double tau=6.283185307179586;
        std::vector<uint8_t> data(24+2*frames);
        std::memcpy(data.data(),"OSTFPCM1",8);
        data[8]=128;data[9]=187;data[12]=frames%256;data[13]=frames/256;
        for (unsigned n=0;n<frames;++n) {
            const double angle=tau*220*n/48000;
            const auto word=uint16_t(n<lead ? int(n) : std::lround(2400*std::sin(angle)+
                2800*std::sin(2*angle)+8400*std::sin(4*angle)));
            data[24+2*n]=uint8_t(word);data[25+2*n]=uint8_t(word>>8);
        }
        const ostf_live_recording_t sample{id,"ja","s","a",57,lead,frames,lead,0,data.data(),uint32_t(data.size())};
        const ostf_live_unit_t unit{57,"test",nullptr,"ja","s","a",lead,0,0};
        {
            using Join=ostf::singing::RecordedNasal;
            Join nasal;
            Join::Span body{data.data(),data.size(),57,lead,frames};
            Join::Span head{data.data(),data.size(),57,lead+47,lead+47+1248};
            auto first=sample;
            auto initial=unit;
            std::vector<uint8_t> ma,nn;
            if (nasalInput) {
                _setmode(_fileno(stdin),_O_BINARY);
                auto receive=[](std::vector<uint8_t>& bytes,unsigned& boundary,unsigned& count,
                                unsigned& pre,unsigned& cross) {
                    assert(std::cin>>boundary>>count>>pre>>cross);
                    assert(std::cin.get()=='\n' && count<=192000 && boundary<count);
                    bytes.resize(24+2*count);
                    assert(std::cin.read(reinterpret_cast<char*>(bytes.data()),bytes.size()));
                };
                unsigned v,n,pre,cross;
                receive(ma,v,n,pre,cross);
                first={id,"ja",alveolar?"n":"m","a",65,v,n,pre,cross,ma.data(),uint32_t(ma.size())};
                initial={65,alveolar?"な":"ま",nullptr,"ja",first.onset,"a",int32_t(pre),0,0};
                receive(nn,v,n,pre,cross);
                body={nn.data(),nn.size(),65,v,n};
                assert(nasal.prepare(body)==Join::Issue::applied && nasal.vowel==0 && nasal.end==n-v);
                assert(!std::memcmp(nasal.packet.data()+24+192,nn.data()+24+2*v+192,2*(n-v-96)));
                if (prefixInput) {
                    using Link=ostf_example::RecordedNasalLink;
                    Link link;
                    ostf_live_recording_t sustain{id,"ja",nullptr,"ɴ",65,v,n,pre,cross,nn.data(),uint32_t(nn.size())};
                    auto run=[&](const auto& row,unsigned stop) {
                        return link.prepare(id,row,sustain,alveolar?"n":"m",alveolar?2160:960,stop,1248);
                    };
                    unsigned stop=alveolar?4080:2880;
                    auto result=run(first,stop);
                    std::cout<<"nasal root "<<first.onset<<" "<<result.tuning.measured
                             <<" status "<<int(result.tuning.issue)<<" detail "<<int(result.tuning.detail)<<std::endl;
                    assert(result.issue==Link::Issue::ok && link.sound.vowel==1008);
                    const auto saved=link.sound.packet;
                    auto bad=first;
                    bad.identity.singer_version="other";
                    assert(run(bad,stop).issue==Link::Issue::identity);
                    bad=first;bad.onset=alveolar?"m":"n";
                    assert(run(bad,stop).issue==Link::Issue::phone);
                    assert(run(first,first.vowel+1).issue==Link::Issue::marker && saved==link.sound.packet);
                    nasal=std::move(link.sound);
                }
            } else assert(nasal.prepare(body,&head)==Join::Issue::applied);
            const auto pitchKey=uint8_t(body.key);
            const ostf_live_recording_t pair[]{first,{id,"ja",nullptr,"ɴ",pitchKey,nasal.vowel,nasal.end,
                0,0,nasal.packet.data(),uint32_t(nasal.packet.size())}};
            const ostf_live_unit_t lyrics[]{initial,{pitchKey,"ん",nullptr,"ja",nullptr,"ɴ",0,1,0}};
            assert(!bank->prepare(p,1,&id,lyrics,pair,2,nullptr));
            for (unsigned hz:{44100,48000,96000}) {
                auto play=[&](unsigned width) {
                    assert(p->activate(p,hz,1,1024) && p->start_processing(p));
                    std::vector<float> out(hz);
                    for (unsigned i=0;i<hz;i+=width) {
                        input.events.clear();
                        if (!i) input.add(0,0x90,pitchKey,110);
                        if (i<=hz/4 && hz/4<i+width) input.add(hz/4-i,0xb0,22,pitchKey);
                        if (i<=hz*9/10 && hz*9/10<i+width) input.add(hz*9/10-i,0x80,pitchKey,0);
                        assert(process(out.data()+i,std::min(width,hz-i))==CLAP_PROCESS_CONTINUE);
                    }
                    p->stop_processing(p);p->deactivate(p);
                    return out;
                };
                auto pcm=play(113);
                assert(pcm==play(257));
                for (unsigned n=hz/4;n<hz*8/10;n+=hz/100)
                    assert(std::any_of(pcm.begin()+n,pcm.begin()+n+hz/100,[](float x){return std::abs(x)>.001f;}));
                if (prefixInput) {
                    using Map=ostf_example::LiveTempo;
                    using Plan=ostf_example::LiveTimeline;
                    assert(p->activate(p,hz,1,8192) && p->start_processing(p));
                    auto timeline=std::make_unique<Plan>(p);
                    Map map;
                    assert(map.prepare(hz,480,{{0,120},{248,80}})==Map::Result::ok);
                    auto at=[&](unsigned tick) {
                        auto source=tick<=248?50*tick:12400+75*(tick-248);
                        return unsigned(std::nearbyint(double(source)*hz/48000));
                    };
                    auto read=[&](unsigned pos,float* dst,unsigned n) {
                        clap_event_transport_t tr{};
                        tr.flags=CLAP_TRANSPORT_IS_PLAYING|CLAP_TRANSPORT_HAS_SECONDS_TIMELINE;
                        tr.song_pos_seconds=clap_sectime(pos)*CLAP_SECTIME_FACTOR/hz;
                        assert(timeline->render(&tr,timeline->planRevision(),dst,n,0)==Plan::Result::ok);
                    };
                    assert(timeline->prime(hz,1,{{0,0x90,65,110},{at(240),0xb0,22,65},
                        {at(252),0xe0,0,80},{at(560),0xe0,0,64},{at(656),0x80,65,0}},{0}));
                    std::vector<float> reference(hz),actual(hz);
                    read(0,reference.data(),hz);
                    assert(map.prime(*timeline,2,{{0,0x90,65,110},{240,0xb0,22,65},
                        {252,0xe0,0,80},{560,0xe0,0,64},{656,0x80,65,0}},
                        {0,240,248,252,257,560,656})==Map::Result::ok);
                    for (unsigned n=0;n<hz;n+=113)
                        read(n,actual.data()+n,std::min(113u,hz-n));
                    assert(reference==actual);
                    for (unsigned tick:{240,248,252,257,560,656}) {
                        std::array<float,512> clip{};
                        read(at(tick),clip.data(),clip.size());
                        assert(std::equal(clip.begin(),clip.end(),actual.begin()+at(tick)));
                    }
                    p->stop_processing(p);p->deactivate(p);
                    std::cout<<"PASS nasal link "<<first.onset<<" "<<hz<<" tempo, bend, six seeks"<<std::endl;
                }
                std::cout<<"PASS recorded nasal "<<hz<<" held CC22, sustain, 113/257"<<std::endl;
            }
        }
        if (nasalInput) {
            p->destroy(p);entry->deinit();FreeLibrary(dll);
            return 0;
        }
        assert(bank->prepare(p,1,&id,&unit,&sample,1,nullptr)==OSTF_LIVE_OK);
        assert(spectrum->set(p,0,0,0,true)==OSTF_LIVE_ARGUMENT);
        assert(spectrum->set(p,1,0,1,true)==OSTF_LIVE_MISSING);
        for (unsigned hz:{44100,48000,96000}) {
            const ostf_live_point_t points[]={{hz/20,0},{hz/5,1200}};
            assert(pitch->set(p,1,0,0,hz,hz/20,hz,false,points,2)==OSTF_LIVE_OK);
            auto run=[&](bool enabled,unsigned width) {
                assert(spectrum->set(p,1,0,0,enabled)==OSTF_LIVE_OK);
                assert(p->activate(p,hz,1,1024) && p->start_processing(p));
                assert(spectrum->set(p,1,0,0,false)==OSTF_LIVE_ACTIVE);
                std::vector<float> pcm(hz*3/5);
                for (unsigned i=0;i<pcm.size();i+=width) {
                    input.events.clear();
                    if (!i) input.add(0,0x90,57,127);
                    if (i<=hz*2/5 && hz*2/5<i+width) input.add(hz*2/5-i,0xe0,127,127);
                    assert(process(pcm.data()+i,std::min(width,unsigned(pcm.size())-i))==CLAP_PROCESS_CONTINUE);
                }
                p->stop_processing(p);p->deactivate(p);
                return pcm;
            };
            const auto dry=run(false,113),wet=run(true,113);
            assert(wet==run(true,257) && dry==run(false,257));
            const auto* cached=spectrum;
            spectrum=static_cast<const ostf_live_spectrum_t*>(ext(OSTF_LIVE_SPECTRUM_V1));
            assert(spectrum);
            const auto reference=run(true,257);
            for (unsigned i=0;i<wet.size();++i) assert(std::abs(reference[i]-wet[i])<.0001f);
            // A continuously moving pitch must use the direct path.
            const ostf_live_point_t ramp[]={{hz/20,-300},{hz*3/5,300}};
            assert(pitch->set(p,1,0,0,hz,hz/20,hz,true,ramp,2)==OSTF_LIVE_OK);
            const auto moving=run(true,113);
            spectrum=cached;
            assert(moving==run(true,257));
            spectrum=static_cast<const ostf_live_spectrum_t*>(ext(OSTF_LIVE_SPECTRUM_V3));
            assert(spectrum);
            const auto tracked=run(true,257);
            assert(tracked==run(true,113));
            double power=0,error=0;
            for (unsigned i=0;i<moving.size();++i) {
                const double diff=tracked[i]-moving[i];
                power+=moving[i]*moving[i];
                error+=diff*diff;
            }
            std::cout<<"PASS spectral ramp "<<hz<<" relative RMS "<<std::sqrt(error/power)<<std::endl;
            assert(power>0 && error<.0001*power);
            // Rapid changes are evaluated directly, without extrapolation.
            const ostf_live_point_t steep[]={{hz/20,-1200},{hz/20+hz/100,1200}};
            assert(pitch->set(p,1,0,0,hz,hz/20,hz,true,steep,2)==OSTF_LIVE_OK);
            const auto fast=run(true,113);
            spectrum=cached;
            assert(fast==run(true,257));
            assert(pitch->set(p,1,0,0,hz,hz/20,hz,false,points,2)==OSTF_LIVE_OK);
            assert(std::equal(wet.begin(),wet.begin()+hz/20,dry.begin()));
            const auto amplitude=[&](const auto& pcm,unsigned start,double freq) {
                double x=0,y=0;
                for (unsigned i=0;i<hz/10;++i) {
                    const double angle=tau*freq*i/hz;
                    x+=pcm[start+i]*std::cos(angle);y+=pcm[start+i]*std::sin(angle);
                }
                return 20*std::hypot(x,y)/hz;
            };
            const auto start=hz/4;
            const double dominant=amplitude(wet,start,880);
            const double shifted=amplitude(wet,start,1760);
            assert(amplitude(wet,hz/10,220)>.03 && amplitude(wet,start,220)<.005);
            assert(amplitude(wet,start,440)>.03 && dominant>.1 && dominant>10*shifted);
            assert(amplitude(dry,start,1760)>2*amplitude(dry,start,880));
            const double bent=440*std::exp2(2./12);
            assert(amplitude(wet,hz/2,bent)>.03 && amplitude(wet,hz/2,2*bent)>.08);
            assert(bank->prepare(p,2,&id,&unit,&sample,1,nullptr)==OSTF_LIVE_OK);
            for (unsigned ch:{1,2}) assert(spectrum->set(p,ch,0,0,true)==OSTF_LIVE_OK);
            assert(p->activate(p,hz,1,256) && p->start_processing(p));
            float buf[256]{};
            input.events.clear();
            input.add(0,0x90,57,90);input.add(0,0x91,57,90);
            assert(process(buf,256)==CLAP_PROCESS_CONTINUE);
            input.events.clear();
            using Clock=std::chrono::steady_clock;
            std::vector<double> times(2000);
            for (unsigned i=0;i<times.size();++i) {
                input.events.clear();
                input.add(31,0xe0,0,uint8_t(64+i%48));
                input.add(127,0xe1,0,uint8_t(64-i%48));
                const auto begin=Clock::now();
                const auto status=process(buf,256);
                times[i]=std::chrono::duration<double,std::micro>(Clock::now()-begin).count();
                assert(status==CLAP_PROCESS_CONTINUE);
            }
            assert(std::any_of(buf,buf+256,[](float x){return std::abs(x)>.01f;}));
            std::sort(times.begin(),times.end());
            std::cout<<hz<<" Hz, two spectral loops and bends, 2000 x 256, us median "
                     <<times[999]<<" p99 "<<times[1979]<<" max "<<times.back()<<" over budget "
                     <<times.end()-std::upper_bound(times.begin(),times.end(),256e6/hz)<<"\n";
            p->stop_processing(p);p->deactivate(p);
            std::cout<<"PASS spectral "<<hz<<" Hz dry/wet 880 "<<amplitude(dry,start,880)
                     <<"/"<<dominant<<" 1760 "<<amplitude(dry,start,1760)<<"/"<<shifted<<"\n";
        }
        // A rising vowel makes the spectral scan speed observable separately
        // from the fundamental. Never resample the consonant prefix.
        const auto* sustain=static_cast<const ostf_live_sustain_t*>(ext(OSTF_LIVE_SUSTAIN_V1));
        assert(sustain && sustain->set(p,1,0,0,4,48000)==OSTF_LIVE_ARGUMENT);
        for (unsigned n=lead;n<frames;++n) {
            const double angle=tau*220*n/48000;
            const double gain=.35+.65*(n-lead)/(frames-lead);
            const auto word=uint16_t(std::lround(gain*(9600*std::sin(angle)+2800*std::sin(2*angle))));
            data[24+2*n]=uint8_t(word);
            data[25+2*n]=uint8_t(word>>8);
        }
        using Recall=ostf_example::LiveRecall;
        using Plan=ostf_example::LiveTimeline;
        using Map=ostf_example::LiveTempo;
        assert(!bank->prepare(p,1,&id,&unit,&sample,1,nullptr));
        assert(!match->pin(p,1,0,OSTF_VOICE_RECORDED,&id));
        Recall::Parts parts{};
        auto& row=parts[0][0];
        row.lyrics={unit};
        row.recordings={sample};
        std::vector<Map::Event> prepared;
        const std::vector<Map::Event> gates{{0,0x90,57,127},{960,0x80,57,0}};
        row.delivery={{Recall::Spectrum::sample,false,48000}};
        assert(Recall::restore(p,&config,parts,gates,prepared).issue==Recall::Issue::source);
        for (unsigned hz:{44100,48000,96000}) {
            const auto* hold=static_cast<const ostf_live_hold_t*>(ext(OSTF_LIVE_HOLD_V1));
            assert(hold && hold->set(p,1,0,0,3,479)==OSTF_LIVE_ARGUMENT);
            row.delivery={{Recall::Spectrum::tracking,false,48000,11040}};
            assert(Recall::restore(p,&config,parts,gates,prepared).issue==Recall::Issue::source);
            auto perform=[&](unsigned gate,unsigned width,Recall::Spectrum method,unsigned half=0,unsigned last=0) {
                row.delivery={{method,false,gate,half,last?9600u:0u,last}};
                const std::vector<Map::Event> down{gates.front()};
                assert(Recall::restore(p,&config,parts,half?down:gates,prepared).issue==Recall::Issue::ok);
                assert(p->activate(p,hz,1,8192) && p->start_processing(p));
                assert(sustain->set(p,1,0,0,3,0)==OSTF_LIVE_ACTIVE);
                assert(hold->set(p,1,0,0,3,11040)==OSTF_LIVE_ACTIVE);
                auto timeline=std::make_unique<Plan>(p);
                assert(timeline->prime(hz,27,{{0,0x90,57,127},{hz+hz/8,0x80,57,0}},
                                       {0,hz/20,hz/2,hz,hz+hz/8}));
                auto read=[&](unsigned pos,float* dst,unsigned n) {
                    clap_event_transport_t tr{};
                    tr.flags=CLAP_TRANSPORT_IS_PLAYING|CLAP_TRANSPORT_HAS_SECONDS_TIMELINE;
                    tr.song_pos_seconds=clap_sectime(pos)*CLAP_SECTIME_FACTOR/hz;
                    assert(timeline->render(&tr,27,dst,n,0)==Plan::Result::ok);
                };
                std::vector<float> out(hz*5/4);
                for (unsigned i=0;i<out.size();i+=width)
                    read(i,out.data()+i,std::min(width,unsigned(out.size())-i));
                for (unsigned i:{hz/20,hz/2,hz,hz+hz/8}) {
                    std::array<float,512> clip{};
                    read(i,clip.data(),clip.size());
                    assert(std::equal(clip.begin(),clip.end(),out.begin()+i));
                }
                timeline.reset();
                p->stop_processing(p);p->deactivate(p);
                return out;
            };
            const auto native=perform(0,257,Recall::Spectrum::tracking);
            assert(native==perform(9600,113,Recall::Spectrum::tracking));
            const auto slow=perform(48000,113,Recall::Spectrum::tracking);
            assert(slow==perform(48000,257,Recall::Spectrum::cached));
            assert(std::equal(native.begin(),native.begin()+hz/20,slow.begin()));
            auto band=[&](const auto& pcm,unsigned at,double hz0) {
                double x=0,y=0;
                for (unsigned i=0;i<hz/10;++i) {
                    const auto a=tau*hz0*i/hz;
                    x+=pcm[at+i]*std::cos(a); y+=pcm[at+i]*std::sin(a);
                }
                return 20*std::hypot(x,y)/hz;
            };
            const auto early=band(slow,hz*3/10,220),late=band(slow,hz*8/10,220);
            assert(early>.05 && late>early*1.25 && band(native,hz*3/10,220)>early*1.2);
            assert(band(slow,hz*3/10,110)<early*.03 && band(slow,hz*8/10,110)<late*.03);
            assert(std::all_of(slow.end()-512,slow.end(),[](float value){return value==0;}));
            std::cout<<"PASS timed sustain "<<hz<<" 220 Hz early "<<early<<" late "<<late
                     <<" native "<<band(native,hz*3/10,220)<<" four seeks"<<std::endl;
            const auto* v2=static_cast<const ostf_live_opening_v2_t*>(ext(OSTF_LIVE_OPENING_V2));
            assert(v2 && v2->set(p,1,0,0,3,9600,19200,0,9600)==OSTF_LIVE_ARGUMENT);
            assert(v2->set(p,1,0,0,3,9600,19200,0,frames)==OSTF_RECORDING_PACKET);
            const auto pinned=perform(19200,113,Recall::Spectrum::tracking,0,14400);
            assert(pinned==perform(19200,257,Recall::Spectrum::cached,0,14400));
            assert(std::equal(native.begin(),native.begin()+hz/20,pinned.begin()));
            const auto first=band(pinned,hz/2,220),lastBand=band(pinned,hz*9/10,220);
            assert(first>.05 && std::abs(first-lastBand)<.001 && band(pinned,hz/2,110)<first*.03);
            const auto beyond=perform(19200,257,Recall::Spectrum::tracking,0,frames-480);
            assert(band(beyond,hz*9/10,220)>lastBand*1.1);
            const auto keyboard=perform(0,257,Recall::Spectrum::tracking,11040,14400);
            assert(band(keyboard,hz*9/10,220)<lastBand);
            for (const auto* audio:{&pinned,&beyond,&keyboard}) {
                assert(std::all_of(audio->end()-512,audio->end(),[](float x){return x==0;}));
                const auto off=hz+hz/8;
                for (unsigned i=off;i<off+hz/50;++i)
                    assert(std::abs((*audio)[i]-(*audio)[i-1])<.1);
            }
            std::cout<<"PASS stable end "<<hz<<" 220 Hz "<<first<<" and "<<lastBand
                     <<" late marker "<<band(beyond,hz*9/10,220)<<" release"<<std::endl;
            const auto open=perform(0,113,Recall::Spectrum::tracking,11040);
            assert(open==perform(0,257,Recall::Spectrum::cached,11040));
            assert(std::equal(native.begin(),native.begin()+hz/20,open.begin()));
            const auto quicker=perform(0,257,Recall::Spectrum::tracking,5520);
            const auto middle=band(open,hz*3/10,220),finish=band(open,hz*9/10,220);
            assert(middle>.05 && finish>middle && band(quicker,hz*3/10,220)>middle);
            assert(band(open,hz*9/10,110)<finish*.03);
            assert(std::all_of(open.end()-512,open.end(),[](float v){return v==0;}));
            std::cout<<"PASS open hold "<<hz<<" 220 Hz "<<middle<<" to "<<finish<<" and release"<<std::endl;
            Map clock,flat;
            assert(clock.prepare(hz,480,{{0,120},{480,80}})==Map::Result::ok);
            assert(flat.prepare(hz,480,{{0,120}})==Map::Result::ok);
            const auto* onset=static_cast<const ostf_live_opening_t*>(ext(OSTF_LIVE_OPENING_V1));
            assert(onset && onset->set(p,1,0,0,3,9600,7200,11040)==OSTF_LIVE_ARGUMENT);
            auto compare=[&](const Map& tempo,unsigned manual,unsigned expected,unsigned stable=0,bool brief=false,unsigned last=0) {
                row.delivery={{Recall::Spectrum::tracking,false,manual,0,stable,last}};
                auto notes=gates;
                if (brief) notes[1].tick=96;
                const auto status=manual?Recall::restore(p,&config,parts,notes,prepared)
                                        :Recall::restoreTimed(p,&config,parts,notes,tempo,prepared);
                assert(status.issue==Recall::Issue::ok);
                assert(prepared[0].sustain48==(manual?0:expected));
                assert(p->activate(p,hz,1,8192) && p->start_processing(p));
                auto timeline=std::make_unique<Plan>(p);
                assert(onset->set(p,1,0,0,3,9600,7200,0)==OSTF_LIVE_ACTIVE);
                const unsigned scale=brief?10:1;
                assert(tempo.prime(*timeline,27,prepared,{0,240/scale,480/scale,800/scale,960/scale})==Map::Result::ok);
                const unsigned width=manual?113:257;
                auto read=[&](unsigned pos,float* dst,unsigned n) {
                    clap_event_transport_t tr{};
                    tr.flags=CLAP_TRANSPORT_IS_PLAYING|CLAP_TRANSPORT_HAS_SECONDS_TIMELINE;
                    tr.song_pos_seconds=clap_sectime(pos)*CLAP_SECTIME_FACTOR/hz;
                    assert(timeline->render(&tr,27,dst,n,0)==Plan::Result::ok);
                };
                std::vector<float> out(hz*3/2);
                for (unsigned i=0;i<out.size();i+=width)
                    read(i,out.data()+i,std::min(width,unsigned(out.size())-i));
                for (unsigned tick:{240/scale,480/scale,800/scale,960/scale}) {
                    int64_t at=0;
                    assert(tempo.frame(tick,at)==Map::Result::ok);
                    const unsigned i=unsigned(at);
                    std::array<float,512> clip{};
                    read(i,clip.data(),clip.size());
                    assert(std::equal(clip.begin(),clip.end(),out.begin()+i));
                }
                timeline.reset();
                p->stop_processing(p);p->deactivate(p);
                return out;
            };
            row.delivery={{Recall::Spectrum::tracking,false,0,11040}};
            assert(Recall::restoreTimed(p,&config,parts,{gates[0]},clock,prepared).issue==Recall::Issue::ok);
            assert(!prepared[0].sustain48);
            const auto quick=compare(flat,0,7200,9600,true);
            assert(quick==compare(flat,7200,0,9600,true));
            const auto original=compare(flat,0,7200,0,true);
            assert(quick!=original && std::equal(quick.begin(),quick.begin()+hz/200,original.begin()));
            assert(std::all_of(quick.end()-512,quick.end(),[](float f){return f==0;}));
            const auto amplitude=band(quick,0,220);
            assert(amplitude>band(original,0,220) && band(quick,0,110)<amplitude*.05);
            row.delivery={{Recall::Spectrum::tracking,false,0,0,9600}};
            auto invalid=gates;
            invalid[1].tick=9;
            const auto rejected=Recall::restoreTimed(p,&config,parts,invalid,flat,prepared);
            assert(rejected.issue==Recall::Issue::preparation && rejected.detail==OSTF_RECORDING_PACKET);
            assert(prepared[0].sustain48==7200);
            std::cout<<"PASS voiced opening "<<hz<<" short gate "<<amplitude<<" vs "<<band(original,0,220)
                     <<" and four seeks"<<std::endl;
            const auto endpoint=compare(clock,0,62400,9600,false,14400);
            assert(endpoint==compare(clock,62400,0,9600,false,14400));
            assert(endpoint!=compare(clock,62400,0,9600));
            {
                const auto saved=row;
                auto padded=data;
                std::fill_n(padded.begin()+24,960,0);
                row.recordings[0].packet=padded.data();
                row.delivery={{Recall::Spectrum::tracking,false,62400,0,9600,14400}};
                row.stress={{2,lead,4800,false}};
                assert(Recall::fitPickup(row,0,480,960)==Recall::Issue::timing);
                assert(row.fitted.empty() && row.recordings[0].packet==padded.data());
                auto crop=row;
                assert(Recall::fitPickup(crop,0,480,2160)==Recall::Issue::ok);
                assert(crop.fitted[0]->trimmed==240 && !crop.fitted[0]->compressed);
                auto invalidRow=row;
                invalidRow.recordings[0].overlap=1200;
                assert(Recall::fitPickup(invalidRow,0,480,960,true)==Recall::Issue::timing);
                assert(Recall::fitPickup(row,0,480,960,true)==Recall::Issue::ok);
                assert(Recall::fitPickup(row,0,0,480,true)==Recall::Issue::source);
                assert(row.fitted[0]->trimmed==480 && row.fitted[0]->compressed);
                assert(row.stress[0].begin48==960 && row.delivery[0].stable48==8160 &&
                       row.delivery[0].last48==12960 && row.delivery[0].gate48==60960);
                const auto& bytes=row.fitted[0]->packet;
                for (unsigned n=0;n<960;++n)
                    assert(unsigned(bytes[24+2*n]+256*bytes[25+2*n])==481+2*n);
                assert(std::equal(data.begin()+24+2*lead,data.end(),bytes.begin()+24+1920));
                auto owned=row;
                row=saved;
                row=owned;
                owned={};
                const auto fitted=compare(clock,0,60960,8160,false,12960);
                assert(prepared[0].advance48==960 && fitted==compare(clock,60960,0,8160,false,12960));
                row=saved;
                row.stress={{2,lead,4800,false}};
                const auto full=compare(clock,62400,0,9600,false,14400);
                // Floating phase accumulation before a fractional host frame
                // can round differently. Compare aligned, fully voiced PCM.
                double diff=0,energy=0;
                for (unsigned i=hz/50;i<hz;++i) {
                    const double delta=full[i]-fitted[i];
                    diff+=delta*delta;
                    energy+=double(full[i])*full[i];
                }
                std::cout<<"PASS pickup budget "<<hz<<" 2400 to 960 RMS "<<std::sqrt(diff/energy)<<std::endl;
                assert(energy>0 && diff<energy*.0001);
                row=saved;
            }
            const auto shortNote=compare(flat,0,50400);
            const auto manual=compare(clock,62400,0);
            const auto automatic=compare(clock,0,62400);
            assert(automatic==manual && automatic!=shortNote);
            auto edit=std::make_unique<Plan::Edit>();
            assert(flat.stage(*edit,27,28,0,prepared)==Map::Result::stale);
            assert(Recall::restoreTimed(p,&config,parts,{gates[0]},clock,prepared).issue==Recall::Issue::timing);
            assert(prepared.size()==2 && prepared.front().sustain48==62400);
            row.lyrics={unit,unit};
            row.recordings={sample,sample};
            row.delivery.resize(2,row.delivery.front());
            std::vector<Map::Event> linked{{0,0x90,57,110},{480,0x80,57,0},
                                           {480,0x90,57,110},{960,0x80,57,0}};
            linked[1].pickupChannel=1;
            linked[1].pickupKey=57;
            assert(Recall::restoreTimed(p,&config,parts,linked,clock,prepared).issue==Recall::Issue::ok);
            assert(prepared[0].sustain48==24000 && prepared[2].sustain48==38400);
            {
                Map phrase;
                assert(phrase.prepare(hz,480,{{0,120},{24,80}})==Map::Result::ok);
                std::vector<Map::Event> score{{0,0x90,57,110},{48,0x80,57,0},
                    {48,0x90,57,100},{96,0x80,57,0},{108,0x90,57,120},{192,0x80,57,0}};
                score[1].pickupChannel=1;
                score[1].pickupKey=57;
                auto originalParts=parts;
                auto& src=originalParts[0][0];
                src.lyrics.assign(3,unit);
                src.recordings.assign(3,sample);
                src.delivery.assign(3,{Recall::Spectrum::tracking,false,0,0,9600,14400});
                std::vector<Recall::PickupRule> rules{{0,2040,false},{0,1200,true},{0,1200,false}};
                const auto denial=Recall::fitPhrase(originalParts,1,score,phrase,rules);
                assert(denial.issue==Recall::Issue::timing && denial.row==2 && denial.detail==900);
                assert(src.fitted.empty() && src.recordings[1].pre==lead);
                rules[2].allowCompression=true;
                auto truncated=score;
                truncated.pop_back();
                assert(Recall::fitPhrase(originalParts,1,truncated,phrase,rules).issue==Recall::Issue::lyric);
                auto fitted=originalParts;
                assert(Recall::fitPhrase(fitted,1,score,phrase,rules).issue==Recall::Issue::ok);
                const auto& take=fitted[0][0];
                assert(take.recordings[0].pre==lead && take.recordings[1].pre==960 &&
                       take.recordings[2].pre==900 && take.delivery[2].stable48==8100);
                auto flatParts=originalParts;
                assert(Recall::fitPhrase(flatParts,1,score,flat,rules).issue==Recall::Issue::ok);
                assert(flatParts[0][0].recordings[1].pre==360 && flatParts[0][0].recordings[2].pre==600);
                auto expectedParts=originalParts;
                assert(Recall::fitPickup(expectedParts[0][0],1,0,960,true)==Recall::Issue::ok);
                assert(Recall::fitPickup(expectedParts[0][0],2,0,900,true)==Recall::Issue::ok);
                auto play=[&](const Recall::Parts& input,unsigned width,const clap_plugin_t* player,
                              const std::vector<Map::Event>& notes,const Map& clockMap) {
                    assert(Recall::restoreTimed(player,&config,input,notes,clockMap,prepared).issue==Recall::Issue::ok);
                    if (notes.size()==13) {
                        const auto pickup=input[0][1].recordings[1].pre;
                        assert(prepared[0].sustain48==5400-pickup && prepared[1].sustain48==4200);
                        assert(prepared[3].advance48==pickup && prepared[4].advance48==pickup &&
                               prepared[5].advance48==1200 && prepared[6].advance48==1200);
                    } else if (notes.size()==6) assert(prepared[0].sustain48==4440 && prepared[1].advance48==960 &&
                           prepared[2].advance48==960 && !prepared[3].advance48 && prepared[4].advance48==900);
                    assert(player->activate(player,hz,1,8192) && player->start_processing(player));
                    auto timeline=std::make_unique<Plan>(player);
                    assert(clockMap.prime(*timeline,28,prepared,{0,24,48,96,108})==Map::Result::ok);
                    auto read=[&](unsigned pos,float* dst,unsigned n) {
                        clap_event_transport_t tr{};
                        tr.flags=CLAP_TRANSPORT_IS_PLAYING|CLAP_TRANSPORT_HAS_SECONDS_TIMELINE;
                        tr.song_pos_seconds=clap_sectime(pos)*CLAP_SECTIME_FACTOR/hz;
                        assert(timeline->render(&tr,28,dst,n,0)==Plan::Result::ok);
                    };
                    std::vector<float> out(hz/2);
                    for (unsigned i=0;i<out.size();i+=width)
                        read(i,out.data()+i,std::min(width,unsigned(out.size())-i));
                    for (unsigned tick:{24,48,96,108}) {
                        int64_t at=0;
                        assert(clockMap.frame(tick,at)==Map::Result::ok);
                        std::array<float,512> clip{};
                        read(unsigned(at),clip.data(),clip.size());
                        assert(std::equal(clip.begin(),clip.end(),out.begin()+at));
                    }
                    timeline.reset();
                    player->stop_processing(player); player->deactivate(player);
                    return out;
                };
                const auto phrasePcm=play(fitted,113,p,score,phrase);
                assert(phrasePcm==play(expectedParts,257,p,score,phrase));
                assert(std::any_of(phrasePcm.begin(),phrasePcm.end(),[](float x){return x>.03f;}));
                Map together(Map::Order::perChannel);
                assert(together.prepare(hz,480,{{0,120},{24,80}})==Map::Result::ok);
                auto both=originalParts;
                both[1][0]=src;
                both[0][1]=src;
                auto otherData=data;
                for (unsigned n=lead;n<frames;++n) {
                    const auto word=unsigned(data[24+2*n])+256u*data[25+2*n];
                    const auto quieter=uint16_t((int(word)-(word>=32768?65536:0))/2);
                    otherData[24+2*n]=uint8_t(quieter);
                    otherData[25+2*n]=uint8_t(quieter>>8);
                }
                const ostf_live_identity_t otherId{"second","1","alternate","1"};
                for (auto& r:both[0][1].recordings) {
                    r.identity=otherId;
                    r.packet=otherData.data();
                }
                std::vector<Map::Event> interleaved;
                for (auto event:score) {
                    if (event.linked()) interleaved.push_back({40,0xc0,1,0});
                    interleaved.push_back(event);
                    ++event.status;
                    if (event.linked()) event.pickupChannel=2;
                    interleaved.push_back(event);
                }
                Recall::EnsembleRules settings{};
                settings[0][0]=rules;
                settings[0][0][1].allowCompression=false;
                settings[0][1]=rules;
                settings[1][0]=rules;
                settings[1][0][0].minimum48=1800;
                settings[1][0][2].allowCompression=false;
                assert(Recall::fitEnsemble(both,interleaved,phrase,settings).issue==Recall::Issue::timing);
                const auto failure=Recall::fitEnsemble(both,interleaved,together,settings);
                assert(failure.issue==Recall::Issue::timing && failure.channel==2 && failure.row==2);
                assert(both[0][1].fitted.empty() && both[1][0].fitted.empty() && interleaved[4].linked());
                settings[1][0][2].allowCompression=true;
                const auto airParts=both;
                const auto airScore=interleaved;
                auto expressive=both;
                auto automated=interleaved;
                auto manualParts=both;
                auto ordered=interleaved;
                std::swap(ordered[4],ordered[5]);
                assert(Recall::fitEnsemble(both,interleaved,together,settings).issue==Recall::Issue::ok);
                assert(both[0][0].fitted.empty() && both[0][1].recordings[1].pre==600 &&
                       both[1][0].recordings[1].pre==1200 && interleaved[5].pickupChannel==2);
                for (unsigned i:{0u,1u}) {
                    auto& part=manualParts[i][1-i];
                    assert(Recall::fitPickup(part,1,0,i?1200:600,true)==Recall::Issue::ok);
                    assert(Recall::fitPickup(part,2,0,900,true)==Recall::Issue::ok);
                }
                const auto* duo=factory->create_plugin(factory,&host,desc->id);
                assert(duo && duo->init(duo));
                const auto* alt=static_cast<const ostf_live_programs_t*>(ext(OSTF_LIVE_PROGRAMS_V1));
                assert(alt);
                for (unsigned ch:{1u,2u}) {
                    assert(!bank->prepare(duo,ch,&id,src.lyrics.data(),src.recordings.data(),3,nullptr));
                    assert(!match->pin(duo,ch,0,OSTF_VOICE_RECORDED,&id));
                }
                assert(!alt->prepare(duo,1,manualParts[0][1].lyrics.data(),3,nullptr,&otherId,
                                     manualParts[0][1].recordings.data(),nullptr));
                assert(!match->pin(duo,1,1,OSTF_VOICE_RECORDED,&otherId));
                const auto mix=play(both,113,duo,interleaved,together);
                assert(mix==play(manualParts,257,duo,ordered,together));
                assert(std::any_of(mix.begin(),mix.end(),[](float x){return x>.03f;}));
                // Only change the alternative singer's vowel. The first
                // singer must keep sounding through the program change.
                auto control=manualParts;
                auto replacement=src;
                assert(Recall::fitPickup(replacement,1,0,600,true)==Recall::Issue::ok);
                assert(Recall::fitPickup(replacement,2,0,900,true)==Recall::Issue::ok);
                for (auto& recording:replacement.recordings) recording.identity=otherId;
                control[0][1]=replacement;
                const auto fullLevel=play(control,257,duo,ordered,together);
                int64_t boundary=0;
                assert(together.frame(48,boundary)==Map::Result::ok);
                assert(std::equal(mix.begin(),mix.begin()+boundary-1,fullLevel.begin()));
                assert(!std::equal(mix.begin()+boundary+hz/100,mix.begin()+boundary+hz/20,
                                   fullLevel.begin()+boundary+hz/100));
                const Map::Event gain{36,0xb1,11,52},bend{44,0xe0,0,100},depth{52,0xb0,23,0},
                                 down{150,0xb1,64,127},up{210,0xb1,64,0};
                automated.insert(automated.begin()+2,gain);
                automated.insert(automated.begin()+4,bend);
                automated.insert(automated.begin()+9,depth);
                automated.insert(automated.end()-2,down);
                automated.push_back(up);
                auto bad=automated;
                bad[4].advance48=1;
                assert(Recall::fitEnsemble(expressive,bad,together,settings).issue==Recall::Issue::timing);
                bad[4]=bend;bad[4].b=128;
                assert(Recall::fitEnsemble(expressive,bad,together,settings).issue==Recall::Issue::midi);
                assert(expressive[0][1].fitted.empty() && bad[2].tick==36);
                assert(Recall::fitEnsemble(expressive,automated,together,settings).issue==Recall::Issue::ok);
                // At tick 32 the second channel takes its pickup before CC11.
                // At tick 40 the first channel changes program, then attacks.
                std::vector<Map::Event> scheduled{ordered[0],ordered[1],ordered[5],ordered[6],gain,
                    ordered[2],ordered[3],ordered[4],bend,depth,ordered[7],ordered[8],ordered[9],
                    ordered[10],down,ordered[11],ordered[12],up};
                assert(automated.size()==scheduled.size());
                for (size_t i=0;i<scheduled.size();++i) {
                    const auto& a=automated[i];
                    const auto& b=scheduled[i];
                    assert(a.tick==b.tick && a.status==b.status && a.a==b.a && a.b==b.b &&
                           a.pickupChannel==b.pickupChannel && a.pickupKey==b.pickupKey);
                }
                for (auto* target:{&expressive,&manualParts}) {
                    auto& line=(*target)[0][1];
                    line.expression.resize(3);
                    auto& x=line.expression[1];
                    x.rate=hz;
                    x.scaleCurve=true;
                    x.linear=true;
                    x.end=hz/12;
                    x.points={{0,70},{x.end,30}};
                }
                const auto controlled=play(expressive,113,duo,automated,together);
                assert(controlled==play(manualParts,257,duo,scheduled,together));
                for (unsigned at:{4u,8u,9u,14u}) {
                    auto fewer=scheduled;
                    fewer.erase(fewer.begin()+at);
                    const auto without=play(manualParts,257,duo,fewer,together);
                    int64_t start=0;
                    assert(together.frame(scheduled[at].tick,start)==Map::Result::ok);
                    assert(std::equal(controlled.begin(),controlled.begin()+start,without.begin()));
                    assert(controlled!=without);
                }
                std::cout<<"PASS pickup MIDI "<<hz<<" bend, expression, depth, pedal and four seeks"<<std::endl;
                // Independent calibration packet, not a voice or a listening test.
                std::vector<uint8_t> air(24+2*1920);
                std::copy_n(data.begin(),24,air.begin());
                air[12]=128; air[13]=7;
                for (unsigned n=0;n<1920;++n) {
                    const auto v=uint16_t(std::lround(2500*std::sin(tau*800*n/48000)));
                    air[24+2*n]=uint8_t(v);
                    air[25+2*n]=uint8_t(v>>8);
                }
                for (uint8_t cc:{20,21}) {
                    auto request=airScore;
                    Map::Event breath{24,0xb0,cc,102,0,44};
                    breath.finishBreath=true;
                    request.insert(request.begin()+2,breath);
                    auto candidate=airParts;
                    const auto missing=Recall::fitEnsemble(candidate,request,together,settings);
                    assert(missing.issue==Recall::Issue::breath && missing.detail==uint32_t(Map::Result::missingBreath));
                    auto& slot=candidate[0][0];
                    (cc==20?slot.inhale:slot.exhale)={air.data(),uint32_t(air.size())};
                    auto badAir=request;
                    badAir[2].packetFrames=1921;
                    assert(Recall::fitEnsemble(candidate,badAir,together,settings).detail==uint32_t(Map::Result::lengthMismatch));
                    badAir=request;
                    badAir[2].finishBreath=false;
                    assert(Recall::fitEnsemble(candidate,badAir,together,settings).detail==uint32_t(Map::Result::breathConflict));
                    badAir=request;
                    badAir[2].tick=39;
                    badAir[2].capBreathAtPickup=true;
                    assert(Recall::fitEnsemble(candidate,badAir,together,settings).detail==uint32_t(Map::Result::breathTooShort));
                    badAir=request;
                    badAir[2].tick=1;
                    assert(Recall::fitEnsemble(candidate,badAir,together,settings).detail==uint32_t(Map::Result::packetTooShort));
                    assert(candidate[0][1].fitted.empty() && candidate[1][0].fitted.empty());
                    for (bool cap:{false,true}) {
                        auto partsWithAir=candidate;
                        auto notes=request;
                        notes[2].capBreathAtPickup=cap;
                        assert(Recall::fitEnsemble(partsWithAir,notes,together,settings).issue==Recall::Issue::ok);
                        const auto pre=cap?600u:(hz==44100?299u:300u);
                        assert(partsWithAir[0][1].recordings[1].pre==pre && notes[2].breathEnd==44);
                        assert(partsWithAir[1][0].recordings[1].pre==1200);
                        const auto wet=play(partsWithAir,113,duo,notes,together);
                        auto explicitEnd=notes;
                        explicitEnd[2].capBreathAtPickup=false;
                        explicitEnd[2].breathEnd=cap?40:44;
                        assert(wet==play(partsWithAir,257,duo,explicitEnd,together));
                        const auto dry=play(partsWithAir,257,duo,ordered,together);
                        int64_t start=0,end=0;
                        assert(together.frame(24,start)==Map::Result::ok);
                        assert(together.frame(cap?40:44,end)==Map::Result::ok);
                        assert(std::equal(wet.begin(),wet.begin()+start,dry.begin()));
                        assert(!std::equal(wet.begin()+start,wet.begin()+end,dry.begin()+start));
                        assert(std::equal(wet.begin()+end,wet.end(),dry.begin()+end));
                        std::cout<<"PASS pickup air "<<hz<<" CC"<<unsigned(cc)<<" pre "<<pre
                                 <<" isolated gate and four seeks"<<std::endl;
                    }
                }
                duo->destroy(duo);
                std::cout<<"PASS ensemble pickup "<<hz<<" alternate 600, parallel 1200, rollback, four seeks"<<std::endl;
                std::cout<<"PASS pickup plan "<<hz<<" 960 linked, 900 rest, manual PCM and four seeks"<<std::endl;
            }
            row.lyrics.resize(1);
            row.recordings.resize(1);
            row.delivery={{Recall::Spectrum::tracking,false,48000}};
            assert(Recall::restoreTimed(p,&config,parts,gates,clock,prepared).issue==Recall::Issue::ok);
            assert(!prepared[0].sustain48);
            std::cout<<"PASS tempo sustain "<<hz<<" 62400 manual match, linked 24000+38400"<<std::endl;
        }
        p->destroy(p);entry->deinit();FreeLibrary(dll);
        return 0;
    }
    if (phaseInput) {
        const auto* phase=static_cast<const ostf_live_phase_t*>(ext(OSTF_LIVE_PHASE_V1));
        const auto* bank=static_cast<const ostf_live_recordings_t*>(ext(OSTF_LIVE_RECORDINGS_V1));
        const auto* articulation=static_cast<const ostf_live_articulation_t*>(ext(OSTF_LIVE_ARTICULATION_V1));
        assert(phase && bank && articulation && articulation->enable(p,1,true));
        const ostf_live_identity_t id{"test","1","phase","1"};
        constexpr unsigned frames=14400;
        std::vector<uint8_t> packets[2];
        ostf_live_recording_t samples[2]{};
        ostf_live_unit_t units[2]{};
        for (unsigned i=0;i<2;++i) {
            auto& data=packets[i];
            data.resize(24+2*frames);
            std::memcpy(data.data(),"OSTFPCM1",8);
            data[8]=128; data[9]=187;
            data[12]=frames%256; data[13]=frames/256;
            for (unsigned n=0;n<frames;++n) {
                const auto word=uint16_t(std::lround((i?-12000.:12000.)*std::sin(6.283185307179586*440*n/48000)));
                data[24+2*n]=uint8_t(word);
                data[25+2*n]=uint8_t(word>>8);
            }
            const auto* vowel=i?"i":"a";
            samples[i]={id,"ja",nullptr,vowel,69,0,frames,0,0,data.data(),uint32_t(data.size())};
            units[i]={69,"vowel",nullptr,"ja",nullptr,vowel,0,0,0};
        }
        samples[1].vowel=480;
        assert(bank->prepare(p,1,&id,units,samples,2,nullptr)==OSTF_LIVE_OK);
        assert(phase->set(p,1,0,1,true)==OSTF_LIVE_TIMING);
        samples[1].vowel=0;
        assert(bank->prepare(p,1,&id,units,samples,2,nullptr)==OSTF_LIVE_OK);
        assert(phase->set(p,0,0,0,true)==OSTF_LIVE_ARGUMENT);
        assert(phase->set(p,1,0,2,true)==OSTF_LIVE_MISSING);
        for (unsigned hz:{44100,48000,96000}) for (bool held:{false,true}) {
            const unsigned at=hz/20;
            auto run=[&](unsigned width,unsigned flags) {
                for (unsigned i=0;i<2;++i)
                    assert(phase->set(p,1,0,i,(flags&(1u<<i))!=0)==OSTF_LIVE_OK);
                assert(p->activate(p,hz,1,1024) && p->start_processing(p));
                assert(phase->set(p,1,0,1,false)==OSTF_LIVE_ACTIVE);
                std::vector<float> pcm(at+hz/50);
                for (unsigned i=0;i<pcm.size();i+=width) {
                    input.events.clear();
                    if (!i) input.add(0,0x90,69,127);
                    if (i<=at && at<i+width) {
                        if (held) input.add(at-i,0xb0,22,69);
                        else input.add(at-i,0x90,69,127);
                    }
                    assert(process(pcm.data()+i,std::min(width,unsigned(pcm.size())-i))==CLAP_PROCESS_CONTINUE);
                }
                ostf_live_progress_t status{};
                assert(lyrics->progress(p,1,&status) && status.next==2);
                p->stop_processing(p);
                p->deactivate(p);
                return pcm;
            };
            const auto* spectral=static_cast<const ostf_live_spectrum_t*>(ext(OSTF_LIVE_SPECTRUM_V2));
            assert(spectral);
            for (unsigned i=0;i<2;++i) assert(spectral->set(p,1,0,i,false)==OSTF_LIVE_OK);
            const auto dry=run(257,0),aligned=run(113,3);
            assert(dry==run(113,2) && dry==run(257,1) && aligned==run(257,3));
            assert(std::equal(dry.begin(),dry.begin()+at,aligned.begin()));
            auto rms=[&](const auto& pcm) {
                double sum=0;
                unsigned n=0;
                for (unsigned i=hz/1000;i<2*hz/1000;++i) {
                    sum+=pcm[at+i]*pcm[at+i];
                    ++n;
                }
                return std::sqrt(sum/n);
            };
            assert(rms(aligned)>.15 && rms(aligned)>2*rms(dry));
            for (unsigned i=0;i<2;++i) assert(spectral->set(p,1,0,i,true)==OSTF_LIVE_OK);
            const auto synthesized=run(113,3);
            assert(synthesized==run(257,3) && rms(synthesized)>.15);
            std::cout<<"PASS phase "<<hz<<" "<<(held?"CC22":"attack")<<" RMS "
                     <<rms(dry)<<" -> "<<rms(aligned)<<"\n";
        }
        const auto* map=static_cast<const ostf_live_key_map_t*>(ext(OSTF_LIVE_KEY_MAP_V1));
        assert(map && !map->enable(p,1,true));
        assert(!p->activate(p,48000,1,1024)); // two independent groups on key 69
        const auto* choices=static_cast<const ostf_live_key_choices_t*>(ext(OSTF_LIVE_KEY_CHOICES_V1));
        assert(choices && !choices->enable(p,1,true));
        for (unsigned hz:{44100,48000,96000}) {
            auto play=[&](unsigned mode) {
                // Compare a live change with the original sequential CC22.
                assert(!map->enable(p,1,mode!=0));
                if (mode) assert(!choices->enable(p,1,true));
                assert(!bank->prepare(p,1,&id,units,samples,2,nullptr));
                assert(p->activate(p,hz,1,1024) && p->start_processing(p));
                assert(choices->enable(p,1,false)==OSTF_LIVE_ACTIVE);
                std::array<float,1024> out{};
                input.events.clear();
                input.add(0,0x90,69,127);
                if (!mode) input.add(307,0xb0,22,69);
                else if (mode==1) input.add(307,0xb0,110,1);
                else if (mode==2) input.add(307,0xb0,102,1);
                assert(process(out.data(),1024)==CLAP_PROCESS_CONTINUE);
                input.events.clear();
                if (mode==1 || mode==2) {
                    input.add(0,0x80,69,0);
                    std::array<float,1024> tail{},saved{},again{};
                    assert(process(tail.data(),1024)==CLAP_PROCESS_CONTINUE);
                    input.events.clear();
                    for (unsigned i=0;i<16;++i) assert(process(tail.data(),1024)==CLAP_PROCESS_CONTINUE);
                    ostf_live_checkpoint_t cp{};
                    assert(seek->capture(p,0,34,18432,&cp));
                    input.add(0,0xb0,110,0); // no held note, must not replace the saved choice
                    input.add(0,0xb0,109,127);
                    input.add(0,0x90,69,127);
                    assert(process(saved.data(),1024)==CLAP_PROCESS_CONTINUE);
                    uint32_t ok,no;
                    assert(articulation->status(p,1,&ok,&no) && !ok && no==2);
                    p->reset(p);
                    assert(seek->restore(p,&cp,34,18432));
                    input.events.clear();
                    input.add(0,0x90,69,127);
                    assert(process(again.data(),1024)==CLAP_PROCESS_CONTINUE && again==saved);
                    for (unsigned i=0;i<300;++i) assert(saved[i]==-out[i]);
                }
                input.events.clear();
                p->stop_processing(p);p->deactivate(p);
                return out;
            };
            auto sequential=play(0),changed=play(1),queued=play(2),dry=play(3);
            assert(changed==sequential && queued==dry && changed!=dry);
            std::cout<<"PASS choices recorded "<<hz<<" held, queued, invalid, checkpoint"<<std::endl;
        }
        assert(!choices->enable(p,1,false));
        auto& low=packets[1];
        for (unsigned n=0;n<frames;++n) {
            const auto word=uint16_t(std::lround(12000.*std::sin(6.283185307179586*220*n/48000)));
            low[24+2*n]=uint8_t(word);
            low[25+2*n]=uint8_t(word>>8);
        }
        samples[1].key=units[1].key=57;
        for (unsigned hz:{44100,48000,96000}) {
            auto play=[&](bool indexed) {
                ostf_live_unit_t rows[]={units[1],units[0],units[1]};
                ostf_live_recording_t pcm[]={samples[1],samples[0],samples[1]};
                assert(!map->enable(p,1,indexed));
                assert(!bank->prepare(p,1,&id,indexed?units:rows,indexed?samples:pcm,indexed?2:3,nullptr));
                assert(p->activate(p,hz,1,1024) && p->start_processing(p));
                assert(map->enable(p,1,false)==OSTF_LIVE_ACTIVE);
                std::vector<float> audio;
                for (unsigned key:{57,69,57}) {
                    input.events.clear();
                    if (indexed) input.add(0,0x90,64,100);
                    input.add(0,0x90,key,108);
                    input.add(900,0x80,key,0);
                    const auto start=audio.size();
                    audio.resize(start+1024);
                    assert(process(audio.data()+start,1024)==CLAP_PROCESS_CONTINUE);
                    ostf_live_progress_t pos{};
                    assert(lyrics->progress(p,1,&pos) && pos.mismatched==unsigned(indexed));
                    assert(pos.next==(indexed?0:start/1024+1));
                    input.events.clear();
                    std::array<float,1024> tail{};
                    for (unsigned i=0;i<16;++i) assert(process(tail.data(),1024)==CLAP_PROCESS_CONTINUE);
                }
                p->stop_processing(p);p->deactivate(p);
                return audio;
            };
            auto fixed=play(false);
            assert(play(true)==fixed);
            assert(!std::equal(fixed.begin(),fixed.begin()+900,fixed.begin()+1024));
            assert(std::equal(fixed.begin(),fixed.begin()+900,fixed.begin()+2048));
            std::cout<<"PASS mapped recording "<<hz<<" 57 69 57 and unbound key"<<std::endl;
        }
        p->destroy(p);entry->deinit();FreeLibrary(dll);
        return 0;
    }
    auto checkVowelEntry=[&](unsigned hz,unsigned program,unsigned key,unsigned marker) {
        using Timeline=ostf_example::LiveTimeline;
        const auto* curve=static_cast<const ostf_live_entry_t*>(ext(OSTF_LIVE_ENTRY_V2));
        const auto* pitch=static_cast<const ostf_live_glide_t*>(ext(OSTF_LIVE_GLIDE_V1));
        assert(curve && pitch);
        const unsigned at=unsigned((uint64_t(marker)*hz+47999)/48000);
        const std::vector<Timeline::Midi> notes={{0,0xc0,uint8_t(program),0},{0,0x90,uint8_t(key),100}};
        auto play=[&](bool active,unsigned width) {
            assert(curve->set(p,1,program,0,active?-200:0,active?960:0)==OSTF_LIVE_OK);
            assert(p->activate(p,hz,1,8192) && p->start_processing(p));
            std::vector<float> pcm(at+4096);
            input.events.clear();
            for (auto e:notes) input.add(0,e.status,e.a,e.b);
            for (unsigned i=0;i<pcm.size();) {
                auto n=std::min(width,unsigned(pcm.size())-i);
                if (i<at) n=std::min(n,at-i);
                assert(process(pcm.data()+i,n)==CLAP_PROCESS_CONTINUE);
                input.events.clear();
                i+=n;
                if (active && i==at) {
                    double midi=0;
                    uint32_t left=0;
                    assert(pitch->pitch(p,1,&midi,&left) && midi==key-2. && left==hz/50);
                }
            }
            if (active && at>=2) {
                Timeline replay(p);
                assert(replay.prime(hz,1,notes,{0,at/2,at+100}));
                clap_event_transport_t clock{};
                clock.flags=CLAP_TRANSPORT_IS_PLAYING|CLAP_TRANSPORT_HAS_SECONDS_TIMELINE;
                for (auto start:{at/2,at+100}) {
                    clock.song_pos_seconds=clap_sectime(start)*CLAP_SECTIME_FACTOR/hz;
                    std::array<float,2048> tail{};
                    assert(replay.render(&clock,1,tail.data(),2048,0)==Timeline::Result::ok);
                    assert(std::equal(tail.begin(),tail.end(),pcm.begin()+start));
                }
            }
            p->stop_processing(p);p->deactivate(p);
            return pcm;
        };
        const auto dry=play(false,257);
        const auto wet=play(true,113);
        assert(std::equal(dry.begin(),dry.begin()+at,wet.begin()) && wet!=dry);
        assert(curve->set(p,1,program,0,0,0)==OSTF_LIVE_OK);
        std::cout<<"PASS vowel entry "<<hz<<" Hz program "<<program<<" prefix "<<at<<" frames\n";
    };
    ostf_live_checkpoint_t previous{};
    auto checkSeek=[&](unsigned hz,uint8_t firstKey,uint8_t secondKey,bool recorded,unsigned lead48) {
        // The host splits at frame 2048. Capture under a held pedal, bend,
        // an unfinished expression ramp and two overlapping channels.
        constexpr int64_t frame=(INT64_C(1)<<54)+2048;
        constexpr uint64_t revision=71;
        if (previous.generation) assert(!seek->restore(p,&previous,revision,frame));
        const auto start=[&](){
            p->reset(p);
            input.events.clear();
            input.add(0,0xc0,1,0);
            input.add(17,0x90,firstKey,112);
            input.add(200,0x91,57,81);
            input.add(400,0xb0,64,127);
            input.add(701,0x80,firstKey,0);
            input.add(1670,0xe0,17,76);
            input.add(2011,0xb0,11,31);
            float prefix[2048];
            assert(process(prefix,2048)==CLAP_PROCESS_CONTINUE);
        };
        const auto follow=[&](unsigned width){
            Input sequence;
            sequence.add(320,0x81,57,0);
            sequence.add(1200,0xb0,64,0);
            sequence.add(1700,0x90,secondKey,99);
            sequence.add(1970,0xb0,11,97);
            sequence.add(3043,0x80,secondKey,0);
            std::vector<float> audio(4096);
            for (unsigned i=0;i<audio.size();i+=width) {
                const auto n=std::min(width,unsigned(audio.size())-i);
                input.events.clear();
                for (auto m:sequence.events) if (m.header.time>=i && m.header.time<i+n) {
                    m.header.time-=i;
                    input.events.push_back(m);
                }
                assert(process(audio.data()+i,n)==CLAP_PROCESS_CONTINUE);
            }
            return audio;
        };
        start();
        const auto reference=follow(4096);
        assert(std::any_of(reference.begin(),reference.begin()+320,[](float x){return x!=0;}));
        start();
        ostf_live_checkpoint_t a{},b{};
        assert(seek->capture(p,0,revision,frame,&a));
        assert(seek->capture(p,7,revision,frame,&b));
        assert(!seek->capture(p,8,revision,frame,&b));
        assert(!seek->restore(p,&a,revision+1,frame));
        assert(!seek->restore(p,&a,revision,frame+1));
        auto wrong=a;
        wrong.owner=nullptr;
        assert(!seek->restore(p,&wrong,revision,frame));
        ostf_live_position_t pos{};
        pos.next[0]=1;
        pos.program[0]=1;
        pos.next[15]=1;
        assert(!seek->position(p,&pos));
        pos.next[15]=0;
        pos.program[15]=1;
        assert(!seek->position(p,&pos));
        pos.program[15]=0;
        assert(follow(113)==reference); // failed edits did not touch the held notes
        assert(seek->capture(p,0,revision,frame+4096,&previous));
        assert(!seek->restore(p,&a,revision,frame));
        for (unsigned width:{113u,257u}) {
            p->reset(p);
            assert(seek->restore(p,&b,revision,frame));
            ostf_live_progress_t info{};
            uint32_t selected=0,rejected=1;
            assert(lyrics->progress(p,1,&info) && info.next==1);
            assert(lyrics->progress(p,2,&info) && info.next==unsigned(!recorded));
            assert(programs->status(p,1,&selected,&rejected) && selected==1 && !rejected);
            assert(follow(width)==reference);
        }
        assert(seek->restore(p,&b,revision,frame));
        assert(seek->position(p,&pos));
        input.events.clear();
        float silence[257];
        assert(process(silence,257)==CLAP_PROCESS_CONTINUE);
        assert(std::all_of(silence,silence+257,[](float x){return x==0;}));
        input.add(0,0x90,secondKey,127);
        std::vector<float> cold(4096);
        assert(process(cold.data(),4096)==CLAP_PROCESS_CONTINUE);
        ostf_live_progress_t progress{};
        assert(lyrics->progress(p,1,&progress) && progress.next==2);
        assert(seek->position(p,&pos));
        input.events.clear();
        assert(process(silence,257)==CLAP_PROCESS_CONTINUE);
        assert(std::all_of(silence,silence+257,[](float x){return x==0;}));
        assert(seek->position(p,&pos));
        input.add(0,0x90,secondKey,127);
        std::vector<float> repeat(4096);
        assert(process(repeat.data(),4096)==CLAP_PROCESS_CONTINUE && repeat==cold);
        // Independent reference above used direct MIDI without transport.
        using Timeline=ostf_example::LiveTimeline;
        using R=Timeline::Result;
        Timeline timeline(p);
        const std::vector<Timeline::Midi> midi={
            {0,0xc0,1,0},{17,0x90,firstKey,112},{200,0x91,57,81},
            {400,0xb0,64,127},{701,0x80,firstKey,0},{1670,0xe0,17,76},{2011,0xb0,11,31},
            {2368,0x81,57,0},{3248,0xb0,64,0},{3748,0x90,secondKey,99},
            {4018,0xb0,11,97},{5091,0x80,secondKey,0}};
        assert(timeline.prime(hz,revision,midi,{0,2048,3748,5091}));
        const auto seconds=[&](int64_t sample) {
            return clap_sectime((sample*CLAP_SECTIME_FACTOR+(sample<0?-1:1)*int64_t(hz/2))/hz);
        };
        clap_event_transport_t clock{};
        clock.flags=CLAP_TRANSPORT_IS_PLAYING|CLAP_TRANSPORT_HAS_SECONDS_TIMELINE;
        std::vector<float> segment(1024);
        const auto silent=[&](){return std::all_of(segment.begin(),segment.end(),
                                                   [](float v){return v==0;});};
        for (int at:{3789,2048,3072,3997,3748,5091}) {
            clock.song_pos_seconds=seconds(at);
            assert(timeline.render(&clock,revision,segment.data(),1024)==R::ok);
            assert(std::equal(segment.begin(),segment.end(),reference.begin()+at-2048));
        }
        clock.flags|=CLAP_TRANSPORT_IS_LOOP_ACTIVE;
        clock.loop_start_seconds=seconds(3748);
        clock.loop_end_seconds=seconds(3861);
        clock.song_pos_seconds=seconds(3819);
        assert(timeline.render(&clock,revision,segment.data(),1024,71)==R::ok);
        for (unsigned i=0;i<segment.size();++i)
            assert(segment[i]==reference[1700+(71+i)%113]);
        for (int length:{1,7,113}) {
            clock.song_pos_seconds=seconds(3748);
            clock.loop_end_seconds=seconds(3748+length);
            assert(timeline.render(&clock,revision,segment.data(),1024,0)==R::ok);
            for (unsigned j=0;j<segment.size();++j) assert(segment[j]==reference[1700+j%length]);
            for (unsigned pos=0;pos<1024;pos+=37) {
                clock.song_pos_seconds=seconds(3748+pos%length);
                assert(timeline.render(&clock,revision,segment.data()+pos,std::min(37u,1024-pos),0)==R::ok);
            }
            for (unsigned j=0;j<segment.size();++j) assert(segment[j]==reference[1700+j%length]);
        }
        clock.song_pos_seconds=seconds(3819);
        clock.loop_start_seconds=seconds(3750);
        // A valid first segment followed by a wrap exceeding the shared budget.
        assert(timeline.render(&clock,revision,segment.data(),1024,71)==R::tooFar && silent());
        clock.loop_end_seconds=clock.loop_start_seconds;
        assert(timeline.render(&clock,revision,segment.data(),1024)==R::invalidLoop && silent());
        clock.flags=CLAP_TRANSPORT_HAS_SECONDS_TIMELINE;
        assert(timeline.render(&clock,revision,segment.data(),1024)==R::stopped && silent());
        clock.flags=CLAP_TRANSPORT_IS_PLAYING;
        assert(timeline.render(&clock,revision,segment.data(),1024)==R::noClock && silent());
        clock.flags|=CLAP_TRANSPORT_HAS_SECONDS_TIMELINE;
        assert(timeline.render(&clock,revision+1,segment.data(),1024)==R::stale && silent());
        clock.song_pos_seconds=seconds(-1);
        assert(timeline.render(&clock,revision,segment.data(),1024)==R::tooFar && silent());
        clock.song_pos_seconds=seconds(2048);
        assert(timeline.render(&clock,revision,segment.data(),1024)==R::ok);
        assert(std::equal(segment.begin(),segment.end(),reference.begin()));
        assert(seek->capture(p,2,revision,3748,&a)); // invalidate the loop token
        clock.song_pos_seconds=seconds(3748);
        assert(timeline.render(&clock,revision,segment.data(),1024)==R::stale && silent());
        using Tempo=ostf_example::LiveTempo;
        using Code=Tempo::Result;
        Tempo tempo;
        // Witnesses from Python ostf_sdk._offline_singing._clock at PPQ 960.
        assert(tempo.prepare(hz,960,{{0,120},{64,75},{128,291,2}})==Code::ok);
        const int64_t expected[][5]={{1470,3822,4106,5773,9050},
                                     {1600,4160,4469,6284,9851},
                                     {3200,8320,8939,12567,19701}};
        unsigned column=0;
        for (unsigned tick:{64,128,143,231,404}) {
            int64_t f=-1;
            assert(tempo.frame(tick,f)==Code::ok && f==expected[hz==44100?0:hz==48000?1:2][column++]);
        }
        int64_t posFrame=-1;
        assert(tempo.prepare(hz,hz,{{0,120}})==Code::ok);
        assert(tempo.frame(1,posFrame)==Code::ok && posFrame==0);
        assert(tempo.frame(3,posFrame)==Code::ok && posFrame==2);
        assert(tempo.prepare(hz,1,{{0,1}})==Code::ok);
        assert(tempo.frame(9007199254740991ULL,posFrame)==Code::overflow && posFrame==2);
        assert(tempo.prepare(hz,480,{{0,120},{0,80}})==Code::invalidMap);
        assert(tempo.prepare(hz,480,{{0,120},{240,80,0}})==Code::invalidMap);

        // Direct reference scheduling at 120 BPM for half a beat, then
        // either 120 or 80 BPM. Program and attack share the selected packet’s source-frame lead.
        const unsigned lead=unsigned(std::nearbyint(double(lead48)*hz/48000));
        assert(lead<hz/4);
        const std::vector<Tempo::Event> musical={{240,0xc0,1,0,lead48},
            {240,0x90,firstKey,112,lead48},{480,0x90,secondKey,99},{600,0x80,secondKey,0}};
        std::vector<float> pickupReference(1024),switched(hz*5/8+1024);
        for (unsigned edit:{0u,1u}) {
            const auto version=revision+1+6*edit;
            const unsigned attack=hz/4-lead;
            const unsigned at=edit?hz*5/8:hz/2;
            const unsigned end=at+1024;
            p->reset(p);
            std::vector<float> direct(end);
            for (unsigned i=0;i<end;i+=257) {
                const unsigned n=std::min(257u,end-i);
                input.events.clear();
                if (i<=attack && attack<i+n) {
                    input.add(attack-i,0xc0,1,0);
                    input.add(attack-i,0x90,firstKey,112);
                }
                if (i<=at && at<i+n) input.add(at-i,0x90,secondKey,99);
                assert(process(direct.data()+i,n)==CLAP_PROCESS_CONTINUE);
            }
            if (edit) assert(switched==direct);
            assert(tempo.prepare(hz,480,{{0,120},{240,edit?80u:120u}})==Code::ok);
            assert(tempo.prime(timeline,version,musical,{0,240,480})==Code::ok);
            assert(tempo.frame(480,posFrame)==Code::ok && posFrame==at);
            assert(tempo.prime(timeline,version,musical,{0})==Code::stale);
            auto bad=musical;
            bad[0].tick=481;
            assert(tempo.prime(timeline,version+1,bad,{0})==Code::order);
            clock.flags=CLAP_TRANSPORT_IS_PLAYING|CLAP_TRANSPORT_HAS_SECONDS_TIMELINE;
            clock.song_pos_seconds=seconds(at);
            assert(timeline.render(&clock,version-1,segment.data(),1024)==R::stale && silent());
            for (auto target:{hz/4,at}) {
                clock.song_pos_seconds=seconds(target);
                assert(timeline.render(&clock,version,segment.data(),1024,0)==R::ok);
                assert(std::equal(segment.begin(),segment.end(),direct.begin()+target));
            }
            clock.flags|=CLAP_TRANSPORT_IS_LOOP_ACTIVE;
            clock.song_pos_seconds=seconds(at+88);
            clock.loop_start_seconds=seconds(at);
            clock.loop_end_seconds=seconds(at+113);
            assert(timeline.render(&clock,version,segment.data(),1024,88)==R::ok);
            for (unsigned j=0;j<1024;++j) assert(segment[j]==direct[at+(j+88)%113]);
            if (!edit) {
                using Switch=Timeline::Switch;
                Timeline::Edit candidate,changed;
                Tempo updated;
                assert(updated.prepare(hz,480,{{0,120},{240,80}})==Code::ok);
                assert(updated.stage(candidate,version,version,240,musical)==Code::stale);
                assert(updated.stage(candidate,version,version+1,240,musical)==Code::ok);
                assert(timeline.apply(candidate)==Switch::notAligned);
                bad=musical;
                if (lead) --bad[1].b;
                else bad[0].advance48+=480;
                assert(updated.stage(changed,version,version+1,240,bad)==Code::ok);
                clock.flags=CLAP_TRANSPORT_IS_PLAYING|CLAP_TRANSPORT_HAS_SECONDS_TIMELINE;
                clock.song_pos_seconds=0;
                const unsigned split=hz/4;
                assert(timeline.render(&clock,version,switched.data(),split,0)==R::ok);
                assert(timeline.apply(changed)==Switch::changedPast);
                assert(timeline.planRevision()==version);
                using Queue=ostf_example::LiveTempoQueue;
                using Poll=Queue::Poll;
                Queue queue;
                int64_t hint=-1;
                Switch reply{};
                assert(queue.post(updated,version,version,240,musical)==Code::stale);
                assert(queue.post(updated,version,version+1,240,musical)==Code::ok);
                assert(queue.poll(timeline,split-1,hint)==Poll::future && hint==split);
                assert(queue.cancel() && queue.poll(timeline,split,hint)==Poll::none);
                assert(queue.post(updated,version,version+1,239,musical)==Code::ok);
                assert(queue.poll(timeline,split,hint)==Poll::rejected);
                assert(queue.collect(reply) && reply==Switch::notAligned);
                assert(timeline.planRevision()==version);

                // Test harness only. The host callback never waits for a worker.
                // Alternate invalid and cancelled edits, then switch exactly once.
                constexpr unsigned trials=1000;
                std::atomic<bool> done{false};
                unsigned cancelled=0;
                std::thread worker([&] {
                    for (unsigned i=0;i<=trials;++i) {
                        const auto& sequence=i==trials?musical:bad;
                        assert(queue.postFor(timeline.transportPass(),updated,version,version+1,240,sequence)==Code::ok);
                        assert(queue.post(updated,version,version+1,240,sequence)==Code::busy);
                        if (i%2 && queue.cancel()) { ++cancelled; continue; }
                        Switch ack{};
                        while (!queue.collect(ack)) std::this_thread::yield();
                        assert(ack==(i==trials?Switch::ok:Switch::changedPast));
                        assert(!queue.collect(ack));
                    }
                    done.store(true,std::memory_order_release);
                });
                unsigned rejected=0,applied=0;
                while (!done.load(std::memory_order_acquire)) {
                    const auto status=queue.poll(timeline,split,hint);
                    assert(status!=Poll::future);
                    rejected+=status==Poll::rejected;
                    applied+=status==Poll::applied;
                    if (status==Poll::none) std::this_thread::yield();
                }
                worker.join();
                assert(rejected+cancelled==trials && applied==1);
                std::cout<<"PASS queue "<<hz<<" Hz rejected "<<rejected<<" cancelled "<<cancelled<<" applied "<<applied<<"\n";
                assert(timeline.apply(candidate)==Switch::stale);
                clock.song_pos_seconds=seconds(split);
                assert(timeline.render(&clock,version+1,switched.data()+split,
                                       unsigned(switched.size()-split),0)==R::ok);
                assert(timeline.render(&clock,version,segment.data(),1024)==R::stale && silent());
                clock.song_pos_seconds=seconds(at);
                assert(timeline.render(&clock,version+1,segment.data(),1024,0)==R::tooFar && silent());
                for (unsigned start:{0u,split}) {
                    clock.song_pos_seconds=seconds(start);
                    assert(timeline.render(&clock,version+1,segment.data(),1024,0)==R::ok);
                    assert(std::equal(segment.begin(),segment.end(),switched.begin()+start));
                }
                // Actual host block loop. One post prepared before playback.
                // In the late case deliberately skip the requested split.
                for (bool late:{false,true}) {
                    const auto base=version+(late?4:2);
                    assert(tempo.prime(timeline,base,musical,{0,240,480})==Code::ok);
                    assert(queue.postFor(timeline.transportPass(),updated,base,base+1,240,musical)==Code::ok);
                    const auto& expected=late?direct:switched;
                    std::vector<float> output(expected.size());
                    unsigned changes=0;
                    for (unsigned i=0;i<output.size();i+=257) {
                        const auto stop=std::min(i+257,unsigned(output.size()));
                        for (unsigned j=i;j<stop;) {
                            int64_t boundary=0;
                            const auto action=queue.poll(timeline,j,boundary);
                            auto until=stop;
                            if (action==Poll::future && !late && boundary<stop)
                                until=unsigned(boundary);
                            if (action==Poll::applied || action==Poll::rejected) {
                                assert(late ? action==Poll::rejected : action==Poll::applied);
                                ++changes;
                            }
                            clock.song_pos_seconds=seconds(j);
                            assert(until>j && timeline.render(&clock,timeline.planRevision(),
                                   output.data()+j,until-j,0)==R::ok);
                            j=until;
                        }
                    }
                    assert(changes==1 && output==expected);
                    assert(queue.collect(reply) && reply==(late?Switch::notAligned:Switch::ok));
                }
                // Same revision and frame, different visit. The late test
                // above left the original 120 BPM performance active.
                const auto base=version+4;
                assert(timeline.planRevision()==base);
                assert(queue.postFor(0,updated,base,base+1,240,musical)==Code::stale);
                auto arm=[&](uint64_t pass) {
                    assert(queue.postFor(pass,updated,base,base+1,240,musical)==Code::ok);
                };
                auto expired=[&](int64_t first) {
                    assert(queue.poll(timeline,first,hint)==Poll::rejected);
                    assert(queue.collect(reply) && reply==Switch::transportChanged);
                    assert(timeline.planRevision()==base);
                };
                std::vector<float> head(split);
                auto rewindHead=[&] {
                    clock.flags=CLAP_TRANSPORT_IS_PLAYING|CLAP_TRANSPORT_HAS_SECONDS_TIMELINE;
                    clock.song_pos_seconds=0;
                    assert(timeline.render(&clock,base,head.data(),split,0)==R::ok);
                    assert(std::equal(head.begin(),head.end(),direct.begin()));
                };
                arm(timeline.transportPass());
                expired(0); // host announces a jump before rendering
                rewindHead();
                const auto beforeSeek=timeline.transportPass();
                arm(beforeSeek);
                rewindHead(); // jumped, but ends exactly on the requested frame
                expired(split);
                arm(beforeSeek); // worker publishes after the jump
                expired(split);
                arm(timeline.transportPass());
                timeline.discontinuity(); // explicit restart at identical position
                expired(split);
                arm(timeline.transportPass());
                clock.flags=0;
                assert(timeline.render(&clock,base,segment.data(),1024)==R::stopped && silent());
                expired(split);
                rewindHead();
                clock.flags|=CLAP_TRANSPORT_IS_LOOP_ACTIVE;
                clock.song_pos_seconds=seconds(split);
                clock.loop_start_seconds=seconds(split);
                clock.loop_end_seconds=seconds(split+113);
                for (unsigned count:{113u,339u,350u}) {
                    arm(timeline.transportPass());
                    assert(timeline.render(&clock,base,segment.data(),count,0)==R::ok);
                    for (unsigned j=0;j<count;++j) assert(segment[j]==direct[split+j%113]);
                    expired(split+count%113);
                }
                rewindHead();
                arm(timeline.transportPass());
                assert(queue.poll(timeline,split,hint)==Poll::applied);
                assert(queue.collect(reply) && reply==Switch::ok);
                clock.song_pos_seconds=seconds(split);
                assert(timeline.render(&clock,base+1,segment.data(),1024,0)==R::ok);
                assert(std::equal(segment.begin(),segment.end(),switched.begin()+split));
                std::cout<<"PASS pass-bound edits "<<hz<<" Hz "<<(recorded?"recorded":"synthetic")<<"\n";
                // Save output of the first attack for a negative-origin pickup.
                std::copy_n(direct.begin()+hz/4,1024,pickupReference.begin());
            }
        }
        std::cout<<"PASS switch "<<hz<<" Hz "<<(recorded?"recorded":"synthetic")<<" exact PCM\n";
        auto pickup=musical;
        pickup.resize(2);
        pickup[0].tick=pickup[1].tick=0;
        assert(tempo.prime(timeline,revision+8,pickup,{0})==Code::ok);
        clock.flags=CLAP_TRANSPORT_IS_PLAYING|CLAP_TRANSPORT_HAS_SECONDS_TIMELINE;
        clock.song_pos_seconds=seconds(-int64_t(lead));
        if (lead) assert(timeline.render(&clock,revision+8,segment.data(),std::min(1024u,lead),0)==R::ok);
        clock.song_pos_seconds=0;
        assert(timeline.render(&clock,revision+8,segment.data(),1024,0)==R::ok);
        assert(std::equal(segment.begin(),segment.end(),pickupReference.begin()));
        std::cout<<"PASS tempo edit "<<hz<<" Hz "<<(recorded?"recorded":"synthetic")
                 <<", PPQ, negative pickup, stale, seek and loop\n";
        assert(seek->capture(p,7,revision,frame,&previous));
        std::cout<<"PASS timeline "<<hz<<" Hz "<<(recorded?"recorded":"synthetic")
                 <<", seeks, loop, stop, stale, preroll\n";
        std::cout<<"PASS CLAP seek "<<hz<<" Hz "<<(recorded?"recorded":"synthetic")
                 <<", cold, exact 113/257 replay, stale and invalid rejection\n";
    };
    if (legacy || (argc==3 && std::string(argv[2])=="--breaths")) {
        _setmode(_fileno(stdin),_O_BINARY);
        const auto* query=static_cast<const ostf_live_breath_query_t*>(ext(OSTF_LIVE_BREATH_INFO_V1));
        ostf_live_breath_info_t info{};
        assert(legacy ? !query : (query && !query->read(p,&info)));
        const auto* air=static_cast<const ostf_live_breaths_t*>(ext(OSTF_LIVE_BREATHS_V1));
        assert(air);
        std::array<std::vector<uint8_t>,2> source;
        for (unsigned i=0;i<2;++i) {
            auto& packet=source[i];
            packet.resize(24+3840*2);
            assert(std::cin.read(reinterpret_cast<char*>(packet.data()),packet.size()));
            auto temp=packet;
            assert(air->bind(p,1,20+i,temp.data(),uint32_t(temp.size())));
            temp[16]=1;
            assert(!air->bind(p,1,20+i,temp.data(),uint32_t(temp.size())));
            assert(!air->bind(p,1,20+i,temp.data(),25));
            assert(!air->bind(p,17,20+i,nullptr,0) && !air->bind(p,1,11,nullptr,0));
            std::fill(temp.begin(),temp.end(),0);
        }
        if (legacy) {
            using Tempo=ostf_example::LiveTempo;
            assert(p->activate(p,48000,1,9216) && p->start_processing(p));
            ostf_example::LiveTimeline timeline(p);
            Tempo tempo;
            assert(tempo.prepare(48000,480,{{0,120}})==Tempo::Result::ok);
            std::vector<Tempo::Event> gate={{12,0xb0,20,127,0,60}};
            assert(tempo.prime(timeline,1,gate,{0})==Tempo::Result::noInventory);
            gate.front().packetFrames=3840;
            assert(tempo.prime(timeline,1,gate,{0})==Tempo::Result::ok);
            clap_event_transport_t clock{};
            clock.flags=CLAP_TRANSPORT_IS_PLAYING|CLAP_TRANSPORT_HAS_SECONDS_TIMELINE;
            std::vector<float> pcm(4096);
            assert(timeline.render(&clock,1,pcm.data(),4096,0)==ostf_example::LiveTimeline::Result::ok);
            assert(std::any_of(pcm.begin()+600,pcm.begin()+3000,[](float x){return x!=0;}));
            assert(std::all_of(pcm.begin()+3000,pcm.end(),[](float x){return x==0;}));
            std::cout<<"PASS legacy "<<desc->version<<" explicit length and noInventory\n";
            p->stop_processing(p); p->deactivate(p); p->destroy(p);
            entry->deinit(); FreeLibrary(dll);
            return 0;
        }
        for (unsigned hz:{44100,48000,96000}) {
            assert(p->activate(p,hz,1,9216) && p->start_processing(p));
            assert(!air->bind(p,1,20,nullptr,0));
            assert(query->read(p,&info) && info.rate==hz && !query->read(p,nullptr));
            assert(info.frames48[0][0][0]==3840 && info.frames48[0][0][1]==3840);
            assert(info.frames48[0][1][0]==UINT32_MAX && info.frames48[1][0][0]==0);
            auto play=[&](unsigned cc,unsigned level,bool stop,bool note,unsigned channel) {
                p->reset(p);
                input.events.clear();
                if (note) input.add(0,0x90,60,110);
                input.add(37,0xb0+channel,cc,level);
                if (stop) input.add(1000,0xb0+channel,cc,0);
                std::vector<float> audio(9216);
                assert(process(audio.data(),9216)==CLAP_PROCESS_CONTINUE);
                ostf_live_progress_t state{};
                assert(lyrics->progress(p,1,&state) && !state.next && !state.exhausted);
                return audio;
            };
            const std::vector<float> zero(9216);
            auto inhale=play(20,127,false,false,0);
            auto exhale=play(21,127,false,false,0);
            assert(inhale!=zero && exhale!=zero && inhale!=exhale);
            assert(play(20,0,false,false,0)==zero && play(20,127,false,false,1)==zero);
            auto quiet=play(20,63,false,false,0);
            for (size_t i=0;i<quiet.size();++i)
                assert(std::abs(quiet[i]-inhale[i]*(63.f/127))<1.e-6f);
            if (hz==48000) for (unsigned j=144;j<3840;++j) {
                for (unsigned k=0;k<2;++k) {
                    const auto& packet=source[k];
                    int n=packet[24+2*j]+256*packet[25+2*j];
                    if (n>=32768) n-=65536;
                    assert((k?exhale:inhale)[37+j]==n/32768.f);
                }
            }
            auto dry=play(20,0,false,true,0);
            auto mixed=play(20,127,true,true,0);
            assert(dry!=zero && dry!=mixed && std::equal(dry.begin()+1300,dry.end(),mixed.begin()+1300));
            using Timeline=ostf_example::LiveTimeline;
            Timeline timeline(p);
            assert(timeline.prime(hz,1,{{37,0xb0,20,127}},{0,777}));
            clap_event_transport_t clock{};
            clock.flags=CLAP_TRANSPORT_IS_PLAYING|CLAP_TRANSPORT_HAS_SECONDS_TIMELINE;
            std::vector<float> slice(2048);
            clock.song_pos_seconds=clap_sectime(777)*CLAP_SECTIME_FACTOR/hz;
            assert(timeline.render(&clock,1,slice.data(),2048,0)==Timeline::Result::ok);
            assert(std::equal(slice.begin(),slice.end(),inhale.begin()+777));
            clock.flags|=CLAP_TRANSPORT_IS_LOOP_ACTIVE;
            clock.loop_start_seconds=clock.song_pos_seconds;
            clock.loop_end_seconds=clap_sectime(890)*CLAP_SECTIME_FACTOR/hz;
            assert(timeline.render(&clock,1,slice.data(),2048,0)==Timeline::Result::ok);
            for (unsigned j=0;j<slice.size();++j) assert(slice[j]==inhale[777+j%113]);
            // 480 PPQ: 12.5 ms start, tempo step at 37.5 ms, end at
            // 75 ms instead of 62.5 ms. Independent frame-based reference.
            using Tempo=ostf_example::LiveTempo;
            using Code=Tempo::Result;
            Tempo old,updated;
            assert(old.prepare(hz,480,{{0,120}})==Code::ok);
            assert(updated.prepare(hz,480,{{0,120},{36,80}})==Code::ok);
            const auto at=[&](double seconds){return unsigned(std::nearbyint(hz*seconds));};
            const auto start=at(.0125),split=at(.0375),end=at(.075);
            const unsigned ramp=at(.003);
            uint32_t required=0;
            assert(updated.breathFrames(12,60,required)==Code::ok);
            assert(required==((end-start)*48000u+hz-1)/hz);
            for (uint8_t cc:{20,21}) {
                const uint64_t version=cc==20?2:5;
                const std::vector<Tempo::Event> score={{12,0xb0,cc,127,0,60,0},
                                                      {24,0xb1,11,85}};
                auto bad=score;
                bad[0].packetFrames=required-1;
                assert(updated.prime(timeline,version,bad,{0})==Code::packetTooShort);
                bad[0].breathEnd=13;
                assert(updated.prime(timeline,version,bad,{0})==Code::breathTooShort);
                bad[0].breathEnd=12;
                assert(updated.prime(timeline,version,bad,{0})==Code::invalidBreath);
                bad=score;
                bad[1]={24,0xb0,21,100};
                assert(updated.prime(timeline,version,bad,{0})==Code::breathConflict);
                bad[1]={24,0xc0,1,0};
                assert(updated.prime(timeline,version,bad,{0})==Code::breathConflict);
                assert(timeline.planRevision()==version-1);
                p->reset(p);
                input.events.clear();
                input.add(start,0xb0,cc,127);
                input.add(end-ramp,0xb0,cc,0);
                std::vector<float> reference(end+512),actual(end+512);
                assert(process(reference.data(),unsigned(reference.size()))==CLAP_PROCESS_CONTINUE);
                assert(std::all_of(reference.begin(),reference.begin()+start,[](float x){return x==0;}));
                assert(std::any_of(reference.begin()+at(.0625),reference.begin()+end,[](float x){return x!=0;}));
                assert(std::all_of(reference.begin()+end,reference.end(),[](float x){return x==0;}));
                assert(old.prime(timeline,version,score,{0,36})==Code::ok);
                Timeline::Edit change;
                assert(updated.stage(change,version,version+1,36,score)==Code::ok);
                clock.flags=CLAP_TRANSPORT_IS_PLAYING|CLAP_TRANSPORT_HAS_SECONDS_TIMELINE;
                clock.song_pos_seconds=0;
                assert(timeline.render(&clock,version,actual.data(),split,0)==Timeline::Result::ok);
                assert(timeline.apply(change)==Timeline::Switch::ok);
                clock.song_pos_seconds=clap_sectime(split)*CLAP_SECTIME_FACTOR/hz;
                assert(timeline.render(&clock,version+1,actual.data()+split,
                                       unsigned(actual.size()-split),0)==Timeline::Result::ok);
                assert(actual==reference);
                assert(updated.prime(timeline,version+2,score,{0,36})==Code::ok);
                assert(timeline.render(&clock,version+2,actual.data()+split,
                                       unsigned(actual.size()-split),0)==Timeline::Result::ok);
                assert(actual==reference);
                clock.flags|=CLAP_TRANSPORT_IS_LOOP_ACTIVE;
                clock.loop_start_seconds=clock.song_pos_seconds;
                clock.loop_end_seconds=clap_sectime(end+19)*CLAP_SECTIME_FACTOR/hz;
                assert(timeline.render(&clock,version+2,actual.data(),unsigned(actual.size()),0)==Timeline::Result::ok);
                for (unsigned j=0;j<actual.size();++j) assert(actual[j]==reference[split+j%(end+19-split)]);
            }
            // Once the old release was dispatched, extending it would
            // require undoing real audio. The original plan must keep playing.
            const std::vector<Tempo::Event> gate={{12,0xb0,20,127,0,60,3840}};
            assert(old.prime(timeline,8,gate,{0})==Code::ok);
            Timeline::Edit late;
            assert(updated.stage(late,8,9,52,gate)==Code::ok);
            const auto afterRelease=at(.0625);
            std::vector<float> tail(afterRelease+512);
            clock.flags=CLAP_TRANSPORT_IS_PLAYING|CLAP_TRANSPORT_HAS_SECONDS_TIMELINE;
            clock.song_pos_seconds=0;
            assert(timeline.render(&clock,8,tail.data(),afterRelease,0)==Timeline::Result::ok);
            assert(timeline.apply(late)==Timeline::Switch::changedPast && timeline.planRevision()==8);
            clock.song_pos_seconds=clap_sectime(afterRelease)*CLAP_SECTIME_FACTOR/hz;
            assert(timeline.render(&clock,8,tail.data()+afterRelease,512,0)==Timeline::Result::ok);
            assert(std::all_of(tail.begin()+afterRelease,tail.end(),[](float x){return x==0;}));
            auto adjacent=gate;
            adjacent.push_back({60,0xb0,21,90,0,84,3840});
            assert(updated.prime(timeline,9,adjacent,{0})==Code::ok);
            auto tooMany=std::vector<Tempo::Event>(4096,{0,0xb1,11,100});
            tooMany.back()=gate.front();
            assert(updated.prime(timeline,10,tooMany,{0})==Code::limit && timeline.planRevision()==9);
            std::cout<<"PASS gated breath "<<hz<<" Hz ["<<start<<","<<end<<") edit, seek and loop\n";
            p->stop_processing(p); p->deactivate(p);
            std::cout<<"PASS breath "<<hz<<" Hz inhale/exhale, level, voice, seek and loop\n";
        }
        const auto* scoped=static_cast<const ostf_live_program_breaths_t*>(ext(OSTF_LIVE_PROGRAM_BREATHS_V1));
        assert(scoped && programs && lyrics);
        std::vector<uint8_t> other(source[0].size());
        assert(std::cin.read(reinterpret_cast<char*>(other.data()),other.size()));
        const auto bytes=uint32_t(other.size());
        auto primary=[&] {
            return scoped->bind(p,1,0,source[0].data(),bytes,source[1].data(),bytes);
        };
        auto alternate=[&] {
            return scoped->bind(p,1,1,other.data(),bytes,nullptr,0);
        };
        assert(!alternate() && !scoped->clear(p,17));
        ostf_live_unit_t unit{60,"text",nullptr,"ja",nullptr,"a",0,0,0};
        uint32_t failed=0;
        auto prepareAlt=[&] {return programs->prepare(p,1,&unit,1,&config,nullptr,nullptr,&failed);};
        for (unsigned hz:{44100,48000,96000}) {
            assert(lyrics->prepare(p,1,&unit,1,&failed)==OSTF_LIVE_OK);
            assert(prepareAlt()==OSTF_LIVE_OK);
            assert(!match->pin(p,1,1,OSTF_VOICE_SYNTH,&lead));
            assert(primary() && alternate());
            assert(!air->bind(p,1,20,nullptr,0));
            assert(!query->read(p,&info)); // still deactivated
            // A bad second packet must not replace even the valid first packet.
            assert(!scoped->bind(p,1,0,other.data(),bytes,source[1].data(),bytes-1));
            unit.key=61;
            assert(prepareAlt()==OSTF_LIVE_KEY);
            unit.key=60;
            assert(p->activate(p,hz,1,9216) && p->start_processing(p));
            assert(!alternate() && !scoped->clear(p,1));
            assert(query->read(p,&info) && info.frames48[0][1][0]==3840 && !info.frames48[0][1][1]);
            using Midi=ostf_example::LiveTimeline::Midi;
            auto play=[&](std::initializer_list<Midi> events,uint32_t mask=0) {
                p->reset(p);
                input.events.clear();
                for (const auto& m:events) input.add(unsigned(m.frame),m.status,m.a,m.b);
                std::vector<float> audio(4096);
                assert(process(audio.data(),4096)==CLAP_PROCESS_CONTINUE);
                assert(scoped->missing(p,1)==mask && scoped->missing(p,2)==0);
                return audio;
            };
            const Midi a{37,0xb0,20,127},b{37,0xb0,21,127},one{37,0xc0,1,0};
            const auto silent=std::vector<float>(4096);
            const auto first=play({a}),second=play({one,a});
            assert(first!=silent && second!=silent && first!=second && play({b})!=silent);
            assert(play({one,b},8)==silent);
            assert(play({one,{37,0xc0,0,0},a})==first);
            assert(play({a,one})==silent);
            assert(play({a,{900,0xc0,0,0}})==first);
            assert(play({a,{900,0xc0,2,0}})==first);
            assert(play({a,{900,0xc0,1,0}})==play({a,{900,0xb0,20,0}}));
            const Midi note{0,0x90,60,110};
            const auto dry=play({note}),mixed=play({note,a,{900,0xc0,1,0}});
            assert(dry!=silent && mixed!=dry && std::equal(mixed.begin()+1200,mixed.end(),dry.begin()+1200));
            // Restore the alternate selection as well as its sounding breath.
            const auto ref=play({one,a,{1000,0xb0,20,127}});
            ostf_example::LiveTimeline timeline(p);
            assert(timeline.prime(hz,1,{one,a,{1000,0xb0,20,127}},{0,600}));
            clap_event_transport_t clock{};
            clock.flags=CLAP_TRANSPORT_IS_PLAYING|CLAP_TRANSPORT_HAS_SECONDS_TIMELINE;
            clock.song_pos_seconds=clap_sectime(600)*CLAP_SECTIME_FACTOR/hz;
            std::vector<float> slice(2048);
            assert(timeline.render(&clock,1,slice.data(),2048,0)==ostf_example::LiveTimeline::Result::ok);
            assert(std::equal(slice.begin(),slice.end(),ref.begin()+600));
            using Tempo=ostf_example::LiveTempo;
            using Code=Tempo::Result;
            using Switch=ostf_example::LiveTimeline::Switch;
            Tempo tempo,slow;
            assert(tempo.prepare(hz,480,{{0,120}})==Code::ok);
            assert(slow.prepare(hz,480,{{0,120},{24,40}})==Code::ok);
            const std::vector<Tempo::Event> schedule={{12,0xc0,1,0},{12,0xb0,20,127,0,60}};
            auto bad=schedule;
            bad[1].a=21;
            assert(tempo.prime(timeline,2,bad,{0})==Code::missingBreath);
            bad[0].a=2;
            assert(tempo.prime(timeline,2,bad,{0})==Code::missingProgram);
            bad=schedule;
            bad[0].status=0xc1;
            bad[1].status=0xb1;
            assert(tempo.prime(timeline,2,bad,{0})==Code::missingProgram);
            bad=schedule;
            bad[1].packetFrames=4000;
            assert(tempo.prime(timeline,2,bad,{0})==Code::lengthMismatch);
            assert(slow.prime(timeline,2,schedule,{0})==Code::packetTooShort);
            bad=schedule;
            bad[1].finishBreath=true;
            assert(tempo.prime(timeline,2,bad,{0})==Code::noInventory);
            assert(timeline.planRevision()==1);
            assert(tempo.prime(timeline,2,schedule,{0})==Code::ok);
            const unsigned split=unsigned(std::nearbyint(hz*.025));
            clock.song_pos_seconds=0;
            std::vector<float> playback(8192);
            assert(timeline.render(&clock,2,playback.data(),split,0)==ostf_example::LiveTimeline::Result::ok);
            ostf_example::LiveTempoQueue queue;
            using Poll=ostf_example::LiveTempoQueue::Poll;
            int64_t hint=0;
            Switch reply{};
            assert(queue.postFor(timeline.transportPass(),slow,2,3,24,schedule)==Code::ok);
            assert(queue.poll(timeline,split,hint)==Poll::rejected);
            assert(queue.collect(reply) && reply==Switch::packetTooShort && timeline.planRevision()==2);
            clock.song_pos_seconds=clap_sectime(split)*CLAP_SECTIME_FACTOR/hz;
            assert(timeline.render(&clock,2,playback.data()+split,unsigned(playback.size()-split),0)
                   ==ostf_example::LiveTimeline::Result::ok);
            clock.song_pos_seconds=0;
            std::vector<float> replay(8192);
            assert(timeline.render(&clock,2,replay.data(),8192,0)==ostf_example::LiveTimeline::Result::ok);
            assert(replay==playback && std::any_of(replay.begin(),replay.end(),[](float x){return x!=0;}));
            std::cout<<"PASS inventory "<<hz<<" Hz program, missing, mismatch, slow edit preserved PCM\n";
            p->stop_processing(p); p->deactivate(p);
            {
                using Recall=ostf_example::LiveRecall;
                using Timeline=ostf_example::LiveTimeline;
                using Resources=ostf_example::LiveResources;
                auto* item=factory->create_plugin(factory,&host,desc->id);
                assert(item && item->init(item) && api->select(item,&config));
                const auto* carry=static_cast<const ostf_live_breath_carry_t*>(
                    item->get_extension(item,OSTF_LIVE_BREATH_CARRY_V1));
                assert(carry && !carry->read(item));
                auto guest=config;
                guest.singer="breath-test";
                guest.scale=1.15;
                const ostf_live_identity_t who{guest.singer,guest.singer_version,guest.bank,guest.bank_version};
                Recall::Parts parts{};
                for (unsigned ch:{1,2}) {
                    assert(!match->pin(item,ch,0,OSTF_VOICE_SYNTH,&lead));
                    assert(!lyrics->prepare(item,ch,&unit,1,nullptr));
                    auto& slot=parts[ch-1][0];
                    slot.lyrics={unit};
                    slot.inhale={source[0].data(),bytes};
                    slot.exhale={source[1].data(),bytes};
                }
                assert(!programs->prepare(item,1,&unit,1,&guest,nullptr,nullptr,nullptr));
                assert(!match->pin(item,1,1,OSTF_VOICE_SYNTH,&who));
                auto& alt=parts[0][1];
                alt.lyrics={unit};
                alt.alternateSynth=&guest;
                alt.inhale={other.data(),bytes};
                Tempo stepped;
                assert(stepped.prepare(hz,480,{{0,120},{36,80}})==Code::ok);
                auto frame=[&](unsigned tick) {
                    return unsigned(std::nearbyint(double(tick<=36?tick*50:1800+(tick-36)*75)*hz/48000));
                };
                for (uint8_t cc:{20,21}) {
                    std::vector<Tempo::Event> change={{12,0xb0,cc,120,0,60},{15,0xb1,21,81,0,54},
                        {24,0xc0,1,0},{66,0xb0,20,115,0,100},{112,0x90,60,95},{118,0x91,60,65},
                        {175,0x80,60,0},{192,0x81,60,0}};
                    change.front().finishBreath=true;
                    auto later=change;
                    later[2].tick=60;
                    std::vector<Tempo::Event> saved,delayed;
                    assert(Recall::restore(item,&config,parts,later,delayed).issue==Recall::Issue::ok);
                    assert(Recall::restore(item,&config,parts,change,saved).issue==Recall::Issue::ok);
                    assert(carry->read(item)==1 && item->activate(item,hz,1,8192) && item->start_processing(item));
                    assert(!carry->set(item,0));
                    Resources::Reference pinned;
                    assert(Resources::capture(pinned,item,1u<<20).issue==Resources::Issue::ok);
                    auto plan=std::make_unique<Timeline>(item,pinned);
                    auto read=[&](unsigned first,float* dst,unsigned n) {
                        clap_event_transport_t t{};
                        t.flags=CLAP_TRANSPORT_IS_PLAYING|CLAP_TRANSPORT_HAS_SECONDS_TIMELINE;
                        t.song_pos_seconds=clap_sectime(first)*CLAP_SECTIME_FACTOR/hz;
                        assert(plan->render(&t,plan->planRevision(),dst,n,0)==Timeline::Result::ok);
                    };
                    std::vector<float> ref(frame(210)),actual(ref.size());
                    assert(stepped.prime(*plan,1,delayed,{0})==Code::ok);
                    read(0,ref.data(),unsigned(ref.size()));
                    assert(stepped.prime(*plan,2,delayed,{0})==Code::ok);
                    Timeline::Edit edit;
                    auto select=[&](const auto& rows) {
                        return stepped.stageSelection(edit,2,3,24,rows,plan->routing(),1,1,OSTF_VOICE_SYNTH,who);
                    };
                    auto bad=change;
                    bad.front().finishBreath=false;
                    assert(select(bad)==Code::breathConflict);
                    bad=change;
                    bad[1].finishBreath=true;
                    assert(select(bad)==Code::noInventory);
                    bad=change;
                    bad[3].tick=48;
                    assert(select(bad)==Code::breathConflict);
                    bad=change;
                    bad[3].a=21;
                    assert(select(bad)==Code::missingBreath);
                    assert(select(change)==Code::ok);
                    const auto cut=frame(24);
                    read(0,actual.data(),cut);
                    assert(plan->apply(edit)==Timeline::Switch::ok);
                    read(cut,actual.data()+cut,unsigned(actual.size())-cut);
                    assert(actual==ref);
                    assert(stepped.prime(*plan,4,saved,{0,42,72})==Code::ok);
                    read(0,actual.data(),unsigned(actual.size()));
                    assert(actual==ref);
                    for (auto tick:{42,72}) {
                        std::array<float,256> clip{};
                        read(frame(tick),clip.data(),clip.size());
                        assert(std::equal(clip.begin(),clip.end(),ref.begin()+frame(tick)));
                    }
                    assert(std::any_of(ref.begin()+frame(54),ref.begin()+frame(58),[](float x){return x!=0;}));
                    assert(std::all_of(ref.begin()+frame(60),ref.begin()+frame(66),[](float x){return x==0;}));
                    assert(std::any_of(ref.begin()+frame(69),ref.begin()+frame(90),[](float x){return x!=0;}));
                    assert(std::any_of(ref.begin()+frame(120),ref.begin()+frame(150),[](float x){return x!=0;}));
                    plan.reset();
                    item->stop_processing(item);item->deactivate(item);
                    std::cout<<"PASS carry "<<hz<<" CC"<<unsigned(cc)<<" concurrent, switch, restore and seek"<<std::endl;
                }
                // A held key keeps its singer across the program change.
                // Compare the edited stream to a new score with exact ticks.
                for (auto program:{0,1})
                    parts[0][program].lyrics.push_back({60,"next",nullptr,"ja","s","i",600,23,0});
                for (uint8_t cc:{20,21}) {
                    std::vector<Tempo::Event> score={{40,0x90,60,95},{44,0x91,60,75},
                        {60,0xb0,cc,110,0,120},{68,0xc0,1,0},{92,0xb0,22,60},
                        {148,0x80,60,0},{220,0x81,60,0}},ready;
                    score[2].finishBreath=score[2].capBreathAtPickup=true;
                    assert(Recall::restore(item,&config,parts,score,ready).issue==Recall::Issue::ok);
                    assert(ready[4].advance48==600);
                    assert(item->activate(item,hz,1,8192) && item->start_processing(item));
                    Resources::Reference pinned;
                    assert(Resources::capture(pinned,item,1u<<20).issue==Resources::Issue::ok);
                    auto plan=std::make_unique<Timeline>(item,pinned);
                    auto read=[&](unsigned first,float* dst,unsigned n) {
                        clap_event_transport_t t{};
                        t.flags=CLAP_TRANSPORT_IS_PLAYING|CLAP_TRANSPORT_HAS_SECONDS_TIMELINE;
                        t.song_pos_seconds=clap_sectime(first)*CLAP_SECTIME_FACTOR/hz;
                        assert(plan->render(&t,plan->planRevision(),dst,n,0)==Timeline::Result::ok);
                    };
                    uint64_t rev=0;
                    for (unsigned end:{106,148,190,213}) {
                        const bool late=end==213;
                        const unsigned tick=late?83:64,cut=frame(tick);
                        auto fresh=ready;
                        if (!late) {
                            fresh[4].tick=end==106?78:end==190?106:92;
                            fresh[5].tick=end;
                        }
                        std::vector<float> ref(frame(230)),actual(ref.size());
                        assert(stepped.prime(*plan,++rev,fresh,{0})==Code::ok);
                        read(0,ref.data(),unsigned(ref.size()));
                        assert(stepped.prime(*plan,++rev,ready,{0})==Code::ok);
                        read(0,actual.data(),cut);
                        Timeline::Edit edit;
                        if (!late) {
                            assert(stepped.stageHeld(edit,rev,rev+1,tick,ready,0,5,232)==Code::ok);
                            assert(plan->apply(edit)==Timeline::Switch::packetTooShort);
                        }
                        assert(stepped.stageHeld(edit,rev,rev+1,tick,ready,0,5,end)==Code::ok);
                        assert(plan->apply(edit)==(late?Timeline::Switch::changedPast:Timeline::Switch::ok));
                        if (!late) ++rev;
                        assert(plan->planRevision()==rev);
                        read(cut,actual.data()+cut,unsigned(actual.size())-cut);
                        assert(actual==ref);
                        if (!late) {
                            std::array<float,256> clip{};
                            read(cut,clip.data(),clip.size());
                            assert(std::equal(clip.begin(),clip.end(),ref.begin()+cut));
                        }
                    }
                    plan.reset();
                    item->stop_processing(item);item->deactivate(item);
                    std::cout<<"PASS held breath "<<hz<<" CC"<<unsigned(cc)<<" edits, rejection and seek"<<std::endl;
                }
                item->destroy(item);
            }
            // Successful re-preparation invalidates only the changed program.
            assert(prepareAlt()==OSTF_LIVE_OK);
            assert(p->activate(p,hz,1,9216) && p->start_processing(p));
            assert(query->read(p,&info) && !info.frames48[0][1][0] && info.frames48[0][0][0]==3840);
            assert(play({one,a},4)==silent && play({a})==first);
            p->stop_processing(p); p->deactivate(p);
            assert(alternate() && api->select(p,&config));
            assert(p->activate(p,hz,1,9216) && p->start_processing(p));
            assert(play({a,b},3)==silent && play({one,a})==second);
            p->stop_processing(p); p->deactivate(p);
            assert(match->unpin(p,1,1));
            assert(scoped->clear(p,1));
            assert(air->bind(p,1,20,source[0].data(),bytes));
            assert(p->activate(p,hz,1,9216) && p->start_processing(p));
            assert(query->read(p,&info) && info.frames48[0][1][0]==3840 && !info.frames48[0][1][1]);
            assert(play({one,a})==first);
            p->stop_processing(p); p->deactivate(p);
            std::cout<<"PASS program breaths "<<hz<<" Hz, swap, missing, restore and shared mode\n";
        }
        assert(air->bind(p,1,20,nullptr,0) && air->bind(p,1,21,nullptr,0));
        p->destroy(p); entry->deinit(); FreeLibrary(dll);
        return 0;
    }
    if (argc==3) {
        _setmode(_fileno(stdin),_O_BINARY);
        const auto* bank=static_cast<const ostf_live_recordings_t*>(ext(OSTF_LIVE_RECORDINGS_V1));
        assert(bank);
        char local[]="local-歌手";
        const ostf_live_identity_t id{local,"1","cv","1"};
        const ostf_live_identity_t saved{"local-歌手","1","cv","1"};
        unsigned count;
        std::string line;
        assert(std::cin>>count && count && count<=128);
        std::getline(std::cin,line);
        std::vector<ostf_live_recording_t> samples(count);
        std::vector<ostf_live_unit_t> units(count);
        std::vector<std::vector<uint8_t>> packets(count);
        std::vector<std::string> kana(count),onset(count),nucleus(count);
        std::vector<std::vector<float>> expected(count);
        for (unsigned i=0;i<count;++i) {
            std::getline(std::cin,line);
            std::istringstream parser(line);
            auto& s=samples[i];
            assert(parser>>s.key>>s.vowel>>s.end>>s.pre>>s.overlap>>kana[i]>>nucleus[i]);
            if (parser>>onset[i]) std::swap(onset[i],nucleus[i]);
            assert(s.end<=192000);
            packets[i].resize(24+2*s.end);
            assert(std::cin.read(reinterpret_cast<char*>(packets[i].data()),packets[i].size()));
            s.identity=id;
            s.language="ja";
            s.onset=onset[i].empty()?nullptr:onset[i].c_str();
            s.nucleus=nucleus[i].c_str();
            s.packet=packets[i].data();
            s.bytes=uint32_t(packets[i].size());
            units[i]={s.key,"display",kana[i].c_str(),"ja",nullptr,nullptr,-1,0,0};
            for (unsigned k=0;k<std::min(11000u,s.end);++k) {
                const int word=s.packet[24+2*k]+256*s.packet[25+2*k];
                expected[i].push_back((word>=32768?word-65536:word)/32768.f);
            }
        }
        uint32_t failed=0;
        const auto prepare=[&](){return bank->prepare(p,1,&id,units.data(),samples.data(),count,&failed);};
        assert(prepare()==OSTF_LIVE_OK && failed==UINT32_MAX);
        if (count>=3 && kana[0]=="さ" && std::find(kana.begin(),kana.end(),"い")!=kana.end()) {
            using Route=ostf_example::RecordedGlide;
            using Issue=Route::Issue;
            using ClockMap=ostf_example::LiveTempo;
            using Timeline=ostf_example::LiveTimeline;
            using Recall=ostf_example::LiveRecall;
            const auto second=std::find(kana.begin(),kana.end(),"い")-kana.begin();
            const auto key=samples[0].key;
            using PitchBank=ostf_example::RecordedPitchBank;
            using Failure=PitchBank::Issue;
            PitchBank pitched;
            const auto srcKa=std::find(kana.begin(),kana.end(),"か");
            if (srcKa!=kana.end() && key>=48 && key<=80 && samples[srcKa-kana.begin()].key==key &&
                samples[second].key==key) {
                const unsigned a=unsigned(srcKa-kana.begin()),b=unsigned(second);
                constexpr size_t budget=8u<<20;
                const std::vector<PitchBank::Request> request={{a,key-2},{0,key+2},{b,key+2},{b,key-1}};
                assert(pitched.prepare(samples,request,budget).issue==Failure::ok);
                for (unsigned i=0;i<request.size();++i) {
                    const auto& src=samples[request[i].source];
                    const auto& dst=pitched.samples()[i];
                    assert(dst.key==request[i].key && dst.pre==src.pre && dst.vowel==src.vowel);
                    assert(!std::memcmp(dst.packet,src.packet,24+2*src.vowel));
                    assert(std::memcmp(dst.packet,src.packet,src.bytes));
                    // Check the rendered vowel's local period against the target,
                    // independently of its MIDI tag, away from the dry transition.
                    auto pcm=[&](unsigned frame) {
                        auto ptr=dst.packet+24+frame*2;
                        const int word=ptr[0]+256*ptr[1];
                        return double(word>=32768?word-65536:word);
                    };
                    const double expectedPeriod=48000/(440*std::exp2((int(dst.key)-69)/12.));
                    double best=-1;
                    unsigned period=0;
                    for (unsigned lag=unsigned(expectedPeriod*.84);lag<=expectedPeriod*1.19;++lag) {
                        double xx=0,xy=0,yy=0;
                        for (unsigned n=dst.vowel+960;n<dst.vowel+3840;++n) {
                            const double x=pcm(n),y=pcm(n+lag);
                            xx+=x*x; xy+=x*y; yy+=y*y;
                        }
                        const auto corr=xy/std::sqrt(xx*yy);
                        if (corr>best) { best=corr; period=lag; }
                    }
                    const double error=1200*std::log2(expectedPeriod/period);
                    std::cout<<"Measured period estimate key "<<dst.key<<" cents "<<error<<" correlation "<<best<<std::endl;
                    assert(best>.85 && std::abs(error)<15);

                }
                const auto* savedPacket=pitched.samples().front().packet;
                auto bad=samples;
                bad[b].identity.singer="another";
                assert(pitched.prepare(bad,request,budget).issue==Failure::identity);
                bad[b]=samples[b];bad[b].packet=nullptr;
                assert(pitched.prepare(bad,request,budget).issue==Failure::packet);
                assert(pitched.prepare(samples,{{a,key+13}},budget).issue==Failure::interval);
                assert(pitched.prepare(samples,{{a,key},{a,key}},budget).issue==Failure::duplicate);
                assert(pitched.prepare(samples,request,1).issue==Failure::limit);
                assert(pitched.samples().front().packet==savedPacket);
            }
            for (unsigned hz:{44100,48000,96000}) {
                ClockMap clock;
                assert(clock.prepare(hz,480,{{0,120},{840,80}})==ClockMap::Result::ok);
                Route route;
                ostf::singing::FormantLyric word{"sigh","reading","en-US","arpabet",{"S","AY"}};
                auto bindWord=[&](bool allow){
                    return route.prepare(clock,1,key,105,480,1200,word,id,samples,allow);
                };
                assert(bindWord(false).issue==Issue::proposed && route.score.empty());
                assert(bindWord(true).issue==Issue::applied);
                assert(route.score.size()==3 && route.score[1].tick==1000);
                assert(route.slot.recordings[0].packet==samples[0].packet &&
                       route.slot.recordings[1].packet==samples[second].packet);
                assert(!std::strcmp(route.slot.lyrics[0].text,"sigh") &&
                       !std::strcmp(route.slot.lyrics[1].reading,"reading") &&
                       word.language=="en-US" && word.symbols[1]=="AY");
                auto other=word;
                other.alphabet="ipa";
                other.symbols={"s","a\xc9\xaa"};
                auto retry=[&](const auto& list){
                    return route.prepare(clock,1,key,105,480,1200,other,id,list,true);
                };
                auto copy=samples;
                copy[second].identity.bank_version="different";
                auto error=retry(copy);
                assert(error.issue==Issue::missing && error.unit==1);
                copy=samples;
                copy.push_back(samples[0]);
                assert(retry(copy).issue==Issue::ambiguous);
                copy=samples;
                copy[0].packet=nullptr;
                assert(retry(copy).issue==Issue::packet);
                other.symbols[0]="?";
                assert(retry(samples).issue==Issue::onset);
                assert(route.slot.recordings[0].packet==samples[0].packet);
                other.symbols[0]="s";
                assert(retry(samples).issue==Issue::applied);
                const auto* instance=factory->create_plugin(factory,&host,desc->id);
                assert(instance && instance->init(instance));
                assert(bank->prepare(instance,1,&id,route.slot.lyrics.data(),route.slot.recordings.data(),
                                     2,&failed)==OSTF_LIVE_OK);
                assert(!match->pin(instance,1,0,OSTF_VOICE_RECORDED,&id));
                Recall::Parts parts{};
                parts[0][0]=route.slot;
                std::vector<ClockMap::Event> prepared;
                assert(Recall::restore(instance,&config,parts,route.score,prepared).issue==Recall::Issue::ok);
                assert(instance->activate(instance,hz,1,8192) && instance->start_processing(instance));
                auto plan=std::make_unique<Timeline>(instance);
                auto frame=[&](unsigned ticks) {
                    const auto source=ticks<=840?ticks*50:42000+(ticks-840)*75;
                    return unsigned(std::nearbyint(double(source)*hz/48000));
                };
                const auto attack=frame(480)-unsigned(std::nearbyint(double(samples[0].pre)*hz/48000));
                const auto change=frame(1000)-unsigned(std::nearbyint(double(samples[second].pre)*hz/48000));
                assert(attack<frame(480) && change>frame(480));
                const auto k=uint8_t(key);
                assert(plan->prime(hz,1,{{attack,0x90,k,105},{change,0xb0,22,k},{frame(1200),0x80,k,0}},{0}));
                auto read=[&](unsigned at,float* out,unsigned n){
                    clap_event_transport_t t{};
                    t.flags=CLAP_TRANSPORT_IS_PLAYING|CLAP_TRANSPORT_HAS_SECONDS_TIMELINE;
                    t.song_pos_seconds=clap_sectime(at)*CLAP_SECTIME_FACTOR/hz;
                    assert(plan->render(&t,plan->planRevision(),out,n,0)==Timeline::Result::ok);
                };
                {
                    using Adapter=ostf_example::RecordedOnset;
                    using Status=Adapter::Issue;
                    ostf::singing::FormantBank spec{"front","1","vowels","1",{}};
                    for (const auto& v:rows)
                        spec.vowels.push_back({v.ipa,{v.hz[0],v.hz[1],v.hz[2]}});
                    auto front=ostf::singing::FormantInstrument::prepare(spec);
                    Adapter candidate;
                    const auto& source=samples[second];
                    const auto original=packets[second];
                    ostf_live_unit_t target{key,"木","き","ja","k","i",2400,19,0};
                    const auto select=[&](const auto& inventory,bool accept) {
                        return candidate.prepare(*front,id,inventory,target,accept);
                    };
                    auto exact=target;
                    exact.onset="s";exact.nucleus="a";exact.pickup=-1;
                    assert(candidate.prepare(*front,id,samples,exact,false).issue==Status::exact);
                    const auto* preserved=candidate.samples().front().packet;
                    auto proposal=select(samples,false);
                    assert(proposal.issue==Status::proposed && proposal.source==unsigned(second));
                    auto bad=samples;
                    bad[second].identity.bank_version="stale";
                    assert(select(bad,true).issue==Status::missing);
                    bad=samples;
                    bad.push_back(source);
                    assert(select(bad,true).issue==Status::ambiguous);
                    target.onset="?";
                    auto failure=select(samples,true);
                    assert(failure.issue==Status::synthesis && failure.detail==Adapter::Detail::onset);
                    assert(preserved==candidate.samples().front().packet);
                    target.onset="k";
                    assert(select(samples,true).issue==Status::applied);
                    const auto& cv=candidate.samples().front();
                    assert(cv.pre==2400 && cv.vowel==2400 && cv.end==source.end-source.vowel+2400);
                    assert(std::equal(original.begin()+24+2*(source.vowel+144),original.end(),
                                      cv.packet+24+2*(2400+144)));
                    assert(original==packets[second] && !std::strcmp(target.text,"木") &&
                           !std::strcmp(target.reading,"き") && !std::strcmp(cv.onset,"k"));
                    auto* item=factory->create_plugin(factory,&host,desc->id);
                    assert(item && item->init(item));
                    assert(!bank->prepare(item,1,&id,&target,&cv,1,&failed));
                    assert(!match->pin(item,1,0,OSTF_VOICE_RECORDED,&id));
                    Recall::Parts segment{};
                    segment[0][0].lyrics={target};
                    segment[0][0].recordings={cv};
                    std::vector<ClockMap::Event> mapped;
                    assert(Recall::restore(item,&config,segment,{{860,0x90,k,110},{1200,0x80,k,0}},
                                           mapped).issue==Recall::Issue::ok);
                    assert(mapped[0].advance48==2400);
                    assert(item->activate(item,hz,1,8192) && item->start_processing(item));
                    auto previous=std::move(plan);
                    plan=std::make_unique<Timeline>(item);
                    const auto start=frame(860)-hz/20;
                    assert(start<frame(840) && plan->prime(hz,1,{{start,0x90,k,110},
                                                               {frame(1200),0x80,k,0}},{0}));
                    std::vector<float> reference(frame(1300)),joined(reference.size());
                    read(0,reference.data(),unsigned(reference.size()));
                    assert(clock.prime(*plan,2,mapped,{0,840,860,1000})==ClockMap::Result::ok);
                    for (unsigned i=0;i<joined.size();i+=113)
                        read(i,joined.data()+i,std::min(113u,unsigned(joined.size())-i));
                    assert(joined==reference);
                    assert(std::all_of(joined.begin(),joined.begin()+start,[](float x){return x==0;}));
                    assert(std::any_of(joined.begin()+start,joined.begin()+frame(860),[](float x){return x!=0;}));
                    assert(std::any_of(joined.begin()+frame(900),joined.begin()+frame(1100),[](float x){return x!=0;}));
                    for (auto tick:{840,860,1000}) {
                        std::array<float,512> clip{};
                        read(frame(tick),clip.data(),clip.size());
                        assert(std::equal(clip.begin(),clip.end(),joined.begin()+frame(tick)));
                    }
                    plan=std::move(previous);
                    item->stop_processing(item);item->deactivate(item);item->destroy(item);
                    {
                        using Line=ostf_example::RecordedOnsetLine;
                        Line draft;
                        ostf_live_unit_t sa{key,"さ",nullptr,"ja","s","a",-1,17,0};
                        ostf_live_unit_t vowel{key,"い",nullptr,"ja",nullptr,"i",-1,21,0};
                        std::vector<Line::Note> notes{{1400,105,{{480,sa},{860,target},{1150,vowel}}},
                            {1650,100,{{1400,target,true}}},{2400,91,{{2100,sa}}}};
                        auto build=[&](size_t budget=32u<<20) {
                            return draft.prepare(clock,1,*front,id,samples,notes,budget);
                        };
                        auto refused=build();
                        assert(refused.issue==Line::Issue::source && refused.note==0 && refused.unit==1 &&
                               refused.source.issue==Status::proposed && draft.score().empty());
                        notes[0].units[1].accept=true;
                        assert(build().issue==Line::Issue::ok);
                        auto saved=draft.slot().recordings[1].packet;
                        assert(build(samples[0].bytes).issue==Line::Issue::limit);
                        notes[0].units[1].tick=481;
                        assert(build().issue==Line::Issue::timing);
                        notes[0].units[1].tick=860;
                        notes[0].units[1].lyric.onset="?";
                        assert(build().source.detail==Adapter::Detail::onset);
                        notes.clear();
                        Line line=std::move(draft);
                        const auto& slot=line.slot();
                        assert(slot.recordings.size()==5 && slot.recordings[1].packet==saved &&
                               slot.recordings[0].packet!=samples[0].packet &&
                               !std::memcmp(slot.recordings[0].packet,samples[0].packet,samples[0].bytes) &&
                               !std::strcmp(slot.lyrics[1].text,"木") && !std::strcmp(slot.lyrics[1].reading,"き"));
                        assert(line.bindings()[1].issue==Status::applied && line.bindings()[2].issue==Status::exact &&
                               line.bindings()[3].source==unsigned(second) && line.score()[3].linked());
                        auto* voice=factory->create_plugin(factory,&host,desc->id);
                        assert(voice && voice->init(voice));
                        assert(!bank->prepare(voice,1,&id,slot.lyrics.data(),slot.recordings.data(),5,&failed));
                        assert(!match->pin(voice,1,0,OSTF_VOICE_RECORDED,&id));
                        Recall::Parts staged{};
                        staged[0][0]=slot;
                        std::vector<ClockMap::Event> resolved;
                        assert(Recall::restore(voice,&config,staged,line.score(),resolved).issue==Recall::Issue::ok);
                        assert(resolved[1].advance48==2400 && !line.score()[1].advance48);
                        assert(voice->activate(voice,hz,1,8192) && voice->start_processing(voice));
                        auto old=std::move(plan);
                        plan=std::make_unique<Timeline>(voice);
                        auto resume=frame(1400)-hz/20;
                        assert(plan->prime(hz,1,{{attack,0x90,k,105},{start,0xb0,22,k},
                            {frame(1150)-(frame(1000)-change),0xb0,22,k},{resume,0x80,k,0},{resume,0x90,k,100},
                            {frame(1650),0x80,k,0},{frame(2100)-(frame(480)-attack),0x90,k,91},
                            {frame(2400),0x80,k,0}},{0}));
                        std::vector<float> raw(frame(2500)),rendered(raw.size());
                        read(0,raw.data(),unsigned(raw.size()));
                        assert(clock.prime(*plan,2,resolved,{0,840,860,1150,1400,1950,2100})==ClockMap::Result::ok);
                        for (unsigned i=0;i<rendered.size();i+=113)
                            read(i,rendered.data()+i,std::min(113u,unsigned(rendered.size())-i));
                        assert(raw==rendered);
                        ostf_live_progress_t cursor{};
                        assert(lyrics->progress(voice,1,&cursor) && cursor.next==5);
                        assert(std::all_of(raw.begin()+frame(1900),raw.begin()+frame(1950),[](float x){return x==0;}));
                        for (auto tick:{840,860,1150,1400,1950,2100}) {
                            std::array<float,512> clip{};
                            read(frame(tick),clip.data(),clip.size());
                            assert(std::equal(clip.begin(),clip.end(),raw.begin()+frame(tick)));
                        }
                        plan=std::move(old);
                        voice->stop_processing(voice);voice->deactivate(voice);voice->destroy(voice);
                        std::cout<<"PASS recorded line "<<hz<<" held, linked, rest and seek"<<std::endl;
                    }
                    std::cout<<"PASS recorded CV "<<hz<<" k + i, 50 ms pickup, tempo, MIDI and seek"<<std::endl;
                }
                std::vector<float> expectedVoice(frame(1350)),actual(expectedVoice.size());
                read(0,expectedVoice.data(),unsigned(expectedVoice.size()));
                assert(clock.prime(*plan,2,prepared,{0,480,1000})==ClockMap::Result::ok);
                for (unsigned at=0;at<actual.size();at+=113)
                    read(at,actual.data()+at,std::min(113u,unsigned(actual.size()-at)));
                assert(actual==expectedVoice);
                ostf_live_progress_t state{};
                assert(lyrics->progress(instance,1,&state) && state.next==2);
                for (auto start:{frame(1000),frame(480)}) {
                    std::array<float,2048> tail{};
                    read(start,tail.data(),tail.size());
                    assert(std::equal(tail.begin(),tail.end(),actual.begin()+start));
                    assert(std::any_of(tail.begin(),tail.end(),[](float x){return x!=0;}));
                }
                plan.reset();
                instance->stop_processing(instance);
                instance->deactivate(instance);
                instance->destroy(instance);
                if (std::find(kana.begin(),kana.end(),"し")!=kana.end() &&
                    std::find(kana.begin(),kana.end(),"な")!=kana.end() &&
                    std::find(kana.begin(),kana.end(),"ま")!=kana.end()) {
                    using Phrase=ostf_example::RecordedPhrase;
                    std::vector<Phrase::Note> source={
                        {240,600,key,95,{"one","reading","en","arpabet",{"TH","AA"}},true},
                        {600,960,key,90,{"two",{},"en-US","ipa",{"ʃ","i"}},true},
                        {960,1320,key,98,{"three",{},"en","arpabet",{"N","AA"}},true},
                        {1560,1920,key,103,{"four",{},"en","ipa",{"m","ɑ"}},true}};
                    auto manual=source;
                    const char* aliases[]={"さ","し","な","ま"};
                    for (unsigned j=0;j<4;++j) {
                        manual[j].lyric={aliases[j],{},"ja","",{}};
                        manual[j].allowApproximation=false;
                    }
                    auto play=[&](const auto& notes) {
                        Phrase phrase;
                        assert(phrase.prepare(clock,1,notes,id,samples).issue==Issue::applied);
                        const auto& slot=phrase.slot();
                        assert(slot.recordings.size()==4 && phrase.score().size()==6);
                        for (unsigned j=0;j<4;++j) {
                            const auto at=std::find(kana.begin(),kana.end(),aliases[j])-kana.begin();
                            assert(slot.recordings[j].packet==samples[at].packet);
                            assert(phrase.bindings()[j].approximation==notes[j].allowApproximation);
                        }
                        auto* v=factory->create_plugin(factory,&host,desc->id);
                        assert(v && v->init(v));
                        assert(bank->prepare(v,1,&id,slot.lyrics.data(),slot.recordings.data(),4,&failed)==OSTF_LIVE_OK);
                        assert(!match->pin(v,1,0,OSTF_VOICE_RECORDED,&id));
                        parts[0][0]=slot;
                        assert(Recall::restore(v,&config,parts,phrase.score(),prepared).issue==Recall::Issue::ok);
                        assert(v->activate(v,hz,1,8192) && v->start_processing(v));
                        plan=std::make_unique<Timeline>(v);
                        assert(clock.prime(*plan,1,prepared,{0,600,960})==ClockMap::Result::ok);
                        std::vector<float> audio(frame(2020));
                        read(0,audio.data(),unsigned(audio.size()));
                        assert(lyrics->progress(v,1,&state) && state.next==4);
                        for (auto tick:{960,600}) {
                            std::array<float,1024> fragment{};
                            read(frame(tick),fragment.data(),fragment.size());
                            assert(std::equal(fragment.begin(),fragment.end(),audio.begin()+frame(tick)));
                            assert(std::any_of(fragment.begin(),fragment.end(),[](float x){return x!=0;}));
                        }
                        plan.reset();
                        v->stop_processing(v);v->deactivate(v);v->destroy(v);
                        return audio;
                    };
                    assert(play(source)==play(manual));
                    Phrase refuse;
                    source[1].allowApproximation=false;
                    auto denied=refuse.prepare(clock,1,source,id,samples);
                    assert(denied.issue==Issue::proposed && denied.note==1 && refuse.score().empty());
                    if (std::find(kana.begin(),kana.end(),"か")!=kana.end()) {
                        Phrase::Note note{600,1500,key,96,{"unit","reading","en","arpabet",{"S","K","AY","N"}},
                                          true,{{300,1,"AA"},{600,2},{1200,1,"AA"}}};
                        Phrase grouped;
                        assert(grouped.prepare(clock,1,{note},id,samples).issue==Issue::applied);
                        const auto& src=grouped.bindings();
                        assert(src.size()==4 && src[0].support && src[3].support &&
                               !src[1].support && !src[2].support && src[1].firstPhone==1 &&
                               src[2].firstPhone==1 && src[2].count==2 && src[3].firstPhone==3);
                        const auto& slot=grouped.slot();
                        const char* names[]={"さ","か","い","な"};
                        const unsigned ticks[]={300,600,1027,1200};
                        std::vector<Timeline::Midi> direct;
                        for (unsigned j=0;j<4;++j) {
                            const auto index=std::find(kana.begin(),kana.end(),names[j])-kana.begin();
                            const auto& row=samples[index];
                            assert(slot.recordings[j].packet==row.packet && grouped.score()[j].tick==ticks[j]);
                            auto start=frame(ticks[j])-unsigned(std::nearbyint(double(row.pre)*hz/48000));
                            direct.push_back({start,uint8_t(j?0xb0:0x90),uint8_t(j?22:key),uint8_t(j?key:96)});
                        }
                        direct.push_back({frame(1500),0x80,uint8_t(key),0});
                        Phrase inferred;
                        auto autoNote=note;
                        autoNote.automaticSupport="AA";
                        assert(inferred.prepare(clock,1,{autoNote},id,samples).issue==Issue::applied);
                        assert(inferred.score()[0].tick==300 && inferred.score()[3].tick==1200);
                        autoNote.groups.clear();
                        assert(inferred.prepare(clock,1,{autoNote},id,samples).issue==Issue::applied);
                        assert(inferred.notes()[0].groups.empty() && inferred.bindings()[3].support);
                        const auto lead=slot.recordings[1].pre;
                        const unsigned prefix=(30000-1536-lead+24)/50;
                        const unsigned automatic[]={prefix,600,1213,1480};
                        std::vector<Timeline::Midi> exact;
                        for (unsigned j=0;j<4;++j) {
                            assert(inferred.score()[j].tick==automatic[j]);
                            const auto& row=slot.recordings[j];
                            assert(inferred.slot().recordings[j].packet==row.packet);
                            const auto at=frame(automatic[j])-unsigned(std::nearbyint(double(row.pre)*hz/48000));
                            exact.push_back({at,uint8_t(j?0xb0:0x90),uint8_t(j?22:key),uint8_t(j?key:96)});
                        }
                        exact.push_back({frame(1500),0x80,uint8_t(key),0});
                        auto shortNote=autoNote;
                        shortNote.end=610;
                        assert(inferred.prepare(clock,1,{shortNote},id,samples).issue==Issue::timing);
                        shortNote.start=1;
                        assert(inferred.prepare(clock,1,{shortNote},id,samples).issue==Issue::timing);
                        autoNote.allowApproximation=false;
                        assert(inferred.prepare(clock,1,{autoNote},id,samples).issue==Issue::proposed);
                        autoNote.allowApproximation=true;
                        ClockMap steady;
                        assert(steady.prepare(hz,480,{{0,120}})==ClockMap::Result::ok);
                        Phrase remapped;
                        assert(remapped.prepare(steady,1,{autoNote},id,samples).issue==Issue::applied);
                        assert(remapped.score()[3].tick==1469 && remapped.score()[1].tick==600);
                        auto bad=note;
                        bad.groups.pop_back();
                        assert(grouped.prepare(clock,1,{bad},id,samples).issue==Issue::nucleus);
                        bad=note;
                        bad.groups[0].tick=599;
                        assert(grouped.prepare(clock,1,{bad},id,samples).issue==Issue::timing);
                        bad=note;
                        bad.allowApproximation=false;
                        assert(grouped.prepare(clock,1,{bad},id,samples).issue==Issue::proposed);
                        using Cast=ostf_example::RecordedCast;
                        Cast cast;
                        assert(cast.prepare(clock,{{1,id,&samples},{2,id,&samples}},
                            {{1,{100,600,key,95,{"か",{},"ja","",{}}}},{2,note}}).issue==Issue::applied);
                        assert(cast.score()[1].tick==300 && cast.score()[1].advance48==samples[0].pre);
                        auto* v=factory->create_plugin(factory,&host,desc->id);
                        assert(v && v->init(v));
                        assert(bank->prepare(v,1,&id,slot.lyrics.data(),slot.recordings.data(),4,&failed)==OSTF_LIVE_OK);
                        assert(!match->pin(v,1,0,OSTF_VOICE_RECORDED,&id));
                        parts[0][0]=slot;
                        assert(Recall::restore(v,&config,parts,grouped.score(),prepared).issue==Recall::Issue::ok);
                        std::vector<ClockMap::Event> autoEvents;
                        parts[0][0]=inferred.slot();
                        assert(Recall::restore(v,&config,parts,inferred.score(),autoEvents).issue==Recall::Issue::ok);
                        assert(v->activate(v,hz,1,8192) && v->start_processing(v));
                        plan=std::make_unique<Timeline>(v);
                        assert(plan->prime(hz,1,direct,{0}));
                        std::vector<float> manualAudio(frame(1660)),rendered(manualAudio.size());
                        read(0,manualAudio.data(),unsigned(manualAudio.size()));
                        assert(clock.prime(*plan,2,prepared,{0,300,600,1027,1200})==ClockMap::Result::ok);
                        for (unsigned j=0;j<rendered.size();j+=113)
                            read(j,rendered.data()+j,std::min(113u,unsigned(rendered.size()-j)));
                        assert(rendered==manualAudio && lyrics->progress(v,1,&state) && state.next==4);
                        for (auto tick:ticks) {
                            std::array<float,1024> part{};
                            read(frame(tick),part.data(),part.size());
                            assert(std::equal(part.begin(),part.end(),manualAudio.begin()+frame(tick)));
                            assert(std::any_of(part.begin(),part.end(),[](float x){return x!=0;}));
                        }
                        assert(plan->prime(hz,3,exact,{0}));
                        read(0,manualAudio.data(),unsigned(manualAudio.size()));
                        assert(clock.prime(*plan,4,autoEvents,{0,prefix,600,1213,1480})==ClockMap::Result::ok);
                        for (unsigned j=0;j<rendered.size();j+=79)
                            read(j,rendered.data()+j,std::min(79u,unsigned(rendered.size()-j)));
                        assert(rendered==manualAudio && lyrics->progress(v,1,&state) && state.next==4);
                        for (auto tick:automatic) {
                            std::array<float,512> fragment{};
                            read(frame(tick),fragment.data(),fragment.size());
                            assert(std::equal(fragment.begin(),fragment.end(),manualAudio.begin()+frame(tick)));
                        }
                        std::cout<<"PASS automatic "<<hz<<" Hz prefix "<<prefix<<" targets 600 1213 1480, 4 seeks"<<std::endl;
                        plan.reset();
                        v->stop_processing(v);v->deactivate(v);v->destroy(v);
                        std::cout<<"PASS cluster "<<hz<<" Hz S K AY N, one attack, 4 seeks"<<std::endl;
                    }
                    {
                        using Words=ostf_example::RecordedWords;
                        using Entry=ostf::singing::LexiconEntry;
                        using Lookup=Words::Reading::Issue;
                        std::vector<Entry> lexicon={
                            {{"host","1","a"},"en","mama","arpabet",{{"M","AA"},{"M","AH"}}},
                            {{"host","1","b"},"en","nana","ipa",{{"n","ɑ"},{"n","ɑ"}}}};
                        using Stress=ostf::singing::LexicalStress;
                        auto split=ostf::singing::splitEnglishWord({"host","1","a"},"en","mama",
                                                                   {"M","AA1","M","AH0"});
                        assert(split.issue==ostf::singing::EnglishWord::Issue::ok &&
                               split.entry.syllables==lexicon[0].syllables);
                        lexicon[0]=split.entry;
                        std::vector<Words::Word> input={
                            {{"display","mama","en"},{"host","1"},{{240,1200,key,95,2}},true},
                            {{"nana",{},"en"},{"host","1","b"},{{1440,1680,key,94},{1680,1920,key,93}},true}};
                        Words words;
                        auto build=[&](){return words.prepare(clock,1,input,lexicon,id,samples);};
                        assert(build().issue==Words::Issue::ok);
                        Words written;
                        auto authored=input;
                        authored[0].source={"mama","ママ","en"};
                        authored[0].alignKatakana=true;
                        auto align=[&](){return written.prepare(clock,1,authored,lexicon,id,samples);};
                        assert(align().issue==Words::Issue::ok);
                        assert(written.alignments()[0]->links[1].byteOffset==3 && !written.alignments()[1]);
                        assert(written.alignments()[0]->dictionary.syllables[1].symbols[1]=="AH");
                        assert(written.readings()[0].syllables[1].symbols[1]=="a" &&
                               written.readings()[0].stress[0]==Stress::primary);
                        Words kanaOnly;
                        std::vector<Words::Word> literal={
                            {{"愛称","まーな","ja-JP"},{},{{240,1200,key,95,2}}},
                            {{"ナナ",{},"ja"},{},{{1440,1680,key,94},{1680,1920,key,93}}}};
                        for (auto& item:literal) item.literalKana=true;
                        literal[0].gates[0].weightKatakana=true;
                        auto prepareKana=[&](){return kanaOnly.prepare(clock,1,literal,{},id,samples);};
                        assert(prepareKana().issue==Words::Issue::ok);
                        assert(kanaOnly.kanaWords()[0]->units[0].morae==2 && !kanaOnly.alignments()[0]);
                        assert(kanaOnly.readings()[0].source==Words::Reading::Source::reading &&
                               kanaOnly.readings()[1].source==Words::Reading::Source::display);
                        literal[0].source.pronunciation="まっな";
                        auto rejectedKana=prepareKana();
                        assert(rejectedKana.issue==Words::Issue::kana && rejectedKana.byteOffset==3 &&
                               rejectedKana.kana==Words::Kana::Issue::closure);
                        literal[0].source.pronunciation="まーにゃ";
                        assert(prepareKana().phrase==Issue::missing);
                        Words closed;
                        literal[0].source.pronunciation="まっか";
                        literal[0].allowClosures=true;
                        auto shut=[&](){return closed.prepare(clock,1,literal,{},id,samples);};
                        assert(shut().issue==Words::Issue::ok);
                        assert(closed.score()[1].tick==700 && closed.score()[1].a==24 &&
                               closed.score()[2].tick==894 && closed.score()[2].a==22);
                        literal[0].gates[0].boundaries={244};
                        assert(shut().issue==Words::Issue::timing);
                        literal.clear();
                        assert(kanaOnly.score()[1].tick==947 && kanaOnly.score()[1].a==22);
                        assert(!std::strcmp(kanaOnly.slot().lyrics[0].text,"愛称") &&
                               !std::strcmp(kanaOnly.slot().lyrics[1].reading,"まーな"));
                        Words weighted;
                        auto timed=authored;
                        timed[0].source.pronunciation="マーマ";
                        auto& gate=timed[0].gates[0];
                        gate.weightKatakana=true;
                        auto weigh=[&](){return weighted.prepare(clock,1,timed,lexicon,id,samples);};
                        gate.boundaries={930};
                        assert(weigh().issue==Words::Issue::ok && weighted.score()[1].tick==930);
                        gate.boundaries.clear();
                        assert(weigh().issue==Words::Issue::ok);
                        // 57,000 elapsed frames, 270:100, nearest tick after the tempo change
                        assert(weighted.score()[1].tick==995 && weighted.score()[1].a==22);
                        timed[1].gates[0].weightKatakana=true;
                        assert(weigh().issue==Words::Issue::assignment && weighted.score()[1].tick==995);
                        authored[0].source.pronunciation="マナ";
                        const auto mismatch=align();
                        assert(mismatch.issue==Words::Issue::alignment && mismatch.byteOffset==3 &&
                               mismatch.alignment==Words::Alignment::Issue::mismatch && mismatch.position.syllable==1);
                        authored[0].source.pronunciation="ママ";
                        authored[0].dictionary.version="3";
                        assert(align().lookup==Lookup::version);
                        assert(!std::strcmp(written.slot().lyrics[1].reading,"ママ") &&
                               !std::strcmp(written.slot().lyrics[1].text,"mama"));
                        assert(words.readings()[0].stress[0]==Stress::primary &&
                               words.readings()[0].stress[1]==Stress::unstressed);
                        assert(words.readings()[0].selected.variant=="a" && words.positions()[3].gate==1);
                        assert(words.score().size()==6 && words.score()[1].tick==810 &&
                               words.score()[1].a==22 && words.score()[4].status==0x90);
                        input[0].gates[0].count=1;
                        assert(build().issue==Words::Issue::assignment);
                        input[0].gates[0].count=2;
                        input[1].dictionary.version="2";
                        assert(build().lookup==Lookup::version);
                        input[1].dictionary.version="1";
                        input[0].allowApproximation=false;
                        assert(build().phrase==Issue::proposed);
                        input[0].allowApproximation=true;
                        Words revised;
                        auto apply=[&](){return revised.prepare(clock,1,input,lexicon,id,samples);};
                        using R=Words::Revision::Issue;
                        input[0].edits={{1,"ipa",{"n","ɑ"}}};
                        assert(apply().revision==R::invalid);
                        input[0].base=words.readings()[0];
                        auto& marks=input[0].gates[0].boundaries;
                        marks={930};
                        assert(apply().issue==Words::Issue::ok);
                        assert(revised.readings()[0].syllables[1].symbols[0]=="M" &&
                               revised.revisions()[0].effective[1].symbols[0]=="n" &&
                               !revised.revisions()[0].manual[0] && revised.revisions()[0].manual[1]);
                        marks={240};
                        assert(apply().issue==Words::Issue::timing);
                        marks={1200};
                        assert(apply().issue==Words::Issue::timing);
                        marks={810,930};
                        assert(apply().issue==Words::Issue::assignment);
                        marks={930};
                        Words stressed;
                        input[0].applyStress=true;
                        assert(stressed.prepare(clock,1,input,lexicon,id,samples).issue==Words::Issue::ok);
                        lexicon[0].stress[1]=Stress::secondary;
                        assert(apply().revision==R::stale);
                        lexicon[0].stress[1]=Stress::unstressed;
                        lexicon[0].syllables[0][0]="N";
                        assert(apply().revision==R::stale);
                        assert(revised.score()[1].tick==930 && revised.score()[1].a==22);
                        input.clear();
                        lexicon.clear();
                        const auto& slot=words.slot();
                        assert(!std::strcmp(slot.lyrics[0].text,"display") &&
                               !std::strcmp(slot.lyrics[1].reading,"mama"));
                        const auto ma=std::find(kana.begin(),kana.end(),"ま")-kana.begin();
                        const auto na=std::find(kana.begin(),kana.end(),"な")-kana.begin();
                        auto at=[&](unsigned tick,const auto& row) {
                            return frame(tick)-unsigned(std::nearbyint(double(row.pre)*hz/48000));
                        };
                        for (unsigned j=0;j<4;++j)
                            assert(slot.recordings[j].packet==samples[j<2?ma:na].packet);
                        auto* v=factory->create_plugin(factory,&host,desc->id);
                        assert(v && v->init(v));
                        assert(bank->prepare(v,1,&id,slot.lyrics.data(),slot.recordings.data(),4,&failed)==OSTF_LIVE_OK);
                        assert(!match->pin(v,1,0,OSTF_VOICE_RECORDED,&id));
                        parts[0][0]=slot;
                        assert(Recall::restore(v,&config,parts,words.score(),prepared).issue==Recall::Issue::ok);
                        assert(v->activate(v,hz,1,8192) && v->start_processing(v));
                        plan=std::make_unique<Timeline>(v);
                        assert(plan->prime(hz,1,{{at(240,samples[ma]),0x90,k,95},
                            {at(810,samples[ma]),0xb0,22,k},{frame(1200),0x80,k,0},
                            {at(1440,samples[na]),0x90,k,94},{at(1680,samples[na]),0x90,k,93},
                            {frame(1920),0x80,k,0}},{0}));
                        std::vector<float> ref(frame(2050)),audio(ref.size());
                        read(0,ref.data(),unsigned(ref.size()));
                        assert(clock.prime(*plan,2,prepared,{0,810,1440,1680})==ClockMap::Result::ok);
                        for (unsigned j=0;j<audio.size();j+=97)
                            read(j,audio.data()+j,std::min(97u,unsigned(audio.size()-j)));
                        assert(audio==ref && lyrics->progress(v,1,&state) && state.next==4);
                        for (auto tick:{1680,1440,810}) {
                            std::array<float,1024> tail{};
                            read(frame(tick),tail.data(),tail.size());
                            assert(std::equal(tail.begin(),tail.end(),ref.begin()+frame(tick)));
                            assert(std::any_of(tail.begin(),tail.end(),[](float x){return x!=0;}));
                        }
                        plan.reset();
                        v->stop_processing(v);v->deactivate(v);v->destroy(v);
                        const auto& aligned=written.slot();
                        v=factory->create_plugin(factory,&host,desc->id);
                        assert(v && v->init(v));
                        assert(bank->prepare(v,1,&id,aligned.lyrics.data(),aligned.recordings.data(),4,&failed)==OSTF_LIVE_OK);
                        assert(!match->pin(v,1,0,OSTF_VOICE_RECORDED,&id));
                        parts[0][0]=aligned;
                        assert(Recall::restore(v,&config,parts,written.score(),prepared).issue==Recall::Issue::ok);
                        assert(v->activate(v,hz,1,8192) && v->start_processing(v));
                        plan=std::make_unique<Timeline>(v);
                        assert(clock.prime(*plan,6,prepared,{0,995})==ClockMap::Result::ok);
                        for (unsigned j=0;j<audio.size();j+=113)
                            read(j,audio.data()+j,std::min(113u,unsigned(audio.size()-j)));
                        assert(audio==ref);
                        read(frame(995),audio.data(),1024);
                        assert(std::equal(audio.begin(),audio.begin()+1024,ref.begin()+frame(995)));
                        plan.reset();
                        v->stop_processing(v);v->deactivate(v);v->destroy(v);
                        std::cout<<"PASS words katakana "<<hz<<" Hz aligned, mismatch rollback and seek"<<std::endl;
                        const auto& rhythm=weighted.slot();
                        v=factory->create_plugin(factory,&host,desc->id);
                        assert(v && v->init(v));
                        assert(bank->prepare(v,1,&id,rhythm.lyrics.data(),rhythm.recordings.data(),4,&failed)==OSTF_LIVE_OK);
                        assert(!match->pin(v,1,0,OSTF_VOICE_RECORDED,&id));
                        parts[0][0]=rhythm;
                        assert(Recall::restore(v,&config,parts,weighted.score(),prepared).issue==Recall::Issue::ok);
                        assert(v->activate(v,hz,1,8192) && v->start_processing(v));
                        plan=std::make_unique<Timeline>(v);
                        assert(plan->prime(hz,1,{{at(240,samples[ma]),0x90,k,95},
                            {at(995,samples[ma]),0xb0,22,k},{frame(1200),0x80,k,0},
                            {at(1440,samples[na]),0x90,k,94},{at(1680,samples[na]),0x90,k,93},
                            {frame(1920),0x80,k,0}},{0}));
                        std::vector<float> manual(ref.size());
                        read(0,manual.data(),unsigned(manual.size()));
                        assert(manual!=ref);
                        assert(clock.prime(*plan,7,prepared,{0,1050})==ClockMap::Result::ok);
                        for (unsigned j=0;j<audio.size();j+=113)
                            read(j,audio.data()+j,std::min(113u,unsigned(audio.size()-j)));
                        assert(audio==manual);
                        read(frame(1050),audio.data(),1024);
                        assert(std::equal(audio.begin(),audio.begin()+1024,manual.begin()+frame(1050)));
                        assert(std::any_of(audio.begin(),audio.begin()+1024,[](float x){return x!=0;}));
                        plan.reset();
                        v->stop_processing(v);v->deactivate(v);v->destroy(v);
                        std::cout<<"PASS words weighted "<<hz<<" Hz tick 995 manual MIDI, override and seek"<<std::endl;
                    {
                        const auto& rhythm=kanaOnly.slot();
                        v=factory->create_plugin(factory,&host,desc->id);
                        assert(v && v->init(v));
                        assert(bank->prepare(v,1,&id,rhythm.lyrics.data(),rhythm.recordings.data(),4,&failed)==OSTF_LIVE_OK);
                        assert(!match->pin(v,1,0,OSTF_VOICE_RECORDED,&id));
                        parts[0][0]=rhythm;
                        assert(Recall::restore(v,&config,parts,kanaOnly.score(),prepared).issue==Recall::Issue::ok);
                        assert(v->activate(v,hz,1,8192) && v->start_processing(v));
                        plan=std::make_unique<Timeline>(v);
                        assert(plan->prime(hz,1,{{at(240,samples[ma]),0x90,k,95},
                            {at(947,samples[na]),0xb0,22,k},{frame(1200),0x80,k,0},
                            {at(1440,samples[na]),0x90,k,94},{at(1680,samples[na]),0x90,k,93},
                            {frame(1920),0x80,k,0}},{0}));
                        std::vector<float> manual(ref.size());
                        read(0,manual.data(),unsigned(manual.size()));
                        assert(manual!=ref);
                        assert(clock.prime(*plan,8,prepared,{0,1050})==ClockMap::Result::ok);
                        for (unsigned j=0;j<audio.size();j+=113)
                            read(j,audio.data()+j,std::min(113u,unsigned(audio.size()-j)));
                        assert(audio==manual);
                        read(frame(1050),audio.data(),1024);
                        assert(std::equal(audio.begin(),audio.begin()+1024,manual.begin()+frame(1050)));
                        assert(std::any_of(audio.begin(),audio.begin()+1024,[](float x){return x!=0;}));
                        plan.reset();
                        v->stop_processing(v);v->deactivate(v);v->destroy(v);
                        std::cout<<"PASS words literal kana "<<hz<<" Hz tick 947 manual MIDI, override and seek"<<std::endl;

                    }
                    {
                        const auto& rhythm=closed.slot();
                        const auto ka=std::find(kana.begin(),kana.end(),"か")-kana.begin();
                        const auto pickup=at(894,samples[ka]);
                        assert(pickup>frame(760));
                        v=factory->create_plugin(factory,&host,desc->id);
                        assert(v && v->init(v));
                        assert(bank->prepare(v,1,&id,rhythm.lyrics.data(),rhythm.recordings.data(),4,&failed)==OSTF_LIVE_OK);
                        assert(!match->pin(v,1,0,OSTF_VOICE_RECORDED,&id));
                        parts[0][0]=rhythm;
                        assert(Recall::restore(v,&config,parts,closed.score(),prepared).issue==Recall::Issue::ok);
                        assert(v->activate(v,hz,1,8192) && v->start_processing(v));
                        plan=std::make_unique<Timeline>(v);
                        assert(plan->prime(hz,1,{{at(240,samples[ma]),0x90,k,95},
                            {frame(700),0xb0,24,k},{pickup,0xb0,22,k},{frame(1200),0x80,k,0},
                            {at(1440,samples[na]),0x90,k,94},{at(1680,samples[na]),0x90,k,93},
                            {frame(1920),0x80,k,0}},{0}));
                        std::vector<float> manual(ref.size());
                        read(0,manual.data(),unsigned(manual.size()));
                        assert(std::all_of(manual.begin()+frame(700)+hz/200,manual.begin()+pickup,
                                           [](float x){return x==0;}));
                        assert(std::any_of(manual.begin()+frame(600),manual.begin()+frame(700),
                                           [](float x){return x!=0;}));
                        assert(std::any_of(manual.begin()+pickup,manual.begin()+frame(960),
                                           [](float x){return x!=0;}));
                        assert(clock.prime(*plan,9,prepared,{0,760,1050})==ClockMap::Result::ok);
                        for (unsigned j=0;j<audio.size();j+=113)
                            read(j,audio.data()+j,std::min(113u,unsigned(audio.size()-j)));
                        assert(audio==manual);
                        assert(lyrics->progress(v,1,&state) && state.next==4);
                        read(frame(760),audio.data(),1024);
                        assert(std::all_of(audio.begin(),audio.begin()+1024,[](float x){return x==0;}));
                        read(frame(1050),audio.data(),1024);
                        assert(std::equal(audio.begin(),audio.begin()+1024,manual.begin()+frame(1050)));
                        assert(std::any_of(audio.begin(),audio.begin()+1024,[](float x){return x!=0;}));
                        plan.reset();
                        v->stop_processing(v);v->deactivate(v);v->destroy(v);
                        std::cout<<"PASS words closure "<<hz<<" Hz tick 700 closure, 894 target, MIDI and seek"<<std::endl;

                    }
                        for (bool touching:{false,true}) {
                            Words friction;
                            std::vector<Words::Word> line;
                            if (touching) line={{{"まっ",{},"ja"},{},{{240,894,key,95}}},
                                                {{"さ",{},"ja"},{},{{894,1200,key,95}}}};
                            else line={{{"まっし",{},"ja"},{},{{240,1200,key,95,2}}}};
                            for (auto& w:line) {
                                w.literalKana=w.allowClosures=true;
                                w.gates[0].weightKatakana=true;
                            }
                            auto make=[&](){return friction.prepare(clock,1,line,{},id,samples);};
                            assert(make().issue==Words::Issue::ok);
                            const auto& row=friction.slot().recordings[1];
                            const auto pickup=at(894,row);
                            const unsigned begin=row.pre/4,end=row.pre*3/4;
                            assert(friction.score()[1].tick==700 && friction.score()[2].tick==894);
                            assert(friction.bindFricative(1,begin,end));
                            assert(!friction.bindFricative(1,0,row.pre+1) && !friction.bindFricative(0,begin,end));
                            const auto& ready=friction.slot();
                            v=factory->create_plugin(factory,&host,desc->id);
                            assert(v && v->init(v));
                            assert(bank->prepare(v,1,&id,ready.lyrics.data(),ready.recordings.data(),2,&failed)==OSTF_LIVE_OK);
                            assert(!match->pin(v,1,0,OSTF_VOICE_RECORDED,&id));
                            parts[0][0]=ready;
                            assert(Recall::restore(v,&config,parts,friction.score(),prepared).issue==Recall::Issue::ok);
                            const auto* api=static_cast<const ostf_live_fricative_t*>(v->get_extension(v,OSTF_LIVE_FRICATIVE_V1));
                            assert(api && api->set(v,1,0,1,0,row.pre+1)==OSTF_LIVE_TIMING);
                            assert(v->activate(v,hz,1,8192) && v->start_processing(v));
                            assert(api->set(v,1,0,1,0,0)==OSTF_LIVE_ACTIVE);
                            plan=std::make_unique<Timeline>(v);
                            assert(plan->prime(hz,1,{{at(240,samples[ma]),0x90,k,95},
                                {frame(700),0xb0,24,k},{pickup,uint8_t(touching?0x90:0xb0),
                                uint8_t(touching?k:22),uint8_t(touching?95:k)},{frame(1200),0x80,k,0}},{0}));
                            std::vector<float> direct(frame(1310)),again(direct.size());
                            read(0,direct.data(),unsigned(direct.size()));
                            assert(clock.prime(*plan,10,prepared,{0,740,1050})==ClockMap::Result::ok);
                            for (unsigned j=0;j<again.size();j+=113)
                                read(j,again.data()+j,std::min(113u,unsigned(again.size()-j)));
                            assert(direct==again && lyrics->progress(v,1,&state) && state.next==2);
                            assert(frame(740)+512<pickup);
                            for (auto tick:{740,1050}) {
                                read(frame(tick),again.data(),512);
                                assert(std::equal(again.begin(),again.begin()+512,direct.begin()+frame(tick)));
                                assert(std::any_of(again.begin(),again.begin()+512,[](float x){return x!=0;}));
                            }
                            plan.reset();
                            v->stop_processing(v);v->deactivate(v);v->destroy(v);
                            {
                                using Resources=ostf_example::LiveResources;
                                using Status=ClockMap::Result;
                                const ostf_live_identity_t other{"alternate-test","1","quiet-test","1"};
                                auto alternate=ready;
                                std::vector<uint8_t> quiet(row.packet,row.packet+row.bytes);
                                // Controlled second bank. Halve the prefix and add 10 ms of pickup.
                                for (unsigned n=0;n<row.pre;++n) {
                                    auto* q=quiet.data()+24+2*n;
                                    int sample=q[0]+256*q[1];
                                    if (sample>=32768) sample-=65536;
                                    const auto value=uint16_t(sample/2);
                                    q[0]=uint8_t(value);q[1]=uint8_t(value>>8);
                                }
                                quiet.insert(quiet.begin()+24,960,0);
                                for (unsigned j=0;j<4;++j) quiet[12+j]=uint8_t(((quiet.size()-24)/2)>>(8*j));
                                auto& extended=alternate.recordings[1];
                                extended.packet=quiet.data();
                                extended.bytes+=960;
                                extended.vowel+=480;
                                extended.end+=480;
                                extended.pre+=480;
                                alternate.lyrics[1].pickup=int32_t(extended.pre);
                                alternate.fricatives[1].begin48+=480;
                                alternate.fricatives[1].end48+=480;
                                for (auto& packet:alternate.recordings) packet.identity=other;
                                Recall::Parts cast{};
                                cast[0][0]=ready;
                                cast[0][1]=alternate;
                                auto loadCast=[&](const auto& score,Recall::Issue expected){
                                    auto* p2=factory->create_plugin(factory,&host,desc->id);
                                    assert(p2 && p2->init(p2));
                                    assert(!bank->prepare(p2,1,&id,ready.lyrics.data(),ready.recordings.data(),2,&failed));
                                    assert(!programs->prepare(p2,1,alternate.lyrics.data(),2,nullptr,&other,
                                                              alternate.recordings.data(),&failed));
                                    assert(!match->pin(p2,1,0,OSTF_VOICE_RECORDED,&id));
                                    assert(!match->pin(p2,1,1,OSTF_VOICE_RECORDED,&other));
                                    assert(Recall::restore(p2,&config,cast,score,prepared).issue==expected);
                                    if (expected==Recall::Issue::ok)
                                        assert(p2->activate(p2,hz,1,8192) && p2->start_processing(p2));
                                    return p2;
                                };
                                auto switchInside=friction.score();
                                switchInside.insert(switchInside.begin()+2,{740,0xc0,1,0});
                                auto* probe=loadCast(switchInside,touching?Recall::Issue::lyric:Recall::Issue::ok);
                                if (!touching) { probe->stop_processing(probe);probe->deactivate(probe); }
                                probe->destroy(probe);
                                auto* both=loadCast(friction.score(),Recall::Issue::ok);
                                Resources::Reference resources;
                                assert(Resources::capture(resources,both,16u<<20).issue==Resources::Issue::ok);
                                plan=std::make_unique<Timeline>(both,resources);
                                assert(clock.prime(*plan,11,prepared,{0})==Status::ok);
                                Timeline::Edit change;
                                auto select=[&](const auto& score,unsigned tick) {
                                    const auto version=plan->planRevision();
                                    return clock.stageSelection(change,version,version+1,tick,score,plan->routing(),
                                                                1,1,OSTF_VOICE_RECORDED,other);
                                };
                                auto bad=switchInside;
                                bad[1].b=uint8_t(k+1);
                                assert(select(bad,740)==Status::lyric);
                                bad=switchInside;
                                bad.insert(bad.begin()+2,bad[1]);
                                assert(select(bad,740)==Status::lyric);
                                bad=switchInside;
                                bad.erase(bad.begin()+1);
                                assert(select(bad,740)==Status::lyric);
                                assert(select(switchInside,740)==(touching?Status::lyric:Status::ok));
                                const auto cut=frame(740);
                                read(0,again.data(),cut);
                                if (touching) assert(plan->apply(change)==Timeline::Switch::stale);
                                else assert(plan->apply(change)==Timeline::Switch::ok);
                                read(cut,again.data()+cut,unsigned(again.size())-cut);
                                assert(again==direct);
                                assert(clock.prime(*plan,13,prepared,{0})==Status::ok);
                                auto early=friction.score();
                                early.insert(early.begin(),{24,0xc0,1,0});
                                assert(select(early,24)==Status::ok);
                                const auto first=frame(24);
                                read(0,again.data(),first);
                                assert(plan->apply(change)==Timeline::Switch::ok);
                                read(first,again.data()+first,unsigned(again.size())-first);
                                double original=0,changedLevel=0;
                                for (unsigned q=cut;q<cut+512;++q) {
                                    original+=direct[q]*direct[q];
                                    changedLevel+=again[q]*again[q];
                                }
                                const double ratio=std::sqrt(changedLevel/original);
                                assert(ratio>.45 && ratio<.55);
                                plan.reset();
                                both->stop_processing(both);both->deactivate(both);both->destroy(both);
                                auto* replay=loadCast(early,Recall::Issue::ok);
                                assert(resources->check(replay).issue==Resources::Issue::ok);
                                plan=std::make_unique<Timeline>(replay,resources);
                                assert(clock.prime(*plan,13,prepared,{0,740})==Status::ok);
                                read(0,direct.data(),unsigned(direct.size()));
                                assert(direct==again);
                                read(cut,direct.data(),512);
                                assert(std::equal(direct.begin(),direct.begin()+512,again.begin()+cut));
                                assert(prepared[2].closure && prepared[3].advance48==extended.pre);
                                auto tight=early;
                                assert(clock.sourceTick(46050-extended.pre-120,894,tight[2].tick)==Status::ok);
                                assert(select(tight,24)==Status::closureTooShort);
                                auto invalid=prepared;
                                invalid[2].tick=tight[2].tick;
                                assert(clock.prime(*plan,14,invalid,{0})==Status::closureTooShort);
                                assert(plan->planRevision()==13);
                                if (!touching) {
                                    assert(clock.stageHeld(change,13,14,400,prepared,1,4,1300)==Status::ok);

                                    read(0,again.data(),frame(400));
                                    assert(plan->apply(change)==Timeline::Switch::ok);
                                    read(frame(400),again.data()+frame(400),unsigned(again.size())-frame(400));
                                    const auto compare=frame(720);
                                    assert(!std::equal(again.begin()+compare,again.begin()+compare+512,direct.begin()+compare));
                                }
                                ClockMap slow;
                                assert(slow.prepare(hz,480,{{0,120},{840,60}})==Status::ok);
                                assert(clock.prime(*plan,15,prepared,{0})==Status::ok);
                                assert(slow.stageSelection(change,15,16,24,early,plan->routing(),1,1,
                                                           OSTF_VOICE_RECORDED,other)==Status::ok);
                                read(0,again.data(),first);
                                assert(plan->apply(change)==Timeline::Switch::ok);
                                read(first,again.data()+first,unsigned(again.size())-first);
                                assert(slow.prime(*plan,17,prepared,{0,740})==Status::ok);
                                read(0,direct.data(),unsigned(direct.size()));
                                assert(direct==again);
                                const auto scaled=[&](unsigned n){return int64_t(std::nearbyint(double(n)*hz/48000));};
                                assert(plan->prime(hz,18,{{first,0xc0,1,0},{at(240,samples[ma]),0x90,k,95},
                                    {frame(700),0xb0,24,k},{scaled(47400)-scaled(extended.pre),
                                    uint8_t(touching?0x90:0xb0),uint8_t(touching?k:22),uint8_t(touching?95:k)},
                                    {scaled(78000),0x80,k,0}},{0}));
                                read(0,direct.data(),unsigned(direct.size()));
                                assert(direct==again);
                                plan.reset();
                                replay->stop_processing(replay);replay->deactivate(replay);replay->destroy(replay);
                                ++cast[0][1].fricatives[1].begin48;
                                auto* different=loadCast(early,Recall::Issue::ok);
                                const auto mismatch=resources->check(different);
                                assert(mismatch.issue==Resources::Issue::mismatch && mismatch.channel==1 &&
                                       mismatch.program==1 && mismatch.row==1 && mismatch.field==OSTF_RESOURCE_RECORDING);
                                different->stop_processing(different);different->deactivate(different);different->destroy(different);
                                std::cout<<"PASS words switch "<<hz<<" Hz touching "<<touching
                                         <<" prefix ratio "<<ratio<<" seek, owner, window and tempo"<<std::endl;
                            }
                            if (touching) {
                                line[1].gates[0].start=1090;
                                assert(make().issue==Words::Issue::ok && !friction.bindFricative(1,begin,end));
                            }
                            std::cout<<"PASS words fricative "<<hz<<" Hz touching "<<touching<<" MIDI and seeks"<<std::endl;
                        }
                        const auto& changed=revised.slot();
                        assert(changed.recordings[0].packet==samples[ma].packet &&
                               changed.recordings[1].packet==samples[na].packet);
                        v=factory->create_plugin(factory,&host,desc->id);
                        assert(v && v->init(v));
                        assert(bank->prepare(v,1,&id,changed.lyrics.data(),changed.recordings.data(),4,&failed)==OSTF_LIVE_OK);
                        assert(!match->pin(v,1,0,OSTF_VOICE_RECORDED,&id));
                        parts[0][0]=changed;
                        assert(Recall::restore(v,&config,parts,revised.score(),prepared).issue==Recall::Issue::ok);
                        assert(v->activate(v,hz,1,8192) && v->start_processing(v));
                        plan=std::make_unique<Timeline>(v);
                        assert(plan->prime(hz,1,{{at(240,samples[ma]),0x90,k,95},
                            {at(930,samples[na]),0xb0,22,k},{frame(1200),0x80,k,0},
                            {at(1440,samples[na]),0x90,k,94},{at(1680,samples[na]),0x90,k,93},
                            {frame(1920),0x80,k,0}},{0}));
                        read(0,audio.data(),unsigned(audio.size()));
                        const auto before=std::min(at(810,samples[ma]),at(930,samples[na]));
                        assert(std::equal(audio.begin(),audio.begin()+before,ref.begin()) && audio!=ref);
                        assert(clock.prime(*plan,3,prepared,{0,930,995,1440,1680})==ClockMap::Result::ok);
                        for (unsigned j=0;j<ref.size();j+=97)
                            read(j,ref.data()+j,std::min(97u,unsigned(ref.size()-j)));
                        assert(audio==ref && lyrics->progress(v,1,&state) && state.next==4);
                        std::array<float,1024> excerpt{};
                        read(frame(995),excerpt.data(),excerpt.size());
                        assert(std::equal(excerpt.begin(),excerpt.end(),audio.begin()+frame(995)));
                        assert(std::any_of(excerpt.begin(),excerpt.end(),[](float x){return x!=0;}));
                        plan.reset();
                        v->stop_processing(v);v->deactivate(v);v->destroy(v);
                        const auto& voiced=stressed.slot();
                        assert(changed.stress.empty() && voiced.stress.size()==4);
                        assert(voiced.stress[0].kind==2 && voiced.stress[0].duration48==36750 &&
                               voiced.stress[1].kind==1 && voiced.stress[1].duration48==20250 &&
                               voiced.stress[2].kind==0);
                        v=factory->create_plugin(factory,&host,desc->id);
                        assert(v && v->init(v));
                        assert(bank->prepare(v,1,&id,voiced.lyrics.data(),voiced.recordings.data(),4,&failed)==OSTF_LIVE_OK);
                        assert(!match->pin(v,1,0,OSTF_VOICE_RECORDED,&id));
                        parts[0][0]=voiced;
                        assert(Recall::restore(v,&config,parts,stressed.score(),prepared).issue==Recall::Issue::ok);
                        const auto* stressApi=static_cast<const ostf_live_stress_t*>(v->get_extension(v,OSTF_LIVE_STRESS_V1));
                        const auto* accentApi=static_cast<const ostf_live_accent_t*>(v->get_extension(v,OSTF_LIVE_ACCENT_V1));
                        assert(stressApi && accentApi);
                        assert(stressApi->set(v,1,0,1,4,0,2000)==OSTF_LIVE_ARGUMENT);
                        assert(stressApi->set(v,1,0,1,1,0,1439)==OSTF_LIVE_ARGUMENT);
                        assert(accentApi->set(v,1,0,0,hz,0,hz/10,.4)==OSTF_LIVE_ARGUMENT);
                        assert(v->activate(v,hz,1,8192) && v->start_processing(v));
                        assert(stressApi->set(v,1,0,1,0,0,0)==OSTF_LIVE_ACTIVE);
                        plan=std::make_unique<Timeline>(v);
                        assert(clock.prime(*plan,4,prepared,{0,930,995,1440})==ClockMap::Result::ok);
                        read(0,ref.data(),unsigned(ref.size()));
                        assert(std::equal(ref.begin(),ref.begin()+frame(240)-1,audio.begin()));
                        auto ratio=[&](unsigned tick) {
                            double base=0,actual=0;
                            for (unsigned j=frame(tick);j<frame(tick)+1024;++j) {
                                base+=audio[j]*audio[j];
                                actual+=ref[j]*ref[j];
                            }
                            assert(base>0);
                            return std::sqrt(actual/base);
                        };
                        const auto strong=ratio(420),weak=ratio(1050);
                        assert(strong>1.04 && strong<1.07 && std::abs(weak-.94)<1.e-5);
                        assert(std::equal(ref.begin()+frame(1500),ref.end(),audio.begin()+frame(1500)));
                        read(frame(995),excerpt.data(),excerpt.size());
                        assert(std::equal(excerpt.begin(),excerpt.end(),ref.begin()+frame(995)));
                        assert(clock.prime(*plan,5,prepared,{0})==ClockMap::Result::ok);
                        for (unsigned j=0;j<audio.size();j+=97)
                            read(j,audio.data()+j,std::min(97u,unsigned(audio.size()-j)));
                        assert(ref==audio);
                        plan.reset();
                        v->stop_processing(v);v->deactivate(v);v->destroy(v);
                        std::cout<<"PASS words stress "<<hz<<" Hz primary "<<strong<<" unstressed "<<weak<<std::endl;
                        std::cout<<"PASS words revision "<<hz<<" Hz ma-na CC22 at tick 930 seek 995"<<std::endl;
                        std::cout<<"PASS words "<<hz<<" Hz unsplit ARPAbet stress 1/0, 4 syllables, 3 attacks, 3 seeks"<<std::endl;
                    }
                    std::cout<<"PASS CV recorded "<<hz<<" Hz TH SH N M vs kana, 2 seeks"<<std::endl;
                }
                using Mixed=ostf_example::RecordedPhrase;
                const auto ka=std::find(kana.begin(),kana.end(),"か");
                if (ka!=kana.end() && samples[ka-kana.begin()].key==key) {
                    const auto& initial=samples[ka-kana.begin()];
                    std::vector<Mixed::Note> notes={
                        {180,480,key,90,{"歌","か","ja-JP","",{}}},
                        {480,1200,key,105,word,true},
                        {1500,1800,key,98,{"い",{},"ja","",{}}}};
                    Mixed result;
                    auto build=[&](){return result.prepare(clock,1,notes,id,samples);};
                    assert(build().issue==Issue::applied);
                    assert(result.score().size()==6 && result.bindings().size()==4);
                    assert(result.bindings()[2].note==1 && result.bindings()[2].unit==1 &&
                           result.bindings()[2].approximation && !result.bindings()[3].approximation);
                    assert(result.slot().recordings[0].packet==initial.packet &&
                           result.slot().recordings[1].packet==samples[0].packet &&
                           result.slot().recordings[2].packet==samples[second].packet &&
                           result.slot().recordings[3].packet==samples[second].packet);
                    notes[1].allowApproximation=false;
                    auto refused=build();
                    assert(refused.issue==Issue::proposed && refused.note==1);
                    notes[1].allowApproximation=true;
                    notes[2].start=1201;
                    assert(build().issue==Issue::timing);
                    notes[2].start=1500;
                    notes[0].start=479;
                    assert(build().issue==Issue::timing);
                    notes[0].start=180;
                    notes[0].lyric.pronunciation="未対応";
                    assert(build().reading==ostf::singing::LyricIssue::unsupportedReading);
                    notes.clear();
                    Mixed kept(std::move(result));
                    assert(kept.notes()[1].lyric.symbols[1]=="AY" &&
                           !std::strcmp(kept.slot().lyrics[0].reading,"か") &&
                           !std::strcmp(kept.slot().lyrics[2].text,"sigh"));
                    const auto* mixed=factory->create_plugin(factory,&host,desc->id);
                    assert(mixed && mixed->init(mixed));
                    const auto& slot=kept.slot();
                    assert(bank->prepare(mixed,1,&id,slot.lyrics.data(),slot.recordings.data(),
                                         4,&failed)==OSTF_LIVE_OK);
                    assert(!match->pin(mixed,1,0,OSTF_VOICE_RECORDED,&id));
                    parts[0][0]=slot;
                    assert(Recall::restore(mixed,&config,parts,kept.score(),prepared).issue==Recall::Issue::ok);
                    assert(mixed->activate(mixed,hz,1,8192) && mixed->start_processing(mixed));
                    plan=std::make_unique<Timeline>(mixed);
                    const auto first=frame(180)-unsigned(std::nearbyint(double(initial.pre)*hz/48000));
                    const auto last=frame(1500)-unsigned(std::nearbyint(double(samples[second].pre)*hz/48000));
                    assert(plan->prime(hz,1,{{first,0x90,k,90},{attack,0x90,k,105},
                        {change,0xb0,22,k},{frame(1200),0x80,k,0},{last,0x90,k,98},
                        {frame(1800),0x80,k,0}},{0}));
                    expectedVoice.resize(frame(1950));
                    actual.resize(expectedVoice.size());
                    read(0,expectedVoice.data(),unsigned(expectedVoice.size()));
                    assert(clock.prime(*plan,2,prepared,{0,480,1000,1350,1500})==ClockMap::Result::ok);
                    for (unsigned at=0;at<actual.size();at+=127)
                        read(at,actual.data()+at,std::min(127u,unsigned(actual.size()-at)));
                    assert(actual==expectedVoice);
                    assert(lyrics->progress(mixed,1,&state) && state.next==4);
                    assert(std::all_of(actual.begin()+frame(1350),actual.begin()+last,
                                       [](float x){return x==0;}));
                    for (auto at:{1500,1350,1000,480}) {
                        std::array<float,1024> replay{};
                        read(frame(at),replay.data(),replay.size());
                        assert(std::equal(replay.begin(),replay.end(),expectedVoice.begin()+frame(at)));
                        assert(std::any_of(replay.begin(),replay.end(),[](float x){return x!=0;})==(at!=1350));
                    }
                    plan.reset();
                    mixed->stop_processing(mixed);
                    mixed->deactivate(mixed);
                    mixed->destroy(mixed);
                    if (!pitched.samples().empty()) {
                        auto score=kept.notes();
                        score[0].key=key-2;
                        score[1].key=key+2;
                        score[2].key=key-1;
                        score.push_back({2100,2400,key-2,100,{"か",{},"ja","",{}}});
                        Mixed line;
                        assert(line.prepare(clock,1,score,id,samples).issue==Issue::missing);
                        assert(line.prepare(clock,1,score,id,pitched.samples()).issue==Issue::applied);
                        auto* tuned=factory->create_plugin(factory,&host,desc->id);
                        assert(tuned && tuned->init(tuned) && api->select(tuned,&config));
                        const auto& base=line.slot();
                        assert(bank->prepare(tuned,1,&id,base.lyrics.data(),base.recordings.data(),5,&failed)==OSTF_LIVE_OK);
                        assert(!match->pin(tuned,1,0,OSTF_VOICE_RECORDED,&id));
                        parts[0][0]=base;
                        auto& synth=parts[0][1];
                        synth.lyrics=line.synthesisRows();
                        assert(synth.lyrics[0].gate_frames==15000 && synth.lyrics[1].gate_frames==30000 &&
                               synth.lyrics[2].gate_frames==15000 && synth.lyrics[3].gate_frames==22500);
                        synth.alternateSynth=&config;
                        assert(programs->prepare(tuned,1,synth.lyrics.data(),5,&config,nullptr,nullptr,&failed)==OSTF_LIVE_OK);
                        assert(!match->pin(tuned,1,1,OSTF_VOICE_SYNTH,&lead));
                        auto switches=line.score();
                        switches.insert(switches.begin()+2,{720,0xc0,1,0});
                        switches.insert(switches.end()-2,{1900,0xc0,0,0});
                        std::vector<ClockMap::Event> control;
                        assert(Recall::restore(tuned,&config,parts,line.score(),control).issue==Recall::Issue::ok);
                        assert(Recall::restore(tuned,&config,parts,switches,prepared).issue==Recall::Issue::ok);
                        assert(prepared[3].a==22 && prepared[3].b==key+2 &&
                               prepared[3].advance48==samples[second].pre && prepared[5].advance48==0);
                        assert(tuned->activate(tuned,hz,1,8192) && tuned->start_processing(tuned));
                        plan=std::make_unique<Timeline>(tuned);
                        std::vector<float> reference(frame(2550)),switched(reference.size());
                        assert(clock.prime(*plan,1,control,{0})==ClockMap::Result::ok);
                        read(0,reference.data(),unsigned(reference.size()));
                        assert(clock.prime(*plan,2,prepared,{0,480,1000,1500,2100})==ClockMap::Result::ok);
                        for (unsigned at=0;at<switched.size();at+=113)
                            read(at,switched.data()+at,std::min(113u,unsigned(switched.size()-at)));
                        assert(std::equal(reference.begin(),reference.begin()+frame(1350),switched.begin()));
                        assert(!std::equal(reference.begin()+frame(1500),reference.begin()+frame(1800),switched.begin()+frame(1500)));
                        assert(std::equal(reference.begin()+frame(2100),reference.end(),switched.begin()+frame(2100)));
                        assert(lyrics->progress(tuned,1,&state) && state.next==5);
                        for (auto tick:{2100,1500,1000,480}) {
                            std::array<float,2048> clip{};
                            read(frame(tick),clip.data(),clip.size());
                            assert(std::equal(clip.begin(),clip.end(),switched.begin()+frame(tick)));
                            assert(std::any_of(clip.begin(),clip.end(),[](float x){return x!=0;}));
                        }
                        plan.reset();
                        tuned->stop_processing(tuned);
                        tuned->deactivate(tuned);
                        tuned->destroy(tuned);
                        {
                            using Cast=ostf_example::RecordedCast;
                            using Samples=std::vector<ostf_live_recording_t>;
                            const auto& available=pitched.samples();
                            Samples left{available[0],available[3]},right{available[1],available[2]};
                            const ostf_live_identity_t guest{"fixture","1","partial","2"};
                            for (auto& row:right) {
                                row.identity=guest;
                                row.pre/=2;
                                row.overlap=0;
                            }
                            assert(right[0].pre!=available[1].pre);
                            Cast cast;
                            std::vector<Cast::Singer> singers={{1,id,&left},{3,guest,&right}};
                            std::vector<Cast::Note> assigned={{1,score[0]},{3,score[1]},{1,score[2]},{1,score[3]}};
                            assigned[2].note.start=1200;
                            auto bindCast=[&](){return cast.prepare(clock,singers,assigned);};
                            assert(bindCast().issue==Issue::applied);
                            assert(cast.bindings().size()==5 && cast.bindings()[2].channel==3 &&
                                   cast.bindings()[2].row==1 && cast.bindings()[2].unit==1 &&
                                   cast.bindings()[3].row==1 && cast.bindings()[3].channel==1);
                            assigned[1].channel=1;
                            auto bad=bindCast();
                            assert(bad.issue==Issue::missing && bad.note==1);
                            assigned[1].channel=3;
                            assigned[1].note.allowApproximation=false;
                            assert(bindCast().issue==Issue::proposed);
                            assigned[1].note.allowApproximation=true;
                            assigned[0].note.start=479;
                            assert(bindCast().issue==Issue::timing);
                            assigned[0].note.start=180;
                            assigned[2].note.start=1201;
                            assert(bindCast().issue==Issue::timing);
                            assigned[2].note.start=1200;
                            singers[1].channel=1;
                            assert(bindCast().issue==Issue::argument);
                            assigned.clear();
                            Cast chosen(std::move(cast));
                            assert(chosen.source(1).lyric.symbols.front()=="S");
                            auto* duet=factory->create_plugin(factory,&host,desc->id);
                            assert(duet && duet->init(duet));
                            for (unsigned ch:{1,3}) {
                                const auto& slot=chosen.parts()[ch-1][0];
                                const auto* who=ch==1?&id:&guest;
                                assert(slot.lyrics.size()==(ch==1?3:2));
                                assert(bank->prepare(duet,ch,who,slot.lyrics.data(),slot.recordings.data(),
                                                     uint32_t(slot.lyrics.size()),&failed)==OSTF_LIVE_OK);
                                assert(!match->pin(duet,ch,0,OSTF_VOICE_RECORDED,who));
                            }
                            assert(Recall::restore(duet,&config,chosen.parts(),chosen.score(),prepared).issue==Recall::Issue::ok);
                            assert(prepared.size()==9 && prepared[1].advance48==right[0].pre &&
                                   prepared[2].advance48==right[0].pre && prepared[3].advance48==right[1].pre &&
                                   prepared[4].advance48==left[1].pre && prepared[5].advance48==left[1].pre);
                            assert(duet->activate(duet,hz,1,8192) && duet->start_processing(duet));
                            plan=std::make_unique<Timeline>(duet);
                            auto at=[&](unsigned tick,const auto& row) {
                                return frame(tick)-unsigned(std::nearbyint(double(row.pre)*hz/48000));
                            };
                            const auto kaKey=uint8_t(key-2),saKey=uint8_t(key+2),iKey=uint8_t(key-1);
                            assert(plan->prime(hz,1,{
                                {at(180,left[0]),0x90,kaKey,90},
                                {at(480,right[0]),0x80,kaKey,0},{at(480,right[0]),0x92,saKey,105},
                                {at(1000,right[1]),0xb2,22,saKey},
                                {at(1200,left[1]),0x82,saKey,0},{at(1200,left[1]),0x90,iKey,98},
                                {frame(1800),0x80,iKey,0},{at(2100,left[0]),0x90,kaKey,100},
                                {frame(2400),0x80,kaKey,0}},{0}));
                            read(0,reference.data(),unsigned(reference.size()));
                            assert(clock.prime(*plan,2,prepared,{0,480,1000,1200,1950,2100})==ClockMap::Result::ok);
                            for (unsigned at=0;at<switched.size();at+=97)
                                read(at,switched.data()+at,std::min(97u,unsigned(switched.size()-at)));
                            assert(switched==reference);
                            assert(lyrics->progress(duet,1,&state) && state.next==3);
                            assert(lyrics->progress(duet,3,&state) && state.next==2);
                            for (auto tick:{2100,1950,1200,1000,480}) {
                                std::array<float,1024> clip{};
                                read(frame(tick),clip.data(),clip.size());
                                assert(std::equal(clip.begin(),clip.end(),reference.begin()+frame(tick)));
                                assert(std::any_of(clip.begin(),clip.end(),[](float x){return x!=0;})==(tick!=1950));
                            }
                            plan.reset();
                            duet->stop_processing(duet);
                            duet->deactivate(duet);
                            duet->destroy(duet);
                            // Independent channels. The upper part starts second but is
                            // supplied first. Both target tick 1000 with different pickups.
                            singers[1].channel=3;
                            std::vector<Cast::Note> overlap={{3,score[1]},{1,score[0]},
                                                            {1,score[2]},{1,score[3]}};
                            overlap[1].note.end=1000;
                            overlap[2].note.start=1000;
                            Cast ensemble;
                            const auto buildVoices=[&](){return ensemble.prepareEnsemble(clock,singers,overlap);};
                            assert(buildVoices().issue==Issue::applied);
                            assert(ensemble.bindings().size()==5 && ensemble.bindings()[0].channel==3 &&
                                   ensemble.bindings()[1].note==0 && ensemble.bindings()[1].unit==1 &&
                                   ensemble.bindings()[3].row==1 && ensemble.bindings()[3].note==2);
                            overlap[2].note.start=999;
                            auto rejected=buildVoices();
                            assert(rejected.issue==Issue::timing && rejected.note==2);
                            overlap[2].note.start=1000;
                            overlap[0].note.allowApproximation=false;
                            rejected=buildVoices();
                            assert(rejected.issue==Issue::proposed && rejected.note==0);
                            overlap.clear();
                            Cast ensembleMoved(std::move(ensemble));
                            assert(ensembleMoved.source(0).lyric.symbols.front()=="S" &&
                                   ensembleMoved.source(1).lyric.text=="歌" && ensembleMoved.source(2).start==1000);
                            auto* voices=factory->create_plugin(factory,&host,desc->id);
                            assert(voices && voices->init(voices));
                            const auto* mode=static_cast<const ostf_live_polyphony_t*>(
                                voices->get_extension(voices,OSTF_LIVE_POLYPHONY_V1));
                            assert(mode && mode->enable(voices,true));
                            for (unsigned ch:{1,3}) {
                                const auto& slot=ensembleMoved.parts()[ch-1][0];
                                const auto* who=ch==1?&id:&guest;
                                assert(bank->prepare(voices,ch,who,slot.lyrics.data(),slot.recordings.data(),
                                                     uint32_t(slot.lyrics.size()),&failed)==OSTF_LIVE_OK);
                                assert(!match->pin(voices,ch,0,OSTF_VOICE_RECORDED,who));
                            }
                            using Resources=ostf_example::LiveResources;
                            using Status=ClockMap::Result;
                            auto roster=ensembleMoved.parts();
                            auto& replacement=roster[0][1];
                            replacement=roster[0][0];
                            const ostf_live_identity_t newId{"ensemble-test","1","shorter","1"};
                            for (auto& packet:replacement.recordings) packet.identity=newId;
                            auto& shorter=replacement.recordings[1];
                            shorter.pre/=2;
                            shorter.overlap=0;
                            replacement.lyrics[1].pickup=int32_t(shorter.pre);
                            assert(shorter.pre<left[1].pre);
                            assert(!programs->prepare(voices,1,replacement.lyrics.data(),3,nullptr,&newId,
                                                      replacement.recordings.data(),&failed));
                            assert(!match->pin(voices,1,1,OSTF_VOICE_RECORDED,&newId));
                            assert(Recall::restore(voices,&config,roster,ensembleMoved.score(),
                                                   prepared).issue==Recall::Issue::ok);
                            auto request=ensembleMoved.score();
                            request.insert(request.begin()+2,{700,0xc0,1,0});
                            const auto release=std::find_if(request.begin(),request.end(),
                                [](const auto& e){return e.linked();});
                            assert(release!=request.end() && release->pickupChannel==1 && release->pickupKey==iKey);
                            const auto pos=size_t(release-request.begin());
                            auto wrong=request;
                            wrong[pos].pickupKey=saKey;
                            std::vector<ClockMap::Event> restored;
                            assert(Recall::restore(voices,&config,roster,wrong,restored).issue==Recall::Issue::lyric);
                            assert(restored.empty());
                            assert(Recall::restore(voices,&config,roster,request,restored).issue==Recall::Issue::ok);
                            assert(restored[pos].advance48==shorter.pre && restored[pos+1].advance48==shorter.pre);
                            assert(voices->activate(voices,hz,1,8192) && voices->start_processing(voices));
                            Resources::Reference pinned;
                            assert(Resources::capture(pinned,voices,32u<<20).issue==Resources::Issue::ok);
                            plan=std::make_unique<Timeline>(voices,pinned);
                            assert(plan->prime(hz,1,{{at(180,left[0]),0x90,kaKey,90},
                                {at(1000,left[1]),0x80,kaKey,0},{at(1000,left[1]),0x90,iKey,98},
                                {frame(1800),0x80,iKey,0},{at(2100,left[0]),0x90,kaKey,100},
                                {frame(2400),0x80,kaKey,0}},{0}));
                            read(0,reference.data(),unsigned(reference.size()));
                            assert(plan->prime(hz,2,{{at(480,right[0]),0x92,saKey,105},
                                {at(1000,right[1]),0xb2,22,saKey},{frame(1200),0x82,saKey,0}},{0}));
                            read(0,switched.data(),unsigned(switched.size()));
                            unsigned concurrent=0;
                            for (size_t j=0;j<reference.size();++j) {
                                if (reference[j]!=0 && switched[j]!=0) ++concurrent;
                                reference[j]=std::clamp(reference[j]+switched[j],-1.f,1.f);
                            }
                            assert(concurrent>hz/10);
                            assert(clock.prime(*plan,3,prepared,{0,700,1000,1350,1950,2100})==ClockMap::Result::ok);
                            for (unsigned j=0;j<switched.size();j+=127)
                                read(j,switched.data()+j,std::min(127u,unsigned(switched.size()-j)));
                            assert(switched==reference);
                            assert(lyrics->progress(voices,1,&state) && state.next==3);
                            assert(lyrics->progress(voices,3,&state) && state.next==2);
                            for (auto tick:{2100,1950,1350,1000,700}) {
                                std::array<float,1024> clip{};
                                read(frame(tick),clip.data(),clip.size());
                                assert(std::equal(clip.begin(),clip.end(),reference.begin()+frame(tick)));
                            }
                            ClockMap parallel(ClockMap::Order::perChannel);
                            assert(parallel.prepare(hz,480,{{0,120},{840,80}})==Status::ok);
                            Timeline::Edit change;
                            auto replace=[&](const auto& rows){
                                return parallel.stageSelection(change,3,4,700,rows,plan->routing(),
                                                               1,1,OSTF_VOICE_RECORDED,newId);
                            };
                            assert(replace(wrong)==Status::lyric);
                            wrong=request;
                            wrong[pos].pickupChannel=3;
                            assert(replace(wrong)==Status::lyric);
                            wrong=request;
                            wrong[pos].a=saKey;
                            assert(replace(wrong)==Status::lyric);
                            wrong=request;
                            wrong[pos].pickupChannel=wrong[pos].pickupKey=0;
                            assert(replace(wrong)==Status::unavailable);
                            auto stale=restored;
                            stale[pos].advance48=left[1].pre;
                            assert(parallel.prime(*plan,4,stale,{0})==Status::lyric && plan->planRevision()==3);
                            assert(replace(request)==Status::ok);
                            read(0,switched.data(),frame(700));
                            assert(plan->apply(change)==Timeline::Switch::ok);
                            read(frame(700),switched.data()+frame(700),unsigned(switched.size())-frame(700));
                            assert(!std::equal(switched.begin(),switched.end(),reference.begin()));
                            assert(parallel.prime(*plan,5,restored,{0,1000})==Status::ok);
                            read(0,reference.data(),unsigned(reference.size()));
                            assert(switched==reference);
                            read(frame(1000),reference.data(),1024);
                            assert(std::equal(reference.begin(),reference.begin()+1024,switched.begin()+frame(1000)));
                            // Independently place the old key-up and new key-down at one frame.
                            const auto joined=at(1000,shorter);
                            std::vector<Timeline::Midi> manual={
                                {at(180,left[0]),0x90,kaKey,90},{at(480,right[0]),0x92,saKey,105},
                                {frame(700),0xc0,1,0},{joined,0x80,kaKey,0},{joined,0x90,iKey,98},
                                {at(1000,right[1]),0xb2,22,saKey},{frame(1200),0x82,saKey,0},
                                {frame(1800),0x80,iKey,0},{at(2100,left[0]),0x90,kaKey,100},
                                {frame(2400),0x80,kaKey,0}};
                            std::stable_sort(manual.begin(),manual.end(),[](auto a,auto b){return a.frame<b.frame;});
                            assert(plan->prime(hz,6,manual,{0}));
                            read(0,reference.data(),unsigned(reference.size()));
                            assert(reference==switched);
                            std::cout<<"PASS linked "<<hz<<" Hz pickup "<<left[1].pre<<" to "<<shorter.pre
                                     <<", switch, restore, MIDI, seek and refusals"<<std::endl;
                            plan.reset();
                            voices->stop_processing(voices);voices->deactivate(voices);voices->destroy(voices);
                            // A recorded attack takes lane zero from a synthetic chord.
                            // The switch back must not redirect the held CC22 or
                            // change the singer identity displaced by the last note.
                            {
                                auto* full=factory->create_plugin(factory,&host,desc->id);
                                assert(full && full->init(full) && api->select(full,&config));
                                const auto* take=static_cast<const ostf_live_replacement_t*>(
                                    full->get_extension(full,OSTF_LIVE_REPLACEMENT_V1));
                                assert(take && mode->enable(full,true) && take->enable(full,true));
                                Recall::Parts castParts{};
                                for (unsigned j:{0,1}) {
                                    auto& slot=castParts[0][j];
                                    slot.lyrics.assign(2,roster[0][j].lyrics[1]);
                                    slot.recordings.assign(2,roster[0][j].recordings[1]);
                                    const auto* identity=j?&newId:&id;
                                    if (j) assert(!programs->prepare(full,1,slot.lyrics.data(),2,nullptr,
                                        identity,slot.recordings.data(),&failed));
                                    else assert(!bank->prepare(full,1,identity,slot.lyrics.data(),
                                        slot.recordings.data(),2,&failed));
                                    assert(!match->pin(full,1,j,OSTF_VOICE_RECORDED,identity));
                                }
                                assert(!match->pin(full,2,0,OSTF_VOICE_SYNTH,&lead));
                                std::vector<ClockMap::Event> raw,ready,basePlan;
                                std::vector<Timeline::Midi> direct;
                                for (uint8_t n=50;n<66;++n) {
                                    castParts[1][0].lyrics.push_back({n,"bed",nullptr,"ja",nullptr,"a",-1,0,0});
                                    raw.push_back({0,0x91,n,8});
                                    direct.push_back({0,0x91,n,8});
                                }
                                castParts[1][0].lyrics.push_back({75,"last",nullptr,"ja",nullptr,"a",-1,0,0});
                                raw.insert(raw.end(),{{180,0xc0,1,0},{480,0x90,iKey,96},{600,0x81,50,0},
                                    {700,0xc0,0,0},{1000,0xb0,22,iKey},{1500,0x91,75,80},
                                    {1650,0x80,iKey,0},{1800,0xb1,120,0}});
                                auto baseRows=raw;
                                baseRows[16].a=0;
                                assert(Recall::restore(full,&config,castParts,baseRows,basePlan).issue==Recall::Issue::ok);
                                assert(basePlan[21].displaced==iKey+1 && basePlan[21].displacedProgram==0);
                                raw[21].displaced=uint16_t(iKey+1);
                                assert(Recall::restore(full,&config,castParts,raw,ready).issue==Recall::Issue::lyric);
                                assert(ready.empty());
                                raw[21].displacedProgram=1;
                                assert(Recall::restore(full,&config,castParts,raw,ready).issue==Recall::Issue::ok);
                                assert(ready[17].displaced==179 && ready[17].displacedProgram==0 &&
                                       ready[17].advance48==shorter.pre && ready[20].advance48==shorter.pre);
                                assert(full->activate(full,hz,1,8192) && full->start_processing(full));
                                Resources::Reference snapshot;
                                assert(Resources::capture(snapshot,full,32u<<20).issue==Resources::Issue::ok);
                                plan=std::make_unique<Timeline>(full,snapshot);
                                direct.insert(direct.end(),{{frame(180),0xc0,1,0},{at(480,shorter),0x90,iKey,96},
                                    {frame(600),0x81,50,0},{frame(700),0xc0,0,0},{at(1000,shorter),0xb0,22,iKey},
                                    {frame(1500),0x91,75,80},{frame(1650),0x80,iKey,0},{frame(1800),0xb1,120,0}});
                                assert(plan->prime(hz,1,direct,{0}));
                                read(0,reference.data(),unsigned(reference.size()));
                                assert(lyrics->progress(full,1,&state) && state.next==2);
                                auto wrongSinger=ready;
                                wrongSinger[21].displacedProgram=0;
                                assert(clock.prime(*plan,2,wrongSinger,{0})==Status::lyric);
                                assert(clock.prime(*plan,2,basePlan,{0})==Status::ok);
                                read(0,switched.data(),unsigned(switched.size()));
                                assert(!std::equal(switched.begin()+frame(800),switched.begin()+frame(1400),
                                                   reference.begin()+frame(800)));
                                assert(clock.prime(*plan,3,basePlan,{0})==Status::ok);
                                Timeline::Edit edit;
                                auto select=[&](){return clock.stageSelection(edit,3,4,180,raw,
                                    plan->routing(),1,1,OSTF_VOICE_RECORDED,newId);};
                                raw[21].displacedProgram=0;
                                assert(select()==Status::lyric);
                                raw[21].displacedProgram=1;
                                assert(select()==Status::ok);
                                read(0,switched.data(),frame(180));
                                assert(plan->apply(edit)==Timeline::Switch::ok);
                                read(frame(180),switched.data()+frame(180),unsigned(switched.size())-frame(180));
                                assert(switched==reference);
                                assert(clock.prime(*plan,5,ready,{0,450,700,1050,1550})==Status::ok);
                                for (unsigned tick:{1550,1050,700,450}) {
                                    std::array<float,1024> clip{};
                                    read(frame(tick),clip.data(),clip.size());
                                    assert(std::equal(clip.begin(),clip.end(),reference.begin()+frame(tick)));
                                }
                                plan.reset();
                                full->stop_processing(full);full->deactivate(full);full->destroy(full);
                                std::cout<<"PASS recorded takeover "<<hz<<" CC22, two replacements, switch and seek"<<std::endl;
                            }
                            std::cout<<"PASS ensemble "<<hz<<" Hz overlapping frames "<<concurrent
                                     <<", separate PCM sum, 5 seeks and rollback"<<std::endl;
                            std::cout<<"PASS cast "<<hz<<" Hz 2 partial banks, pickup "<<right[0].pre
                                     <<" return "<<left[1].pre<<", 5 seeks"<<std::endl;
                        }
                        std::cout<<"PASS pitched bank "<<hz<<" Hz recorded/synth/recorded, 3 keys, 4 seeks"<<std::endl;
                    }
                    std::cout<<"PASS mixed phrase "<<hz<<" Hz ja/en/ja, legato, rest, 4 seeks"<<std::endl;
                }
                std::cout<<"PASS recorded glide "<<hz<<" Hz s+AY, advances "<<samples[0].pre
                         <<"/"<<samples[second].pre<<", 2 seeks"<<std::endl;
            }
        }
        if (recordedSpectrum) {
            const auto* direct=static_cast<const ostf_live_spectrum_t*>(ext(OSTF_LIVE_SPECTRUM_V1));
            const auto* apiSpectrum=static_cast<const ostf_live_spectrum_t*>(
                ext(tracking?OSTF_LIVE_SPECTRUM_V3:OSTF_LIVE_SPECTRUM_V2));
            auto applyVibrato=[&](unsigned ch,unsigned hz) {
                if (!tracking) return;
                using namespace ostf::singing;
                const auto* pitch=static_cast<const ostf_live_pitch_t*>(ext(OSTF_LIVE_PITCH_V1));
                VocalPitchCurve vibrato;
                assert(pitch && preparePitchGestures(vibrato,hz,0,hz,
                    {{PitchGesture::Kind::vibrato,0,hz,ch==1?.85:.65}})==GestureIssue::ok);
                std::vector<ostf_live_point_t> points;
                for (const auto& pt:vibrato.points) points.push_back({pt.frame,pt.cents});
                for (unsigned i=0;i<count;++i)
                    assert(pitch->set(p,ch,0,i,hz,0,hz,true,points.data(),uint32_t(points.size()))==OSTF_LIVE_OK);
            };
            assert(direct);
            assert(apiSpectrum);
            for (unsigned i=0;i<count;++i)
                assert(apiSpectrum->set(p,1,0,i,true)==OSTF_LIVE_OK);
            for (unsigned hz:{44100,48000,96000}) {
                applyVibrato(1,hz);
                assert(p->activate(p,hz,1,1024) && p->start_processing(p));
                unsigned rendered=0;
                for (unsigned i=0;i<count;++i) {
                    const auto prefix=unsigned((uint64_t(samples[i].vowel)*hz+47999)/48000);
                    const auto until=prefix+(tracking?hz/3:hz/10);
                    std::vector<float> audio(until);
                    for (unsigned j=0;j<until;j+=257) {
                        input.events.clear();
                        if (!j) input.add(0,0x90,uint8_t(samples[i].key),109);
                        if (prefix>=j && prefix<j+257) input.add(prefix-j,0xe0,127,127);
                        assert(process(audio.data()+j,std::min(257u,until-j))==CLAP_PROCESS_CONTINUE);
                    }
                    rendered+=until;
                    assert(std::all_of(audio.begin(),audio.end(),[](float x){return std::isfinite(x);}));
                    assert(std::any_of(audio.begin()+prefix,audio.end(),[](float x){return std::abs(x)>.001f;}));
                    ostf_live_checkpoint_t snap{};
                    assert(seek->capture(p,0,17,rendered,&snap));
                    std::array<float,512> a{},b{};
                    input.events.clear();
                    input.add(9,0xe0,0,64);
                    assert(process(a.data(),512)==CLAP_PROCESS_CONTINUE);
                    assert(seek->restore(p,&snap,17,rendered));
                    assert(process(b.data(),113)==CLAP_PROCESS_CONTINUE);
                    input.events.clear();
                    assert(process(b.data()+113,399)==CLAP_PROCESS_CONTINUE);
                    assert(a==b);
                    rendered+=512;
                }
                ostf_live_progress_t status{};
                assert(lyrics->progress(p,1,&status) && status.next==count);
                p->stop_processing(p);p->deactivate(p);
                std::cout<<"PASS spectral bank "<<hz<<" Hz "<<count<<" units, bend and exact seek\n";
            }
            // Real rows, two independent channels. Bends use the same absolute
            // frame grid for both host block sizes, including partial blocks.
            assert(bank->prepare(p,2,&id,units.data(),samples.data(),count,&failed)==OSTF_LIVE_OK);
            for (unsigned i=0;i<count;++i)
                assert(apiSpectrum->set(p,2,0,i,true)==OSTF_LIVE_OK);
            for (unsigned hz:{44100,48000,96000}) {
                applyVibrato(1,hz);applyVibrato(2,hz);
                const unsigned length=count*hz;
                auto phrase=[&](unsigned width,bool cached) {
                    assert(p->activate(p,hz,1,1024) && p->start_processing(p));
                    std::vector<float> pcm(length);
                    std::vector<double> times;
                    times.reserve(length/width+1);
                    using Clock=std::chrono::steady_clock;
                    unsigned peakBlock=0;
                    double peak=0;
                    for (unsigned i=0;i<length;i+=width) {
                        const unsigned size=std::min(width,length-i);
                        input.events.clear();
                        for (unsigned n=i;n<i+size;++n) {
                            if (n%hz==0) {
                                const auto key=uint8_t(samples[n/hz].key);
                                input.add(n-i,0x90,key,87);
                                input.add(n-i,0x91,key,77);
                            }
                            if (n%256==0) {
                                const auto bend=int(std::lround(38*std::sin(6.283185307179586*5.4*n/hz)));
                                input.add(n-i,0xe0,0,uint8_t(64+bend));
                                input.add(n-i,0xe1,0,uint8_t(44-bend));
                            }
                        }
                        const auto start=Clock::now();
                        const auto status=process(pcm.data()+i,size);
                        const double us=std::chrono::duration<double,std::micro>(Clock::now()-start).count();
                        assert(status==CLAP_PROCESS_CONTINUE);
                        if (size==width) {
                            times.push_back(us);
                            if (us>peak) {peak=us;peakBlock=i;}
                        }
                    }
                    for (unsigned ch:{1,2}) {
                        ostf_live_progress_t cursor{};
                        assert(lyrics->progress(p,ch,&cursor) && cursor.next==count);
                    }
                    p->stop_processing(p);p->deactivate(p);
                    assert(std::all_of(pcm.begin(),pcm.end(),[](float x){return std::isfinite(x);}));
                    for (unsigned i=0;i<count;++i)
                        assert(std::any_of(pcm.begin()+i*hz,pcm.begin()+(i+1)*hz,[](float x){return std::abs(x)>.001f;}));
                    std::sort(times.begin(),times.end());
                    std::cout<<"PASS spectral phrase "<<(cached?(tracking?"tracking ":"cached "):"direct ")<<hz<<" Hz "<<count<<" s, two voices "
                             <<times.size()<<" x "<<width<<" us median "<<times[times.size()/2]
                             <<" p99 "<<times[times.size()*99/100]<<" max "<<peak<<" at "<<peakBlock
                             <<" over budget "<<times.end()-std::upper_bound(times.begin(),times.end(),width*1.e6/hz)<<"\n";
                    return pcm;
                };
                auto bind=[&](const ostf_live_spectrum_t* mode) {
                    for (unsigned ch:{1,2}) for (unsigned i=0;i<count;++i)
                        assert(mode->set(p,ch,0,i,true)==OSTF_LIVE_OK);
                };
                bind(direct);
                const auto reference=phrase(256,false);
                bind(apiSpectrum);
                const auto whole=phrase(256,true);
                assert(whole==phrase(113,true));
                double power=0,error=0,peak=0;
                for (unsigned i=0;i<length;++i) {
                    const double delta=double(whole[i])-reference[i];
                    power+=double(reference[i])*reference[i];
                    error+=delta*delta;
                    peak=std::max(peak,std::abs(delta));
                }
                std::cout<<"PASS spectral comparison "<<hz<<" relative RMS "<<std::sqrt(error/power)
                         <<" absolute peak "<<peak<<std::endl;
                assert(power>0 && error<.0001*power && peak<.05);
            }
            p->destroy(p);entry->deinit();FreeLibrary(dll);
            return 0;
        }
        local[0]='L';
        assert(!match->check(p,1,0,OSTF_VOICE_RECORDED,&saved));
        assert(match->check(p,1,0,OSTF_VOICE_SYNTH,&saved)==OSTF_VOICE_KIND);
        local[0]='l';
        auto& last=samples.back();
        const auto valid=last;
        for (int i=0;i<10;++i) {
            last=valid;
            uint32_t why=OSTF_RECORDING_IDENTITY;
            if (i==0) last.identity.singer="other";
            if (i==1) last.identity.singer_version="2";
            if (i==2) last.identity.bank="other";
            if (i==3) last.identity.bank_version="2";
            if (i==4) {last.language="es";why=OSTF_LIVE_LANGUAGE;}
            if (i==5) {last.nucleus="?";why=OSTF_RECORDING_PHONE;}
            if (i==6) {++last.key;why=OSTF_LIVE_KEY;}
            if (i==7) {last.packet=nullptr;why=OSTF_LIVE_MISSING;}
            if (i==8) {--last.bytes;why=OSTF_RECORDING_PACKET;}
            if (i==9) {last.pre=last.vowel+1;why=OSTF_RECORDING_PACKET;}
            assert(prepare()==why && failed==count-1);
        }
        last=valid;
        for (unsigned i=0;i<count;++i) assert(lyrics->pickup(p,1,i)==samples[i].pre);
        // Bind the same sequence to a synthesized base and recorded program.
        const ostf_live_vowel_t vowels[]={rows[0],rows[1],rows[2],rows[3],rows[4],
                                          {"\xc9\xaf",{350,1250,2350}}};
        config.rows=vowels;
        config.count=6;
        assert(api->select(p,&config));
        auto synthetic=units;
        for (auto& u:synthetic) u.gate_frames=12000;
        assert(lyrics->prepare(p,1,synthetic.data(),count,&failed)==OSTF_LIVE_OK);
        const auto bind=[&](){return programs->prepare(p,1,units.data(),count,nullptr,&id,samples.data(),&failed);};
        assert(bind()==OSTF_LIVE_OK);
        const auto* air=static_cast<const ostf_live_program_breaths_t*>(ext(OSTF_LIVE_PROGRAM_BREATHS_V1));
        const bool testAir=recallTracking || std::string(argv[2])=="--recordings-air";
        std::vector<uint8_t> packet(24+3840*2);
        if (testAir) {
            assert(std::cin.read(reinterpret_cast<char*>(packet.data()),packet.size()));
            assert(air && air->bind(p,1,1,packet.data(),uint32_t(packet.size()),nullptr,0));
        }
        last.identity.bank="missing";
        assert(bind()==OSTF_RECORDING_IDENTITY && failed==count-1);
        last=valid;
        for (unsigned i=0;i<count;++i) assert(programs->pickup(p,1,i)==samples[i].pre);
        assert(!match->pin(p,1,0,OSTF_VOICE_SYNTH,&lead));
        assert(!match->pin(p,1,1,OSTF_VOICE_RECORDED,&id));
        // Reload into a new instance. The host owns the score and resolves
        // external banks from the pins. Do not copy runtime cursors or packets.
        const auto renderProgram=[&](const clap_plugin_t* target,unsigned hz,unsigned program,
                                     StateBytes* saving) {
            assert(target->activate(target,hz,1,8192));
            if (saving) {
                assert(stateOf(target)->save(target,&saving->out));
                assert(!stateOf(target)->load(target,&saving->in));
            }
            assert(target->start_processing(target));
            input.events.clear();
            input.add(0,0xc0,uint8_t(program),0);
            input.add(37,0x90,uint8_t(samples[0].key),112);
            std::vector<float> pcm(8192);
            auto* dst=pcm.data();
            output.data32=&dst;
            block.frames_count=8192;
            assert(target->process(target,&block)==CLAP_PROCESS_CONTINUE);
            target->stop_processing(target);
            target->deactivate(target);
            assert(std::any_of(pcm.begin(),pcm.end(),[](float x){return x!=0;}));
            return pcm;
        };
        StateBytes snapshot;
        const auto original=renderProgram(p,48000,1,&snapshot);
        assert(snapshot.bytes.size()<128);
        const auto* fresh=factory->create_plugin(factory,&host,desc->id);
        assert(fresh && fresh->init(fresh));
        assert(stateOf(fresh)->load(fresh,&snapshot.in));
        StateBytes again;
        assert(stateOf(fresh)->save(fresh,&again.out) && again.bytes==snapshot.bytes);
        const auto* required=static_cast<const ostf_live_voice_requirements_t*>(
            fresh->get_extension(fresh,OSTF_LIVE_VOICE_REQUIREMENTS_V1));
        ostf_live_identity_t base{},rec{},unused{};
        assert(required && required->read(fresh,1,0,&base)==OSTF_VOICE_SYNTH);
        assert(required->read(fresh,1,1,&rec)==OSTF_VOICE_RECORDED);
        assert(!required->read(fresh,2,0,&unused) && !unused.bank);
        assert(required->read(fresh,0,0,&unused)==UINT32_MAX);
        assert(!fresh->activate(fresh,48000,1,8192));
        const auto* newApi=static_cast<const ostf_live_formants_t*>(fresh->get_extension(fresh,OSTF_LIVE_FORMANTS_V1));
        const auto* newLyrics=static_cast<const ostf_live_lyrics_t*>(fresh->get_extension(fresh,OSTF_LIVE_LYRICS_V1));
        const auto* newPrograms=static_cast<const ostf_live_programs_t*>(fresh->get_extension(fresh,OSTF_LIVE_PROGRAMS_V1));
        assert(!std::strcmp(base.singer,config.singer) && newApi->select(fresh,&config));
        assert(newLyrics->prepare(fresh,1,synthetic.data(),count,&failed)==OSTF_LIVE_OK);
        assert(!fresh->activate(fresh,48000,1,8192)); // recorded program still missing
        assert(newPrograms->prepare(fresh,1,units.data(),count,nullptr,&rec,samples.data(),&failed)==OSTF_LIVE_OK);
        auto wrongVersion=config;
        wrongVersion.bank_version="2";
        assert(newApi->select(fresh,&wrongVersion) && !fresh->activate(fresh,48000,1,8192));
        assert(newApi->select(fresh,&config));
        for (unsigned hz:{44100,48000,96000}) {
            for (unsigned program:{0u,1u}) {
                const auto before=hz==48000 && program?original:renderProgram(p,hz,program,nullptr);
                assert(renderProgram(fresh,hz,program,nullptr)==before);
            }
            std::cout<<"PASS reload "<<hz<<" Hz synth and recorded 8192 exact samples\n";
        }
        fresh->destroy(fresh);
        if (testAir && count>=2 && count<=16) {
            using Recall=ostf_example::LiveRecall;
            using Tempo=ostf_example::LiveTempo;
            using Timeline=ostf_example::LiveTimeline;
            Recall::Parts parts{};
            parts[0][0].lyrics=synthetic;
            auto& alt=parts[0][1];
            alt.lyrics=units;
            alt.recordings=samples;
            alt.inhale={packet.data(),uint32_t(packet.size())};
            // The host owns this score independently of the saved pin table.
            // Inhale spans a tempo step, then alternate recorded and synthetic.
            std::vector<Tempo::Event> score={{0,0xc0,1,0},{72,0xb0,20,110,0,120}};
            std::vector<Tempo::Event> reference=score;
            uint64_t tick=144,second=0,first=0;
            for (unsigned k=0;k<count;++k) {
                const bool useBank=k%2==0;
                const auto lead48=useBank?samples[k].pre:lyrics->pickup(p,1,k);
                if (k) score.push_back({tick,0xc0,uint8_t(useBank),0});
                tick+=32+(lead48+74)/75; // 80 BPM, 480 PPQ, 75 source frames/tick
                if (!k) first=tick;
                if (k==1) second=tick;
                const auto key=uint8_t(units[k].key);
                score.push_back({tick,0x90,key,111});
                score.push_back({tick+20,0xe0,0,68});
                score.push_back({tick+44,0xb0,11,95});
                score.push_back({tick+84,0xe0,0,64});
                score.push_back({tick+112,0x80,key,0});
                score.push_back({tick+136,0xb0,11,127});
                for (size_t j=reference.size();j<score.size();++j) {
                    auto e=score[j];
                    if (e.status==0x90) e.advance48=lead48;
                    reference.push_back(e);
                }
                tick+=200;
            }
            std::vector<Tempo::Event> prepared={{0,0xb0,11,7}};
            auto candidate=[&](const auto& events,Recall::Issue expectedIssue) -> const clap_plugin_t* {
                const auto* plugin=factory->create_plugin(factory,&host,desc->id);
                assert(plugin && plugin->init(plugin));
                snapshot.pos=0;
                assert(stateOf(plugin)->load(plugin,&snapshot.in));
                const auto r=Recall::restore(plugin,&config,parts,events,prepared);
                if (r.issue!=expectedIssue)
                    std::cerr<<"REJECT recall "<<unsigned(r.issue)<<" expected "<<unsigned(expectedIssue)
                             <<" channel "<<r.channel<<" program "<<r.program<<" row "<<r.row
                             <<" detail "<<r.detail<<" rows "<<count<<" events "<<events.size()<<std::endl;
                assert(r.issue==expectedIssue);
                if (r.issue==Recall::Issue::ok) return plugin;
                assert(prepared.size()==1 && prepared[0].b==7);
                plugin->destroy(plugin);
                return nullptr;
            };
            if (count<=2) {
                auto bad=score;
                bad[2].a=0;
                candidate(bad,Recall::Issue::lyric);
                bad=score;
                bad[0].a=2;
                candidate(bad,Recall::Issue::program);
                bad=score;
                bad[1].a=21;
                candidate(bad,Recall::Issue::breath);
                bad[1].a=1;
                candidate(bad,Recall::Issue::midi);
                bad.resize(1);
                candidate(bad,Recall::Issue::lyric);
                auto backup=std::move(alt);
                alt={};
                candidate(score,Recall::Issue::requirement);
                alt=std::move(backup);
                alt.recordings[0].identity.bank_version="wrong";
                candidate(score,Recall::Issue::preparation);
                alt.recordings[0].identity.bank_version=id.bank_version;
            }
            if (recallTracking) {
                alt.expression.resize(count);
                alt.expression[0]={48000,0,3000,true,{{0,100},{0,0}},800,2600,.75};
                candidate(score,Recall::Issue::preparation);
                alt.expression[0].points.back().frame=3000;
                alt.expression[1]={44100,0,0,false,{},800,2600,.5};
                candidate(score,Recall::Issue::source);
                alt.expression.clear();
                alt.delivery.resize(count-1);
                candidate(score,Recall::Issue::source);
                alt.delivery.resize(count);
                alt.delivery.back().spectrum=static_cast<Recall::Spectrum>(99);
                candidate(score,Recall::Issue::source);
                alt.delivery.clear();
                parts[0][0].delivery.resize(count);
                candidate(score,Recall::Issue::source);
                parts[0][0].delivery.clear();
            }
            if (recallTracking) {
                using Resources=ostf_example::LiveResources;
                Resources::Reference trusted;
                auto inspect=[&](unsigned field) {
                    const auto* item=candidate(score,Recall::Issue::ok);
                    assert(item->activate(item,48000,1,8192));
                    if (!trusted) assert(Resources::capture(trusted,item,64u<<20).issue==Resources::Issue::ok);
                    const auto r=trusted->check(item);
                    if (field) {
                        Resources::Reference changed;
                        assert(Resources::capture(changed,item,64u<<20).issue==Resources::Issue::ok);
                        Resources::Alternate forbidden;
                        assert(Resources::prepareAlternate(forbidden,trusted,changed,1,OSTF_VOICE_RECORDED,id)
                               .issue==Resources::Issue::mismatch);
                        assert(r.issue==Resources::Issue::mismatch && r.channel==1 && r.program==1 &&
                               r.field==field && r.row==(field==OSTF_RESOURCE_INHALE ? UINT32_MAX : 0u));
                    } else assert(r.issue==Resources::Issue::ok);
                    item->deactivate(item);
                    item->destroy(item);
                };
                inspect(0);
                auto& packet0=alt.recordings[0];
                const auto* original=packet0.packet;
                std::vector<uint8_t> different(original,original+packet0.bytes);
                different[24]^=1;
                packet0.packet=different.data();
                inspect(OSTF_RESOURCE_RECORDING);
                packet0.packet=original;
                auto changedAir=packet;
                changedAir[24]^=1;
                alt.inhale.data=changedAir.data();
                inspect(OSTF_RESOURCE_INHALE);
                alt.inhale.data=packet.data();
                alt.delivery.resize(count);
                alt.delivery[0].spectrum=Recall::Spectrum::tracking;
                inspect(OSTF_RESOURCE_RECORDING);
                alt.delivery.clear();
                inspect(0);
                if (count>=3 && units[0].key==units[1].key) {
                    using H=Timeline::Handoff;
                    const auto k=uint8_t(units[0].key);
                    std::vector<Tempo::Event> plain={{480,0x90,k,110},{960,0xb0,22,k},{1320,0x80,k,0}};
                    for (unsigned j=2;j<count;++j) {
                        const auto at=uint64_t(j+1)*640;
                        plain.push_back({at,0x90,uint8_t(units[j].key),110});
                        plain.push_back({at+300,0x80,uint8_t(units[j].key),0});
                    }
                    auto select=plain;
                    select.insert(select.begin()+1,{720,0xc0,1,0});
                    // A fresh restore is the independent pickup oracle for
                    // each score revision, including the change back to B.
                    std::vector<Tempo::Event> repeated={{0,0xc0,1,0}};
                    for (unsigned j=0;j<count;++j) {
                        const auto at=480+uint64_t(j)*720;
                        repeated.push_back({at,0x90,uint8_t(units[j].key),110});
                        repeated.push_back({at+300,0x80,uint8_t(units[j].key),0});
                    }
                    auto back=repeated;
                    back.insert(back.begin()+2,{600,0xc0,0,0});
                    auto both=back;
                    both.insert(both.begin()+5,{1320,0xc0,1,0});
                    const auto* sameBank=candidate(repeated,Recall::Issue::ok);
                    const auto allRecorded=prepared;
                    sameBank->destroy(sameBank);
                    const auto* oracle=candidate(both,Recall::Issue::ok);
                    const auto roundTrip=prepared;
                    oracle->destroy(oracle);
                    const auto* incoming=candidate(select,Recall::Issue::ok);
                    auto late=prepared;
                    late[1].tick=1440;
                    std::rotate(late.begin()+1,late.begin()+2,late.begin()+4);
                    const auto* originalVoice=factory->create_plugin(factory,&host,desc->id);
                    assert(originalVoice && originalVoice->init(originalVoice));
                    snapshot.pos=0;
                    assert(stateOf(originalVoice)->load(originalVoice,&snapshot.in));
                    assert(match->unpin(originalVoice,1,1));
                    Recall::Parts only{};
                    only[0][0].lyrics=synthetic;
                    std::vector<Tempo::Event> base,syntheticScore;
                    auto dry=repeated;
                    dry.erase(dry.begin());
                    assert(Recall::restore(originalVoice,&config,only,dry,syntheticScore).issue==Recall::Issue::ok);
                    assert(Recall::restore(originalVoice,&config,only,plain,base).issue==Recall::Issue::ok);
                    for (unsigned hz:{44100,48000,96000}) {
                        for (auto* plugin:{incoming,originalVoice})
                            assert(plugin->activate(plugin,hz,1,8192) && plugin->start_processing(plugin));
                        Resources::Reference primary;
                        assert(Resources::capture(primary,originalVoice,64u<<20).issue==Resources::Issue::ok);
                        Resources::Alternate change;
                        assert(Resources::prepareAlternate(change,primary,trusted,1,OSTF_VOICE_RECORDED,id)
                               .issue==Resources::Issue::ok);
                        auto current=std::make_unique<Timeline>(originalVoice,primary);
                        auto next=std::make_unique<Timeline>(incoming,trusted);
                        Tempo clock;
                        assert(clock.prepare(hz,480,{{0,120},{840,90}})==Tempo::Result::ok);
                        auto pos=[&](uint64_t tick) {
                            int64_t f=0;
                            assert(clock.frame(tick,f)==Tempo::Result::ok);
                            return unsigned(f);
                        };
                        auto read=[&](Timeline& plan,unsigned first,float* out,unsigned n) {
                            clap_event_transport_t t{};
                            t.flags=CLAP_TRANSPORT_IS_PLAYING|CLAP_TRANSPORT_HAS_SECONDS_TIMELINE;
                            t.song_pos_seconds=clap_sectime(first)*CLAP_SECTIME_FACTOR/hz;
                            assert(plan.render(&t,plan.planRevision(),out,n,0)==Timeline::Result::ok);
                        };
                        const auto cut=pos(720),end=pos(plain.back().tick+100);
                        std::vector<float> baseline(end),expected(end),actual(end);
                        assert(clock.prime(*current,1,base,{0})==Tempo::Result::ok);
                        read(*current,0,baseline.data(),end);
                        assert(clock.prime(*next,1,late,{0})==Tempo::Result::ok);
                        read(*next,0,expected.data(),end);
                        assert(std::equal(expected.begin(),expected.begin()+pos(1440),baseline.begin()));
                        assert(expected!=baseline);
                        assert(clock.prime(*current,2,base,{0,720})==Tempo::Result::ok);
                        assert(clock.prime(*next,3,prepared,{0,720,960,1920})==Tempo::Result::ok);
                        assert(current->prepareHandoffs(0) && next->prepareHandoffs(cut));
                        read(*current,0,actual.data(),cut);
                        assert(current->handoffAlternate(*next,2,3,current->transportPass(),cut,change)==H::ok);
                        for (unsigned at=cut;at<end;at+=64)
                            read(*next,at,actual.data()+at,std::min(64u,end-at));
                        assert(actual==expected);
                        for (auto tick:{720,960,1920}) {
                            std::array<float,512> again{};
                            read(*next,pos(tick),again.data(),again.size());
                            assert(std::equal(again.begin(),again.end(),actual.begin()+pos(tick)));
                        }
                        using R=Tempo::Result;
                        using S=Timeline::Switch;
                        const auto finish=pos(both.back().tick+100);
                        std::vector<float> routed(finish),rebuilt(finish),unchanged(finish);
                        assert(clock.prime(*next,4,roundTrip,{0})==R::ok);
                        read(*next,0,rebuilt.data(),finish);
                        assert(clock.prime(*next,5,allRecorded,{0})==R::ok);
                        read(*next,0,unchanged.data(),finish);
                        assert(rebuilt!=unchanged);
                        const auto stale=next->routing();
                        assert(clock.prime(*next,6,allRecorded,{0})==R::ok);
                        const auto routes=next->routing();
                        assert(routes && routes!=stale);
                        Timeline::Edit a,b,expired;
                        const ostf_live_identity_t primaryId{config.singer,config.singer_version,
                                                             config.bank,config.bank_version};
                        assert(clock.stageSelection(a,6,7,600,back,routes,1,0,OSTF_VOICE_SYNTH,id)==R::identity);
                        assert(clock.stageSelection(a,6,7,600,back,routes,1,0,OSTF_VOICE_RECORDED,primaryId)==R::identity);
                        assert(clock.stageSelection(a,6,7,600,repeated,routes,1,0,OSTF_VOICE_SYNTH,primaryId)==R::selection);
                        auto broken=back;
                        broken[4].a=0;
                        assert(clock.stageSelection(a,6,7,600,broken,routes,1,0,OSTF_VOICE_SYNTH,primaryId)==R::lyric);
                        broken=back;
                        broken.insert(broken.begin()+3,{610,0xb0,20,110});
                        assert(clock.stageSelection(a,6,7,600,broken,routes,1,0,OSTF_VOICE_SYNTH,primaryId)==R::missingBreath);
                        assert(clock.stageSelection(expired,6,7,600,back,stale,1,0,OSTF_VOICE_SYNTH,primaryId)==R::ok);
                        assert(clock.stageSelection(a,6,7,600,back,routes,1,0,OSTF_VOICE_SYNTH,primaryId)==R::ok);
                        assert(clock.stageSelection(b,7,8,1320,both,routes,1,1,OSTF_VOICE_RECORDED,id)==R::ok);
                        const auto t1=pos(600),t2=pos(1320);
                        read(*next,0,routed.data(),t1);
                        assert(next->apply(expired)==S::stale);
                        assert(next->apply(a)==S::ok);
                        read(*next,t1,routed.data()+t1,t2-t1);
                        assert(next->apply(b)==S::ok);
                        for (unsigned at=t2;at<finish;at+=64)
                            read(*next,at,routed.data()+at,std::min(64u,finish-at));
                        assert(routed==rebuilt);
                        assert(std::equal(unchanged.begin(),unchanged.begin()+t1,routed.begin()));
                        assert(!std::equal(unchanged.begin()+pos(1200),unchanged.begin()+pos(1500),routed.begin()+pos(1200)));
                        assert(std::equal(unchanged.begin()+pos(1920),unchanged.end(),routed.begin()+pos(1920)));
                        for (auto anchor:{t2,0u,t1}) {
                            std::vector<float> suffix(finish-anchor);
                            read(*next,anchor,suffix.data(),unsigned(suffix.size()));
                            assert(std::equal(suffix.begin(),suffix.end(),rebuilt.begin()+anchor));
                        }
                        {
                            using History=ostf_example::LiveHistory;
                            using Status=Timeline::Result;
                            const unsigned fade=(hz*5+500)/1000;
                            const unsigned on=pos(600),off=pos(1320);
                            assert(clock.prime(*current,9,syntheticScore,{0,600,1320})==R::ok);
                            assert(clock.prime(*next,9,allRecorded,{0,600,1320})==R::ok);
                            std::vector<float> synth(finish),reference(finish),result(finish);
                            read(*current,0,synth.data(),finish);
                            History h(4);
                            assert(h.append(*next,9,0,finish));
                            assert(h.append(*current,9,0,finish));
                            assert(!h.select(-1,1) && !h.select(on,2) && !h.select(on,0));
                            assert(h.select(on,1));
                            assert(!h.select(on+fade-1,0) && !h.select(off,1));
                            assert(!h.select(finish-fade+1,0) && h.select(off,0));
                            for (auto at:{on,off}) {
                                for (auto* source:{&synth,&unchanged})
                                    assert(std::any_of(source->begin()+at,source->begin()+at+fade,
                                        [](float x){return std::abs(x)>1.e-6f;}));
                            }
                            for (unsigned i=0;i<finish;++i) {
                                const unsigned start=i<off?on:off;
                                const auto x=std::clamp((double(i)-start)/(fade-1),0.,1.);
                                const auto w=x*x*(3.-2.*x);
                                const auto gain=i<off?w:1.-w;
                                reference[i]=float((1.-gain)*unchanged[i]+gain*synth[i]);
                            }
                            clap_event_transport_t t{};
                            t.flags=CLAP_TRANSPORT_IS_PLAYING|CLAP_TRANSPORT_HAS_SECONDS_TIMELINE;
                            auto seconds=[&](unsigned i){return clap_sectime(i)*CLAP_SECTIME_FACTOR/hz;};
                            for (unsigned i=0;i<finish;i+=127) {
                                t.song_pos_seconds=seconds(i);
                                assert(h.render(&t,4,result.data()+i,std::min(127u,finish-i),0)==Status::ok);
                            }
                            double peak=0;
                            for (unsigned i=0;i<finish;++i) {
                                peak=std::max(peak,std::abs(double(reference[i])-result[i]));
                                if (i<=on || (i>=on+fade-1 && i<=off) || i>=off+fade-1)
                                    assert(reference[i]==result[i]);
                            }
                            assert(peak<2.e-7);
                            std::array<float,1024> partial{};
                            for (auto i:{off+fade/2,on+fade/2,0u}) {
                                t.song_pos_seconds=seconds(i);
                                assert(h.render(&t,4,partial.data(),partial.size(),fade)==Status::ok);
                                assert(std::equal(partial.begin(),partial.end(),result.begin()+i));
                            }
                            t.flags|=CLAP_TRANSPORT_IS_LOOP_ACTIVE;
                            const unsigned left=on+fade/3,right=on+fade;
                            t.loop_start_seconds=seconds(left);
                            t.loop_end_seconds=seconds(right);
                            t.song_pos_seconds=seconds(right-11);
                            assert(h.render(&t,4,partial.data(),partial.size(),4*fade)==Status::ok);
                            for (unsigned i=0;i<partial.size();++i)
                                assert(partial[i]==result[left+(right-left-11+i)%(right-left)]);
                            std::cout<<"PASS morph "<<hz<<" Hz "<<count<<" rows, 2 held switches, seek, loop, peak "<<peak<<std::endl;
                        }
                        std::cout<<"PASS reselect recorded "<<hz<<" Hz "<<count<<" rows B/A/B, 3 seeks"<<std::endl;
                        std::cout<<"PASS alternate recorded "<<hz<<" Hz "<<count<<" rows and 3 seeks"<<std::endl;
                        for (auto* plugin:{incoming,originalVoice}) {
                            plugin->stop_processing(plugin);
                            plugin->deactivate(plugin);
                        }
                    }
                    incoming->destroy(incoming);
                    originalVoice->destroy(originalVoice);
                }
                std::cout<<"PASS resources recorded "<<count<<" units, one-bit PCM, breath and mode\n";
            }
            if (recallTracking && samples[0].pre>=960) {
                using Resources=ostf_example::LiveResources;
                using Code=Tempo::Result;
                auto& base=parts[0][0];
                const auto savedUnit=base.lyrics.front();
                base.lyrics.front().pickup=samples[0].onset?480:0;
                base.inhale=alt.inhale;
                auto request=score;
                request[0]={144,0xb0,20,110,0,184};
                request[0].finishBreath=request[0].capBreathAtPickup=true;
                request[1]={152,0xc0,1,0};
                auto original=request;
                original.erase(original.begin()+1);
                const auto* before=candidate(original,Recall::Issue::ok);
                const auto initial=prepared;
                assert(initial[1].advance48==unsigned(base.lyrics.front().pickup));
                before->destroy(before);
                const auto* target=candidate(request,Recall::Issue::ok);
                const auto bound=prepared;
                assert(bound[2].advance48==samples[0].pre && bound[0].breathEnd==184);
                for (unsigned hz:{44100,48000,96000}) {
                    assert(target->activate(target,hz,1,8192) && target->start_processing(target));
                    Resources::Reference pinned;
                    assert(Resources::capture(pinned,target,64u<<20).issue==Resources::Issue::ok);
                    auto plan=std::make_unique<Timeline>(target,pinned);
                    Tempo clock;
                    assert(clock.prepare(hz,480,{{0,120},{96,80}})==Code::ok);
                    const auto frame=[&](uint64_t t) {
                        return unsigned(std::nearbyint(double(4800+(t-96)*75)*hz/48000));
                    };
                    const auto start=frame(144),cut=frame(152);
                    const unsigned pickup=frame(first)-unsigned(std::nearbyint(double(samples[0].pre)*hz/48000));
                    const auto fade=pickup-(3*hz+500)/1000;
                    assert(cut<fade && pickup<frame(184));
                    const auto length=frame(first+18);
                    std::vector<float> ref(length),live(length),raw(length);
                    auto read=[&](unsigned pos,float* out,unsigned n) {
                        clap_event_transport_t t{};
                        t.flags=CLAP_TRANSPORT_IS_PLAYING|CLAP_TRANSPORT_HAS_SECONDS_TIMELINE;
                        t.song_pos_seconds=clap_sectime(pos)*CLAP_SECTIME_FACTOR/hz;
                        assert(plan->render(&t,plan->planRevision(),out,n,0)==Timeline::Result::ok);
                    };
                    assert(plan->prime(hz,1,{{start,0xb0,20,110},{cut,0xc0,1,0},
                        {fade,0xb0,20,0},{pickup,0x90,uint8_t(savedUnit.key),111}},{0}));
                    read(0,ref.data(),length);
                    assert(clock.prime(*plan,2,initial,{0})==Code::ok);
                    Timeline::Edit edit;
                    assert(clock.stageSelection(edit,2,3,152,request,plan->routing(),1,1,
                                                OSTF_VOICE_RECORDED,id)==Code::ok);
                    read(0,live.data(),cut);
                    assert(plan->apply(edit)==Timeline::Switch::ok);
                    for (unsigned pos=cut;pos<length;pos+=113)
                        read(pos,live.data()+pos,std::min(113u,length-pos));
                    assert(live==ref);
                    auto overlapping=bound;
                    overlapping.front().capBreathAtPickup=false;
                    assert(clock.prime(*plan,4,overlapping,{0})==Code::ok);
                    read(0,raw.data(),length);
                    assert(std::equal(ref.begin(),ref.begin()+fade,raw.begin()));
                    assert(!std::equal(ref.begin()+pickup,ref.begin()+frame(184),raw.begin()+pickup));
                    assert(std::equal(ref.begin()+frame(184),ref.end(),raw.begin()+frame(184)));
                    assert(clock.prime(*plan,5,bound,{0,160,first})==Code::ok);
                    read(0,live.data(),length);
                    assert(ref==live);
                    for (auto at:{frame(first),frame(160)}) {
                        read(at,live.data(),length-at);
                        assert(std::equal(live.begin(),live.begin()+length-at,ref.begin()+at));
                    }
                    auto shortGate=bound;
                    // The actual pickup is at tick 176 plus at most 74 source frames.
                    shortGate[0].tick=176;
                    shortGate[1].tick=176;
                    assert(clock.prime(*plan,6,shortGate,{0})==Code::breathTooShort);
                    assert(plan->planRevision()==5);
                    plan.reset();
                    target->stop_processing(target);target->deactivate(target);
                    std::cout<<"PASS breath pickup "<<hz<<" Hz fade "<<fade<<" attack "<<pickup
                             <<" untrimmed "<<frame(184)<<" switch, MIDI, overlap and seek"<<std::endl;
                }
                target->destroy(target);
                base.inhale={};
                base.lyrics.front()=savedUnit;
            }
            const auto* copy=candidate(score,Recall::Issue::ok);
            assert(prepared.size()==reference.size());
            for (size_t k=0;k<prepared.size();++k) assert(prepared[k].advance48==reference[k].advance48);
            auto run=[&](const clap_plugin_t* target,const auto& events,unsigned hz,unsigned width,
                         bool duet=false,bool grouped=false) {
                assert(target->activate(target,hz,1,8192) && target->start_processing(target));
                using Code=Tempo::Result;
                Tempo map(grouped?Tempo::Order::perChannel:Tempo::Order::timeline);
                assert(map.prepare(hz,480,{{0,120},{96,80}})==Code::ok);
                Timeline timeline(target);
                if (grouped) {
                    Tempo strict;
                    assert(strict.prepare(hz,480,{{0,120},{96,80}})==Code::ok);
                    assert(strict.prime(timeline,1,events,{0})==Code::order);
                    auto bad=events;
                    bad.push_back({1,0xb1,11,99});
                    assert(map.prime(timeline,1,bad,{0})==Code::order);
                    bad.back().status=0xf8;
                    assert(map.prime(timeline,1,bad,{0})==Code::unavailable);
                    assert(!timeline.hasPlan());
                }
                assert(map.prime(timeline,1,events,{0,96,first,second})==Code::ok);
                auto frame=[&](uint64_t t) {
                    int64_t f=0;
                    assert(map.frame(t,f)==Tempo::Result::ok);
                    return unsigned(f);
                };
                clap_event_transport_t clock{};
                clock.flags=CLAP_TRANSPORT_IS_PLAYING|CLAP_TRANSPORT_HAS_SECONDS_TIMELINE;
                auto render=[&](unsigned pos,float* dst,unsigned n) {
                    clock.song_pos_seconds=clap_sectime(pos)*CLAP_SECTIME_FACTOR/hz;
                    assert(timeline.render(&clock,1,dst,n,0)==Timeline::Result::ok);
                };
                std::vector<float> pcm(frame(tick));
                for (unsigned pos=0;pos<pcm.size();pos+=width)
                    render(pos,pcm.data()+pos,std::min(width,unsigned(pcm.size())-pos));
                const auto* cursor=static_cast<const ostf_live_lyrics_t*>(target->get_extension(target,OSTF_LIVE_LYRICS_V1));
                ostf_live_progress_t progress{};
                assert(cursor->progress(target,1,&progress) && progress.next==count);
                if (duet) assert(cursor->progress(target,2,&progress) && progress.next==2);
                std::array<float,2048> tail{};
                for (auto t:{uint64_t(96),first,second}) {
                    const auto pos=frame(t);
                    render(pos,tail.data(),unsigned(tail.size()));
                    assert(std::equal(tail.begin(),tail.end(),pcm.begin()+pos));
                    assert(std::any_of(tail.begin(),tail.end(),[](float x){return x!=0;}));
                }
                if (grouped) {
                    // Re-map both parts during the timed inhale. No future
                    // note has been dispatched yet. The entire suffix must
                    // equal the final map prepared before playback.
                    Tempo old(Tempo::Order::perChannel);
                    assert(old.prepare(hz,480,{{0,120},{96,75}})==Code::ok);
                    assert(old.prime(timeline,2,events,{0,96})==Code::ok);
                    Timeline::Edit edit;
                    assert(map.stage(edit,2,3,96,events)==Code::ok);
                    std::vector<float> switched(pcm.size());
                    const unsigned split=frame(96);
                    clock.song_pos_seconds=0;
                    assert(timeline.render(&clock,2,switched.data(),split,0)==Timeline::Result::ok);
                    assert(timeline.apply(edit)==Timeline::Switch::ok);
                    clock.song_pos_seconds=clap_sectime(split)*CLAP_SECTIME_FACTOR/hz;
                    assert(timeline.render(&clock,3,switched.data()+split,
                                           unsigned(switched.size()-split),0)==Timeline::Result::ok);
                    assert(pcm==switched);
                }
                target->stop_processing(target);
                target->deactivate(target);
                return pcm;
            };
            for (unsigned hz:{44100,48000,96000}) {
                const auto before=run(p,reference,hz,257);
                assert(run(copy,prepared,hz,113)==before);
                std::cout<<"PASS recall "<<hz<<" Hz "<<count<<" units "<<before.size()<<" samples and 3 seeks\n";
            }
            copy->destroy(copy);
            if (recallTracking) {
                const auto raw=run(p,reference,48000,257);
                const auto* track=static_cast<const ostf_live_spectrum_t*>(ext(OSTF_LIVE_SPECTRUM_V3));
                assert(track);
                alt.delivery.assign(count,{Recall::Spectrum::tracking,false});
                for (unsigned k=0;k<count;++k) assert(track->set(p,1,1,k,true)==OSTF_LIVE_OK);
                const auto* restored=candidate(score,Recall::Issue::ok);
                for (unsigned hz:{44100,48000,96000}) {
                    const auto original=run(p,reference,hz,257);
                    assert(hz!=48000 || raw!=original);
                    assert(original==run(restored,prepared,hz,113));
                    std::cout<<"PASS tracking recall "<<hz<<" Hz "<<count<<" units and 3 seeks\n";
                }
                restored->destroy(restored);
                const auto* curve=static_cast<const ostf_live_pitch_t*>(ext(OSTF_LIVE_PITCH_V1));
                const auto* accent=static_cast<const ostf_live_accent_t*>(ext(OSTF_LIVE_ACCENT_V1));
                assert(curve && accent);
                alt.expression.resize(count);
                for (unsigned hz:{44100,48000,96000}) {
                    const auto plain=run(p,reference,hz,257);
                    auto& x=alt.expression[0];
                    x={hz,0,hz/5,true,{{0,180},{hz/5,0}},hz/20,hz/6,.75};
                    assert(curve->set(p,1,1,0,hz,x.begin,x.end,true,x.points.data(),2)==OSTF_LIVE_OK);
                    const auto pitched=run(p,reference,hz,257);
                    assert(pitched!=plain);
                    assert(accent->set(p,1,1,0,hz,x.accentBegin,x.accentEnd,x.intensity)==OSTF_LIVE_OK);
                    const auto expressive=run(p,reference,hz,257);
                    assert(pitched!=expressive);
                    const auto* reloaded=candidate(score,Recall::Issue::ok);
                    assert(expressive==run(reloaded,prepared,hz,113));
                    reloaded->destroy(reloaded);
                    const auto* depth=static_cast<const ostf_live_depth_t*>(ext(OSTF_LIVE_DEPTH_V1));
                    assert(depth && depth->set(p,1,1,1,true,false)==OSTF_LIVE_MISSING);
                    auto reduced=score,manual=reference;
                    for (auto* list:{&reduced,&manual}) {
                        list->insert(list->begin(),{0,0xb0,23,0});
                        const auto at=std::find_if(list->begin(),list->end(),[](const auto& e){return e.status==0xe0;});
                        list->insert(at,{first+20,0xb0,23,82});
                    }
                    assert(run(p,manual,hz,257)==expressive);
                    assert(depth->set(p,1,1,0,true,false)==OSTF_LIVE_OK);
                    const auto softer=run(p,manual,hz,257);
                    assert(softer!=expressive);
                    assert(depth->set(p,1,1,0,true,true)==OSTF_LIVE_OK);
                    const auto shaped=run(p,manual,hz,257);
                    assert(shaped!=softer);
                    x.scaleCurve=x.scaleAccent=true;
                    const auto* dynamic=candidate(reduced,Recall::Issue::ok);
                    assert(shaped==run(dynamic,prepared,hz,113));
                    dynamic->destroy(dynamic);
                    std::cout<<"PASS depth recall "<<hz<<" Hz independent pitch and accent, 3 seeks\n";
                    assert(curve->set(p,1,1,0,0,0,0,false,nullptr,0)==OSTF_LIVE_OK);
                    assert(accent->set(p,1,1,0,0,0,0,0)==OSTF_LIVE_OK);
                    std::cout<<"PASS expression recall "<<hz<<" Hz and 3 seeks\n";
                }
                alt.expression.clear();
                for (unsigned k=0;k<count;++k) assert(track->set(p,1,1,k,false)==OSTF_LIVE_OK);
                alt.delivery.clear();
            }

            if (std::all_of(samples.begin(),samples.end(),[&](const auto& x){return x.key==samples[0].key;})) {
                // One physical note, independently timed phones. Switch the
                // pending program after attack. All continuations still use
                // the original recorded singer, including their pickups.
                const auto savedSecond=second,savedEnd=tick;
                const auto key=uint8_t(samples.front().key);
                std::vector<Tempo::Event> held={{0,0xc0,1,0},{72,0xb0,20,110,0,120},{first,0x90,key,111},
                                                {first+32,0xc0,0,0}};
                auto directHeld=held;
                directHeld.pop_back();
                directHeld[2].advance48=samples.front().pre;
                tick=first;
                for (unsigned k=1;k<count;++k) {
                    tick+=160+(samples[k].pre+74)/75;
                    if (k==1) second=tick;
                    held.push_back({tick,0xb0,22,key});
                    directHeld.push_back({tick,0x90,key,111,samples[k].pre});
                }
                held.push_back({tick+120,0x80,key,0});
                directHeld.push_back(held.back());
                tick+=200;
                const auto* sustained=candidate(held,Recall::Issue::ok);
                for (unsigned k=1;k<count;++k) assert(prepared[k+3].advance48==samples[k].pre);
                for (unsigned hz:{44100,48000,96000}) {
                    auto expected=run(p,directHeld,hz,257);
                    assert(run(sustained,prepared,hz,113)==expected);
                    std::cout<<"PASS held recording "<<hz<<" Hz "<<count<<" units, original singer, 3 seeks\n";
                }
                // Compare a live change during a vowel against an independently
                // mapped two-tempo performance. Keep the same held attack.
                for (unsigned hz:{44100,48000,96000}) for (unsigned bpm:{60,240})
                for (bool inPickup:{false,true}) {
                    using Timeline=ostf_example::LiveTimeline;
                    using Code=Tempo::Result;
                    Tempo old,revised;
                    constexpr unsigned spacing=512;
                    unsigned anchor=640;
                    if (inPickup) {
                        unsigned k=1;
                        while (k<count && samples[k].pre<200) ++k;
                        if (k==count) continue;
                        anchor=(k+1)*spacing;
                    }
                    const unsigned cut=inPickup ? anchor-2 : anchor;
                    assert(old.prepare(hz,480,{{0,120}})==Code::ok);
                    assert(revised.prepare(hz,480,{{0,120},{anchor,bpm}})==Code::ok);
                    std::vector<Tempo::Event> line={{0,0xc0,1,0},{spacing,0x90,key,111,samples[0].pre}};
                    for (unsigned k=1;k<count;++k)
                        line.push_back({(k+1)*spacing,0xb0,22,key,samples[k].pre});
                    const auto end=(count+1)*spacing;
                    line.push_back({end,0x80,key,0});
                    const auto revisedEnd=anchor+(end-anchor)*120/bpm;
                    int64_t split=0,stop=0;
                    assert(old.frame(cut,split)==Code::ok && revised.frame(end,stop)==Code::ok);
                    assert(sustained->activate(sustained,hz,1,8192) && sustained->start_processing(sustained));
                    Timeline transport(sustained);
                    auto read=[&](unsigned pos,uint64_t version,float* out,unsigned n,unsigned budget=0) {
                        clap_event_transport_t t{};
                        t.flags=CLAP_TRANSPORT_IS_PLAYING|CLAP_TRANSPORT_HAS_SECONDS_TIMELINE;
                        t.song_pos_seconds=clap_sectime(pos)*CLAP_SECTIME_FACTOR/hz;
                        assert(transport.render(&t,version,out,n,budget)==Timeline::Result::ok);
                    };
                    std::vector<float> expected(stop+hz/20),actual(expected.size());
                    assert(revised.prime(transport,1,line,{0,cut})==Code::ok);
                    read(0,1,expected.data(),unsigned(expected.size()));
                    assert(old.prime(transport,2,line,{0,cut})==Code::ok);
                    read(0,2,actual.data(),unsigned(split));
                    Timeline::Edit change;
                    assert(old.stageHeld(change,2,3,cut,line,1,line.size()-1,cut)==Code::order);
                    assert(transport.apply(change)==Timeline::Switch::stale);
                    assert(old.stageHeld(change,2,3,cut,line,1,line.size()-1,revisedEnd)==Code::ok);
                    assert(transport.apply(change)==Timeline::Switch::ok);
                    for (unsigned pos=unsigned(split);pos<actual.size();pos+=113)
                        read(pos,3,actual.data()+pos,std::min(113u,unsigned(actual.size()-pos)));
                    assert(actual==expected);
                    std::array<float,256> tail{};
                    read(unsigned(split)+111,3,tail.data(),256,111);
                    assert(std::equal(tail.begin(),tail.end(),expected.begin()+split+111));
                    sustained->stop_processing(sustained);
                    sustained->deactivate(sustained);
                    std::cout<<"PASS held retime "<<hz<<" Hz "<<count<<" units 120 to "<<bpm<<" BPM and seek, pickup="<<inPickup<<"\n";
                }
                sustained->destroy(sustained);
                tick=savedEnd;
                second=savedSecond;
            }

            // Second channel: separate lyrics, bank, controllers and cursor.
            // Chase the same two vowel targets, then rest through later notes.
            auto harmony=config;
            harmony.singer="harmony";
            harmony.scale=1.12;
            const ostf_live_identity_t harmonyId{"harmony","1","vowels","1"};
            const std::vector<ostf_live_unit_t> response={
                {57,"first",nullptr,"ja","s","a",960,17,0},
                {59,"second",nullptr,"ja",nullptr,"i",0,0,0}};
            parts[1][0].lyrics=response;
            parts[1][1].lyrics=response;
            parts[1][1].alternateSynth=&harmony;
            assert(lyrics->prepare(p,2,response.data(),2,&failed)==OSTF_LIVE_OK);
            assert(programs->prepare(p,2,response.data(),2,&harmony,nullptr,nullptr,&failed)==OSTF_LIVE_OK);
            assert(!match->pin(p,2,0,OSTF_VOICE_SYNTH,&lead));
            assert(!match->pin(p,2,1,OSTF_VOICE_SYNTH,&harmonyId));
            snapshot.bytes.clear();
            assert(stateOf(p)->save(p,&snapshot.out));
            const std::vector<Tempo::Event> harmonyEvents={
                {0,0xc1,1,0},{0,0xb1,11,85},{first,0x91,57,91},{first+40,0xe1,0,56},
                {first+88,0x81,57,0},{first+90,0xe1,0,64},{second,0xc1,0,0},
                {second,0x91,59,85},{second+104,0x81,59,0}};
            score.insert(score.end(),harmonyEvents.begin(),harmonyEvents.end());
            auto direct=reference;
            direct.insert(direct.end(),harmonyEvents.begin(),harmonyEvents.end());
            direct[reference.size()+2].advance48=960;
            const auto* curve=static_cast<const ostf_live_entry_t*>(ext(OSTF_LIVE_ENTRY_V1));
            assert(curve && curve->set(p,2,0,1,-150,1440)==OSTF_LIVE_OK);
            prepared={{0,0xb0,11,7}};
            parts[1][0].entries={{-150,1440}};
            candidate(score,Recall::Issue::source);
            parts[1][0].entries.push_back({});
            candidate(score,Recall::Issue::preparation); // row zero has a pickup
            parts[1][0].entries={{},{-150,1440}};
            const auto* anchored=static_cast<const ostf_live_entry_t*>(ext(OSTF_LIVE_ENTRY_V2));
            assert(anchored && anchored->set(p,2,1,0,-150,1440)==OSTF_LIVE_OK);
            parts[1][1].entries={{-150,1440,true},{}};
            const auto* duet=candidate(score,Recall::Issue::ok);
            assert(prepared[reference.size()+2].advance48==960);
            for (unsigned hz:{44100,48000,96000}) {
                // Independent exact timing for this fixture: 50 then 75
                // source frames/tick. Round target and pickup independently.
                auto when=[&](const Tempo::Event& e) {
                    const auto f=e.tick<=96?50*e.tick:4800+75*(e.tick-96);
                    return std::nearbyint(double(f)*hz/48000)-
                           std::nearbyint(double(e.advance48)*hz/48000);
                };
                auto ordered=direct;
                std::stable_sort(ordered.begin(),ordered.end(),
                                 [&](const auto& a,const auto& b){return when(a)<when(b);});
                const auto expected=run(p,ordered,hz,257,true);
                const auto restored=run(duet,prepared,hz,113,true,true);
                assert(restored==expected);
                const auto solo=run(p,reference,hz,257);
                assert(solo!=restored);
                std::cout<<"PASS duet recall "<<hz<<" Hz "<<count<<"+2, edit, 3 seeks, "
                         <<expected.size()<<" exact samples\n";
            }
            duet->destroy(duet);
            for (unsigned rate:{44100,48000,96000})
                checkVowelEntry(rate,1,samples[0].key,samples[0].vowel);
            assert(match->unpin(p,2,1) && match->unpin(p,2,0));
            assert(lyrics->prepare(p,2,nullptr,0,&failed)==OSTF_LIVE_OK);
        }
        local[0]='L';
        assert(!match->check(p,1,1,OSTF_VOICE_RECORDED,&saved));
        auto wrong=saved;
        wrong.singer_version="2";
        assert(match->check(p,1,1,OSTF_VOICE_RECORDED,&wrong)==OSTF_VOICE_SINGER_VERSION);
        wrong=saved;
        wrong.bank="other";
        assert(match->check(p,1,1,OSTF_VOICE_RECORDED,&wrong)==OSTF_VOICE_BANK);
        packets.clear(); // The DLL must own all selected samples.
        auto take=[&](unsigned hz,unsigned width,bool harmony,bool change=false) {
            p->reset(p);
            const unsigned step=hz/4,first=37;
            Input score;
            for (unsigned i=0;i<count;++i) {
                const unsigned at=first+i*step;
                if (!i) score.add(at,0xc0,1,0);
                if (change && i==1) score.add(at-137,0xc0,0,0);
                if (change && i==2) score.add(at,0xc0,1,0);
                score.add(at,0x90,uint8_t(samples[i].key),127);
                if (harmony && !i) score.add(at,0x91,69,45);
            }
            score.add(first+step*count,0x80,uint8_t(last.key),0);
            if (harmony) score.add(first+step*count,0x81,69,0);
            std::vector<float> audio(first+step*(count+1));
            for (unsigned i=0;i<audio.size();i+=width) {
                const unsigned n=std::min(width,unsigned(audio.size())-i);
                input.events.clear();
                for (auto m:score.events) if (m.header.time>=i && m.header.time<i+n) {
                    m.header.time-=i;
                    input.events.push_back(m);
                }
                assert(process(audio.data()+i,n)==CLAP_PROCESS_CONTINUE);
            }
            ostf_live_progress_t info{};
            assert(lyrics->progress(p,1,&info) && info.next==count);
            assert(std::all_of(audio.begin(),audio.begin()+first,[](float v){return v==0;}));
            assert(std::all_of(audio.end()-256,audio.end(),[](float v){return v==0;}));
            uint32_t selected=0,rejected=0;
            assert(programs->status(p,1,&selected,&rejected) && !rejected);
            assert(selected==unsigned(!(change && count==2)));
            if (hz==48000 && !harmony && !change) for (unsigned i=0;i<count;++i) {
                const auto start=std::max(144u,samples[i].overlap);
                assert(start<expected[i].size());
                assert(std::equal(expected[i].begin()+start,expected[i].end(),
                                  audio.begin()+first+i*step+start));
            }
            return audio;
        };
        for (unsigned hz:{44100,48000,96000}) {
            assert(p->activate(p,hz,1,8192) && p->start_processing(p));
            assert(prepare()==OSTF_LIVE_ACTIVE && bind()==OSTF_LIVE_ACTIVE);
            if (testAir) {
                p->reset(p);
                input.events.clear();
                input.add(0,0xb0,20,127); // no base breath
                input.add(600,0xc0,1,0);
                input.add(600,0xb0,20,127);
                input.add(1200,0x90,uint8_t(samples[0].key),110);
                std::vector<float> audio(4096);
                assert(process(audio.data(),4096)==CLAP_PROCESS_CONTINUE);
                assert(air->missing(p,1)==1);
                assert(std::all_of(audio.begin(),audio.begin()+600,[](float x){return x==0;}));
                assert(std::any_of(audio.begin()+600,audio.begin()+1200,[](float x){return x!=0;}));
                ostf_live_progress_t state{};
                assert(lyrics->progress(p,1,&state) && state.next==1);
                std::cout<<"PASS recorded breath "<<hz<<" Hz, missing base, alternate and attack\n";
            }
            if (count>=2) checkSeek(hz,uint8_t(samples[0].key),uint8_t(samples[1].key),true,samples[0].pre);
            const auto dry=take(hz,8192,false);
            assert(dry==take(hz,113,false));
            if (count>=2) {
                const auto switched=take(hz,8192,false,true);
                assert(switched==take(hz,113,false,true));
                const auto second=37+hz/4;
                assert(std::equal(dry.begin(),dry.begin()+second,switched.begin()));
                assert(!std::equal(dry.begin()+second,dry.begin()+second+hz/4,switched.begin()+second));
                if (count>2) {
                    const auto resumed=second+hz/4+hz/8;
                    assert(std::equal(dry.begin()+resumed,dry.end(),switched.begin()+resumed));
                }
            }
            // Stress two consecutive attacks only. Exclude reset, input
            // construction and all bank preparation from the timed region.
            if (count>=2) {
                std::vector<double> calls(1000);
                float buf[256]{};
                for (auto& us:calls) {
                    p->reset(p);
                    input.events.clear();
                    input.add(0,0xc0,1,0);
                    input.add(0,0x90,uint8_t(samples[0].key),100);
                    input.add(0,0x91,69,45);
                    assert(process(buf,256)==CLAP_PROCESS_CONTINUE);
                    input.events.clear();
                    input.add(0,0xc0,0,0);
                    input.add(0,0x90,uint8_t(samples[1].key),100);
                    const auto start=std::chrono::steady_clock::now();
                    const auto result=process(buf,256);
                    us=std::chrono::duration<double,std::micro>(std::chrono::steady_clock::now()-start).count();
                    assert(result==CLAP_PROCESS_CONTINUE);
                }
                std::sort(calls.begin(),calls.end());
                std::cout<<hz<<" Hz, recording to synthetic + harmony, 1000 x 256, us median "
                         <<calls[499]<<" p99 "<<calls[989]<<" max "<<calls.back()<<" over budget "
                         <<calls.end()-std::upper_bound(calls.begin(),calls.end(),256e6/hz)<<"\n";
            }
            const auto mixed=take(hz,257,true);
            assert(mixed!=dry && mixed==take(hz,8192,true));
            p->stop_processing(p);p->deactivate(p);
            config.scale=config.scale==.94?1.09:.94;
            assert(api->select(p,&config));
            assert(p->activate(p,hz,1,8192) && p->start_processing(p));
            assert(take(hz,257,false)==dry);
            assert(take(hz,113,true)!=mixed);
            p->stop_processing(p);p->deactivate(p);
            std::cout<<"PASS recorded program CLAP "<<hz<<" Hz, "<<count<<" units, source, mix, 10 rejects\n";
        }
        assert(programs->prepare(p,1,nullptr,0,nullptr,nullptr,nullptr,&failed)==OSTF_LIVE_OK);
        assert(match->check(p,1,1,OSTF_VOICE_RECORDED,&saved)==OSTF_VOICE_ABSENT);
        assert(!p->activate(p,48000,1,256));
        assert(match->unpin(p,1,1) && p->activate(p,48000,1,256));
        p->deactivate(p);
        std::cout<<"PASS voice match recorded, both slots, version, absent program and unpin\n";
        p->destroy(p);
        entry->deinit();
        FreeLibrary(dll);
        return 0;
    }
    // Same-key articulation is opt-in. A pending program change belongs
    // to the next attack, even after restoring a mid-note checkpoint.
    const auto* phones=static_cast<const ostf_live_articulation_t*>(ext(OSTF_LIVE_ARTICULATION_V1));
    assert(phones && !phones->enable(p,0,true));
    const ostf_live_unit_t vowelsHeld[]={
        {60,"one",nullptr,"ja",nullptr,"a",0,0,0},
        {60,"two",nullptr,"ja",nullptr,"i",0,0,0},
        {60,"three",nullptr,"ja",nullptr,"u",0,0,0}};
    auto otherBank=config;
    otherBank.singer="alternate";
    otherBank.scale=1.16;
    assert(api->select(p,&config));
    assert(lyrics->prepare(p,1,vowelsHeld,3,nullptr)==OSTF_LIVE_OK);
    assert(programs->prepare(p,1,vowelsHeld,3,&otherBank,nullptr,nullptr,nullptr)==OSTF_LIVE_OK);
    for (unsigned hz:{44100,48000,96000}) {
        using Timeline=ostf_example::LiveTimeline;
        using Midi=Timeline::Midi;
        const std::vector<Midi> part={{0,0xc0,1,0},{37,0x90,60,83},{700,0xe0,0,80},
            {800,0xc0,0,0},{985,0xb0,11,71},{1000,0xb0,22,60},{2140,0xb0,22,60},
            {3000,0x80,60,0}};
        auto play=[&](const std::vector<Midi>& events,unsigned width,unsigned accepted,
                      unsigned denied,unsigned cursor) {
            p->reset(p);
            std::vector<float> out(8192);
            unsigned yes=0,no=0;
            for (unsigned start=0;start<out.size();start+=width) {
                const auto n=std::min(width,unsigned(out.size())-start);
                input.events.clear();
                for (auto e:events) if (e.frame>=start && e.frame<start+n)
                    input.add(unsigned(e.frame)-start,e.status,e.a,e.b);
                assert(process(out.data()+start,n)==CLAP_PROCESS_CONTINUE);
                uint32_t a=0,b=0;
                assert(phones->status(p,1,&a,&b));
                yes+=a; no+=b;
            }
            ostf_live_progress_t state{};
            assert(lyrics->progress(p,1,&state) && state.next==cursor);
            assert(yes==accepted && no==denied);
            return out;
        };
        assert(p->activate(p,hz,1,8192) && p->start_processing(p));
        const auto disabled=play(part,257,0,0,1);
        p->stop_processing(p);p->deactivate(p);
        assert(phones->enable(p,1,true));
        assert(p->activate(p,hz,1,8192) && p->start_processing(p));
        assert(!phones->enable(p,1,false));
        const auto ref=play(part,8192,2,0,3);
        assert(ref!=disabled && ref==play(part,113,2,0,3) && ref==play(part,257,2,0,3));
        assert(std::equal(ref.begin(),ref.begin()+1000,disabled.begin()));
        assert(std::all_of(ref.begin()+7000,ref.end(),[](float x){return x==0;}));
        auto equivalent=part;
        equivalent.erase(equivalent.begin()+3);
        for (auto& e:equivalent) if (e.status==0xb0 && e.a==22) e={e.frame,0x90,60,83};
        assert(ref==play(equivalent,257,0,0,3));
        const std::vector<Midi> rejected={{0,0xb0,22,60},{37,0x90,60,90},{37,0xb0,22,61},
            {400,0xb0,64,127},{700,0x80,60,0},{700,0xb0,22,60},{900,0xb0,64,0},
            {910,0xb0,22,60}};
        play(rejected,113,0,4,1);
        play({{0,0x90,60,88},{0,0xb0,22,60},{900,0xb0,22,60},{901,0xb0,22,60}},257,2,1,3);
        Timeline timeline(p);
        assert(timeline.prime(hz,1,part,{0,820,1600}));
        clap_event_transport_t clock{};
        clock.flags=CLAP_TRANSPORT_IS_PLAYING|CLAP_TRANSPORT_HAS_SECONDS_TIMELINE;
        for (auto start:{820,1600}) {
            clock.song_pos_seconds=clap_sectime(start)*CLAP_SECTIME_FACTOR/hz;
            std::array<float,2048> tail{};
            assert(timeline.render(&clock,1,tail.data(),2048,0)==Timeline::Result::ok);
            assert(std::equal(tail.begin(),tail.end(),ref.begin()+start));
        }
        p->stop_processing(p);p->deactivate(p);
        assert(phones->enable(p,1,false));
        std::cout<<"PASS articulation "<<hz<<" Hz held singer, bend, expression, pedal, seek and cursor\n";
    }
    assert(lyrics->prepare(p,1,nullptr,0,nullptr)==OSTF_LIVE_OK);
    const auto* glide=static_cast<const ostf_live_glide_t*>(ext(OSTF_LIVE_GLIDE_V1));
    assert(glide && !glide->set(p,0,960) && !glide->set(p,1,4801));
    for (unsigned hz:{44100,48000,96000}) {
        using Timeline=ostf_example::LiveTimeline;
        const unsigned duration=hz/50;
        const std::vector<Timeline::Midi> melody={{0,0x90,60,90},{600,0x90,72,90},
            {801,0xe0,0,96},{1000,0x90,64,90},{1400,0x80,72,0},{3000,0x80,64,0}};
        auto play=[&](unsigned width) {
            p->reset(p);
            std::vector<float> out(4096);
            for (unsigned i=0;i<out.size();i+=width) {
                input.events.clear();
                auto n=std::min(width,unsigned(out.size())-i);
                for (auto e:melody) if (i<=e.frame && e.frame<i+n)
                    input.add(unsigned(e.frame)-i,e.status,e.a,e.b);
                assert(process(out.data()+i,n)==CLAP_PROCESS_CONTINUE);
            }
            return out;
        };
        assert(p->activate(p,hz,1,8192) && p->start_processing(p));
        const auto dry=play(4096);
        p->stop_processing(p);p->deactivate(p);
        assert(glide->set(p,1,960));
        assert(p->activate(p,hz,1,8192) && p->start_processing(p));
        assert(!glide->set(p,1,0));
        const auto ref=play(4096);
        assert(ref!=dry && ref==play(113) && ref==play(257));
        assert(std::equal(ref.begin(),ref.begin()+600,dry.begin()));
        Timeline timeline(p);
        assert(timeline.prime(hz,1,melody,{0,850,1150}));
        clap_event_transport_t clock{};
        clock.flags=CLAP_TRANSPORT_IS_PLAYING|CLAP_TRANSPORT_HAS_SECONDS_TIMELINE;
        for (auto start:{850,1150}) {
            clock.song_pos_seconds=clap_sectime(start)*CLAP_SECTIME_FACTOR/hz;
            std::array<float,2048> tail{};
            assert(timeline.render(&clock,1,tail.data(),2048,0)==Timeline::Result::ok);
            assert(std::equal(tail.begin(),tail.end(),ref.begin()+start));
        }
        p->reset(p);
        double pitch=0;
        uint32_t left=0;
        std::array<float,2048> audio{};
        auto run=[&](unsigned n){
            assert(process(audio.data(),n)==CLAP_PROCESS_CONTINUE);
            input.events.clear();
        };
        input.events.clear();
        assert(!glide->pitch(p,1,&pitch,&left));
        for (unsigned ch:{0,1}) {
            input.add(0,0x90+ch,60,90);
        }
        run(600);
        input.add(0,0x90,72,90);input.add(0,0x91,72,90);
        run(duration/2);
        assert(glide->pitch(p,1,&pitch,&left) && pitch==66 && left==duration/2);
        assert(glide->pitch(p,2,&pitch,&left) && pitch==72 && !left);
        input.add(0,0xe0,0,96);input.add(0,0x90,54,90);
        run(duration/2);
        const double bend=8192./8191;
        assert(glide->pitch(p,1,&pitch,&left) && std::abs(pitch-60-bend)<1e-6);
        run(duration/2);
        assert(glide->pitch(p,1,&pitch,&left) && std::abs(pitch-54-bend)<1e-6 && !left);
        input.add(0,0xb0,64,127);input.add(0,0x80,54,0);
        run(1);
        assert(!glide->pitch(p,1,&pitch,&left));
        input.add(0,0x90,60,90);
        run(1);
        assert(glide->pitch(p,1,&pitch,&left) && !left);
        p->stop_processing(p);p->deactivate(p);
        const ostf_live_unit_t sequence[]={
            {60,"open",nullptr,"ja",nullptr,"a",0,0,0},
            {72,"rise",nullptr,"ja",nullptr,"i",0,0,0},
            {72,"hold",nullptr,"ja",nullptr,"u",0,0,0},
            {64,"pickup",nullptr,"ja","s","a",960,17,0}};
        assert(lyrics->prepare(p,1,sequence,4,nullptr)==OSTF_LIVE_OK);
        assert(lyrics->pickup(p,1,3)==960 && phones->enable(p,1,true));
        assert(p->activate(p,hz,1,8192) && p->start_processing(p));
        input.add(0,0x90,60,100);
        input.add(401,0x90,72,100);
        input.add(511,0xb0,22,72);
        run(401+duration/2);
        assert(glide->pitch(p,1,&pitch,&left) && pitch==66 && left==duration/2);
        input.add(0,0x90,64,100);
        run(1);
        assert(glide->pitch(p,1,&pitch,&left) && pitch==64 && !left);
        ostf_live_progress_t progress{};
        assert(lyrics->progress(p,1,&progress) && progress.next==4);
        p->stop_processing(p);p->deactivate(p);
        assert(lyrics->prepare(p,1,nullptr,0,nullptr)==OSTF_LIVE_OK);
        assert(phones->enable(p,1,false));
        const auto* policy=static_cast<const ostf_live_phrasing_t*>(ext(OSTF_LIVE_PHRASING_V1));
        assert(policy && !policy->set(p,0,0,0,0,0) && !policy->set(p,1,4801,0,0,0));
        assert(policy->set(p,1,144,7200,576,4) && !policy->set(p,1,144,7200,576,65));
        for (unsigned gate:{0,1920,7200,7201}) {
            const ostf_live_unit_t pair[]={
                {60,"first",nullptr,"ja",nullptr,"a",0,0,0},
                {72,"second",nullptr,"ja",nullptr,"i",0,0,gate}};
            assert(lyrics->prepare(p,1,pair,2,nullptr)==OSTF_LIVE_OK);
            if (gate==1920) assert(api->select(p,&config)); // rebuild retains gate
            assert(p->activate(p,hz,1,8192) && p->start_processing(p));
            assert(!policy->set(p,1,0,0,0,0));
            const unsigned gap=hz*(gate && gate<=7200 ? 12 : 3)/1000;
            const unsigned length=gate==1920 ? hz/100 : hz/50;
            for (unsigned extra:{0,1}) {
                p->reset(p);
                input.add(0,0x90,60,100);
                input.add(500,0x80,60,0);
                input.add(500+gap+extra,0x90,72,100);
                run(501+gap+extra);
                assert(glide->pitch(p,1,&pitch,&left));
                assert(left==(extra ? 0 : length-1));
                if (extra) assert(pitch==72);
                else assert(pitch>60 && pitch<60.01);
            }
            for (unsigned controller:{120,123}) {
                p->reset(p);
                input.add(0,0x90,60,100);input.add(401,0x90,60,0);
                input.add(402,0xb0,controller,0);input.add(403,0x90,72,100);
                run(404);
                assert(glide->pitch(p,1,&pitch,&left) && !left);
            }
            // A checkpoint inside the gap must retain its age even after PCM ends.
            const std::vector<Timeline::Midi> phrase={{0,0x90,60,100},{500,0x90,60,0},
                {500+gap,0x90,72,100}};
            p->reset(p);
            for (auto e:phrase) input.add(unsigned(e.frame),e.status,e.a,e.b);
            std::array<float,4096> full{};
            assert(process(full.data(),4096)==CLAP_PROCESS_CONTINUE);
            input.events.clear();
            Timeline resume(p);
            const unsigned anchor=500+gap/2;
            assert(resume.prime(hz,1,phrase,{0,anchor}));
            clock.song_pos_seconds=clap_sectime(anchor)*CLAP_SECTIME_FACTOR/hz;
            assert(resume.render(&clock,1,audio.data(),2048,0)==Timeline::Result::ok);
            assert(std::equal(audio.begin(),audio.end(),full.begin()+anchor));
            p->stop_processing(p);p->deactivate(p);
        }
        assert(lyrics->prepare(p,1,nullptr,0,nullptr)==OSTF_LIVE_OK);
        assert(policy->set(p,1,0,0,0,0));
        const auto* entry=static_cast<const ostf_live_entry_t*>(ext(OSTF_LIVE_ENTRY_V1));
        auto attacks=std::array<ostf_live_unit_t,4>{sequence[0],sequence[1],sequence[2],sequence[3]};
        attacks[1].gate_frames=1920;
        assert(entry && lyrics->prepare(p,1,attacks.data(),4,nullptr)==OSTF_LIVE_OK);
        assert(entry->set(p,1,0,1,-200,960)==OSTF_LIVE_OK);
        assert(entry->set(p,1,0,1,0,960)==OSTF_LIVE_ARGUMENT);
        assert(entry->set(p,1,0,1,1201,960)==OSTF_LIVE_ARGUMENT);
        assert(entry->set(p,1,0,1,100,1921)==OSTF_LIVE_TIMING);
        assert(entry->set(p,1,0,3,100,960)==OSTF_LIVE_TIMING);
        assert(entry->set(p,1,0,4,100,960)==OSTF_LIVE_MISSING);
        assert(api->select(p,&config));
        assert(programs->prepare(p,1,attacks.data(),4,&otherBank,nullptr,nullptr,nullptr)==OSTF_LIVE_OK);
        assert(entry->set(p,1,1,1,200,960)==OSTF_LIVE_OK);
        assert(phones->enable(p,1,true));
        assert(p->activate(p,hz,1,8192) && p->start_processing(p));
        assert(entry->set(p,1,0,1,0,0)==OSTF_LIVE_ACTIVE);
        for (unsigned bank:{0,1}) {
            p->reset(p);
            input.add(0,0xc0,bank,0);
            input.add(0,0x90,60,90);
            input.add(500,0x90,72,90);
            input.add(601,0xe0,0,96);
            input.add(620,0xb0,22,72);
            run(500+duration/2);
            assert(glide->pitch(p,1,&pitch,&left) && left==duration/2);
            assert(std::abs(pitch-(bank ? 73 : 71)-bend)<1e-6);
            run(duration/2);
            assert(glide->pitch(p,1,&pitch,&left) && !left && std::abs(pitch-72-bend)<1e-6);
        }
        const std::vector<Timeline::Midi> decorated={{0,0x90,60,90},{500,0x90,72,90},
            {601,0xe0,0,96},{620,0xb0,22,72}};
        p->reset(p);
        for (auto e:decorated) input.add(unsigned(e.frame),e.status,e.a,e.b);
        std::array<float,4096> decoratedPcm{};
        assert(process(decoratedPcm.data(),4096)==CLAP_PROCESS_CONTINUE);
        input.events.clear();
        Timeline replay(p);
        assert(replay.prime(hz,1,decorated,{0,800}));
        clock.song_pos_seconds=clap_sectime(800)*CLAP_SECTIME_FACTOR/hz;
        assert(replay.render(&clock,1,audio.data(),2048,0)==Timeline::Result::ok);
        assert(std::equal(audio.begin(),audio.end(),decoratedPcm.begin()+800));
        p->stop_processing(p);p->deactivate(p);
        assert(entry->set(p,1,0,1,0,0)==OSTF_LIVE_OK);
        assert(entry->set(p,1,0,2,150,960)==OSTF_LIVE_OK);
        assert(p->activate(p,hz,1,8192) && p->start_processing(p));
        input.add(0,0x90,60,90);
        input.add(500,0x90,72,90);
        input.add(620,0xb0,22,72);
        run(500+duration/2);
        assert(glide->pitch(p,1,&pitch,&left) && pitch==66);
        uint32_t ok=0,bad=0;
        assert(phones->status(p,1,&ok,&bad) && !ok && bad==1);
        assert(lyrics->progress(p,1,&progress) && progress.next==2);
        p->stop_processing(p);p->deactivate(p);
        assert(phones->enable(p,1,false));
        assert(lyrics->prepare(p,1,nullptr,0,nullptr)==OSTF_LIVE_OK);
        assert(glide->set(p,1,0));
        assert(lyrics->prepare(p,1,&sequence[3],1,nullptr)==OSTF_LIVE_OK);
        checkVowelEntry(hz,0,64,960);
        assert(lyrics->prepare(p,1,nullptr,0,nullptr)==OSTF_LIVE_OK);
        std::cout<<"PASS entry "<<hz<<" Hz programs, bend, CC22, restore and seek\n";
        std::cout<<"PASS phrasing "<<hz<<" Hz gap boundary, gate cap, reset and gap seek\n";
        std::cout<<"PASS glide "<<hz<<" Hz interruption, bend, pedal, isolation and seek\n";
    }
    for (unsigned hz:{44100,48000,96000}) {
        using Phrase=ostf_example::LivePhrase;
        using Tempo=ostf_example::LiveTempo;
        using Timeline=ostf_example::LiveTimeline;
        using Recall=ostf_example::LiveRecall;
        Tempo clock,changed;
        assert(clock.prepare(hz,480,{{0,120},{48,80}})==Tempo::Result::ok);
        assert(changed.prepare(hz,480,{{0,120}})==Tempo::Result::ok);
        {
            using Score=ostf_example::LiveScore;
            using Kind=ostf::singing::PitchGesture::Kind;
            // Independent LSP3 reference. Double the elapsed time after
            // tick 192, crossing the 120 -> 80 BPM step at tick 240.
            auto packet=[](bool edited) {
                std::ostringstream os;
                auto put=[&](uint64_t v,unsigned width=4) {
                    for (unsigned i=0;i<width;++i) os.put(char((v>>(8*i))&255));
                };
                put(0x3350534c);put(480);put(2);put(1);
                put(0,8);put(120);put(1);put(240,8);put(80);put(1);
                const unsigned mid=edited?368:288,end=edited?848:528;
                put(96,8);put(end,8);put(60);put(105);put(2);
                for (unsigned i=0;i<2;++i) {
                    put(i?mid:96,8);put(i?mid:96,8);put(i?end:mid,8);
                    put(1);os<<"x";put(0);put(2);os<<"ja";put(0);put(1);os<<(i?"i":"a");
                }
                put(0);put(0);put(0);
                return os.str();
            };
            Tempo map;
            assert(map.prepare(hz,480,{{0,120},{240,80}})==Tempo::Result::ok);
            auto pos=[&](unsigned tick) {
                int64_t frame;
                assert(map.frame(tick,frame)==Tempo::Result::ok);
                return unsigned(frame);
            };
            auto prepareScore=[&](Score& score,const Phrase& phrase,std::vector<Tempo::Event>& ready) {
                const auto* item=factory->create_plugin(factory,&host,desc->id);
                assert(item && item->init(item) && api->select(item,&config));
                assert(!match->pin(item,1,0,OSTF_VOICE_SYNTH,&lead));
                Recall::Parts cast{};
                cast[0][0].lyrics=phrase.rows;
                ready.clear();
                assert(Recall::restore(item,&config,cast,phrase.events,ready).issue==Recall::Issue::ok);
                assert(score.bindPitch(item,1,0,hz)==OSTF_LIVE_OK);
                assert(item->activate(item,hz,1,8192) && item->start_processing(item));
                return item;
            };
            auto renderScore=[&](Score& score,const Phrase& phrase,bool holdTail=false) {
                std::vector<Tempo::Event> ready;
                const auto* item=prepareScore(score,phrase,ready);
                if (holdTail) {
                    // The retired instance plays out without any further MIDI,
                    // including the old note-off inside the transition.
                    assert(ready.back().tick==528 && ready.back().status==0x80);
                    ready.pop_back();
                }
                auto plan=std::make_unique<Timeline>(item);
                assert(map.prime(*plan,1,ready,{0,192,384})==Tempo::Result::ok);
                auto read=[&](unsigned at,float* dst,unsigned n) {
                    clap_event_transport_t t{};
                    t.flags=CLAP_TRANSPORT_IS_PLAYING|CLAP_TRANSPORT_HAS_SECONDS_TIMELINE;
                    t.song_pos_seconds=clap_sectime(at)*CLAP_SECTIME_FACTOR/hz;
                    assert(plan->render(&t,1,dst,n,0)==Timeline::Result::ok);
                };
                std::vector<float> audio(pos(870));
                for (unsigned at=0;at<audio.size();at+=257)
                    read(at,audio.data()+at,std::min(257u,unsigned(audio.size()-at)));
                std::array<float,512> clip{};
                read(pos(384),clip.data(),clip.size());
                assert(std::equal(clip.begin(),clip.end(),audio.begin()+pos(384)));
                plan.reset();
                item->stop_processing(item);item->deactivate(item);item->destroy(item);
                return audio;
            };
            {
                using Resources=ostf_example::LiveResources;
                std::istringstream data(packet(false));
                Score src(data);
                auto& c=src.curves[0];
                c.linear=true;
                c.spans={{Kind::vibrato,96,528,.85},{Kind::fall,288,528,.8}};
                c.accent=.6;c.accentBegin=480;c.accentEnd=528;
                Phrase line;
                assert(line.prepare(map,1,src.notes).issue==Phrase::Issue::ok);
                const auto old=renderScore(src,line);
                const auto tail=renderScore(src,line,true);
                assert(std::equal(old.begin(),old.begin()+pos(528),tail.begin()));
                std::vector<Tempo::Event> events;
                const auto* original=prepareScore(src,line,events);
                Resources::Reference trusted;
                assert(Resources::capture(trusted,original,65536).issue==Resources::Issue::ok);
                auto before=std::make_unique<Timeline>(original,trusted);
                const auto cut=pos(526);
                assert(map.prime(*before,1,events,{0,526})==Tempo::Result::ok);
                assert(before->prepareHandoffs(cut));
                assert(src.resizeHeld(line,hz,1,0,526,608).issue==Phrase::Issue::ok);
                assert(c.spans.back().end==608 && c.accentEnd==608);
                const auto updated=renderScore(src,line);
                assert(std::equal(old.begin(),old.begin()+cut,updated.begin()) && old!=updated);
                const auto* replacement=prepareScore(src,line,events);
                auto after=std::make_unique<Timeline>(replacement,trusted);
                assert(map.prime(*after,2,events,{0,526})==Tempo::Result::ok);
                assert(after->prepareHandoffs(cut));
                std::vector<float> actual(old.size());
                auto render=[&](Timeline& plan,unsigned at,float* dst,unsigned n,unsigned budget=0) {
                    clap_event_transport_t t{};
                    t.flags=CLAP_TRANSPORT_IS_PLAYING|CLAP_TRANSPORT_HAS_SECONDS_TIMELINE;
                    t.song_pos_seconds=clap_sectime(at)*CLAP_SECTIME_FACTOR/hz;
                    assert(plan.render(&t,plan.planRevision(),dst,n,budget)==Timeline::Result::ok);
                };
                render(*before,0,actual.data(),cut);
                assert(before->handoffPrepared(*after,1,2,before->transportPass(),cut)==Timeline::Handoff::ok);
                for (unsigned at=cut;at<actual.size();at+=113)
                    render(*after,at,actual.data()+at,std::min(113u,unsigned(actual.size()-at)));
                const auto fade=(hz*5+500)/1000;
                assert(std::equal(actual.begin(),actual.begin()+cut,old.begin()));
                for (unsigned i=0;i<fade;++i) {
                    const double x=double(i)/(fade-1),w=x*x*(3-2*x);
                    assert(std::abs(actual[cut+i]-((1-w)*tail[cut+i]+w*updated[cut+i]))<1e-6);
                }
                assert(std::equal(actual.begin()+cut+fade,actual.end(),updated.begin()+cut+fade));
                std::array<float,512> clip{};
                render(*after,cut+17,clip.data(),clip.size(),17);
                assert(std::equal(clip.begin(),clip.end(),actual.begin()+cut+17));
                before.reset();after.reset();
                for (auto* item:{original,replacement}) {
                    item->stop_processing(item);item->deactivate(item);item->destroy(item);
                }
                assert(src.resizeHeld(line,hz==48000?44100:48000,1,0,552,580).issue==Phrase::Issue::timing);
                c.spans.front().intensity=.3;
                assert(src.resizeHeld(line,hz,1,0,552,580).issue==Phrase::Issue::timing);
                c.spans.front().intensity=.85;
                assert(src.notes[0].end==608 && src.resizeHeld(line,hz,1,0,552,580).issue==Phrase::Issue::ok);
                const auto shortened=renderScore(src,line);
                assert(std::equal(updated.begin(),updated.begin()+pos(552),shortened.begin()));
                assert(updated!=shortened);
                std::cout<<"PASS active gesture "<<hz<<" vibrato, fall, accent, handoff, seek, second edit"<<std::endl;
            }
            {
                // Accent only. Start a second edit inside the first 5 ms
                // blend, then reach unity at the shortened release.
                std::istringstream data(packet(false));
                Score score(data);
                auto& lane=score.curves[0];
                lane.accent=.95;lane.accentBegin=480;lane.accentEnd=528;
                Phrase phrase;
                assert(phrase.prepare(map,1,score.notes).issue==Phrase::Issue::ok);
                const auto original=renderScore(score,phrase);
                assert(score.resizeHeld(phrase,hz,1,0,526,608).issue==Phrase::Issue::ok);
                const auto extended=renderScore(score,phrase);
                assert(std::equal(original.begin(),original.begin()+pos(526),extended.begin()));
                assert(!std::equal(original.begin()+pos(526),original.begin()+pos(528),extended.begin()+pos(526)));
                lane.accent=.1;
                assert(score.resizeHeld(phrase,hz,1,0,527,529).issue==Phrase::Issue::timing);
                lane.accent=.95;
                assert(score.resizeHeld(phrase,hz,1,0,527,529).issue==Phrase::Issue::ok);
                const auto shorter=renderScore(score,phrase);
                assert(std::equal(extended.begin(),extended.begin()+pos(527),shorter.begin()));
                assert(!std::equal(extended.begin()+pos(527),extended.begin()+pos(529),shorter.begin()+pos(527)));
                std::vector<Tempo::Event> ready;
                const auto* item=prepareScore(score,phrase,ready);
                const auto* edits=static_cast<const ostf_live_accent_edits_t*>(
                    item->get_extension(item,OSTF_LIVE_ACCENT_EDITS_V1));
                const ostf_live_accent_edit_t malformed[]={{2500,2600},{2499,2700}};
                assert(edits && edits->set(item,1,0,0,hz,0,5000,.5,malformed,2)==OSTF_LIVE_ACTIVE);
                item->stop_processing(item);item->deactivate(item);
                assert(edits->set(item,1,0,0,hz,0,5000,.5,malformed,2)==OSTF_LIVE_ARGUMENT);
                assert(edits->set(item,1,0,0,hz,0,5000,.5,nullptr,1)==OSTF_LIVE_ARGUMENT);
                assert(edits->set(item,1,0,0,hz,0,5000,.5,malformed,9)==OSTF_LIVE_ARGUMENT);
                item->destroy(item);
                std::cout<<"PASS accent release "<<hz<<" overlapping edits, timing and extension rejects"<<std::endl;
            }
            for (unsigned mode:{0,1,2}) {
                std::istringstream a(packet(false)),b(packet(true));
                Score src(a),ref(b);
                auto& c=src.curves.front();
                auto& r=ref.curves.front();
                c.linear=r.linear=mode!=0;
                if (mode==2) {
                    c.spans={{Kind::scoop,96,192,.4},{Kind::vibrato,288,528,.7},{Kind::fall,448,528,.5}};
                    r.spans={{Kind::scoop,96,192,.4},{Kind::vibrato,368,848,.7},{Kind::fall,688,848,.5}};
                } else {
                    c.points={{96,0},{288,90},{528,-20}};
                    r.points={{96,0},{368,90},{848,-20}};
                    // 44.1 kHz rounds tick 288 from 14332.5 to even.
                    const double split=hz==44100?90.*4410/9922:40.;
                    if (mode) r.points.insert(r.points.begin()+1,{192,split});
                }
                c.accent=r.accent=.8;
                c.accentBegin=208;c.accentEnd=288;
                r.accentBegin=224;r.accentEnd=368;
                Phrase line,manual;
                assert(line.prepare(map,1,src.notes).issue==Phrase::Issue::ok);
                assert(manual.prepare(map,1,ref.notes).issue==Phrase::Issue::ok);
                const auto old=renderScore(src,line);
                assert(src.resizeHeld(line,hz,1,0,192,240).issue==Phrase::Issue::timing);
                assert(src.notes[0].end==528 && line.events[1].tick==288 && c.accentBegin==208);
                assert(src.resizeHeld(line,hz,1,0,192,848).issue==Phrase::Issue::ok);
                assert(line.events[1].tick==368 && c.points==r.points && c.accentBegin==224 && c.accentEnd==368);
                assert(c.spans.size()==r.spans.size());
                for (size_t i=0;i<c.spans.size();++i)
                    assert(c.spans[i].start==r.spans[i].start && c.spans[i].end==r.spans[i].end);
                const auto live=renderScore(src,line);
                assert(live==renderScore(ref,manual));
                assert(std::equal(old.begin(),old.begin()+pos(192),live.begin()));
                r.accent=0;
                assert(live!=renderScore(ref,manual));
                r.accent=.8;r.points.clear();r.spans.clear();
                assert(live!=renderScore(ref,manual));
                std::cout<<"PASS expression resize "<<hz<<" mode "<<mode<<" prefix, reference and seek"<<std::endl;
            }
        }
        {
            using G=Phrase::Glide;
            const char* names[]={"AW","AY","EY","OW","OY"};
            const char* vowels[]={"a","a","e","o","o"};
            const char* ends[]={"u","i","i","u","i"};
            std::vector<ostf::singing::FormantLyric> sources;
            for (auto name:names) sources.push_back({"word","reading","en","arpabet",{name}});
            std::vector<Phrase::Note> routes,manual;
            for (unsigned j=0;j<5;++j) {
                const unsigned at=j*120,key=60+j,split=j?at+80:85;
                Phrase::Note note{at,at+120,100,{}};
                assert(Phrase::addGlide(note,clock,key,sources[j],false)==G::proposed && note.units.empty());
                assert(Phrase::addGlide(note,clock,key,sources[j],true)==G::applied);
                assert(note.units.size()==2 && note.units[1].start==split);
                assert(Phrase::addGlide(note,clock,key,sources[j],true)==G::unavailable);
                routes.push_back(note);
                manual.push_back({at,at+120,100,{
                    {at,at,split,{key,"word","reading","ja",nullptr,vowels[j],0,0,0}},
                    {split,split,at+120,{key,"word","reading","ja",nullptr,ends[j],0,0,0}}}});
            }
            Phrase::Note shortNote{0,10,100,{}};
            assert(Phrase::addGlide(shortNote,clock,60,sources.front(),true)==G::timing);
            auto renderGlides=[&](const std::vector<Phrase::Note>& inputNotes) {
                Phrase phrase;
                assert(phrase.prepare(clock,1,inputNotes).issue==Phrase::Issue::ok);
                assert(phrase.rows.size()==10 && phrase.events.size()==11);
                const auto* item=factory->create_plugin(factory,&host,desc->id);
                assert(item && item->init(item) && api->select(item,&config));
                assert(!match->pin(item,1,0,OSTF_VOICE_SYNTH,&lead));
                Recall::Parts parts{};
                parts[0][0].lyrics=phrase.rows;
                std::vector<Tempo::Event> events;
                assert(Recall::restore(item,&config,parts,phrase.events,events).issue==Recall::Issue::ok);
                assert(item->activate(item,hz,1,8192) && item->start_processing(item));
                auto plan=std::make_unique<Timeline>(item);
                assert(clock.prime(*plan,1,events,{0,85})==Tempo::Result::ok);
                clap_event_transport_t t{};
                t.flags=CLAP_TRANSPORT_IS_PLAYING|CLAP_TRANSPORT_HAS_SECONDS_TIMELINE;
                std::vector<float> audio(hz);
                assert(plan->render(&t,1,audio.data(),hz,0)==Timeline::Result::ok);
                ostf_live_progress_t progress{};
                assert(lyrics->progress(item,1,&progress) && progress.next==10);
                int64_t split;
                assert(clock.frame(85,split)==Tempo::Result::ok);
                t.song_pos_seconds=split*CLAP_SECTIME_FACTOR/hz;
                std::array<float,1024> replay{};
                assert(plan->render(&t,1,replay.data(),replay.size(),0)==Timeline::Result::ok);
                assert(std::equal(replay.begin(),replay.end(),audio.begin()+split));
                assert(std::any_of(replay.begin(),replay.end(),[](float x){return x!=0;}));
                plan.reset();
                item->stop_processing(item); item->deactivate(item); item->destroy(item);
                return audio;
            };
            assert(renderGlides(routes)==renderGlides(manual));
            std::cout<<"PASS vowel routes "<<hz<<" Hz 5 glides, tempo and seek"<<std::endl;
        }
        {
            using Resources=ostf_example::LiveResources;
            using Status=Tempo::Result;
            auto guest=config;
            guest.singer="guest";
            guest.scale=1.15;
            const ostf_live_identity_t wanted{"guest",guest.singer_version,guest.bank,guest.bank_version};
            Recall::Parts cast{};
            auto& main=cast[0][0].lyrics;
            main={{60,"one",nullptr,"ja",nullptr,"a",0,0,0},
                  {67,"two",nullptr,"ja",nullptr,"i",0,0,0},
                  {60,"three",nullptr,"ja","s","i",480,23,0},
                  {67,"four",nullptr,"ja","s","a",500,37,0}};
            auto& other=cast[0][1];
            other.lyrics=main;
            other.lyrics[2].pickup=780;
            other.lyrics[3].pickup=990;
            other.alternateSynth=&guest;
            std::vector<Tempo::Event> score={{12,0x90,60,89},{35,0xc0,1,0},{55,0x90,67,81},
                {100,0xb0,24,60},{101,0xb0,24,67},{144,0xb0,22,60},{140,0xc0,0,0},
                {170,0xb0,22,67},{208,0x80,60,0},{250,0x80,67,0}};
            auto before=score;
            before[1].a=0;
            std::vector<Tempo::Event> prepared;
            auto load=[&](bool poly,const auto& input) {
                auto* item=factory->create_plugin(factory,&host,desc->id);
                assert(item && item->init(item) && api->select(item,&config));
                auto* mode=static_cast<const ostf_live_polyphony_t*>(item->get_extension(item,OSTF_LIVE_POLYPHONY_V1));
                assert(mode && mode->enable(item,poly));
                assert(!match->pin(item,1,0,OSTF_VOICE_SYNTH,&lead));
                assert(!lyrics->prepare(item,1,main.data(),4,nullptr));
                assert(!programs->prepare(item,1,other.lyrics.data(),4,&guest,nullptr,nullptr,nullptr));
                assert(!match->pin(item,1,1,OSTF_VOICE_SYNTH,&wanted));
                auto invalid=input;
                invalid[3].b=66;
                assert(Recall::restore(item,&config,cast,invalid,prepared).issue==Recall::Issue::lyric);
                const auto result=Recall::restore(item,&config,cast,input,prepared);
                if (!poly) {
                    assert(result.issue==Recall::Issue::lyric);
                    return item;
                }
                assert(result.issue==Recall::Issue::ok);
                assert(prepared[5].advance48==480 && prepared[7].advance48==(input[1].a?990u:500u));
                assert(item->activate(item,hz,1,8192) && item->start_processing(item));
                return item;
            };
            auto* mono=load(false,score);
            mono->destroy(mono);
            auto* item=load(true,before);
            Resources::Reference binding;
            assert(Resources::capture(binding,item,1u<<20).issue==Resources::Issue::ok);
            auto plan=std::make_unique<Timeline>(item,binding);
            assert(clock.prime(*plan,1,prepared,{0,112})==Status::ok);
            auto read=[&](unsigned pos,float* out,unsigned n) {
                clap_event_transport_t transport{};
                transport.flags=CLAP_TRANSPORT_IS_PLAYING|CLAP_TRANSPORT_HAS_SECONDS_TIMELINE;
                transport.song_pos_seconds=clap_sectime(pos)*CLAP_SECTIME_FACTOR/hz;
                assert(plan->render(&transport,plan->planRevision(),out,n,0)==Timeline::Result::ok);
            };
            Timeline::Edit choice;
            auto stage=[&](const auto& request) {
                return clock.stageSelection(choice,1,2,35,request,plan->routing(),1,1,OSTF_VOICE_SYNTH,wanted);
            };
            auto bad=score;
            bad.insert(bad.begin()+5,{120,0x80,60,0});
            assert(stage(bad)==Status::lyric);
            bad=score;
            bad[5].tick=108;
            assert(stage(bad)==Status::closureTooShort);
            assert(stage(score)==Status::ok);
            int64_t cut=0,seek=0,end=0;
            assert(clock.frame(35,cut)==Status::ok && clock.frame(112,seek)==Status::ok &&
                   clock.frame(275,end)==Status::ok);
            std::vector<float> live(end),fresh(end),slice(end-seek);
            read(0,live.data(),unsigned(cut));
            assert(plan->apply(choice)==Timeline::Switch::ok);
            read(unsigned(cut),live.data()+cut,unsigned(end-cut));
            plan.reset();
            item->stop_processing(item);item->deactivate(item);item->destroy(item);
            auto* replay=load(true,score);
            plan=std::make_unique<Timeline>(replay,binding);
            assert(clock.prime(*plan,3,prepared,{0,112})==Status::ok);
            read(0,fresh.data(),unsigned(end));
            assert(fresh==live);
            ostf_live_progress_t status{};
            assert(lyrics->progress(replay,1,&status) && status.next==4);
            read(unsigned(seek),slice.data(),unsigned(slice.size()));
            assert(std::equal(slice.begin(),slice.end(),fresh.begin()+seek));
            assert(std::any_of(slice.begin(),slice.end(),[](float f){return f!=0;}));
            Timeline::Edit held;
            assert(clock.stageHeld(held,3,4,112,prepared,0,8,340)==Status::order);
            assert(clock.stageHeld(held,3,4,112,prepared,0,8,256)==Status::ok);
            read(0,live.data(),unsigned(seek));
            assert(plan->apply(held)==Timeline::Switch::ok);
            read(unsigned(seek),live.data()+seek,unsigned(end-seek));
            auto extended=prepared;
            extended[5].tick=160;
            extended[8].tick=256;
            std::swap(extended[5],extended[6]);
            std::swap(extended[8],extended[9]);
            assert(clock.prime(*plan,5,extended,{0})==Status::ok);
            read(0,fresh.data(),unsigned(end));
            assert(fresh==live);
            plan.reset();
            replay->stop_processing(replay);replay->deactivate(replay);replay->destroy(replay);
            std::cout<<"PASS polyphony recall "<<hz<<" two programs, four rows, CC24, CC22 and seek"<<std::endl;
        }
        const std::vector<Phrase::Note> notes={
            {20,100,100,{{10,20,40,{60,"one",nullptr,"ja","s","a",-1,17,0}},
                         {40,60,80,{60,"two",nullptr,"ja","s","i",-1,23,0}},
                         {80,80,100,{60,"three",nullptr,"ja",nullptr,"u",-1,0,0}}}},
            {100,130,88,{{100,110,130,{62,"four",nullptr,"ja","s","a",-1,29,0}}}},
            {160,200,90,{{160,160,200,{64,"five",nullptr,"ja",nullptr,"i",-1,0,0}}}}};
        Phrase line;
        assert(line.prepare(clock,1,notes).issue==Phrase::Issue::ok);
        assert(line.rows.size()==5 && line.events.size()==7);
        assert(line.rows[0].pickup==500 && line.rows[1].pickup==1300 &&
               line.rows[2].pickup==0 && line.rows[3].pickup==750);
        assert(line.rows[0].gate_frames==1000 && line.rows[1].gate_frames==1500);
        auto bad=notes;
        bad[0].units[1].start=39;
        auto error=line.prepare(clock,1,bad);
        assert(error.issue==Phrase::Issue::timing && error.note==0 && error.unit==1);
        bad=notes;
        bad[0].units[1].lyric.key=61;
        assert(line.prepare(clock,1,bad).issue==Phrase::Issue::unit);
        bad=notes;
        bad[0].units[1].lyric.pickup=1299;
        assert(line.prepare(clock,1,bad).issue==Phrase::Issue::timing);
        assert(line.events.size()==7 && line.rows[1].pickup==1300);
        bad=notes;
        // The new onset would sit between ticks 35 and 36.
        assert(line.resizeHeld(clock,1,bad,0,30,92).issue==Phrase::Issue::timing);
        assert(line.resizeHeld(clock,1,bad,0,10,84).issue==Phrase::Issue::timing);
        assert(line.resizeHeld(clock,1,bad,1,106,161).issue==Phrase::Issue::note);
        bad[0].units[0].lyric.gate_frames=1000;
        assert(line.resizeHeld(clock,1,bad,0,30,84).issue==Phrase::Issue::timing);
        assert(bad[0].end==100 && bad[0].units[1].start==40 && bad[1].end==130);
        assert(line.events.size()==7 && line.rows[0].gate_frames==1000);
        Timeline::Edit edit;
        assert(changed.stage(edit,1,2,0,line.events)==Tempo::Result::stale);
        Phrase revised;
        assert(revised.prepare(changed,1,notes).issue==Phrase::Issue::ok);
        assert(revised.rows[1].pickup==1000);
        assert(changed.stage(edit,1,2,0,revised.events)==Tempo::Result::ok);
        const auto* voice=factory->create_plugin(factory,&host,desc->id);
        assert(voice && voice->init(voice) && api->select(voice,&config));
        assert(!match->pin(voice,1,0,OSTF_VOICE_SYNTH,&lead));
        Recall::Parts parts{};
        parts[0][0].lyrics=line.rows;
        std::vector<Tempo::Event> events;
        assert(Recall::restore(voice,&config,parts,line.events,events).issue==Recall::Issue::ok);
        assert(voice->activate(voice,hz,1,8192) && voice->start_processing(voice));
        using Resources=ostf_example::LiveResources;
        Resources::Reference trusted;
        assert(Resources::capture(trusted,voice,65536).issue==Resources::Issue::ok);
        auto retained=trusted;
        assert(Resources::capture(trusted,voice,8).issue==Resources::Issue::limit && retained==trusted);
        Timeline timeline(voice,trusted);
        auto missing=std::make_unique<Timeline>(voice,Resources::Reference{});
        assert(!missing->prime(hz,1,{}, {0}));
        missing.reset();
        assert(clock.prime(timeline,1,events,{0,45,65,145})==Tempo::Result::ok);
        auto frame=[&](unsigned tick) {
            return unsigned(std::nearbyint((tick<=48 ? tick*50 : 2400+(tick-48)*75)*double(hz)/48000));
        };
        auto read=[&](unsigned at,float* out,unsigned n){
            clap_event_transport_t transport{};
            transport.flags=CLAP_TRANSPORT_IS_PLAYING|CLAP_TRANSPORT_HAS_SECONDS_TIMELINE;
            transport.song_pos_seconds=clap_sectime(at)*CLAP_SECTIME_FACTOR/hz;
            assert(timeline.render(&transport,1,out,n,0)==Timeline::Result::ok);
        };
        std::vector<float> pcm(frame(220));
        for (unsigned i=0;i<pcm.size();i+=113)
            read(i,pcm.data()+i,std::min(113u,unsigned(pcm.size())-i));
        assert(std::any_of(pcm.begin()+frame(20),pcm.begin()+frame(40),[](float x){return x!=0;}));
        for (auto tick:{45,65,145}) {
            std::array<float,2048> tail{};
            read(frame(tick),tail.data(),tail.size());
            assert(std::equal(tail.begin(),tail.end(),pcm.begin()+frame(tick)));
        }
        const std::vector<Timeline::Midi> explicitMidi={{frame(10),0x90,60,100},
            {frame(40),0xb0,22,60},{frame(80),0xb0,22,60},{frame(100),0x90,62,88},
            {frame(130),0x80,62,0},{frame(160),0x90,64,90},{frame(200),0x80,64,0}};
        voice->reset(voice);
        std::array<float,257> chunk{};
        float* channel=chunk.data();
        output.data32=&channel;
        for (unsigned i=0;i<pcm.size();i+=257) {
            input.events.clear();
            block.frames_count=std::min(257u,unsigned(pcm.size())-i);
            for (auto e:explicitMidi) if (e.frame>=i && e.frame<i+block.frames_count)
                input.add(unsigned(e.frame)-i,e.status,e.a,e.b);
            assert(voice->process(voice,&block)==CLAP_PROCESS_CONTINUE);
            assert(std::equal(chunk.begin(),chunk.begin()+block.frames_count,pcm.begin()+i));
        }
        input.events.clear();
        output.data32=nullptr;
        ostf_live_progress_t progress{};
        assert(lyrics->progress(voice,1,&progress) && progress.next==5);
        for (unsigned boundary:{48,64,144,30,106}) {
            using H=Timeline::Handoff;
            Tempo after;
            std::vector<Tempo::Change> changes{{0,120}};
            if (boundary>48) {
                changes.push_back({48,80});
                changes.push_back({boundary,120});
            }
            assert(after.prepare(hz,480,changes)==Tempo::Result::ok);
            Phrase fresh;
            if (boundary==30 || boundary==106) {
                after=clock;
                auto score=notes;
                auto expected=notes;
                if (boundary==30) {
                    auto& n=expected[0];
                    n.units[0].end=n.units[1].start=31;
                    n.units[1].vowel=54;
                    n.units[1].end=n.units[2].start=n.units[2].vowel=69;
                    n.units[2].end=n.end=84;
                    assert(fresh.resizeHeld(after,1,score,0,30,84).issue==Phrase::Issue::ok);
                    assert(fresh.rows[1].pickup==1300 && fresh.rows[0].gate_frames==550);
                    assert(score[0].units[1].start==31 && score[0].units[2].end==84);
                } else {
                    expected[1].end=expected[1].units[0].end=150;
                    assert(fresh.resizeHeld(after,1,score,1,106,150).issue==Phrase::Issue::ok);
                    assert(fresh.rows[3].pickup==750 && fresh.rows[3].gate_frames==3000);
                }
                Phrase manual;
                assert(manual.prepare(after,1,expected).issue==Phrase::Issue::ok);
                assert(manual.events.size()==fresh.events.size());
                for (size_t k=0;k<manual.events.size();++k) {
                    const auto& a=manual.events[k];
                    const auto& b=fresh.events[k];
                    assert(a.tick==b.tick && a.vowelTick==b.vowelTick && a.endTick==b.endTick &&
                           a.onset48==b.onset48 && a.gate48==b.gate48 &&
                           a.status==b.status && a.a==b.a && a.b==b.b);
                }
            } else assert(fresh.prepare(after,1,notes).issue==Phrase::Issue::ok);
            const auto* replacement=factory->create_plugin(factory,&host,desc->id);
            assert(replacement && replacement->init(replacement) && api->select(replacement,&config));
            assert(!match->pin(replacement,1,0,OSTF_VOICE_SYNTH,&lead));
            parts[0][0].lyrics=fresh.rows;
            std::vector<Tempo::Event> updated;
            assert(Recall::restore(replacement,&config,parts,fresh.events,updated).issue==Recall::Issue::ok);
            assert(replacement->activate(replacement,hz,1,8192) && replacement->start_processing(replacement));
            assert(trusted->check(replacement).issue==Resources::Issue::ok);
            auto next=std::make_unique<Timeline>(replacement,trusted);
            const auto cut=frame(boundary);
            const unsigned fade=(hz*5+500)/1000;
            auto renderNew=[&](unsigned at,float* dst,unsigned n,unsigned budget=0) {
                clap_event_transport_t t{};
                t.flags=CLAP_TRANSPORT_IS_PLAYING|CLAP_TRANSPORT_HAS_SECONDS_TIMELINE;
                t.song_pos_seconds=clap_sectime(at)*CLAP_SECTIME_FACTOR/hz;
                assert(next->render(&t,next->planRevision(),dst,n,budget)==Timeline::Result::ok);
            };
            assert(after.prime(*next,5,updated,{0})==Tempo::Result::ok);
            auto unguarded=std::make_unique<Timeline>(replacement);
            assert(after.prime(*unguarded,6,updated,{0,boundary})==Tempo::Result::ok);
            assert(clock.prime(timeline,timeline.planRevision()+boundary,events,{0,boundary})==Tempo::Result::ok);
            const auto base=timeline.planRevision();
            const auto version=base+4;
            std::vector<float> actual(pcm.size()),reference(pcm.size());
            clap_event_transport_t t{};
            t.flags=CLAP_TRANSPORT_IS_PLAYING|CLAP_TRANSPORT_HAS_SECONDS_TIMELINE;
            assert(timeline.render(&t,base,actual.data(),cut,0)==Timeline::Result::ok);
            const auto run=timeline.transportPass();
            assert(timeline.handoff(*unguarded,base,version,run,cut)==H::stale);
            assert(after.prime(*unguarded,version,updated,{0,boundary})==Tempo::Result::ok);
            assert(timeline.handoff(*unguarded,base,version,run,cut)==H::resourcesChanged);
            assert(timeline.handoffPrepared(*unguarded,base,version,run,cut)==H::resourcesChanged);
            unguarded.reset();
            assert(timeline.handoff(*next,base,version,run,cut)==H::stale);
            assert(after.prime(*next,version-3,updated,{0})==Tempo::Result::ok);
            assert(timeline.handoff(*next,base,version-3,run,cut)==H::missingAnchor);
            assert(next->prime(hz,version-2,{{frame(10),0x90,60,101}},{0,cut}));
            assert(timeline.handoff(*next,base,version-2,run,cut)==H::changedPast);
            assert(after.prime(*next,version-1,updated,{0,boundary})==Tempo::Result::ok);
            renderNew(0,reference.data(),unsigned(reference.size()));
            assert(after.prime(*next,version,updated,{0,boundary})==Tempo::Result::ok);
            assert(timeline.handoff(*next,base,version,run-1,cut)==H::transportChanged);
            assert(timeline.handoff(*next,base,version,run,cut+1)==H::notAligned);
            assert(timeline.handoff(*next,base,version,run,cut)==H::ok);
            assert(!timeline.hasPlan());
            for (unsigned i=cut;i<actual.size();i+=113)
                renderNew(i,actual.data()+i,std::min(113u,unsigned(actual.size()-i)));
            assert(std::equal(pcm.begin(),pcm.begin()+cut,actual.begin()));
            for (unsigned i=0;i<fade;++i) {
                const double x=double(i)/(fade-1),w=x*x*(3-2*x);
                const double expected=(1-w)*pcm[cut+i]+w*reference[cut+i];
                assert(std::abs(actual[cut+i]-expected)<1.e-6);
            }
            assert(std::equal(reference.begin()+cut+fade,reference.end(),actual.begin()+cut+fade));
            assert(actual!=pcm);
            std::array<float,512> again{};
            renderNew(cut+17,again.data(),again.size(),17);
            assert(std::equal(again.begin(),again.end(),actual.begin()+cut+17));
            const auto joined=actual;
            // Rewind before the old cut and publish a new revision there.
            // No tail from a discarded future may be heard on this pass.
            const auto earlier=frame(10);
            renderNew(0,actual.data(),earlier);
            Timeline::Edit replay;
            assert(after.stage(replay,version,version+1,10,updated)==Tempo::Result::ok);
            assert(next->apply(replay)==Timeline::Switch::ok);
            renderNew(earlier,actual.data()+earlier,unsigned(actual.size()-earlier));
            assert(actual==reference);
            std::cout<<"PASS timed revision "<<hz<<" Hz tick "<<boundary<<" fade "<<fade<<" seek exact\n";
            using Clock=std::chrono::steady_clock;
            for (unsigned width:{32,64,128}) {
                std::vector<double> times;
                const unsigned repeats=boundary==48 ? 32 : 1;
                for (unsigned r=0;r<repeats;++r) {
                    const auto id=std::max(timeline.planRevision(),next->planRevision())+1;
                    assert(clock.prime(timeline,id,events,{0,boundary})==Tempo::Result::ok);
                    if (boundary==48 && r+1==repeats) {
                        // The second boundary is in output frames, between ticks.
                        auto mapped=explicitMidi;
                        for (unsigned j=0;j<mapped.size();++j)
                            assert(after.frame(updated[j].tick,mapped[j].frame)==Tempo::Result::ok);
                        assert(next->prime(hz,id+1,mapped,{0,cut,cut+fade/3}));
                    } else assert(after.prime(*next,id+1,updated,{0,boundary})==Tempo::Result::ok);
                    assert(!timeline.prepareHandoffs(cut+1));
                    assert(timeline.prepareHandoffs(0)); // outgoing cut is a different anchor
                    t.song_pos_seconds=0;
                    assert(timeline.render(&t,id,actual.data(),cut,0)==Timeline::Result::ok);
                    const auto pass=timeline.transportPass();
                    assert(timeline.handoffPrepared(*next,id,id+1,pass,cut)==H::unprepared);
                    assert(next->prepareHandoffs(0));
                    assert(timeline.handoffPrepared(*next,id,id+1,pass,cut)==H::unprepared);
                    assert(next->prepareHandoffs(cut));
                    assert(timeline.handoffPrepared(*next,id,id+1,pass-1,cut)==H::transportChanged);
                    const auto start=Clock::now();
                    assert(timeline.handoffPrepared(*next,id,id+1,pass,cut)==H::ok);
                    renderNew(cut,actual.data()+cut,width);
                    times.push_back(std::chrono::duration<double,std::micro>(Clock::now()-start).count());
                    for (unsigned pos=cut+width;pos<actual.size();pos+=width)
                        renderNew(pos,actual.data()+pos,std::min(width,unsigned(actual.size()-pos)));
                    assert(actual==joined);
                    renderNew(cut+17,again.data(),again.size(),17);
                    assert(std::equal(again.begin(),again.end(),joined.begin()+cut+17));
                    if (boundary==48 && r+1==repeats) {
                        // Switch back while the first join is still audible.
                        // The former owner has retired and can be primed again.
                        const auto gap=fade/3,secondCut=cut+gap;
                        // The intermediate timeline also needs an outgoing
                        // checkpoint, prepared before it becomes active.
                        assert(timeline.prime(hz,id+2,explicitMidi,{0,secondCut}));
                        assert(timeline.prepareHandoffs(secondCut));
                        renderNew(cut,actual.data()+cut,gap);
                        const auto secondPass=next->transportPass();
                        assert(next->handoffPrepared(timeline,id+1,id+2,secondPass,secondCut)==H::ok);
                        for (unsigned pos=secondCut;pos<actual.size();pos+=width) {
                            t.song_pos_seconds=clap_sectime(pos)*CLAP_SECTIME_FACTOR/hz;
                            assert(timeline.render(&t,id+2,actual.data()+pos,
                                std::min(width,unsigned(actual.size()-pos)),0)==Timeline::Result::ok);
                        }
                        assert(std::equal(actual.begin(),actual.begin()+secondCut,joined.begin()));
                        for (unsigned j=0;j<fade;++j) {
                            const double x=double(j)/(fade-1),w=x*x*(3-2*x);
                            const double expected=(1-w)*joined[secondCut+j]+w*pcm[secondCut+j];
                            assert(std::abs(actual[secondCut+j]-expected)<1.e-6);
                        }
                        assert(std::equal(actual.begin()+secondCut+fade,actual.end(),pcm.begin()+secondCut+fade));
                        t.song_pos_seconds=clap_sectime(secondCut+17)*CLAP_SECTIME_FACTOR/hz;
                        assert(timeline.render(&t,id+2,again.data(),again.size(),17)==Timeline::Result::ok);
                        assert(std::equal(again.begin(),again.end(),actual.begin()+secondCut+17));
                        std::cout<<"PASS chained cut "<<hz<<" Hz "<<width<<" frames\n";
                    }
                }
                if (repeats>1) {
                    std::sort(times.begin(),times.end());
                    const auto missed=std::count_if(times.begin(),times.end(),
                        [&](double us){return us>1.e6*width/hz;});
                    std::cout<<"PASS prepared cut "<<hz<<" Hz "<<repeats<<" x "<<width
                             <<" median "<<times[times.size()/2]<<" max "<<times.back()
                             <<" us misses "<<missed<<"\n";
                }
            }
            next.reset();
            replacement->stop_processing(replacement);
            replacement->deactivate(replacement);
            auto altered=config;
            altered.scale+=.01;
            assert(api->select(replacement,&altered));
            assert(replacement->activate(replacement,hz,1,8192));
            auto difference=trusted->check(replacement);
            assert(difference.issue==Resources::Issue::mismatch && difference.field==OSTF_RESOURCE_BANK);
            auto refused=std::make_unique<Timeline>(replacement,trusted);
            assert(!refused->prime(hz,1,{}, {0}));
            refused.reset();
            replacement->deactivate(replacement);
            assert(match->unpin(replacement,1,0));
            altered.singer_version="another";
            assert(api->select(replacement,&altered) && replacement->activate(replacement,hz,1,8192));
            difference=trusted->check(replacement);
            assert(difference.issue==Resources::Issue::mismatch && difference.field==OSTF_RESOURCE_ID);
            replacement->deactivate(replacement);
            replacement->destroy(replacement);
            if (boundary==30 || boundary==106)
                std::cout<<"PASS timed resize "<<hz<<" cut "<<boundary<<" handoff and seek"<<std::endl;
        }
        {
            // Request the next singer while a three-unit note is held.
            // The two CC22 continuations still belong to program zero.
            using H=Timeline::Handoff;
            using Code=Resources::Issue;
            auto guest=config;
            guest.singer="guest";
            guest.scale=1.15;
            const ostf_live_identity_t wanted{"guest",guest.singer_version,guest.bank,guest.bank_version};
            auto* incoming=factory->create_plugin(factory,&host,desc->id);
            assert(incoming && incoming->init(incoming) && api->select(incoming,&config));
            assert(!match->pin(incoming,1,0,OSTF_VOICE_SYNTH,&lead));
            parts[0][0].lyrics=line.rows;
            std::vector<Tempo::Event> revisedEvents;
            assert(Recall::restore(incoming,&config,parts,line.events,revisedEvents).issue==Recall::Issue::ok);
            assert(programs->prepare(incoming,1,line.rows.data(),uint32_t(line.rows.size()),
                                     &guest,nullptr,nullptr,nullptr)==OSTF_LIVE_OK);
            assert(!match->pin(incoming,1,1,OSTF_VOICE_SYNTH,&wanted));
            parts[0][1].lyrics=line.rows;
            parts[0][1].alternateSynth=&guest;
            auto request=line.events;
            request.insert(request.begin()+1,{28,0xc0,1,0});
            assert(Recall::restore(incoming,&config,parts,request,revisedEvents).issue==Recall::Issue::ok);
            assert(incoming->activate(incoming,hz,1,8192) && incoming->start_processing(incoming));
            Resources::Reference selected;
            assert(Resources::capture(selected,incoming,65536).issue==Code::ok);
            Resources::Alternate choice,empty;
            auto wrong=wanted;
            wrong.bank_version="missing";
            assert(Resources::prepareAlternate(choice,trusted,selected,1,OSTF_VOICE_SYNTH,wrong).issue==Code::mismatch);
            assert(Resources::prepareAlternate(choice,trusted,selected,2,OSTF_VOICE_SYNTH,wanted).issue==Code::mismatch);
            assert(Resources::prepareAlternate(choice,trusted,selected,1,OSTF_VOICE_RECORDED,wanted).issue==Code::mismatch);
            assert(Resources::prepareAlternate(choice,trusted,selected,1,OSTF_VOICE_SYNTH,wanted).issue==Code::ok);
            auto incomingPlan=std::make_unique<Timeline>(incoming,selected);
            const auto base=timeline.planRevision()+1;
            const auto cut=frame(28);
            auto renderBlock=[&](Timeline& plan,unsigned pos,float* dest,unsigned n,unsigned budget=0) {
                clap_event_transport_t t{};
                t.flags=CLAP_TRANSPORT_IS_PLAYING|CLAP_TRANSPORT_HAS_SECONDS_TIMELINE;
                t.song_pos_seconds=clap_sectime(pos)*CLAP_SECTIME_FACTOR/hz;
                assert(plan.render(&t,plan.planRevision(),dest,n,budget)==Timeline::Result::ok);
            };
            // Independent reference: only select the alternative at the
            // following physical attack, after both CC22s.
            auto delayed=events;
            delayed.insert(delayed.begin()+3,{100,0xc0,1,0});
            assert(clock.prime(*incomingPlan,1,delayed,{0})==Tempo::Result::ok);
            std::vector<float> actual(pcm.size()),expected(pcm.size());
            renderBlock(*incomingPlan,0,expected.data(),unsigned(expected.size()));
            assert(std::equal(pcm.begin(),pcm.begin()+frame(100),expected.begin()));
            assert(!std::equal(pcm.begin()+frame(110),pcm.begin()+frame(130),expected.begin()+frame(110)));
            assert(clock.prime(timeline,base,events,{0,28})==Tempo::Result::ok);
            assert(timeline.prepareHandoffs(0));
            renderBlock(timeline,0,actual.data(),cut);
            const auto pass=timeline.transportPass();
            assert(clock.prime(*incomingPlan,base+1,delayed,{0,28})==Tempo::Result::ok);
            assert(incomingPlan->prepareHandoffs(cut));
            assert(timeline.handoffAlternate(*incomingPlan,base,base+1,pass,cut,choice)==H::selection);
            assert(clock.prime(*incomingPlan,base+2,revisedEvents,{0,28,48,100})==Tempo::Result::ok);
            assert(incomingPlan->prepareHandoffs(cut));
            assert(timeline.handoffPrepared(*incomingPlan,base,base+2,pass,cut)==H::resourcesChanged);
            assert(timeline.handoffAlternate(*incomingPlan,base,base+2,pass,cut,empty)==H::resourcesChanged);
            assert(timeline.handoffAlternate(*incomingPlan,base,base+2,pass,cut,choice)==H::ok);
            for (unsigned at=cut;at<actual.size();at+=32)
                renderBlock(*incomingPlan,at,actual.data()+at,std::min(32u,unsigned(actual.size()-at)));
            assert(actual==expected);
            for (auto anchor:{28,48,100}) {
                std::array<float,1024> replay{};
                renderBlock(*incomingPlan,frame(anchor),replay.data(),replay.size());
                assert(std::equal(replay.begin(),replay.end(),expected.begin()+frame(anchor)));
            }
            for (unsigned when:{40,100}) {
                auto same=events;
                same.insert(same.begin()+(when==40?1:3),{when,0xc0,1,0});
                const auto id=incomingPlan->planRevision()+1;
                // No earlier outgoing checkpoint was reserved at this cut.
                assert(clock.prime(timeline,id,events,{0})==Tempo::Result::ok);
                assert(clock.prime(*incomingPlan,id+1,same,{0,when})==Tempo::Result::ok);
                const unsigned at=frame(when);
                assert(incomingPlan->prepareHandoffs(at));
                renderBlock(timeline,0,actual.data(),at);
                assert(timeline.handoffAlternate(*incomingPlan,id,id+1,timeline.transportPass(),at,choice)==H::ok);
                renderBlock(*incomingPlan,at,actual.data()+at,unsigned(actual.size()-at));
                assert(actual==expected);
            }
            {
                const auto id=incomingPlan->planRevision()+1;
                auto initial=events;
                initial.insert(initial.begin(),{0,0xc0,1,0});
                auto back=initial;
                back.insert(back.begin()+2,{28,0xc0,0,0});
                auto again=back;
                again.insert(again.begin()+6,{120,0xc0,1,0});
                auto delayedBack=initial;
                delayedBack.insert(delayedBack.begin()+4,{100,0xc0,0,0});
                delayedBack.insert(delayedBack.end()-2,{160,0xc0,1,0});
                using R=Tempo::Result;
                assert(clock.prime(*incomingPlan,id,delayedBack,{0})==R::ok);
                renderBlock(*incomingPlan,0,expected.data(),unsigned(expected.size()));
                assert(clock.prime(*incomingPlan,id+1,initial,{0})==R::ok);
                const auto routes=incomingPlan->routing();
                Timeline::Edit a,b;
                assert(clock.stageSelection(a,id+1,id+2,28,back,routes,1,0,OSTF_VOICE_SYNTH,lead)==R::ok);
                assert(clock.stageSelection(b,id+2,id+3,120,again,routes,1,1,OSTF_VOICE_SYNTH,wanted)==R::ok);
                renderBlock(*incomingPlan,0,actual.data(),frame(28));
                assert(incomingPlan->apply(a)==Timeline::Switch::ok);
                renderBlock(*incomingPlan,frame(28),actual.data()+frame(28),frame(120)-frame(28));
                assert(incomingPlan->apply(b)==Timeline::Switch::ok);
                renderBlock(*incomingPlan,frame(120),actual.data()+frame(120),unsigned(actual.size()-frame(120)));
                assert(actual==expected);
                for (unsigned from:{120,28,0}) {
                    const auto at=frame(from);
                    renderBlock(*incomingPlan,at,actual.data()+at,unsigned(actual.size()-at));
                    assert(actual==expected);
                }
                std::cout<<"PASS reselect synth "<<hz<<" Hz B/A/B over CC22 and tempo, 3 seeks"<<std::endl;
            }
            {
                using History=ostf_example::LiveHistory;
                using R=Timeline::Result;
                auto third=config;
                third.singer="third";
                third.scale=.87;
                const ostf_live_identity_t name{"third",third.singer_version,third.bank,third.bank_version};
                auto* extra=factory->create_plugin(factory,&host,desc->id);
                assert(extra && extra->init(extra) && api->select(extra,&third));
                assert(!match->pin(extra,1,0,OSTF_VOICE_SYNTH,&name));
                Recall::Parts only{};
                only[0][0].lyrics=line.rows;
                std::vector<Tempo::Event> song;
                assert(Recall::restore(extra,&third,only,line.events,song).issue==Recall::Issue::ok);
                assert(extra->activate(extra,hz,1,8192) && extra->start_processing(extra));
                Resources::Reference assets;
                assert(Resources::capture(assets,extra,65536).issue==Code::ok);
                {
                    auto finalPlan=std::make_unique<Timeline>(extra,assets);
                    const auto version=incomingPlan->planRevision()+1;
                    const unsigned length=frame(500),stride=frame(196);
                    auto first=events;
                    first.insert(first.begin(),{0,0xc0,1,0});
                    assert(clock.prime(*incomingPlan,version,first,{0,100,196})==Tempo::Result::ok);
                    assert(clock.prime(timeline,version,events,{0,100,196})==Tempo::Result::ok);
                    assert(clock.prime(*finalPlan,version,song,{0,100,196})==Tempo::Result::ok);
                    History history(81);
                    assert(!history.append(*incomingPlan,version,0,frame(201)));
                    assert(!history.append(*incomingPlan,version-1,0,length));
                    std::vector<float> mix(length+2*stride),sample(length),previous;
                    unsigned start=0;
                    for (auto* plan:{incomingPlan.get(),&timeline,finalPlan.get()}) {
                        renderBlock(*plan,0,sample.data(),length);
                        assert(sample!=previous);
                        previous=sample;
                        for (unsigned i=0;i<length;++i) mix[start+i]+=sample[i];
                        assert(history.append(*plan,version,start,length));
                        assert(!history.append(*plan,version,start,length));
                        start+=stride;
                    }
                    clap_event_transport_t t{};
                    t.flags=CLAP_TRANSPORT_IS_PLAYING|CLAP_TRANSPORT_HAS_SECONDS_TIMELINE;
                    auto seconds=[&](unsigned i){return clap_sectime(i)*CLAP_SECTIME_FACTOR/hz;};
                    std::vector<float> out(mix.size());
                    for (unsigned i=0;i<out.size();i+=113) {
                        t.song_pos_seconds=seconds(i);
                        assert(history.render(&t,81,out.data()+i,std::min(113u,unsigned(out.size()-i)),0)==R::ok);
                    }
                    assert(mix==out);
                    for (unsigned at:{2*stride,stride,0u}) {
                        t.song_pos_seconds=seconds(at);
                        assert(history.render(&t,81,out.data(),2048,length*3)==R::ok);
                        assert(std::equal(out.begin(),out.begin()+2048,mix.begin()+at));
                    }
                    t.flags|=CLAP_TRANSPORT_IS_LOOP_ACTIVE;
                    const auto left=stride-250,right=2*stride+1500;
                    t.loop_start_seconds=seconds(left);
                    t.loop_end_seconds=seconds(right);
                    t.song_pos_seconds=seconds(right-7);
                    assert(history.render(&t,81,out.data(),unsigned(out.size()),length*6)==R::ok);
                    for (unsigned i=0;i<out.size();++i)
                        assert(out[i]==mix[left+(right-7-left+i)%(right-left)]);
                    assert(!history.select(stride,1));
                    auto muted=[&](){return std::all_of(out.begin(),out.end(),[](float x){return x==0;});};
                    assert(history.render(&t,81,out.data(),unsigned(out.size()),0)==R::tooFar && muted());
                    assert(clock.prime(*finalPlan,version+1,song,{0})==Tempo::Result::ok);
                    out.front()=1;
                    assert(history.render(&t,81,out.data(),unsigned(out.size()))==R::stale && muted());
                    std::cout<<"PASS history "<<hz<<" Hz 3 singers, overlap, 3 seeks, loop, stale"<<std::endl;
                }
                extra->stop_processing(extra);
                extra->deactivate(extra);
                extra->destroy(extra);
            }
            incomingPlan.reset();
            incoming->stop_processing(incoming);
            incoming->deactivate(incoming);
            auto other=config;
            other.scale+=.02;
            assert(api->select(incoming,&other) && incoming->activate(incoming,hz,1,8192));
            Resources::Reference tampered;
            assert(Resources::capture(tampered,incoming,65536).issue==Code::ok);
            assert(Resources::prepareAlternate(choice,trusted,tampered,1,OSTF_VOICE_SYNTH,wanted).issue==Code::mismatch);
            incoming->deactivate(incoming);
            incoming->destroy(incoming);
            std::cout<<"PASS alternate "<<hz<<" Hz held CC22, next attack, 3 seeks and rejection"<<std::endl;
        }
        std::cout<<"PASS resources "<<hz<<" Hz bank, version, budget, guard and tempo\n";
        voice->stop_processing(voice);voice->deactivate(voice);voice->destroy(voice);
        std::cout<<"PASS phrase "<<hz<<" Hz 5 units, tempo, stale, 3 seeks, "<<pcm.size()<<" samples\n";
    }
    auto render=[&](unsigned width){
        p->reset(p);
        // Include the 48 kHz loop exit, release and fade even at 96 kHz.
        std::vector<float> audio(9216);
        Input score;
        score.add(37,0x90,60,90);
        score.add(560,0x91,67,75);
        score.add(1057,0xb0,11,41);
        score.add(2023,0xe1,0,80);
        score.add(3301,0xb1,64,127);
        score.add(3588,0x81,67,0);
        score.add(4629,0xb1,64,0);
        score.add(5013,0x90,60,0);
        for (unsigned i=0;i<audio.size();i+=width) {
            const auto n=std::min(width,unsigned(audio.size())-i);
            input.events.clear();
            for (auto m:score.events) if (m.header.time>=i && m.header.time<i+n) {
                m.header.time-=i;
                input.events.push_back(m);
            }
            assert(process(audio.data()+i,n)==CLAP_PROCESS_CONTINUE);
        }
        assert(std::all_of(audio.begin(),audio.begin()+37,[](float x){return x==0;}));
        assert(std::any_of(audio.begin()+37,audio.begin()+560,[](float x){return std::abs(x)>.001f;}));
        assert(std::all_of(audio.end()-256,audio.end(),[](float x){return x==0;}));
        return audio;
    };
    auto sing=[&](unsigned width,bool change=false) {
        p->reset(p);
        std::vector<float> audio(9216);
        Input score;
        score.add(3,0x90,61,100); // reject without consuming "sa"
        score.add(37,0x90,60,90);
        score.add(1350,0xb0,11,86);
        if (change) {
            score.add(1900,0xc0,1,0);
            score.add(1901,0xc0,3,0); // unsupported program retains 1
            score.add(1902,0xc1,1,0); // independent channel has no alternate
        }
        score.add(3100,0x91,57,80);
        score.add(3700,0x90,62,110);
        score.add(3701,0x80,60,0);
        score.add(4120,0x81,57,0);
        score.add(6100,0x90,62,0);
        if (change) score.add(6370,0xc0,0,0);
        score.add(6370,0x90,64,100);
        score.add(7810,0x80,64,0);
        score.add(8130,0x90,65,100); // exhausted
        unsigned mismatched=0,exhausted=0,rejections=0;
        ostf_live_progress_t state{};
        for (unsigned i=0;i<audio.size();i+=width) {
            const auto n=std::min(width,unsigned(audio.size())-i);
            input.events.clear();
            for (auto m:score.events) if (m.header.time>=i && m.header.time<i+n) {
                m.header.time-=i;
                input.events.push_back(m);
            }
            assert(process(audio.data()+i,n)==CLAP_PROCESS_CONTINUE);
            assert(lyrics->progress(p,1,&state));
            for (unsigned ch:{1u,2u}) {
                uint32_t program=0,rejected=0;
                assert(programs->status(p,ch,&program,&rejected));
                rejections+=rejected;
                assert(program==unsigned(change && ch==1 && i+n>1900 && i+n<=6370));
            }
            mismatched+=state.mismatched;
            exhausted+=state.exhausted;
        }
        assert(rejections==(change?2u:0u));
        assert(state.next==3 && mismatched==1 && exhausted==1);
        assert(lyrics->progress(p,2,&state) && state.next==1);
        assert(std::all_of(audio.begin(),audio.begin()+37,[](float x){return x==0;}));
        assert(std::any_of(audio.begin()+37,audio.begin()+880,[](float x){return std::abs(x)>.0001f;}));
        return audio;
    };
    for (unsigned hz:{44100,48000,96000}) {
        assert(api->select(p,&config));
        assert(p->activate(p,hz,1,9216) && !api->select(p,&config) && p->start_processing(p));
        auto ref=render(9216);
        assert(ref==render(113) && ref==render(257));
        float buf[256]{};
        input.events.clear();
        input.add(0,0x90,35,100);
        assert(process(buf,256)==CLAP_PROCESS_CONTINUE && api->outside_keys(p)==1);
        assert(std::all_of(buf,buf+256,[](float x){return x==0;}));
        input.add(256,0x90,60,100);
        assert(process(buf,256)==CLAP_PROCESS_ERROR);
        input.events.clear();
        input.add(0,0x90,60,100);
        input.add(0,0x91,67,80);
        assert(process(buf,256)==CLAP_PROCESS_CONTINUE);
        input.events.clear();
        using Clock=std::chrono::steady_clock;
        std::vector<double> times(2000);
        for (auto& t:times) {
            const auto start=Clock::now();
            const auto status=process(buf,256);
            t=std::chrono::duration<double,std::micro>(Clock::now()-start).count();
            assert(status==CLAP_PROCESS_CONTINUE);
        }
        std::sort(times.begin(),times.end());
        const double budget=256e6/hz;
        std::cout<<hz<<" Hz, 2 held channels x 256, 2000 calls, us median "<<times[999]
                 <<" p99 "<<times[1979]<<" max "<<times.back()<<" over budget "
                 <<times.end()-std::upper_bound(times.begin(),times.end(),budget)<<"\n";
        p->reset(p);
        assert(process(buf,256)==CLAP_PROCESS_CONTINUE);
        assert(std::all_of(buf,buf+256,[](float x){return x==0;}));
        p->stop_processing(p);
        p->deactivate(p);
        auto bad=config;
        bad.ipa[0]="?";
        assert(!api->select(p,&bad));
        assert(p->activate(p,hz,1,9216) && p->start_processing(p));
        assert(render(257)==ref);
        p->stop_processing(p); p->deactivate(p);
        auto changed=config;
        changed.ipa[1]="u";
        assert(api->select(p,&changed));
        assert(p->activate(p,hz,1,9216) && p->start_processing(p));
        const auto otherPhone=render(113);
        assert(std::equal(ref.begin(),ref.begin()+560,otherPhone.begin()));
        assert(!std::equal(ref.begin()+560,ref.begin()+3301,otherPhone.begin()+560));
        p->stop_processing(p); p->deactivate(p);
        auto alt=config;
        alt.singer="other"; alt.scale=1.09;
        assert(api->select(p,&alt));
        assert(p->activate(p,hz,1,9216) && p->start_processing(p));
        const auto otherVoice=render(257);
        assert(!std::equal(ref.begin()+37,ref.begin()+560,otherVoice.begin()+37));
        p->stop_processing(p); p->deactivate(p);
        // UTF-8 display "sa", reading "ka", and an explicit IPA override.
        ostf_live_unit_t units[]={
            {60,"\xe3\x81\x95",nullptr,"ja",nullptr,nullptr,960,17,0},
            {62,"display","\xe3\x81\x8b","ja",nullptr,nullptr,-1,23,4800},
            {64,"text","ignored","ja",nullptr,"i",0,0,0}};
        const ostf_live_unit_t second{57,"line 2",nullptr,"ja",nullptr,"u",0,0,0};
        uint32_t failed=0;
        const auto prepared=lyrics->prepare(p,1,units,3,&failed);
        if (prepared!=OSTF_LIVE_OK) std::cerr<<"prepare issue "<<prepared<<" row "<<failed<<"\n";
        assert(prepared==OSTF_LIVE_OK && failed==UINT32_MAX);
        assert(lyrics->prepare(p,2,&second,1,nullptr)==OSTF_LIVE_OK);
        assert(lyrics->pickup(p,1,0)==960 && lyrics->pickup(p,1,1)==1600 &&
               lyrics->pickup(p,1,2)==0 && lyrics->pickup(p,1,3)==UINT32_MAX);
        auto manual=units[1];
        manual.onset="k"; manual.nucleus="a";
        units[1].pickup=1;
        assert(lyrics->prepare(p,1,units,3,&failed)==OSTF_LIVE_TIMING && failed==1);
        units[1]=manual;
        units[1].onset="?";
        assert(lyrics->prepare(p,1,units,3,&failed)==OSTF_LIVE_ONSET && failed==1);
        units[1]=manual;
        assert(lyrics->prepare(p,1,units,1024,&failed)==OSTF_LIVE_LIMIT && failed==UINT32_MAX);
        assert(p->activate(p,hz,1,9216) && p->start_processing(p));
        assert(lyrics->prepare(p,1,nullptr,0,&failed)==OSTF_LIVE_ACTIVE);
        const auto kana=sing(9216);
        assert(kana==sing(113) && kana==sing(257));
        p->reset(p);
        input.events.clear();
        input.add(0,0x90,60,90);
        input.add(256,0x90,62,90);
        assert(process(buf,256)==CLAP_PROCESS_ERROR);
        ostf_live_progress_t progress{};
        assert(lyrics->progress(p,1,&progress) && progress.next==0);
        p->stop_processing(p); p->deactivate(p);
        uint32_t row=0;
        const auto install=[&](){return programs->prepare(p,1,units,3,&config,nullptr,nullptr,&row);};
        assert(install()==OSTF_LIVE_OK && programs->pickup(p,1,1)==1600);
        units[1].key=63;
        assert(install()==OSTF_LIVE_KEY && row==1);
        units[1]=manual;
        units[1].nucleus="i";
        assert(install()==OSTF_LIVE_SEQUENCE && row==1);
        units[1]=manual;
        assert(p->activate(p,hz,1,9216) && p->start_processing(p));
        assert(install()==OSTF_LIVE_ACTIVE);
        checkSeek(hz,60,62,false,960);
        const auto switched=sing(9216,true);
        assert(switched==sing(113,true) && switched==sing(257,true));
        assert(std::equal(kana.begin(),kana.begin()+3700,switched.begin()));
        assert(!std::equal(kana.begin()+3700,kana.begin()+6100,switched.begin()+3700));
        assert(std::equal(kana.begin()+7000,kana.end(),switched.begin()+7000));
        assert(sing(113)==kana);
        input.events.clear();
        input.add(0,0xc0,1,0);
        input.add(256,0x90,60,100);
        assert(process(buf,256)==CLAP_PROCESS_ERROR);
        uint32_t program=1,rejected=0;
        assert(programs->status(p,1,&program,&rejected) && !program);
        p->stop_processing(p); p->deactivate(p);
        units[0].onset="s"; units[0].nucleus="a";
        assert(lyrics->prepare(p,1,units,3,&failed)==OSTF_LIVE_OK);
        assert(p->activate(p,hz,1,9216) && p->start_processing(p));
        assert(programs->pickup(p,1,0)==UINT32_MAX);
        assert(!seek->restore(p,&previous,71,(INT64_C(1)<<54)+2048));
        assert(sing(257)==kana);
        p->stop_processing(p); p->deactivate(p);
        assert(api->select(p,&config));
        assert(p->activate(p,hz,1,9216) && p->start_processing(p));
        assert(sing(113)!=kana);
        p->stop_processing(p); p->deactivate(p);
        assert(lyrics->prepare(p,1,nullptr,0,nullptr)==OSTF_LIVE_OK);
        assert(lyrics->prepare(p,2,nullptr,0,nullptr)==OSTF_LIVE_OK);
        assert(p->activate(p,hz,1,9216) && p->start_processing(p));
        assert(render(257)==ref);
        p->stop_processing(p); p->deactivate(p);
        std::cout<<"PASS program 0/1/0, dynamic lyrics, kana/reading/IPA, two channels, 113/257, rebuild, reset, rejects\n";
        std::cout<<"PASS dynamic CLAP MIDI, 113/257 parity, reset, invalid IPA, channel IPA, selection\n";
    }
    p->destroy(p);
    entry->deinit();
    FreeLibrary(dll);
}
