#include "timeline.hpp"
#include <cassert>
#include <iostream>

using namespace ostf::theory;

int main() {
    const Index band({{{0,960},60,0}, {{0,480},64,1}, {{0,480},67,1},
                      {{480,960},41,2}, {{480,960},69,1}});
    const auto first = band.review({0,480},1);
    const auto second = band.review({480,960},1);
    assert(first.best.size() == 3 && first.best[0].label == "C");
    assert(first.fit(bit(4)) == 50 && first.fit(0) == -1);
    assert(second.best[0].label == "F" && second.best[0].part_percent == 100);
    assert(second.weights[0] == 480 && second.bass == 41);
    assert(band.review({960,1000}).best.empty());
    assert(band.review({10,13},8).best[0].part_percent == -1);
    assert(Index({{{0,10},60,0}}).review({0,10}).best.size() == 3);

    const auto major = chord(0,{0,4,7});
    assert(role(65,major,bit(5)) == Role::avoid);
    assert(role(64,major,0) == Role::guide);
    assert(role(63,chord(0,{0,4,7,10,15}),0) == Role::tension);
    assert(role(62,chord(0,{0,4,7},2),0) == Role::chord);
    assert(role(62,{},0) == Role::unknown);
    assert(std::string(interval(65,7)) == "b7");
    auto spans = regions(1440,480,{{200,1100}},{{0,960}},{{600,850}});
    assert(spans.size() == 4 && spans.front().start == 0 && spans[0].end == 600);
    assert(spans.back().start == 960 && spans.back().end == 1440);
    spans = regions(1440,480,{{200,1100}},{{0,960}},{{600,850}},true);
    assert(spans.front().start == 200 && spans.back().end == 1100);
    assert(regions(100,10,{}).empty());
    try { band.review({0,0}); return 1; } catch (const std::invalid_argument&) {}

    const Key key{0,Mode::major,0};
    const auto dm = chord(2,{0,3,7}), g7 = chord(7,{0,4,7,10});
    const auto cadence = [&](std::initializer_list<Chord> input) {
        std::vector<Segment> segments;
        Tick at=0;
        for (auto c : input) { segments.push_back({{at,at+1},c,key}); ++at; }
        return functions(segments).phrases.at(0).label;
    };
    const auto am = chord(9,{0,3,7});
    assert(cadence({major,am,dm,g7,major}) == "I-vi-ii-V-I");
    assert(cadence({dm,chord(1,{0,4,7,10}),major}) == "ii-subV-I");
    assert(cadence({g7,am}) == "V-vi");
    assert(cadence({chord(5,{0,4,7}),major}) == "IV-I");
    assert(cadence({chord(4,{0,3,7}),chord(9,{0,4,7,10}),dm}) == "(ii-V)/ii");
    assert(functions({{{0,1},g7,key},{{2,3},major,key}}).phrases.empty());
    assert(functions({{{0,1},g7,key},{{1,2},major,{0,Mode::major,1}}}).phrases.empty());
    const Timeline line(960, {{{{0,480},"a"},g7},{{{480,960},"b"},major}},
        {{{{0,300},"part"},bit(5),{{Scope::track,"lead"}}},
         {{{200,480},"note"},bit(4),{{Scope::note,"held"}}},
         {{{480,960},"section"},bit(0),{{Scope::section,"verse"}}}},
        {{{480,960},"verse"}},{{0,key}},bit(5));
    const std::vector<Gate> gates{{{0,960},"held","x",65},{{480,960},"other","x",60}};
    const auto result=line.analyze("lead",gates);
    assert(result.cells.size()==4 && result.functions.phrases[0].label=="V-I");
    assert(result.cells[0].local.chord.total==200 && result.cells[0].chord_fit.total==480);
    assert(result.observations[1].ambiguous && result.cells[1].local.scale.total==0);
    assert(result.scales.at("part").total==300 && result.scales.at("note").total==280);
    assert(result.scales.at("section").percent()==50 && result.chords.at("b").percent()==50);
    assert(result.clips.at({"x",0}).scale.total==380);
    assert(line.analyze("lead",gates,"note").cells[1].local.scale.percent()==0);
    assert(line.analyze("bass",gates).cells[0].local.scale.percent()==100);
    std::cout << "review, roles, regions, functions and scoped fits OK\n";
}
