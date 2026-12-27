#include "timeline.hpp"
#include <cassert>
#include <iostream>
#include <random>

using namespace ostf::theory;

static void check_regions() {
    // Independent dense grid oracle, including overlapping and nested edits.
    std::mt19937 random(714);
    for (int trial=0;trial<1000;++trial) {
        const Tick end=1+random()%80, bar=1+random()%17;
        const bool crop=(trial%2)!=0;
        std::vector<Span> affected,saved,incoming;
        for (auto* lane : {&affected,&saved,&incoming}) {
            const auto count=random()%10;
            for (unsigned i=0;i<count;++i) {
                const Tick a=random()%100;
                lane->push_back({a,a+1+random()%31});
            }
        }
        std::set<Tick> edges{0,end};
        for (auto* lane : {&saved,&incoming,&affected}) {
            if (lane==&affected && !crop) continue;
            for (auto s : *lane) {
                if (s.start<end) edges.insert(s.start);
                if (s.end<end) edges.insert(s.end);
            }
        }
        for (Tick t=0;t<end;t+=bar)
            if (std::none_of(saved.begin(),saved.end(),[t](Span s){return s.start<=t && t<s.end;}))
                edges.insert(t);
        std::vector<Span> expected;
        Tick left=0;
        for (auto right : edges) {
            if (left<right && std::any_of(affected.begin(),affected.end(),
                [&](Span s){return s.start<right && s.end>left;})) expected.push_back({left,right});
            left=right;
        }
        const auto got=regions(end,bar,affected,saved,incoming,crop);
        assert(got.size()==expected.size());
        for (std::size_t i=0;i<got.size();++i)
            assert(got[i].start==expected[i].start && got[i].end==expected[i].end);
    }
    Tick seen=0;
    assert(visit_regions(100000,1,{{0,100000}},{},{},false,[&](Span s){
        assert(s.start==seen && s.end==seen+1);
        ++seen;
        return true;
    }));
    assert(seen==100000);
    try { regions(100000,1,{{0,100000}}); assert(false); } catch (const std::length_error&) {}
    seen=0;
    assert(!visit_regions(max_tick,1,{{0,max_tick}},{},{},false,[&](Span){return ++seen<10;}));
    assert(seen==10);
    auto longChord=regions(max_tick,1,{{1,max_tick}},{{0,max_tick}});
    assert(longChord.size()==1 && longChord.front().end==max_tick);
    try { visit_regions(10,1,{{0,8},{4,4}},{},{},false,[](Span){return false;}); assert(false); }
    catch (const std::invalid_argument&) {}
}

int main() {
    {
        const std::array<int,3> tuning{48,52,55};
        const auto measure=[](const auto& notes){return notes.back()-notes.front();};
        const auto mask=bit(0)|bit(4)|bit(7);
        const auto result=rankCourseVoicing(tuning,mask,0,4,measure);
        assert(result.found && !result.truncated && result.pitches==tuning);
        assert(!rankCourseVoicing(tuning,mask|bit(9),0,5,measure).found);
        assert(rankCourseVoicing(tuning,mask,0,5,measure,1).truncated);
        assert(!rankCourseVoicing(tuning,bit(1),0,0,measure).found);
        try { (void)rankCourseVoicing(tuning,mask,5,4,measure); assert(false); }
        catch (const std::invalid_argument&) {}
    }

    static_assert(spelledClass('C',-1)==11 && spelledClass('B',1)==0 && spelledClass('X')==-1);
    static_assert(spelledClass('A')==9 && spelledClass('D')==2 && spelledClass('E')==4 &&
                  spelledClass('F')==5 && spelledClass('G')==7);
    for (int r=0;r<12;++r) for (int bass=0;bass<12;++bass) {
        const auto c=chordFromIntervals(r,{0,4,-5,14,14},bass);
        assert(c.tones==(bit(r)|bit(r+4)|bit(r+7)|bit(r+2)));
        assert(c.extensions==bit(r+2) && c.mask()==(c.tones|bit(bass)));
    }
    assert(chordFromIntervals(-1,{0,4},7).mask()==0);
    assert(chordFromIntervals(0,{},7).mask()==0);
    try { (void)chordFromIntervals(12,{0}); assert(false); } catch (const std::invalid_argument&) {}

    check_regions();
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
    assert(line.sequence().size()==2 && line.layout().size()==4 && line.labels().phrases.size()==1);
    TrackOptions options;
    options.observations=false;
    options.group_unclipped_by_chord=true;
    options.source_notes={{"take1","held"},{"take2","held"}};
    const std::vector<Gate> projected{{{0,300},"take1","",65},{{300,480},"take2","",64}};
    const auto view=line.inspect("lead",projected,options);
    assert(view.analysis.observations.empty() && view.song.total==480 && view.song.inside==300);
    assert(view.bindings[1].begin==0 && view.bindings[1].end==3);
    assert(view.analysis.clips.at({"a",0}).scale.total==380);
    assert(line.resolve(view.bindings[1],"held","").ambiguous);
    assert(line.resolve(view.bindings[2],"held","").id=="note");
    assert(line.resolve(view.bindings[2],"other","").song);
    options.song_only=true;
    const auto song=line.inspect("lead",projected,options);
    assert(song.analysis.scales.at("note").total==280 && song.analysis.cells[1].local.scale.total==100);
    assert(song.bindings[1].background.song);
    options.reference="part";
    try { line.inspect("lead",gates,options); return 1; } catch (const std::invalid_argument&) {}
    options={};
    options.inactive_notes.insert("held");
    auto quiet=line.inspect("bass",{},options);
    assert(quiet.bindings[2].individual.size()==1 && !quiet.analysis.cells[2].local.scale.total);
    assert(WeightedFit::note(1,60,Tick(1)<<54).percent()==100);
    assert((WeightedFit{0x1p53,0x1p54}.percent()==50));
    assert((WeightedFit{1,8}.percent()==12));
    assert((WeightedFit{3,8}.percent()==38));
    std::cout << "review, roles, regions, functions and scoped fits OK\n";
}
