#include "fixture.hpp"

// Offline only. The two partitions come from the same captured removal sequence.
int main() {
    KeysHost prepared;
    std::vector<T::Message> events;
    std::vector<float> reference;
    CHECK(loadFixture(prepared,events,reference)==0);
    std::ifstream input("queue.txt");
    std::string header;
    CHECK(std::getline(input,header) && header=="KeysQueue 1 48000 72000 30");
    std::array<float,480> left{},right{};
    std::size_t compared=0;
    for (int run=0;run<30;++run) {
        std::size_t resume,capacity;
        CHECK(input>>resume>>capacity);
        CHECK(resume>22000 && resume<=22000+T::maxGap);
        CHECK(capacity==1440 || capacity==2880);
        for (int policy=0;policy<2;++policy) {
            T player;
            CHECK(player.prepare(prepared,left.size(),frames,events));
            while (player.position()<22000) {
                const auto at=player.position();
                const auto n=std::min<std::size_t>(left.size(),22000-at);
                CHECK(player.render(at,left.data(),right.data(),n)==R::ok);
            }
            CHECK(player.recover(resume)==R::ok);
            std::size_t packets;
            CHECK(input>>packets && packets>1 && packets<=frames-resume);
            for (std::size_t i=0;i<packets;++i) {
                std::size_t count;
                CHECK(input>>count && count && count<=capacity && count<=frames-player.position());
                CHECK(i || count==capacity);
                while (count) {
                    const auto n=std::min(left.size(),count);
                    const auto at=player.position();
                    CHECK(player.render(at,left.data(),right.data(),n)==R::ok);
                    for (std::size_t j=0;j<n;++j)
                        CHECK(left[j]==reference[2*(at+j)] && right[j]==reference[2*(at+j)+1]);
                    count-=n;
                    compared+=n;
                }
            }
            CHECK(player.position()==frames);
        }
    }
    CHECK((input>>std::ws).eof());
    std::cout<<"histories=30 policies=2 stereo_frames="<<compared<<" max_abs_error=0\n";
}
