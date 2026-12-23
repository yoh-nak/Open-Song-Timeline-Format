// Optional independent CLAP load test. Never linked into the plug-in.
#include <iomanip>
#include <string>

static bool cpu_ticks(uint64_t &ticks) {
    FILETIME start,end,k,u;
    if (!GetThreadTimes(GetCurrentThread(),&start,&end,&k,&u)) return false;
    auto value=[](FILETIME t){return (uint64_t(t.dwHighDateTime)<<32)|t.dwLowDateTime;};
    ticks=value(k)+value(u);
    return true;
}

static int measure_blocks(const clap_plugin_t *p,clap_process_t &b,Queue &q,unsigned width) {
    constexpr unsigned count=4096;
    struct Sample { double us; ULONG64 cycles; };
    std::vector<Sample> samples(count);
    LARGE_INTEGER hz,first{},last;
    uint64_t cpu0=0,cpu1;
    CHECK(QueryPerformanceFrequency(&hz));
    p->reset(p);
    b.frames_count=width;
    q.items.reserve(48);
    // Match the C11 host workload. Warm up a full 64-block chord cycle.
    for (unsigned j=0;j<count+64;++j) {
        q.items.clear();
        if (j%64==0) {
            for (int c=0;c<16;++c) q.add(0,192+c,c%4);
            for (int i=0;i<32;++i) q.add(0,144+i%16,42+i,90);
        } else {
            int step=int(j)-64;
            for (int c=0;c<16;++c) q.add(0,176+c,74,(step+c*8+128)%128);
            for (int c=0;c<16;++c) {
                unsigned wheel=(j*157u+c*769u-64u*157u)&16383u;
                q.add(width/2,224+c,wheel&127,wheel>>7);
            }
            for (int c=0;c<16;++c) q.add(width-1,176+c,72,127-(step+128)%128);
        }
        if (j<64) {
            CHECK(p->process(p,&b)==CLAP_PROCESS_CONTINUE);
            continue;
        }
        if (j==64) CHECK(cpu_ticks(cpu0) && QueryPerformanceCounter(&first));
        LARGE_INTEGER start,end;
        ULONG64 before,after;
        CHECK(QueryThreadCycleTime(GetCurrentThread(),&before));
        CHECK(QueryPerformanceCounter(&start));
        auto result=p->process(p,&b);
        CHECK(QueryPerformanceCounter(&end));
        CHECK(QueryThreadCycleTime(GetCurrentThread(),&after) && after>=before);
        CHECK(result==CLAP_PROCESS_CONTINUE);
        samples[j-64]={(end.QuadPart-start.QuadPart)*1e6/hz.QuadPart,after-before};
    }
    CHECK(QueryPerformanceCounter(&last) && cpu_ticks(cpu1));
    double elapsed=(last.QuadPart-first.QuadPart)*1e3/hz.QuadPart;
    double cpu=(cpu1-cpu0)/10000.;
    std::ofstream out("timing-"+std::to_string(width)+".csv");
    out<<"block,wall_us,thread_cycles\n"<<std::setprecision(17);
    unsigned late=0;
    for (unsigned j=0;j<count;++j) {
        out<<j<<','<<samples[j].us<<','<<samples[j].cycles<<'\n';
        late+=samples[j].us>width*1e6/48000.;
    }
    out.close();
    CHECK(out);
    auto report=[&](const char *label,auto field) {
        std::sort(samples.begin(),samples.end(),[&](auto a,auto b){return field(a)<field(b);});
        std::cout<<" "<<label<<" "<<(field(samples[count/2-1])+field(samples[count/2]))/2.
                 <<" "<<field(samples[(count*99-1)/100])<<" "<<field(samples.back());
    };
    std::cout<<std::fixed<<std::setprecision(3)<<width<<" frames";
    report("wall_us",[](Sample x){return x.us;});
    report("cycles",[](Sample x){return x.cycles;});
    // Coarse thread accounting can produce a negative residual. Keep it signed.
    std::cout<<" late "<<late<<"/"<<count<<" total_ms "<<elapsed<<" cpu_ms "<<cpu
             <<" residual_ms "<<elapsed-cpu<<"\n";
    return 0;
}
