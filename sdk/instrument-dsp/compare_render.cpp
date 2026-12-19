#include "host_score.hpp"
#include <chrono>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <vector>

// Run the default executable first, then the fast build against its samples.
int main(int argc,char** argv) {
    if (argc!=2) return 1;
#ifdef INSTRUMENT_KEYS_FAST_SINE
    std::ifstream reference(argv[1],std::ios::binary);
    double peakError=0;
#else
    std::ofstream reference(argv[1],std::ios::binary);
#endif
    if (!reference) return 2;
    using namespace playback;
    using Clock=std::chrono::steady_clock;
    std::cout << "Hz frames voices median_us p99_us max_us over_budget\n";
    for (int rate : {48000,96000,192000}) {
        for (std::size_t n : {64,127,480,512}) {
            Player player;
            if (!player.host.prepare({rate,n,true})) return 3;
            std::vector<double> times;
            times.reserve(600);
            for (std::size_t k=0;k<600;++k) {
                const auto packet=score(k,n,32,rate);
                const auto start=Clock::now();
                const bool ok=player.play(packet,n);
                const auto stop=Clock::now();
                if (!ok || !player.valid(k,n)) return 4;
                times.push_back(std::chrono::duration<double,std::micro>(stop-start).count());
                for (const auto* channel : {&player.l,&player.r}) {
                    const auto bytes=static_cast<std::streamsize>(n*sizeof(float));
#ifdef INSTRUMENT_KEYS_FAST_SINE
                    std::array<float,S::maxFrames> expected;
                    if (!reference.read(reinterpret_cast<char*>(expected.data()),bytes)) return 5;
                    for (std::size_t i=0;i<n;++i) {
                        const double error=std::abs(double((*channel)[i])-expected[i]);
                        if (!std::isfinite(error) || error>1e-6) return 6;
                        peakError=std::max(peakError,error);
                    }
#else
                    if (!reference.write(reinterpret_cast<const char*>(channel->data()),bytes)) return 7;
#endif
                }
            }
            std::sort(times.begin(),times.end());
            const double budget=1e6*double(n)/rate;
            std::cout << rate << ' ' << n << " 32 " << (times[299]+times[300])/2
                      << ' ' << times[593] << ' ' << times.back() << ' '
                      << std::count_if(times.begin(),times.end(),[=](double t){return t>budget;})
                      << std::endl;
        }
    }
#ifdef INSTRUMENT_KEYS_FAST_SINE
    if (reference.peek()!=std::char_traits<char>::eof()) return 8;
    std::cout << "max_abs_error " << std::setprecision(10) << peakError << '\n';
#else
    reference.close();
    if (!reference) return 9;
#endif
}
