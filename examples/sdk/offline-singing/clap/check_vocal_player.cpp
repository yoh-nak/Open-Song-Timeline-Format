// SPDX-License-Identifier: MIT
#include "vocal_phrase.hpp"
#include "vocal_schedule.hpp"
#include <thread>
#include <cassert>
#include <fstream>
#include <iostream>
#include <vector>
#include <iterator>
using namespace ostf_example;
using A=VocalAction;

static void checkNoteIds(VocalSample held,unsigned hz) {
    // The second attack owns the channel. A delayed off for the first one
    // must neither stop it now nor leave a deferred release on pedal up.
    VocalEvent first{0,1,A::on,69,.5f,held};
    first.noteId=0;
    auto second=first;
    second.offset=257;
    second.value=1;
    second.noteId=2147483647;
    const unsigned end=hz*2;
    VocalEvent last{end,1,A::off,69};
    last.noteId=second.noteId;
    std::vector<float> ref(end+hz), got(ref.size());
    VocalPlayer p;
    const VocalEvent base[]={first,second,last};
    assert(p.reset(hz) && p.process(ref.data(),ref.size(),base,3));
    assert(std::any_of(ref.begin()+hz,ref.begin()+end,[](float x){return x!=0;}));
    assert(std::all_of(ref.end()-hz/4,ref.end(),[](float x){return x==0;}));
    const VocalEvent events[]={first,second,{257,1,A::off,69,0,{},0,0},
        {258,1,A::off,69},{259,1,A::off,68,0,{},0,second.noteId},
        {260,2,A::off,69,0,{},0,second.noteId},{300,1,A::pedal,0,1},
        {512,1,A::on,69,0,{},0,0},{hz,1,A::pedal,0,0},last};
    for (unsigned size:{1,257,512}) {
        assert(p.reset(hz));
        for (unsigned i=0;i<got.size();i+=size) {
            const unsigned n=std::min<unsigned>(size,got.size()-i);
            VocalEvent batch[std::size(events)];
            unsigned count=0;
            for (auto e:events) if (e.offset>=i && e.offset<i+n) {
                e.offset-=i;
                batch[count++]=e;
            }
            assert(p.process(got.data()+i,n,batch,count));
        }
        assert(got==ref);
    }
    // Without IDs the first matching key-off still releases the active key.
    first.noteId=second.noteId=-1;
    const VocalEvent midi[]={first,second,{512,1,A::off,69}};
    assert(p.reset(hz) && p.process(got.data(),got.size(),midi,3));
    assert(std::all_of(got.begin()+512+(3*hz+500)/1000,got.end(),[](float x){return x==0;}));
    for (auto bad:{VocalEvent{1,1,A::off,69,0,{},0,-2},VocalEvent{1,1,A::stop,0,0,{},0,1}}) {
        const VocalEvent invalid[]={first,bad};
        float out[]={1,1};
        assert(p.reset(hz) && !p.process(out,2,invalid,2) && out[0]==1 && out[1]==1);
        assert(p.process(out,2,nullptr,0) && out[0]==0 && out[1]==0);
    }
    first.noteId=17;
    first.offset=0;
    assert(p.reset(hz) && p.dispatch(first));
    const auto owner=p.attackGeneration(1,17);
    assert(owner && p.process(got.data(),128,nullptr,0));
    auto phone=first;
    phone.noteId=18;
    assert(!p.articulate(phone));
    phone.noteId=17;
    assert(p.articulate(phone) && p.attackGeneration(1,17)==owner);
    assert(p.dispatch({0,1,A::off,69,0,{},0,17}) && !p.articulate(phone));
    // Linear PCM encodes the source position. Check actual resampling after
    // the crossfade independently of the pitch control readback.
    std::array<unsigned char,8192> rampPcm{};
    for (unsigned i=0;i<4096;++i) {
        rampPcm[2*i]=i&255;
        rampPcm[2*i+1]=i>>8;
    }
    VocalEvent low{0,1,A::on,60,1,{rampPcm.data(),4096,0,60,false,0,4000,100}};
    {
        std::vector<float> live(hz/4), ref(live.size());
        assert(p.reset(hz) && p.process(ref.data(),ref.size(),&low,1));
        auto accented=low;
        VocalSample wet{rampPcm.data(),4096,0,60,true};
        accented.value=.25f;
        accented.accent={hz,hz/100,hz/5,.75};
        const VocalEvent air{0,1,A::air,0,.25f,wet};
        const VocalEvent both[]={accented,air};
        std::vector<float> breath(live.size());
        assert(p.reset(hz) && p.process(breath.data(),breath.size(),&air,1));
        assert(p.reset(hz) && p.process(live.data(),live.size(),both,2));
        bool boosted=false;
        for (unsigned i=0;i<live.size();++i) {
            const double gain=accented.accent.gain(i);
            assert(std::abs(live[i]-(ref[i]*.25*gain+breath[i]))<1.e-6);
            boosted|=gain>1.2 && std::abs(ref[i])>.001;
        }
        assert(boosted && accented.accent.gain(hz/100)==1 && accented.accent.gain(hz/5-1)==1);
        accented.accent.intensity=1.1;
        assert(!p.dispatch(accented));
        std::cout<<"PASS accent and separate air "<<hz<<" Hz\n";
    }
    auto high=low;
    high.key=72;
    high.glideFrames=960;
    std::array<float,1100> trace{};
    assert(p.reset(hz) && p.dispatch(low) && p.process(trace.data(),400,nullptr,0));
    assert(p.dispatch(high) && p.process(trace.data(),trace.size(),nullptr,0));
    double pos=0;
    for (unsigned i=0;i<trace.size();++i) {
        if (i>=300) assert(std::abs(trace[i]*32768.-pos)<.001);
        const double t=std::min(i/960.,1.);
        pos+=48000./hz*std::pow(2.,3*t*t-2*t*t*t);
    }
    std::uint64_t attackFrame=12;
    assert(!p.planAttack(attackFrame,high,0,100) && attackFrame==12);
    // A first note with explicit entry has no previous pitch to glide from.
    // The linear ramp encodes source position. Compare the actual playback
    // speed with an independent cents integral, including MIDI bend and reset.
    for (bool linear:{false,true}) {
        VocalPitchCurve curve{{{320,0},{640,1200}},hz,320,800,linear};
        auto curved=low;
        curved.curve=&curve;
        assert(p.reset(hz) && p.dispatch({0,1,A::bend,0,-3}) && p.dispatch(curved));
        assert(p.process(trace.data(),trace.size(),nullptr,0));
        double position=0;
        for (unsigned i=0;i<trace.size();++i) {
            if (i>=300) assert(std::abs(trace[i]*32768.-position)<.001);
            double semis=0;
            if (i>=640 && i<800) semis=12;
            else if (i>=320 && i<640 && linear) semis=12.*(i-320)/320;
            position+=48000./hz*std::pow(2.,(semis-3)/12);
        }
        assert(p.reset(hz==44100?48000:44100) && !p.dispatch(curved));
    }
    std::cout<<"PASS pitch PCM "<<hz<<" Hz\n";
    // A held key crosses a second consonant while the note curve advances.
    // The 20 ms pickup must use its original source rate, even at +1200 cents.
    {
        VocalPitchCurve curve{{{0,1200},{500,1200},{501,600}},hz,0,4000,false};
        auto held=low;
        held.curve=&curve;
        auto phone=low;
        phone.sample.loopStart=1800;
        phone.curveSource=960;
        assert(p.reset(hz) && p.dispatch(held) && p.process(trace.data(),400,nullptr,0));
        assert(p.articulate(phone));
        const unsigned prefix=hz/50;
        std::vector<float> pcm(prefix+2);
        assert(p.process(pcm.data(),prefix-1,nullptr,0));
        double midi=0;
        uint32_t left=0;
        assert(p.pitch(1,midi,left) && midi==60);
        assert(p.process(pcm.data()+prefix-1,1,nullptr,0));
        assert(p.pitch(1,midi,left) && midi==66);
        assert(p.process(pcm.data()+prefix,2,nullptr,0));
        assert(std::abs(pcm[prefix]*32768.-960)<.001);
        assert(std::abs(pcm[prefix+1]*32768.-960-std::sqrt(2.)*48000/hz)<.001);
        phone.curveSource=1800;
        assert(!p.articulate(phone));
        std::cout<<"PASS curve pickup "<<hz<<" Hz\n";
    }
    auto initial=low;
    initial.entryCents=-1200;
    initial.glideFrames=960;
    assert(p.reset(hz) && p.dispatch(initial) && p.process(trace.data(),trace.size(),nullptr,0));
    pos=0;
    for (unsigned i=0;i<trace.size();++i) {
        if (i>=300) assert(std::abs(trace[i]*32768.-pos)<.001);
        const double t=std::min(i/960.,1.);
        pos+=48000./hz*std::pow(2.,3*t*t-2*t*t*t-1);
    }
    // A pitch bend in the pickup changes source traversal. The entry curve
    // must wait for the actual marker, including with an explicit overlap.
    auto delayed=initial;
    delayed.sample.loopStart=1800;
    delayed.entrySource=960;
    delayed.overlap=144;
    assert(p.reset(hz));
    std::uint64_t planned=0;
    assert(p.planAttack(planned,delayed,960,4096,12));
    assert(planned==4096-hz/100);
    assert(!p.planAttack(planned,delayed,961,4096,12));
    assert(p.dispatch(low) && p.process(trace.data(),400,nullptr,0));
    assert(p.dispatch({0,1,A::bend,0,12}) && p.dispatch(delayed));
    double nominal=0;
    uint32_t remaining=0;
    assert(p.process(trace.data(),hz/100-1,nullptr,0));
    assert(p.pitch(1,nominal,remaining) && nominal==72 && remaining==960);
    assert(p.process(trace.data(),1,nullptr,0));
    assert(p.pitch(1,nominal,remaining) && nominal==60 && remaining==960);
    assert(p.process(trace.data(),480,nullptr,0));
    assert(p.pitch(1,nominal,remaining) && nominal==66 && remaining==480);
    delayed.entrySource=143;
    assert(!p.dispatch(delayed));
    delayed.entrySource=1800;
    assert(!p.dispatch(delayed));
    std::cout<<"PASS delayed entry "<<hz<<" Hz\n";
    initial.releaseGap=1;
    assert(!p.dispatch(initial));
    initial.releaseGap=0;
    initial.entryCents=-1201;
    assert(!p.dispatch(initial));
    initial.entryCents=1200;
    initial.glideFrames=0;
    assert(!p.dispatch(initial));
    std::cout<<"PASS entry PCM "<<hz<<" Hz\n";
    high.releaseGap=9601;
    assert(!p.dispatch(high));
    high.releaseGap=hz/100;
    assert(p.reset(hz) && p.dispatch(low) && p.process(trace.data(),400,nullptr,0));
    assert(p.dispatch({0,1,A::off,60}));
    assert(p.process(trace.data(),high.releaseGap,nullptr,0));
    assert(trace[high.releaseGap-1]==0); // no inserted audio in the gap
    assert(p.dispatch(high));
    double pitch=0;
    uint32_t left=0;
    assert(p.pitch(1,pitch,left) && pitch==60 && left==960);
    assert(p.process(trace.data(),480,nullptr,0) && p.dispatch({0,1,A::off,72}));
    low.glideFrames=960;
    low.releaseGap=high.releaseGap;
    assert(p.process(trace.data(),17,nullptr,0) && p.dispatch(low));
    assert(p.pitch(1,pitch,left) && pitch==66 && left==960);
    assert(p.dispatch({0,1,A::pedal,0,1}) && p.dispatch({0,1,A::off,60}));
    assert(p.dispatch({0,1,A::pedal,0,0}) && p.dispatch(high));
    assert(p.pitch(1,pitch,left) && pitch==72 && !left);
    assert(p.dispatch({0,1,A::off,72}) && p.reset(hz) && p.dispatch(low));
    assert(p.pitch(1,pitch,left) && pitch==60 && !left);
    high.glideFrames=9601;
    assert(!p.dispatch(high));
    std::cout<<"PASS glide PCM "<<hz<<" Hz\n";
    std::cout<<"PASS same-key ownership "<<hz<<" Hz\n";
}

static void checkSustain(VocalSample sample,unsigned hz,const char* exportPath,
                         std::uint64_t a,std::uint64_t b) {
    const auto held=b ? sample.sustainVowel(a,b) : sample.sustain(16000,34000,480,240);
    const unsigned left=b ? unsigned(a-sample.origin+(b-a)/3) : 16000;
    const unsigned right=held.loopEnd,blend=held.blend;
    assert(held.pcm && held.loopStart>=left && held.loopStart<=left+480);
    assert(!sample.sustainVowel(sample.origin,sample.origin+4799).pcm);
    assert(!sample.sustainVowel(sample.origin,sample.origin+sample.frames+1).pcm);
    const std::array<unsigned char,9600> silent{};
    const VocalSample empty{silent.data(),4800,0,69,false};
    assert(!empty.sustainVowel(0,4800).pcm);
    if (b) assert(sample.origin+right<b && sample.origin+held.loopStart>a);
    assert(!sample.sustain(left,left+1,blend).pcm);
    assert(!sample.sustain(left,sample.frames,blend).pcm);
    assert(!sample.sustain(left,right,0).pcm);
    auto cost=[&](unsigned start) {
        double sum=0;
        for (unsigned i=0;i<blend;i++) {
            const double delta=sample.at(start+i)-sample.at(right-blend+i);
            sum+=delta*delta;
        }
        return std::sqrt(sum/blend);
    };
    assert(cost(held.loopStart)<=cost(left));
    checkNoteIds(held,hz);
    const unsigned off=hz*2+113;
    std::vector<float> whole(off+hz), split(whole.size());
    VocalEvent events[]={{0,1,A::on,69,1,held},{off,1,A::off,69},{off+hz/40,1,A::off,69}};
    VocalPlayer p;
    assert(p.reset(hz) && p.process(whole.data(),whole.size(),events,3));
    double energy=0;
    for (unsigned i=hz;i<off;i++) energy+=whole[i]*whole[i];
    assert(energy>.01);
    VocalEvent pedal[5]{};
    assert(vocalMidi(pedal[0],0,0x90,69,127,held));
    assert(vocalMidi(pedal[1],hz/2,0xb0,64,64));
    assert(vocalMidi(pedal[2],hz,0x80,69,0));
    assert(vocalMidi(pedal[3],hz+4,0xb1,64,0));
    assert(vocalMidi(pedal[4],off,0xb0,64,63));
    assert(p.reset(hz) && p.process(split.data(),split.size(),pedal,5));
    assert(split==whole);
    assert(std::all_of(whole.end()-hz/4,whole.end(),[](float x){return x==0;}));
    for (unsigned size:{1,257,512}) {
        assert(p.reset(hz));
        for (unsigned i=0;i<whole.size();i+=size) {
            const unsigned n=std::min<unsigned>(size,whole.size()-i);
            VocalEvent batch[3]; unsigned count=0;
            for (auto e:events) if (e.offset>=i && e.offset<i+n) {
                e.offset-=i; batch[count++]=e;
            }
            assert(p.process(split.data()+i,n,batch,count));
        }
        assert(split==whole);
    }
    if (hz==48000) {
        assert(p.reset(hz));
        const VocalEvent original{0,1,A::on,69,1,sample};
        assert(p.process(split.data(),right,&original,1));
        assert(std::equal(whole.begin(),whole.begin()+right-blend,split.begin()));
        for (unsigned i=right;i<sample.frames;i++)
            assert(whole[off+blend+i-right]==sample.at(i));
        const VocalEvent seek{0,1,A::on,69,1,held,70000};
        assert(p.reset(hz) && p.process(split.data(),1024,&seek,1));
        assert(std::equal(split.begin()+144,split.begin()+1024,whole.begin()+70144));
        const VocalEvent early[]={{0,1,A::on,69,1,held},{1000,1,A::off,69}};
        assert(p.reset(hz) && p.process(split.data(),3000,early,2));
        assert(std::all_of(split.begin()+1144,split.begin()+3000,[](float x){return x==0;}));
        std::cout<<"overlap RMS "<<cost(left)<<" -> "<<cost(held.loopStart)
                 <<" at "<<held.loopStart<<"\n";
        if (exportPath) {
            std::ofstream out(exportPath,std::ios::binary);
            assert(out);
            auto put=[&](unsigned x,int bytes) {
                for (int i=0;i<bytes;i++) { out.put(char(x&255)); x>>=8; }
            };
            out<<"RIFF"; put(36+2*whole.size(),4); out<<"WAVEfmt ";
            put(16,4); put(1,2); put(1,2); put(hz,4); put(2*hz,4);
            put(2,2); put(16,2); out<<"data"; put(2*whole.size(),4);
            for (float x:whole) put(unsigned(std::clamp<long>(std::lround(32768*x),-32768,32767)),2);
            out.close();
            assert(out);
        }
    }
    std::cout<<"PASS hold "<<hz<<" Hz, release and block splits\n";
}

static void checkPickup(VocalSample wet,unsigned elapsed,const char* dryPath,unsigned hz) {
    std::ifstream file(dryPath,std::ios::binary);
    std::vector<unsigned char> bytes{std::istreambuf_iterator<char>(file),{}};
    const auto dry=VocalSample::prepare(bytes.data(),bytes.size(),69,false).sustainVowel(24000,60000);
    const auto held=wet.sustainVowel(24000,60000);
    assert(dry.pcm && held.pcm && wet.includesAir && wet.origin+elapsed==dry.origin);
    assert(held.loopStart==dry.loopStart+elapsed && held.loopEnd==dry.loopEnd+elapsed);
    VocalPlayer p;
    std::vector<float> live(2*hz), ref(live.size());
    VocalEvent on{};
    assert(vocalMidi(on,0,0x90,69,127,held));
    on.elapsed=elapsed;
    VocalEvent expected{0,1,A::on,69,1,dry};
    assert(p.reset(hz) && p.process(ref.data(),ref.size(),&expected,1));
    const VocalEvent pair[]={{0,1,A::air,0,1,wet},on,{20,1,A::air,0,1,wet}};
    assert(p.reset(hz) && p.process(live.data(),live.size(),pair,3));
    for (unsigned i=0;i<live.size();++i) assert(std::abs(live[i]-ref[i])<1.e-6f);
    const unsigned up=hz/8, ramp=(3*hz+500)/1000;
    const VocalEvent cancel[]={{0,1,A::on,69,1,held},{1,1,A::pedal,0,1},
                                {hz/16,1,A::off,69},{up,1,A::pedal,0,0}};
    assert(p.reset(hz) && p.process(live.data(),live.size(),cancel,4));
    assert(std::any_of(live.begin()+hz/16,live.begin()+up,[](float x){return x!=0;}));
    assert(std::all_of(live.begin()+up+ramp,live.end(),[](float x){return x==0;}));
    // A new key takes ownership before the deferred release. Releasing the
    // old key or its pedal must not silence the replacement consonant/vowel.
    std::uint64_t fromAir=0,fromDry=0;
    assert(p.planAttack(fromAir,on,24000,hz) && p.planAttack(fromDry,expected,24000,hz));
    assert(fromAir==fromDry);
    auto next=on;
    next.offset=up;
    next.key=71;
    const VocalEvent replace[]={cancel[0],cancel[1],cancel[2],next,
                                {up+1,1,A::off,69},{up+2,1,A::pedal,0,0}};
    assert(p.reset(hz) && p.process(live.data(),live.size(),replace,6));
    next.offset=0;
    assert(p.reset(hz) && p.process(ref.data(),ref.size(),&next,1));
    assert(std::equal(live.begin()+up+ramp,live.end(),ref.begin()+ramp));
    std::cout<<"PASS pickup, live attack and pedal cancel "<<hz<<" Hz\n";
}

static void checkBentPickup(VocalSample first,VocalSample second,unsigned hz) {
    VocalPlayer p;
    assert(p.reset(hz));
    const unsigned target=hz+37, n=target+256;
    const VocalBendPoint points[]={{target-1500,-2},{target-750,4},{target-750,1},
                                   {target,-1},{target+100,0}};
    VocalEvent on{0,1,A::on,72,1,second,0,11,true};
    std::uint64_t start=0;
    assert(p.planBentAttack(start,on,24000,target,.5f,points,5));
    assert(start<target-1500);
    // Independent forward source clock, including same-frame order.
    const auto step=[hz](double bend){ return 48000.*std::pow(2.,(3.+bend)/12.)/hz; };
    const double exact=(3000-750*(step(-2)+step(1)))/step(.5)+1500;
    const double error=std::abs(double(target-start)-exact);
    assert(error<=.5000001);
    const std::uint64_t base=1ULL<<40;
    auto shifted=std::array<VocalBendPoint,5>{};
    for (unsigned i=0;i<5;i++) shifted[i]={base+points[i].frame,points[i].semitones};
    std::uint64_t large=0;
    assert(p.planBentAttack(large,on,24000,base+target,.5f,shifted.data(),5) && large==base+start);
    on.offset=unsigned(start);
    std::vector<VocalEvent> events={{0,1,A::on,69,1,first,0,10},on,
                                    {on.offset,1,A::bend,0,.5f}};
    for (auto point:points)
        events.push_back({unsigned(point.frame),1,A::bend,0,point.semitones});
    std::vector<float> out(n),split(n);
    assert(p.process(out.data(),n,events.data(),events.size()));
    double pos=0;
    for (unsigned i=on.offset;i<n;i++) {
        if (i>=on.offset+288) assert(std::abs(out[i]-second.at(pos))<1.e-6f);
        pos+=step(i<target-1500 ? .5 : i<target-750 ? -2 : i<target ? 1 : i<target+100 ? -1 : 0);
    }
    for (unsigned size:{1,257,512}) {
        assert(p.reset(hz));
        for (unsigned i=0;i<n;i+=size) {
            const unsigned len=std::min(size,n-i);
            VocalEvent batch[8]; unsigned count=0;
            for (auto e:events) if (e.offset>=i && e.offset<i+len) {
                e.offset-=i; batch[count++]=e;
            }
            assert(p.process(split.data()+i,len,batch,count));
        }
        assert(out==split);
    }
    const VocalBendPoint invalid[]={{10,0},{9,1},{11,25}};
    assert(!p.planBentAttack(large,on,24000,target,0,invalid,2));
    assert(!p.planBentAttack(large,on,24000,target,0,invalid+2,1));
    assert(!p.planBentAttack(large,on,24000,target,0,nullptr,1));
    assert(!p.planBentAttack(large,on,24000,target,0,points,4097));
    assert(!p.planBentAttack(large,on,24000,10,0,points,5));
    assert(large==base+start);
    std::cout<<"PASS stepped bend "<<hz<<" Hz lead "<<target-start<<" error "<<error<<" frames\n";
}

static void checkPlacement(VocalSample first,VocalSample second,unsigned hz) {
    VocalPlayer p;
    assert(p.reset(hz));
    const unsigned target=hz+37, n=target+512;
    std::vector<float> whole(n),split(n);
    VocalEvent on{0,1,A::on,69,1,second,0,11,true};
    std::uint64_t start=123;
    assert(!p.planAttack(start,on,24000,0) && start==123);
    assert(!p.planAttack(start,on,20999,target) && start==123);
    assert(!p.planAttack(start,on,second.origin+second.loopStart,target) && start==123);
    assert(!p.planAttack(start,on,24000,target,25) && start==123);
    on.elapsed=3001;
    assert(!p.planAttack(start,on,24000,target) && start==123);
    on.elapsed=3000;
    assert(p.planAttack(start,on,24000,target) && start==target);
    on.elapsed=0;
    double worst=0;
    for (int key:{57,64,72,81}) for (float bend:{0.f,.5f}) {
        on.key=key;
        assert(p.planAttack(start,on,24000,target,bend));
        const auto lead=target-start;
        const double ratio=std::pow(2.,(key-69.+bend)/12.);
        const double exact=3000.*hz/(48000.*ratio);
        worst=std::max(worst,std::abs(double(lead)-exact));
        assert(worst<=.5000001);
        const std::uint64_t base=1ULL<<36;
        std::uint64_t large=0;
        assert(p.planAttack(large,on,24000,base+target,bend) && large==base+start);
        on.offset=unsigned(start);
        // Change bend after starting the incoming lane at the same offset.
        const VocalEvent events[]={{0,1,A::on,69,1,first,0,10},on,
            {on.offset,1,A::bend,0,bend},{target,1,A::off,69,0,{},0,10}};
        assert(p.reset(hz) && p.process(whole.data(),n,events,4));
        for (unsigned i=target-256;i<n;i++) {
            const double pos=(i-start)*48000.*ratio/hz;
            assert(std::abs(whole[i]-second.at(pos))<1.e-6f);
        }
        assert(p.reset(hz));
        for (unsigned i=0;i<n;i+=257) {
            const unsigned len=std::min(257u,n-i);
            VocalEvent batch[4]; unsigned count=0;
            for (auto e:events) if (e.offset>=i && e.offset<i+len) {
                e.offset-=i; batch[count++]=e;
            }
            assert(p.process(split.data()+i,len,batch,count));
        }
        assert(split==whole);
    }
    std::cout<<"PASS pickup timing "<<hz<<" Hz max error "<<worst<<" frames\n";
}

static void checkPhrase(VocalSample sa,VocalSample se,unsigned hz) {
    // duet.ostf: PPQ 960, 120 bpm to tick 1440 and 60 thereafter.
    const auto frame=[hz](unsigned tick) {
        return hz*std::min(tick,1440u)/1920 + hz*(std::max(tick,1440u)-1440)/960;
    };
    const auto a=frame(960),b=frame(1920),c=frame(2880),d=frame(3840);
    const std::uint64_t base=1ULL<<36;
    VocalSyllable notes[]={
        {{0,1,A::on,69,1,sa,0,10},24000,base+a,base+b},
        {{0,1,A::on,72,1,se,0,11},24000,base+b,base+c},
        {{0,1,A::on,69,1,sa,0,12},24000,base+d,base+d+hz/2}};
    const VocalBendPoint points[]={{base,1},{base+a,0},{base+b-750,-2},{base+b,0}};
    VocalPhrase phrase;
    assert(phrase.prepare(hz,notes,3,points,4));
    VocalPlayer ref;
    assert(ref.reset(hz));
    std::uint64_t starts[3]{};
    for (unsigned i=0;i<3;i++)
        assert(ref.planBentAttack(starts[i],notes[i].on,24000,notes[i].target,0,points,4));
    assert(phrase.frame()==starts[0] && phrase.seek(base));
    const unsigned n=d+hz;
    std::vector<float> whole(n),manual(n),split(n);
    assert(phrase.render(whole.data(),n));
    // Independent host scheduling, retaining an explicit stale off at the join.
    VocalEvent batch[]={{0,1,A::bend,0,1},notes[0].on,{a,1,A::bend,0,0},
        notes[1].on,{b-750,1,A::bend,0,-2},{b,1,A::bend,0,0},
        {b,1,A::off,69,0,{},0,10},{c,1,A::off,72,0,{},0,11},
        notes[2].on,{d+hz/2,1,A::off,69,0,{},0,12}};
    batch[1].offset=unsigned(starts[0]-base);
    batch[3].offset=unsigned(starts[1]-base);
    batch[3].join=true;
    batch[8].offset=unsigned(starts[2]-base);
    assert(ref.process(manual.data(),n,batch,std::size(batch)) && manual==whole);
    assert(std::all_of(whole.begin()+c+hz/3,whole.begin()+batch[8].offset,[](float x){return x==0;}));
    for (unsigned size:{257,512}) {
        assert(phrase.seek(base));
        for (unsigned i=0;i<n;i+=size)
            assert(phrase.render(split.data()+i,std::min(size,n-i)));
        assert(split==whole);
    }
    for (unsigned at:{batch[3].offset+12,b-500,b+hz/2,c+32,c+hz/2,d+3}) {
        assert(phrase.seek(base+at) && phrase.render(split.data(),1024));
        assert(std::equal(split.begin(),split.begin()+1024,whole.begin()+at));
    }
    const auto saved=phrase.frame();
    notes[2].on.noteId=11;
    assert(!phrase.prepare(hz,notes,3,points,4));
    notes[2].on.noteId=12;
    notes[2].target=base+c-1;
    assert(!phrase.prepare(hz,notes,3,points,4));
    notes[2].target=base+d;
    notes[1].off=notes[2].target=notes[1].target+10;
    assert(!phrase.prepare(hz,notes,3,points,4));
    assert(!phrase.seek(base+61ULL*hz) && phrase.frame()==saved);
    assert(phrase.render(split.data(),512));
    assert(std::equal(split.begin(),split.begin()+512,whole.begin()+(saved-base)));
    std::cout<<"PASS phrase 120 to 60 bpm, rest and six seeks "<<hz<<" Hz\n";
}

static void checkJoin(const char* sa,const char* se) {
    std::ifstream f(sa,std::ios::binary),g(se,std::ios::binary);
    std::vector<unsigned char> a{std::istreambuf_iterator<char>(f),{}};
    std::vector<unsigned char> b{std::istreambuf_iterator<char>(g),{}};
    const auto first=VocalSample::prepare(a.data(),a.size(),69,false).sustainVowel(24000,60000);
    const auto second=VocalSample::prepare(b.data(),b.size(),69,false).sustainVowel(24000,60000);
    assert(first.pcm && second.pcm && a!=b && first.origin==21000 && second.origin==21000);
    for (unsigned hz:{44100,48000,96000}) {
        checkPhrase(first,second,hz);
        checkPlacement(first,second,hz);
        checkBentPickup(first,second,hz);
        const unsigned at=hz+37, ramp=(3*hz+500)/1000, n=2*hz;
        VocalEvent events[]={{0,1,A::on,69,1,first,0,10},
                             {at,1,A::on,69,1,second,0,11,true},
                             {at+1,1,A::off,69,0,{},0,10}};
        std::vector<float> old(n),incoming(n),out(n),split(n);
        VocalPlayer p;
        assert(p.reset(hz) && p.process(old.data(),n,events,1));
        assert(p.reset(hz) && p.process(incoming.data(),n,events+1,1));
        assert(p.reset(hz) && p.process(out.data(),n,events,3));
        assert(std::equal(old.begin(),old.begin()+at,out.begin()));
        for (unsigned i=0;i<ramp;i++) {
            const float expected=old[at+i]*(float(ramp-i)/ramp)+incoming[at+i];
            assert(std::abs(out[at+i]-expected)<1.e-6f);
        }
        assert(std::equal(out.begin()+at+ramp,out.end(),incoming.begin()+at+ramp));
        assert(std::any_of(out.begin()+at+ramp,out.begin()+at+hz/16,[](float x){return x!=0;}));
        for (unsigned size:{1,257,512}) {
            assert(p.reset(hz));
            for (unsigned i=0;i<n;i+=size) {
                const unsigned len=std::min(size,n-i);
                VocalEvent batch[3]; unsigned count=0;
                for (auto e:events) if (e.offset>=i && e.offset<i+len) {
                    e.offset-=i; batch[count++]=e;
                }
                assert(p.process(split.data()+i,len,batch,count));
            }
            assert(out==split);
        }
        events[2].noteId=11;
        assert(p.reset(hz) && p.process(out.data(),n,events,3));
        assert(std::all_of(out.begin()+at+1+ramp,out.end(),[](float x){return x==0;}));
        events[2].join=true;
        assert(!p.process(out.data(),n,events,3));
        std::cout<<"PASS sa to se "<<hz<<" Hz, "<<ramp<<" frames\n";
    }
}

static void checkEnsemble(const char* lead,const char* lower) {
    std::ifstream f(lead,std::ios::binary),g(lower,std::ios::binary);
    std::vector<unsigned char> a{std::istreambuf_iterator<char>(f),{}};
    std::vector<unsigned char> b{std::istreambuf_iterator<char>(g),{}};
    const auto sa=VocalSample::prepare(a.data(),a.size(),69,false).sustainVowel(24000,60000);
    const auto vowel=VocalSample::prepare(b.data(),b.size(),57,false).sustainVowel(24000,60000);
    assert(sa.pcm && vowel.pcm && sa.origin==21000 && vowel.origin==21000);
    // The worker pads both voices to a common origin. Only the lower lane
    // has verified silence here. Exercise a different playback entry point.
    for (unsigned i=0;i<3000;++i) assert(vowel.at(i)==0);
    for (unsigned hz:{44100,48000,96000}) {
        const std::uint64_t base=1ULL<<36, target=base+hz/2, end=base+5*hz/4;
        VocalSyllable high{{0,1,A::on,69,1,sa,0,7},24000,target,end};
        VocalSyllable low{{0,1,A::on,57,1,vowel,3000,7},24000,target,end};
        const VocalBendPoint bend{target+hz/4,.5f};
        VocalPart lanes[]={{&high,1,&bend,1},{&low,1}};
        VocalEnsemble pair;
        assert(pair.prepare(hz,lanes,2) && pair.stems()==2);
        const auto first=pair.frame();
        assert(first==target-std::uint64_t(std::round(hz/16.)));
        const unsigned n=2*hz,stride=n+13;
        std::vector<float> ref(n),out(2*stride,-2.f);
        assert(!pair.render(out.data(),stride+n-1,stride,n));
        assert(!pair.render(out.data(),out.size(),n-1,n));
        assert(!pair.render(out.data(),out.size(),SIZE_MAX,n));
        assert(pair.frame()==first && std::all_of(out.begin(),out.end(),[](float x){return x==-2;}));
        assert(pair.render(out.data(),out.size(),stride,n));
        assert(std::all_of(out.begin()+stride,out.begin()+stride+(target-first),[](float x){return x==0;}));
        for (unsigned i=0;i<2;i++) {
            VocalPhrase single;
            assert(single.prepare(hz,lanes[i].notes,1,lanes[i].bends,lanes[i].changes));
            assert(single.seek(first) && single.render(ref.data(),n));
            assert(std::any_of(ref.begin(),ref.end(),[](float x){return x!=0;}));
            assert(std::equal(ref.begin(),ref.end(),out.begin()+i*stride));
            for (unsigned j=n;j<stride;j++) assert(out[i*stride+j]==-2);
        }
        for (unsigned size:{257,512}) {
            assert(pair.seek(first));
            std::vector<float> block(2*size);
            for (unsigned i=0;i<n;i+=size) {
                const auto len=std::min(size,n-i);
                assert(pair.render(block.data(),block.size(),size,len));
                for (unsigned j=0;j<2;j++)
                    assert(std::equal(block.begin()+j*size,block.begin()+j*size+len,out.begin()+j*stride+i));
            }
        }
        for (auto at:{target-17,target+hz/3,end+11}) {
            assert(pair.seek(at));
            low.on.noteId=-1;
            assert(!pair.prepare(hz,lanes,2));
            low.on.noteId=7;
            assert(!pair.seek(first+61ULL*hz) && pair.frame()==at);
            float block[512];
            assert(pair.render(block,512,256,256));
            for (unsigned j=0;j<2;j++)
                assert(std::equal(block+j*256,block+j*256+256,out.begin()+j*stride+(at-first)));
        }
        std::cout<<"PASS two stems "<<hz<<" Hz lead "<<target-first<<" frames\n";
    }
}

static void checkRecording(const char* path,int root,unsigned begin,unsigned end) {
    std::ifstream f(path,std::ios::binary);
    std::vector<unsigned char> bytes{std::istreambuf_iterator<char>(f),{}};
    const auto raw=VocalSample::prepare(bytes.data(),bytes.size(),root,false);
    const auto sample=raw.sustainVowel(begin,end);
    assert(sample.pcm && begin==2400 && end==21600 && root==69);
    for (unsigned hz:{44100,48000,96000}) {
        VocalSyllable note{{0,1,A::on,root,1,sample,0,1},begin,hz/2,hz*2};
        VocalPhrase voice;
        assert(voice.prepare(hz,&note,1) && voice.frame()==hz/2-hz/20);
        assert(voice.seek(0));
        std::vector<float> out(3*hz);
        assert(voice.render(out.data(),out.size()));
        assert(std::all_of(out.begin(),out.begin()+hz/2-hz/20,[](float x){return x==0;}));
        for (unsigned i=hz/2;i<hz/2+256;++i)
            assert(std::abs(out[i]-raw.at(begin+(i-hz/2)*48000./hz))<1.e-6f);
        assert(std::any_of(out.begin()+hz,out.begin()+2*hz,[](float x){return x>.1f;}));
        assert(std::all_of(out.end()-hz/2,out.end(),[](float x){return x==0;}));
        assert(voice.seek(hz+1));
        float block[257];
        assert(voice.render(block,257) && std::equal(block,block+257,out.begin()+hz+1));
        std::cout<<"PASS recorded PCM "<<hz<<" Hz\n";
    }
}

static void checkMarkers(const char* path,unsigned anchor,unsigned cross) {
    std::ifstream f(path,std::ios::binary);
    std::vector<unsigned char> bytes{std::istreambuf_iterator<char>(f),{}};
    const auto raw=VocalSample::prepare(bytes.data(),bytes.size(),69,false);
    const auto held=raw.sustainVowel(2400,21600);
    assert(held.pcm && anchor==1920 && cross==480);
    for (unsigned hz:{44100,48000,96000}) for (int key:{69,81}) {
        const unsigned speed=key==69 ? 1 : 2;
        const auto start=hz-hz/(25*speed);
        VocalSyllable notes[]={{{0,1,A::on,69,1,held,0,1},2400,hz/2,hz},
                               {{0,1,A::on,key,1,held,0,2,false,cross},anchor,hz,hz*2}};
        VocalPhrase single,pair;
        assert(single.prepare(hz,notes,1) && pair.prepare(hz,notes,2));
        std::vector<float> old(hz),joined(hz+512);
        assert(single.seek(0) && pair.seek(0));
        assert(single.render(old.data(),hz) && pair.render(joined.data(),joined.size()));
        assert(std::equal(old.begin(),old.begin()+start,joined.begin()));
        for (unsigned i=start;i<joined.size();i++) {
            const double pos=double(i-start)*48000*speed/hz;
            const double gain=std::min(1.,pos/cross);
            const double expected=raw.at(pos)*gain+(gain<1 ? old[i]*(1.-gain) : 0.);
            assert(std::abs(joined[i]-expected)<1.e-6);
        }
        float block[257];
        assert(pair.seek(start+50) && pair.render(block,257));
        assert(std::equal(block,block+257,joined.begin()+start+50));
        notes[1].on.overlap=anchor+1;
        assert(!pair.prepare(hz,notes,2));
        std::cout<<"PASS markers "<<hz<<" Hz key "<<key<<" lead "<<hz-start<<"\n";
    }
}

static void checkTuning(const char* path,double midi) {
    std::ifstream f(path,std::ios::binary);
    std::vector<unsigned char> bytes{std::istreambuf_iterator<char>(f),{}};
    const auto sample=VocalSample::prepareTuned(bytes.data(),bytes.size(),midi,false);
    assert(sample.pcm && sample.root==69 && sample.rootOffset<-.3);
    assert(!VocalSample::prepareTuned(bytes.data(),bytes.size(),NAN,false).pcm);
    for (unsigned hz:{44100,48000,96000}) {
        VocalPlayer p;
        VocalEvent on{0,1,A::on,69,1,sample};
        std::uint64_t attack=0;
        assert(p.reset(hz) && p.planAttack(attack,on,2400,hz/2));
        assert(std::abs(double(hz/2-attack)-hz*.05*432/440)<.51);
        std::vector<float> out(hz/3);
        assert(p.process(out.data(),out.size(),&on,1));
        double first=0,last=0;
        unsigned count=0;
        for (unsigned i=hz/10;i<out.size();++i) {
            if (out[i-1]<0 && out[i]>=0) {
                last=i-out[i]/double(out[i]-out[i-1]);
                if (!count++) first=last;
            }
        }
        assert(count>90);
        const double measured=(count-1)*hz/(last-first);
        assert(std::abs(measured-440)<.05);
        std::cout<<"PASS tuned "<<hz<<" Hz measured "<<measured<<" Hz\n";
    }
}

static void checkRetuned(const char* path,int root) {
    std::ifstream f(path,std::ios::binary);
    std::vector<unsigned char> bytes{std::istreambuf_iterator<char>(f),{}};
    auto raw=VocalSample::prepareTuned(bytes.data(),bytes.size(),root,false);
    const auto held=raw.sustainVowel(2400,21600);
    assert(held.pcm && held.frames==21600);
    for (unsigned hz:{44100,48000,96000}) {
        VocalSyllable note{{0,1,A::on,root,1,held,0,1},2400,hz/2,hz*2};
        VocalPhrase phrase;
        assert(phrase.prepare(hz,&note,1) && phrase.frame()==hz/2-hz/20);
        std::vector<float> pcm(3*hz);
        assert(phrase.seek(0) && phrase.render(pcm.data(),pcm.size()));
        assert(std::any_of(pcm.begin()+hz,pcm.begin()+2*hz,[](float x){return x>.05f;}));
        assert(std::all_of(pcm.end()-hz/2,pcm.end(),[](float x){return x==0;}));
        float block[257];
        assert(phrase.seek(hz+121) && phrase.render(block,257));
        assert(std::equal(block,block+257,pcm.begin()+hz+121));
    }
}

static void checkCurve(const char* path,unsigned frames) {
    std::ifstream f(path,std::ios::binary);
    std::vector<unsigned char> bytes{std::istreambuf_iterator<char>(f),{}};
    const auto raw=VocalSample::prepare(bytes.data(),bytes.size(),69,false);
    assert(raw.pcm && raw.frames==frames && raw.origin==21000);
    for (unsigned hz:{44100,48000,96000}) {
        VocalPlayer player;
        VocalEvent on{0,1,A::on,69,1,raw};
        std::uint64_t start=0;
        assert(player.reset(hz) && player.planAttack(start,on,24000,hz/2));
        on.offset=unsigned(start);
        std::vector<float> full(4*hz);
        assert(player.process(full.data(),full.size(),&on,1));
        assert(std::all_of(full.end()-hz/2,full.end(),[](float v){return v==0;}));
        const auto end=start+(std::uint64_t(frames)*hz+47999)/48000;
        assert(end+hz/100<full.size());
        assert(std::any_of(full.begin()+end-hz/100,full.begin()+end,[](float x){return x!=0;}));
        assert(std::all_of(full.begin()+end+hz/100,full.end(),[](float x){return x==0;}));
        std::vector<unsigned> seeks{12000u,frames-3000};
        if (frames==135000) {
            seeks.insert(seeks.end(),{35500,76000,86500});
            assert(std::all_of(full.begin()+start+hz*16/10,full.begin()+start+hz*17/10,
                               [](float x){return x==0;}));
        }
        for (unsigned elapsed:seeks) {
            on.offset=0;
            const auto offset=std::uint64_t(elapsed)*hz/48000;
            assert(player.seekPacket(on,offset));
            const auto saved=on;
            assert(!player.seekPacket(on,UINT64_MAX) && !player.seekPacket(on,end-start));
            assert(on.elapsed==saved.elapsed && on.fraction==saved.fraction);
            float block[768];
            assert(player.reset(hz) && player.process(block,768,&on,1));
            const auto pos=start+offset;
            for (unsigned i=288;i<768;i++) assert(std::abs(block[i]-full[pos+i])<1.e-6f);
        }
    }
}

static void checkSchedule(VocalSample first,const std::vector<unsigned char>& x,
                          const std::vector<unsigned char>& y) {
    using H=VocalHandoff;
    using R=H::Poll;
    using P=H::Publish;
    const auto second=VocalSample::prepare(y.data(),y.size(),69,true);
    for (unsigned hz:{44100,48000,96000}) {
        VocalPlayer player, reference;
        H a(player,1,7,first), b(player,1,7,second), c(player,16,8,first);
        VocalSchedule<2> schedule;
        const unsigned gap=hz/10, begin=37, end=hz/2+23, again=end+gap, finish=again+hz/2;
        std::array<std::vector<VocalCue>,2> plan;
        plan[0]={{begin,end,&a,.5f},{again,finish,&b,.5f}};
        plan[1]={{begin+13,end-37,&c,.25f}};
        auto bad=plan;
        bad[0][1].first=end-1;
        assert(!schedule.prepare(player,hz,bad));
        bad=plan;
        bad[0][1].transfer=&a;
        assert(!schedule.prepare(player,hz,bad));
        bad=plan;
        bad[1][0].end=2*hz;
        assert(!schedule.prepare(player,hz,bad));
        assert(schedule.prepare(player,hz,plan));
        VocalEvent events[]={{begin,1,A::on,69,.5f,first,0,7},
                             {begin+13,16,A::on,69,.25f,first,0,8},
                             {end-37,16,A::off,69,0,{},0,8},
                             {end,1,A::off,69,0,{},0,7},
                             {again,1,A::on,69,.5f,second,0,7},
                             {finish,1,A::off,69,0,{},0,7}};
        std::vector<float> actual(finish+gap), expected(actual.size());
        assert(reference.reset(hz) && reference.process(expected.data(),expected.size(),events,6));
        for (unsigned block:{1,257,512}) {
            assert(schedule.seek(0));
            for (unsigned i=0;i<actual.size();i+=block)
                assert(schedule.render(actual.data()+i,std::min(block,unsigned(actual.size()-i)),0));
            assert(actual==expected && schedule.frame()==actual.size());
            assert(schedule.status()==R::ended);
        }
        assert(schedule.seek(begin));
        assert(schedule.render(actual.data(),gap,1));
        const auto old=player.attackGeneration(1,7);
        assert(old && schedule.status()==R::waiting);
        assert(a.publishFor(old,1,y)==P::ready);
        assert(c.publishFor(player.attackGeneration(16,8),1,y)==P::ready);
        assert(schedule.render(actual.data(),gap,1) && schedule.status()==R::switched);
        assert(schedule.render(actual.data(),unsigned(again-schedule.frame()),1));
        assert(schedule.status()==R::ended && a.publishFor(old,2,y)==P::stale);
        assert(schedule.render(actual.data(),gap,1));
        const auto next=player.attackGeneration(1,7);
        assert(next>old && b.publishFor(next,1,x)==P::ready);
        assert(schedule.render(actual.data(),gap,1) && schedule.status()==R::switched);
        assert(schedule.seek(end+gap/2));
        assert(schedule.render(actual.data(),gap,0));
        assert(std::equal(actual.begin(),actual.begin()+gap,expected.begin()+end+gap/2));
        assert(schedule.seek(again+gap+7));
        assert(schedule.render(actual.data(),gap,0));
        auto on=events[4];
        on.offset=0;
        assert(reference.reset(hz) && reference.seekPacket(on,gap+7));
        assert(reference.process(expected.data(),gap,&on,1));
        assert(std::equal(actual.begin(),actual.begin()+gap,expected.begin()));
        assert(player.reset(hz));
        // Adjacent cues reuse the same MIDI key, channel and note ID. The
        // predecessor must retire even with both events in the same sample.
        VocalPlayer joined;
        H prior(joined,1,7,first), following(joined,1,7,second), other(joined,16,8,first);
        VocalSchedule<2> contiguous;
        plan[0]={{begin,end,&prior,.5f},{end,finish,&following,.5f}};
        plan[1]={{begin+13,end-37,&other,.25f}};
        assert(contiguous.prepare(joined,hz,plan));
        assert(contiguous.render(actual.data(),end-1,0));
        const auto tag=joined.attackGeneration(1,7);
        assert(tag && prior.publishFor(tag,1,y)==P::ready);
        assert(contiguous.render(actual.data()+end-1,unsigned(actual.size()-end+1),0));
        assert(prior.publishFor(tag,2,y)==P::stale);
        events[4].offset=end;
        assert(reference.reset(hz) && reference.process(expected.data(),expected.size(),events,6));
        assert(expected==actual && joined.reset(hz));
        std::cout<<"PASS schedule rest/re-entry/seek "<<hz<<" Hz 1/257/512\n";
    }
}

static void checkStaggered(VocalSample first,const std::vector<unsigned char>& x,
                           const std::vector<unsigned char>& y) {
    using H=VocalHandoff;
    using R=H::Poll;
    using P=H::Publish;
    using Mask=std::array<bool,4>;
    // Visible clip trims change both source origin and packet length. Keep
    // each pair aligned, but do not require equal geometry across channels.
    std::array<std::vector<unsigned char>,4> dry,wet;
    std::array<VocalSample,4> before,after;
    for (unsigned i=0;i<4;++i) {
        const unsigned skip=480*i;
        auto trim=[&](const auto& src) {
            auto data=src;
            data.erase(data.begin()+24,data.begin()+24+2*skip);
            for (unsigned j=0;j<4;++j) data[12+j]=(first.frames-skip)>>(8*j);
            for (unsigned j=0;j<8;++j) data[16+j]=(first.origin+skip)>>(8*j);
            return data;
        };
        dry[i]=trim(x);
        wet[i]=trim(y);
        before[i]=VocalSample::prepare(dry[i].data(),dry[i].size(),69,true);
        after[i]=VocalSample::prepare(wet[i].data(),wet[i].size(),69,true);
        assert(before[i].pcm && after[i].pcm && before[i].origin==first.origin+skip);
    }
    for (unsigned hz:{44100,48000,96000}) {
        VocalPlayer player, original, changed;
        assert(player.reset(hz) && original.reset(hz) && changed.reset(hz));
        H lead(player,1,7,before[0]), high(player,3,7,before[1]),
          mid(player,9,7,before[2]), low(player,16,7,before[3]);
        std::array<H*,4> group{&lead,&high,&mid,&low};
        const Mask three{true,true,true,false}, all{true,true,true,true},
                   solo{true,false,false,false}, none{};
        const unsigned channels[]={1,3,9,16};
        // Unequal remaining durations after seeking, with a late fourth entry.
        const unsigned remainingMs[]={425,280,190,100};
        VocalEvent notes[4]{}, targets[4]{};
        for (unsigned i=0;i<4;++i) {
            notes[i]={0,channels[i],A::on,69,.2f,before[i]};
            notes[i].noteId=7;
            assert(player.seekPacket(notes[i],hz*(1125-10*i-remainingMs[i])/1000));
            targets[i]=notes[i];
            targets[i].sample=after[i];
        }
        auto poll=[&](unsigned revision,Mask required) {
            return H::pollGroup(player,group,revision,required);
        };
        auto send=[&](unsigned i,unsigned rev,const auto& bank) {
            const auto token=player.attackGeneration(channels[i],7);
            assert(token && group[i]->publishFor(token,rev,bank[i])==P::ready);
        };
        unsigned at=0;
        std::vector<float> out(hz), a(hz), b(hz);
        const unsigned fade=(15*hz+500)/1000;
        auto advance=[&](unsigned ms,unsigned start,unsigned count,bool useWet,bool transition) {
            const unsigned end=hz*ms/1000, n=end-at;
            assert(n>0 && player.process(out.data(),n,notes+start,count));
            assert(original.process(a.data(),n,notes+start,count));
            assert(changed.process(b.data(),n,targets+start,count));
            const unsigned skip=transition ? fade : 0;
            assert(skip<n);
            assert(std::equal(out.begin()+skip,out.begin()+n,(useWet ? b : a).begin()+skip));
            if (transition) assert(!std::equal(a.begin()+skip,a.begin()+n,b.begin()+skip));
            at=end;
        };
        advance(20,0,3,false,false);
        assert(poll(1,three)==R::waiting);
        send(0,1,wet);
        send(1,1,wet);
        assert(poll(1,solo)==R::stale); // cannot hide an active channel
        assert(poll(1,three)==R::waiting);
        advance(40,3,1,false,false);
        assert(poll(1,all)==R::waiting);
        send(2,1,wet);
        assert(poll(1,all)==R::waiting);
        send(3,1,wet);
        const auto old=player.attackGeneration(16,7);
        assert(poll(1,all)==R::switched);
        advance(121,0,0,true,true);
        assert(H::pollGroup(player,group,2)==R::ended); // strict overload
        for (unsigned i=0;i<3;++i) send(i,2,dry);
        assert(poll(2,three)==R::waiting); // residual 3 ms release
        assert(low.publishFor(old,2,dry[3])==P::stale);
        advance(125,0,0,true,false);
        assert(poll(2,three)==R::switched);
        advance(290,0,0,false,true);
        assert(poll(3,solo)==R::waiting);
        send(0,3,wet);
        assert(poll(3,solo)==R::switched);
        advance(400,0,0,true,true);
        assert(poll(3,solo)==R::idle);
        advance(440,0,0,true,false);
        assert(poll(4,none)==R::ended);
        assert(player.reset(hz));
        std::cout<<"PASS staggered 3/4/3/1/0 "<<hz<<" Hz\n";
    }
}

static void checkGroupHandoff(VocalSample first,const std::vector<unsigned char>& x,
                              const std::vector<unsigned char>& y) {
    using P=VocalHandoff::Publish;
    using R=VocalHandoff::Poll;
    using Pair=std::array<VocalHandoff*,2>;
    const auto second=VocalSample::prepare(y.data(),y.size(),69,true);
    for (unsigned hz:{44100,48000,96000}) {
        const unsigned fade=(15*hz+500)/1000;
        for (unsigned block:{1,257,512}) {
            VocalPlayer player, dry, wet;
            VocalHandoff upper(player,1,7,first), lower(player,2,7,second);
            Pair voices{&upper,&lower};
            auto poll=[&](unsigned rev){return VocalHandoff::pollGroup(player,voices,rev);};
            VocalEvent original[]={{0,1,A::on,69,.5f,first},{0,2,A::on,69,.25f,second}};
            original[0].noteId=original[1].noteId=7;
            std::vector<float> out(block), a(block), b(block);
            std::uint64_t previous=0;
            for (unsigned run=0;run<2;++run) {
                assert(player.reset(hz) && dry.reset(hz) && wet.reset(hz));
                for (unsigned i=0;i<2;++i)
                    assert(player.seekPacket(original[i],hz*7/10+run*319+i*113));
                VocalEvent changed[]={original[0],original[1]};
                changed[0].sample=second;
                changed[1].sample=first;
                assert(player.process(out.data(),block,original,2));
                assert(dry.process(a.data(),block,original,2));
                assert(wet.process(b.data(),block,changed,2));
                assert(out==a);
                assert(VocalHandoff::pollGroup(player,Pair{&upper,&upper},8)==R::stale);
                assert(VocalHandoff::pollGroup(player,Pair{nullptr,&lower},8)==R::stale);
                assert(VocalHandoff::pollGroup(dry,voices,8)==R::stale);
                assert(poll(1)==R::waiting);
                auto u=player.attackGeneration(1,7), l=player.attackGeneration(2,7);
                assert(u && l && u!=l);
                if (previous) assert(lower.publishFor(previous,2,x)==P::stale);
                previous=l;
                assert(upper.publishFor(l,1,y)==P::stale);
                assert(upper.publishFor(u,1,y)==P::ready);
                // The lower voice is late, then the host supersedes revision 1.
                for (unsigned i=0;i<fade+block;i+=block) {
                    assert(poll(1)==R::waiting);
                    assert(player.process(out.data(),block,nullptr,0));
                    assert(dry.process(a.data(),block,nullptr,0));
                    assert(wet.process(b.data(),block,nullptr,0));
                    assert(out==a);
                }
                assert(lower.publishFor(l,2,x)==P::ready);
                assert(poll(2)==R::waiting && poll(1)==R::stale);
                assert(upper.publishFor(u,2,y)==P::ready);
                assert(poll(2)==R::switched && poll(2)==R::idle);
                bool differs=false;
                for (unsigned i=0;i<fade+2*block;i+=block) {
                    assert(player.process(out.data(),block,nullptr,0));
                    assert(dry.process(a.data(),block,nullptr,0));
                    assert(wet.process(b.data(),block,nullptr,0));
                    for (unsigned j=0;j<block;++j) {
                        const double t=std::min(1.,double(i+j)/(fade-1));
                        const double expected=a[j]+(b[j]-a[j])*t*t*(3-2*t);
                        assert(std::abs(out[j]-expected)<1e-6);
                        if (i+j>=fade) assert(out[j]==b[j]);
                        differs|=a[j]!=b[j];
                    }
                }
                assert(differs);
                assert(upper.publishFor(u,3,x)==P::ready);
                if (run) {
                    VocalEvent stop{0,2,A::stop};
                    assert(player.process(out.data(),1,&stop,1));
                    assert(poll(3)==R::ended);
                    assert(lower.publishFor(l,3,y)==P::stale);
                }
            }
            // Both packets are ready, but channel 2 is still fading in.
            assert(player.reset(hz) && dry.reset(hz));
            const unsigned ramp=(3*hz+500)/1000;
            original[1].offset=ramp;
            out.resize(ramp+1);
            a.resize(ramp+1);
            assert(player.process(out.data(),ramp+1,original,2));
            assert(dry.process(a.data(),ramp+1,original,2));
            assert(poll(1)==R::waiting);
            assert(upper.publishFor(player.attackGeneration(1,7),1,y)==P::ready);
            assert(lower.publishFor(player.attackGeneration(2,7),1,x)==P::ready);
            assert(poll(1)==R::waiting);
            assert(player.process(out.data(),ramp-1,nullptr,0));
            assert(dry.process(a.data(),ramp-1,nullptr,0));
            assert(out==a);
            assert(poll(1)==R::switched);
            assert(player.reset(hz));
        }
        std::cout<<"PASS group delayed/superseded/seek/stop "<<hz<<" Hz 1/257/512\n";
    }
}

static void checkSeekHandoff(VocalSample initial,const std::vector<unsigned char>& wet) {
    using P=VocalHandoff::Publish;
    using R=VocalHandoff::Poll;
    for (unsigned hz:{44100,48000,96000}) {
        VocalPlayer player, reference;
        VocalHandoff transfer(player,3,17,initial);
        const unsigned lead=hz/100, length=(15*hz+500)/1000;
        std::vector<float> actual(hz/10), expected(hz/10);
        VocalEvent on{0,3,A::on,69,1,initial};
        on.noteId=17;
        assert(player.reset(hz) && reference.reset(hz));
        assert(transfer.poll(player,0)==R::ended);
        assert(player.process(actual.data(),lead,&on,1));
        assert(transfer.poll(player,9)==R::waiting);
        const auto old=player.attackGeneration(3,17);
        assert(old && !player.attackGeneration(3,18));
        assert(transfer.publish(9,wet)==P::invalid);
        assert(transfer.publishFor(old,9,wet)==P::ready);
        assert(transfer.poll(player,9)==R::switched);
        assert(player.process(actual.data(),length/2,nullptr,0));
        assert(transfer.publishFor(old,10,wet)==P::ready);

        // No intervening poll. Reuse all identifiers and the same source.
        assert(player.reset(hz) && player.seekPacket(on,hz*7/10+7));
        assert(player.process(actual.data(),lead,&on,1));
        assert(reference.process(expected.data(),lead,&on,1));
        const auto resumed=player.attackGeneration(3,17);
        assert(resumed>old && transfer.poll(player,1)==R::waiting);
        assert(transfer.poll(reference,1)==R::stale);
        assert(transfer.publishFor(old,11,wet)==P::stale);
        assert(transfer.publishFor(0,1,wet)==P::stale);
        assert(player.process(actual.data(),actual.size(),nullptr,0));
        assert(reference.process(expected.data(),expected.size(),nullptr,0));
        assert(actual==expected);
        assert(transfer.publishFor(resumed,1,wet)==P::ready);
        assert(transfer.poll(player,1)==R::switched);
        assert(player.process(actual.data(),actual.size(),nullptr,0));
        const auto target=VocalSample::prepare(wet.data(),wet.size(),69,true);
        on.sample=target;
        assert(reference.reset(hz) && reference.process(expected.data(),lead,&on,1));
        assert(reference.process(expected.data(),expected.size(),nullptr,0));
        assert(reference.process(expected.data(),expected.size(),nullptr,0));
        assert(std::equal(actual.begin()+length,actual.end(),expected.begin()+length));

        // A new attack without reset also invalidates a queued same-revision edit.
        assert(transfer.publishFor(resumed,2,wet)==P::ready);
        on.sample=initial;
        assert(player.process(actual.data(),lead,&on,1));
        auto repeated=player.attackGeneration(3,17);
        assert(repeated>resumed && transfer.poll(player,2)==R::waiting);
        assert(transfer.publishFor(resumed,3,wet)==P::stale);
        assert(transfer.publishFor(repeated,2,wet)==P::ready);
        assert(transfer.poll(player,2)==R::switched);
        VocalEvent stop{0,3,A::stop};
        assert(player.process(actual.data(),1,&stop,1));
        assert(!player.attackGeneration(3,17) && transfer.poll(player,2)==R::ended);
        assert(transfer.publishFor(repeated,3,wet)==P::stale);
        assert(player.reset(hz));
        std::cout<<"PASS generation seek/retrigger/stop "<<hz<<" Hz\n";
    }
}

static void checkHandoff(VocalSample initial,const std::vector<unsigned char>& x,
                         const std::vector<unsigned char>& y) {
    using P=VocalHandoff::Publish;
    using R=VocalHandoff::Poll;
    VocalPlayer player;
    assert(player.reset(48000));
    VocalEvent on{0,3,A::on,69,1,initial};
    on.noteId=17;
    VocalHandoff handoff(3,17,initial);
    std::vector<float> out(48000);
    unsigned at=0;
    auto advance=[&](unsigned frames) {
        assert(player.process(out.data()+at,frames,nullptr,0));
        at+=frames;
    };
    assert(player.process(out.data(),30000,&on,1));
    at=30000;
    auto bad=y;
    bad[16]^=1;
    assert(handoff.publish(1,bad)==P::invalid);
    assert(handoff.publish(1,x)==P::ready);
    auto temporary=y;
    assert(handoff.publish(2,temporary)==P::ready);
    std::fill(temporary.begin(),temporary.end(),0);
    assert(handoff.publish(1,y)==P::stale);
    assert(handoff.publish(3,x)==P::ready);
    assert(handoff.publish(4,x)==P::full);
    assert(handoff.poll(player,2)==R::switched);
    assert(handoff.poll(player,1)==R::stale);
    assert(handoff.publish(4,x)==P::ready);
    assert(handoff.poll(player,4)==R::waiting);
    advance(721);
    auto wet=VocalSample::prepare(y.data(),y.size(),69,true);
    assert(out[at-1]==wet.at(at-1));
    assert(handoff.poll(player,4)==R::switched);
    assert(handoff.publish(5,y)==P::ready);
    assert(handoff.publish(6,x)==P::full);
    advance(719);
    assert(handoff.poll(player,5)==R::waiting);
    assert(handoff.publish(6,x)==P::full);
    advance(1);
    assert(handoff.poll(player,5)==R::switched);
    // Test harness only: producer and consumer run concurrently. The real
    // callback polls once; only this test waits for worker scheduling.
    std::thread worker([&] {
        for (unsigned i=6;i<=20;++i) {
            P result;
            do {
                result=handoff.publish(i,i%2 ? y : x);
                if (result==P::full) std::this_thread::yield();
            } while (result==P::full);
            assert(result==P::ready);
        }
    });
    for (unsigned i=6;i<=20;++i) {
        advance(721);
        assert(out[at-1]==(i%2 ? initial : wet).at(at-1));
        R result;
        do {
            result=handoff.poll(player,i);
            if (result==R::waiting) std::this_thread::yield();
        } while (result==R::waiting);
        assert(result==R::switched);
    }
    worker.join();
    assert(handoff.poll(player,20)==R::idle);
    advance(721);
    assert(out[at-1]==initial.at(at-1));
    // The former voice is still reading revision 20 during a joined attack.
    assert(handoff.poll(player,20)==R::idle);
    assert(handoff.publish(21,x)==P::ready);
    assert(handoff.publish(22,y)==P::ready);
    auto join=on;
    join.noteId=18;
    join.join=true;
    assert(player.process(out.data(),143,&join,1));
    assert(handoff.poll(player,21)==R::waiting);
    assert(handoff.publish(23,x)==P::full);
    assert(player.process(out.data(),1,nullptr,0));
    assert(handoff.poll(player,21)==R::ended);
    assert(handoff.publish(23,x)==P::ready);
    assert(player.reset(48000) && handoff.poll(player,23)==R::ended);
    std::cout<<"PASS handoff: 3 slots, stale/full, worker revisions 6..20, reset\n";
}

static void checkReplacement(const char* dry,const char* wet) {
    std::ifstream a(dry,std::ios::binary), b(wet,std::ios::binary);
    std::vector<unsigned char> x{std::istreambuf_iterator<char>(a),{}};
    std::vector<unsigned char> y{std::istreambuf_iterator<char>(b),{}};
    const auto before=VocalSample::prepare(x.data(),x.size(),69,true);
    const auto after=VocalSample::prepare(y.data(),y.size(),69,true);
    assert(before.pcm && after.pcm && before.frames==54000);
    checkHandoff(before,x,y);
    checkSeekHandoff(before,y);
    checkGroupHandoff(before,x,y);
    checkStaggered(before,x,y);
    checkSchedule(before,x,y);
    for (unsigned hz:{44100,48000,96000}) {
        const unsigned length=(15*hz+500)/1000, cut=hz*7/10+7, n=hz;
        std::vector<float> first(n), second(n), result(n);
        VocalEvent on{0,3,A::on,69,1,before};
        on.noteId=17;
        VocalPlayer p;
        assert(p.reset(hz) && p.process(first.data(),n,&on,1));
        on.sample=after;
        assert(p.reset(hz) && p.process(second.data(),n,&on,1));
        assert(!std::equal(first.begin()+cut,first.begin()+cut+length,second.begin()+cut));
        on.sample=before;
        for (unsigned block:{1,257,512}) {
            assert(p.reset(hz) && p.process(result.data(),cut,&on,1));
            assert(!p.replacePacket(3,18,before,after));
            assert(!p.replacePacket(2,17,before,after));
            assert(!p.replacePacket(3,17,after,before));
            auto bad=after;
            ++bad.origin;
            assert(!p.replacePacket(3,17,before,bad));
            bad=after;
            --bad.frames;
            assert(!p.replacePacket(3,17,before,bad));
            bad=after;
            bad.includesAir=false;
            assert(!p.replacePacket(3,17,before,bad));
            assert(p.replacePacket(3,17,before,after));
            assert(!p.replacePacket(3,17,before,after));
            for (unsigned i=cut;i<n;i+=block)
                assert(p.process(result.data()+i,std::min(block,n-i),nullptr,0));
            for (unsigned i=0;i<n;++i) {
                if (i<=cut) assert(result[i]==first[i]);
                else if (i>=cut+length) assert(result[i]==second[i]);
                else {
                    double t=double(i-cut)/(length-1);
                    double target=first[i]+(second[i]-first[i])*t*t*(3-2*t);
                    assert(std::abs(result[i]-target)<1e-6);
                }
            }
            assert(!p.replacePacket(3,17,before,after));
            assert(p.replacePacket(3,17,after,before));
            assert(p.process(result.data(),length+1,nullptr,0));
            assert(p.replacePacket(3,17,before,after));
        }
        // Seek near the end: a transition that cannot finish must not start.
        auto seek=on;
        assert(p.reset(hz) && p.seekPacket(seek,hz*111/100));
        assert(p.process(result.data(),hz/100,&seek,1));
        assert(!p.replacePacket(3,17,before,after));
        std::cout<<"PASS replacement "<<hz<<" Hz, "<<length<<" frames, 1/257/512\n";
    }
}

static void checkTempo(const char* a,const char* b,char** anchors,char** lower=nullptr) {
    std::ifstream f(a,std::ios::binary),g(b,std::ios::binary);
    std::vector<unsigned char> x{std::istreambuf_iterator<char>(f),{}};
    std::vector<unsigned char> y{std::istreambuf_iterator<char>(g),{}};
    const auto old=VocalSample::prepare(x.data(),x.size(),69,true);
    const auto next=VocalSample::prepare(y.data(),y.size(),69,true);
    assert(old.origin==6000 && old.frames==54000 && next.origin==7500 && next.frames==55500);
    auto read=[](const char* path) {
        std::ifstream stream(path,std::ios::binary);
        return std::vector<unsigned char>(std::istreambuf_iterator<char>(stream),{});
    };
    const auto lowX=lower ? read(lower[0]) : x;
    const auto lowY=lower ? read(lower[1]) : y;
    const auto lowerOld=VocalSample::prepare(lowX.data(),lowX.size(),lower ? 57 : 69,!lower);
    const auto lowerNew=VocalSample::prepare(lowY.data(),lowY.size(),lower ? 57 : 69,!lower);
    if (lower) {
        assert(lowerOld.origin==21000 && lowerOld.frames==39000);
        assert(lowerNew.origin==26250 && lowerNew.frames==36750);
    }
    struct Plan {
        VocalPlayer player;
        VocalSchedule<2> schedule;
        VocalHandoff lead, harmony;
        Plan(unsigned hz,VocalSample sample,VocalSample low)
            :lead(player,1,1,sample),harmony(player,2,2,low) {
            const auto first=(sample.origin*hz+24000)/48000;
            const auto end=((sample.origin+sample.frames)*hz+24000)/48000;
            std::array<std::vector<VocalCue>,2> cues;
            cues[0]={{first,end,&lead,.5f}};
            const auto lowerFirst=(low.origin*hz+24000)/48000;
            const auto lowerEnd=((low.origin+low.frames)*hz+24000)/48000;
            cues[1]={{lowerFirst+(low.includesAir ? 17u : 0u),lowerEnd,&harmony,.25f}};
            assert(schedule.prepare(player,hz,cues));
        }
        ~Plan() { player.reset(48000); }
    };
    for (unsigned hz:{44100,48000,96000}) {
        // Tick 1680: 1 second at 120/60 BPM, 1.125 seconds at 96/80 BPM.
        const unsigned cut=hz, anchor=hz*9/8, fade=(15*hz+500)/1000;
        for (unsigned block:{1,257,512}) {
            Plan before(hz,old,lowerOld), after(hz,next,lowerNew), ref(hz,next,lowerNew);
            VocalTransport<2> transport(before.schedule,1);
            std::vector<float> out(hz), expected(hz), prior(hz);
            assert(transport.render(out.data(),cut));
            const auto attack=before.player.attackGeneration(1,1);
            // A complete older edit is ready, but must never be applied during
            // the transition. Its silent PCM makes a stray switch observable.
            auto obsolete=x;
            std::fill(obsolete.begin()+24,obsolete.end(),0);
            const auto other=before.player.attackGeneration(2,2);
            assert(attack && before.lead.publishFor(attack,1,obsolete)==VocalHandoff::Publish::ready);
            auto obsoleteLow=lowX;
            std::fill(obsoleteLow.begin()+24,obsoleteLow.end(),0);
            assert(other && before.harmony.publishFor(other,1,obsoleteLow)==VocalHandoff::Publish::ready);
            assert(!transport.replace(after.schedule,2,3,cut,anchor));
            assert(!transport.replace(after.schedule,3,3,cut+1,anchor));
            assert(!transport.replace(before.schedule,3,3,cut,anchor));
            assert(after.schedule.frame()==0 && transport.frame()==cut);
            assert(transport.replace(after.schedule,3,3,cut,anchor));
            assert(transport.transitioning() && transport.frame()==anchor);
            assert(!transport.replace(before.schedule,4,4,anchor,cut));
            assert(ref.schedule.seek(anchor));
            assert(ref.schedule.render(expected.data(),hz,0));
            Plan previous(hz,old,lowerOld);
            assert(previous.schedule.render(prior.data(),cut,0));
            assert(previous.schedule.render(prior.data(),hz,0));
            for (unsigned i=0;i<hz;i+=block)
                assert(transport.render(out.data()+i,std::min(block,hz-i)));
            for (unsigned i=0;i<fade;++i) {
                const double t=double(i)/(fade-1);
                assert(std::abs(out[i]-(prior[i]+(double(expected[i])-prior[i])*t*t*(3-2*t)))<1e-6);
            }
            assert(!std::equal(prior.begin()+fade,prior.end(),expected.begin()+fade));
            assert(std::equal(out.begin()+fade,out.end(),expected.begin()+fade));
            assert(!transport.transitioning() && transport.frame()==anchor+hz);
            assert(before.lead.publishFor(attack,2,x)==VocalHandoff::Publish::stale);
            assert(!transport.replace(before.schedule,3,3,anchor+hz,cut));
            if (anchors) {
                const unsigned rate=std::stoul(anchors[0]);
                const auto from=std::stoull(anchors[1]), to=std::stoull(anchors[2]);
                assert(rate==hz && from==cut && to==anchor);
                Plan start(hz,old,lowerOld), finish(hz,next,lowerNew);
                VocalTransport<2> queued(start.schedule,1);
                assert(!queued.queue(finish.schedule,2,3,hz,from,to));
                assert(!queued.queue(finish.schedule,2,2,32000,from,to));
                assert(queued.queue(finish.schedule,2,2,rate,from,to));
                assert(!queued.cancel(3) && queued.cancel(2));
                assert(!queued.queue(finish.schedule,2,2,rate,from,to));
                assert(queued.queue(finish.schedule,3,3,rate,from,to));
                assert(!queued.queue(finish.schedule,4,4,rate,from,to));
                assert(!queued.replace(finish.schedule,4,4,0,to));
                std::vector<float> joined(cut+hz);
                for (unsigned i=0;i<joined.size();i+=block)
                    assert(queued.render(joined.data()+i,std::min(block,unsigned(joined.size()-i))));
                assert(queued.frame()==to+hz && !queued.transitioning());
                Plan prefix(hz,old,lowerOld);
                assert(prefix.schedule.render(prior.data(),cut,0));
                assert(std::equal(prior.begin(),prior.end(),joined.begin()));
                assert(std::equal(out.begin(),out.end(),joined.begin()+cut));
                assert(!queued.queue(start.schedule,4,4,rate,from,to));
                assert(queued.seek(0) && queued.queue(start.schedule,4,4,rate,to,from));
                assert(queued.seek(to+1) && queued.frame()==to+1);
                assert(!queued.cancel(4) && !queued.queue(start.schedule,4,4,rate,to+2,from));
                assert(queued.queue(start.schedule,5,5,rate,to+2,from));
                assert(queued.render(out.data(),2) && queued.transitioning());
                assert(queued.seek(0) && !queued.transitioning());
                assert(queued.render(out.data(),cut) && out==prior);
                assert(queued.queue(finish.schedule,6,6,rate,cut+1,to));
                assert(start.schedule.seek(cut+2)); // external discontinuity
                assert(!queued.render(out.data(),1) && queued.seek(0));
            }
        }
        if (anchors) anchors+=3;
        std::cout<<"PASS tempo switch "<<hz<<" Hz 1/257/512\n";
    }
}

int main(int argc,char** argv) {
    if (argc==15 && !std::strcmp(argv[1],"--tempo-pair")) {
        checkTempo(argv[2],argv[3],argv+6,argv+4);
        return 0;
    }
    if ((argc==4 || argc==13) && !std::strcmp(argv[1],"--tempo")) {
        checkTempo(argv[2],argv[3],argc==13 ? argv+4 : nullptr);
        return 0;
    }
    if (argc==4 && !std::strcmp(argv[1],"--replace")) {
        checkReplacement(argv[2],argv[3]);
        return 0;
    }
    if ((argc==3 || argc==4) && !std::strcmp(argv[1],"--curve")) {
        checkCurve(argv[2],argc==4 ? std::stoul(argv[3]) : 39000);
        return 0;
    }
    if (argc==4 && !std::strcmp(argv[1],"--retuned")) {
        checkRetuned(argv[2],std::stoi(argv[3]));
        return 0;
    }
    if (argc==4 && !std::strcmp(argv[1],"--tuning")) {
        checkTuning(argv[2],std::stod(argv[3]));
        return 0;
    }
    if (argc==5 && !std::strcmp(argv[1],"--markers")) {
        checkMarkers(argv[2],std::stoul(argv[3]),std::stoul(argv[4]));
        return 0;
    }
    if (argc==6 && !std::strcmp(argv[1],"--recording")) {
        checkRecording(argv[2],std::stoi(argv[3]),std::stoul(argv[4]),std::stoul(argv[5]));
        return 0;
    }
    if (argc==4 && !std::strcmp(argv[1],"--ensemble")) {
        checkEnsemble(argv[2],argv[3]);
        return 0;
    }
    if (argc==4 && !std::strcmp(argv[1],"--join")) {
        checkJoin(argv[2],argv[3]);
        return 0;
    }
    assert(argc==2 || argc==3 || argc==7 || argc==9);
    std::ifstream file(argv[1],std::ios::binary);
    std::vector<unsigned char> bytes{std::istreambuf_iterator<char>(file),{}};
    const auto sample=VocalSample::prepare(bytes.data(),bytes.size(),argc>=7 ? std::stoi(argv[5]) : 69,
                                          argc>=7 && std::stoi(argv[6])!=0);
    assert(sample.frames && !VocalSample::prepare(bytes.data(),bytes.size()-1,69,false).pcm);
    for (unsigned rate:{44100,48000,96000}) {
        checkSustain(sample,rate,argc>=3 ? argv[2] : nullptr,
                     argc>=7 ? std::stoull(argv[3]) : 0,argc>=7 ? std::stoull(argv[4]) : 0);
        if (argc==9) checkPickup(sample,std::stoul(argv[7]),argv[8],rate);
        VocalPlayer p;
        assert(p.reset(rate));
        std::vector<float> full(4096),split(full.size());
        const VocalEvent events[]={{17,1,A::on,69,1,sample},{445,1,A::bend,0,2},
            {700,2,A::on,70,.3f,sample,900},{900,1,A::expression,0,.5f},
            {1300,1,A::on,68,.7f,sample},{1350,1,A::off,69},{1600,2,A::off,70},
            {2200,1,A::off,68},{2600,1,A::air,0,.4f,sample},{3500,1,A::stop}};
        assert(p.process(full.data(),full.size(),events,std::size(events)));
        assert(std::all_of(full.begin(),full.begin()+18,[](float x){return x==0;}));
        assert(std::any_of(full.begin()+18,full.begin()+445,[](float x){return x!=0;}));
        assert(std::all_of(full.begin()+3500,full.end(),[](float x){return x==0;}));
        for (unsigned size:{1,257,512}) {
            assert(p.reset(rate));
            for (unsigned i=0;i<full.size();i+=size) {
                unsigned n=std::min<unsigned>(size,full.size()-i);
                VocalEvent batch[16]; unsigned count=0;
                for (auto e:events) if (e.offset>=i && e.offset<i+n) {
                    e.offset-=i; batch[count++]=e;
                }
                assert(p.process(split.data()+i,n,batch,count));
            }
            assert(split==full);
        }
        auto baked=sample;
        baked.includesAir=true;
        VocalEvent pair[]={{0,1,A::on,69,1,baked,1500},{0,1,A::air,0,1,sample}};
        assert(p.reset(rate) && p.process(full.data(),4096,pair,2));
        assert(p.reset(rate) && p.process(split.data(),4096,pair,1) && full==split);
        const auto ramp=(3*rate+500)/1000;
        assert(std::abs(full[ramp]-sample.at(1500+ramp*48000./rate))<1e-6f);
        const VocalEvent bad[]={{2,1,A::stop},{1,1,A::stop}};
        assert(!p.process(split.data(),4096,bad,2) && full==split);
        assert(!p.reset(1));
        VocalEvent midi[5]{};
        assert(vocalMidi(midi[0],17,0x9f,69,127,sample));
        assert(midi[0].channel==16 && midi[0].value==1);
        assert(vocalMidi(midi[1],445,0xef,127,127) && midi[1].value==2);
        assert(vocalMidi(midi[2],700,0xbf,11,64));
        assert(vocalMidi(midi[3],900,0xef,0,0) && midi[3].value==-2);
        assert(vocalMidi(midi[4],1800,0x9f,69,0) && midi[4].action==A::off);
        assert(!vocalMidi(midi[4],1,0x90,69,1));
        assert(!vocalMidi(midi[4],1,0xbf,128,0));
        assert(p.reset(rate) && p.process(full.data(),4096,midi,5));
        assert(std::all_of(full.begin()+1800+ramp,full.end(),[](float x){return x==0;}));
        assert(vocalMidi(midi[4],1800,0xbf,123,0));
        assert(p.reset(rate) && p.process(split.data(),4096,midi,5) && split==full);
        assert(vocalMidi(midi[4],1800,0xbf,120,0));
        assert(p.reset(rate) && p.process(split.data(),4096,midi,5));
        assert(std::all_of(split.begin()+1800,split.end(),[](float x){return x==0;}));
        std::cout<<"PASS "<<rate<<" Hz: prepared playback, seek, duplicate air, 1/257/512\n";
    }
}
