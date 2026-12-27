// SPDX-License-Identifier: MIT
#include "recorded_ensemble.hpp"
#include "formant_transport.hpp"
#include "formant_handoff.hpp"
#include <cassert>
#include <fstream>
#include <iostream>
#include <iterator>

using namespace ostf_example;
using Host=RecordedHost<2>;
using Pair=std::array<RecordedInput,2>;
using Bytes=ostf::ByteSequence::Bytes;

// Test only: replay the original byte snapshots from a private fixture folder.
static Bytes read(const std::string& name) {
    std::ifstream file(name,std::ios::binary);
    assert(file);
    return Bytes(std::istreambuf_iterator<char>(file),{});
}
static Pair load(const std::string& prefix) {
    Pair inputs{};
    for (unsigned i=0;i<2;++i) {
        const auto path=prefix+std::to_string(i);
        const auto line=read(path+".json");
        inputs[i]={i ? "voice.lower":"voice.lead",read(path+".map"),
                   std::string(line.begin(),line.end()),read(path+".pcm"),i ? .25f:.5f};
    }
    return inputs;
}
static void checkMixed(const Bytes& score,const Pair& inputs,unsigned hz) {
    using Mixed=RecordedEnsemble;
    using Issue=EnsembleDiagnostic::Issue;
    const FormantBank bank{"demo","1","vowels","1",{
        {"a",{770,1230,2650}},{"i",{300,2250,3050}},{"u",{330,860,2300}},
        {"e",{490,1960,2800}},{"o",{500,940,2490}}},.94,1.23};
    auto recording=inputs[0];
    recording.gain=1.f;
    const auto sample=VocalSample::prepare(recording.packet.data(),recording.packet.size(),60,true);
    const auto begin=std::uint64_t(std::nearbyint(double(sample.origin)*hz/48000));
    const auto end=std::uint64_t(std::nearbyint(double(sample.origin+sample.frames)*hz/48000));
    const auto length=unsigned(end-begin);
    assert(length>hz/4);
    FormantStem synth{inputs[1].voice,FormantInstrument::prepare(bank),1,
                      {{1,57,100,begin,begin+hz/4}},std::string("\xe3\x81\x82")};
    FormantEnsemble group;
    std::vector<Mixed::Stem> temp{recording,synth};
    assert(Mixed::prepare(group,hz,score,temp).ok());
    temp.clear();
    assert(group.startFrame()==begin && group.stemId(0)==recording.voice &&
           !group.bank(0) && group.bank(1)->singer=="demo");
    const unsigned stride=length+29;
    std::vector<float> full(2*stride),out(2*stride),solo(stride);
    assert(group.render(full.data(),full.size(),stride,stride));
    FormantPhrase lane;
    assert(lane.prepareKana(synth.bank,hz,1,synth.notes,std::get<std::string>(synth.lyrics)).ok());
    assert(lane.render(solo.data(),stride) && std::equal(solo.begin(),solo.end(),full.begin()+stride));
    for (unsigned i=0;i<length;++i) {
        if (hz==48000) {
            const auto* bytes=recording.packet.data()+24+2*i;
            const int word=bytes[0]+256*bytes[1];
            assert(full[i]*32768==(word>=32768 ? word-65536 : word));
        } else {
            assert(full[i]==sample.at(double(i)*48000/hz));
        }
    }
    assert(std::all_of(full.begin()+length,full.begin()+stride,[](float x){return x==0;}));
    assert(std::any_of(full.begin(),full.begin()+length,[](float x){return x!=0;}));
    assert(group.seek(begin));
    for (unsigned pos=0;pos<stride;pos+=257)
        assert(group.render(out.data()+pos,out.size()-pos,stride,std::min(257u,stride-pos)));
    assert(out==full);
    if (begin>=10) {
        assert(group.renderRange(begin-10,out.data(),out.size(),stride,100));
        assert(std::all_of(out.begin(),out.begin()+10,[](float x){return x==0;}));
        assert(std::equal(out.begin()+10,out.begin()+100,full.begin()));
    }
    const auto pos=begin+hz/10;
    assert(group.seek(pos));
    for (int i=0;i<6;++i) {
        auto bad=recording;
        if (i==0) bad.packet.clear();
        if (i==1) bad.packet.back()^=1;
        if (i==2) bad.mapping.push_back(32);
        if (i==3) bad.receipt=inputs[1].receipt;
        if (i==4) bad.gain=1.1f;
        auto source=score;
        if (i==5) source.push_back(32);
        const auto failure=Mixed::prepare(group,hz,source,{synth,bad});
        assert(failure.issue==Issue::invalidRecording && failure.stemId==recording.voice);
    }
    assert(Mixed::prepare(group,hz,score,{recording,recording}).issue==Issue::duplicateId);
    assert(group.frame()==pos && group.render(out.data(),out.size(),stride,512));
    for (unsigned j=0;j<2;++j)
        assert(std::equal(out.begin()+j*stride,out.begin()+j*stride+512,full.begin()+j*stride+hz/10));

    FormantEnsemble saved;
    assert(Mixed::prepare(saved,hz,score,{inputs[0],inputs[1]}).ok());
    FormantTransport stream(std::move(saved));
    const FormantTransport::Loop loop{pos,pos+313};
    assert(stream.publish(std::move(group),2,pos+300,loop)==FormantTransport::Queue::accepted);
    assert(stream.renderAt(2,pos+300,out.data(),out.size(),stride,1024));
    for (unsigned j=0;j<2;++j) for (unsigned i=0;i<1024;++i)
        assert(out[j*stride+i]==full[j*stride+hz/10+(300+i)%313]);
    assert(stream.collect()==FormantTransport::Result::applied);
    // Replace only the lower recorded stem, preserving the entire lead.
    FormantEnsemble old,next;
    assert(Mixed::prepare(old,hz,score,{recording,inputs[1]}).ok());
    assert(Mixed::prepare(next,hz,score,{recording,synth}).ok());
    std::vector<float> prior(2*stride);
    assert(old.renderRange(begin,prior.data(),prior.size(),stride,stride) && old.seek(begin));
    assert(std::equal(prior.begin(),prior.begin()+stride,full.begin()));
    assert(!std::equal(prior.begin()+stride,prior.end(),full.begin()+stride));
    FormantHandoff live(std::move(old));
    assert(live.publish(std::move(next),1,pos)==FormantHandoff::Queue::accepted);
    for (unsigned i=0;i<stride;i+=257)
        assert(live.render(out.data()+i,out.size()-i,stride,std::min(257u,stride-i)));
    assert(live.collect()==FormantHandoff::Phase::applied);
    assert(std::equal(out.begin(),out.begin()+stride,full.begin()));
    const unsigned fade=(5*hz+500)/1000;
    const auto cut=unsigned(pos-begin);
    assert(std::equal(out.begin()+stride,out.begin()+stride+cut,prior.begin()+stride));
    assert(std::equal(out.begin()+stride+cut+fade,out.end(),full.begin()+stride+cut+fade));
    FormantEnsemble automated;
    recording.gain=.5f;
    assert(Mixed::prepare(automated,hz,score,{recording,synth}).ok());
    assert(automated.setGainCurve(recording.voice,{{begin,0.f},{end,1.f}}).ok());
    assert(automated.render(out.data(),out.size(),stride,stride));
    for (unsigned i=0;i<length;++i)
        assert(out[i]==full[i]*.5f*float(double(i)/length));
    assert(std::equal(out.begin()+stride,out.end(),full.begin()+stride));
    std::cout<<"PASS mixed recorded/native "<<hz<<" Hz, "<<length
             <<" frames, seek, loop, seven refusals\n";
}

int main(int argc,char** argv) {
    assert(argc==12);
    const auto before=read("before.ostf"), after=read("score.ostf");
    const auto input=load("old"), changed=load("new");
    auto reject=[&](Pair bad) {
        try { (void)Host::prepare(48000,before,bad); }
        catch (const std::invalid_argument&) { return; }
        assert(false);
    };
    auto bad=input;
    bad[0].packet.back()^=1; reject(bad);
    bad=input; bad[1].mapping.push_back(32); reject(bad);
    bad=input; std::swap(bad[0].packet,bad[1].packet); reject(bad);
    bad=input; std::swap(bad[0].receipt,bad[1].receipt); reject(bad);
    bad=input; bad[1]=bad[0]; reject(bad);
    bad=input; bad[1].voice="other"; reject(bad);
    bad=input; bad[0].receipt+="{}"; reject(bad);
    bad=input; bad[0].packet[16]^=1; reject(bad);
    reject(changed);
    for (int k=3;k<argc;k+=3) {
        const unsigned hz=std::stoul(argv[k]), cut=std::stoul(argv[k+1]), to=std::stoul(argv[k+2]);
        checkMixed(before,input,hz);
        auto temp=input;
        auto old=Host::prepare(hz,before,temp);
        temp={}; // Simulate disposal of the caller's worker buffers.
        auto next=Host::prepare(hz,after,changed);
        assert(old->matches(*next,argv[1],argv[2]));
        assert(!old->matches(*next,argv[2],argv[1]));
        auto swapped=changed;
        std::swap(swapped[0],swapped[1]);
        auto wrongOrder=Host::prepare(hz,after,swapped);
        assert(!old->matches(*wrongOrder,argv[1],argv[2]));
        VocalTransport<2> transport(old->schedule(),1);
        assert(transport.queue(next->schedule(),2,2,hz,cut,to));
        std::vector<float> actual(cut+hz), expected(hz);
        for (unsigned pos=0;pos<actual.size();pos+=257)
            assert(transport.render(actual.data()+pos,std::min(257u,unsigned(actual.size()-pos))));
        assert(transport.frame()==to+hz && !transport.transitioning());
        // Independent reference: directly seek each verified source in a player.
        VocalPlayer ref;
        assert(ref.reset(hz));
        VocalEvent events[4]{};
        for (unsigned i=0;i<2;++i) {
            const auto& in=changed[i];
            auto sample=VocalSample::prepare(in.packet.data(),in.packet.size(),60,true);
            auto onset=std::uint64_t(std::nearbyint(double(sample.origin)*hz/48000));
            events[i]={0,i+1,VocalAction::on,60,in.gain,sample};
            events[i].noteId=0;
            assert(ref.seekPacket(events[i],to-onset));
            const auto end=unsigned(std::nearbyint(double(sample.origin+sample.frames)*hz/48000));
            events[2+i]={end-to,i+1,VocalAction::off,60,0,{},0,0};
        }
        assert(ref.process(expected.data(),hz,events,4));
        const unsigned fade=(15*hz+500)/1000;
        assert(std::equal(expected.begin()+fade,expected.end(),actual.begin()+cut+fade));
        assert(std::any_of(actual.begin(),actual.begin()+cut,[](float x){return x!=0;}));
        assert(std::any_of(actual.begin()+cut+fade,actual.end(),[](float x){return x!=0;}));
        assert(std::all_of(actual.end()-hz/2,actual.end(),[](float x){return x==0;}));
        std::cout<<"PASS C++ recorded binding and playback "<<hz<<" Hz, 257 frames\n";
    }
    std::cout<<"PASS nine native refusals, reversed routing and mismatched score pins\n";
}
