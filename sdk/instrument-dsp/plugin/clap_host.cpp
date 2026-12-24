// Standalone Windows host. The track example uses the C event type. No DSP linkage.
#define WIN32_LEAN_AND_MEAN
#define NOMINMAX
#include <windows.h>
#include <clap/clap.h>
#include <algorithm>
#include <cmath>
#include <cstring>
#include <fstream>
#include <iostream>
#include <vector>
#define CHECK(x) do { if (!(x)) { std::cerr<<"failure at "<<__LINE__<<": "<<#x<<"\n"; return 1; } } while(0)

#include "clap_controls_test.hpp"
struct Queue {
    std::vector<clap_event_midi_t> items;
    clap_input_events_t api{this,
        [](const clap_input_events_t *e){return uint32_t(static_cast<Queue*>(e->ctx)->items.size());},
        [](const clap_input_events_t *e,uint32_t n)->const clap_event_header_t* {
            return &static_cast<Queue*>(e->ctx)->items.at(n).header;
        }};
    void add(uint32_t pos,int op,int a,int b=0) {
        items.push_back({{sizeof(clap_event_midi_t),pos,CLAP_CORE_EVENT_SPACE_ID,CLAP_EVENT_MIDI,0},
                         0,{uint8_t(op),uint8_t(a),uint8_t(b)}});
    }
};

#include "clap_timing.hpp"
#include "clap_device.hpp"

int main(int argc,char **argv) {
    const bool periodic=argc==3 && !std::strcmp(argv[1],"--wasapi-period");
    const bool recover=argc==2 && !std::strcmp(argv[1],"--wasapi-recover");
    const bool fail=argc==2 && !std::strcmp(argv[1],"--wasapi-recovery-fail");
    const bool parallel=argc==2 && !std::strcmp(argv[1],"--wasapi-parallel");
    const bool retained=parallel || (argc==2 && !std::strcmp(argv[1],"--wasapi-restart-retained"));
    const bool loop=retained || (argc==2 && !std::strcmp(argv[1],"--wasapi-restart-loop"));
    const bool automated=loop || recover || fail || (argc==2 && !std::strcmp(argv[1],"--wasapi-automation-restart"));
    const bool reroute=automated || (argc==2 && !std::strcmp(argv[1],"--wasapi-reroute"));
    const bool seek=argc==3 && !std::strcmp(argv[1],"--wasapi-mix-seek");
    const bool blocks=seek || (argc==3 && !std::strcmp(argv[1],"--wasapi-mix-blocks"));
    const bool pan=blocks || (argc==3 && !std::strcmp(argv[1],"--wasapi-mix-pan"));
    const bool fades=pan || (argc==3 && !std::strcmp(argv[1],"--wasapi-mix-fades"));
    const bool controlled=fades || (argc==3 && !std::strcmp(argv[1],"--wasapi-mix-controls"));
    const bool mix=controlled || (argc==3 && !std::strcmp(argv[1],"--wasapi-mix"));
    const bool tracks=mix || (argc==2 && !std::strcmp(argv[1],"--wasapi-tracks"));
    const bool pedals=argc==2 && !std::strcmp(argv[1],"--wasapi-pedals");
    const auto workload=seek ? Workload::mixSeek : blocks ? Workload::mixBlocks : pan ? Workload::mixPan : fades ? Workload::mixFades : controlled ? Workload::mixControls : mix ? Workload::mix : parallel ? Workload::parallel : retained ? Workload::retained : loop ? Workload::restartLoop : fail ? Workload::recoveryFail : recover ? Workload::recover : automated ? Workload::automated : reroute ? Workload::reroute : tracks ? Workload::tracks : pedals ? Workload::pedals : Workload::standard;
    const bool sliced=reroute || tracks || pedals || (argc==3 && !std::strcmp(argv[1],"--wasapi-slice"));
    unsigned requested=(reroute || (tracks && !mix) || pedals) ? 128u : 0u;
    if (argc==3 && (periodic || sliced)) {
        for (unsigned n:{64u,128u,256u}) if (std::to_string(n)==argv[2]) requested=n;
        CHECK(requested || (periodic && !std::strcmp(argv[2],"min")));
    }
    const bool paced=argc==2 && !std::strcmp(argv[1],"--paced");
    const bool sustained=argc==2 && !std::strcmp(argv[1],"--wasapi-mmcss-long");
    const bool mmcss=sliced || periodic || sustained || (argc==2 && !std::strcmp(argv[1],"--wasapi-mmcss"));
    const bool device=mmcss || (argc==2 && !std::strcmp(argv[1],"--wasapi"));
    CHECK(argc==1 || device || paced || (argc==2 && !std::strcmp(argv[1],"--timing")));
    auto lib=LoadLibraryW(L".\\OSTFSynth.clap");
    CHECK(lib);
    auto entry=reinterpret_cast<const clap_plugin_entry_t*>(GetProcAddress(lib,"clap_entry"));
    CHECK(entry && entry->init("OSTFSynth.clap"));
    auto f=static_cast<const clap_plugin_factory_t*>(entry->get_factory(CLAP_PLUGIN_FACTORY_ID));
    CHECK(f && f->get_plugin_count(f)==1);
    auto desc=f->get_plugin_descriptor(f,0);
    CHECK(desc && !std::strcmp(desc->id,"org.ostf.instrument.synth"));
    clap_host_t host{CLAP_VERSION,nullptr,"Instrument probe","OSTF","https://github.com/yoh-nak","1",
        [](const clap_host_t*,const char*)->const void* {return nullptr;},
        [](const clap_host_t*){},[](const clap_host_t*){},[](const clap_host_t*){}};
    auto p=f->create_plugin(f,&host,desc->id);
    CHECK(p && p->init(p));
    auto notes=static_cast<const clap_plugin_note_ports_t*>(p->get_extension(p,CLAP_EXT_NOTE_PORTS));
    auto audio=static_cast<const clap_plugin_audio_ports_t*>(p->get_extension(p,CLAP_EXT_AUDIO_PORTS));
    clap_note_port_info_t note{};
    clap_audio_port_info_t bus{};
    CHECK(notes && notes->get(p,0,true,&note) && note.preferred_dialect==CLAP_NOTE_DIALECT_MIDI);
    CHECK(audio && audio->get(p,0,false,&bus) && bus.channel_count==2);
    CHECK(p->activate(p,48000,1,sliced ? requested : 8192) && p->start_processing(p));
    float left[8192]{},right[8192]{};
    float *channels[]={left,right};
    clap_audio_buffer_t output{channels,nullptr,2,0,0};
    Queue q,score;
    clap_process_t b{};
    b.steady_time=-1;
    b.audio_outputs=&output;
    b.audio_outputs_count=1;
    b.in_events=&q.api;
    if (argc>1) {
        int status=0;
        if (device) status=device_run(p,b,q,mmcss,sustained,periodic,sliced,workload,requested,f,&host,desc->id);
        else for (unsigned width:{64u,128u,256u,480u})
            CHECK(!measure_blocks(p,b,q,width,paced));
        p->stop_processing(p);
        p->deactivate(p);
        p->destroy(p);
        entry->deinit();
        CHECK(FreeLibrary(lib));
        return status;
    }
    b.frames_count=8192;
    q.add(4096,0x90,69,100);
    CHECK(p->process(p,&b)==CLAP_PROCESS_CONTINUE);
    CHECK(std::all_of(left,left+4096,[](float x){return x==0;}) && left[4097]!=0);
    p->stop_processing(p);
    CHECK(p->start_processing(p));
    q.items.clear();
    CHECK(p->process(p,&b)==CLAP_PROCESS_CONTINUE && left[0]!=0);
    for (int k=0;k<257;k++) q.add(0,0x90,60,100);
    CHECK(p->process(p,&b)==CLAP_PROCESS_ERROR && output.constant_mask==3);
    q.items.clear();
    CHECK(p->process(p,&b)==CLAP_PROCESS_CONTINUE);
    for (int k=0;k<8192;k++) CHECK(left[k]==0 && right[k]==0);
    q.add(7,0x90,60,100);
    q.add(6,0x80,60);
    CHECK(p->process(p,&b)==CLAP_PROCESS_ERROR);
    q.items.clear();
    q.add(0,0x90,69,100);
    CHECK(p->process(p,&b)==CLAP_PROCESS_CONTINUE);
    p->reset(p);
    for (int ch=0;ch<4;ch++) {
        score.add(0,192+ch,ch);
        int keys[]={57,64,69,72,76,72,69,64};
        for (int j=0;j<8;j++) {
            unsigned at=ch*96000+j*10800;
            score.add(at,144+ch,keys[j],105);
            score.add(at+9000,128+ch,keys[j]);
        }
        int bass[]={57,53,60,55},delta[]={0,7,12,16};
        for (int j=0;j<4;j++) {
            unsigned at=384000+j*48000+ch*840;
            int key=bass[j]+delta[ch];
            score.add(at,144+ch,key,92);
            score.add(at+43200,128+ch,key);
        }
    }
    std::stable_sort(score.items.begin(),score.items.end(),
        [](const auto &a,const auto &b){return a.header.time<b.header.time;});
    std::ofstream wav("clap-demo.wav",std::ios::binary);
    auto word=[&](uint32_t v,int size=4){wav.write(reinterpret_cast<const char*>(&v),size);};
    wav.write("RIFF",4); word(36+576000*4); wav.write("WAVEfmt ",8);
    word(16); word(1,2); word(2,2); word(48000); word(192000); word(4,2); word(16,2);
    wav.write("data",4); word(576000*4);
    unsigned widths[]={1,63,128,257,512,4096,4097,8192};
    size_t k=0;
    unsigned index=0;
    for (unsigned at=0;at<576000;) {
        unsigned n=std::min(widths[index++%8],576000-at);
        q.items.clear();
        while (k<score.items.size() && score.items[k].header.time<at+n) {
            auto m=score.items[k++];
            m.header.time-=at;
            q.items.push_back(m);
        }
        b.frames_count=n;
        CHECK(p->process(p,&b)==CLAP_PROCESS_CONTINUE && output.constant_mask==0);
        for (unsigned j=0;j<n;j++) for (auto c:channels) {
            CHECK(std::isfinite(c[j]) && std::abs(c[j])<=1);
            word(uint16_t(int(std::nearbyint(double(c[j])*32767))),2);
        }
        at+=n;
    }
    wav.close();
    CHECK(wav && k==100);
    auto state=static_cast<const clap_plugin_state_t*>(p->get_extension(p,CLAP_EXT_STATE));
    CHECK(state);
    q.items.clear();
    for (int c=0;c<16;c++) {
        q.add(0,192+c,c%4);
        q.add(0,176+c,7,110-c);
        q.add(0,176+c,10,4+c*8);
        q.add(0,176+c,11,120-c);
        q.add(0,176+c,74,30+c*5);
        q.add(0,176+c,72,10+c*7);
    }
    q.add(1,0xbf,64,127);
    q.add(2,0xef,0,0);
    q.add(3,0x9f,48,100);
    b.frames_count=64; // save while ramps and a note are active
    CHECK(p->process(p,&b)==CLAP_PROCESS_CONTINUE);
    std::ofstream file("setup.bin",std::ios::binary);
    clap_ostream_t stream{&file,[](const clap_ostream_t *s,const void *data,uint64_t n)->int64_t {
        auto &out=*static_cast<std::ofstream*>(s->ctx);
        auto size=std::min<uint64_t>(n,7);
        out.write(static_cast<const char*>(data),size);
        return out ? int64_t(size) : -1;
    }};
    CHECK(state->save(p,&stream));
    file.close();
    CHECK(file);
    p->reset(p);
    q.items.clear();
    std::ofstream midi("recall.events");
    for (int c=0;c<16;++c) {
        unsigned at=127*c;
        q.add(at,144+c,48+c,90);
        midi<<at<<" "<<144+c<<" "<<48+c<<" 90\n";
    }
    for (int c=0;c<16;++c) {
        unsigned at=2048+63*c;
        q.add(at,128+c,48+c);
        midi<<at<<" "<<128+c<<" "<<48+c<<" 0\n";
    }
    midi.close();
    CHECK(midi);
    b.frames_count=8192;
    CHECK(p->process(p,&b)==CLAP_PROCESS_CONTINUE);
    std::ofstream pcm("recall.f32",std::ios::binary);
    for (auto channel:channels) pcm.write(reinterpret_cast<char*>(channel),8192*sizeof(float));
    pcm.close();
    CHECK(pcm);
    p->stop_processing(p);
    p->deactivate(p);
    p->destroy(p);
    CHECK(!compare_controls(f,host,desc->id));
    entry->deinit();
    CHECK(FreeLibrary(lib));
    std::cout<<"576000 frames, 100 MIDI events, stop/resume, reset and overflow OK\n";
}
