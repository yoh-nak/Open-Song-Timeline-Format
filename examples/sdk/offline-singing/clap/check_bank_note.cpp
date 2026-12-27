// SPDX-License-Identifier: MIT
#include "formant_handoff.hpp"
#include "../../../../sdk/singing-dsp/include/ostf/singing/recorded_vowel.hpp"
#include "formant_transport.hpp"
#include <limits>
#include <sstream>
#include <cassert>
#include <iostream>
#include <iterator>
#ifdef _WIN32
#include <fcntl.h>
#include <io.h>
#endif
using namespace ostf_example;

static void checkContinuation(unsigned hz,const BankStem& source) {
    auto held=source.notes.front();
    const auto at=held.target;
    const unsigned step=hz/4;
    const int key=int(held.key);
    if (key<1 || key>125) return; // fixture needs two upward and one downward step
    BankStem stem=source;
    stem.notes={held};
    stem.bends={{at+step/2,.5f},{at+step*2,-.25f}};
    for (int delta:{2,-1}) {
        auto n=stem.notes.back();
        ++n.id;
        n.continuation=true;
        n.target=n.off;
        n.off+=step;
        n.key=unsigned(key+delta);
        stem.notes.push_back(n);
    }
    FormantEnsemble pair;
    assert(pair.prepareVoices(hz,{stem}).ok());
    // Independent oracle: one uninterrupted sample with the composed host
    // curve. Neither intermediate key has a registered packet in this test.
    const auto end=at+step*3;
    auto gate=source.entries.front().sample->note(held.id,1,held.velocity,at,end);
    VocalBendPoint curve[]={{at+step/2,.5f},{at+step,2.5f},{at+step*2,-1.25f}};
    VocalPhrase ref;
    assert(ref.prepare(hz,&gate,1,curve,3));
    const auto first=ref.frame();
    const auto size=unsigned(end-first)+step;
    std::vector<float> expected(size),out(size);
    assert(first==pair.frame() && ref.render(expected.data(),size));
    for (unsigned i=0;i<size;i+=257)
        assert(pair.render(out.data()+i,size-i,size-i,std::min(257u,size-i)));
    assert(expected==out);
    for (int j=0;j<8;++j) {
        auto bad=stem;
        auto& n=bad.notes[1];
        if (j==0) bad.notes.front().continuation=true;
        if (j==1) ++n.target;
        if (j==2) n.unit.id="other";
        if (j==3) n.unit.lyric.text="changed";
        if (j==4) n.velocity=128;
        if (j==5) bad.notes.back().id=n.id;
        if (j==6) n.key=unsigned(key<100?key+25:key-25);
        if (j==7) bad.bends={{at+step,23.f}};
        const auto pos=pair.frame();
        const auto error=pair.prepareVoices(hz,{bad});
        assert(!error.ok() && error.stemId=="lead" && pair.frame()==pos);
        assert(j==7 || error.detail.noteId==bad.notes[j==0?0:j==5?2:1].id);
    }
    assert(pair.seek(at+step*2-80) && pair.render(out.data(),512,512,512));
    assert(std::equal(out.begin(),out.begin()+512,expected.begin()+(at+step*2-80-first)));

    // A stale ID or a different key must not attenuate the current note.
    // CC11 and a simultaneous note ramp combine multiplicatively.
    VocalPlayer direct;
    assert(direct.reset(hz));
    auto on=gate.on;
    on.value=1;
    const unsigned tick=step/2;
    VocalEvent level{tick,1,VocalAction::noteLevel,key,.5f,{},0,on.noteId};
    auto stale=level;
    ++stale.noteId;
    stale.value=.1f;
    auto wrong=level;
    ++wrong.key;
    wrong.value=.2f;
    const VocalEvent events[]={on,{tick,1,VocalAction::expression,0,.5f},level,stale,wrong};
    std::vector<float> plain(step),scaled(step);
    assert(direct.process(plain.data(),step,&on,1));
    assert(direct.reset(hz));
    for (int j=0;j<3;++j) {
        auto bad=level;
        if (j==0) bad.noteId=-1;
        if (j==1) bad.value=1.01f;
        if (j==2) bad.value=-.1f;
        assert(!direct.process(scaled.data(),step,&bad,1));
    }
    assert(direct.process(scaled.data(),step,events,5));
    for (unsigned i=0;i<step;++i) {
        const auto ratio=1-.5*std::clamp((double(i)+1-tick)/((3*hz+500)/1000),0.,1.);
        assert(std::abs(scaled[i]-plain[i]*ratio*ratio)<.00001);
    }

    auto varying=stem;
    varying.notes[1].velocity=32;
    varying.notes[2].velocity=127;
    const unsigned ramp=(3*hz+500)/1000;
    const auto change=unsigned(at+step-first);
    assert(pair.prepareVoices(hz,{varying}).ok());
    for (unsigned i=0;i<size;i+=257)
        assert(pair.render(out.data()+i,size-i,size-i,std::min(257u,size-i)));
    // Reference is the unmodified continuous take with an independent linear
    // amplitude envelope. Ignore the final stop ramp's held residual.
    double peakError=0,peakChange=0;
    for (unsigned i=0;i<unsigned(end-first);++i) {
        const auto fraction=[&](unsigned start) {
            return std::clamp((double(i)+1-start)/ramp,0.,1.);
        };
        const double ratio=1-.68*fraction(change)+.95*fraction(change+step);
        peakError=std::max(peakError,std::abs(out[i]-expected[i]*ratio));
        peakChange=std::max(peakChange,std::abs(double(out[i]-expected[i])));
    }
    assert(peakError<.00001 && peakChange>.001);
    std::vector<float> slice(512);
    for (unsigned i:{change,change+step}) {
        const auto offset=i+ramp/2;
        assert(pair.seek(first+offset) && pair.render(slice.data(),512,512,512));
        assert(std::equal(slice.begin(),slice.end(),out.begin()+offset));
    }
    // Two velocity targets within one ramp: resume from the current gain.
    auto rapid=varying;
    rapid.notes[1].off=rapid.notes[2].target=at+step+ramp/2;
    rapid.notes[2].key=rapid.notes[1].key;
    rapid.bends.clear();
    auto flat=rapid;
    for (auto& n:flat.notes) n.velocity=100;
    std::vector<float> baseline(size);
    assert(pair.prepareVoices(hz,{flat}).ok() && pair.render(baseline.data(),size,size,size));
    assert(pair.prepareVoices(hz,{rapid}).ok() && pair.render(out.data(),size,size,size));
    const unsigned cut=ramp/2;
    const double mid=1-.68*cut/ramp;
    for (unsigned i=0;i<ramp;++i) {
        const auto pos=change+cut+i;
        assert(std::abs(out[pos]-baseline[pos]*(mid+(1.27-mid)*(i+1)/ramp))<.00001);
    }
    std::cout<<"PASS held dynamics "<<hz<<" Hz, 100/32/127, peak error "<<peakError<<"\n";

    for (unsigned gap:{0u,step}) {
        auto next=held;
        next.id=3;
        next.target=end+gap;
        next.off=next.target+step;
        auto joined=stem;
        joined.notes.push_back(next);
        assert(pair.prepareVoices(hz,{joined}).ok());
        auto second=source.entries.front().sample->note(3,1,next.velocity,next.target,next.off);
        VocalPlayer planner;
        std::uint64_t attack=0;
        assert(planner.reset(hz) && planner.planBentAttack(attack,second.on,second.sourceVowel,
                second.target,0,stem.bends.data(),stem.bends.size()));
        VocalSyllable gates[]={gate,second};
        VocalBendPoint shifts[]={{at+step,2.f},{at+step*2,-1.f},{attack,0.f}};
        assert(ref.prepareWithPitchOffsets(hz,gates,2,stem.bends.data(),2,shifts,3));
        const auto len=unsigned(next.off-first);
        out.resize(len);
        expected.resize(len);
        assert(ref.render(expected.data(),len) && pair.render(out.data(),len,len,len));
        assert(expected==out);
        varying.notes.resize(3);
        varying.notes.push_back(next);
        assert(pair.prepareVoices(hz,{varying}).ok() && pair.render(out.data(),len,len,len));
        // After the pickup overlap, the new note has its own velocity.
        const auto clean=unsigned(next.target-first)+ramp;
        assert(std::equal(out.begin()+clean,out.end(),expected.begin()+clean));
    }
    std::cout<<"PASS held bank "<<hz<<" Hz, curve, seek, pickup, rest, 8 rejects\n";
}

static void checkCurves(unsigned hz,const BankStem& lead,const FormantStem& chorus,
                        const std::vector<float>& dry) {
    const auto base=chorus.notes.front().target;
    const auto n=unsigned(dry.size()/2);
    const unsigned a=hz/4+hz/8,b=a+257,c=b+113,d=c+257;
    assert(d<n);
    FormantEnsemble pair,initial;
    assert(pair.prepareVoices(hz,{lead,chorus}).ok());
    assert(initial.prepareVoices(hz,{lead,chorus}).ok());
    assert(pair.setGainCurve(lead.id,{{base+a,1},{base+b,0},{base+c,0},{base+d,1}}).ok());
    assert(pair.setGainCurve(chorus.id,{{base+a,.25f},{base+d,.75f}}).ok());
    using Error=EnsembleDiagnostic::Issue;
    assert(pair.setGainCurve("unknown",{}).issue==Error::invalidId);
    for (int j=0;j<6;++j) {
        std::vector<StemGainPoint> bad{{base,0},{base+1,1}};
        if (j==0) bad[0].gain=-.01f;
        if (j==1) bad[0].gain=1.01f;
        if (j==2) bad[0].gain=std::numeric_limits<float>::quiet_NaN();
        if (j==3) bad[0].frame=base+1;
        if (j==4) bad[0].frame=base+2;
        if (j==5) {
            bad.resize(2049);
            for (unsigned i=0;i<bad.size();++i) bad[i]={base+i,1};
        }
        auto failure=pair.setGainCurve(lead.id,bad);
        assert(failure.issue==Error::invalidGainCurve && failure.stemId==lead.id);
    }
    assert(pair.frame()==base);
    auto reference=dry;
    for (unsigned i=0;i<n;++i) {
        const float weight=i<a || i>=d ? 1.f : i<b ? float(b-i)/257 : i<c ? 0.f : float(i-c)/257;
        reference[i]*=weight;
        reference[n+i]*=float(.25+.5*std::clamp((double(i)-a)/(d-a),0.,1.));
    }
    std::vector<float> out(2*n);
    for (unsigned i=0;i<n;i+=257)
        assert(pair.render(out.data()+i,out.size()-i,n,std::min(257u,n-i)));
    assert(out==reference);
    assert(pair.renderRange(base+a+37,out.data(),out.size(),n,512));
    assert(pair.frame()==base+n);
    for (unsigned i:{0u,n})
        assert(std::equal(out.begin()+i,out.begin()+i+512,reference.begin()+i+a+37));
    assert(initial.setGainCurve(lead.id,{{base,0}}).ok());
    assert(initial.renderRange(base,out.data(),out.size(),n,n));
    assert(std::all_of(out.begin(),out.begin()+n,[](float v){return v==0;}));
    assert(initial.setGainCurve(lead.id,{}).ok());
    assert(initial.renderRange(base,out.data(),out.size(),n,n) && out==dry);
    FormantTransport live(std::move(initial));
    const unsigned start=a+72,span=d-36-start;
    assert(live.publish(std::move(pair),2,base+start,
           FormantTransport::Loop{base+start,base+start+span})==FormantTransport::Queue::accepted);
    assert(live.renderAt(2,base+start,out.data(),out.size(),n,1291));
    for (unsigned i:{0u,n}) for (unsigned j=0;j<1291;++j)
        assert(out[i+j]==reference[i+start+j%span]);
    using T=FormantTransport;
    using E=T::Expression;
    assert(live.collect()==T::Result::applied);
    const unsigned ramp=(3*hz+500)/1000;
    const unsigned origin=unsigned(std::max_element(dry.begin()+a,dry.begin()+a+hz/16,
        [](float x,float y){return std::abs(x)<std::abs(y);})-dry.begin());
    assert(std::abs(dry[origin])>.00001f);
    std::uint64_t id=2;
    const unsigned length=4*ramp+17;
    std::vector<float> whole(2*length),blocks(2*length);
    for (unsigned period:{1u,7u,113u}) {
        for (unsigned block:{length,37u}) {
            FormantEnsemble next;
            assert(next.prepareVoices(hz,{lead,chorus}).ok());
            assert(next.setGainCurve(lead.id,{{base+origin,.5f},{base+origin+period,1}}).ok());
            ++id;
            const auto at=base+origin;
            const T::Loop loop{at,at+period};
            for (auto bad:std::vector<std::vector<float>>{{1},{1,1,1},{1,-.1f},{1,1.1f},
                        {std::numeric_limits<float>::quiet_NaN(),0}}) {
                assert(live.publishWithLevels(std::move(next),id,at,loop,bad)==T::Queue::invalidLevels);
                assert(next.stems()==2);
            }
            assert(live.publishWithLevels(std::move(next),id,at,loop,{0,.75f})==T::Queue::accepted);
            const E events[]={{3,0,1},{3,1,.25f},{2*ramp,0,0},{length-2,1,1}};
            auto& audio=block==length?whole:blocks;
            std::fill(audio.begin(),audio.end(),-2.f);
            const auto prior=live.frame();
            const E invalid{0,2,.5f};
            assert(!live.renderAtWithExpression(id,at,audio.data(),audio.size(),length,block,&invalid,1));
            assert(live.frame()==prior && live.collect()==T::Result::pending && audio[0]==-2.f);
            for (unsigned pos=0;pos<length;pos+=block) {
                const unsigned take=std::min(block,length-pos);
                E local[4]{};
                unsigned count=0;
                for (auto event:events) if (event.offset>=pos && event.offset<pos+take) {
                    event.offset-=pos;
                    local[count++]=event;
                }
                auto* dst=audio.data()+pos;
                if (count) assert(live.renderAtWithExpression(id,at+pos%period,dst,audio.size()-pos,
                                                              length,take,local,count));
                else assert(live.renderAt(id,at+pos%period,dst,audio.size()-pos,length,take));
                assert(live.frame()==at+(pos+take)%period);
            }
            assert(live.collect()==T::Result::applied);
            for (unsigned j=0;j<length;++j) {
                const auto t=[&](unsigned when){return std::clamp((double(j)+1-when)/ramp,0.,1.);};
                const unsigned k=j%period;
                const double gain=(.5+.5*k/period)*(t(3)-t(2*ramp));
                assert(std::abs(audio[j]-dry[origin+k]*gain)<1e-6);
                assert(std::abs(audio[length+j]-dry[n+origin+k]*(.75-.5*t(3)+.75*t(length-2)))<1e-6);
            }
        }
        assert(whole==blocks);
    }
    // A pending ramp on plane 1 and a muted plane 0 must not leak into
    // the new non-looping run. A stale event cannot claim its ticket.
    FormantEnsemble fresh;
    assert(fresh.prepareVoices(hz,{lead,chorus}).ok());
    assert(live.publish(std::move(fresh),id+1,base+origin)==T::Queue::accepted);
    const E stale{0,0,0};
    assert(live.renderAt(id+1,base+origin,out.data(),out.size(),n,64));
    assert(!live.renderAtWithExpression(id,live.frame(),out.data(),out.size(),n,512,&stale,1));
    assert(live.renderAt(id+1,base+origin+64,out.data()+64,out.size()-64,n,448));
    for (unsigned plane:{0u,n})
        assert(std::equal(out.begin()+plane,out.begin()+plane+512,dry.begin()+plane+origin));
    std::cout<<"PASS transport expression "<<hz<<" Hz, loops 1/7/113, 37-frame parity, seek reset\n";
    std::cout<<"PASS stem curves "<<hz<<" Hz, range, loop, mute, 7 rejects\n";
}

static void checkLiveExpression(unsigned hz,const BankStem& lead,const FormantStem& chorus) {
    using Live=FormantHandoff;
    using E=Live::Expression;
    auto old=chorus;
    old.id=lead.id;
    const auto base=chorus.notes.front().target;
    const unsigned cut=hz/4,ramp=(3*hz+500)/1000,n=cut+4*ramp;
    const unsigned first=cut-ramp/2,second=cut+ramp/4,last=cut+2*ramp;
    const E events[]={{first,0,0},{second,1,.5f},{second,0,.75f},{last,0,0}};
    std::vector<float> dry(2*n),wet(2*n),split(2*n);
    for (int pass=0;pass<3;++pass) {
        FormantEnsemble a,b;
        assert(a.prepare(hz,{old,chorus}).ok() && b.prepareVoices(hz,{lead,chorus}).ok());
        assert(a.setGainCurve(lead.id,{{base,.9f},{base+cut,.6f}}).ok());
        assert(b.setGainCurve(lead.id,{{base+cut,.8f},{base+n,.4f}}).ok());
        Live live(std::move(a));
        assert(live.publish(std::move(b),1,base+cut)==Live::Queue::accepted);
        if (!pass) {
            assert(live.render(dry.data(),dry.size(),n,n));
        } else if (pass==1) {
            std::fill(wet.begin(),wet.end(),-2.f);
            for (int j=0;j<8;++j) {
                E bad[]={{first,0,.25f},{second,0,.7f}};
                if (j==0) bad[1].plane=2;
                if (j==1) bad[1].offset=n;
                if (j==2) bad[1].offset=first-1;
                if (j==3) bad[1].offset=first;
                if (j==4) bad[1].gain=std::numeric_limits<float>::quiet_NaN();
                if (j==5) bad[1].gain=1.1f;
                assert(!live.renderWithExpression(wet.data(),wet.size(),n,n,
                                                  j==6?nullptr:bad,j==7?2049:2));
                assert(live.frame()==base && live.status()==Live::Phase::queued);
            }
            assert(std::all_of(wet.begin(),wet.end(),[](float x){return x==-2.f;}));
            assert(live.renderWithExpression(wet.data(),wet.size(),n,n,events,4));
        } else {
            for (unsigned pos=0;pos<n;) {
                const unsigned block=std::min(113u,n-pos);
                E local[4]{};
                unsigned count=0;
                for (auto e:events) if (e.offset>=pos && e.offset<pos+block) {
                    e.offset-=pos;
                    local[count++]=e;
                }
                auto* out=split.data()+pos;
                if (count) assert(live.renderWithExpression(out,split.size()-pos,n,block,local,count));
                else assert(live.render(out,split.size()-pos,n,block));
                pos+=block;
            }
        }
        assert(live.collect()==Live::Phase::applied);
    }
    assert(split==wet);
    const double mid=1.-double(second-first)/ramp;
    double error=0;
    for (unsigned i=0;i<n;++i) {
        const auto t=[&](unsigned when){return std::clamp((double(i)+1-when)/ramp,0.,1.);};
        const auto gain=i<second ? 1-t(first) : mid+(.75-mid)*t(second)-.75*t(last);
        error=std::max(error,std::abs(dry[i]*gain-wet[i]));
        error=std::max(error,std::abs(dry[n+i]*(1-.5*t(second))-wet[n+i]));
    }
    assert(error<1e-6 && std::any_of(dry.begin()+last+ramp,dry.begin()+n,
                                    [](float x){return std::abs(x)>.00001f;}));
    assert(std::all_of(wet.begin()+last+ramp,wet.begin()+n,[](float x){return x==0;}));
    std::cout<<"PASS live expression "<<hz<<" Hz, switch, 113 frames, 8 rejects, error "<<error<<"\n";
}

static void checkLoopSwitch(unsigned hz,const BankStem& lead,const FormantStem& chorus) {
    using T=FormantTransport;
    auto old=chorus;
    old.id=lead.id;
    const auto begin=chorus.notes.front().target+3*hz/8;
    const unsigned period=113,pre=71,ramp=(3*hz+500)/1000,fade=(5*hz+500)/1000,n=fade+257;
    const T::Loop loop{begin,begin+period};
    std::vector<float> a(2*period),b(2*period),whole(2*n),split(2*n);
    for (unsigned block:{n,37u}) {
        FormantEnsemble init,prior,next;
        assert(init.prepare(hz,{old,chorus}).ok() && prior.prepare(hz,{old,chorus}).ok());
        assert(next.prepareVoices(hz,{lead,chorus}).ok());
        assert(prior.setGainCurve(lead.id,{{begin,.9f},{begin+period,.2f}}).ok());
        assert(next.setGainCurve(lead.id,{{begin,.5f},{begin+period,1}}).ok());
        assert(prior.renderRange(begin,a.data(),a.size(),period,period));
        assert(next.renderRange(begin,b.data(),b.size(),period,period));
        assert(!std::equal(a.begin(),a.begin()+period,b.begin()));
        T live(std::move(init));
        assert(live.publishWithLevels(std::move(prior),2,begin,loop,{1,.75f})==T::Queue::accepted);
        auto& out=block==n?whole:split;
        const T::Expression before{pre-17,0,.25f};
        assert(live.renderAtWithExpression(2,begin,out.data(),out.size(),n,pre,&before,1));
        assert(live.collect()==T::Result::applied);
        assert(live.publishSwitch(std::move(next),3,begin+pre)==T::Queue::accepted);
        const unsigned change=ramp+3;
        for (unsigned pos=0;pos<n;pos+=block) {
            const auto take=std::min(n-pos,block);
            const bool send=pos<=change && change<pos+take;
            const T::Expression event{send?change-pos:0,0,1};
            assert(live.renderAtWithExpression(3,begin+(pre+pos)%period,out.data()+pos,
                    out.size()-pos,n,take,&event,send?1:0));
            assert(live.frame()==begin+(pre+pos+take)%period);
            if (pos+take<fade) {
                assert(live.collect()==T::Result::pending && !live.cancel(3));
                assert(live.publishSwitch(std::move(next),4,live.frame())==T::Queue::busy);
            }
        }
        assert(live.collect()==T::Result::applied);
        for (unsigned i=0;i<n;++i) {
            const auto k=(pre+i)%period;
            const double t=std::min(1.,double(i)/(fade-1)),w=t*t*(3-2*t);
            const double gain=1-.75*std::min(1.,double(i+18)/ramp)
                               +.75*std::clamp((double(i)+1-change)/ramp,0.,1.);
            assert(std::abs(out[i]-((1-w)*a[k]+w*b[k])*gain)<1e-6);
            assert(out[n+i]==a[period+k]*.75f);
        }
        // A switch is not a seek. Reject a candidate at a different cursor.
        FormantEnsemble wrong,again,fresh;
        assert(wrong.prepare(hz,{old,chorus}).ok());
        const auto other=begin+(live.frame()-begin+1)%period;
        assert(live.publishSwitch(std::move(wrong),4,other)==T::Queue::accepted);
        float x[2]{-2,-2};
        assert(!live.renderAt(4,other,x,2,1,1) && x[0]==-2 && live.collect()==T::Result::missed);
        assert(again.prepare(hz,{old,chorus}).ok());
        assert(live.publishSwitch(std::move(again),5,live.frame())==T::Queue::accepted);
        assert(live.renderAt(5,live.frame(),x,2,1,1));
        assert(!live.renderAt(6,begin,x,2,1,1) && live.collect()==T::Result::applied);
        assert(fresh.prepare(hz,{old,chorus}).ok());
        assert(live.publish(std::move(fresh),6,begin)==T::Queue::accepted);
        assert(live.renderAt(6,begin,x,2,1,1) && x[1]==a[period]);
    }
    assert(whole==split);
    std::cout<<"PASS transport loop switch "<<hz<<" Hz, 113 loop, 37 split, ramp, miss, seek\n";
}

static int ensemble() {
    int count;
    if (!(std::cin>>count) || count<1 || count>128) return 2;
    std::string line;
    std::getline(std::cin,line);
    std::vector<BankEntry> entries;
    std::vector<std::string> kana;
    for (int i=0;i<count;++i) {
        std::getline(std::cin,line);
        std::istringstream row(line);
        unsigned key,vowel,end,pre,cross;
        std::string symbol;
        if (!(row>>key>>vowel>>end>>pre>>cross>>symbol) || end>192000) return 2;
        kana.push_back(symbol);
        std::vector<std::string> ipa;
        while (row>>symbol) ipa.push_back(symbol);
        std::vector<unsigned char> packet(24+2*end);
        if (!std::cin.read(reinterpret_cast<char*>(packet.data()),packet.size())) return 2;
        entries.push_back({"local","1","ja",ipa,BankNote::prepare(std::move(packet),key,vowel,end,pre,cross)});
    }
    FormantBank spec{"demo","1","vowels","1",{{"a",{770,1230,2650}},{"i",{300,2250,3050}},
                     {"u",{330,860,2300}},{"e",{490,1960,2800}},{"o",{500,940,2490}}},.94,1.23};
    std::shared_ptr<const FormantInstrument> voice=FormantInstrument::prepare(spec);
    for (unsigned hz:{44100,48000,96000}) {
        const auto base=(1ULL<<54)+17;
        const unsigned step=hz/4,n=step*(count+1);
        BankStem lead{"lead","local","1",1,{},entries};
        std::vector<VocalSyllable> gates;
        for (int i=0;i<count;++i) {
            auto at=base+step*(i+1);
            auto sample=entries[i].sample;
            lead.notes.push_back({i,unsigned(sample->key()),100,at,at+step,{std::to_string(i),{kana[i]}}});
            gates.push_back(sample->note(i,1,100,at,at+step));
        }
        checkContinuation(hz,lead);
        FormantStem chorus{"chorus",voice,1,{{1,57,90,base,base+n}},std::string("\xe3\x81\x82")};
        FormantEnsemble pair,solo;
        assert(pair.prepareVoices(hz,{lead,chorus}).ok());
        assert(pair.singerId(0)=="local" && pair.singerVersion(0)=="1" && pair.singerId(1)=="demo");
        assert(solo.prepare(hz,{chorus}).ok());
        VocalPhrase lane;
        assert(lane.prepare(hz,gates.data(),gates.size()) && lane.seek(base));
        std::vector<float> ref(2*n),out(2*n);
        assert(lane.render(ref.data(),n) && solo.render(ref.data()+n,n,n,n));
        checkCurves(hz,lead,chorus,ref);
        checkLiveExpression(hz,lead,chorus);
        checkLoopSwitch(hz,lead,chorus);
        assert(pair.frame()==base);
        auto manual=lead;
        for (int i=0;i<count;++i)
            manual.notes[i].unit.lyric={"display","ignored","ja","ipa",entries[i].ipa};
        FormantEnsemble explicitPair;
        assert(explicitPair.prepareVoices(hz,{manual,chorus}).ok());
        assert(explicitPair.render(out.data(),out.size(),n,n) && out==ref);
        manual.notes.front().unit.lyric.language.clear();
        auto invalid=explicitPair.prepareVoices(hz,{manual,chorus});
        assert(invalid.detail.lyricIssue==LyricIssue::unsupportedLanguage);
        for (int j=0;j<6;++j) {
            auto bad=lead;
            if (j==0) bad.singer="absent";
            if (j==1) bad.version="2";
            if (j==2) bad.entries.front().language="en";
            if (j==3) bad.notes.front().key=0;
            if (j==4) bad.entries.push_back(entries.front());
            if (j==5) bad.notes.front().off=base;
            auto error=pair.prepareVoices(hz,{bad,chorus});
            using Issue=EnsembleDiagnostic::Issue;
            assert(error.issue==(j==5?Issue::phrase:j==4?Issue::ambiguousSample:Issue::missingSample));
            assert(error.stemId=="lead" && error.detail.noteId==0 && error.detail.unitId=="0");
        }
        for (unsigned i=0;i<n;i+=257)
            assert(pair.render(out.data()+i,out.size()-i,n,std::min(257u,n-i)));
        assert(ref==out);
        assert(pair.renderRange(base+step-200,out.data(),out.size(),n,512));
        for (unsigned i:{0u,n}) assert(std::equal(out.begin()+i,out.begin()+i+512,ref.begin()+i+step-200));
        auto old=chorus;
        old.id="lead";
        FormantEnsemble initial;
        assert(initial.prepare(hz,{old,chorus}).ok());
        FormantHandoff live(std::move(initial));
        assert(live.publish(std::move(pair),1,base+step)==FormantHandoff::Queue::accepted);
        assert(live.render(out.data(),out.size(),n,n));
        assert(live.collect()==FormantHandoff::Phase::applied);
        assert(std::equal(out.begin()+step+hz/100,out.end(),ref.begin()+step+hz/100));
        std::cout<<"PASS bank+formant "<<hz<<" Hz "<<count<<" gates, range, switch, 6 rejects\n";
    }
    return 0;
}

int main(int argc,char** argv) {
#ifdef _WIN32
    _setmode(_fileno(stdin),_O_BINARY);
#endif
    if (argc==2 && std::string_view(argv[1])=="--ensemble") return ensemble();
    if (argc==5 && std::string_view(argv[1])=="--transpose") {
#ifdef _WIN32
        _setmode(_fileno(stdout),_O_BINARY);
#endif
        std::vector<unsigned char> source(24+2*192000);
        std::cin.read(reinterpret_cast<char*>(source.data()),source.size());
        source.resize(std::cin.gcount());
        if (std::cin.peek()!=EOF) return 2;
        try {
            const auto output=ostf::singing::transposeRecordedVowel(
                source,std::stod(argv[2]),std::stoul(argv[3]),std::stoi(argv[4]));
            std::cout.write(reinterpret_cast<const char*>(output.data()),output.size());
            return std::cout ? 0 : 1;
        } catch (const std::invalid_argument& e) {
            std::cerr<<e.what()<<"\n";
            return 2;
        }
    }
    if (argc!=6) return 2;
    const int key=std::stoi(argv[1]);
    const unsigned vowel=std::stoul(argv[2]),end=std::stoul(argv[3]);
    const unsigned pre=std::stoul(argv[4]),cross=std::stoul(argv[5]);
    std::vector<unsigned char> data(24+2*192000);
    std::cin.read(reinterpret_cast<char*>(data.data()),data.size());
    data.resize(std::cin.gcount());
    if (std::cin.peek()!=EOF) return 2;
    try {
        for (int i=0;i<3;++i) {
            try {
                auto bad=BankNote::prepare(data,key,vowel,end+(i==0),i==1?vowel+1:pre,i==2?pre+1:cross);
                assert(false);
            } catch (const std::invalid_argument&) {}
        }
        auto prepared=BankNote::prepare(std::move(data),key,vowel,end,pre,cross);
        for (unsigned hz:{44100,48000,96000}) {
            VocalSyllable gates[]={prepared->note(1,1,100,hz/4,hz),
                                   prepared->note(2,1,100,hz,hz*2)};
            VocalPhrase phrase;
            assert(phrase.prepare(hz,gates,2));
            const auto first=phrase.frame();
            assert(std::abs(double(hz/4-first)-double(pre)*hz/48000)<=.5);
            std::vector<float> full(2*hz),split(2*hz);
            assert(phrase.render(full.data(),2*hz));
            assert(std::any_of(full.begin()+hz/2,full.begin()+hz*3/4,
                               [](float x){return std::abs(x)>.001f;}));
            assert(phrase.seek(first));
            for (unsigned i=0;i<2*hz;i+=257)
                assert(phrase.render(split.data()+i,std::min(257u,2*hz-i)));
            assert(full==split);
            assert(phrase.seek(hz) && phrase.render(split.data(),512));
            assert(std::equal(split.begin(),split.begin()+512,full.begin()+hz-first));
        }
    } catch (const std::invalid_argument& error) {
        std::cerr<<error.what()<<"\n";
        return 3;
    }
}
