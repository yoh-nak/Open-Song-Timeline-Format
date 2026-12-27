// SPDX-License-Identifier: MIT
#include "formant_handoff.hpp"
#include "formant_transport.hpp"
#include <thread>
#include "vocal_phrase.hpp"
#include <cassert>
#include <iostream>
#include <iomanip>

using namespace ostf_example;
using Instrument=FormantInstrument;
using Result=Instrument::Result;

static FormantBank exampleBank() {
    return {"example","1","test","1",{
        {"a",{770,1230,2650}},{"i",{300,2250,3050}},{"u",{330,860,2300}},
        {"e",{490,1960,2800}},{"o",{500,940,2490}},{"\xc9\xaf",{350,1300,2350}},
        {"\xc9\x91",{720,1080,2470}},{"y",{310,1720,2230}},{"\xc9\x9b",{600,1820,2660}}
    },.94,1.23};
}

static double magnitude(const float* p,unsigned n,unsigned hz,double frequency) {
    double a=0,b=0;
    for (unsigned i=0;i<n;++i) {
        const double phase=6.283185307179586*frequency*i/hz;
        a+=p[i]*std::cos(phase);
        b+=p[i]*std::sin(phase);
    }
    return 2*std::hypot(a,b)/n;
}

static void check(const Instrument& voice,const Instrument& other,unsigned hz) {
    VocalPlayer player;
    VocalEvent event{};
    assert(player.reset(hz));
    std::vector<float> out(hz), split(hz);
    double worst=0;
    // Check every table and recover the actual loop pitch including correction.
    auto rows=voice.bank().vowels;
    rows.push_back({"\xc9\xb4",{}});
    for (const auto& row:rows) for (unsigned key=36;key<=96;++key) {
        assert(voice.midi(event,0,0x90,key,127,row.ipa)==Result::ok);
        const auto& s=event.sample;
        assert(s.pcm && s.validLoop() && s.blend && std::abs(s.rootOffset)<.5);
        const unsigned period=s.loopEnd-s.blend;
        for (unsigned i=0;i<s.blend;++i) assert(s.at(i)==s.at(period+i));
        const double target=440*std::exp2((int(key)-69)/12.);
        const double hzLoop=48000*std::round(target*period/48000)/period;
        const double error=1200*std::log2(hzLoop*std::exp2(-s.rootOffset/12.)/target);
        worst=std::max(worst,std::abs(error));
        assert(player.reset(hz) && player.process(out.data(),hz/10,&event,1));
        assert(magnitude(out.data()+hz/100,hz/12,hz,target)>.001);
    }
    assert(worst<1e-8);
    // One sustained vowel, then a pitch wheel change and pedal release.
    VocalEvent events[6]{};
    assert(voice.midi(events[0],17,0x92,69,127,"a")==Result::ok);
    assert(voice.midi(events[1],hz/3,0xe2,127,127)==Result::ok);
    assert(voice.midi(events[2],hz/2,0xb2,64,127)==Result::ok);
    assert(voice.midi(events[3],hz*6/10,0x82,69,0)==Result::ok);
    assert(voice.midi(events[4],hz*7/10,0xb2,11,64)==Result::ok);
    assert(voice.midi(events[5],hz*8/10,0xb2,64,0)==Result::ok);
    assert(player.reset(hz) && player.process(out.data(),hz,events,6));
    assert(magnitude(out.data()+hz/10,hz/5,hz,440)>.04);
    assert(magnitude(out.data()+hz*4/10,hz/5,hz,493.88)>.04);
    assert(magnitude(out.data()+hz*71/100,hz/15,hz,493.88)>.015);
    assert(std::all_of(out.begin()+hz*9/10,out.end(),[](float v){return v==0;}));
    for (unsigned block:{1,257,512}) {
        assert(player.reset(hz));
        unsigned index=0;
        for (unsigned pos=0;pos<hz;pos+=block) {
            const unsigned n=std::min(hz-pos,block);
            VocalEvent batch[6]{};
            unsigned count=0;
            while (index<6 && events[index].offset<pos+n) {
                batch[count]=events[index++];
                batch[count++].offset-=pos;
            }
            assert(player.process(split.data()+pos,n,batch,count));
        }
        assert(split==out);
    }
    // Switch banks on channel 2. Channel 1 must continue unmodified.
    VocalEvent pair[2]={{},{}};
    assert(voice.midi(pair[0],0,0x90,69,64,"a")==Result::ok);
    assert(voice.midi(pair[1],0,0x91,69,64,"a")==Result::ok);
    assert(player.reset(hz) && player.process(out.data(),hz,pair,2));
    assert(other.midi(pair[1],hz/2,0x91,69,64,"a")==Result::ok);
    VocalEvent first[2]={pair[0],{}};
    assert(voice.midi(first[1],0,0x91,69,64,"a")==Result::ok);
    VocalEvent changed[]={first[0],first[1],pair[1]};
    assert(player.reset(hz) && player.process(split.data(),hz,changed,3));
    assert(std::equal(out.begin(),out.begin()+hz/2,split.begin()));
    assert(!std::equal(out.begin()+hz/2,out.end(),split.begin()+hz/2));
    std::vector<float> left(hz),right(hz);
    assert(player.reset(hz) && player.process(left.data(),hz,first,1));
    VocalEvent changes[]={first[1],pair[1]};
    assert(player.reset(hz) && player.process(right.data(),hz,changes,2));
    for (unsigned i=0;i<hz;++i) assert(split[i]==left[i]+right[i]);
    std::cout<<"PASS "<<hz<<" Hz: 610 tables, MIDI bend/pedal/CC11, 1/257/512, bank change\n";
}

// Measure each harmonic of the actual quantized table (not the generator weights).
static void spectrum(const Instrument& voice) {
    std::cout<<std::setprecision(12);
    auto rows=voice.bank().vowels;
    rows.push_back({"\xc9\xb4",{}});
    rows.push_back({"labial",{}});
    rows.push_back({"velar",{}});
    for (const auto& row:rows) for (unsigned key=36;key<=96;++key) {
        VocalEvent e{};
        if (row.ipa=="labial" || row.ipa=="velar") {
            auto cv=FormantSyllable::prepare(voice,69,row.ipa=="labial"?"p":"k","a",960,1);
            assert(voice.midi(e,0,0x90,key,127,"\xc9\xb4")==Result::ok);
            VocalSyllable n{e,0,0,12000};
            VocalSyllable next{{0,1,VocalAction::on,69,1,cv->sample()},960,12000,24000};
            assert(cv->linkNasal(voice,"\xe3\x82\x93",n,next,48000));
            e.sample=n.on.targetLoop;
            assert(e.sample.pcm);
        } else assert(voice.midi(e,0,0x90,key,127,row.ipa)==Result::ok);
        const unsigned period=e.sample.loopEnd-e.sample.blend;
        std::vector<float> wave(period);
        for (unsigned i=0;i<period;++i) wave[i]=e.sample.at(i)/.75f;
        const double target=440*std::exp2((int(key)-69)/12.);
        const double f=target*std::exp2(e.sample.rootOffset/12.);
        std::cout<<voice.bank().singer<<" "<<row.ipa<<" "<<key;
        for (unsigned k=1;k<=48 && k*target<=10000;++k)
            std::cout<<" "<<magnitude(wave.data(),period,48000,f*k);
        std::cout<<"\n";
    }
}

static void checkSyllables(const Instrument& voice,unsigned hz) {
    using CV=FormantSyllable;
    const char* phones[]={"s","h","\xc9\x95","\xc3\xa7","\xc9\xb8","p","t","k",
                          "t\xcd\xa1s","t\xcd\xa1\xc9\x95",
                          "m","n","l","\xc9\xbe","b","d","\xc9\xa1"};
    const double closure[]={0,0,0,0,0,.18,.15,.22,.20,.22};
    VocalPlayer player;
    std::vector<float> out(hz), split(hz);
    double worst=0;
    double worstSample=0;
    unsigned count=0;
    for (unsigned j=0;j<17;++j) for (const auto& row:voice.bank().vowels) {
        const unsigned length=2400+17*j;
        auto cv=CV::prepare(voice,69,phones[j],row.ipa,length,123);
        const auto sample=cv->sample();
        assert(sample.validLoop() && sample.loopStart>length && cv->vowelFrame()==length);
        double power=0;
        for (unsigned i=0;i<length;++i) {
            if (j<10 && i<unsigned(std::round(closure[j]*length))) assert(sample.at(i)==0);
            power+=sample.at(i)*sample.at(i);
        }
        assert(power/length>1e-6 && sample.at(length)==0);
        if (j<10) assert(sample.at(length-1)==0);
        else {
            const unsigned period=sample.loopEnd-sample.loopStart-sample.blend;
            // Phase continuation across the vowel boundary without a second fade.
            assert(std::abs(sample.at(length-1)-sample.at(length+period-1))<.0001);
            for (unsigned i=0;i<period;++i)
                assert(sample.at(length+i)==sample.at(length+period+i));
            auto variant=CV::prepare(voice,69,phones[j],row.ipa,length,567);
            assert((std::memcmp(variant->sample().pcm,sample.pcm,2*length)==0)==(j<14));
            assert(std::memcmp(variant->sample().pcm+2*length,sample.pcm+2*length,
                               2*(sample.frames-length))==0);
        }
        VocalEvent on{};
        assert(vocalMidi(on,0,0x90,69,127,sample) && player.reset(hz));
        const auto target=hz/10;
        std::uint64_t attack=0;
        assert(player.planAttack(attack,on,cv->vowelFrame(),target));
        on.offset=unsigned(attack);
        const double step=48000./hz*std::exp2(-sample.rootOffset/12.);
        worst=std::max(worst,std::abs(attack+length/step-target));
        assert(player.process(out.data(),hz/3,&on,1));
        assert(std::all_of(out.begin(),out.begin()+attack,[](float x){return x==0;}));
        assert(std::any_of(out.begin()+attack,out.begin()+target,[](float x){return x!=0;}));
        // Independently resample the two sides of the boundary. The player's
        // attack ramp has ended, so unity velocity should reproduce the PCM.
        for (unsigned f=target-hz/200;f<target+hz/200;++f) {
            const double src=(f-attack)*step;
            const auto i=unsigned(src);
            auto read=[&](unsigned frame) {
                const int x=sample.pcm[frame*2]+256*sample.pcm[frame*2+1];
                return (x>32767 ? x-65536 : x)/32768.;
            };
            const double reference=read(i)+(read(i+1)-read(i))*(src-i);
            worstSample=std::max(worstSample,std::abs(reference-out[f]));
        }
        assert(magnitude(out.data()+hz/5,hz/10,hz,440)>.001);
        ++count;
    }
    assert(count==153 && worst<=.5 && worstSample<1e-6);
    auto a=CV::prepare(voice,69,"s","a",2880,17);
    auto b=CV::prepare(voice,69,"k","i",1920,19);
    auto alternate=CV::prepare(voice,69,"s","a",2880,18);
    assert(std::memcmp(a->sample().pcm,alternate->sample().pcm,5760)!=0);
    assert(std::memcmp(a->sample().pcm+5760,alternate->sample().pcm+5760,
                        2*(a->sample().frames-2880))==0);
    VocalSyllable notes[]={
        {{0,1,VocalAction::on,69,.8f,a->sample(),0,1},a->vowelFrame(),hz/10,hz/3},
        {{0,1,VocalAction::on,69,.8f,b->sample(),0,2},b->vowelFrame(),hz/3,hz/2},
        {{0,1,VocalAction::on,69,.8f,a->sample(),0,3},a->vowelFrame(),hz*8/10,hz*9/10}
    };
    VocalBendPoint bend[]={{hz/4,1},{hz*3/5,0}};
    VocalPhrase phrase;
    assert(phrase.prepare(hz,notes,3,bend,2));
    const auto begin=phrase.frame();
    assert(phrase.render(out.data(),hz));
    assert(std::all_of(out.begin()+hz*6/10-begin,out.begin()+hz*7/10-begin,
                       [](float x){return x==0;}));
    for (unsigned n:{1,257,512}) {
        assert(phrase.seek(begin));
        for (unsigned pos=0;pos<hz;pos+=n)
            assert(phrase.render(split.data()+pos,std::min(n,hz-pos)));
        assert(out==split);
    }
    assert(phrase.seek(hz/3));
    assert(phrase.render(split.data(),hz/4));
    assert(std::equal(split.begin(),split.begin()+hz/4,out.begin()+hz/3-begin));
    // A voiced phrase across dissimilar gates, with one rest.
    auto ma=CV::prepare(voice,69,"m","a",2880,17);
    auto ni=CV::prepare(voice,69,"n","i",1920,19);
    auto da=CV::prepare(voice,69,"d","a",2880,17);
    notes[0].on.sample=ma->sample();
    notes[1].on.sample=ni->sample();
    notes[2].on.sample=da->sample();
    assert(phrase.prepare(hz,notes,3,bend,2) && phrase.frame()==begin);
    assert(phrase.render(out.data(),hz));
    assert(std::all_of(out.begin()+hz*6/10-begin,out.begin()+hz*7/10-begin,
                       [](float x){return x==0;}));
    for (unsigned n:{1,257,512}) {
        assert(phrase.seek(begin));
        for (unsigned pos=0;pos<hz;pos+=n)
            assert(phrase.render(split.data()+pos,std::min(n,hz-pos)));
        assert(out==split);
    }
    assert(phrase.seek(hz/3));
    assert(phrase.render(split.data(),hz/4));
    assert(std::equal(split.begin(),split.begin()+hz/4,out.begin()+hz/3-begin));
    std::cout<<"PASS CV "<<hz<<" Hz 153 pairs, max boundary error "<<worst
             <<" frames, PCM error "<<worstSample<<", phrase bend/rest/seek 1/257/512\n";
}

static void checkNasal(const Instrument& voice,unsigned hz) {
    constexpr auto nasal="\xc9\xb4";
    VocalEvent vowel{},n{};
    assert(voice.midi(vowel,0,0x90,69,100,"a")==Result::ok);
    assert(voice.midi(n,0,0x90,71,100,nasal)==Result::ok);
    assert(n.sample.validLoop() && n.sample.loopStart==0);
    auto da=FormantSyllable::prepare(voice,69,"d","a",1920,19);
    VocalPlayer planner;
    std::uint64_t start=99;
    assert(planner.reset(hz));
    assert(!planner.planAttack(start,n,1,hz) && start==99);
    assert(planner.planAttack(start,n,0,hz) && start==hz);
    vowel.noteId=1;
    n.noteId=2;
    VocalSyllable notes[]={
        {vowel,0,0,hz/5},
        {n,0,hz/5,hz/2},
        {{0,1,VocalAction::on,69,.8f,da->sample(),0,3},da->vowelFrame(),hz/2,hz*7/10},
        {n,0,hz*8/10,hz*9/10}
    };
    notes[3].on.noteId=4;
    VocalBendPoint bends[]={{hz/4,1},{hz*2/5,0}};
    VocalPhrase phrase;
    assert(phrase.prepare(hz,notes,4,bends,2) && phrase.frame()==0);
    std::vector<float> out(hz),split(hz);
    assert(phrase.render(out.data(),hz));
    // Both joins and the isolated nasal must retain energy. Check each 5 ms.
    for (unsigned ms:{190,195,200,205,300,450,455,460,465,490,500,825}) {
        double energy=0;
        for (unsigned i=ms*hz/1000;i<(ms+5)*hz/1000;++i) energy+=out[i]*out[i];
        assert(energy>.001);
    }
    for (unsigned ms:{770,970})
        assert(std::all_of(out.begin()+ms*hz/1000,out.begin()+(ms+30)*hz/1000,
                           [](float x){return x==0;}));
    for (unsigned size:{1,257,512}) {
        assert(phrase.seek(0));
        for (unsigned i=0;i<hz;i+=size)
            assert(phrase.render(split.data()+i,std::min(size,hz-i)));
        assert(out==split);
    }
    for (unsigned ms:{201,310,461,812}) {
        unsigned pos=ms*hz/1000;
        assert(phrase.seek(pos) && phrase.render(split.data(),512));
        assert(std::equal(split.begin(),split.begin()+512,out.begin()+pos));
    }
    std::cout<<"PASS nasal "<<hz<<" Hz, connected, isolated, bend/rest/seek\n";
}

static void checkContext(const Instrument& voice,unsigned hz) {
    constexpr auto kana="\xe3\x82\x93";
    constexpr auto ipa="\xc9\xb4";
    VocalEvent e{};
    assert(voice.midi(e,0,0x90,69,100,ipa)==Result::ok);
    e.noteId=1;
    const VocalBendPoint bend[]={{hz/8,2},{hz/3,-1}};
    const unsigned char* labial=nullptr;
    const unsigned char* velar=nullptr;
    for (auto phone:{"p","b","m","k","\xc9\xa1","t"}) {
        auto cv=FormantSyllable::prepare(voice,69,phone,"a",1920,4);
        VocalSyllable notes[]={{e,0,0,hz/2},
            {{0,1,VocalAction::on,69,1,cv->sample(),0,2},1920,hz/2,hz*3/4}};
        auto& n=notes[0];
        auto& next=notes[1];
        const auto link=[&](const char* text) {
            return cv->linkNasal(voice,text,n,next,hz,bend,2);
        };
        assert(!link("N") && link(ipa) && !n.on.targetLoop.pcm);
        --n.off;
        assert(link(kana) && !n.on.targetLoop.pcm);
        ++n.off;
        next.on.channel=2;
        assert(link(kana) && !n.on.targetLoop.pcm);
        next.on.channel=1;
        VocalPhrase phrase;
        std::vector<float> plain(hz),out(hz),split(hz);
        assert(phrase.prepare(hz,notes,2,bend,2) && phrase.render(plain.data(),hz));
        assert(link(*phone=='m' ? "\xe3\x83\xb3":kana));
        if (*phone=='t') { assert(!n.on.targetLoop.pcm); continue; }
        auto& group=(*phone=='p'||*phone=='b'||*phone=='m') ? labial:velar;
        if (!group) group=n.on.targetLoop.pcm;
        assert(group && group==n.on.targetLoop.pcm && group!=e.sample.pcm);
        assert(!link(kana));
        VocalPlayer planner;
        std::uint64_t attack;
        assert(planner.reset(hz) && planner.planBentAttack(attack,next.on,1920,hz/2,0,bend,2));
        assert(n.on.blendFrames==hz*80/1000 && n.on.delayFrames+n.on.blendFrames==attack);
        assert(phrase.prepare(hz,notes,2,bend,2) && phrase.render(out.data(),hz));
        assert(std::equal(out.begin(),out.begin()+n.on.delayFrames,plain.begin()));
        assert(out!=plain);
        assert(std::equal(out.begin()+hz/2,out.end(),plain.begin()+hz/2));
        for (unsigned block:{1,257,512}) {
            assert(phrase.seek(0));
            for (unsigned i=0;i<hz;i+=block)
                assert(phrase.render(split.data()+i,std::min(block,hz-i)));
            assert(out==split);
        }
        const unsigned mid=n.on.delayFrames+n.on.blendFrames/2;
        assert(phrase.seek(mid) && phrase.render(split.data(),512));
        assert(std::equal(split.begin(),split.begin()+512,out.begin()+mid));
        auto bad=n.on;
        ++bad.targetLoop.loopEnd;
        assert(!planner.process(split.data(),512,&bad,1));
        n.on=e;
        n.target=hz*35/100;
        assert(link(kana) && n.on.blendFrames==(attack-n.target)/3);
    }
    assert(labial!=velar);
    std::cout<<"PASS nasal context "<<hz<<" Hz, 5 onsets, explicit IPA, rests, seek\n";
}

static void checkTies(const Instrument& voice,const Instrument& other,unsigned hz) {
    constexpr auto kana="\xe3\x82\x93";
    constexpr auto ipa="\xc9\xb4";
    auto ka=FormantSyllable::prepare(voice,69,"k","a",1920,3);
    const auto nasal=[&](unsigned key,int id,unsigned begin,unsigned end) {
        VocalEvent e{};
        assert(voice.midi(e,0,0x90,key,100,ipa)==Result::ok);
        e.noteId=id;
        return VocalSyllable{e,0,begin,end};
    };
    const unsigned change=hz*42/100, boundary=hz/2;
    VocalSyllable notes[]={nasal(69,1,0,hz/5),nasal(69,2,hz/5,change),
        nasal(69,3,change,boundary),
        {{0,1,VocalAction::on,69,1,ka->sample(),0,4},1920,boundary,hz*7/10},
        nasal(69,5,hz*8/10,hz*9/10),nasal(69,6,hz*9/10,hz)};
    NasalRun runs[]={{0,3,kana,ka.get()},{4,2,ipa}};
    VocalBendPoint bend[]={{hz/5,1},{change,2},{change,-1},{hz*6/10,0}};
    VocalPart part{notes,6,bend,4};
    VocalPhrase phrase,reference;
    std::vector<float> full(hz),out(hz),split(hz);
    assert(prepareNasalTies(phrase,hz,voice,part,runs,2));
    assert(phrase.render(full.data(),hz));
    VocalSyllable merged[]={nasal(69,1,0,boundary),notes[3],nasal(69,5,hz*8/10,hz)};
    assert(ka->linkNasal(voice,kana,merged[0],merged[1],hz,bend,4));
    assert(merged[0].on.delayFrames<change);
    assert(reference.prepare(hz,merged,3,bend,4) && reference.render(out.data(),hz));
    assert(full==out);
    // The two pitch changes share one uninterrupted loop and one nasal fade.
    notes[1]=nasal(72,2,hz/5,change);
    notes[2]=nasal(67,3,change,boundary);
    assert(prepareNasalTies(phrase,hz,voice,part,runs,2) && phrase.render(out.data(),hz));
    assert(notes[1].on.key==72 && !notes[0].on.targetLoop.pcm);
    assert(std::equal(out.begin(),out.begin()+hz/5,full.begin()));
    assert(!std::equal(out.begin()+hz/5,out.begin()+change,full.begin()+hz/5));
    assert(std::equal(out.begin()+boundary,out.end(),full.begin()+boundary));
    const auto pickup=merged[0].on.delayFrames+merged[0].on.blendFrames;
    VocalBendPoint expected[]={{hz/5,4},{change,-3},{pickup,-1},{hz*6/10,0}};
    assert(reference.prepare(hz,merged,3,expected,4) && reference.render(split.data(),hz));
    assert(out==split);
    for (unsigned block:{1,257,512}) {
        assert(phrase.seek(0));
        for (unsigned pos=0;pos<hz;pos+=block)
            assert(phrase.render(split.data()+pos,std::min(block,hz-pos)));
        assert(split==out);
    }
    for (unsigned frame:{change-1,change+1,pickup+1,hz*9/10}) {
        assert(phrase.seek(frame) && phrase.render(split.data(),512));
        assert(std::equal(split.begin(),split.begin()+512,out.begin()+frame));
    }
    assert(phrase.seek(0));
    const auto rejected=[&](){assert(!prepareNasalTies(phrase,hz,voice,part,runs,2));};
    assert(!prepareNasalTies(phrase,hz,other,part,runs,2));
    auto original=notes[1];
    ++notes[1].target; rejected(); notes[1]=original;
    notes[1].on.noteId=6; rejected(); notes[1]=original;
    notes[1].on.channel=2; rejected(); notes[1]=original;
    notes[1].on.value=.4f; rejected(); notes[1]=original;
    ++notes[1].on.sample.frames; rejected(); notes[1]=original;
    notes[1]=nasal(93,2,hz/5,change); rejected(); notes[1]=original;
    runs[1].first=2; rejected(); runs[1].first=4;
    runs[0].reading="N"; rejected(); runs[0].reading=kana;
    assert(phrase.frame()==0 && phrase.render(split.data(),hz) && out==split);
    // Pick a fractional pickup where replaying the combined curve backwards
    // would steal a frame from the preceding low note. The CV must stay put.
    notes[2]=nasal(47,3,change,boundary);
    bool witnessed=false;
    for (unsigned len=1910;len<1940 && !witnessed;++len) {
        auto cv=FormantSyllable::prepare(voice,69,"k","a",len,3);
        notes[3].on.sample=cv->sample();
        notes[3].sourceVowel=len;
        runs[0].following=cv.get();
        VocalPlayer clock;
        std::uint64_t correct=0,wrong=0;
        assert(clock.reset(hz) && clock.planBentAttack(correct,notes[3].on,len,boundary,0,bend,4));
        VocalBendPoint combined[]={{change,-23},{correct,-1}};
        assert(clock.planBentAttack(wrong,notes[3].on,len,boundary,0,combined,2));
        if (wrong==correct) continue;
        witnessed=true;
        VocalPhrase low,high;
        assert(prepareNasalTies(low,hz,voice,part,runs,2) && low.render(split.data(),hz));
        notes[2]=nasal(69,3,change,boundary);
        assert(prepareNasalTies(high,hz,voice,part,runs,2) && high.render(out.data(),hz));
        assert(std::equal(out.begin()+boundary,out.end(),split.begin()+boundary));
    }
    assert(witnessed);
    std::cout<<"PASS tied nasal "<<hz<<" Hz, two runs, bend, pickup, seek, rollback\n";
}

static void checkKeyTables(const Instrument& voice,unsigned hz) {
    constexpr auto ipa="\xc9\xb4";
    const auto nasal=[&](int key,int id,unsigned start,unsigned off) {
        VocalEvent e{};
        assert(voice.midi(e,0,0x90,key,100,ipa)==Result::ok);
        e.noteId=id;
        return VocalSyllable{e,0,start,off};
    };
    const unsigned change=hz/5+37;
    VocalSyllable notes[]={nasal(69,1,0,change),nasal(81,2,change,hz*3/5)};
    VocalPart part{notes,2};
    NasalRun run{0,2,ipa,nullptr,true};
    VocalPhrase phrase,reference;
    std::vector<float> keyed(hz),legacy(hz),direct(hz);
    assert(prepareNasalTies(phrase,hz,voice,part,&run,1) && phrase.render(keyed.data(),hz));
    run.useKeyTables=false;
    assert(prepareNasalTies(reference,hz,voice,part,&run,1) && reference.render(legacy.data(),hz));
    assert(std::equal(keyed.begin(),keyed.begin()+change,legacy.begin()));
    const auto high=nasal(81,1,0,hz*3/5);
    assert(reference.prepare(hz,&high,1) && reference.render(direct.data(),hz));
    // Compare sustained harmonics against playing the destination key alone.
    // 200 ms at 880 Hz contains exactly 176 cycles, regardless of start phase.
    double error=0,oldError=0;
    for (unsigned k=1;k<=10;++k) {
        const auto band=[&](const std::vector<float>& x) {
            return magnitude(x.data()+hz*3/10,hz/5,hz,880*k);
        };
        error=std::max(error,std::abs(band(keyed)-band(direct)));
        oldError=std::max(oldError,std::abs(band(legacy)-band(direct)));
    }
    assert(error<.0001 && oldError>.001);
    // First join sample must be the continuation of the previous oscillator.
    assert(keyed[change]==legacy[change]);
    // A non-integral first gate must retain its phase, not restart at zero.
    const auto& sample=notes[1].on.sample;
    const double cycle=(sample.loopEnd-sample.blend)/36.;
    const double phase=std::fmod(440.*change/hz,1.);
    for (unsigned i=hz/200;i<hz/100;++i) {
        const float expected=notes[1].on.value*sample.at((phase+880.*i/hz)*cycle);
        assert(std::abs(keyed[change+i]-expected)<.00001);
    }
    // MIDI intervals do not consume the host's pitch-bend range.
    notes[1]=nasal(96,2,change,hz*3/5);
    run.useKeyTables=true;
    assert(prepareNasalTies(phrase,hz,voice,part,&run,1));
    assert(phrase.render(keyed.data(),hz));
    assert(magnitude(keyed.data()+hz*3/10,hz/5,hz,440*std::exp2(27./12))>.001);
    auto ka=FormantSyllable::prepare(voice,69,"k","a",1920,3);
    VocalSyllable chain[]={nasal(69,1,0,hz/5),nasal(72,2,hz/5,hz*42/100),
        nasal(67,3,hz*42/100,hz/2),
        {{0,1,VocalAction::on,69,1,ka->sample(),0,4},1920,hz/2,hz*7/10}};
    VocalBendPoint bends[]={{hz/5,1},{hz*42/100,-1},{hz*6/10,0}};
    NasalRun linked{0,3,"\xe3\x82\x93",ka.get(),true};
    VocalPart sequence{chain,4,bends,3};
    assert(prepareNasalTies(phrase,hz,voice,sequence,&linked,1) && phrase.render(keyed.data(),hz));
    linked.reading=ipa;
    assert(prepareNasalTies(reference,hz,voice,sequence,&linked,1) && reference.render(direct.data(),hz));
    assert(std::equal(keyed.begin(),keyed.begin()+hz*36/100,direct.begin()));
    assert(!std::equal(keyed.begin()+hz*43/100,keyed.begin()+hz*45/100,direct.begin()+hz*43/100));
    assert(std::equal(keyed.begin()+hz/2,keyed.end(),direct.begin()+hz/2));
    for (unsigned size:{1,257,512}) {
        assert(phrase.seek(0));
        for (unsigned i=0;i<hz;i+=size)
            assert(phrase.render(direct.data()+i,std::min(size,hz-i)));
        assert(direct==keyed);
    }
    for (unsigned start:{hz/5+1,hz*42/100+1,hz*44/100}) {
        assert(phrase.seek(start) && phrase.render(direct.data(),512));
        assert(std::equal(direct.begin(),direct.begin()+512,keyed.begin()+start));
    }
    std::cout<<"PASS keyed "<<voice.bank().singer<<" "<<hz<<" Hz peak harmonic delta "
             <<error<<" vs transposed "<<oldError<<"\n";
}

static void checkLyrics(const Instrument& voice,const Instrument& other,bool dump) {
    using I=LyricIssue;
    using S=PreparedLyric::Source;
    unsigned count=0,missing=0;
    for (unsigned u=0x3041;u<=0x30ff;++u) {
        const std::string text{char(0xe3),char(0x80|((u>>6)&63)),char(0x80|(u&63))};
        auto a=prepareLyric(voice,{text},2,69,100,0,17);
        if (a.issue==I::unsupportedReading) continue;
        const unsigned frames=a.onset.empty()?0:1920;
        if (frames) a=prepareLyric(voice,{text},2,69,100,frames,17);
        assert(a.issue==I::none && a.source==S::display && a.on.sample.pcm);
        assert(a.on.channel==2 && a.on.key==69 && a.input.text==text);
        auto b=prepareLyric(voice,{"display",text,"ja-JP"},2,69,100,frames,17);
        assert(b.issue==I::none && b.source==S::pronunciation && b.input.text=="display");
        FormantLyric unit{"display","other","ja","ipa",{a.nucleus}};
        if (frames) unit.symbols.insert(unit.symbols.begin(),a.onset);
        auto c=prepareLyric(voice,unit,2,69,100,frames,17);
        assert(c.issue==I::none && c.source==S::explicitPhones && c.input.pronunciation=="other");
        for (const auto* x:{&b,&c}) {
            assert(a.on.sample.frames==x->on.sample.frames);
            assert(!std::memcmp(a.on.sample.pcm,x->on.sample.pcm,2*a.on.sample.frames));
        }
        auto d=prepareLyric(other,{text},2,69,100,frames,17);
        if (a.nucleus=="\xc9\xaf") {
            assert(d.issue==I::missingBankPhone && d.nucleus==a.nucleus && !d.on.sample.pcm);
            ++missing;
        } else {
            assert(d.issue==I::none && d.on.sample.pcm);
            assert(std::memcmp(d.on.sample.pcm,a.on.sample.pcm,2*a.on.sample.frames));
        }
        if (dump) std::cout<<u<<" "<<(frames?a.onset:"-")<<" "<<a.nucleus;
        for (unsigned gate:{1440,4327,24000}) {
            auto automatic=prepareLyric(voice,{text},2,69,100,std::nullopt,17,gate);
            assert(automatic.issue==I::none && automatic.on.sample.pcm);
            assert(automatic.vowelFrame==(automatic.cv ? automatic.cv->vowelFrame():0));
            if (dump) std::cout<<" "<<automatic.vowelFrame;
        }
        if (dump) std::cout<<"\n";
        ++count;
    }
    if (dump) return;
    const auto ka="\xe3\x81\x8b";
    const auto n="\xe3\x82\x93";
    const auto reject=[&](FormantLyric unit,I issue,unsigned frames=1920,unsigned key=69) {
        auto x=prepareLyric(voice,unit,1,key,100,frames,1);
        assert(x.issue==issue && !x.cv && !x.on.sample.pcm && x.input.symbols==unit.symbols);
    };
    reject({ka,""},I::unsupportedReading);
    reject({ka,ka,"en"},I::unsupportedLanguage);
    reject({ka,ka,"ja","x-sampa",{"k","a"}},I::unsupportedAlphabet);
    reject({ka,ka,"ja","ipa",{}},I::invalidSequence);
    reject({ka,ka,"ja","ipa",{"k","a","i"}},I::invalidSequence);
    reject({ka,ka,"ja","ipa",{"z","a"}},I::unsupportedOnset);
    reject({ka,ka,"ja","ipa",{"k","x"}},I::unsupportedNucleus);
    reject({ka},I::invalidTiming,479);
    assert(prepareLyric(voice,{ka},1,69,100,std::nullopt,1,1439).issue==I::invalidTiming);
    assert(prepareLyric(voice,{ka},1,69,100,0,1,24000).issue==I::invalidTiming);
    assert(prepareLyric(voice,{ka},1,69,100,1921,1,24000).vowelFrame==1921);
    reject({n},I::invalidTiming);
    reject({ka},I::invalidNote,1920,35);
    auto inferred=prepareLyric(voice,{n},1,69,100,0,17);
    auto fixed=prepareLyric(voice,{n,n,"ja","ipa",{"\xc9\xb4"}},1,69,100,0,17);
    auto next=prepareLyric(voice,{"display",ka,"ja"},1,69,100,std::nullopt,17,12000);
    assert(inferred.nasalReading()==n && fixed.nasalReading()=="\xc9\xb4" && next.cv);
    inferred.on.noteId=1;
    next.on.noteId=2;
    VocalSyllable notes[]={{inferred.on,0,0,12000},{next.on,next.cv->vowelFrame(),12000,24000}};
    VocalPhrase phrase;
    assert(next.cv->linkNasal(voice,inferred.nasalReading(),notes[0],notes[1],48000));
    assert(notes[0].on.targetLoop.pcm && phrase.prepare(48000,notes,2));
    std::vector<float> out(24000);
    assert(phrase.render(out.data(),24000));
    assert(magnitude(out.data()+2400,4800,48000,440)>.001);
    assert(magnitude(out.data()+14400,4800,48000,440)>.001);
    std::cout<<"PASS lyric routes "<<count<<" kana, "<<missing<<" missing bank phones\n";
}

static void checkHostPhrase(unsigned hz) {
    using Bank=std::shared_ptr<const Instrument>;
    using E=PhraseDiagnostic::Issue;
    auto spec=exampleBank();
    Bank bank=Instrument::prepare(spec);
    spec.vowels.resize(5);
    spec.singer="other";
    spec.scale=1.09;
    spec.slope=1.02;
    Bank other=Instrument::prepare(spec);
    const auto ka="\xe3\x81\x8b";
    const auto n="\xe3\x82\x93";
    const auto u="\xe3\x81\x86";
    std::vector<FormantUnit> units={{"nasal",{n}},{"last",{"x",{},"es","ipa",{"m","a"}}},
                                   {"first",{"display",ka,"ja"}},{"end",{u}}};
    std::vector<FormantNote> notes={
        {10,69,100,hz/10,hz/5,"first",1920,11},
        {11,72,100,hz/5,hz*3/10,"first"},
        {12,69,100,hz*3/10,hz*4/10,"nasal"},
        {13,71,100,hz*4/10,hz/2,"nasal"},
        {14,69,100,hz/2,hz*6/10,"last",1440,19},
        {15,69,100,hz*8/10,hz*9/10,"end"}};
    const std::vector<VocalBendPoint> bends={{hz/4,1},{hz*42/100,-1},{hz/2,0}};
    FormantPhrase host;
    std::vector<float> full(hz),split(hz);
    assert(!host.render(split.data(),1) && !host.seek(0));
    assert(host.prepare(bank,hz,2,notes,units,bends).ok());
    const auto start=host.frame();
    assert(start<hz/10 && host.render(full.data(),hz));
    // Independent assembly, with explicit phones and no consonant on note 11.
    {
        auto first=FormantSyllable::prepare(*bank,69,"k","a",1920,11);
        auto last=FormantSyllable::prepare(*bank,69,"m","a",1440,19);
        const char* ipa[]={"a","a","\xc9\xb4","\xc9\xb4","a","\xc9\xaf"};
        VocalSyllable gates[6]{};
        for (unsigned i=0;i<6;++i) {
            auto& g=gates[i];
            assert(bank->midi(g.on,0,0x91,notes[i].key,100,ipa[i])==Result::ok);
            g.on.noteId=notes[i].id;
            g.target=notes[i].target;
            g.off=notes[i].off;
        }
        gates[0].on.sample=first->sample();
        gates[0].sourceVowel=1920;
        gates[4].on.sample=last->sample();
        gates[4].sourceVowel=1440;
        NasalRun run{2,2,n,last.get(),true};
        VocalPhrase reference;
        assert(prepareNasalTies(reference,hz,*bank,{gates,6,bends.data(),bends.size()},&run,1));
        assert(reference.frame()==start && reference.render(split.data(),hz) && split==full);
    }
    assert(std::all_of(full.begin()+hz*7/10-start,full.begin()+hz*79/100-start,
                       [](float x){return x==0;}));
    for (unsigned block:{1,257,512}) {
        assert(host.seek(start));
        for (unsigned i=0;i<hz;i+=block)
            assert(host.render(split.data()+i,std::min(block,hz-i)));
        assert(full==split);
    }
    assert(host.seek(hz*43/100));
    auto saved=host.frame();
    auto missing=host.prepare(other,hz,2,notes,units,bends);
    assert(missing.issue==E::lyric && missing.noteId==15 && missing.unitId=="end" &&
           missing.lyricIssue==LyricIssue::missingBankPhone && missing.phone=="\xc9\xaf");
    const auto bad=[&](std::vector<FormantNote> broken,E issue) {
        assert(host.prepare(bank,hz,2,broken,units,bends).issue==issue && host.frame()==saved);
    };
    auto copy=notes;
    copy[1].unitId.clear(); bad(copy,E::binding); copy=notes;
    copy[0].unitId="missing"; bad(copy,E::binding); copy=notes;
    copy[0].target=0; bad(copy,E::pickup); copy=notes;
    copy[1].id=10; bad(copy,E::invalidNote); copy=notes;
    ++copy[1].target; bad(copy,E::binding); copy=notes;
    copy[1].onsetFrames=1440; bad(copy,E::binding); copy=notes;
    copy[3].velocity=80; bad(copy,E::articulation); copy=notes;
    copy[5].unitId="first"; bad(copy,E::binding);
    auto dup=units; dup[1].id="nasal";
    assert(host.prepare(bank,hz,2,notes,dup,bends).issue==E::invalidUnit);
    std::weak_ptr<const Instrument> borrowed=bank;
    bank.reset();
    notes.clear();
    units.clear();
    assert(!borrowed.expired() && host.frame()==saved && host.render(split.data(),512));
    assert(std::equal(split.begin(),split.begin()+512,full.begin()+saved-start));

    // Ordered one-to-one mode is exactly equivalent to explicit unit IDs.
    units={{"n",{n}},{"k",{ka}}};
    notes={{1,69,100,0,hz/4},{2,69,100,hz/4,hz/2}};
    assert(host.prepare(other,hz,1,notes,units).ok() && borrowed.expired());
    assert(host.render(full.data(),hz));
    assert(host.prepareKana(other,hz,1,notes,std::string(n)+ka).ok());
    assert(host.render(split.data(),hz) && full==split);
    assert(host.prepareKana(other,hz,1,notes,n).issue==E::binding);
    assert(host.prepareKana(other,hz,1,notes,std::string(n)+ka+ka).issue==E::binding);
    const auto unknown=host.prepareKana(other,hz,1,notes,std::string(n)+" ");
    assert(unknown.noteId==2 && unknown.lyricIssue==LyricIssue::unsupportedReading);
    const auto noU=host.prepareKana(other,hz,1,notes,std::string(n)+u);
    assert(noU.noteId==2 && noU.phone=="\xc9\xaf" && noU.lyricIssue==LyricIssue::missingBankPhone);
    assert(host.frame()==hz);
    notes[0].unitId="n";
    notes[1].unitId="k";
    assert(host.prepare(other,hz,1,notes,units).ok() && host.render(split.data(),hz));
    assert(full==split);
    std::cout<<"PASS host lyrics "<<hz<<" Hz, bindings, ties, bank rollback, seek\n";
}

static void checkHostEnsemble(unsigned hz) {
    using Bank=std::shared_ptr<const Instrument>;
    using E=EnsembleDiagnostic::Issue;
    auto spec=exampleBank();
    Bank lead=Instrument::prepare(spec);
    spec.singer="low";
    spec.vowels.resize(5);
    spec.slope=1.02;
    spec.scale=1.09;
    Bank low=Instrument::prepare(spec);
    const std::uint64_t base=1ULL<<36;
    // Deliberately reuse note IDs and channel 1. Put the later pickup first.
    FormantStem harmony{"chorus",low,1,
        {{1,57,90,base+hz/4,base+hz*4/10,"N"},
         {2,60,90,base+hz*4/10,base+hz/2,"N"},
         {3,60,90,base+hz/2,base+hz*7/10,"K",2400,5}},
        std::vector<FormantUnit>{{"N",{"\xe3\x82\x93"}},{"K",{"x",{},"ja","ipa",{"k","a"}}}},
        {{base+hz*3/10,1},{base+hz*45/100,0}}};
    FormantStem melody{"lead",lead,1,
        {{1,69,100,base+hz/10,base+hz/3},{2,71,100,base+hz/2,base+hz*8/10}},
        std::string("\xe3\x81\x8b\xe3\x81\x86")}; // かう
    FormantEnsemble group;
    assert(!group.stems() && !group.seek(0));
    assert(group.prepare(hz,{harmony,melody}).ok());
    assert(group.stems()==2 && group.stemId(0)=="chorus" && group.stemId(1)=="lead");
    assert(group.bank(0)->singer=="low" && group.bank(1)->singer=="example");
    assert(!group.bank(2) && group.stemId(2).empty());
    const auto first=group.startFrame();
    assert(first==group.frame() && first>base && first<base+hz/10);
    const unsigned stride=hz+11;
    std::vector<float> full(stride+hz,2),split(full),solo(hz);
    assert(group.render(full.data(),full.size(),stride,hz));
    assert(std::all_of(full.begin()+hz,full.begin()+stride,[](float x){return x==2;}));
    assert(std::all_of(full.begin(),full.begin()+(base+hz/4-first),[](float x){return x==0;}));
    for (unsigned i=0;i<2;++i) {
        FormantPhrase lane;
        if (!i) {
            assert(lane.prepare(low,hz,1,harmony.notes,
                    std::get<std::vector<FormantUnit>>(harmony.lyrics),harmony.bends).ok());
        } else {
            assert(lane.prepareKana(lead,hz,1,melody.notes,std::get<std::string>(melody.lyrics)).ok());
            assert(lane.frame()==first);
        }
        assert(lane.seek(first) && lane.render(solo.data(),hz));
        assert(std::any_of(solo.begin(),solo.end(),[](float x){return std::abs(x)>.01f;}));
        assert(std::equal(solo.begin(),solo.end(),full.begin()+i*stride));
    }
    for (unsigned block:{1,257,512}) {
        assert(group.seek(first));
        for (unsigned pos=0;pos<hz;pos+=block)
            assert(group.render(split.data()+pos,split.size()-pos,stride,std::min(block,hz-pos)));
        assert(split==full);
    }
    const auto position=base+hz*43/100;
    assert(group.seek(position));
    std::fill(split.begin(),split.end(),2);
    assert(!group.render(split.data(),stride+511,stride,512));
    assert(!group.renderRange(UINT64_MAX,split.data(),split.size(),stride,512));
    assert(!group.seek(first+61ULL*hz));
    assert(group.frame()==position && std::all_of(split.begin(),split.end(),[](float x){return x==2;}));
    const auto range=base+hz*45/100;
    const unsigned length=hz/8;
    assert(group.renderRange(range,split.data(),split.size(),stride,length));
    for (unsigned i=0;i<2;++i)
        assert(std::equal(split.begin()+i*stride,split.begin()+i*stride+length,
                          full.begin()+i*stride+(range-first)));
    assert(group.frame()==position && group.startFrame()==first);
    assert(group.prepare(hz,{melody,melody}).issue==E::duplicateId);
    auto late=melody;
    for (auto& note:late.notes) {note.target+=61ULL*hz; note.off+=61ULL*hz;}
    assert(group.prepare(hz,{harmony,late}).issue==E::span);
    auto missing=melody;
    missing.bank=low;
    auto changed=harmony;
    changed.bank=lead;
    const auto error=group.prepare(hz,{changed,missing});
    assert(error.issue==E::phrase && error.stemId=="lead" && error.detail.noteId==2 &&
           error.detail.lyricIssue==LyricIssue::missingBankPhone && error.detail.phone=="\xc9\xaf");
    assert(group.frame()==position && group.bank(0)->singer=="low");
    assert(group.render(split.data(),split.size(),stride,512));
    for (unsigned i=0;i<2;++i)
        assert(std::equal(split.begin()+i*stride,split.begin()+i*stride+512,
                          full.begin()+i*stride+(position-first)));
    assert(group.prepare(hz,{changed,melody}).ok());
    assert(group.render(split.data(),split.size(),stride,hz));
    assert(!std::equal(split.begin(),split.begin()+hz,full.begin()));
    assert(std::equal(split.begin()+stride,split.end(),full.begin()+stride));
    // Host has already converted quarters to absolute frames. The second
    // quarter doubles in length at 120 -> 60 BPM. Both singers hit beat 3.
    const auto beat2=base+hz/2,beat3=beat2+hz;
    melody.notes={{1,69,100,beat2,beat3},{2,72,100,beat3,beat3+hz/4}};
    melody.lyrics=std::string("\xe3\x81\x8b\xe3\x81\x82"); // かあ
    harmony.notes={{1,57,90,beat2,beat3,"N"},{2,60,90,beat3,beat3+hz/4,"K",2400,5}};
    harmony.bends.clear();
    assert(group.prepare(hz,{melody,harmony}).ok());
    const auto from=beat3-hz/10;
    assert(group.renderRange(from,split.data(),split.size(),stride,hz/4));
    for (unsigned i=0;i<2;++i) {
        FormantPhrase one;
        if (i) assert(one.prepare(low,hz,1,harmony.notes,
                      std::get<std::vector<FormantUnit>>(harmony.lyrics)).ok());
        else assert(one.prepareKana(lead,hz,1,melody.notes,std::get<std::string>(melody.lyrics)).ok());
        assert(one.seek(from) && one.render(solo.data(),hz/4));
        assert(std::equal(solo.begin(),solo.begin()+hz/4,split.begin()+i*stride));
    }
    assert(group.frame()==group.startFrame());
    std::vector<FormantStem> many(16,melody);
    for (unsigned i=0;i<many.size();++i) many[i].id=std::to_string(i);
    assert(group.prepare(hz,many).ok() && group.stems()==16);
    many.push_back(harmony);
    assert(group.prepare(hz,many).issue==E::invalidCount && group.stems()==16);
    assert(group.render(split.data(),16*257,257,257));
    for (unsigned i=1;i<16;++i)
        assert(std::equal(split.begin(),split.begin()+257,split.begin()+257*i));
    std::cout<<"PASS ensemble "<<hz<<" Hz, 2 stems, range, switch and rollback\n";
}

static void checkSwitch(unsigned hz) {
    using Phase=FormantHandoff::Phase;
    using Queue=FormantHandoff::Queue;
    using Bank=std::shared_ptr<const Instrument>;
    auto spec=exampleBank();
    Bank a=Instrument::prepare(spec);
    spec.scale=1.09;
    spec.slope=1.02;
    spec.singer="second";
    Bank b=Instrument::prepare(spec);
    const std::uint64_t base=1ULL<<36;
    const unsigned n=hz/2,change=hz/5+37,fade=(hz*5+500)/1000,stride=n+13;
    const auto make=[&](Bank singer,bool edit=false,bool reverse=false,unsigned rate=0) {
        FormantStem lead{"lead",a,1,{{1,69,100,base,base+hz}},std::string("\xe3\x81\x82")};
        FormantStem low{"low",singer,1,{{1,57,90,base,base+hz}},
                         std::string(edit?"\xe3\x81\x84":"\xe3\x81\x82")};
        if (reverse) std::swap(low,lead);
        FormantEnsemble result;
        assert(result.prepare(rate?rate:hz,{lead,low}).ok());
        return result;
    };
    std::vector<float> before(stride+n,2),after(before),expected(before),out(before);
    assert(make(a).render(before.data(),before.size(),stride,n));
    assert(make(b,true).render(after.data(),after.size(),stride,n));
    assert(std::equal(before.begin(),before.begin()+n,after.begin()));
    assert(!std::equal(before.begin()+stride,before.end(),after.begin()+stride));
    for (unsigned i=0;i<n;++i) {
        const double t=std::clamp((double(i)-change)/(fade-1),0.,1.);
        const double weight=t*t*(3-2*t);
        expected[i]=before[i];
        expected[stride+i]=float((1-weight)*before[stride+i]+weight*after[stride+i]);
    }
    for (unsigned block:{1u,257u,512u,n}) {
        FormantHandoff play(make(a));
        auto next=make(b,true);
        assert(play.publish(std::move(next),1,base+change)==Queue::accepted && next.stems()==0);
        assert(!play.render(out.data(),stride+block-1,stride,block));
        assert(play.frame()==base && play.status()==Phase::queued);
        for (unsigned i=0;i<n;i+=block)
            assert(play.render(out.data()+i,out.size()-i,stride,std::min(block,n-i)));
        assert(expected==out && play.frame()==base+n);
        assert(play.collect()==Phase::applied && play.status()==Phase::idle);
    }
    // Change the pickup of the very first syllable. The new bank starts
    // earlier, so replay it to the common absolute switch, not its own zero.
    const auto pickup=[&](unsigned length) {
        FormantEnsemble e;
        FormantStem stem{"line",a,1,{{1,69,100,base+hz/4,base+hz,"",length,23}},
                         std::string("\xe3\x81\x8b")};
        assert(e.prepare(hz,{stem}).ok());
        return e;
    };
    auto shortCV=pickup(1920),longCV=pickup(4800);
    const auto origin=shortCV.frame();
    assert(longCV.frame()<origin);
    const auto target=origin+hz/100;
    std::vector<float> early(n),late(n),joined(n);
    assert(shortCV.renderRange(origin,early.data(),n,n,n));
    assert(longCV.renderRange(origin,late.data(),n,n,n));
    FormantHandoff clock(std::move(shortCV));
    assert(clock.publish(std::move(longCV),1,target)==Queue::accepted);
    for (unsigned pos=0;pos<n;pos+=257)
        assert(clock.render(joined.data()+pos,n-pos,n,std::min(257u,n-pos)));
    assert(std::equal(joined.begin(),joined.begin()+hz/100,early.begin()));
    assert(std::equal(joined.begin()+hz/100+fade,joined.end(),late.begin()+hz/100+fade));
    assert(clock.frame()==origin+n && clock.collect()==Phase::applied);
    FormantHandoff live(make(a));
    auto pending=make(b,true);
    assert(live.publish(make(b,true,true),1,base)==Queue::layout);
    assert(live.publish(make(b,true,false,hz==48000?44100:48000),1,base)==Queue::layout);
    assert(live.publish(std::move(pending),1,base+61ULL*hz)==Queue::unreachable && pending.stems()==2);
    assert(live.publish(std::move(pending),2,base+change)==Queue::accepted);
    assert(live.publish(make(a),3,base)==Queue::busy && live.cancel());
    assert(live.render(out.data(),out.size(),stride,change) && live.collect()==Phase::cancelled);
    assert(live.publish(make(b),2,base+change)==Queue::stale);
    assert(live.publish(make(b),3,base+change-1)==Queue::accepted);
    assert(live.render(out.data()+change,out.size()-change,stride,n-change));
    assert(out==before && live.collect()==Phase::late);
    std::weak_ptr<const Instrument> retired=b;
    assert(live.publish(make(b),4,base+n)==Queue::accepted);
    b.reset();
    assert(live.render(out.data(),out.size(),stride,1) && live.status()==Phase::fading);
    assert(!live.cancel());
    assert(live.render(out.data(),out.size(),stride,fade-1) && live.collect()==Phase::applied);
    assert(live.publish(make(a),5,live.frame())==Queue::accepted);
    assert(live.render(out.data(),out.size(),stride,fade));
    assert(!retired.expired() && live.collect()==Phase::applied && retired.expired());

    // Two actual threads race cancellation against the first mixed frame.
    // Either winner must give an entire valid block, never a partial update.
    Bank second=Instrument::prepare(spec);
    for (unsigned trial=0;trial<12;++trial) {
        FormantHandoff race(make(a));
        auto candidate=make(second,true);
        std::atomic<bool> ready{false};
        bool cancelled=false;
        std::thread worker([&]{
            assert(race.publish(std::move(candidate),1,base+change)==Queue::accepted);
            ready.store(true,std::memory_order_release);
            if (trial%2) std::this_thread::yield();
            cancelled=race.cancel();
        });
        while (!ready.load(std::memory_order_acquire)) std::this_thread::yield();
        assert(race.render(out.data(),out.size(),stride,n));
        worker.join();
        assert(race.collect()==(cancelled?Phase::cancelled:Phase::applied));
        assert(out==(cancelled?before:expected));
    }
    std::cout<<"PASS handoff "<<hz<<" Hz, "<<fade<<" frames, cancel/late/reclaim, 12 races\n";
}

static void checkTransport(unsigned hz) {
    using Queue=FormantTransport::Queue;
    using Result=FormantTransport::Result;
    using Loop=FormantTransport::Loop;
    auto spec=exampleBank();
    std::shared_ptr<const Instrument> high=Instrument::prepare(spec);
    spec.singer="low";
    spec.scale=1.09;
    std::shared_ptr<const Instrument> low=Instrument::prepare(spec);
    const std::uint64_t base=1ULL<<36;
    const auto make=[&](bool edited=false,bool reverse=false) {
        FormantStem melody{"lead",high,1,{{1,69,100,base,base+hz}},
                            std::string("\xe3\x81\x82"),{{base+hz/3,1},{base+hz/2,0}}};
        FormantStem harmony{"low",edited?high:low,1,
            {{1,57,90,base+hz/4,base+hz*4/10,"N"},
             {2,60,90,base+hz*4/10,base+hz/2,"N"},
             {3,60,90,base+hz/2,base+hz*7/10,"K",2400,5}},
            std::vector<FormantUnit>{{"N",{"\xe3\x82\x93"}},{"K",{"x",{},"ja","ipa",{"k","a"}}}},
            {{base+hz*3/10,1},{base+hz*45/100,0}}};
        if (reverse) std::swap(melody,harmony);
        FormantEnsemble e;
        assert(e.prepare(hz,{melody,harmony}).ok());
        return e;
    };
    std::vector<float> direct(2*hz),changed(2*hz);
    assert(make().render(direct.data(),direct.size(),hz,hz));
    assert(make(true).render(changed.data(),changed.size(),hz,hz));
    assert(std::equal(direct.begin(),direct.begin()+hz,changed.begin()));
    assert(!std::equal(direct.begin()+hz,direct.end(),changed.begin()+hz));
    const Loop loop{base+hz*39/100+17,base+hz*55/100+31};
    const auto enter=loop.end-103;
    const unsigned stride=hz+13;
    std::vector<float> out(stride+hz,2);
    for (unsigned block:{1u,257u,512u,hz}) {
        FormantTransport live(make());
        assert(live.renderAt(1,base,out.data(),out.size(),stride,257));
        assert(live.publish(make(true),2,enter,loop)==Queue::accepted);
        auto pos=enter;
        for (unsigned i=0;i<hz;i+=block) {
            const unsigned n=std::min(block,hz-i);
            assert(live.renderAt(2,pos,out.data()+i,out.size()-i,stride,n));
            pos=loop.begin+(pos-loop.begin+n)%(loop.end-loop.begin);
            assert(live.frame()==pos);
        }
        assert(live.collect()==Result::applied);
        for (unsigned i=0;i<hz;++i) {
            const auto index=loop.begin-base+(enter-loop.begin+i)%(loop.end-loop.begin);
            for (unsigned j=0;j<2;++j) assert(out[j*stride+i]==changed[j*hz+index]);
        }
        // Disarm the loop and seek backwards to the old singer.
        auto back=base+hz/8;
        assert(live.publish(make(),3,back)==Queue::accepted);
        assert(live.renderAt(3,back,out.data(),out.size(),stride,hz/2));
        for (unsigned j=0;j<2;++j)
            assert(std::equal(out.begin()+j*stride,out.begin()+j*stride+hz/2,
                              direct.begin()+j*hz+hz/8));
        assert(live.collect()==Result::applied);
    }
    FormantTransport live(make());
    assert(live.publish(make(false,true),2,enter)==Queue::layout);
    assert(live.publish(make(),2,enter,Loop{enter,enter})==Queue::invalidLoop);
    assert(live.publish(make(),2,loop.end,loop)==Queue::invalidLoop);
    assert(live.publish(make(),2,base+61ULL*hz)==Queue::unreachable);
    assert(live.publish(make(),2,enter)==Queue::accepted);
    assert(live.collect()==Result::pending && !live.cancel(3));
    std::fill(out.begin(),out.end(),2);
    assert(!live.renderAt(3,enter,out.data(),out.size(),stride,512));
    assert(!live.renderAt(2,enter,out.data(),out.size(),stride,512));
    assert(!live.renderAt(1,base,out.data(),out.size(),stride,512));
    assert(live.frame()==base && live.cancel(2));
    assert(live.publish(make(),2,enter)==Queue::stale);
    assert(live.publish(make(),3,enter)==Queue::accepted);
    assert(!live.renderAt(3,enter+1,out.data(),out.size(),stride,512));
    assert(live.collect()==Result::missed && live.frame()==base);
    assert(std::all_of(out.begin(),out.end(),[](float v){return v==2;}));
    // A wrap exactly on a block boundary includes the first event once.
    const Loop shortLoop{base+hz/2,base+hz/2+257};
    assert(live.publish(make(),4,shortLoop.begin,shortLoop)==Queue::accepted);
    assert(!live.renderAt(4,shortLoop.begin,out.data(),stride+256,stride,257));
    assert(live.renderAt(4,shortLoop.begin,out.data(),out.size(),stride,257));
    assert(live.frame()==shortLoop.begin);
    assert(live.renderAt(4,shortLoop.begin,out.data()+257,out.size()-257,stride,514));
    for (unsigned i=0;i<771;++i) for (unsigned j=0;j<2;++j)
        assert(out[j*stride+i]==direct[j*hz+hz/2+i%257]);
    assert(live.collect()==Result::applied);
    for (unsigned period:{1u,7u,113u}) {
        const Loop tiny{base+hz/3+17,base+hz/3+17+period};
        const auto id=4+period;
        const auto from=tiny.begin+period/2;
        assert(live.publish(make(),id,from,tiny)==Queue::accepted);
        for (unsigned pass=0;pass<2;++pass) {
            const auto offset=(period/2+pass*512)%period;
            assert(live.renderAt(id,tiny.begin+offset,out.data(),out.size(),stride,512));
            for (unsigned j=0;j<2;++j) for (unsigned k=0;k<512;++k)
                assert(out[j*stride+k]==direct[j*hz+hz/3+17+(offset+k)%period]);
            assert(live.frame()==tiny.begin+(offset+512)%period);
        }
        assert(live.collect()==Result::applied);
    }
    // Only the thread that wins the ticket can access the prepared packet.
    for (unsigned trial=0;trial<12;++trial) {
        FormantTransport raced(make());
        assert(raced.publish(make(true),2,enter)==Queue::accepted);
        std::atomic<bool> go{false};
        bool cancelled=false;
        std::thread worker([&]{
            while (!go.load(std::memory_order_acquire)) std::this_thread::yield();
            cancelled=raced.cancel(2);
        });
        go.store(true,std::memory_order_release);
        if (trial%2) std::this_thread::yield();
        const bool played=raced.renderAt(2,enter,out.data(),out.size(),stride,512);
        worker.join();
        assert(played!=cancelled);
        assert(raced.collect()==(played?Result::applied:Result::idle));
    }
    std::cout<<"PASS transport "<<hz<<" Hz, loop, seek, missed ID, stale, 12 races\n";
}

int main(int argc,char** argv) {
    auto bank=exampleBank();
    auto voice=Instrument::prepare(bank);
    bank.singer="second";
    bank.scale=1.09;
    bank.slope=1.02;
    bank.vowels.resize(5);
    auto other=Instrument::prepare(bank);
    if (argc==2 && std::string_view(argv[1])=="--lyrics") {
        checkLyrics(*voice,*other,true);
        return 0;
    }
    if (argc==2 && std::string_view(argv[1])=="--closures") {
        for (const auto* instrument:{voice.get(),other.get()}) {
            for (const auto* phone:{"m","n","l","\xc9\xbe","b","d","\xc9\xa1"}) {
                auto cv=FormantSyllable::prepare(*instrument,69,phone,"a",12000,7);
                const auto sample=cv->sample();
                std::cout<<instrument->bank().singer<<" "<<phone<<" "<<sample.loopEnd-sample.loopStart-sample.blend;
                for (unsigned i=0;i<12000;i+=23)
                    std::cout<<" "<<int(sample.at(i)*32768);
                std::cout<<"\n";
            }
        }
        return 0;
    }
    if (argc==2 && std::string_view(argv[1])=="--spectrum") {
        spectrum(*voice);
        spectrum(*other);
        return 0;
    }
    VocalEvent event{99,1,VocalAction::off};
    assert(other->midi(event,0,0x90,69,120,"\xc9\xaf")==Result::unsupportedPhone);
    assert(voice->midi(event,0,0x90,69,120,"sa")==Result::unsupportedPhone);
    assert(voice->midi(event,0,0x90,35,120,"a")==Result::keyOutsideBank);
    assert(voice->midi(event,0,0x90,97,120,"a")==Result::keyOutsideBank);
    assert(voice->midi(event,0,0x90,69,128,"a")==Result::invalidMidi);
    assert(event.offset==99);
    for (int i=0;i<4;++i) {
        auto bad=bank;
        if (i==0) bad.vowels[1].ipa="a";
        if (i==1) bad.vowels[0].hz[1]=790;
        if (i==2) bad.bankVersion="";
        if (i==3) bad.vowels.pop_back();
        try { (void)Instrument::prepare(bad); assert(false); }
        catch (const std::invalid_argument&) {}
    }
    for (unsigned i=0;i<5;++i) {
        try {
            (void)FormantSyllable::prepare(*voice,i==0 ? 32 : 69,i==1 ? "z":"s",
                 i==2 ? "zz":"a",i==3 ? 479 : (i==4 ? 14401 : 2400),17);
            assert(false);
        } catch (const std::invalid_argument&) {}
    }
    try {
        (void)FormantSyllable::prepare(*voice,69,"m","\xc9\xb4",2400,17);
        assert(false);
    } catch (const std::invalid_argument&) {}
    checkLyrics(*voice,*other,false);
    for (unsigned hz:{44100,48000,96000}) {
        check(*voice,*other,hz);
        checkSyllables(*voice,hz);
        checkNasal(*voice,hz);
        checkContext(*voice,hz);
        checkTies(*voice,*other,hz);
        checkKeyTables(*voice,hz);
        checkKeyTables(*other,hz);
        checkHostPhrase(hz);
        checkHostEnsemble(hz);
        checkSwitch(hz);
        checkTransport(hz);
    }
}
