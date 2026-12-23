// Independent host-side regression, included by clap_host.cpp. No synth linkage.
#pragma once
#include <array>

struct Automation {
    std::vector<clap_event_param_value_t> values;
    std::vector<clap_event_midi_t> midi;
    std::vector<const clap_event_header_t*> ordered;
    std::vector<clap_event_param_value_t> replies;
    clap_input_events_t in{this,
        [](const clap_input_events_t *e){return uint32_t(static_cast<Automation*>(e->ctx)->ordered.size());},
        [](const clap_input_events_t *e,uint32_t n){return static_cast<Automation*>(e->ctx)->ordered.at(n);}};
    clap_output_events_t out{this,[](const clap_output_events_t *e,const clap_event_header_t *h){
        if (h->type!=CLAP_EVENT_PARAM_VALUE || h->size!=sizeof(clap_event_param_value_t)) return false;
        static_cast<Automation*>(e->ctx)->replies.push_back(*reinterpret_cast<const clap_event_param_value_t*>(h));
        return true;
    }};
    void param(unsigned frame,unsigned id,double value) {
        clap_event_param_value_t v{};
        v.header={sizeof v,frame,CLAP_CORE_EVENT_SPACE_ID,CLAP_EVENT_PARAM_VALUE,0};
        v.param_id=id;
        v.note_id=v.port_index=v.channel=v.key=-1;
        v.value=value;
        values.push_back(v);
    }
    void message(unsigned frame,unsigned status,unsigned a,unsigned b) {
        midi.push_back({{sizeof(clap_event_midi_t),frame,CLAP_CORE_EVENT_SPACE_ID,CLAP_EVENT_MIDI,0},
                        0,{uint8_t(status),uint8_t(a),uint8_t(b)}});
    }
    void prepare() {
        ordered.clear();
        replies.clear();
        for (auto &v:values) ordered.push_back(&v.header);
        for (auto &m:midi) ordered.push_back(&m.header);
        std::stable_sort(ordered.begin(),ordered.end(),[](auto a,auto b){return a->time<b->time;});
    }
};

static int compare_controls(const clap_plugin_factory_t *factory,const clap_host_t &host,const char *id) {
    std::array<float,8192> refL{},refR{};
    for (unsigned mode=0;mode<2;mode++) {
        auto p=factory->create_plugin(factory,&host,id);
        CHECK(p && p->init(p));
        auto params=static_cast<const clap_plugin_params_t*>(p->get_extension(p,CLAP_EXT_PARAMS));
        CHECK(params && params->count(p)==96);
        double value;
        CHECK(!params->get_value(p,0x1006,&value));
        for (unsigned n=0;n<96;n++) {
            clap_param_info_t info{};
            CHECK(params->get_info(p,n,&info) && info.id==0x1000+8*(n/6)+n%6);
            CHECK(params->get_value(p,info.id,&value) && value==info.default_value);
            for (unsigned j=0;j<=info.max_value;j++) {
                char buf[32];
                CHECK(params->value_to_text(p,info.id,j,buf,sizeof buf));
                CHECK(params->text_to_value(p,info.id,buf,&value) && value==j);
            }
        }
        Automation edit;
        edit.param(0,0x107c,11.9);
        edit.prepare();
        params->flush(p,&edit.in,&edit.out);
        CHECK(params->get_value(p,0x107c,&value) && value==11);
        CHECK(p->activate(p,48000,1,8192));
        CHECK(params->get_value(p,0x107c,&value) && value==11);
        edit.values.clear();
        edit.param(0,0x107c,64);
        edit.prepare();
        params->flush(p,&edit.in,&edit.out);
        CHECK(params->get_value(p,0x107c,&value) && value==64);
        CHECK(p->start_processing(p));
        Automation list;
        const unsigned cc[]={0,7,10,11,74,72};
        for (unsigned ch=0;ch<16;ch++) {
            for (unsigned j=0;j<6;j++) {
                unsigned v=j ? (ch*7+13*j)%128 : ch%4;
                unsigned t=j ? 4093+j : 0;
                if (mode) list.param(t,0x1000+8*ch+j,v);
                else list.message(t,(j ? 176 : 192)+ch,j ? cc[j] : v,j ? v : 0);
            }
            list.message(1+ch,144+ch,48+ch,100);
            list.message(5100+ch,128+ch,48+ch,0);
        }
        list.prepare();
        std::array<float,8192> l{},r{};
        float *planes[]={l.data(),r.data()};
        clap_audio_buffer_t bus{planes,nullptr,2,0,0};
        clap_process_t b{};
        b.steady_time=-1;
        b.frames_count=8192;
        b.audio_outputs=&bus;
        b.audio_outputs_count=1;
        b.in_events=&list.in;
        b.out_events=&list.out;
        CHECK(p->process(p,&b)==CLAP_PROCESS_CONTINUE);
        CHECK(list.replies.size()==(mode ? 0 : 96));
        for (auto &reply:list.replies) {
            CHECK(reply.header.flags&CLAP_EVENT_DONT_RECORD);
            unsigned field=reply.param_id%8;
            CHECK(reply.header.time==(field ? 4093+field : 0));
            CHECK(params->get_value(p,reply.param_id,&value) && value==reply.value);
        }
        if (!mode) {
            CHECK(std::any_of(l.begin(),l.end(),[](float x){return x!=0;}));
            refL=l; refR=r;
        } else CHECK(l==refL && r==refR);

        // More than 256 controls must not consume the MIDI budget.
        list.midi.clear();
        list.values.clear();
        for (unsigned k=0;k<8192;k++) list.param(k,0x1004,k%128);
        list.message(8191,176,74,27);
        list.prepare();
        CHECK(p->process(p,&b)==CLAP_PROCESS_CONTINUE);
        CHECK(params->get_value(p,0x1004,&value) && value==27);
        CHECK(list.replies.size()==1 && list.replies[0].header.time==8191);
        std::swap(list.ordered[8191],list.ordered[8192]);
        CHECK(p->process(p,&b)==CLAP_PROCESS_CONTINUE);
        CHECK(params->get_value(p,0x1004,&value) && value==127);
        p->stop_processing(p);
        p->deactivate(p);
        p->destroy(p);
    }
    std::cout<<"96 controls, 8192 stereo frames exact, dense and same-frame order OK\n";
    return 0;
}
