#include "audio.hpp"
#include <cassert>
#include <iostream>
#include <limits>
#include <vector>

using namespace ostf::theory;

int main() {
    for (int r = 0; r < 12; ++r) for (int t : {3, 4}) {
        ChromaEnergy power{};
        power[r] = power[(r+t)%12] = power[(r+7)%12] = 8;
        const auto x = classifyTriad(power, 2048);
        assert(x.status == TriadStatus::detected && x.root == r && x.third == t);
        power[(r+t)%12] = 0;
        assert(classifyTriad(power, 2048).status == TriadStatus::incomplete);
    }
    ChromaEnergy tied{};
    tied[0] = tied[3] = tied[4] = tied[7] = 10;
    assert(classifyTriad(tied, 1024).status == TriadStatus::ambiguous);
    assert(classifyTriad({}, 1024).status == TriadStatus::quiet);
    TriadAnalyzer bank(48000);
    std::vector<float> x(24000), y(24000);
    const float* stereo[]{x.data(),y.data()};
    assert(bank.analyze(stereo,2,bank.minimumSamples()-1).status == TriadStatus::shortBlock);
    assert(bank.analyze(stereo,2,bank.minimumSamples()).status == TriadStatus::quiet);
    // Independent stationary test tones. Opposite polarities should not cancel.
    for (int i = 0; i < 24000; ++i) {
        const double a = 6.283185307179586 * i / 48000;
        x[i] = static_cast<float>(0.1*(std::sin(a*261.625565)+std::sin(a*329.627557)+std::sin(a*391.995436)));
        y[i] = -x[i];
    }
    const auto result = bank.analyze(stereo,2,24000);
    assert(result.root == 0 && result.third == 4 && result.frames == 2048);
    const auto mono = bank.analyze(stereo,1,24000);
    assert(std::abs(result.total - 2*mono.total) < 1e-7);
    auto rejects=[](auto fn) {
        try { fn(); } catch (const std::invalid_argument&) { return; }
        assert(false);
    };
    TriadTimeline timeline(44100, 961, 120);
    timeline.append(0,22050,result);
    timeline.append(22050,44100,result);
    timeline.append(44100,44101,{});
    timeline.append(44101,66150,result);
    auto minor = result;
    minor.third = 3;
    timeline.append(66150,88200,minor);
    timeline.append(88201,110250,minor);
    const auto& spans = timeline.spans();
    assert(spans.size()==4 && spans[0].duration==1922 && spans[1].start==1922);
    assert(spans[2].third==3 && spans[3].start==3844);
    rejects([&]{ timeline.append(0,100,result); });
    rejects([]{ (void)TriadTimeline(8000,0,120); });
    rejects([]{ (void)TriadAnalyzer(7999); });
    rejects([&]{ bank.analyze(nullptr,1,1); });
    x[12000] = std::numeric_limits<float>::quiet_NaN();
    rejects([&]{ bank.analyze(stereo,2,24000); });
    tied[0] = -1;
    rejects([&]{ classifyTriad(tied,2048); });
    std::cout << "24 triads, missing thirds, ties, silence, stereo and invalid input passed\n";
}
