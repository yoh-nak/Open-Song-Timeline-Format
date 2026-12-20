// SPDX-License-Identifier: MIT
#include <portable_dsp/offline_pitch.hpp>
#include <iostream>

using namespace portable_dsp;
#define REQUIRE(condition) do { if (!(condition)) { std::cerr << "line " << __LINE__ << '\n'; return 1; } } while (0)

int main() {
    std::vector<std::int16_t> input(4000);
    for (unsigned i = 0; i < input.size(); ++i)
        input[i] = static_cast<std::int16_t>(std::round(16000 * std::sin(6.283185307179586 * i / 80)));
    const auto original = input;
    OfflinePitchPlan plan{16000, 123, {{123, 0}, {4123, 0}},
        {{123, 1723, {{523, 200}}}, {2523, 4123, {{2923, 200}, {3723, 200}}}}};
    std::vector<std::int16_t> output{42};
    REQUIRE(render_offline_pitch(plan, input, output) && output == original);
    plan.curve = {{123, 300}, {4123, 300}};
    REQUIRE(render_offline_pitch(plan, input, output));
    REQUIRE(input == original && output.size() == input.size() && output != input);
    REQUIRE(std::equal(input.begin(), input.begin()+81, output.begin()));
    REQUIRE(std::equal(input.begin()+1519, input.begin()+2481, output.begin()+1519));
    REQUIRE(std::equal(input.end()-81, input.end(), output.end()-81));
    // Phase restarts at the second note. Both notes begin at the same sine phase.
    REQUIRE(std::equal(output.begin(), output.begin()+1600, output.begin()+2400));
    unsigned crossings = 0;
    for (unsigned i = 300; i < 1300; ++i) crossings += output[i] <= 0 && output[i+1] > 0;
    REQUIRE(crossings == 14 || crossings == 15);
    auto inplace = input;
    REQUIRE(render_offline_pitch(plan, inplace, inplace) && inplace == output);
    const auto good = output;
    auto reject = [&](OfflinePitchPlan bad) {
        return !render_offline_pitch(bad, input, output) && output == good;
    };
    auto bad = plan;
    bad.voiced[1].first = 1722;
    REQUIRE(reject(bad));
    bad = plan;
    bad.voiced[0].contour[0].hz = std::numeric_limits<double>::quiet_NaN();
    REQUIRE(reject(bad));
    bad = plan;
    bad.voiced[1].contour.back().frame = 4123;
    REQUIRE(reject(bad));
    bad = plan;
    bad.curve.back().cents = 601;
    REQUIRE(reject(bad));
    bad = plan;
    bad.curve.back().frame--;
    REQUIRE(reject(bad));
    bad = plan;
    bad.first = std::numeric_limits<std::uint32_t>::max() - 2;
    REQUIRE(reject(bad));
    bad = plan;
    bad.voiced.clear();
    REQUIRE(reject(bad));
    REQUIRE(pitch_detail::quantize(-1.5) == -2 && pitch_detail::quantize(2.5) == 2);
    std::cout << "offline pitch checks passed\n";
}
