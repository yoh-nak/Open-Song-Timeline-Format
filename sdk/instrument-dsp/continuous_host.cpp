#define NOMINMAX
#include <windows.h>
#include "host_score.hpp"
#include <iostream>
#include <iomanip>
#include <vector>
#include <cstdlib>
#include <string_view>

namespace {
using namespace playback;
using Tick=long long;
Tick now() { LARGE_INTEGER t; QueryPerformanceCounter(&t); return t.QuadPart; }
Tick cpu() {
    FILETIME start,end,k,u;
    if (!GetThreadTimes(GetCurrentThread(),&start,&end,&k,&u)) std::abort();
    auto ticks=[](FILETIME t) { return (Tick(t.dwHighDateTime)<<32)+t.dwLowDateTime; };
    return ticks(k)+ticks(u);
}
void report(std::vector<double>& x,double budget) {
    std::sort(x.begin(),x.end());
    const auto n=x.size();
    std::cout << ' ' << (x[(n-1)/2]+x[n/2])/2 << ' ' << x[(99*n+99)/100-1]
              << ' ' << x.back() << ' ' << std::count_if(x.begin(),x.end(),[&](double v){return v>budget;});
}
// One observation covers a complete transport cycle, including stop and restart.
// Do not interpret these quantized window averages as per-callback CPU times.
bool windows(int voices,Tick freq) {
    constexpr std::size_t n=480, blocks=150, samples=100;
    Player player;
    if (!player.host.prepare({48000,n,true})) return false;
    std::vector<Packet> packets;
    for (std::size_t i=0;i<blocks;++i) packets.push_back(score(i,n,voices,48000));
    packets.front().restart=true;
    std::vector<double> execution(samples),residual(samples),wall(samples);
    double check=0;
    for (std::size_t j=0;j<samples;++j) {
        const auto c0=cpu(),w0=now();
        for (const auto& q : packets) {
            if (!player.play(q,n)) return false;
            check+=player.l[n/2]+player.r[n-1];
        }
        const auto w1=now(),c1=cpu();
        execution[j]=double(c1-c0)/10/blocks;
        wall[j]=double(w1-w0)*1e6/double(freq)/blocks;
        residual[j]=wall[j]-execution[j];
    }
    if (!std::isfinite(check)) return false;
    std::cout << "48000 480 " << voices;
    report(execution,10000); report(residual,10000); report(wall,10000);
    std::cout << std::endl;
    return true;
}
bool run(int rate,std::size_t n,int voices,HANDLE timer,Tick freq) {
    constexpr std::size_t blocks=300;
    Player player;
    if (!verify(rate,n,voices) || !player.host.prepare({rate,n,true})) return false;
    std::vector<Packet> packets;
    for (std::size_t i=0;i<blocks;++i) packets.push_back(score(i,n,voices,rate));
    const double us=1e6/double(freq), budget=1e6*double(n)/rate;
    // Unpaced sustained measurement. GetThreadTimes accounting is too coarse
    // for a single callback. Include loop and transport but no intentional sleep.
    const auto c0=cpu(), w0=now();
    std::size_t rounds=0;
    double checksum=0;
    do {
        if (rounds && !player.host.start()) return false;
        for (const auto& q : packets) {
            if (!player.play(q,n)) return false;
            checksum+=player.l[n/2]+player.r[n-1];
        }
        ++rounds;
    } while (now()-w0<freq);
    const auto elapsed=now()-w0, used=cpu()-c0;
    if (!std::isfinite(checksum) || !player.host.start()) return false;
    std::vector<double> wall(blocks),late(blocks),completion(blocks);
    std::vector<unsigned char> valid(blocks);
    const auto origin=now();
    for (std::size_t i=0;i<blocks;++i) {
        const auto due=origin+Tick(i*n)*freq/rate;
        const auto delta=due-now();
        if (delta>0) {
            LARGE_INTEGER wait;
            wait.QuadPart=-std::max<Tick>(1,delta*10000000/freq);
            if (!SetWaitableTimer(timer,&wait,0,nullptr,nullptr,FALSE) ||
                WaitForSingleObject(timer,5000)!=WAIT_OBJECT_0) return false;
        }
        const auto begin=now();
        const bool ok=player.play(packets[i],n);
        const auto end=now();
        valid[i]=ok && player.valid(i,n);
        wall[i]=double(end-begin)*us;
        late[i]=double(std::max<Tick>(0,begin-due))*us;
        completion[i]=double(end-due)*us;
    }
    if (std::find(valid.begin(),valid.end(),0)!=valid.end()) return false;
    std::cout << rate << ' ' << n << ' ' << voices << ' ' << budget;
    report(wall,budget); report(late,budget); report(completion,budget);
    const auto calls=rounds*blocks;
    const double cpuUs=double(used)/10, wallUs=double(elapsed)*us;
    std::cout << ' ' << calls << ' ' << cpuUs/double(calls) << ' '
              << (wallUs-cpuUs)/double(calls) << ' ' << wallUs/double(calls) << std::endl;
    return true;
}
}
int main(int argc,char** argv) {
    HANDLE timer=CreateWaitableTimerExW(nullptr,nullptr,CREATE_WAITABLE_TIMER_HIGH_RESOLUTION,TIMER_ALL_ACCESS);
    LARGE_INTEGER f;
    if (!timer || !QueryPerformanceFrequency(&f)) return 1;
    std::cout << std::fixed << std::setprecision(2)
              << "Hz frames voices budget_us | wall median p99 max over | late median p99 max over | finish median p99 max over | unpaced calls cpu_avg residual_avg wall_avg\n";
    if (argc==2 && std::string_view(argv[1])=="--windows") {
        CloseHandle(timer);
        std::cout << "window means: Hz frames voices | cpu med p99 max over | residual med p99 max over | wall med p99 max over\n";
        return windows(8,f.QuadPart) && windows(32,f.QuadPart) ? 0 : 4;
    }
    bool matched=false;
    for (int rate : {48000,96000,192000})
        for (std::size_t n : {64,127,512})
            for (int voices : {8,32}) {
                if (argc==4 && (std::atoi(argv[1])!=rate || std::atoi(argv[2])!=int(n) || std::atoi(argv[3])!=voices)) continue;
                if (argc!=1 && argc!=4) return 2;
                matched=true;
                if (!run(rate,n,voices,timer,f.QuadPart)) {
                    std::cerr << "host check failed " << rate << ' ' << n << ' ' << voices << '\n';
                    return 3;
                }
            }
    CloseHandle(timer);
    return matched ? 0 : 2;
}
