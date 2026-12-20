#include "timeline.hpp"
#include <chrono>
#include <cmath>
#include <fstream>
#include <iostream>
#include <iterator>
#include <limits>

using T=example::Timeline;
using E=KeysHost::Event;
using R=T::Result;
using State=KeysHost::Transfer;
constexpr std::size_t frames=72000;
#define CHECK(x) do { if (!(x)) { std::cerr<<"failed at "<<__LINE__<<": "<<#x<<'\n'; return 1; } } while(false)

int main() {
    static_assert(sizeof(float)==4 && std::numeric_limits<float>::is_iec559);
    std::ifstream state("keys.state",std::ios::binary),midi("keys.events");
    std::string bytes(std::istreambuf_iterator<char>{state},{});
    KeysHost prepared;
    CHECK(prepared.prepareState(48000,512,bytes,&State::keys)==State::Result::ok);
    std::string header;
    CHECK(std::getline(midi,header) && header=="KeysEvents 1 48000 72000");
    std::vector<T::Message> events;
    for (int i=0;i<20;++i) {
        unsigned at,track,status,a,b;
        CHECK(midi>>at>>track>>status>>a>>b);
        CHECK(track<3 && status>=128 && status<240 && a<128 && b<128);
        events.push_back({at,E::midi(0,track,{static_cast<std::uint8_t>(status),
                           static_cast<std::uint8_t>(a),static_cast<std::uint8_t>(b)})});
    }
    CHECK((midi>>std::ws).eof());
    std::vector<float> reference(frames*2);
    std::ifstream expected("original.f32",std::ios::binary);
    CHECK(expected.read(reinterpret_cast<char*>(reference.data()),frames*8));
    CHECK(expected.peek()==std::char_traits<char>::eof());
    CHECK(std::all_of(reference.begin(),reference.end(),[](float x){return std::isfinite(x);}));

    std::array<float,512> left{},right{};
    T player;
    CHECK(player.recover(0)==R::unprepared);
    CHECK(!player.prepare(prepared,513,frames,events));
    auto invalid=events;
    std::swap(invalid[0],invalid[3]);
    CHECK(!player.prepare(prepared,64,frames,invalid));
    // Reject an error late in recovery. The original audio and event cursor survive.
    invalid=events;
    invalid.push_back({1000,E::midi(0,0,{0x90,60,90})}); // wrong channel
    std::stable_sort(invalid.begin(),invalid.end(),[](const auto& x,const auto& y){return x.at<y.at;});
    CHECK(player.prepare(prepared,127,frames,invalid));
    CHECK(player.recover(1500)==R::rejected && player.position()==0);
    CHECK(player.render(0,left.data(),right.data(),127)==R::ok);
    for (std::size_t i=0;i<127;++i) CHECK(left[i]==reference[2*i] && right[i]==reference[2*i+1]);
    CHECK(player.recover(126)==R::wrongPosition);
    CHECK(player.recover(127+T::maxGap+1)==R::outOfRange);
    CHECK(player.render(128,left.data(),right.data(),127)==R::wrongPosition);
    for (std::size_t i=0;i<127;++i) CHECK(left[i]==0 && right[i]==0);
    CHECK(player.position()==127);
    invalid.assign(65,{512,E::midi(0,0,{0xb3,7,90})});
    CHECK(player.prepare(prepared,64,frames,invalid));
    CHECK(player.recover(513)==R::tooManyEvents && player.position()==0);

    struct Gap { std::size_t first,end; };
    const Gap cases[]={{0,63},{63,127},{126,512},{512,513},{11000,15320},
                       {18017,24000},{22000,26320},{29999,36217},{52000,60192}};
    std::size_t comparisons=0;
    for (std::size_t width : {64,127,480,512}) {
        double longest=0;
        for (auto gap : cases) {
            CHECK(player.prepare(prepared,width,frames,events));
            std::vector<float> capture(frames*2);
            for (std::size_t pos=0;pos<frames;) {
                if (pos==gap.first) {
                    const auto begin=std::chrono::steady_clock::now();
                    CHECK(player.recover(gap.end)==R::ok);
                    const auto elapsed=std::chrono::steady_clock::now()-begin;
                    longest=std::max(longest,std::chrono::duration<double,std::micro>(elapsed).count());
                    CHECK(player.position()==gap.end && player.recover(gap.end)==R::ok);
                    pos=gap.end;
                }
                const auto bound=pos<gap.first ? gap.first : frames;
                const auto n=std::min(width,bound-pos);
                CHECK(player.render(pos,left.data(),right.data(),n)==R::ok);
                for (std::size_t i=0;i<n;++i) {
                    const auto j=2*(pos+i);
                    CHECK(left[i]==reference[j] && right[i]==reference[j+1]);
                    capture[j]=left[i]; capture[j+1]=right[i];
                    if (pos>=gap.end) ++comparisons;
                }
                pos+=n;
            }
            CHECK(player.position()==frames && player.recover(frames+1)==R::outOfRange);
            if (gap.first==22000 && width==480) {
                std::ofstream out("recovered.f32",std::ios::binary);
                out.write(reinterpret_cast<const char*>(capture.data()),frames*8);
                out.close();
                CHECK(out);
            }
        }
        std::cout<<"block="<<width<<" gaps="<<std::size(cases)<<" max_recovery_us="<<longest<<'\n';
    }
    // Negative control: dropping the pedal-up and bass events cannot reproduce the suffix.
    auto dropped=events;
    dropped.erase(std::remove_if(dropped.begin(),dropped.end(),
        [](const auto& e){return e.at>=22000 && e.at<26320;}),dropped.end());
    CHECK(player.prepare(prepared,480,frames,dropped));
    for (auto t : {8000,16000,22000,26320}) CHECK(player.recover(t)==R::ok);
    CHECK(player.render(26320,left.data(),right.data(),480)==R::ok);
    double error=0;
    for (std::size_t i=0;i<480;++i)
        error=std::max(error,std::abs(double(left[i])-reference[2*(26320+i)]));
    CHECK(error>1e-4);
    std::cout<<"post_gap_frames="<<comparisons<<" max_abs_error=0 dropped_event_error="<<error<<'\n';
}
