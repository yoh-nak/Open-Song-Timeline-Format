// SPDX-License-Identifier: MIT
#include "live_tempo.hpp"
#include <cassert>
#include <iostream>

int main() {
    using Clock=ostf_example::LiveTempo;
    using Result=Clock::Result;
    for (auto hz:{44100u,48000u,96000u}) {
        Clock clock(Clock::Order::perChannel);
        assert(clock.prepare(hz,480,{{0,120},{480,80}})==Result::ok);
        ostf_example::LiveTimeline::Edit edit;
        std::vector<Clock::Event> score={{120,0x90,60,98},{720,0x80,60,0},
                                         {720,0x92,67,88},{980,0x82,67,0}};
        score[1].pickupChannel=3;
        score[1].pickupKey=67;
        assert(clock.stage(edit,1,2,300,score)==Result::ok);
        assert(clock.stageHeld(edit,1,2,300,score,0,1,900)==Result::order);
        score[1].advance48=960;
        assert(clock.stage(edit,1,2,300,score)==Result::lyric);
        score[2].advance48=960;
        assert(clock.stage(edit,1,2,300,score)==Result::ok);
        auto wrong=score;
        wrong[2].tick++;
        assert(clock.stage(edit,1,2,300,wrong)==Result::lyric);
        wrong=score;
        wrong.resize(2);
        assert(clock.stage(edit,1,2,300,wrong)==Result::lyric);
        wrong=score;
        wrong[1].advance48=wrong[2].advance48=36000;
        assert(clock.stage(edit,1,2,300,wrong)==Result::order);
        std::vector<Clock::Event> phrase={{100,0x90,60,90},{120,0xb0,21,80,0,240,3050},
            {121,0x91,67,90},{192,0xb0,22,60,600},{330,0x80,60,0}};
        assert(clock.stage(edit,1,2,110,phrase)==Result::packetTooShort);
        phrase[1].capBreathAtPickup=true;
        assert(clock.stage(edit,1,2,110,phrase)==Result::ok);
        assert(clock.stageHeld(edit,1,2,110,phrase,0,4,400)==Result::packetTooShort);
        assert(clock.stageHeld(edit,1,2,110,phrase,0,4,250)==Result::ok);
        assert(clock.stageHeld(edit,1,2,110,phrase,0,4,170)==Result::breathTooShort);
        phrase[1].packetFrames=6200;
        assert(clock.stageHeld(edit,1,2,110,phrase,0,4,400)==Result::ok);
        auto crossing=phrase;
        crossing.push_back({205,0xb0,20,100,0,230});
        crossing.back().capBreathAtPickup=true;
        std::swap(crossing[4],crossing[5]);
        assert(clock.stageHeld(edit,1,2,110,crossing,0,5,440)==Result::breathConflict);
        phrase[3].tick=134;
        assert(clock.stage(edit,1,2,110,phrase)==Result::breathTooShort);
        phrase[3].tick=192;
        phrase[1].breathEnd=155;
        phrase[1].packetFrames=1800;
        assert(clock.stage(edit,1,2,110,phrase)==Result::ok);
        phrase[2].capBreathAtPickup=true;
        assert(clock.stage(edit,1,2,110,phrase)==Result::invalidBreath);
        std::vector<Clock::Event> full={{0,0xc0,1,0},{1,0xb0,64,127}};
        for (uint8_t key=50;key<66;++key) full.push_back({2,0x90,key,95});
        full.push_back({8,0x80,50,0});
        full.push_back({9,0xc0,0,0});
        full.push_back({10,0x91,71,88});
        for (auto& e:full) e.polyphonic=e.replace=true;
        full.back().displaced=51;
        assert(clock.stage(edit,1,2,3,full)==Result::lyric);
        full.back().displacedProgram=1;
        assert(clock.stage(edit,1,2,3,full)==Result::ok);
        full.back().displaced=52;
        assert(clock.stage(edit,1,2,3,full)==Result::lyric);
        full.back().displaced=51;
        full[1].b=0;
        assert(clock.stage(edit,1,2,3,full)==Result::lyric);
        std::cout<<"PASS held owner "<<hz<<" pedal and program change"<<std::endl;
        std::cout<<"PASS breath pickup "<<hz<<" CC22, channel isolation and limits"<<std::endl;
        std::cout<<"PASS linked channel change "<<hz<<" zero, pickup, stale and orphan\n";
    }
    using ostf_example::LiveKeys;
    LiveKeys saved(true,true);
    auto on=[&](unsigned ch,unsigned key) {
        if (!saved.update(ch,9,key,96)) return false;
        auto& entry=saved.at(ch,key);
        entry.held=key;
        entry.deferred=false;
        return true;
    };
    assert(saved.update(0,11,64,127));
    for (unsigned n=50;n<66;++n) assert(on(0,n));
    assert(saved.update(0,8,50,0) && saved.at(0,50).deferred);
    assert(on(1,70) && saved.displaced==51 && !saved.at(0,50).deferred);
    assert(on(0,50) && saved.displaced==199);
    assert(!on(1,70)); // old MIDI release still outstanding
    assert(saved.update(1,8,70,0));
    saved.at(0,50).closed=true;
    assert(!on(1,70));
    saved.at(0,50).closed=false;
    assert(on(1,70) && saved.displaced==51);
    assert(saved.update(0,11,123,0));
    assert(saved.update(0,11,64,0));
    assert(on(0,50) && !saved.displaced);
    std::cout<<"PASS saved takeover worker, pedal, stale release and closure"<<std::endl;
    LiveKeys voices(true);
    assert(voices.update(0,11,64,127));
    for (unsigned key=50;key<66;++key) {
        assert(voices.update(0,9,key,90));
        voices.at(0,key).held=key;
        assert(voices.update(0,8,key,0));
    }
    assert(!voices.update(1,9,70,100));
    assert(voices.update(0,11,123,0));
    assert(!voices.update(1,9,70,100));
    assert(voices.update(0,11,64,0));
    assert(voices.update(1,9,70,100));
    voices.at(1,70).held=70;
    for (unsigned key=50;key<65;++key) {
        assert(voices.update(0,9,key,90));
        voices.at(0,key).held=key;
    }
    assert(!voices.update(0,9,65,90));
    assert(voices.update(1,11,120,0));
    assert(voices.update(0,9,65,90));
    assert(voices.at(0,64).held==64 && voices.at(1,70).held==0);
    std::cout<<"PASS polyphony worker capacity, pedal, CC123 and channel CC120\n";
}
