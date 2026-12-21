#include "fixture.hpp"

int main() {
    KeysHost prepared;
    std::vector<T::Message> events;
    std::vector<float> reference;
    CHECK(loadFixture(prepared,events,reference)==0);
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
    // Reproduce the four device deltas rejected by --refill-pairs, then
    // exercise chunk edges and events exactly at the recovery destination.
    const Gap longCases[]={{22000,31600},{35920,46480},{22000,33040},{29200,38800},
                           {22000,30192},{22000,30193},{22000,36217},{22000,38384},
                           {22000,42000},{22000,54768}};
    auto matchUntil=[&](std::size_t end) {
        while (player.position()<end) {
            const auto at=player.position();
            const auto n=std::min<T::Frame>(480,end-at);
            CHECK(player.render(at,left.data(),right.data(),n)==R::ok);
            for (std::size_t i=0;i<n;++i)
                CHECK(left[i]==reference[2*(at+i)] && right[i]==reference[2*(at+i)+1]);
        }
        return 0;
    };
    for (auto gap : longCases) {
        CHECK(player.prepare(prepared,480,frames,events));
        CHECK(matchUntil(gap.first)==0);
        if (gap.end-gap.first>T::maxGap)
            CHECK(player.recover(gap.end)==R::outOfRange && player.position()==gap.first);
        CHECK(recoverStopped(player,gap.end)==R::ok && player.position()==gap.end);
        CHECK(matchUntil(frames)==0);
    }
    invalid=events;
    invalid.push_back({31000,E::midi(0,0,{0x90,60,90})});
    std::stable_sort(invalid.begin(),invalid.end(),[](const auto& x,const auto& y){return x.at<y.at;});
    CHECK(player.prepare(prepared,480,frames,invalid));
    CHECK(matchUntil(22000)==0);
    CHECK(recoverStopped(player,21999)==R::wrongPosition);
    CHECK(recoverStopped(player,22000+stoppedLimit+1)==R::outOfRange);
    CHECK(recoverStopped(player,33040)==R::rejected && player.position()==22000);
    CHECK(matchUntil(31000)==0);
    CHECK(player.prepare(prepared,480,frames,events));
    CHECK(matchUntil(50000)==0);
    CHECK(recoverStopped(player,frames+1)==R::outOfRange && player.position()==50000);
    CHECK(matchUntil(frames)==0);
    std::cout<<"stopped_cases="<<std::size(longCases)<<" rollback=ok\n";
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
