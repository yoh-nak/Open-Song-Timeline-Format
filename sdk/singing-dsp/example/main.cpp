// SPDX-License-Identifier: MIT
#include <ostf/singing.hpp>
#include <ostf/singing/bank_note.hpp>
#include <iostream>
#include <limits>
#include <stdexcept>

using namespace ostf::singing;

static void check(bool ok,int line) {
    if (!ok) throw std::runtime_error("unexpected vocal output at line "+std::to_string(line));
}

#define require(x) check((x),__LINE__)

static void releaseRegionChecks() {
    using P=LiveVocalPart;
    auto cv=std::make_shared<RecordedCVBank>("releases","1");
    std::vector<float> mono(24000);
    unsigned seed=17;
    for (unsigned i=0;i<mono.size();++i) {
        seed=1664525u*seed+1013904223u;
        mono[i]=i<2880?float(int(seed>>24)-128)/512:float(.45*std::sin(6.283185307179586*200*i/48000));
    }
    require(cv->add({"さ",{},"ja"},mono.data(),24000,48000,{0,60,0}).issue==RecordedCVBank::Issue::added);
    P::Singer singer{cv};
    singer.approveMapping=true;
    P::Input in{"",{{"",{},"en","arpabet",{"S"}}},{{"u"}},{{{"u"},{"n"}}},
        {{{"n",0,120},57,.8f}},{{0,120}}};
    P player;
    require(player.prepare(48000,480,in,singer).issue==P::Issue::mapping);
    singer.releases["s"]={"a",120,2400};
    for (unsigned hz:{44100u,48000u,96000u}) {
        require(player.prepare(hz,480,in,singer).issue==P::Issue::ok);
        auto bad=singer;
        bad.releases["s"].end48=9000;
        require(player.prepare(hz,480,in,bad).issue==P::Issue::recording);
        bad.releases["s"]={"i",120,2400};
        require(player.prepare(hz,480,in,bad).issue==P::Issue::recording);
        require(player.keyboard() && player.events().size()==1);
        std::vector<float> out(hz/8);
        require(player.render(out.data(),hz/8,{0,120}));
        require(*std::max_element(out.begin(),out.end())>.001f);
        P::Input cue{"っ さ",{{"っ",{},"ja"},{"さ",{},"ja"}},
            {{"u"},{"v"}},{{{"u"},{"a"}},{{"v"},{"b"}}},
            {{{"a",0,240},60,.7f},{{"b",240,720},60,.8f}},{{0,120}}};
        require(player.prepare(hz,480,cue,singer).issue==P::Issue::ok);
        require(player.events().front().route==P::Route::release);
        require(player.render(out.data(),hz/8,{0,120}));
        require(*std::max_element(out.begin(),out.end())>.001f);
    }
    for (bool body:{false,true}) {
        auto bank=std::make_shared<RecordedCVBank>("nasal","1");
        for (unsigned j=0;j<mono.size();++j)
            mono[j]=float(.4*std::sin(6.283185307179586*(j<3000?200:220)*j/48000));
        for (auto alias:{"ま","な"})
            require(bank->add({alias,{},"ja"},mono.data(),24000,48000,{0,65,0}).issue==RecordedCVBank::Issue::added);
        if (body) require(bank->add({"ん",{},"ja"},mono.data(),24000,48000,{0,65,0}).issue==RecordedCVBank::Issue::added);
        P::Singer voice{bank};
        voice.approveMapping=true;
        voice.releases={{"m",{"a",0,2880}},{"n",{"a",0,2880}}};
        for (auto phone:{"M","N"}) for (int key:{35,57,97}) {
            in.lyrics[0].symbols={phone};
            in.notes[0].key=key;
            require(player.prepare(48000,480,in,voice).issue==P::Issue::ok);
            require(player.events().size()==(body?2u:1u) && player.keyboard());
            auto manual=voice;
            auto& root=manual.releases[phone[0]=='M'?"m":"n"].nasalRoot;
            root=std::numeric_limits<double>::quiet_NaN();
            require(player.prepare(48000,480,in,manual).issue==P::Issue::recording);
            root=69+12*std::log2(200./440.);
            require(player.prepare(48000,480,in,manual).issue==P::Issue::ok);
            std::vector<float> out(6000);
            require(player.render(out.data(),6000,{0,120}));
            require(*std::max_element(out.begin()+3000,out.end())>.001f);
        }
    }
    std::cout<<"PASS CV release region: isolated S, closure, pitched M/N with and without body, rollback\n";
}

static void vowelOnlyEntryChecks() {
    using P=LiveVocalPart;
    auto cv=std::make_shared<RecordedCVBank>("voice","1");
    std::vector<float> mono(12000);
    for (unsigned i=0;i<mono.size();++i) mono[i]=float(.55*std::sin(6.283185307179586*200*i/24000));
    require(cv->add({"あ",{},"ja"},mono.data(),12000,24000,{}).issue==RecordedCVBank::Issue::added);
    auto play=[&](std::string text) {
        P::Input score{text,{{text,{},"ja"}},{{"a"}},{{{"a"},{"1"}}},
                       {{{"1",0,480},69,110.f/127}},{{0,120}}};
        P player;
        require(player.prepare(48000,480,score,{cv}).issue==P::Issue::ok);
        std::vector<float> out(1024);
        require(player.render(out.data(),1024,{0.,120.}));
        return out;
    };
    auto m=play("ま"),a=play("あ");
    float diff=0;
    for(int i=520;i<1024;++i)diff=std::max(diff,std::abs(m[i]-a[i]*i/1200.f));
    require(diff<=.002f && *std::max_element(a.begin(),a.end())>.01f);
    std::cout<<"PASS vowel-only entry diff "<<diff<<" peak "<<*std::max_element(a.begin(),a.end())<<"\n";
}

static void measuredBankChecks() {
    using B=ArpabetBank;
    using I=B::Issue;
    for (unsigned rate:{16000u,24000u,48000u}) {
        B bank("phones","1");
        std::vector<unsigned char> bytes(rate);
        auto tone=[&](unsigned first,double frequency) {
            for (unsigned j=first;j<rate/2;++j) {
                const unsigned value=unsigned(int(16000*std::sin(6.283185307179586*frequency*j/rate)));
                bytes[2*j]=static_cast<unsigned char>(value);
                bytes[2*j+1]=static_cast<unsigned char>(value>>8);
            }
        };
        auto p=bytes.data();
        require(bank.addMeasured("AA",nullptr,rate,rate).issue==I::packet);
        require(bank.addMeasured("AA",p,rate-1,rate).issue==I::packet);
        require(bank.addMeasured("AA",p,rate,44100).issue==I::packet);
        require(bank.addMeasured("AA",p,rate*8+2,rate).issue==I::packet);
        require(bank.addMeasured("K",p,rate,rate).issue==I::packet);
        std::fill(bytes.begin(),bytes.end(),1);
        require(bank.addMeasured("AA",p,rate,rate).issue==I::packet);
        tone(0,222);
        require(bank.addMeasured("?",p,rate,rate).issue==I::symbol);
        require(bank.addMeasured("N",p,rate/10,rate).issue==I::packet);
        auto a=bank.addMeasured("N",p,rate*68/500,rate);
        require(a.issue==I::added && a.root && std::abs(*a.root-69-12*std::log2(222./440))<.01);
        require(a.measured>=2 && a.measured==a.agreeing);
        require(bank.addMeasured("N",p,rate,rate).issue==I::duplicate);
        auto k=bank.addMeasured("K",p,rate,rate);
        require(k.issue==I::added && !k.root && !k.measured);
        tone(rate/5,333);
        auto unstable=bank.addMeasured("AA",p,rate,rate,B::PitchPolicy::quarter);
        require(unstable.issue==I::spectrum);
        tone(rate/5,270);
        auto conflict=bank.addMeasured("AA",p,rate,rate);
        VocalLine::Sound sound;
        require(conflict.issue==I::tuning && conflict.agreeing==3 && conflict.measured==6);
        require(!bank.resolve("AA",sound));
        auto chosen=bank.addMeasured("AA",p,rate,rate,B::PitchPolicy::quarter);
        require(chosen.issue==I::added && chosen.root==conflict.root && chosen.agreeing==3);
        require(bank.resolve("AA",sound));
        LiveFormantVoice v;
        std::vector<float> pcm(9600);
        require(v.reset(48000) && v.startRecorded(60,.8f,sound,9600) && v.render(pcm.data(),9600));
        require(*std::max_element(pcm.begin(),pcm.end())>.001f);
        unsigned state=7;
        for (auto& x:bytes) { state=1664525u*state+1013904223u; x=static_cast<unsigned char>(state>>24); }
        auto noise=bank.addMeasured("M",p,rate,rate,B::PitchPolicy::quarter);
        require(noise.issue==I::tuning && !noise.root && !bank.resolve("M",sound));
    }
    std::cout<<"PASS measured bank: fractional roots, short nasal, conflicting windows and noise\n";
}

static void bankImportChecks() {
    using B=CVBankImport;
    using I=B::Issue;
    using C=RecordedCVBank;
    std::vector<float> mono(12000);
    for (unsigned j=0;j<mono.size();++j)
        mono[j]=float(std::lround(60*std::sin(6.283185307179586*200*j/24000)))/128;
    auto encode=[&](unsigned width,bool floating) {
        const auto bytes=unsigned(mono.size())*width*2;
        std::vector<unsigned char> wav(54+bytes);
        auto put=[&](unsigned i,std::uint32_t x,unsigned n=4) {
            for (unsigned j=0;j<n;++j) wav[i+j]=std::uint8_t(x>>(8*j));
        };
        std::memcpy(wav.data(),"RIFF",4);
        put(4,unsigned(wav.size())-8);
        std::memcpy(wav.data()+8,"WAVEJUNK",8);
        put(16,1);
        std::memcpy(wav.data()+22,"fmt ",4);
        put(26,16);
        put(30,floating?3:1,2);
        put(32,2,2);
        put(34,24000);
        put(38,24000*2*width);
        put(42,2*width,2);
        put(44,8*width,2);
        std::memcpy(wav.data()+46,"data",4);
        put(50,bytes);
        for (unsigned j=0;j<mono.size();++j) {
            std::uint32_t x;
            if (floating) std::memcpy(&x,&mono[j],4);
            else if (width==1) x=unsigned(mono[j]*128+128);
            else x=std::uint32_t(std::int64_t(mono[j]*double(1ULL<<(8*width-1))));
            put(54+2*j*width,x,width);
        }
        return wav;
    };
    C direct("v","1");
    const FormantLyric alias{"か",{},"ja"};
    const auto ref=direct.add(alias,mono.data(),12000,24000,{20,60,-240});
    require(ref.issue==C::Issue::added && ref.first==480 && ref.end==6240);
    const auto clip=direct.exact(alias);
    std::shared_ptr<const C> selected;
    for (unsigned format:{1,2,3,4,5}) {
        auto data=encode(std::min(format,4u),format==5);
        std::vector<B::File> files={{"a.WAV",data.data(),data.size()}};
        auto plain=B::prepare("v","1",files);
        require(plain.issue==I::ready && plain.bank->exact({"あ",{},"ja"}).packet);
        const auto result=B::prepare("v","1",files,"a.WAV=\x82\xa9,20,60,-240,0,0\r\n",B::Encoding::kana932);
        require(result.issue==I::ready && result.rows.size()==1 && result.rows[0].extraFields);
        require(result.rows[0].analysis && result.rows[0].analysis->protected48==ref.protected48);
        selected=result.bank;
        const auto actual=selected->exact(alias);
        require(actual.bytes==clip.bytes && !std::memcmp(actual.packet,clip.packet,clip.bytes));
        require(!selected->exact({"あ",{},"ja"}).packet);
        require(B::prepare("v","1",files,"").issue==I::empty);
        require(B::prepare("v","1",files,"a.WAV=\x82\xa9,20,60,-240").issue==I::encoding);
        require(B::prepare("v","1",files,"a.WAV=\x82,20,60,-240",B::Encoding::kana932).issue==I::encoding);
        const auto bad="\xef\xbb\xbf\r\na.WAV=か,20.0,60,240\n"
                       "a.WAV=ka,0,0,0\n../a.WAV=さ,0,0,0\rb.wav=し,0,0,0\n"
                       "a.WAV=す,NaN,0,0\na.WAV=,0,0\na.WAV=,0,0,0";
        auto strict=B::prepare("v","1",files,bad);
        require(strict.issue==I::rejected && !strict.bank);
        auto part=B::prepare("v","1",files,bad,B::Encoding::utf8,true);
        require(part.issue==I::partial && part.bank->size()==2 && part.rows.size()==7);
        require(part.rows[0].line==2 && part.rows[0].analysis->end==6240);
        require(part.rows[1].analysis->issue==C::Issue::duplicate && part.rows[2].issue==I::name &&
                part.rows[3].issue==I::missing && part.rows[4].issue==I::number &&
                part.rows[5].issue==I::fields && part.rows[6].alias=="a");
        require(B::prepare("v","1",{files[0],files[0]}).issue==I::duplicateFile);
        for (auto offset:{4,16,30,42,50}) {
            const auto saved=data[offset];
            data[offset]=255;
            auto invalid=B::prepare("v","1",files);
            require(invalid.issue==I::rejected && !invalid.bank && invalid.rows.at(0).issue==I::wave);
            data[offset]=saved;
        }
    }
    LiveVocalPart player;
    LiveVocalPart::Input input{"歌",{{"歌","か","ja"}},{{"u"}},{{{"u"},{"n"}}},
        {{{"n",0,480},60,.8f}},{{0,120}}};
    require(player.prepare(48000,480,input,{selected}).issue==LiveVocalPart::Issue::ok);
    selected.reset();
    require(player.keyboard() && player.render(mono.data(),12000,{0,120}));
    require(*std::max_element(mono.begin(),mono.end())>.001f);
    std::cout<<"PASS bank import five WAV layouts, CP932 kana, duplicate, region, errors and playback\n";
}

static void directExpressionChecks() {
    using P=LiveVocalPart;
    using S=LiveVocalScore;
    using K=LiveVocalKeyboard;
    using M=K::Message;
    using G=LiveFormantVoice::Glide;
    using I=P::Issue;
    P::Singer singer;
    singer.fallback={{"a",{780,1200,2600}}};
    for (unsigned hz:{44100u,48000u,96000u}) {
        P::Input score{"",{{"",{},"ja","ipa",{"k","a"}},{"",{},"ja","ipa",{"ɡ","a"}}},
            {{"u"},{"v"}},{{{"u","v"},{"n"}}},
            {{{"n",0,480},60,100/127.f,{0,hz/4,hz/2}}},{{0,120}}};
        auto& d=score.notes[0].delivery;
        d={{.6,0,105},{.7,120,370},{.9},{.5,40,200},25};
        score.articulation={{"u",{G::palatal}},{"v",{G::labial}}};
        P player;
        require(player.prepare(hz,480,score,singer).issue==I::ok);
        auto first=d;
        first.fall={};
        S manual;
        require(manual.prepare(hz,480,{
            {0,240,1,60,100/127.f,{{singer.fallback[0].hz,"k",0,G::palatal}},first},
            {240,480,1,60,100/127.f,{{singer.fallback[0].hz,"ɡ",0,G::labial}},d,true}
        },{},score.tempos).issue==S::Issue::ok);
        std::vector<float> pcm(hz/2),ref(hz/2);
        require(manual.render(ref.data(),hz/2,{0,120}));
        require(player.render(pcm.data(),hz/2,{0,120}) && pcm==ref);
        auto plan=player.keyboard();
        require(plan && plan->size()==1 && plan->front().patch.delivery.elapsedMs==25);
        auto keys=std::make_unique<K>();
        const M start[]={M::bind(1,60,plan->front().patch),M::midi({0x90,60,100})};
        require(keys->reset(hz) && keys->dispatchFrame(start,2).issue==K::Issue::ok);
        for (unsigned i=0;i<pcm.size();i+=257)
            require(keys->render(pcm.data()+i,std::min(257u,unsigned(pcm.size())-i)));
        require(pcm==ref);
        score.gestures={{1,S::Technique::accent,.2,S::Range{48,192}}};
        require(player.prepare(hz,480,score,singer).issue==I::ok);
        auto overridePlan=player.keyboard();
        require(overridePlan && overridePlan->front().patch.delivery.accent.beginMs==50 &&
                overridePlan->front().patch.delivery.accent.endMs==200 &&
                overridePlan->front().patch.delivery.accent.intensity==.2 &&
                overridePlan->front().patch.delivery.vibrato.intensity==.7);
        score.gestures.clear();
        score.articulation.clear();
        score.lyrics[0].symbols={"kʲ","a"};
        score.lyrics[1].symbols={"ɡʷ","a"};
        require(player.prepare(hz,480,score,singer).issue==I::ok &&
                player.render(pcm.data(),hz/2,{0,120}) && pcm==ref);
        score.articulation["u"]={G::labial};
        auto error=player.prepare(hz,480,score,singer);
        require(error.issue==I::articulation && error.unit==0);
        score.articulation.clear();
        d.vibrato.endMs=10;
        require(player.prepare(hz,480,score,singer).issue==I::delivery);
        require(player.render(pcm.data(),hz/2,{0,120,true,true}) && pcm==ref);
    }
    std::cout<<"PASS direct glides, four expression windows, offset, tick override and MIDI\n";
}

static void directPartChecks() {
    using P=LiveVocalPart;
    using I=P::Issue;
    using V=std::vector<std::string>;
    P::Singer singer;
    singer.fallback={{"a",{780,1200,2600}},{"i",{300,2180,3100}},{"ɴ",{300,1200,2450}}};
    for (unsigned hz:{44100u,48000u,96000u}) {
        P::Input in{"",{{"",{},"ja","ipa",{"k","a"}},{"",{},"ja-JP","ipa",{"ɕ","i"}}},
            {{"u"},{"v"}},{{{"u","v"},{"n"}}},{{{"n",0,960},60,.8f,{0,hz/4,hz}}},{{0,120}}};
        P player;
        require(player.prepare(hz,480,in,singer).issue==I::ok);
        require(player.events().size()==2 && player.events()[1].first==240 && player.keyboard()->size()==1);
        std::vector<float> x(hz),y(hz);
        require(player.render(x.data(),hz,{0,120}));
        auto compare=[&] {
            require(player.prepare(hz,480,in,singer).issue==I::ok);
            require(player.render(y.data(),hz,{0,120}) && x==y);
        };
        in.text="歌 詞";
        in.lyrics={{"歌","ほ","ja","ipa",{"k","a"}},{"詞","う","ja","ipa",{"ɕ","i"}}};
        compare();
        require(*in.lyrics[0].pronunciation=="ほ" && in.lyrics[0].text=="歌");
        in.lyrics={{"歌","か","ja"},{"詞","し","ja"}};
        compare();
        in.lyrics[1]={"詞","し","ja","ipa",{"k","a","s"}};
        auto err=player.prepare(hz,480,in,singer);
        require(err.issue==I::phones && err.unit==1);
        in.text.clear();
        in.lyrics[0]={"",{},"ja","ipa",{"a"}};
        for (auto bad:V{"q","a","ɴ",""}) {
            in.lyrics[1]={"",{},"ja","ipa",{bad,"i"}};
            auto badPhone=player.prepare(hz,480,in,singer);
            require(badPhone.issue==I::phones && badPhone.unit==1);
        }
        in.lyrics[1]={"",{},"ja","ipa",{"ɴ"}};
        require(player.prepare(hz,480,in,singer).issue==I::ok);
        require(player.render(y.data(),hz,{0,120}) && x!=y);
        std::shared_ptr<const P::DefaultVoice> vowel;
        require(P::prepareDefault(hz,singer,in.lyrics[0],195,vowel).issue==I::ok);
        in.lyrics={{"",{},"ja","ipa",{"kʲ","a"}}};
        in.units={{"u"}};
        in.notes={{{"1",0,480},60,.8f},{{"2",480,960},62,.8f}};
        in.links={{{"u"},{"1","2"},LyricAssignment::Nucleus{0,1}}};
        require(player.prepare(hz,480,in,singer).issue==I::ok);
        require(player.events().size()==2 && player.keyboard()->size()==2);
    }
    std::cout<<"PASS direct articulation IPA, explicit reading precedence, nasal, hold, errors\n";
}

static void defaultKeyboardChecks() {
    using P=LiveVocalPart;
    using K=LiveVocalKeyboard;
    using M=K::Message;
    using I=K::Issue;
    const FormantLyric vowel{"あ",{},"ja"};
    P::Singer singer;
    singer.fallback={{"a",{780,1200,2600}},{"i",{300,2180,3100}}};
    auto keys=std::make_unique<K>();
    for (auto hz:{44100u,48000u,96000u}) {
        std::shared_ptr<const K::DefaultVoice> voice;
        require(P::prepareDefault(hz,singer,vowel,195,voice).issue==P::Issue::ok);
        const auto saved=voice;
        require(P::prepareDefault(hz,singer,{"か",{},"ja"},195,voice).issue==P::Issue::lyrics);
        require(P::prepareDefault(hz,{},vowel,195,voice).issue==P::Issue::missing);
        require(P::prepareDefault(hz,singer,vowel,0,voice).issue==P::Issue::timing && voice==saved);
        require(keys->reset(hz==48000?44100:48000));
        require(!keys->selectSinger(1,*voice));
        require(keys->reset(hz));
        auto token=keys->selectSinger(1,*voice);
        require(token);
        auto send=[&](unsigned status,unsigned key,unsigned velocity) {
            LiveVocalMixer::Event event{status,key,velocity};
            event.selection=token;
            const auto msg=M::midi(event);
            return keys->dispatchFrame(&msg,1).issue;
        };
        std::vector<float> out(hz/4),ref(out.size());
        LiveVocalMixer direct;
        require(direct.reset(hz));
        auto compare=[&](const std::array<int,3>& hz3,unsigned key) {
            require(send(0x90,key,100)==I::ok);
            LiveVocalMixer::Source manual{{hz3,{},195}};
            const LiveVocalMixer::Event on{0x90,key,100,&manual},off{0x80,key,0};
            require(direct.dispatchFrame(&on,1).issue==I::ok);
            require(direct.render(ref.data(),unsigned(ref.size())));
            require(keys->render(out.data(),unsigned(out.size())) && ref==out);
            require(send(0x80,key,0)==I::ok && direct.dispatchFrame(&off,1).issue==I::ok);
            require(direct.render(ref.data(),unsigned(ref.size())));
            require(keys->render(out.data(),unsigned(out.size())) && ref==out);
        };
        compare(singer.fallback[0].hz,60);
        LiveVocalMixer::Source source{{singer.fallback[1].hz,{},195}};
        K::Patch overridePatch{&source};
        const auto bind=M::bind(1,60,overridePatch,token),clear=M::unbind(1,60,token);
        require(keys->dispatchFrame(&bind,1).issue==I::ok);
        compare(singer.fallback[1].hz,60);
        require(keys->dispatchFrame(&clear,1).issue==I::ok);
        compare(singer.fallback[0].hz,60);
        require(send(0x91,60,100)==I::source);
        const auto next=keys->selectSinger(1,*voice);
        require(next && send(0x90,60,100)==I::stale);
        token=next;
        for (unsigned k=0;k<128;++k) {
            require(send(0x90,k,100)==I::ok && keys->attack(1,k));
            require(keys->render(out.data(),128) && send(0x80,k,0)==I::ok);
        }
        token=keys->selectSinger(1);
        require(send(0x90,60,100)==I::source);
        P::Input input{"い",{{"い",{},"ja"}},{{"u"}},{{{"u"},{"b"}}},
            {{{"a",0,480},60,.75f},{{"b",480,960},62,.75f}},{{0,120}}};
        input.unassigned=vowel;
        P player;
        require(player.prepare(hz,480,input,singer).issue==P::Issue::ok);
        require(player.events().size()==2 && player.events()[0].unassigned && !player.events()[1].unassigned);
        input.lyrics.front().pronunciation="???";
        require(player.prepare(hz,480,input,singer).issue==P::Issue::lyrics);
        input={};
        input.unassigned=vowel;
        input.tempos={{0,120}};
        input.breaths={{120,240,.7,true,21}};
        input.unassigned.reset();
        require(player.prepare(hz,480,input,{}).issue==P::Issue::ok && player.events().empty());
        require(player.render(out.data(),unsigned(out.size()),{0,120}));
        require(std::all_of(out.begin(),out.begin()+hz/8,[](float x){return x==0;}));
        require(*std::max_element(out.begin(),out.end())>.00001f);
        input.breaths.clear();
        input.unassigned=vowel;
        input.notes={{{"a",0,480},60,.75f},{{"a",480,960},62,.75f}};
        input.tempos={{0,120}};
        require(player.prepare(hz,480,input,singer).issue==P::Issue::lyrics);
    }
    std::cout<<"PASS default voice 128 keys, override, stale selection, missing lyrics\n";
}

static void partKeyboardChecks() {
    using P=LiveVocalPart;
    using K=LiveVocalKeyboard;
    using Msg=K::Message;
    using S=LiveVocalScore;
    using I=K::Issue;
    require(!P{}.keyboard());
    for (auto hz:{44100u,48000u,96000u}) {
        P player;
        {
            auto cv=std::make_shared<RecordedCVBank>("voice","1");
            std::vector<float> mono(22050);
            for (unsigned i=0;i<mono.size();++i) mono[i]=float(.35*std::sin(6.283185307179586*220*i/44100));
            for (auto s:{"か","あ"})
                require(cv->add({s,{},"ja"},mono.data(),22050,44100,{20,30,-350}).issue==RecordedCVBank::Issue::added);
            P::Singer singer{cv,{},{{"i",{300,2180,3100}}},false,true};
            P::Input score{"歌",{{"歌","かさきいか","ja"}},{{"u"}},{{{"u"},{"n"}}},
                {{{"n",0,960},57,100/127.f}},{{0,120}},
                {{1,S::Technique::accent,.6},{1,S::Technique::fall,.4},{1,S::Technique::vibrato,.3}}};
            require(player.prepare(hz,480,score,singer).issue==P::Issue::ok);
        }
        require(player.events().size()==5);
        auto bindings=player.keyboard();
        require(bindings && bindings->size()==1);
        const auto& row=bindings->front();
        require(row.key==57 && !row.pickup && row.note==0 && row.first==0 && row.end==960);
        require(row.firstFrame==0 && row.endFrame==hz);
        std::vector<float> reference(hz),actual(hz);
        require(player.render(reference.data(),hz,{0,120}));
        player=P{};
        auto keys=std::make_unique<K>();
        require(keys->reset(hz));
        const auto wrong=Msg::bind(1,58,row.patch);
        require(keys->dispatchFrame(&wrong,1).issue==I::source);
        const Msg start[]={Msg::bind(1,row.key,row.patch),Msg::midi({0x90,row.key,100})};
        require(keys->dispatchFrame(start,2).issue==I::ok);
        const auto owner=keys->attack(1,row.key);
        require(owner && !keys->followTempo(owner,1,1));
        for (unsigned i=0;i<hz;i+=257) require(keys->render(actual.data()+i,std::min(257u,hz-i)));
        require(actual==reference && keys->attack(1,row.key)==owner);
        require(keys->reset(hz) && keys->dispatchFrame(start,2).issue==I::ok);
        require(keys->render(actual.data(),hz/10));
        require(keys->followTempo(keys->attack(1,row.key),hz*9/20,.5));
        require(keys->render(actual.data(),hz*9/20));
        const auto stop=Msg::midi({0x80,row.key,0});
        require(keys->dispatchFrame(&stop,1).issue==I::ok);
        require(!keys->attack(1,row.key));
    }
    std::cout<<"PASS part keyboard five mixed stages, expression, owner, tempo and lifetime\n";
}

static void sibilantPartChecks() {
    using P=LiveVocalPart;
    using S=LiveVocalScore;
    using R=P::Route;
    using L=S::Lead;
    using T=S::Placement;
    FormantBank bank{"demo","1","front","1",{{"a",{770,1230,2650}},{"i",{300,2250,3050}},
        {"u",{330,860,2300}},{"e",{490,1960,2800}},{"o",{500,940,2490}}}};
    P::Singer singer;
    singer.fallback=bank.vowels;
    singer.consonants=FormantInstrument::prepare(bank);
    for (auto hz:{44100u,48000u,96000u}) for (auto name:{"さ","し"}) {
        const bool sh=std::string_view(name)=="し";
        P::Input input{std::string("っ ")+name,{{"っ",{},"ja"},{name,{},"ja"}},
            {{"u"},{"v"}},{{{"u"},{"a"}},{{"v"},{"b"}}},
            {{{"a",0,240},60,.7f},{{"b",240,720},60,.8f}},{{0,120}}};
        auto& note=input.notes.back();
        note.onset.lead=L::automatic;
        P player;
        for (int key:{0,127}) {
            input.notes.front().key=key;
            require(player.prepare(hz,480,input,singer).issue==P::Issue::ok);
            require(player.events().front().route==R::synthesizedRelease);
        }
        input.notes.front().key=60;
        require(player.prepare(hz,480,input,singer).issue==P::Issue::ok);
        require(player.events().size()==2 && player.events()[0].route==R::synthesizedRelease &&
                player.events()[1].placement==T::blocked);
        std::vector<float> out(hz);
        require(player.render(out.data(),hz/4,{0,120}) && player.note()==1);
        require(*std::max_element(out.begin(),out.end())>.001f);
        note.span.first=480;
        note.span.end=960;
        require(player.prepare(hz,480,input,singer).issue==P::Issue::ok);
        require(player.events().size()==3 && player.events()[0].route==R::silence);
        auto earlyKeys=player.keyboard();
        require(earlyKeys && earlyKeys->size()==3 && (*earlyKeys)[1].pickup &&
                (*earlyKeys)[1].note==1 && !(*earlyKeys)[2].pickup && (*earlyKeys)[2].note==1);
        require((*earlyKeys)[1].firstFrame==(hz*435+999)/1000 && (*earlyKeys)[1].endFrame==hz/2 &&
                (*earlyKeys)[2].firstFrame==(*earlyKeys)[1].endFrame);
        const auto pickup=player.events()[1];
        require(pickup.placement==T::early && std::abs(pickup.first-417.6)<1e-7 && pickup.end==480);
        require(player.render(out.data(),hz/2,{0,120}) && player.note()==2);
        require(std::all_of(out.begin(),out.begin()+hz*43/100,[](float x){return x==0;}));
        require(*std::max_element(out.begin(),out.begin()+hz/2)>.001f);
        auto copy=player;
        input.gestures={{2,S::Technique::accent,1},{2,S::Technique::scoop,.9}};
        require(copy.prepare(hz,480,input,singer).issue==P::Issue::ok);
        std::vector<float> accented(hz/2);
        require(copy.render(accented.data(),hz/2,{0,120}));
        require(std::equal(accented.begin(),accented.end(),out.begin()));
        note.onset={L::authored,480,540,sh?"ɕ":"s",sh?"i":"a"};
        input.tempos.push_back({510,150});
        require(player.prepare(hz,480,input,singer).issue==P::Issue::ok);
        require(player.events()[1].placement==T::inside && player.events()[2].first==540);
        const auto insideKeys=player.keyboard();
        require(insideKeys && insideKeys->size()==2 && !insideKeys->back().pickup);
        require(player.render(out.data(),hz/32,{1,120,true,true}));
        require(player.render(out.data()+hz/32,hz/4,{510./480,150}));
        require(player.note()==2);
        note.written={0,hz/2};
        require(player.prepare(hz,480,input,singer).issue==P::Issue::timing);
        note.written.clear();
        note.onset.nucleus="e";
        require(player.prepare(hz,480,input,singer).issue==P::Issue::ok);
        require(player.events().size()==2 && player.events()[1].placement==T::mismatch);
        input.lyrics[1].pronunciation=std::string(name)+"か";
        note.onset={L::automatic};
        require(player.prepare(hz,480,input,singer).issue==P::Issue::ok);
        require(player.events().size()==4 && player.events()[1].placement==T::early);
        require(player.render(out.data(),hz/2,{1,120,true,true}));
    }
    std::cout<<"PASS sibilant part closure, rest, auto, authored, mismatch, accent\n";
}

static void livePartChecks() {
    using P=LiveVocalPart;
    using R=P::Route;
    auto cv=std::make_shared<RecordedCVBank>("voice","1");
    std::vector<float> mono(22050);
    for (unsigned i=0;i<mono.size();++i) mono[i]=float(.35*std::sin(6.283185307179586*220*i/44100));
    for (auto s:{"か","あ"})
        require(cv->add({s,{},"ja"},mono.data(),22050,44100,{20,30,-350}).issue==RecordedCVBank::Issue::added);
    P::Singer singer{cv,{},{{"i",{300,2180,3100}}}};
    P::Input score{"歌 さ き ー",{{"歌","か","ja"},{"さ",{},"ja"},{"き",{},"ja"},{"ー",{},"ja"}},
        {{"a"},{"b"},{"c"},{"d"}},{{{"a"},{"1"}},{{"b"},{"2"}},{{"c"},{"3"}},{{"d"},{"4"}}},
        {{{"1",0,480},57,.8f},{{"2",480,960},59,.7f},{{"3",960,1440},60,.7f},{{"4",1440,1920},60,.7f}},
        {{0,120},{960,150}}};
    P player;
    for (auto hz:{44100u,48000u,96000u}) {
        auto r=player.prepare(hz,480,score,singer);
        if (r.issue!=P::Issue::ok) std::cerr<<"part "<<int(r.issue)<<" "<<r.note<<" "<<int(r.mora)<<" "<<int(r.score.issue)<<"\n";
        require(r.issue==P::Issue::ok);
        auto& e=player.events();
        require(e.size()==4 && e[0].route==R::cv && e[1].route==R::shaped &&
                e[2].route==R::formant && e[3].route==R::formant);
        auto copy=player;
        require(player.prepare(hz,480,score,{cv}).issue==P::Issue::missing);
        auto render=[&](P& voice,unsigned block) {
            std::vector<float> out(hz*9/5);
            for (unsigned i=0;i<out.size();) {
                unsigned end=i<hz?hz:unsigned(out.size());
                unsigned count=std::min(block,end-i);
                require(voice.render(out.data()+i,count,{i<hz?2.*i/hz:2.+2.5*(i-hz)/hz,i<hz?120.:150.}));
                i+=count;
            }
            for (unsigned i=0;i<4;++i) {
                const auto a=i<2?hz*i/2:hz+(i-2)*hz*2/5;
                require(std::any_of(out.begin()+a+hz/10,out.begin()+a+hz/3,[](float x){return std::abs(x)>.0001f;}));
            }
            return out;
        };
        require(render(player,hz)==render(copy,257));
        require(copy.render(mono.data(),128,{2.1,150,true,true}) && copy.note()==3);
    }
    P::Input word{"ah",{{"ah",{},"en","arpabet",{"AA"}}},{{"u"}},{{{"u"},{"n"}}},
        {{{"n",0,480},57,.8f}},{{0,120}}};
    P mapped;
    require(mapped.prepare(48000,480,word,singer).issue==P::Issue::missing);
    singer.approveMapping=true;
    const auto mappedResult=mapped.prepare(48000,480,word,singer);
    require(mappedResult.issue==P::Issue::ok && mapped.events().front().route==R::mapped);
    require(mapped.render(mono.data(),22050,{0,120}));
    require(*std::max_element(mono.begin(),mono.end())>.001f);
    std::vector<unsigned char> raw(18000);
    for (unsigned i=0;i<raw.size()/2;++i) {
        auto v=std::uint16_t(std::lround(10000*std::sin(6.283185307179586*220*i/48000)));
        raw[i*2]=std::uint8_t(v);
        raw[i*2+1]=std::uint8_t(v>>8);
    }
    auto packet=VocalSample::packet48(raw.data(),raw.size(),48000);
    auto english=std::make_shared<ArpabetBank>("english","1");
    require(english->add("AA",packet.data(),packet.size(),57)==ArpabetBank::Issue::added);
    require(english->add("K",packet.data(),packet.size())==ArpabetBank::Issue::added);
    P::Singer other{{},english};
    require(mapped.prepare(48000,480,word,other).issue==P::Issue::ok);
    require(mapped.events().front().route==R::english);
    word.text="か";
    word.lyrics={{"か",{},"ja"}};
    require(mapped.prepare(48000,480,word,other).issue==P::Issue::missing);
    other.approveMapping=true;
    require(mapped.prepare(48000,480,word,other).issue==P::Issue::ok);
    require(mapped.events().size()==2 && mapped.events()[0].route==R::mapped &&
            mapped.events()[0].end==mapped.events()[1].first && mapped.events()[1].end==480);
    require(mapped.render(mono.data(),22050,{0,120}));
    require(*std::max_element(mono.begin(),mono.end())>.001f);
    using K=LiveVocalKeyboard;
    for (const auto& selected:{singer,other}) {
        const bool en=bool(selected.english);
        const FormantLyric vowel=en?FormantLyric{"ah",{},"en","arpabet",{"AA"}}:FormantLyric{"あ",{},"ja"};
        std::shared_ptr<const K::DefaultVoice> channel;
        require(P::prepareDefault(48000,selected,vowel,195,channel).issue==P::Issue::ok);
        auto keyboard=std::make_unique<K>();
        require(keyboard->reset(48000));
        const auto token=keyboard->selectSinger(1,*channel);
        require(token);
        LiveVocalMixer::Event start{0x90,65,100};
        start.selection=token;
        const auto message=K::Message::midi(start);
        require(keyboard->dispatchFrame(&message,1).issue==K::Issue::ok);
        P::Input explicitInput{vowel.text,{vowel},{{"u"}},{{{"u"},{"n"}}},
            {{{"n",0,195},65,100/127.f}},{{0,60}}};
        P written;
        require(written.prepare(48000,1000,explicitInput,selected).issue==P::Issue::ok);
        std::vector<float> a(9360),b(a.size());
        require(keyboard->render(a.data(),9360) && written.render(b.data(),9360,{0,60}));
        require(a==b && *std::max_element(a.begin(),a.end())>.001f);
    }
    for (auto token:{"Y","W"})
        require(english->add(token,packet.data(),packet.size())==ArpabetBank::Issue::added);
    using G=LiveFormantVoice::Glide;
    auto project=[&](FormantLyric unit,P::Articulation control) {
        P::Input input{"",{unit},{{"u"}},{{{"u"},{"n"}}},{{{"n",0,480},57,.8f}},{{0,120}}};
        input.articulation["u"]=control;
        require(mapped.prepare(48000,480,input,other).issue==P::Issue::ok);
        std::vector<float> out(24000);
        require(mapped.render(out.data(),24000,{0,120}));
        return out;
    };
    for (auto g:{G::palatal,G::labial}) {
        auto separated=project({"",{},"ja","ipa",{"k","a"}},{g});
        require(mapped.events().size()==3 && mapped.keyboard()->size()==1);
        require(separated==project({"",{},"ja","ipa",{g==G::palatal?"kʲ":"kʷ","a"}},{}));
    }
    const FormantLyric aa{"",{},"en","arpabet",{"AA"}};
    auto strong=project(aa,{G::none,LexicalStress::primary});
    auto weak=project(aa,{G::none,LexicalStress::unstressed});
    require(strong!=weak);
    P::Input isolated{"",{{"",{},"en","arpabet",{"K"}}},{{"u"}},{{{"u"},{"n"}}},
        {{{"n",0,120},57,.8f}},{{0,120}}};
    require(mapped.prepare(48000,480,isolated,other).issue==P::Issue::ok);
    require(mapped.events().size()==1 && mapped.events()[0].route==R::english);
    FormantBank model{"demo","1","front","1",{{"a",{770,1230,2650}},{"i",{300,2250,3050}},
        {"u",{330,860,2300}},{"e",{490,1960,2800}},{"o",{500,940,2490}}}};
    singer.consonants=FormantInstrument::prepare(model);
    for (auto token:word_detail::consonants) {
        isolated.lyrics[0].symbols={std::string(token)};
        const auto result=mapped.prepare(48000,480,isolated,singer);
        if (result.issue!=P::Issue::ok) std::cerr<<token<<" "<<int(result.issue)<<" "<<int(result.syllable)<<"\n";
        require(result.issue==P::Issue::ok && mapped.events().size()==1);
        require(mapped.events()[0].route==R::mapped && mapped.keyboard());
        require(mapped.render(mono.data(),6000,{0,120}));
        require(std::any_of(mono.begin(),mono.begin()+6000,[](float v){return std::abs(v)>.00001f;}));
    }
    for (int key:{0,35,97,127}) {
        isolated.notes[0].key=key;
        for (auto token:{"AA","K","M","L","S"}) {
            isolated.lyrics[0].symbols={token};
            const auto result=mapped.prepare(48000,480,isolated,singer);
            if (result.issue!=P::Issue::ok) std::cerr<<token<<" "<<key<<" "<<int(result.issue)<<" "<<int(result.syllable)<<"\n";
            require(result.issue==P::Issue::ok);
            const auto bindings=mapped.keyboard();
            require(bindings && bindings->size()==1 && bindings->front().key==unsigned(key));
            require(mapped.render(mono.data(),6000,{0,120}));
            require(std::all_of(mono.begin(),mono.begin()+6000,[](float v){return std::isfinite(v);}));
            require(std::any_of(mono.begin(),mono.begin()+6000,[](float v){return std::abs(v)>.00001f;}));
        }
    }
    isolated.notes[0].key=57;
    auto aliases=std::make_shared<RecordedCVBank>("aliases","1");
    for (auto label:{"を","ウォ"}) {
        const double root=std::string_view(label)=="を"?220:330;
        for (unsigned i=0;i<mono.size();++i) mono[i]=float(.35*std::sin(6.283185307179586*root*i/44100));
        require(aliases->add({label,{},"ja"},mono.data(),22050,44100,{20,30,-350}).issue==RecordedCVBank::Issue::added);
    }
    auto aliasVoice=[&](FormantLyric lyric) {
        P::Input input{lyric.text,{lyric},{{"u"}},{{{"u"},{"n"}}},{{{"n",0,960},60,.8f}},{{0,120}}};
        require(mapped.prepare(48000,480,input,{aliases}).issue==P::Issue::ok);
        std::vector<float> out(48000);
        require(mapped.render(out.data(),48000,{0,120}));
        return out;
    };
    auto plain=aliasVoice({"をを",{},"ja"});
    auto loan=aliasVoice({"表示","をウォ","ja"});
    require(std::equal(plain.begin(),plain.begin()+24000,loan.begin()) && plain!=loan);
    require(aliasVoice({"ウォ",{},"ja","ipa",{"w","o"}})==aliasVoice({"を",{},"ja"}));
    P::Input pin{"",{{"",{},"ja","ipa",{"w","o"}}},{{"u"}},{{{"u"},{"n"}}},
        {{{"n",0,960},60,.8f}},{{0,120}}};
    pin.recordingAliases={{"u","うぉ"}};
    require(mapped.prepare(48000,480,pin,{aliases}).issue==P::Issue::ok);
    std::vector<float> selectedLoan(48000);
    require(mapped.render(selectedLoan.data(),48000,{0,120}));
    require(selectedLoan==aliasVoice({"ウォ",{},"ja"}) && selectedLoan!=aliasVoice({"を",{},"ja"}));
    require(mapped.prepare(48000,480,pin,{cv}).issue==P::Issue::missing);
    pin.recordingAliases.clear();
    pin.articulation["u"]={G::labial};
    require(mapped.prepare(48000,480,pin,{aliases}).issue==P::Issue::ok);
    std::vector<float> rounded(48000);
    require(mapped.render(rounded.data(),48000,{0,120}) && rounded==selectedLoan);
    pin.articulation.clear();
    pin.recordingAliases["u"]="か";
    require(mapped.prepare(48000,480,pin,{aliases}).issue==P::Issue::alias);
    pin.recordingAliases={{"absent","を"}};
    require(mapped.prepare(48000,480,pin,{aliases}).issue==P::Issue::alias);
    singer={};
    cv.reset();
    require(player.render(mono.data(),22050,{0,120,true,true}));
    require(*std::max_element(mono.begin(),mono.end())>.001f);
    std::cout<<"PASS live part CV, shaped, formant, sustain, tempo, rollback, seek\n";
}

static void selectedBankChecks() {
    using Bank=RecordedCVBank;
    using Issue=Bank::Issue;
    using Mixer=LiveVocalMixer;
    Bank a("singer","1"),b("singer","2");
    const FormantLyric standard{"を",{},"ja"},loan{"display","ウォ","ja"};
    std::vector<float> mono(22050);
    auto generate=[&](double hz) {
        for (unsigned i=0;i<mono.size();++i)
            mono[i]=float(.35*std::sin(6.283185307179586*hz*i/44100));
    };
    generate(220);
    const auto r=a.add(standard,mono.data(),unsigned(mono.size()),44100,{20,30,-350});
    require(r.issue==Issue::added && r.first==882 && r.end==16317 && r.protected48==1440);
    require(a.add({"ヲ",{},"ja"},mono.data(),22050,44100,{}).issue==Issue::duplicate);
    require(a.add({"あい",{},"ja"},mono.data(),22050,44100,{}).issue==Issue::reading);
    require(a.add(loan,mono.data(),22050,44100,{0,0,550}).issue==Issue::timing);
    require(a("w","o",loan).markers.sample.root==57);
    generate(330);
    require(a.add(loan,mono.data(),22050,44100,{0,0,50}).issue==Issue::added);
    require(b.add(standard,mono.data(),22050,44100,{}).issue==Issue::added);
    std::fill(mono.begin(),mono.end(),0);
    require(b.add(loan,mono.data(),22050,44100,{}).issue==Issue::silent);
    require(!b("k","a",loan).packet && a.size()==2 && b.size()==1);
    require(a.id()==b.id() && a.version()!=b.version() && a("w","o",standard).markers.sample.root==57);
    require(a("w","o",loan).markers.sample.root==64 && b("w","o",standard).markers.sample.root==64);
    auto clip=a("w","o",loan);
    {
        Bank roman("roman","1");
        require(roman.addPacket({"KYa",{},"ja"},clip.packet,clip.bytes).issue==Issue::added);
        require(roman.addPacket({"きゃ",{},"ja"},clip.packet,clip.bytes).issue==Issue::duplicate);
        require(roman.addPacket({"cl",{},"ja"},clip.packet,clip.bytes).issue==Issue::reading);
        require(roman.addPacket({"xtsu",{},"ja"},clip.packet,clip.bytes).issue==Issue::reading);
        require(roman.addPacket({"HI",{},"ja"},clip.packet,clip.bytes).issue==Issue::added);
        require(roman.addPacket({"ひ",{},"ja"},clip.packet,clip.bytes).issue==Issue::duplicate);
        require(roman.addPacket({"nn",{},"ja"},clip.packet,clip.bytes).issue==Issue::added);
        require(roman.addPacket({"ん",{},"ja"},clip.packet,clip.bytes).issue==Issue::duplicate);
        require(a.addPacket({"WO",{},"ja"},clip.packet,clip.bytes).issue==Issue::duplicate);
        require(readKanaWord({"kya",{},"ja"}).issue==KanaWord::Issue::kana);
        FormantLyric label{"客","kya","ja"};
        auto phones=planArpabetMora(label,{"t",0},48000,9600,true);
        require(phones.issue==ArpabetMora::Issue::ready &&
                phones.tokens==std::vector<std::string>({"K","Y","AA"}));
        RecordedMora recorded;
        require(recorded.prepare(label,{"t",0},48000,9600,60,roman,{}).issue==RecordedMora::Issue::ready);
        VocalLine::Sound sound;
        require(recorded(0,recorded.gate(0,1),0,sound));
        LiveFormantVoice v;
        std::vector<float> pcm(9600);
        require(v.reset(48000) && v.startRecorded(60,.8f,sound,9600) && v.render(pcm.data(),9600));
        require(*std::max_element(pcm.begin(),pcm.end())>.001f);
    }
    for (auto alias:{"いぇ","きぇ","びぇ","ひぇ","すぃ","ずぃ","てゅ","でゅ"})
        require(b.addPacket({alias,{},"ja"},clip.packet,clip.bytes).issue==Issue::added);
    // 147 lies halfway between coarse pitch candidates, 294 exactly on a bin.
    std::vector<float> bright(9600);
    for (unsigned i=0;i<bright.size();++i) {
        const double p=6.283185307179586*i/147;
        bright[i]=float(.30*std::sin(p)+.37*std::sin(5*p));
    }
    require(b.add({"ちぇ",{},"ja"},bright.data(),9600,48000,{}).issue==Issue::added);
    require(b("t͡ɕ","e",{}).markers.sample.root==64);
    RecordedMora oldVoice,newVoice;
    require(oldVoice.prepare(standard,{"a",0},48000,9600,60,a,{}).issue==RecordedMora::Issue::ready);
    require(newVoice.prepare(loan,{"b",0},48000,9600,60,b,{}).issue==RecordedMora::Issue::ready);
    Mixer::Sequence oldSeq,newSeq;
    require(oldSeq.prepare(48000,oldVoice.gate(0,1),oldVoice));
    require(newSeq.prepare(48000,newVoice.gate(0,1),newVoice));
    Mixer mix;
    require(mix.reset(48000));
    const auto first=mix.selectSinger(1);
    Mixer::Event note{0x90,60,110,nullptr,nullptr,0,&oldSeq,first};
    const Mixer::Source other{{{760,1200,2600},"",150}};
    Mixer::Event pair[]={note,{0x91,62,96,&other}};
    require(mix.dispatchFrame(pair,2).issue==Mixer::Issue::ok);
    const auto owner=mix.attack(1,60),peer=mix.attack(2,62);
    require(owner && peer && mix.breath(1,.7,true,12000,95));
    float buf[2048],ref[2048];
    require(mix.render(buf,2048));
    Mixer isolated;
    require(isolated.reset(48000) && isolated.dispatchFrame(&pair[1],1).issue==Mixer::Issue::ok);
    require(isolated.render(ref,2048));
    auto second=mix.selectSinger(1);
    require(second && second!=first && !mix.attack(1,60) && mix.attack(2,62)==peer);
    require(mix.dispatchFrame(&note,1).issue==Mixer::Issue::stale);
    require(!mix.articulate(owner,other,first));
    require(isolated.render(ref,2048) && mix.render(buf,2048));
    require(std::equal(buf+144,buf+2048,ref+144));
    note.selection=second;
    note.sequence=&newSeq;
    require(mix.dispatchFrame(&note,1).issue==Mixer::Issue::ok);
    const auto next=mix.attack(1,60);
    require(next && next!=owner && !mix.articulate(next,other,first));
    require(mix.render(buf,2048) && mix.articulate(next,other,second));
    require(mix.reset(48000) && mix.dispatchFrame(&note,1).issue==Mixer::Issue::stale);
    std::cout<<"PASS CV bank: 44100 trim, IPA aliases, octave, stale events and channel selection\n";
}

static void mixedMidiChecks() {
    using M=LiveVocalMixer;
    using E=M::Event;
    using I=M::Issue;
    const M::Source vowel{{{760,1200,2600},"",150}};
    const M::Source nasal{{{290,2250,3100},"n",180}};
    const LiveFormantVoice::Delivery gestures{{.6},{.8},{.4},{.9}};
    M mix;
    E chord[]={{0x90,60,105,&vowel,&gestures},{0x90,64,93,&nasal},{0x91,60,104,&vowel}};
    require(mix.dispatchFrame(chord,3).issue==I::clock);
    for (unsigned rate:{44100u,48000u,96000u}) {
        auto send=[](M& m,const E& e){return m.dispatchFrame(&e,1).issue==I::ok;};
        require(mix.reset(rate) && mix.dispatchFrame(chord,3).issue==I::ok);
        auto id=mix.attack(1,60);
        require(id && mix.attack(2,60)!=id && mix.attack(1,64)!=id);
        require(mix.breath(2,.65,true,rate/5,85));
        std::vector<float> x(rate/10),y(x.size()),z(x.size());
        auto render=[&](M& m,std::vector<float>& buffer) {
            require(m.render(buffer.data(),unsigned(buffer.size())));
            for (float f:buffer) require(std::isfinite(f) && std::abs(f)<=1);
        };
        M other=mix;
        render(mix,x);
        for (unsigned j=0;j<y.size();j+=127)
            require(other.render(y.data()+j,std::min(127u,unsigned(y.size()-j))));
        require(x==y && *std::max_element(x.begin(),x.end())>.01f);
        E bad[]={{0xb0,11,0},{0x90,67,120,nullptr}};
        auto rejected=mix.dispatchFrame(bad,2);
        require(rejected.issue==I::source && rejected.index==1 && !mix.attack(1,67));
        render(mix,x); render(other,y);
        require(x==y);
        E changes[]={{0x90,65,114,&vowel},{0x80,60,0},{0xe1,127,127},{0xb0,11,33}};
        E ordered[]={changes[1],changes[0],changes[2],changes[3]};
        require(mix.dispatchFrame(changes,4).issue==I::ok && other.dispatchFrame(ordered,4).issue==I::ok);
        require(!mix.attack(1,60) && !mix.articulate(id,vowel) && mix.attack(2,60));
        render(mix,x); render(other,y); require(x==y);
        auto current=mix.attack(1,65);
        require(current && mix.setDelivery(current,gestures) && mix.retime(current,90));
        require(send(mix,changes[0]) && mix.attack(1,65)!=current);
        require(send(mix,{0x80,65,0,nullptr,nullptr,current}) && mix.attack(1,65));
        require(send(mix,{0x90,65,0}) && !mix.attack(1,65));
        require(mix.breath(1,.6,false,rate/2,17) && send(mix,{0xb0,123,0}));
        require(!mix.attack(1,64) && mix.attack(2,60));
        require(send(mix,{0xb1,120,0}));
        render(mix,x); render(mix,x);
        require(std::all_of(x.begin(),x.end(),[](float f){return f==0;}));
        require(mix.reset(rate) && send(mix,chord[0]) && mix.attack(1,60)!=id);
        require(other.reset(rate) && send(other,chord[2]));
        M both;
        require(both.reset(rate) && send(both,chord[0]) && send(both,chord[2]));
        for (M* m:{&mix,&other,&both}) {
            require(m->setDepth(.4f) && send(*m,{0xe1,0,0}) && send(*m,{0xb0,11,30}));
        }
        render(mix,x); render(other,y); render(both,z);
        for (unsigned j=0;j<x.size();++j) require(std::abs(x[j]+y[j]-z[j])<1.e-6f);
        for (auto policy:{M::Overflow::reject,M::Overflow::replaceFirst}) {
            require(mix.reset(rate,policy));
            for (unsigned ch=0;ch<16;++ch) require(send(mix,{0x90+ch,60,127,&vowel}));
            auto first=mix.attack(1,60);
            render(mix,x);
            require(*std::max_element(x.begin(),x.end())>.9f);
            E extra{0x91,61,96,&nasal};
            auto result=mix.dispatchFrame(&extra,1);
            if (policy==M::Overflow::reject) {
                require(result.issue==I::full && mix.attack(1,60)==first);
                E swap[]={extra,{0x81,60,0}};
                require(mix.dispatchFrame(swap,2).issue==I::ok && mix.attack(1,60)==first);
            } else require(result.issue==I::ok && result.replacements==1 && result.displaced==first &&
                           !mix.attack(1,60));
        }
        std::cout<<"PASS mixed MIDI "<<rate<<" frame order, controls, breaths, 16 lanes and replacement\n";
    }
}

static void liveResonanceChecks() {
    using Voice=LiveFormantVoice;
    const Voice::Phone a{{760,1200,2600},"",240},i{{290,2250,3100},"ɕ",100};
    Voice v;
    require(!v.start(60,.8,a));
    for (unsigned rate:{44100u,48000u,96000u}) {
        require(v.reset(rate));
        std::vector<float> ref(rate/8),blocks(ref.size());
        Voice::Delivery expression{{.8},{.7,40,235},{.6,180,240,true},{1,0,90},0};
        require(v.start(57,.75,a) && v.setDelivery(expression));
        auto dry=v;
        auto broken=expression;
        broken.fall.endMs=150;
        require(!v.setDelivery(broken));
        require(v.render(ref.data(),unsigned(ref.size())) &&
                dry.render(blocks.data(),unsigned(blocks.size()),0,1,0) && ref!=blocks);
        require(v.articulate(i) && v.retime(115));
        auto checkpoint=v;
        require(v.render(ref.data(),unsigned(ref.size()),-1,.7,.5));
        for (unsigned j=0;j<blocks.size();j+=127)
            require(checkpoint.render(blocks.data()+j,std::min(127u,unsigned(blocks.size()-j)),-1,.7,.5));
        require(ref==blocks);
        require(v.reset(rate) && dry.reset(rate) && v.start(57,.75,a) && dry.start(57,.75,a));
        require(v.setDelivery(expression) && v.render(ref.data(),800,0,1,0) &&
                dry.render(blocks.data(),800) && std::equal(ref.begin(),ref.begin()+800,blocks.begin()));
        unsigned seed=31;
        for (auto onset:{"","m","n","ɴ","ɾ","k","ɡ","t","d","p","b","s","ɕ","z","d͡ʑ","t͡ɕ",
                         "t͡s","h","ç","ɸ","v","j","w","kʲ","ɡʲ","nʲ","mʲ","ɾʲ","bʲ","pʲ","hʲ","kʷ","ɡʷ"}) {
            auto p=a;
            p.onset=onset;
            require(v.reset(rate,seed++) && v.start(60,.8,p));
            auto split=v;
            require(v.render(ref.data(),unsigned(ref.size())));
            require(!split.reset(0) && !split.start(128,.5,i) && !split.articulate({a.hz,"?"}));
            require(!split.render(blocks.data(),1,std::numeric_limits<double>::quiet_NaN()));
            for (unsigned j=0;j<blocks.size();j+=127)
                require(split.render(blocks.data()+j,std::min(127u,unsigned(blocks.size()-j))));
            require(ref==blocks && *std::max_element(ref.begin(),ref.end())>.001f);
            for (float x:ref) require(std::isfinite(x) && std::abs(x)<2);
            require(v.articulate(i) && v.render(blocks.data(),800) && blocks[0]==ref.back());
            require(v.retime(170) && !v.retime(16384) && v.start(67,.3,a,true));
            require(v.render(ref.data(),800,2,.9) && ref[0]==blocks[799]);
            auto saved=v;
            require(v.render(ref.data(),512,-1) && saved.render(blocks.data(),512,-1));
            require(std::equal(ref.begin(),ref.begin()+512,blocks.begin()));
            require(v.articulate({a.hz,{},30,Voice::Glide::none,true}) && v.render(blocks.data(),800));
            require(blocks[0]==ref[511] && blocks[799]==0);
            require(v.articulate(a) && v.render(blocks.data(),800));
            const auto tail=v.release();
            require(tail==unsigned(std::lround(rate/36.)) && !v.articulate(i) && !v.retime(100));
            require(v.render(blocks.data(),tail-1) && v.active());
            require(v.render(blocks.data(),1) && !v.active() && blocks[0]==0);
        }
    }
    std::cout<<"PASS live resonance: 33 starts, 3 rates, 127-frame blocks, closure, replay and release\n";
}

static void scoreGestureChecks(unsigned hz) {
    using S=LiveVocalScore;
    using T=S::Technique;
    using R=S::Range;
    using I=S::Issue;
    LiveVocalMixer::Source source{{{760,1200,2600},"",0}};
    std::vector<S::Phone> phones={{48,96,8,60,.8f,source},{96,192,8,60,.8f,source},
                                  {192,240,9,62,.8f,source}};
    const std::vector<S::Tempo> clock={{0,120},{96,60}};
    auto manual=phones;
    require(S::planDelivery(480,clock,phones,{{8,T::scoop,.7},{8,T::vibrato,.9,R{72,168}},
        {8,T::accent,.2},{8,T::accent,.6,R{120,220}},{8,T::fall,.8},
        {9,T::fall,.7,R{0,120}}}).issue==I::ok);
    require(phones[0].delivery.fall.intensity==0 && phones[1].delivery.fall.intensity==.8 &&
            phones[1].replaceDelivery && !phones[2].delivery.fall.intensity);
    manual[0].delivery={{.7},{.9,25,200},{},{.6,100,250,true}};
    manual[1].delivery=manual[0].delivery;
    manual[1].delivery.fall={.8};
    manual[1].replaceDelivery=true;
    auto bad=S::planDelivery(480,clock,phones,{{8,T::scoop,.1},{17,T::accent}});
    require(bad.issue==I::gesture && bad.index==1 && phones[0].delivery.scoop.intensity==.7);
    S x,y;
    require(x.prepare(hz,480,phones,{},clock).issue==I::ok &&
            y.prepare(hz,480,manual,{},clock).issue==I::ok);
    std::vector<float> a(hz/5),b(hz/5);
    for (auto block:{S::Block{.1,120},S::Block{.2,60},S::Block{.3,60,true,true}}) {
        auto n=block.bpm==120?hz/20:hz/5;
        require(x.render(a.data(),n,block) && y.render(b.data(),n,block));
        require(std::equal(a.begin(),a.begin()+n,b.begin()));
    }
    require(S::planDelivery(480,clock,phones,{{8,T::fall,.9,R{48,120}}}).issue==I::ok &&
            phones[0].delivery.fall.endMs==100 && phones[1].delivery.fall.endMs==100);
    require(S::planDelivery(480,clock,phones,{{8,T::accent,.7,R{60,60.01}}}).issue==I::ok &&
            !phones[0].delivery.accent.intensity);
    require(S::planDelivery(480,clock,phones,{{8,T::accent,.7,R{60,72}}}).issue==I::ok &&
            phones[0].delivery.accent.beginMs==13 && phones[0].delivery.accent.endMs==25);
    std::cout<<"PASS score gestures "<<hz<<" tempo, held windows, seek, tail and rollback\n";
}

static void liveScoreChecks(unsigned hz,const ArpabetBank& bank) {
    using S=LiveVocalScore;
    using I=S::Issue;
    using Source=LiveVocalMixer::Source;
    const unsigned n=hz/10;
    {
        using E=S::Lead;
        using P=S::Placement;
        std::vector<S::Split> edges;
        const std::vector<S::Tempo> clock={{0,120},{96,60}};
        require(S::planOnsets(480,clock,{{0,24},{120,150,E::automatic},{180,192,E::automatic},
            {220,250,E::authored,192,220},{250,280,E::authored,250,266},
            {290,310,E::authored,270,290},{360,400,E::suppressed},
            {460,480,E::automatic},{460,520},{550,560,E::authored,549.9,550},
            {600,640,E::automatic}},edges).issue==I::ok);
        require(edges.size()==11 && edges[0].placement==P::unchanged &&
            edges[1].placement==P::early && std::abs(edges[1].first-81.6)<1.e-9 &&
            edges[1].vowel==120 && edges[2].placement==P::blocked &&
            edges[3].placement==P::early && edges[3].first==192 &&
            edges[4].placement==P::inside && edges[4].vowel==266 &&
            edges[5].placement==P::blocked && edges[6].placement==P::mismatch &&
            edges[7].placement==P::blocked && edges[9].placement==P::blocked &&
            std::abs(edges[10].first-581.12)<1.e-9);
        require(S::planOnsets(480,clock,{{10,20},{9,30}},edges).issue==I::phone && edges.size()==11);
    }
    const Source vowel{{{760,1200,2600},"",0}};
    const LiveFormantVoice::Delivery gesture{{.8},{1},{},{.5}};
    S score;
    {
        VocalLine::Sound sound;
        require(bank.resolve("AA",sound));
        std::string head="k";
        const Source synthetic{{{300,2250,3100},head,0}};
        const std::vector<S::Phone> phones={
            {0,48,1,60,.75f,synthetic,gesture},
            {48,144,1,60,.75f,{{},&sound,0}},
            {144,192,2,62,.8f,vowel,gesture},
            {240,336,3,67,.7f,vowel}};
        require(score.prepare(hz,480,phones,{{200,238,.8,true,71}},{{0,120},{96,60}}).issue==I::ok);
        auto invalid=phones;
        invalid[1].key=61;
        require(score.prepare(hz,480,invalid).issue==I::phone);
        require(score.prepare(hz,480,phones,{{100,100,1,false,0}}).issue==I::breath);
        require(score.prepare(hz,480,phones,{},{{1,120}}).issue==I::tempo);
        head="x";
    }
    std::vector<float> full(n*6),blocks(full.size());
    auto split=score;
    require(score.render(full.data(),n/2,{0,120}) && score.note()==1);
    const auto attack=score.attack();
    require(attack && score.render(full.data()+n/2,n/2,{.1,120}) && score.attack()==attack);
    require(score.render(full.data()+n,n,{.2,60}) && score.attack()==attack && score.note()==1);
    auto checkpoint=score;
    require(score.render(full.data()+2*n,n,{.3,60}) && score.note()==2 && score.attack()!=attack);
    require(score.render(full.data()+3*n,n,{.4,60}) && !score.note());
    require(score.render(full.data()+4*n,n*2,{.5,60}) && score.note()==3);
    require(full[n/2-1]==full[n/2] && full[2*n-1]==full[2*n]);
    for (unsigned j=0;j<blocks.size();) {
        const auto count=std::min(127u,(j<n?n:6*n)-j);
        const double beat=j<n?2.*j/hz:.2+double(j-n)/hz;
        require(split.render(blocks.data()+j,count,{beat,j<n?120.:60.}));
        j+=count;
    }
    require(full==blocks);
    require(checkpoint.render(blocks.data(),4*n,{.3,60}));
    require(std::equal(blocks.begin(),blocks.begin()+4*n,full.begin()+2*n));
    require(score.render(blocks.data(),n/4,{.35,60,true,true}) && score.note()==2);
    LiveFormantVoice reference;
    auto p=vowel.phone;
    p.ms=100;
    auto delivery=gesture;
    delivery.elapsedMs=50;
    require(reference.reset(hz) && reference.start(62,.8f,p) && reference.setDelivery(delivery));
    require(reference.render(full.data(),n/4) && std::equal(full.begin(),full.begin()+n/4,blocks.begin()));
    // A transport jump into a continued phone must chase the note clock
    // through the earlier tempo change, even when no initial attack is replayed.
    S chased;
    require(chased.prepare(hz,480,{{0,96,4,60,1,vowel,gesture},{96,192,4,60,1,vowel}},
            {},{{0,120},{96,60}}).issue==I::ok);
    require(chased.render(blocks.data(),n/4,{.3,60}) && chased.note()==4);
    delivery.elapsedMs=200;
    p.ms=200;
    require(reference.reset(hz) && reference.start(60,1,p) && reference.setDelivery(delivery));
    require(reference.render(full.data(),n/4) && std::equal(full.begin(),full.begin()+n/4,blocks.begin()));
    require(score.render(blocks.data(),n,{0,0,false}) && !score.note() && !score.attack());
    require(std::all_of(blocks.begin(),blocks.begin()+n,[](float x){return x==0;}));
    require(!score.render(blocks.data(),n,{0,0}) && !score.attack());
    S air;
    require(air.prepare(hz,480,{},{{0,144,.75,true,73}}).issue==I::ok);
    require(air.render(blocks.data(),n,{0,120}) && air.render(blocks.data()+n,n+1,{.2,60}));
    VocalBreath breath;
    require(breath.reset(hz) && breath.start(.75,true,2,73));
    for (unsigned j=0;j<2*n;++j) {
        const auto tick=j<n?j*(960./hz):96+(j-n)*(480./hz);
        require(blocks[j]==breath.sampleAt(tick/144));
    }
    require(blocks[2*n]==0 && *std::max_element(blocks.begin(),blocks.begin()+n)>.001f);
    {
        LiveFormantVoice::Delivery late{{},{},{},{1,50,140}};
        S tied;
        require(tied.prepare(hz,480,{{0,48,7,60,.75f,vowel},
            {48,144,7,60,.75f,vowel,late,true}}).issue==I::ok);
        LiveFormantVoice direct;
        auto v=vowel.phone;
        v.ms=50;
        require(direct.reset(hz) && direct.start(60,.75f,v) && direct.render(full.data(),n/2));
        v.ms=100;
        require(direct.articulate(v) && direct.setDelivery(late) && direct.render(full.data()+n/2,n));
        require(tied.render(blocks.data(),n+n/2,{0,120}) && tied.attack()==1);
        require(std::equal(full.begin(),full.begin()+n+n/2,blocks.begin()));
    }
    std::cout<<"PASS score transport "<<hz<<" held tempo, gesture chase, breath, restore and stop\n";
}

static void keyboardChecks(unsigned hz,const LiveVocalMixer::Sequence& seq,
                           const LiveVocalMixer::Source* parts,const std::vector<unsigned>& edges) {
    using K=LiveVocalKeyboard;
    using Msg=K::Message;
    using M=K::Mixer;
    using I=K::Issue;
    auto keyboard=std::make_unique<K>();
    auto ref=std::make_unique<M>();
    require(keyboard->reset(hz) && ref->reset(hz));
    const M::Source vowel{{{760,1200,2600},"",200}};
    K::Delivery d{{},{.8,19800,20400},{},{},20000};
    const K::Patch first{&vowel,nullptr,d};
    const K::Patch second{nullptr,&seq,{{},{.5,19000,22000}}};
    const Msg start[]={Msg::bind(1,60,first),Msg::midi({0x90,60,100})};
    require(keyboard->dispatchFrame(start,2).issue==I::ok);
    auto id=keyboard->attack(1,60);
    M::Event on{0x90,60,100,&vowel,&d};
    require(id && ref->dispatchFrame(&on,1).issue==I::ok);
    std::vector<float> a(hz),b(hz);
    auto compare=[&](unsigned n) {
        require(keyboard->render(a.data(),n) && ref->render(b.data(),n));
        require(std::equal(a.begin(),a.begin()+n,b.begin()));
    };
    compare(hz/20);
    const auto change=Msg::bind(1,60,second);
    const Msg broken[]={change,Msg::midi({0x90,61,127})};
    auto error=keyboard->dispatchFrame(broken,2);
    require(error.issue==I::source && error.index==1 && keyboard->attack(1,60)==id);
    compare(57);
    require(keyboard->dispatchFrame(&change,1).issue==I::ok && keyboard->attack(1,60)==id);
    auto held=second.delivery;
    held.elapsedMs=d.elapsedMs;
    for (unsigned i=0;i<3;++i) {
        require(ref->articulate(id,parts[i]));
        if (!i) require(ref->setDelivery(id,held));
        compare(edges[i+1]-edges[i]);
    }
    const auto unbind=Msg::unbind(1,60);
    require(keyboard->dispatchFrame(&unbind,1).issue==I::ok);
    require(keyboard->dispatchFrame(start+1,1).issue==I::source);
    compare(71);
    const auto token=keyboard->selectSinger(1);
    require(token && !keyboard->attack(1,60) && keyboard->dispatchFrame(&change,1).issue==I::stale);
    const Msg bind=Msg::bind(1,60,first,token);
    M::Event strike{0x90,60,100};
    strike.selection=token;
    auto trigger=Msg::midi(strike);
    require(keyboard->dispatchFrame(&trigger,1).issue==I::source);
    require(keyboard->dispatchFrame(&bind,1).issue==I::ok && keyboard->reset(hz));
    require(keyboard->dispatchFrame(start+1,1).issue==I::source);
    require(ref->reset(hz) && keyboard->dispatchFrame(start,2).issue==I::ok);
    require(ref->dispatchFrame(&on,1).issue==I::ok);
    compare(hz/20);
    d.elapsedMs=0;
    require(keyboard->dispatchFrame(start+1,1).issue==I::ok && ref->dispatchFrame(&on,1).issue==I::ok);
    compare(hz/20);
    auto invalid=first;
    invalid.delivery.vibrato.endMs=2097152;
    auto bad=Msg::bind(1,60,invalid);
    require(keyboard->dispatchFrame(&bad,1).issue==I::delivery);
    compare(33);
    auto breath=Msg::breath(2,{.7,true,hz/4,42});
    require(keyboard->dispatchFrame(&breath,1).issue==I::ok && ref->breath(2,.7,true,hz/4,42));
    compare(hz/5);
    const Msg batch[]={Msg::bind(1,62,first),Msg::midi({0x90,62,90}),Msg::midi({0x80,60,0})};
    const M::Event direct[]={{0x80,60,0},{0x90,62,90,&vowel,&first.delivery}};
    require(keyboard->dispatchFrame(batch,3).issue==I::ok && ref->dispatchFrame(direct,2).issue==I::ok);
    compare(hz/8);
    std::cout<<"PASS key binding "<<hz<<" held K Y AA, rollback, singer, seek, breath and release\n";
}

static void mixedBankChecks() {
    using A=ArpabetMora::Issue;
    using B=ArpabetBank::Issue;
    using L=VocalLine;
    std::vector<unsigned char> raw(18000);
    for (unsigned i=0;i<raw.size()/2;++i) {
        const auto word=uint16_t(std::lround(10000*std::sin(6.283185307179586*220*i/48000)));
        raw[2*i]=uint8_t(word); raw[2*i+1]=uint8_t(word>>8);
    }
    auto packet=VocalSample::packet48(raw.data(),raw.size(),48000);
    ArpabetBank bank("test-voice","r1");
    require(bank.add("AA",packet.data(),packet.size())==B::tuning);
    require(bank.add("AA1",packet.data(),packet.size())==B::symbol);
    for (auto token:{"AA","NG","M","AY"})
        require(bank.add(token,packet.data(),packet.size(),57)==B::added);
    require(bank.add("AA",packet.data(),packet.size(),57)==B::duplicate);
    for (auto token:{"K","Y","T"})
        require(bank.add(token,packet.data(),packet.size())==B::added);
    require(bank.id()=="test-voice" && bank.version()=="r1");
    for (unsigned i=0;i<raw.size()/2;++i) {
        const auto word=uint16_t(std::lround(5000*std::sin(6.283185307179586*220*i/48000)));
        raw[2*i]=uint8_t(word); raw[2*i+1]=uint8_t(word>>8);
    }
    auto half=VocalSample::packet48(raw.data(),raw.size(),48000);
    require(bank.add("AE",half.data(),half.size(),57)==B::added);
    std::fill(packet.begin(),packet.end(),0);
    L::Sound sound;
    require(bank.resolve("AA",sound) && !bank.resolve("unknown",sound));
    const FormantLyric kya{"客","きゃ","ja"};
    auto pending=planArpabetMora(kya,{"ja",0},48000,9600);
    require(pending.issue==A::approval && pending.plan.rows.empty());
    require(pending.tokens==std::vector<std::string>({"K","Y","AA"}));
    require(planArpabetMora({"くぁ",{},"ja"},{"a",0},48000,9600).tokens==
            std::vector<std::string>({"K","W","AA"}));
    require(planArpabetMora({"くゎ",{},"ja"},{"a",0},48000,9600).issue==A::reading);
    require(planArpabetMora({"x",{},"ja","ipa",{"?","a"}},{"a",0},48000,9600).issue==A::onset);
    require(planArpabetMora(kya,{"ja",0},48000,480,true).issue==A::timing);
    require(planArpabetMora(kya,{"ja",0},48000,480,true,{0,120,240,480}).issue==A::ready);
    for (unsigned hz:{44100u,48000u,96000u}) {
        const unsigned gate=hz/5;
        {
            // A 220 Hz source at its original key. Start the new vowel
            // about half a cycle out of phase and compare to a continued hold.
            LiveFormantVoice player;
            require(player.reset(hz) && player.startRecorded(57,.8,sound,gate));
            std::vector<float> prefix(hz/40),continued(hz/50),joined(hz/50);
            require(player.render(prefix.data(),unsigned(prefix.size())));
            auto anchor=player;
            auto reference=player;
            require(player.articulateRecorded(sound,gate) && player.attack()==reference.attack());
            require(reference.render(continued.data(),unsigned(continued.size())));
            require(player.render(joined.data(),unsigned(joined.size())));
            require(joined.front()==prefix.back());
            double err=0,energy=0;
            for (unsigned j=hz/100;j<joined.size();++j) {
                err+=std::pow(joined[j]-continued[j],2);
                energy+=std::pow(continued[j],2);
            }
            std::cout<<"PASS anchored phase "<<hz<<" relative RMS "<<std::sqrt(err/energy)<<"\n";
            require(energy>.01 && err<energy*.0025);
            // Inspect the gain of the same waveform at two different levels.
            // Disable all but the first splice frame to isolate timbre blending.
            L::Sound quiet;
            require(bank.resolve("AE",quiet));
            quiet.splice=1;
            auto blend=anchor;
            require(blend.articulateRecorded(quiet,gate));
            require(blend.render(joined.data(),unsigned(joined.size())));
            const unsigned length=2*unsigned(std::lround(hz*.005));
            double residual=0;
            for (unsigned j=1;j<joined.size();++j) {
                const double expected=continued[j]*(1-.5*std::min(1.,double(j)/length));
                residual+=std::pow(joined[j]-expected,2);
            }
            require(residual<energy*.01);
            require(anchor.articulateRecorded(quiet,gate) && anchor.render(joined.data(),length/3));
            auto checkpoint=anchor;
            require(anchor.articulateRecorded(sound,gate) && checkpoint.articulateRecorded(sound,gate));
            require(anchor.render(joined.data(),length,-1.5));
            require(checkpoint.render(continued.data(),31,-1.5) &&
                    checkpoint.render(continued.data()+31,length-31,-1.5));
            require(std::equal(joined.begin(),joined.begin()+length,continued.begin()));
            std::cout<<"PASS cycle blend "<<hz<<" interrupted, frames "<<length<<"\n";

        }
        scoreGestureChecks(hz);
        liveScoreChecks(hz,bank);
        {
            // Resolve a whole word, then play its opening and final release
            // from a host bank with a different key on the second note.
            LexiconKey key{"demo","1","a"};
            auto entry=splitEnglishWord(key,"en","kite",{"K","AY1","T"});
            auto phrase=alignLyricPhrase("Kite",{{"Kite",{},"en"}},key,{entry.entry});
            auto assigned=assignLyricNotes(phrase,{{"u"}},{{"n1",0},{"n2",480}},
                                           {{{"u"},{"n2","n1"}}});
            require(assigned.issue==LyricAssignment::Issue::ok);
            using S=LiveVocalScore;
            std::vector<S::Phone> events;
            L::Sound samples[4];
            for (unsigned i=0;i<2;++i) {
                const auto& row=assigned.rows[i];
                auto split=planLyricFrames(hz,gate,phrase,row);
                require(split.timing.issue==PhoneAllocation::Issue::none && split.slots.size()==2);
                for (unsigned j=0;j<2;++j) {
                    auto& sound=samples[2*i+j];
                    const auto& slot=split.slots[j];
                    const auto& part=row.parts[slot.part];
                    require(bank.resolve(part.symbols[slot.first],sound));
                    if (sound.join==L::Join::vowel) sound.stress=part.stress;
                    const auto first=gate*i+split.timing.edges[j],end=gate*i+split.timing.edges[j+1];
                    events.push_back({double(first),double(end),i+1,60+int(i),.8f,{{},&sound}});
                }
            }
            S score;
            require(score.prepare(hz,hz,events).issue==S::Issue::ok);
            std::vector<float> data(gate);
            for (unsigned i=0;i<2;++i) {
                require(score.render(data.data(),gate,{i*.2,60}) && score.note()==i+1);
                require(*std::max_element(data.begin(),data.end())>.001f);
            }
            std::cout<<"PASS lyric PCM "<<hz<<" split gate and final stop\n";
        }

        auto jp=planArpabetMora(kya,{"ja",0},hz,gate,true);
        require(jp.issue==A::ready && jp.source.pronunciation=="きゃ" && jp.ipa.symbols[0]=="kʲ");
        require(jp.timing.edges[1]==unsigned(std::lround(.042*hz)));
        require(jp.timing.edges[2]==unsigned(std::lround(.074*hz)));
        auto nasal=planArpabetMora({"ん",{},"ja"},{"n",480},hz,gate,true);
        require(nasal.tokens==std::vector<std::string>({"NG"}));
        auto word=splitEnglishWord({"test","1","a"},"en","time",{"T","AY1","M"});
        auto en=planEnglishMelisma(word,0,{{"en",960}});
        std::vector<L::Gate> gates={{&jp.plan,0,0,gate,60,1,jp.timing},
            {&nasal.plan,0,gate,2*gate,61,1,nasal.timing},
            {&en,0,2*gate,3*gate,62,1,planEnglishPhoneFrames(hz,gate,en,0)}};
        {
            using S=LiveVocalScore;
            S score,manual;
            const std::vector<S::Tempo> tempos={{0,120},{96,60}};
            require(score.prepareGates(hz,480,gates,bank,tempos).issue==S::Issue::ok);
            auto bad=gates;
            bad[0].timing.edges[1]=bad[0].timing.edges[2];
            require(score.prepareGates(hz,480,bad,bank,tempos).issue==S::Issue::phone);
            require(score.prepareGates(hz,480,gates,bank,{}).issue==S::Issue::tempo);
            auto missing=score.prepareGates(hz,480,gates,[&](unsigned i,const L::Gate& g,unsigned j,L::Sound& s){
                return !(i==2 && j==1) && bank(i,g,j,s);
            },tempos);
            require(missing.issue==S::Issue::missing && missing.index==2 && missing.part==1);
            std::vector<S::Phone> phones;
            L::Sound sounds[7];
            for (unsigned i=0;i<3;++i) {
                const auto& g=gates[i];
                auto tick=[&](unsigned j) {
                    return (i?48.+96.*i:0.)+double(g.timing.edges[j])*(i?480:960)/hz;
                };
                for (unsigned j=0;j+1<g.timing.edges.size();++j) {
                    auto& sound=sounds[phones.size()];
                    require(bank(i,g,j,sound));
                    phones.push_back({tick(j),!i && j==2?144.:tick(j+1),i+1,g.key,g.velocity,{{},&sound}});
                }
            }
            require(manual.prepare(hz,480,phones,{},tempos).issue==S::Issue::ok);
            std::vector<float> x(3*gate),y(x.size());
            for (auto* p:{&score,&manual}) {
                auto data=p==&score?x.data():y.data();
                require(p->render(data,gate/2,{0,120}) && p->note()==1);
                require(p->render(data+gate/2,gate/2,{.2,60}) && p->note()==1);
                require(p->render(data+gate,gate,{.3,60}) && p->note()==2);
                require(p->render(data+2*gate,gate,{.5,60}) && p->note()==3);
            }
            require(x==y && *std::max_element(x.begin(),x.end())>.001f);
            require(score.render(x.data(),1,{.7,60}) && !score.note());
            require(score.render(x.data(),1,{.3,60,true,true}) && score.note()==2);
            std::cout<<"PASS gate transport "<<hz<<" seven phone PCM, tempo, seek and missing source\n";
        }
        auto line=std::make_unique<L>();
        {
            using M=LiveVocalMixer;
            M::Sequence seq;
            require(seq.prepare(hz,gates[0],bank));
            auto bad=gates[0];
            bad.timing.edges[1]=bad.timing.edges[2];
            require(!seq.prepare(hz,bad,bank));
            M m;
            require(m.reset(hz));
            M::Event event{0x90,60,127,nullptr,nullptr,0,&seq};
            require(m.dispatchFrame(&event,1).issue==M::Issue::ok);
            const auto id=m.attack(1,60);
            M manual;
            require(id && manual.reset(hz));
            L::Sound sounds[3];
            M::Source parts[3];
            const auto& edges=jp.timing.edges;
            for (unsigned i=0;i<3;++i) {
                require(bank(0,gates[0],i,sounds[i]));
                parts[i]={{},sounds+i,edges[i+1]-edges[i]};
            }
            keyboardChecks(hz,seq,parts,edges);
            M::Event single{0x90,60,127,&parts[0]};
            require(manual.dispatchFrame(&single,1).issue==M::Issue::ok);
            const unsigned lead=hz/100;
            std::vector<float> x(2*gate),y(2*gate);
            auto original=m;
            require(m.render(x.data(),lead) && manual.render(y.data(),lead));
            require(!m.followTempo(id,1,2) && !m.retimeRecorded(id,gate));
            require(m.followTempo(id,2*gate-lead,2) &&
                    manual.retimeRecorded(manual.attack(1,60),2*edges[1]-lead));
            require(m.render(x.data()+lead,2*gate-lead) && manual.render(y.data()+lead,2*edges[1]-lead));
            for (unsigned i=1;i<3;++i) {
                parts[i].frames*=2;
                require(manual.articulate(manual.attack(1,60),parts[i]));
                require(manual.render(y.data()+2*edges[i],parts[i].frames));
                require(x[2*edges[i]]==x[2*edges[i]-1]);
            }
            require(x==y && m.attack(1,60)==id);
            require(original.render(x.data(),lead));
            M::Event off{0x80,60,0};
            require(original.dispatchFrame(&off,1).issue==M::Issue::ok);
            require(original.render(x.data(),gate) && x[gate-1]==0 && !original.attack(1,60));
            std::cout<<"PASS mixed sequence "<<hz<<" automatic K Y AA, tempo and early stop\n";
        }
        require(line->prepare(hz,gates,bank).issue==L::Issue::ready);
        std::vector<float> full(3*gate);
        require(line->render(full.data(),3*gate));
        require(std::all_of(full.begin(),full.end(),[](float x){return std::isfinite(x);}));
        for (unsigned i=0;i<3;++i)
            require(std::any_of(full.begin()+i*gate,full.begin()+(i+1)*gate,[](float x){return x>.02f;}));
        require(full[gate]==full[gate-1] && full[2*gate]==full[2*gate-1]);
        ArpabetBank empty("different","r2");
        auto failure=line->prepare(hz,gates,empty);
        require(failure.issue==L::Issue::missing && !failure.gate && !failure.phone);
        require(line->seek(gate));
        std::vector<float> replay(2*gate);
        require(line->render(replay.data(),2*gate) && std::equal(replay.begin(),replay.end(),full.begin()+gate));
        auto unstressed=en;
        unstressed.stress=LexicalStress::unspecified;
        gates[2].plan=&unstressed;
        require(line->prepare(hz,gates,bank).playable());
        require(line->seek(2*gate) && line->render(replay.data(),gate));
        const auto t=gates[2].timing.edges;
        require(std::equal(replay.begin(),replay.begin()+t[1],full.begin()+2*gate));
        require(!std::equal(replay.begin()+t[1],replay.begin()+t[2],full.begin()+2*gate+t[1]));
        require(std::equal(replay.begin()+t[2]+hz/100,replay.begin()+gate,full.begin()+2*gate+t[2]+hz/100));
        auto vowel=planEnglishMelisma(splitEnglishWord({"test","1","a"},"en","ah",{"AA1"}),0,{{"a",0}});
        L::Gate one{&vowel,0,0,gate,57,1,planEnglishPhoneFrames(hz,gate,vowel,0)};
        one.accent={hz,0,gate,.5};
        require(line->prepare(hz,{one},bank).playable());
        require(line->render(full.data(),gate));
        one.accent={};
        require(line->prepare(hz,{one},bank).playable() && line->render(replay.data(),gate));
        require(!std::equal(replay.begin(),replay.begin()+gate,full.begin()));
        std::cout<<"PASS mixed bank "<<hz<<" K Y AA, NG, T AY M, missing singer and replay\n";
    }
}

static void vocalLineChecks() {
    using L=VocalLine;
    using I=L::Issue;
    std::vector<unsigned char> raw(48000*2);
    for (unsigned i=0;i<48000;++i) {
        const auto w=uint16_t(std::lround(13000*std::sin(6.283185307179586*220*i/48000)));
        raw[2*i]=uint8_t(w); raw[2*i+1]=uint8_t(w>>8);
    }
    const auto packet=VocalSample::packet48(raw.data(),raw.size(),48000);
    auto body=VocalSample::prepare(packet.data(),packet.size(),57,false);
    auto finite=body;
    finite.frames=2400;
    body.loopStart=3600; body.loopEnd=47000; body.blend=480;
    using S=VowelSpectrum;
    const S spectrum(S::PeriodRange::fixed,body,S::Mode::tracking,S::Traversal{4000,31000,9600,true});
    auto word=splitEnglishWord({"fixture","1","a"},"en","time",{"T","AY1","M"});
    auto plan=planEnglishMelisma(word,0,{{"c",960},{"b",480},{"a",0}});
    for (unsigned hz:{44100u,48000u,96000u}) {
        auto line=std::make_unique<L>();
        std::vector<L::Gate> gates;
        const unsigned first=hz/4,second=hz/2;
        for (unsigned i=0;i<3;++i) {
            const unsigned begin=i==0?0:i==1?first:second;
            const unsigned end=i==0?first:i==1?second:hz;
            gates.push_back({&plan,i,begin,end,int(57+i),1,planEnglishPhoneFrames(hz,end-begin,plan,i)});
        }
        bool missing=false;
        auto resolve=[&](unsigned i,const L::Gate& g,unsigned j,L::Sound& out) {
            if (missing && i==1) return false;
            if (g.plan->rows[g.row].symbols[j]=="T") out={finite,nullptr,L::Mode::timed};
            else out={body,&spectrum,L::Mode::traversal};
            return true;
        };
        const L::Verified saved{"voice-revision",packet.data(),packet.size()};
        require(line->prepare(hz,gates,resolve,"voice-revision",&saved).issue==I::ready);
        std::vector<float> full(hz+hz/8),part(full.size());
        require(line->render(full.data(),unsigned(full.size())));
        require(full[first]==full[first-1] && full[second]==full[second-1]);
        require(std::any_of(full.begin()+first,full.begin()+second,[](float x){return x>.05f;}));
        for (unsigned at:{0u,first-1,first,second+37,hz}) {
            require(line->seek(at));
            for (unsigned j=at;j<full.size();j+=113)
                require(line->render(part.data()+j,std::min(113u,unsigned(full.size())-j)));
            require(std::equal(full.begin()+at,full.end(),part.begin()+at));
        }
        std::vector<L::Breath> air{{0,first,.8,true,91},{first/2,first,0,false,17},
                                   {second,hz,.7,false,121}};
        require(line->prepare(hz,gates,resolve,{},nullptr,air).issue==I::ready);
        std::vector<float> breathMix(hz);
        require(line->render(breathMix.data(),hz));
        require(!std::equal(full.begin(),full.begin()+first/2,breathMix.begin()));
        require(std::equal(full.begin()+first/2,full.begin()+second,breathMix.begin()+first/2));
        require(!std::equal(full.begin()+second,full.begin()+hz,breathMix.begin()+second));
        for (auto at:{0u,first/4,second+100}) {
            require(line->seek(at));
            for (unsigned j=at;j<hz;j+=89)
                require(line->render(part.data()+j,std::min(89u,hz-j)));
            require(std::equal(part.begin()+at,part.begin()+hz,breathMix.begin()+at));
        }
        auto delayed=gates;
        for (auto& gate:delayed) { gate.first+=first; gate.end+=first; }
        require(line->prepare(hz,delayed,resolve,{},nullptr,air).playable() && line->frame()==0);
        require(line->render(part.data(),first));
        require(std::any_of(part.begin(),part.begin()+first/2,[](float x){return x!=0;}));
        require(std::all_of(part.begin()+first/2,part.begin()+first,[](float x){return x==0;}));
        require(line->seek(0) && line->control({0,1,VocalAction::expression,0,0}));
        require(line->render(part.data(),first));
        require(std::all_of(part.begin()+hz/100,part.begin()+first,[](float x){return x==0;}));
        auto badAir=air;
        badAir[1].first=badAir[0].first;
        require(line->prepare(hz,gates,resolve,{},nullptr,badAir).issue==I::breath);
        // A note-wide curve starts on the finite consonant's clock.
        // The consonant ignores pitch. The vowel enters at the elapsed point.
        VocalPitchCurve curve{{{0,0},{first,180}},hz,0,first,true};
        auto expressive=[&](unsigned i,const L::Gate& g,unsigned j,L::Sound& out) {
            if (!resolve(i,g,j,out)) return false;
            if (i==0 && j==0) out.curve=&curve;
            return true;
        };
        gates.front().scaleGestures=true;
        require(line->prepare(hz,gates,expressive).issue==I::ready);
        require(line->render(part.data(),first));
        const auto split=gates[0].timing.edges[1];
        require(std::equal(full.begin(),full.begin()+split,part.begin()));
        require(!std::equal(full.begin()+split,full.begin()+first,part.begin()+split));
        const auto probe=part.at(split+120);
        require(line->seek(split+120) && line->render(part.data(),1) && part.front()==probe);
        gates.front().accent={hz,0,first,.7};
        require(line->prepare(hz,gates,expressive).playable() && line->render(part.data(),first));
        require(!std::equal(full.begin(),full.begin()+split,part.begin()));
        auto malformed=curve;
        malformed.points[1].cents=std::nan("");
        auto invalid=[&](unsigned i,const L::Gate& g,unsigned j,L::Sound& out) {
            if (!expressive(i,g,j,out)) return false;
            if (out.curve) out.curve=&malformed;
            return true;
        };
        require(line->prepare(hz,gates,invalid,saved.binding,&saved).issue==I::sound);
        gates.front().accent={};
        require(line->prepare(hz,gates,resolve).playable() && line->seek(first));
        VocalEvent bend{};
        require(vocalMidi(bend,0,0xe0,127,127) && line->control(bend));
        require(line->render(part.data(),first) && !std::equal(part.begin(),part.begin()+first,full.begin()+first));
        missing=true;
        const auto cursor=line->frame();
        const auto absent=line->prepare(hz,gates,resolve);
        require(!absent.playable() && absent.issue==I::missing && absent.gate==1 && absent.phone==0);
        require(line->prepare(hz,gates,resolve,"stale",&saved).issue==I::binding);
        auto wrong=gates;
        wrong.back().end--;
        wrong.back().timing.edges.back()--;
        require(line->prepare(hz,wrong,resolve,saved.binding,&saved).issue==I::range);
        wrong.front().timing.edges[1]=0;
        require(line->prepare(hz,wrong,resolve,saved.binding,&saved).issue==I::timing);
        require(line->frame()==cursor);
        auto fallback=line->prepare(hz,gates,resolve,saved.binding,&saved,air);
        require(fallback.playable() && fallback.issue==I::saved && fallback.gate==1 && !line->control(bend));
        require(line->seek(first) && line->render(part.data(),hz));
        for (unsigned j=0;j<hz;++j)
            require(part[j]==(first+j>=hz?0:body.at(double(first+j)*48000/hz)));

        // Two simultaneous owners of the same key. A late syllable must not
        // land on the other voice. The finite packet stays on its own clock.
        auto poly=std::make_unique<VocalPolyphony>();
        require(poly->reset(hz));
        VocalEvent a{0,4,VocalAction::on,57,.3f,finite};
        a.noteId=10;
        auto b=a; b.noteId=11; b.sample=body; b.spectrum=&spectrum;
        require(!poly->spliceTimedPhone(a,100,99,true));
        a.curve=&curve;
        require(!poly->dispatch(a));
        require(poly->spliceTimedPhone(a,100,hz/10,true) && poly->splicePhone(b,100,true));
        a.curve=nullptr;
        require(poly->render(part.data(),128));
        require(poly->retimePhone(4,57,hz/20,10) && poly->retimePhone(4,57,hz/4,11));
        require(!poly->retimePhone(4,57,100,12));
        a.sample=body; a.spectrum=&spectrum;
        require(poly->splicePhone(a,100));
        VocalEvent off{0,4,VocalAction::off,57}; off.noteId=10;
        require(poly->dispatch(off) && !poly->splicePhone(a,100));
        require(poly->spliceTimedPhone(VocalEvent{0,4,VocalAction::on,57,1,finite,0,11},100,hz/10));
        require(poly->render(part.data(),hz/20) && poly->splicePhone(b,100));
        std::cout<<"PASS vocal line "<<hz<<" gates, breath, seek, bend, saved PCM, poly IDs\n";
    }
}

static void recordedArticulation() {
    using Plan=RecordedArticulation;
    using Kind=PitchGesture::Kind;
    constexpr unsigned prefix=3840,voice=7200;
    std::vector<unsigned char> raw(2*(prefix+voice+14400));
    auto make=[&](unsigned hz) {
        unsigned seed=12;
        for (unsigned i=0;i<prefix+voice;++i) {
            seed=seed*1664525u+1013904223u;
            const int x=i<prefix ? (i<480?0:int(seed>>20)-2048) :
                int(16000*std::sin(6.283185307179586*hz*(i-prefix)/48000.));
            raw[2*i]=uint8_t(x);
            raw[2*i+1]=uint8_t(uint16_t(x)>>8);
        }
        return VocalSample::packet48(raw.data(),raw.size(),48000);
    };
    const auto a=make(220),b=make(330);
    const auto x=Plan::analyze(a.data(),a.size(),prefix);
    const auto y=Plan::analyze(b.data(),b.size());
    require(x.issue==Plan::Issue::none && y.issue==Plan::Issue::none);
    {
        using M=RecordedMora;
        using I=M::Issue;
        FormantBank profile{"demo","1","front","1",{{"a",{770,1230,2650}},{"i",{300,2250,3050}},
            {"u",{330,860,2300}},{"e",{490,1960,2800}},{"o",{500,940,2490}}}};
        auto engine=FormantInstrument::prepare(profile);
        bool haveCV=true;
        auto lookup=[&](const std::string& head,const std::string& vowel) {
            if (head=="k" && vowel=="a" && haveCV) return CVRecording{a.data(),a.size(),x};
            if (head.empty() && (vowel=="a" || vowel=="i")) return CVRecording{b.data(),b.size(),y};
            return CVRecording{};
        };
        {
            using E=RecordedEnglishSyllable;
            using R=E::Route;
            E first,last;
            bool invalid=false,body=true;
            auto cv=[&](const std::string& h,const std::string& v) {
                if (body && h.empty() && v=="ɴ") return CVRecording{a.data(),a.size(),x};
                return lookup(h,v);
            };
            auto burst=[&](unsigned,const char* ipa)->std::optional<VocalStop::Burst> {
                const std::string_view symbol=ipa;
                if (symbol=="t" || symbol=="s")
                    return VocalStop::Burst{x.sample,480,3000,invalid?2999u:prefix,ipa};
                if (symbol=="m" && body)
                    return VocalStop::Burst{VocalSample::prepare(a.data(),a.size(),57,false),
                                            prefix,prefix+2400,prefix+2400,ipa};
                return std::nullopt;
            };
            const auto lights=planEnglishMelisma(splitEnglishWord({"demo","1","a"},"en","lights",
                {"L","AY1","T","S"}),0,{{"one",0}});
            const auto time=planEnglishMelisma(splitEnglishWord({"demo","1","a"},"en","time",
                {"T","AY1","M"}),0,{{"two",480}});
            const auto fps=48000u;
            const std::vector<unsigned> written{0,2000,10000,11500,14400};
            require(first.prepare(lights,0,fps,14400,57,cv,burst,{}).issue==E::Issue::approval);
            M::Options policy{true,true,false,engine.get(),42};
            auto status=first.prepare(lights,0,fps,14400,57,cv,burst,policy,written);
            require((status.issue==E::Issue::ready && status.routes==std::vector<R>{
                    R::generated,R::vowel,R::release,R::release}));
            auto g=first.gate(0,.8f);
            require((g.timing.edges.size()==6 && g.timing.edges[1]==2000 &&
                    g.timing.edges[3]==10000 && g.timing.edges[4]==11500 &&
                    g.plan->rows[0].symbols==std::vector<std::string>{"l","a","i","t","s"}));
            for (unsigned j:{3u,4u}) {
                VocalLine::Sound sound;
                require(first(0,g,j,sound) && sound.mode==VocalLine::Mode::timed &&
                        sound.sample.frames==g.timing.edges[j+1]-g.timing.edges[j] && !sound.sample.blend);
            }
            invalid=true;
            status=first.prepare(lights,0,fps,14400,57,cv,burst,policy,written);
            require(status.issue==E::Issue::recording && status.phone==2 && first.gate(0,.8f).plan==g.plan);
            invalid=false;
            require(first.prepare(lights,0,fps,14400,57,cv,burst,policy,{0,2,2,3,14400}).issue==E::Issue::timing);
            body=false;
            status=last.prepare(time,0,fps,14400,57,cv,burst,policy);
            require(status.issue==E::Issue::ready && status.routes.back()==R::generated);
            body=true;
            status=last.prepare(time,0,fps,14400,57,cv,burst,policy);
            require(status.issue==E::Issue::ready && status.routes.back()==R::nasalAttack);
            E shifted;
            require(shifted.prepare(time,0,fps,14400,60,cv,burst,policy).issue==E::Issue::ready);
            auto raised=shifted.gate(0,.8f);
            VocalLine::Sound tuned;
            require(shifted(0,raised,3,tuned) && tuned.sample.root==60 &&
                    tuned.sample.frames==raised.timing.edges[4]-raised.timing.edges[3]);
            unsigned crossing=0,periods=0;
            for (unsigned j=1;j<tuned.sample.frames;++j)
                if (tuned.sample.at(j-1)<0 && tuned.sample.at(j)>=0) {
                    if (crossing) {
                        require(j-crossing>=182 && j-crossing<=185);
                        ++periods;
                    }
                    crossing=j;
                }
            require(periods>=2);
            status=shifted.prepare(time,0,fps,14400,63,cv,burst,policy);
            require(status.issue==E::Issue::recording && status.phone==2 && shifted.gate(0,.8f).plan==raised.plan);
            auto h=last.gate(14400,.8f);
            require((h.plan->rows[0].symbols==std::vector<std::string>{"t","a","i","m","ɴ"}));
            VocalLine::Sound sound;
            require(last(1,h,3,sound) && sound.sample.pcm==x.sample.pcm+2*prefix &&
                    sound.sample.frames<=1248 && sound.sample.frames==h.timing.edges[4]-h.timing.edges[3]);
            auto line=std::make_unique<VocalLine>();
            require(line->prepare(fps,{g,h},[&](unsigned i,const auto& gate,unsigned j,auto& out){
                return (i?last:first)(i,gate,j,out);
            }).issue==VocalLine::Issue::ready);
            std::vector<float> pcm(28800),tail(2400);
            require(line->render(pcm.data(),28800) && line->seek(26400) && line->render(tail.data(),2400) &&
                    std::equal(tail.begin(),tail.end(),pcm.begin()+26400));
            std::cout<<"PASS recorded syllable: lights/time finite releases, closed nasal and seek\n";
        }
        M single;
        M::Options opt;
        opt.allowCompression=true;
        for (unsigned hz:{44100u,48000u,96000u}) {
            const auto frames=hz*3/10;
            auto line=std::make_unique<VocalLine>();
            const FormantLyric kana{"display","か","ja"};
            const FormantLyric english{"kite",{},"en","arpabet",{"K","AY"}};
            haveCV=true;
            opt.approveMapping=false;
            opt.onsetModel=nullptr;
            auto result=single.prepare(kana,{"a",0},hz,frames,57,lookup,opt);
            require(result.issue==I::ready && !result.generatedOnset);
            require(line->prepare(hz,{single.gate(0,1)},single).playable());
            std::vector<float> dry(frames),hybrid(frames);
            require(line->render(dry.data(),frames));
            require(line->prepare(hz==48000?44100:48000,{single.gate(0,1)},single).issue==VocalLine::Issue::timing);
            {
                using Entry=VowelSpectrum::Entry;
                auto play=[&](M& mora,std::vector<float>& pcm) {
                    VocalLine::Sound s;
                    require(mora(0,mora.gate(0,1),0,s));
                    LiveFormantVoice player;
                    require(player.reset(hz) && player.startRecorded(57,.75,s,frames));
                    require(player.render(pcm.data(),frames));
                    return s;
                };
                std::vector<float> original(frames),shaped(frames);
                auto full=play(single,original);
                const unsigned at=unsigned((std::uint64_t(prefix+full.sample.frames-x.sample.frames)*hz+47999)/48000);
                require(at>1 && at<frames && std::abs(original[at]-original[at-1])<.00005f);
                M vowel,partial;
                auto policy=opt;
                policy.linked=true;
                require(vowel.prepare({"あ",{},"ja"},{"v",0},hz,frames,57,lookup,policy).issue==I::ready);
                const auto reference=play(vowel,original);
                policy.shapeMissingOnset=true;
                policy.seed=1397;
                require(partial.prepare(kana,{"q",0},hz,frames,57,lookup,policy).entry==Entry::splice);
                haveCV=false;
                for (auto head:{"k","s","m","hʲ","kʷ","ɡʷ"}) {
                    const auto kind=*head=='m'?Entry::soft:*head=='s' || *head=='h'?Entry::fricative:Entry::stop;
                    const auto r=partial.prepare({"test",{},"ja","ipa",{head,"a"}},{"q",0},hz,frames,57,lookup,policy);
                    require(r.issue==I::ready && r.entry==kind && !r.generatedOnset);
                    const auto s=play(partial,shaped);
                    require(s.sample.frames==reference.sample.frames &&
                            !std::memcmp(s.sample.pcm,reference.sample.pcm,s.sample.frames*2));
                    require(shaped!=original && std::equal(shaped.begin()+hz/6,shaped.end(),original.begin()+hz/6));
                    const auto q=partial.gate(0,1);
                    require(q.timing.edges.size()==2 && q.plan->rows[0].symbols[0]==std::string(head)+"a");
                    require(line->prepare(hz,{q},partial).playable() && line->render(hybrid.data(),frames));
                    const unsigned seek=hz/80;
                    require(line->seek(seek) && line->render(shaped.data(),frames-seek));
                    require(std::equal(shaped.begin(),shaped.end()-seek,hybrid.begin()+seek));
                    require(line->prepare(hz,{single.gate(0,1)},single).playable());
                }
                const auto prior=partial.gate(0,1).plan;
                require(partial.prepare({"test",{},"ja","ipa",{"?","a"}},{"q",0},hz,frames,57,lookup,policy).issue==I::onset);
                require(partial.prepare({"く",{},"ja"},{"q",0},hz,frames,57,lookup,policy).issue==I::missing);
                policy.onsetModel=engine.get();
                require(partial.prepare(kana,{"q",0},hz,frames,57,lookup,policy).issue==I::onset);
                require(partial.gate(0,1).plan==prior && line->render(dry.data(),frames));
                std::cout<<"PASS single entry "<<hz<<" splice, stop, fricative, soft and seek\n";
            }
            haveCV=false;
            require(single.prepare(kana,{"a",0},hz,frames,57,lookup,opt).issue==I::missing);
            require(single.prepare(english,{"b",0},hz,frames,57,lookup,opt).issue==I::approval);
            require(single.source()->text=="display" && line->seek(0));
            require(line->render(hybrid.data(),frames) && hybrid==dry);
            line.reset();
            opt.approveMapping=true;
            opt.onsetModel=engine.get();
            result=single.prepare(english,{"b",0},hz,frames,57,lookup,opt);
            require(result.issue==I::ready && result.generatedOnset && result.second=="i");
            const auto gate=single.gate(0,1);
            require(gate.timing.edges.size()==4 && gate.timing.edges[2]==hz/5);
            VocalLine::Sound first,body;
            require(single(0,gate,0,first) && single(0,gate,1,body));
            {
                using V=LiveFormantVoice;
                const V::Phone pure{{760,1200,2600},"",120};
                V live;
                require(live.reset(hz) && live.start(57,.75,pure));
                const auto token=live.attack();
                require(token && live.setDelivery({{.8},{.9,30,300},{.7,200,300,true},{.8},0}));
                require(live.render(dry.data(),hz/10));
                const auto before=dry[hz/10-1];
                auto invalid=body;
                invalid.sample.pcm=first.sample.pcm;
                require(!live.articulateRecorded(invalid,hz/10) && live.attack()==token);
                require(live.articulateRecorded(body,hz/10) && !live.retime(120));
                auto state=live;
                require(live.render(dry.data(),hz/10) && dry.front()==before);
                for (unsigned k=0;k<hz/10;k+=127)
                    require(state.render(hybrid.data()+k,std::min(127u,hz/10-k)));
                require(std::equal(dry.begin(),dry.begin()+hz/10,hybrid.begin()));
                require(live.articulate(pure) && live.attack()==token);
                require(live.render(hybrid.data(),hz/10) && hybrid.front()==dry[hz/10-1]);
                require(state.articulate(pure) && state.render(dry.data(),hz/10,0,1,0));
                require(!std::equal(dry.begin(),dry.begin()+hz/10,hybrid.begin()));
                require(live.startRecorded(57,.5,first,hz/20,true));
                auto next=live.attack();
                require(next!=token && !live.release(token) && live.render(dry.data(),100));
                require(live.retimeRecorded(500) && live.render(dry.data(),501) && dry[500]==0);
                require(!live.retimeRecorded(400) && live.articulateRecorded(body,hz/2));
                require(live.retimeRecorded(hz/2) && live.attack()==next && live.render(dry.data(),frames));
                require(live.render(dry.data(),frames));
                const auto length=live.release(next);
                require(length==unsigned(std::lround(.044*hz)) && !live.articulate(pure));
                require(live.render(dry.data(),length) && !live.active() && dry[length-1]==0);
                VocalPitchCurve curve{{{0,80},{hz/5,-100}},hz,0,hz/5,true};
                auto curved=body;
                curved.curve=&curve;
                require(live.reset(hz) && live.startRecorded(57,.75,curved,hz/10));
                require(live.attack()!=next && !live.release(next) && live.render(dry.data(),hz/10));
                require(!live.articulateRecorded(curved,hz/10) && live.articulate(pure));
                require(live.render(dry.data(),hz/10));
                require(state.reset(hz) && state.startRecorded(57,.75,body,hz/10));
                require(state.render(hybrid.data(),hz/10) && state.articulate(pure));
                require(state.render(hybrid.data(),hz/10));
                require(!std::equal(dry.begin()+hz/20,dry.begin()+hz/10,hybrid.begin()+hz/20));
                for (unsigned gap:{0u,hz/100,hz/50}) {
                    require(live.reset(hz) && live.startRecorded(57,.75,body,hz/5));
                    require(live.render(dry.data(),hz/5));
                    if (gap) require(live.release()>gap && live.render(dry.data(),gap));
                    auto manual=live;
                    require(live.start(69,.75,pure,true) && manual.start(57,.75,pure,true));
                    const auto lengthFrames=unsigned(std::lround(hz*.022));
                    require(live.render(dry.data(),lengthFrames+10));
                    for (unsigned j=0;j<lengthFrames+10;++j) {
                        const auto u=gap>hz*.012?1.:std::min(1.,double(j)/lengthFrames);
                        require(manual.render(hybrid.data()+j,1,12*u*u*(3-2*u)));
                        require(std::abs(dry[j]-hybrid[j])<1.e-6);
                    }
                }
                {
                    using Pool=LiveVocalMixer;
                    Pool pool;
                    const Pool::Source cv{{},&body,hz/5},model{pure};
                    const Pool::Event duet[]={{0x90,57,96,&cv},{0x91,57,92,&model}};
                    require(pool.reset(hz) && pool.dispatchFrame(duet,2).issue==Pool::Issue::ok);
                    const auto lower=pool.attack(1,57),upper=pool.attack(2,57);
                    require(pool.render(dry.data(),hz/10));
                    require(pool.articulate(lower,model) && pool.articulate(upper,cv));
                    require(pool.retimeRecorded(upper,hz/6) && !pool.retimeRecorded(lower,hz/6));
                    require(pool.render(hybrid.data(),hz/10) && hybrid.front()==dry[hz/10-1]);
                    require(pool.attack(1,57)==lower && pool.attack(2,57)==upper);
                }
                std::cout<<"PASS mixed live "<<hz<<" attack, timbre, curve, delivery and release\n";
            }
            require(first.mode==VocalLine::Mode::timed && !first.sample.blend);
            require(body.sample.frames==y.sample.frames-y.voiced48 &&
                !std::memcmp(body.sample.pcm,y.sample.pcm+2*y.voiced48,body.sample.frames*2));
            line=std::make_unique<VocalLine>();
            require(line->prepare(hz,{gate},single).playable() && line->render(hybrid.data(),frames));
            for (auto edge:{gate.timing.edges[1],gate.timing.edges[2]})
                require(hybrid[edge]==hybrid[edge-1]);
            require(hybrid!=dry && line->seek(gate.timing.edges[1]));
            const auto start=gate.timing.edges[1];
            require(line->render(dry.data(),frames-start));
            require(std::equal(hybrid.begin()+start,hybrid.end(),dry.begin()));
            line.reset();
            haveCV=true;
            result=single.prepare(english,{"b",0},hz,frames,57,lookup,opt);
            require(result.issue==I::ready && !result.generatedOnset && single.gate(0,1).timing.edges.size()==3);
            std::cout<<"PASS CV gate "<<hz<<" exact, absent, generated onset and recorded offglide\n";
        }
    }
    require(x.sample.root==57 && y.sample.root==64 && x.voiced48==prefix);
    require(x.attack48>=384 && x.attack48<480 && x.last48<prefix+voice+960);
    require(Plan::analyze(a.data(),a.size(),UINT32_MAX).issue==Plan::Issue::boundary);
    require(Plan::analyze(a.data(),a.size()-1).issue==Plan::Issue::packet);
    auto silent=a;
    std::fill(silent.begin()+24,silent.end(),0);
    require(Plan::analyze(silent.data(),silent.size()).issue==Plan::Issue::silent);
    std::fill(silent.begin()+24,silent.end(),1);
    require(Plan::analyze(silent.data(),silent.size()).issue==Plan::Issue::periodicity);
    BankNote::Pickup storage;
    const auto roomy=x.fitGate(a.data(),a.size(),9600,false,storage);
    require(roomy.voiced48==prefix && storage.packet==a);
    const auto linked=x.fitGate(a.data(),a.size(),7200,true,storage);
    require(linked.voiced48<=3600 && linked.attack48==0 && !storage.compressed);
    const auto saved=storage.packet;
    bool denied=false;
    try { x.fitGate(a.data(),a.size(),3456,true,storage); }
    catch (const std::invalid_argument&) { denied=true; }
    require(denied && storage.packet==saved);
    denied=false;
    try { x.fitGate(b.data(),b.size(),3456,true,storage,true); }
    catch (const std::invalid_argument&) { denied=true; }
    require(denied && storage.packet==saved);
    const auto shortNote=x.fitGate(a.data(),a.size(),3456,true,storage,true);
    require(storage.compressed && shortNote.voiced48==1728 && shortNote.attack48==0);
    require(shortNote.sample.frames-shortNote.voiced48==x.sample.frames-x.voiced48);
    require(!std::memcmp(shortNote.sample.pcm+2*shortNote.voiced48,x.sample.pcm+2*x.voiced48,
                         2*(x.sample.frames-x.voiced48)));
    const VowelSpectrum clipped(VowelSpectrum::PeriodRange::variable,shortNote.sample,
        shortNote.voiced48,VowelSpectrum::Mode::tracking,
        VowelSpectrum::Opening{shortNote.stable48,3456,0,shortNote.last48});
    for (unsigned hz:{44100u,48000u,96000u}) {
        VocalPlayer player;
        require(player.reset(hz));
        const unsigned gate=hz*72/1000,gap=hz*8/1000;
        std::vector<float> out(gate);
        for (int key:{60,62,64,65}) {
            VocalEvent on{0,1,VocalAction::on,key,1,shortNote.sample};
            on.spectrum=&clipped;
            require(player.splicePhone(on,hz*3/1000,true));
            require(player.process(out.data(),gate,nullptr,0));
            require(std::any_of(out.begin()+hz*44/1000,out.end(),[](float v){return v>.05f;}));
            require(player.dispatch({0,1,VocalAction::off,key}));
            require(player.process(out.data(),gap,nullptr,0));
        }
        std::cout<<"PASS short gates "<<hz<<" four 72 ms gates and 8 ms gaps\n";
    }
    auto spectrum=[](const Plan& p) {
        return VowelSpectrum(VowelSpectrum::PeriodRange::variable,p.sample,p.voiced48,
            VowelSpectrum::Mode::tracking,VowelSpectrum::Opening{p.stable48,0,4800,p.last48});
    };
    const auto left=spectrum(x),right=spectrum(y);
    for (unsigned rate:{44100u,48000u,96000u}) {
        const unsigned gate=rate/2;
        VocalPitchCurve curve;
        require(preparePitchGestures(curve,rate,0,gate,{{Kind::scoop,0,rate/8},
                {Kind::vibrato,rate/8,gate},{Kind::fall,gate-rate/8,gate}})==GestureIssue::ok);
        auto run=[&](unsigned block,bool expressive) {
            VocalPlayer player;
            require(player.reset(rate));
            std::vector<float> out(3*gate);
            auto render=[&](unsigned begin,unsigned end) {
                for (auto at=begin;at<end;at+=block)
                    require(player.process(out.data()+at,std::min(block,end-at),nullptr,0));
            };
            VocalEvent on{0,1,VocalAction::on,60,1,x.sample};
            on.spectrum=&left;
            if (expressive) { on.curve=&curve; on.curveSource=x.voiced48; }
            require(player.dispatch(on));
            render(0,gate);
            on.sample=y.sample;
            on.spectrum=&right;
            on.key=67;
            if (expressive) on.curveSource=y.voiced48;
            require(player.splicePhone(on,rate*3/1000,true));
            require(!player.referencesPacket(x.sample.pcm));
            render(gate,2*gate);
            require(out[gate]==out[gate-1] && std::abs(out[gate-1])>.0001);
            require(player.dispatch({0,1,VocalAction::off,67}));
            render(2*gate,3*gate);
            require(!player.referencesPacket(y.sample.pcm) && out.back()==0);
            return out;
        };
        const auto wet=run(128,true),dry=run(257,false);
        require(wet==run(1,true) && wet!=dry);
        const auto head=prefix*rate/48000;
        require(std::equal(wet.begin(),wet.begin()+head,dry.begin()));
        require(std::all_of(wet.begin(),wet.end(),[](float v){return std::isfinite(v);}));
        std::cout<<"PASS recorded articulation "<<rate<<" prefix, two gates, gestures, release\n";
    }
}

// Calibration vowel with a strong 880 Hz partial at a 220 Hz root.
static void recordedVowel() {
    constexpr unsigned vowel=960,end=24960;
    std::vector<unsigned char> data(24+end*2);
    std::memcpy(data.data(),"OSTFPCM1",8);
    data[8]=128;data[9]=187;
    data[12]=end%256;data[13]=end/256;
    constexpr double tau=6.283185307179586;
    for (unsigned i=0;i<end;++i) {
        const double t=tau*220*i/48000;
        auto word=uint16_t(i<vowel ? 500 : std::lround(2400*std::sin(t)+8400*std::sin(4*t)+2800*std::sin(2*t)));
        data[24+2*i]=uint8_t(word);
        data[25+2*i]=uint8_t(word>>8);
    }
    const auto original=data;
    {
        VocalStop stop;
        using Issue=VocalStop::Issue;
        auto input=VocalSample::prepare(data.data(),data.size(),57,false);
        VocalStop::Burst burst{input,480,912,960,"b"};
        for (auto onset:{"b","d","ɡ"}) {
            burst.onset=onset;
            require(stop.prepare(onset,57,3120,burst)==Issue::applied);
            auto out=stop.sample();
            require(out.frames==3120 && !out.blend && out.root==57);
            require(out.at(0)==0 && out.at(2687)==0 && out.at(2688)==0 && out.at(3119)==0);
            require(std::abs(out.at(54))>.01 && out.at(2800)==375./32768 && out.at(3120)==0);
        }
        auto saved=stop.sample();
        require(stop.prepare("g",57,3120,burst)==Issue::phone);
        require(stop.prepare("d",57,3120,burst)==Issue::phone);
        require(stop.prepare("ɡ",35,3120,burst)==Issue::key);
        require(stop.prepare("ɡ",57,479,burst)==Issue::duration);
        require(stop.prepare("ɡ",57,480,burst)==Issue::window);
        burst.end=961;
        require(stop.prepare("ɡ",57,3120,burst)==Issue::window);
        burst.begin=864;burst.end=960;
        auto altered=data;
        std::fill(altered.begin()+24+2*960,altered.end(),255);
        burst.source=VocalSample::prepare(altered.data(),altered.size(),57,false);
        std::fill(altered.begin()+24,altered.begin()+24+2*960,0);
        require(stop.prepare("ɡ",57,3120,burst)==Issue::silent && stop.sample().pcm==saved.pcm);
        burst.source=input;
        require(stop.prepare("ɡ",57,3120,burst)==Issue::applied);
        auto clean=stop.sample();
        std::vector<unsigned char> copy(clean.pcm,clean.pcm+6240);
        std::copy(data.begin()+24,data.begin()+24+2*960,altered.begin()+24);
        burst.source=VocalSample::prepare(altered.data(),altered.size(),57,false);
        require(stop.prepare("ɡ",57,3120,burst)==Issue::applied);
        require(std::equal(copy.begin(),copy.end(),stop.sample().pcm));
        std::cout<<"PASS voiced stops, isolated burst and no loop\n";
    }
    {
        RecordedNasal nasal;
        using Result=RecordedNasal::Issue;
        RecordedNasal::Span body{data.data(),data.size(),57,vowel,end};
        auto prefix=body;
        prefix.begin+=47;
        prefix.end=prefix.begin+1248;
        require(nasal.prepare(body)==Result::applied && !nasal.vowel && nasal.end==end-vowel);
        require(std::equal(data.begin()+24+2*(vowel+96),data.end(),nasal.packet.begin()+24+192));
        require(nasal.prepare(body,&prefix)==Result::applied && nasal.vowel==1008 &&
                nasal.offset>0 && nasal.offset<=219 && nasal.end==1008+end-vowel-nasal.offset);
        const auto raw=VocalSample::prepare(nasal.packet.data(),nasal.packet.size(),57,false);
        const auto src=VocalSample::prepare(data.data(),data.size(),57,false);
        require(raw.at(0)==0 && raw.sustainVowel(nasal.vowel,nasal.end).pcm);
        require(raw.at(1008)==src.at(prefix.begin+1008));
        require(raw.at(1247)==src.at(vowel+nasal.offset+239));
        require(std::equal(data.begin()+24+2*(vowel+nasal.offset+240),data.end(),raw.pcm+2496));
        require(BankNote::prepare(nasal.packet,57,nasal.vowel,nasal.end,0,0)->key()==57);
        auto saved=nasal.packet;
        auto silent=data;
        std::fill(silent.begin()+24,silent.end(),0);
        auto bad=body;
        bad.packet=silent.data();
        require(nasal.prepare(bad)==Result::sustain);
        auto attack=prefix;
        attack.packet=silent.data();
        require(nasal.prepare(body,&attack)==Result::phase);
        prefix.end=prefix.begin+479;
        require(nasal.prepare(body,&prefix)==Result::attack);
        prefix.key=58;
        require(nasal.prepare(body,&prefix)==Result::key);
        body.begin=end-4799;
        require(nasal.prepare(body)==Result::sustain);
        ++body.end;
        require(nasal.prepare(body)==Result::range);
        --body.bytes;
        require(nasal.prepare(body)==Result::packet && saved==nasal.packet && data==original);
        std::cout<<"PASS nasal calibration, phase offset "<<nasal.offset<<" frames\n";
        using Attack=RecordedNasalAttack;
        auto test=data;
        for (unsigned i=0;i<2160;++i) {
            double t=tau*220*std::exp2(-2./12)*i/48000;
            auto value=uint16_t(std::lround(2400*std::sin(t)+8400*std::sin(4*t)+2800*std::sin(2*t)));
            test[24+2*i]=uint8_t(value);
            test[25+2*i]=uint8_t(value>>8);
        }
        Attack::Source range{test.data(),test.size(),0,2160};
        body={data.data(),data.size(),57,vowel,end};
        auto tuned=Attack::prepare(nasal,body,range,1440);
        require(tuned.issue==Attack::Issue::applied && std::abs(tuned.measured-55)<.01);
        auto result=VocalSample::prepare(nasal.packet.data(),nasal.packet.size(),57,false);
        double err=0;
        for (unsigned i=96;i<1200;++i) {
            double t=tau*220*i/48000;
            auto ideal=(2400*std::sin(t)+8400*std::sin(4*t)+2800*std::sin(2*t))/32768;
            err=std::max(err,std::abs(result.at(i)-ideal));
        }
        require(err<.003);
        saved=nasal.packet;
        std::fill(test.begin()+24+2*2160,test.end(),0);
        require(Attack::prepare(nasal,body,range,1440).issue==Attack::Issue::applied && nasal.packet==saved);
        require(Attack::prepare(nasal,body,range,2160).issue==Attack::Issue::length);
        body.key=64;
        require(Attack::prepare(nasal,body,range,1440).issue==Attack::Issue::shift);
        body.key=57;
        body.begin=end-100;
        require(Attack::prepare(nasal,body,range,1440).detail==Result::sustain);
        range.packet=silent.data();
        require(Attack::prepare(nasal,body,range,1440).issue==Attack::Issue::pitch);
        range.end=1439;
        require(Attack::prepare(nasal,body,range,1440).issue==Attack::Issue::range);
        --range.bytes;
        require(Attack::prepare(nasal,body,range,1440).issue==Attack::Issue::packet && saved==nasal.packet);
        std::cout<<"PASS nasal tune "<<tuned.measured<<" to 57, max error "<<err<<"\n";
    }
    {
        FormantBank bank{"demo","1","front","1",{{"a",{770,1230,2650}},
            {"i",{300,2250,3050}},{"u",{330,860,2300}},{"e",{490,1960,2800}},{"o",{500,940,2490}}}};
        const auto engine=FormantInstrument::prepare(bank);
        {
            VocalStop stop;
            using Result=VocalStop::Issue;
            std::vector<unsigned char> previous;
            for (auto phone:{"b","d","ɡ"}) {
                for (auto length:{480u,3120u,14400u}) {
                    require(stop.synthesize(*engine,phone,"a",57,length,77)==Result::applied);
                    auto s=stop.sample();
                    require(!s.blend && s.frames==length && s.root==57 && !s.at(0) && !s.at(length-1));
                    require(std::any_of(s.pcm+2*(length-80),s.pcm+2*length,[](auto x){return x!=0;}));
                }
                require(stop.synthesize(*engine,phone,"a",57,3120,77)==Result::applied);
                auto s=stop.sample();
                std::vector<unsigned char> same(s.pcm,s.pcm+6240);
                require(previous!=same);
                previous=same;
                require(stop.synthesize(*engine,phone,"a",57,3120,77)==Result::applied);
                require(std::equal(same.begin(),same.end(),stop.sample().pcm));
                require(stop.synthesize(*engine,phone,"a",57,3120,78)==Result::applied);
                require(std::equal(same.begin(),same.begin()+2*2600,stop.sample().pcm));
                require(!std::equal(same.begin()+2*2600,same.end(),stop.sample().pcm+2*2600));
            }
            auto good=stop.sample().pcm;
            require(stop.synthesize(*engine,"g","a",57,3120,7)==Result::phone);
            require(stop.synthesize(*engine,"b","?",57,3120,7)==Result::context);
            require(stop.synthesize(*engine,"d","a",35,3120,7)==Result::key);
            require(stop.synthesize(*engine,"ɡ","a",57,14401,7)==Result::duration);
            require(stop.sample().pcm==good);
            std::cout<<"PASS generated stops, seed, bounds and rejection\n";
        }
        {
            VocalStop stop;
            using Status=VocalStop::Issue;
            for (auto phone:{"p","t","k","s","ɕ","h","ç","ɸ","t͡s","t͡ɕ"}) {
                for (unsigned frames:{480u,3120u,14400u}) {
                    require(stop.synthesizeUnvoiced(*engine,phone,"a",57,frames,71)==Status::applied);
                    auto s=stop.sample();
                    require(s.frames==frames && !s.blend && !s.at(0) && !s.at(frames-1));
                    require(std::any_of(s.pcm,s.pcm+2*frames,[](auto v){return v!=0;}));
                }
            }
            auto raw=VocalSample::prepare(data.data(),data.size(),57,false);
            VocalStop::Burst window{raw,0,672,960,"k"};
            require(stop.prepareUnvoiced("k",57,3120,window)==Status::applied);
            auto release=stop.sample();
            require(std::all_of(release.pcm,release.pcm+2*(3120-672),[](auto v){return v==0;}));
            require(release.at(2600)==raw.at(152) && !release.at(3119));
            require(stop.prepareUnvoiced("k",57,480,window)==Status::applied);
            require(stop.sample().at(250)==raw.at(150));
            window.onset="s";
            require(stop.prepareUnvoiced("s",57,3120,window)==Status::applied);
            auto hiss=stop.sample();
            for (unsigned i=48;i<3120-144;++i) require(hiss.at(i)==raw.at(0));
            auto saved=hiss.pcm;
            window.end=961;
            require(stop.prepareUnvoiced("s",57,3120,window)==Status::window);
            window.end=143;
            require(stop.prepareUnvoiced("s",57,3120,window)==Status::window);
            window.end=672;
            require(stop.prepareUnvoiced("h",57,3120,window)==Status::phone);
            require(stop.synthesizeUnvoiced(*engine,"b","a",57,3120,1)==Status::phone);
            require(stop.synthesizeUnvoiced(*engine,"s","?",57,3120,1)==Status::context);
            require(stop.synthesizeUnvoiced(*engine,"s","a",57,479,1)==Status::duration);
            require(stop.synthesizeUnvoiced(*engine,"s","a",35,3120,1)==Status::key);
            auto empty=data;
            std::fill(empty.begin()+24,empty.begin()+24+2*672,0);
            window.source=VocalSample::prepare(empty.data(),empty.size(),57,false);
            require(stop.prepareUnvoiced("s",57,3120,window)==Status::silent);
            require(stop.sample().pcm==saved);
            std::cout<<"PASS isolated unvoiced, 10 onsets, stretch, compression and boundaries\n";
        }
        {
            using S=FormantSyllable;
            const char* phones[]={"ð","dʒ","l","ɹ","v","w","j","z","ʒ"};
            const char* arpa[]={"DH","JH","L","R","V","W","Y","Z","ZH"};
            for (unsigned i=0;i<9;++i) {
                FormantLyric row{"display","reading","en","arpabet",{arpa[i]}};
                auto plan=planSyntheticConsonant(row,0);
                require(plan.mode==JapaneseConsonant::Mode::voiced && std::string_view(plan.target)==phones[i]);
                row.alphabet="ipa"; row.symbols={phones[i]};
                require(planSyntheticConsonant(row,0).mode==plan.mode);
                require(planJapaneseConsonant(row,0).issue==JapaneseConsonant::Issue::unsupported);
            }
            for (unsigned key=36;key<=96;++key) {
                std::vector<std::unique_ptr<S>> held;
                for (auto phone:phones) {
                    auto unit=S::prepareVoiced(*engine,key,phone,13);
                    auto s=unit->sample();
                    require(s.validLoop() && s.blend==240 && s.root==int(key) && !s.at(0) && !s.at(s.frames-1));
                    require(s.loopStart==(std::string_view(phone)=="dʒ"?2400u:480u));
                    double energy=0;
                    for (unsigned n=s.loopStart;n<s.loopEnd;++n) energy+=s.at(n)*s.at(n);
                    require(energy>1);
                    for (auto& other:held) {
                        auto t=other->sample();
                        require(std::memcmp(t.pcm,s.pcm,2*std::min(t.frames,s.frames))!=0);
                    }
                    held.push_back(std::move(unit));
                }
            }
            auto rejects=[&](unsigned key,const char* symbol) {
                try { S::prepareVoiced(*engine,key,symbol,1); }
                catch (const std::invalid_argument&) { return true; }
                return false;
            };
            require(rejects(35,"v") && rejects(97,"z") && rejects(65,"V") && rejects(65,"m"));
            std::cout<<"PASS isolated voiced consonants across 61 keys\n";
            for (unsigned key=36;key<=96;++key) {
                auto m=S::prepareNasal(*engine,key,"m");
                auto n=S::prepareNasal(*engine,key,"n");
                auto ng=S::prepareNasal(*engine,key,"ŋ");
                VocalEvent neutral{};
                require(engine->midi(neutral,0,0x90,key,127,"ɴ")==FormantInstrument::Result::ok);
                const VocalSample samples[]{neutral.sample,m->sample(),n->sample(),ng->sample()};
                for (unsigned i=1;i<4;++i) {
                    auto& s=samples[i];
                    require(s.validLoop() && s.blend && s.root==int(key) && s.loopStart==0);
                    require(s.frames==neutral.sample.frames && s.loopEnd==neutral.sample.loopEnd &&
                            s.rootOffset==neutral.sample.rootOffset && !s.at(s.frames-1));
                    for (unsigned j=0;j<i;++j)
                        require(std::memcmp(s.pcm,samples[j].pcm,2*s.frames)!=0);
                }
            }
            auto invalid=[&](unsigned key,const char* symbol) {
                try { S::prepareNasal(*engine,key,symbol); }
                catch (const std::invalid_argument&) { return true; }
                return false;
            };
            require(invalid(35,"n") && invalid(97,"m") && invalid(65,"ɴ") && invalid(65,"NG"));
            auto owned=S::prepareNasal(*FormantInstrument::prepare(bank),65,"ŋ");
            auto sample=owned->sample();
            require(std::any_of(sample.pcm,sample.pcm+sample.frames*2,[](unsigned char c){return c!=0;}));
            std::cout<<"PASS isolated nasal, three places across 61 keys and owned PCM\n";
        }
        RecordedCV cv;
        using Issue=RecordedCV::Issue;
        RecordedCV::Source src{data.data(),data.size(),57,vowel,"a"};
        const auto make=[&](const char* onset,bool accept) {
            return cv.prepare(*engine,src,57,onset,"a",2400,17,accept);
        };
        require(make("s",false)==Issue::proposed && cv.packet.empty());
        for (auto onset:{"s","k","m"}) {
            require(make(onset,true)==Issue::applied && cv.key==57 && cv.vowel==2400);
            const auto joined=VocalSample::prepare(cv.packet.data(),cv.packet.size(),57,false);
            require(joined.frames==cv.end && cv.end==end-vowel+2400);
            require(joined.at(2399)==0 && joined.at(2400)==0);
            require(std::any_of(joined.pcm,joined.pcm+2*2399,[](auto v){return v!=0;}));
            require(std::equal(data.begin()+24+2*(vowel+144),data.end(),joined.pcm+2*(2400+144)));
            require(joined.sustainVowel(2400,cv.end).pcm);
        }
        auto good=cv.packet;
        require(make("?",true)==Issue::onset && make("s",false)==Issue::proposed);
        require(cv.prepare(*engine,src,58,"s","a",2400,17,true)==Issue::key);
        require(cv.prepare(*engine,src,57,"s","i",2400,17,true)==Issue::nucleus);
        require(cv.prepare(*engine,src,57,"s","a",479,17,true)==Issue::timing);
        src.vowel=end-4799;
        require(make("k",true)==Issue::sustain);
        --src.bytes;
        require(make("k",true)==Issue::packet && cv.packet==good && original==data);
        std::cout<<"PASS recorded CV s k m, 2400-frame pickup, exact body and refusals\n";
    }
    // Known monophonic source with a local period outside the fixed band.
    auto moving=data;
    double phase=0;
    for (unsigned i=vowel;i<(moving.size()-24)/2;++i) {
        phase+=tau*(260+12*std::sin(tau*4*i/48000.))/48000.;
        const auto word=uint16_t(std::lround(16000*std::sin(phase)));
        moving[24+2*i]=uint8_t(word);
        moving[25+2*i]=uint8_t(word>>8);
    }
    bool refused=false;
    try { transposeRecordedVowel(moving,57,vowel,69); }
    catch(const std::invalid_argument&) { refused=true; }
    require(refused);
    const auto adapted=transposeVariableVowel(moving,57,vowel,69);
    require(std::equal(moving.begin(),moving.begin()+24+2*vowel,adapted.begin()));
    const auto tracked=VocalSample::prepare(adapted.data(),adapted.size(),69,false);
    std::complex<double> fundamental{};
    for (unsigned i=4800;i<19200;++i)
        fundamental+=double(tracked.at(i))*std::polar(1.,tau*440*i/48000);
    require(std::abs(fundamental)/7200>.3);
    {
        auto source=VocalSample::prepare(moving.data(),moving.size(),57,false);
        source.loopStart=vowel+2400;
        source.loopEnd=source.frames-1;
        source.blend=480;
        VowelSpectrum spec(VowelSpectrum::PeriodRange::variable,source,vowel,VowelSpectrum::Mode::tracking);
        VocalEvent on{0,1,VocalAction::on,69,1,source};
        on.spectrum=&spec;
        auto liveStorage=std::make_unique<VocalPlayer>();
        auto& live=*liveStorage;
        require(live.reset(48000) && live.dispatch(on));
        std::vector<float> audio(19200);
        for (unsigned i=0;i<audio.size();i+=128)
            require(live.process(audio.data()+i,128,nullptr,0));
        fundamental={};
        for (unsigned i=4800;i<19200;++i)
            fundamental+=double(audio[i])*std::polar(1.,tau*440*i/48000);
        require(std::abs(fundamental)/7200>.3);
    }
    std::fill(moving.begin()+24,moving.end(),0);
    refused=false;
    try { transposeVariableVowel(moving,57,vowel,69); }
    catch(const std::invalid_argument&) { refused=true; }
    require(refused);
    {
        // The pitched trajectory starts inside the recording, without a
        // native prefix. A linear sonorant and eased vowel share one key.
        using Spectrum=VowelSpectrum;
        using Path=Spectrum::Traversal;
        auto source=VocalSample::prepare(data.data(),data.size(),57,false);
        source.loopStart=4800;
        source.loopEnd=source.frames-1;
        source.blend=480;
        auto prepare=[&](Path path) {
            return Spectrum(Spectrum::PeriodRange::variable,source,Spectrum::Mode::tracking,path);
        };
        const auto sonorant=prepare({3120,19920,2400});
        const auto nucleus=prepare({2400,20640,12000,true});
        const auto held=prepare({2400,20640,12000,true,.85});
        require(sonorant.sourceFrame(0)==3120 && sonorant.sourceFrame(1200)==11520);
        require(nucleus.sourceFrame(3000)==5250 && nucleus.sourceFrame(24000)==20640);
        require(held.sourceFrame(12000)==held.sourceFrame(10200) && held.sourceFrame(12000)<20640);
        for (Path invalid:{Path{0,100,0},Path{1,1,480},Path{0,source.frames,480},
                           Path{0,100,480,false,std::nan("")}}) {
            bool rejected=false;
            try { prepare(invalid); } catch (const std::invalid_argument&) { rejected=true; }
            require(rejected);
        }
        for (unsigned hz:{44100u,48000u,96000u}) {
            const auto attack=hz/20;
            auto render=[&](unsigned block) {
                auto playerStorage=std::make_unique<VocalPlayer>();
                auto& player=*playerStorage;
                require(player.reset(hz));
                VocalEvent on{0,1,VocalAction::on,60,1,source};
                on.spectrum=&sonorant;
                require(player.dispatch(on));
                std::vector<float> audio(attack+hz/4);
                for (unsigned i=0;i<audio.size();) {
                    if (i==attack) {
                        on.spectrum=&nucleus;
                        require(player.splicePhone(on,hz*6/1000));
                    }
                    const auto end=i<attack?attack:unsigned(audio.size());
                    const unsigned count=std::min(block,end-i);
                    require(player.process(audio.data()+i,count,nullptr,0));
                    i+=count;
                }
                require(audio[attack]==audio[attack-1]);
                require(std::any_of(audio.begin(),audio.begin()+attack,[](float x){return x>.01f;}));
                double pitch=0;
                unsigned left=0;
                require(player.pitch(1,pitch,left) && std::abs(pitch-60)<1e-7);
                return audio;
            };
            require(render(1)==render(128));
            // A finite consonant has a duration independent of pitch and bend.
            auto timed=[&](float bend) {
                auto playerStorage=std::make_unique<VocalPlayer>();
                auto& player=*playerStorage;
                require(player.reset(hz));
                const unsigned n=hz*55/1000;
                VocalEvent noise{0,1,VocalAction::on,60,1,VocalSample::prepare(data.data(),data.size(),57,false)};
                require(!player.spliceTimedPhone(noise,100,99,true));
                require(player.spliceTimedPhone(noise,100,n,true));
                require(player.dispatch({0,1,VocalAction::bend,0,bend}));
                std::vector<float> out(n+16);
                require(player.process(out.data(),unsigned(out.size()),nullptr,0));
                require(std::all_of(out.begin()+n,out.end(),[](float x){return x==0;}));
                require(std::any_of(out.begin(),out.begin()+n,[](float x){return x>.1f;}));
                require(std::abs(out[n-1]-noise.sample.at(double(n-1)*noise.sample.frames/n))<1e-6);
                VocalEvent next{0,1,VocalAction::on,60,1,source};
                next.spectrum=&nucleus;
                require(!player.spliceTimedPhone(next,100,n));
                require(player.splicePhone(next,100));
                std::vector<float> body(hz/20);
                require(player.process(body.data(),unsigned(body.size()),nullptr,0));
                require(body.front()==0 && std::any_of(body.begin(),body.end(),[](float x){return x>.01f;}));
                return out;
            };
            require(timed(-2)==timed(2));
            {
                auto playerStorage=std::make_unique<VocalPlayer>();
                auto& player=*playerStorage;
                require(player.reset(hz));
                VocalEvent head{0,1,VocalAction::on,60,1,VocalSample::prepare(data.data(),data.size(),57,false)};
                head.noteId=18;
                const unsigned first=hz/20,rest=hz/40;
                require(player.spliceTimedPhone(head,100,3*first,true));
                std::vector<float> block(first);
                require(player.process(block.data(),first,nullptr,0));
                require(!player.retimePhone(1,60,rest,17) && !player.retimePhone(1,60,0,18));
                require(player.retimePhone(1,60,rest,18));
                require(player.process(block.data(),rest+1,nullptr,0));
                const double begin=double(head.sample.frames)/3;
                for (unsigned j=0;j<rest;++j)
                    require(std::abs(block[j]-head.sample.at(begin+(head.sample.frames-begin)*j/rest))<1.e-6);
                require(block[rest]==0 && !player.retimePhone(1,60,rest,18));
                head.sample=source;
                head.spectrum=&nucleus;
                require(player.splicePhone(head,100));
                require(player.process(block.data(),first,nullptr,0));
                auto unmodifiedStorage=std::make_unique<VocalPlayer>(player);
                auto& unmodified=*unmodifiedStorage;
                require(player.retimePhone(1,60,rest,18));
                float before=0,after=0;
                require(unmodified.process(&before,1,nullptr,0) && player.process(&after,1,nullptr,0));
                require(before==after);
                require(player.process(block.data(),rest-1,nullptr,0));
                require(!player.retimePhone(1,60,first,18));
                require(unmodified.retimePhone(1,60,first,18));
            }
            std::cout<<"PASS spectral traversal "<<hz<<" sonorant and vowel\n";
        }
    }
    auto shifted=transposeRecordedVowel(data,57,vowel,69);
    require(original==data && shifted.size()==data.size());
    require(std::equal(data.begin(),data.begin()+24+2*vowel,shifted.begin()));
    const auto pcm=VocalSample::prepare(shifted.data(),shifted.size(),69,false);
    auto amplitude=[&](unsigned hz) {
        std::complex<double> sum{};
        for (unsigned i=4800;i<19200;++i)
            sum+=double(pcm.at(i))*std::polar(1.,tau*hz*i/48000);
        return std::abs(sum)/7200;
    };
    require(amplitude(440)>.03 && amplitude(220)<.005);
    require(amplitude(880)>.1 && amplitude(880)>10*amplitude(1760));
    auto bank=BankNote::prepare(std::move(shifted),69,vowel,end,vowel,0);
    require(bank->key()==69);
    // Keep both the packet and its worker analysis pinned throughout playback.
    {
        auto src=data;
        for (unsigned i=0;i<800;++i) {
            const auto word=uint16_t(int(i)-600);
            src[24+2*i]=uint8_t(word);
            src[25+2*i]=uint8_t(word>>8);
        }
        using Gate=BankNote::PickupGate;
        const std::vector<Gate> gates{{0,1600,800,960,1000,true},
                                      {1600,4000,800,960,1000},
                                      {4200,6400,800,960,1000}};
        const auto plan=BankNote::planPickups(gates);
        require(plan.failed==SIZE_MAX && plan.budgets==std::vector<unsigned>({800,440,200}));
        const auto high=UINT64_MAX-6400;
        auto shiftedGates=gates;
        for (auto& g:shiftedGates) { g.anchor48+=high; g.off48+=high; }
        require(BankNote::planPickups(shiftedGates).budgets==plan.budgets);
        for (unsigned i=0;i<5;++i) {
            auto bad=gates;
            if (i==0) bad[0].minimum48=1441;
            if (i==1) bad[1].off48=4201;
            if (i==2) bad[2].linked=true;
            if (i==3) bad[0].off48=1599;
            if (i==4) bad[1].pre=961;
            const auto invalid=BankNote::planPickups(bad);
            require(invalid.budgets.empty() && invalid.failed==(i==0 || i==3?0u:i==4?1u:2u));
        }
        std::cout<<"PASS pickup plan linked, rest, vowel lag and 64-bit clock\n";
        auto fit=[&](unsigned first,unsigned budget,bool allow=false) {
            return BankNote::fitPickup(src.data(),src.size(),800,vowel,first,budget,allow);
        };
        require(fit(200,900).packet==src);
        const auto cropped=fit(200,700);
        require(cropped.pre==700 && cropped.trimmed==100 && !cropped.compressed);
        require(std::equal(src.begin()+224,src.end(),cropped.packet.begin()+24));
        const auto tight=fit(200,300,true);
        require(tight.trimmed==200 && tight.compressed && tight.vowel==460 && tight.end==end-500);
        require(std::equal(src.begin()+1624,src.end(),tight.packet.begin()+624));
        for (unsigned i=0;i<300;++i) {
            const auto word=uint16_t(tight.packet[24+i*2]+256*tight.packet[25+i*2]);
            require(word==uint16_t(i<200 ? int(2*i)-400 : int(2*i)-399));
        }
        require(BankNote::prepare(tight.packet,57,tight.vowel,tight.end,tight.pre,0)->key()==57);
        for (unsigned n=0;n<3;++n) {
            try {
                fit(n==0?801:200,n==1?1:300,n!=2);
                require(false);
            } catch (const std::invalid_argument&) {}
        }
        std::cout<<"PASS pickup budget exact tail, signed bins and consent\n";
    }
    auto liveBank=BankNote::prepare(data,57,vowel,end,vowel,0);
    auto attack=liveBank->note(1,1,127,960,48000).on;
    const VowelSpectrum spectrum(attack.sample,vowel);
    const VowelSpectrum cached(attack.sample,vowel,VowelSpectrum::Mode::cached);
    for (unsigned rate:{44100,48000,96000}) {
        auto playerStorage=std::make_unique<VocalPlayer>();
        auto& player=*playerStorage;
        require(player.reset(rate));
        attack.spectrum=&spectrum;
        auto wrong=attack;
        wrong.sample.pcm=original.data()+24;
        require(!player.dispatch(wrong));
        uint64_t frame=0;
        require(player.planAttack(frame,attack,vowel,rate,12.f) && frame==rate-rate/50);
        require(player.dispatch({0,1,VocalAction::bend,0,12}) && player.dispatch(attack));
        std::vector<float> output(rate);
        require(player.process(output.data(),rate,nullptr,0));
        for (unsigned i=rate/100;i<rate/50;++i)
            require(std::abs(output[i]-attack.sample.at(48000.*i/rate))<.00001);
        auto magnitude=[&](unsigned freq) {
            std::complex<double> sum{};
            for (unsigned i=rate/2;i<rate;++i)
                sum+=double(output[i])*std::polar(1.,tau*freq*i/rate);
            return 4*std::abs(sum)/rate;
        };
        require(magnitude(440)>.03 && magnitude(880)>.1 && magnitude(1760)<.005);
        {
            auto closedStorage=std::make_unique<VocalPlayer>(player);
            auto& closed=*closedStorage;
            auto openStorage=std::make_unique<VocalPlayer>(player);
            auto& open=*openStorage;
            require(!closed.closeVowel(0,57,1) && !closed.closeVowel(1,58,1) &&
                    !closed.closeVowel(1,57,2) && closed.closeVowel(1,57,1));
            require(!closed.closeVowel(1,57,1));
            const auto ramp=(3*rate+500)/1000;
            std::vector<float> dry(2*ramp),gap(dry.size());
            require(open.process(dry.data(),2*ramp,nullptr,0) && closed.process(gap.data(),2*ramp,nullptr,0));
            for (unsigned i=0;i<2*ramp;++i)
                require(std::abs(gap[i]-dry[i]*(i<ramp?float(ramp-i)/ramp:0.f))<1.e-6f);
            double pitch=0;
            uint32_t left=0;
            require(closed.pitch(1,pitch,left) && pitch==69);
            require(closed.articulate(attack) && closed.process(gap.data(),2*ramp,nullptr,0));
            require(gap.front()==0 && std::any_of(gap.begin(),gap.end(),[](float x){return x!=0;}));
            require(closed.closeVowel(1,57,1));
            require(closed.process(gap.data(),2*ramp,nullptr,0));
            require(closed.dispatch({0,1,VocalAction::off,57,0,{},0,1}));
            require(closed.process(gap.data(),2*ramp,nullptr,0));
            require(std::all_of(gap.begin(),gap.end(),[](float x){return x==0;}));
        }
        {
            // Guard values on both sides expose any accidental vowel reads.
            std::vector<unsigned char> guarded(2*1200,0);
            for (unsigned j=0;j<1200;++j) guarded[j*2+1]=(j>=200 && j<800)?16:96;
            const VocalSample source{guarded.data(),1200};
            const auto hold=VocalFricative::prepare(source,200,800,800);
            require(hold.ready() && !VocalFricative::prepare(source,200,801,800).ready());
            require(!VocalFricative::prepare(source,200,439,800).ready());
            auto soundingStorage=std::make_unique<VocalPlayer>(player);
            auto& sounding=*soundingStorage;
            require(!sounding.holdFricative(1,57,{},1) && !sounding.holdFricative(1,57,hold,2));
            require(sounding.holdFricative(1,57,hold,1) && sounding.referencesPacket(guarded.data()));
            std::vector<float> noise(rate/8);
            require(sounding.process(noise.data(),unsigned(noise.size()),nullptr,0));
            for (unsigned j=rate/100;j<noise.size();++j) require(std::abs(noise[j]-.125f)<1.e-6f);
            require(sounding.articulate(attack) && !sounding.referencesPacket(guarded.data()));
            require(sounding.process(noise.data(),unsigned(noise.size()),nullptr,0));
            require(std::abs(noise[0]-.125f)<1.e-6f);
            require(sounding.holdFricative(1,57,hold,1));
            require(sounding.process(noise.data(),unsigned(noise.size()),nullptr,0));
            require(sounding.dispatch({0,1,VocalAction::off,57,0,{},0,1}));
            require(!sounding.referencesPacket(guarded.data()));
            require(sounding.process(noise.data(),unsigned(noise.size()),nullptr,0));
            require(std::all_of(noise.begin()+rate/100,noise.end(),[](float x){return x==0;}));
            std::cout<<"PASS words fricative "<<rate<<" Hz guarded loop, continue and release\n";
        }
        const auto direct=output;
        require(player.reset(rate));
        attack.spectrum=&cached;
        require(player.dispatch({0,1,VocalAction::bend,0,12}) && player.dispatch(attack));
        for (unsigned i=0;i<rate;i+=113)
            require(player.process(output.data()+i,std::min(113u,rate-i),nullptr,0));
        for (unsigned i=0;i<rate;++i) require(std::abs(output[i]-direct[i])<.0001);
        require(magnitude(440)>.03 && magnitude(880)>.1 && magnitude(1760)<.005);
        require(player.dispatch({0,1,VocalAction::off,57,0,{},0,1}));
        require(player.process(output.data(),rate,nullptr,0));
        require(std::all_of(output.begin()+rate/2,output.end(),[](float x){return x==0;}));
        const VowelSpectrum tracking(attack.sample,vowel,VowelSpectrum::Mode::tracking);
        require(spectrum.mode()==VowelSpectrum::Mode::direct);
        require(cached.mode()==VowelSpectrum::Mode::cached);
        require(tracking.mode()==VowelSpectrum::Mode::tracking);
        VocalPitchCurve vibrato;
        require(preparePitchGestures(vibrato,rate,0,rate,
            {{PitchGesture::Kind::vibrato,0,rate,.85}})==GestureIssue::ok);
        auto sing=[&](const VowelSpectrum& mode,unsigned width) {
            require(player.reset(rate));
            auto event=attack;
            event.spectrum=&mode;
            event.curve=&vibrato;
            event.curveSource=vowel;
            require(player.dispatch(event));
            std::vector<float> pcm(rate);
            for (unsigned i=0;i<rate;i+=width) {
                const unsigned n=std::min(width,rate-i);
                const unsigned change=rate/3+11;
                VocalEvent bend{0,1,VocalAction::bend,0,1.5f};
                const bool inside=i<=change && change<i+n;
                if (inside) bend.offset=change-i;
                require(player.process(pcm.data()+i,n,&bend,inside?1:0));
            }
            return pcm;
        };
        {
            using K=LexicalStress;
            const VocalStress primary{K::primary,2400,24000};
            const VocalStress secondary{K::secondary,2400,24000};
            const VocalStress weak{K::unstressed,2400,24000};
            require(primary.valid() && primary.gain(2400)==1 && primary.gain(26400)==1);
            require(std::abs(primary.gain(8160)-(1.+.12*std::exp(-2.6*.24)))<1.e-12);
            require(std::abs(primary.gain(8160)+1.-2.*secondary.gain(8160))<1.e-12);
            require(weak.gain(2600)>.94 && weak.gain(3600)==.94 && weak.gain(26400)==1.);
            auto note=attack;
            note.spectrum=&tracking;
            note.curve=&vibrato;
            note.curveSource=vowel;
            note.stress=primary;
            auto phone=note;
            phone.curve=nullptr;
            phone.stress=weak;
            require(player.reset(rate) && player.dispatch(note));
            std::vector<float> pcm(rate/4);
            require(player.process(pcm.data(),unsigned(pcm.size()),nullptr,0));
            // Both versions withhold vibrato during the consonant pickup.
            auto referenceStorage=std::make_unique<VocalPlayer>(player);
            auto& reference=*referenceStorage;
            auto dryPhone=phone;
            dryPhone.stress={};
            require(reference.articulate(dryPhone) && player.articulate(phone));
            for (unsigned n:{rate/100,rate/20}) {
                double dryPitch=0,wetPitch=0;
                uint32_t left=0;
                require(player.process(pcm.data(),n,nullptr,0) && reference.process(pcm.data(),n,nullptr,0));
                require(reference.pitch(1,dryPitch,left) && player.pitch(1,wetPitch,left) && dryPitch==wetPitch);
            }
            phone.stress.duration48=1439;
            require(!player.articulate(phone));
            note.accent={rate,0,rate/4,.5};
            require(!player.dispatch(note));
            note.stress={};
            require(player.dispatch(note));
            phone.stress=secondary;
            require(!player.articulate(phone));
        }
        {
            VocalAccent original{rate,17,rate/10,.9};
            auto revised=original;
            const auto cut=original.end-rate/500;
            require(revised.resizeHeld(cut,rate/5));
            const auto first=revised;
            require(revised.resizeHeld(cut+rate/1000,cut+rate/250));
            const VocalAccent extended{rate,17,rate/5,.9};
            for (unsigned f=0;f<rate/5;++f) {
                if (f<=cut) require(original.gain(f)==first.gain(f));
                if (f<=cut+rate/1000) require(first.gain(f)==revised.gain(f));
                if (f>=cut+(rate*5+500)/1000) require(first.gain(f)==extended.gain(f));
                require(revised.gain(f)>=1. && revised.gain(f)<=1.38);
            }
            require(first.gain(cut)!=extended.gain(cut) && revised.gain(revised.end-1)==1.);
            require(!revised.resizeHeld(cut,rate/3) && revised.count==2);
            require(!revised.resizeHeld(revised.end-2,revised.end-1));
            auto full=original;
            for (unsigned j=0;j<8;++j) require(full.resizeHeld(cut+j,rate/4+j));
            require(!full.resizeHeld(cut+8,rate/2) && full.valid());
            full.releases[1].cut=cut;
            require(!full.valid());
        }
        auto depthTest=[&](bool pitch,bool accent,float value,unsigned ch,bool plain=false) {
            require(player.reset(rate));
            VocalEvent depth{0,ch,VocalAction::gestureDepth,0,value};
            require(player.dispatch(depth));
            auto event=attack;
            event.spectrum=&tracking;
            if (!plain) {
                event.curve=&vibrato;
                event.accent={rate,rate/4,rate/2,.75};
                event.scaleCurve=pitch;
                event.scaleAccent=accent;
            }
            event.curveSource=vowel;
            require(player.dispatch(event));
            std::vector<float> pcm(rate);
            VocalEvent bend{rate/3,1,VocalAction::bend,0,1.5f};
            require(player.process(pcm.data(),rate,&bend,1));
            return pcm;
        };
        const auto full=depthTest(true,true,1,1);
        const auto dry=depthTest(true,true,0,1);
        require(dry!=full && dry==depthTest(false,false,0,1,true));
        require(full==depthTest(true,true,0,2) && full==depthTest(false,false,0,1));
        require(full!=depthTest(false,true,0,1) && full!=depthTest(true,false,0,1));
        // The controller starts at the requested sample, runs in host frames
        // and can reverse while still moving without restarting at full depth.
        require(player.reset(rate));
        VocalPitchCurve step{{{0,200}},rate,0,rate,false};
        auto controlled=attack;
        controlled.curve=&step;
        controlled.scaleCurve=true;
        require(player.dispatch(controlled));
        VocalEvent fade{7,1,VocalAction::gestureDepth,0,0.f};
        fade.depthFrames=100;
        double note=0;
        uint32_t remaining=0;
        require(player.process(output.data(),57,&fade,1));
        require(player.pitch(1,note,remaining) && std::abs(note-attack.key-1.)<1.e-5);
        auto checkpointStorage=std::make_unique<VocalPlayer>(player);
        auto& checkpoint=*checkpointStorage;
        fade.offset=0;
        fade.value=1;
        require(player.process(output.data(),100,&fade,1));
        require(player.pitch(1,note,remaining) && note==attack.key+2.);
        require(checkpoint.process(output.data()+100,37,&fade,1));
        require(checkpoint.process(output.data()+137,63,nullptr,0));
        require(std::equal(output.begin(),output.begin()+100,output.begin()+100));
        VocalEvent invalidDepth{0,1,VocalAction::gestureDepth,0,1.1f};
        require(!player.dispatch(invalidDepth));
        invalidDepth.value=0;
        invalidDepth.depthFrames=rate+1;
        require(!player.dispatch(invalidDepth));
        std::cout<<"PASS depth "<<rate<<" Hz dry, authored, channel isolation and bend\n";
        const auto sum=sing(spectrum,257);
        const auto tracked=sing(tracking,113);
        require(tracked==sing(tracking,1));
        const auto edge=attack.sample.loopEnd-attack.sample.blend;
        const VowelSpectrum slow(attack.sample,vowel,VowelSpectrum::Mode::tracking,38400);
        const VowelSpectrum directSlow(attack.sample,vowel,VowelSpectrum::Mode::direct,38400);
        const VowelSpectrum shortGate(attack.sample,vowel,VowelSpectrum::Mode::tracking,edge);
        require(!shortGate.sustainEnd48() && shortGate.sourceFrame(edge)==edge);
        require(slow.sustainEnd48()==38400 && slow.sourceFrame(vowel+240)==vowel+240);
        require(slow.sourceFrame(38400)==edge && slow.sourceFrame(38400.5)==edge+.5);
        require(slow.sourceFrame(edge)<edge && slow.sourceFrame(edge)>vowel+240);
        const VowelSpectrum held(attack.sample,vowel,VowelSpectrum::Mode::tracking,VowelSpectrum::Hold{11040});
        const VowelSpectrum plain(attack.sample,vowel,VowelSpectrum::Mode::direct,VowelSpectrum::Hold{11040});
        const auto start=vowel+240;
        require(held.holdHalf48()==11040 && !held.sustainEnd48() && !slow.holdHalf48());
        require(held.sourceFrame(start)==start && held.sourceFrame(start+11040)==(start+edge)*.5);
        require(held.sourceFrame(48000*3600.)<edge && held.sourceFrame(48000*3600.)>held.sourceFrame(48000));
        try {
            VowelSpectrum bad(attack.sample,vowel,VowelSpectrum::Mode::direct,VowelSpectrum::Hold{479});
            require(false);
        } catch (const std::invalid_argument&) {}
        const auto keys=sing(held,113),rawKeys=sing(plain,257);
        require(keys==sing(held,1) && keys!=tracked);
        double energy=0,residual=0;
        for (unsigned i=0;i<rate;++i) {
            const double delta=double(keys[i])-rawKeys[i];
            energy+=double(rawKeys[i])*rawKeys[i];
            residual+=delta*delta;
        }
        require(energy>0 && residual<.0001*energy);
        std::cout<<"PASS keyboard hold "<<rate<<" relative RMS "<<std::sqrt(residual/energy)<<"\n";
        using Opening=VowelSpectrum::Opening;
        using Mode=VowelSpectrum::Mode;
        const VowelSpectrum fast(attack.sample,vowel,Mode::tracking,Opening{vowel+7200,vowel+4800});
        const VowelSpectrum directFast(attack.sample,vowel,Mode::direct,Opening{vowel+7200,vowel+4800});
        const VowelSpectrum longGate(attack.sample,vowel,Mode::tracking,Opening{vowel+7200,48000});
        const VowelSpectrum freeKey(attack.sample,vowel,Mode::tracking,Opening{vowel+7200,0,11040});
        require(fast.arrivalFrame48()==vowel+2400 && fast.stableFrame48()==vowel+7200);
        require(fast.sourceFrame(start)==start && fast.sourceFrame(vowel+2400)==vowel+7200);
        require(fast.sourceFrame(vowel+4800)==vowel+9600 && fast.sourceFrame(edge-4800)==edge);
        require(longGate.sourceFrame(vowel+7200)==vowel+7200 && longGate.sourceFrame(48000)==edge);
        require(freeKey.sourceFrame(vowel+7200+11040)==(vowel+7200+edge)*.5);
        for (auto bad:{Opening{start},Opening{edge},Opening{start+1,vowel+481},
                       Opening{start+1,0,479},Opening{start+1,48000,480}}) {
            try {
                VowelSpectrum invalid(attack.sample,vowel,Mode::direct,bad);
                require(false);
            } catch (const std::invalid_argument&) {}
        }
        const auto rapid=sing(fast,113),baseline=sing(directFast,257);
        require(rapid==sing(fast,1) && rapid!=tracked);
        double signal=0,noise=0;
        for (unsigned i=0;i<rate;++i) {
            const double delta=double(rapid[i])-baseline[i];
            signal+=double(baseline[i])*baseline[i];
            noise+=delta*delta;
        }
        require(signal>0 && noise<.0001*signal);
        std::cout<<"PASS voiced opening "<<rate<<" relative RMS "<<std::sqrt(noise/signal)<<"\n";
        const VowelSpectrum bounded(attack.sample,vowel,Mode::tracking,Opening{8160,19200,0,14400});
        const VowelSpectrum reference(attack.sample,vowel,Mode::direct,Opening{8160,19200,0,14400});
        const VowelSpectrum boundedKey(attack.sample,vowel,Mode::tracking,Opening{8160,0,11040,14400});
        require(!fast.lastFrame48() && bounded.lastFrame48()==14400);
        require(bounded.sourceFrame(19200)==14400 && bounded.sourceFrame(48000*3600.)==14400);
        require(boundedKey.sourceFrame(8160+11040)==11280 && boundedKey.sourceFrame(48000*3600.)<14400);
        for (auto invalid:{8160u,8159u,end,UINT32_MAX}) {
            try {
                VowelSpectrum bad(attack.sample,vowel,Mode::direct,Opening{8160,19200,0,invalid});
                require(false);
            } catch (const std::invalid_argument&) {}
        }
        const auto frozen=sing(bounded,113),truth=sing(reference,257);
        require(frozen==sing(bounded,1) && frozen!=rapid);
        double fixedPower=0,fixedError=0;
        for (unsigned i=0;i<rate;++i) {
            const double delta=double(frozen[i])-truth[i];
            fixedPower+=double(truth[i])*truth[i];
            fixedError+=delta*delta;
        }
        require(fixedPower>0 && fixedError<.0001*fixedPower);
        std::cout<<"PASS stable end "<<rate<<" relative RMS "<<std::sqrt(fixedError/fixedPower)<<"\n";
        const auto stretched=sing(slow,113);
        require(stretched==sing(slow,1) && tracked==sing(shortGate,257));
        const auto referenceSlow=sing(directSlow,257);
        double totalSlow=0,diffSlow=0;
        for (unsigned i=0;i<rate;++i) {
            const double delta=double(stretched[i])-referenceSlow[i];
            totalSlow+=double(referenceSlow[i])*referenceSlow[i];
            diffSlow+=delta*delta;
        }
        require(totalSlow>0 && diffSlow<.0001*totalSlow);
        std::cout<<"PASS timed sustain "<<rate<<" tracking vs direct RMS "<<std::sqrt(diffSlow/totalSlow)<<"\n";
        double power=0,error=0;
        for (unsigned i=0;i<rate;++i) {
            const double delta=double(sum[i])-tracked[i];
            power+=double(sum[i])*sum[i];
            error+=delta*delta;
        }
        require(power>0 && error<.0001*power);
        std::cout<<"PASS tracking "<<rate<<" Hz vibrato, bend, loop, 1/113, relative RMS "
                 <<std::sqrt(error/power)<<"\n";
        std::cout<<"PASS live spectrum "<<rate<<" Hz prefix, bend, loop and release\n";
    }

    require(transposeRecordedVowel(data,57,vowel,57)==original);
    for (unsigned i=0;i<7;++i) {
        auto bad=data;
        if (i==0) bad.pop_back();
        if (i==1) bad[16]=1;
        if (i==2) std::fill(bad.begin()+24,bad.end(),0);
        if (i==3) std::fill(bad.begin()+24,bad.end(),42);
        try {
            transposeRecordedVowel(bad,i==4?std::nan(""):57,i==5?end-10:vowel,i==6?70:69);
            require(false);
        } catch (const std::invalid_argument&) {}
    }
    std::cout<<"PASS spectral 220 to 440 Hz, 880 Hz resonance, prefix, identity, 7 refusals\n";
}

// An already looping recording joins a different key. The old and new
// pitch clocks must agree throughout the ramp, including a bend change.
static void phaseJoin(unsigned rate) {
    constexpr double tau=6.283185307179586;
    const double hz=440*std::exp2(7./12);
    std::vector<unsigned char> first(24000),second(24000);
    for (unsigned i=0;i<12000;++i) {
        auto put=[i](auto& pcm,double value) {
            auto word=uint16_t(std::lround(12000*value));
            pcm[2*i]=uint8_t(word);
            pcm[2*i+1]=uint8_t(word>>8);
        };
        put(first,std::sin(tau*440*i/48000));
        put(second,std::sin(tau*hz*i/48000+2.3));
    }
    VocalEvent a{0,1,VocalAction::on,69,1,{first.data(),12000,0,69,false,2400,8880,480}};
    VocalEvent b{0,1,VocalAction::on,76,1,{second.data(),12000,0,76,false,2400,8880,480}};
    a.alignVowel=b.alignVowel=true;
    b.join=true;
    VocalPlayer player;
    require(player.reset(rate));
    for (int n=0;n<5;++n) {
        auto invalid=b;
        if (!n) invalid.curveSource=100;
        if (n==1) invalid.overlap=48;
        if (n==2) invalid.sample.includesAir=true;
        if (n==3) invalid.elapsed=1;
        if (n==4) invalid.key=75;
        require(!player.dispatch(invalid));
    }
    require(player.dispatch(a) && player.dispatch({0,1,VocalAction::bend,0,3}));
    const double bend=std::exp2(3./12);
    // Stop inside the outgoing loop crossfade after a wrap.
    const unsigned count=unsigned(14600.*rate/(48000*bend));
    std::vector<float> prior(count);
    require(player.process(prior.data(),count,nullptr,0));
    auto checkpoint=player;
    require(player.dispatch(b));
    VocalEvent change{rate/1000,1,VocalAction::bend,0,-2};
    std::vector<float> pcm(rate/100),replay(pcm.size());
    require(player.process(pcm.data(),pcm.size(),&change,1));
    require(checkpoint.dispatch(b));
    for (unsigned i=0;i<pcm.size();++i) {
        if (i==change.offset) require(checkpoint.dispatch({0,1,VocalAction::bend,0,-2}));
        require(checkpoint.process(&replay[i],1,nullptr,0));
    }
    require(pcm==replay);
    double phase=tau*440*count*bend/rate;
    double worst=0;
    for (unsigned i=0;i<pcm.size();++i) {
        const double expected=12000./32768*std::sin(phase);
        worst=std::max(worst,std::abs(pcm[i]-expected));
        phase+=tau*hz*(i<change.offset?bend:std::exp2(-2./12))/rate;
    }
    require(worst<.001);
    std::cout<<"PASS phase loop and bend "<<rate<<" Hz, peak error "<<worst<<"\n";
}

// Worker prepares both voices. Audio processing below borrows immutable PCM.
static void heldTiming() {
    // Cut halfway through a pickup. Keep the arrival pinned and stretch
    // subsequent vowel distances by 3/2 while retaining the 30-frame lead.
    HeldTarget rows[]={{100,20},{200,40},{300,30}};
    require(validClosureWindow(0,100,493,200,48000));
    require(!validClosureWindow(0,100,492,200,48000));
    require(!validClosureWindow(0,100,101,200,48000));
    require(!validClosureWindow(100,100,500,0,48000));
    require(validClosureWindow(0,UINT64_MAX-177,UINT64_MAX,0,44100));
    require(!validClosureWindow(0,UINT64_MAX-384,UINT64_MAX,0,96000));
    require(retimeHeldTargets(rows,3,180,400,500)==HeldTiming::ok);
    require(rows[0].vowel==100 && rows[1].vowel==200 && rows[2].vowel==350 && rows[2].pickup==30);
    require(retimeHeldTargets(rows,3,185,500,250)==HeldTiming::collision);
    require(rows[1].vowel==200 && rows[2].vowel==350);
    require(retimeHeldTargets(rows,3,80,500,700)==HeldTiming::invalid);
    require(retimeHeldTargets(rows,3,240,500,UINT64_MAX)==HeldTiming::range);
    require(retimeHeldTargets(rows,3,240,500,370)==HeldTiming::ok && rows[2].vowel==295);
    HeldTarget ties[]={{2,0},{9,0},{11,0}};
    require(retimeHeldTargets(ties,3,4,14,9)==HeldTiming::ok);
    require(ties[1].vowel==6 && ties[2].vowel==8);
    HeldTarget late[]={{UINT64_MAX-500,10},{UINT64_MAX-200,20}};
    require(retimeHeldTargets(late,2,UINT64_MAX-400,UINT64_MAX,UINT64_MAX-100)==HeldTiming::ok);
    require(late[1].vowel==UINT64_MAX-250);
    std::cout<<"PASS held timing pickup, repeated edit, rounding and rollback\n";
}

static void revisionFade() {
    for (unsigned hz:{44100,48000,96000}) {
        const auto n=VocalRevisionFade::frames(hz);
        std::vector<float> old(n,.75f),next(n+2,-.25f);
        VocalRevisionFade patch;
        require(patch.capture(hz,-10,old.data(),n));
        old[1]=std::numeric_limits<float>::quiet_NaN();
        require(!patch.capture(hz,-10,old.data(),n));
        require(!patch.capture(hz,INT64_MAX,next.data(),n));
        require(!patch.capture(22050,0,next.data(),n));
        require(!patch.capture(hz,0,next.data(),n-1));
        patch.mix(-11,next.data(),unsigned(next.size()));
        require(next[0]==-.25f && next[1]==.75f && next[n]==-.25f && next[n+1]==-.25f);
        require(std::is_sorted(next.rbegin()+1,next.rend()-1));
        std::vector<float> split(n,-.25f);
        patch.mix(-10,split.data(),17);
        patch.mix(7,split.data()+17,n-17);
        require(std::equal(split.begin(),split.end(),next.begin()+1));
        // Switch a second time before the first transition completes.
        const auto gap=n/3;
        VocalRevisionFade raw,joined;
        std::vector<float> second(n,-.25f),third(n,.5f);
        require(raw.capture(hz,-10+int(gap),second.data(),n));
        require(joined.chain(hz,-10+int(gap),raw,patch));
        require(!joined.chain(hz,-9+int(gap),raw,patch));
        require(!joined.chain(22050,-10+int(gap),raw,patch));
        joined.mix(-10+int(gap),third.data(),n);
        for (unsigned i=0;i<n;++i) {
            const auto from=i+gap<n ? split[i+gap] : -.25f;
            require(third[i]==VocalRevisionFade::blend(from,.5f,i,n));
        }
        patch.clear();
        patch.mix(-10,split.data(),n);
        require(std::equal(split.begin(),split.end(),next.begin()+1));
        std::cout<<"PASS revision "<<hz<<" Hz "<<n<<" frames, rollback and seek\n";
    }
}

static void glides() {
    using Issue=VowelGlide::Issue;
    const char* ipa[]={"a\xca\x8a","a\xc9\xaa","e\xc9\xaa","o\xca\x8a","\xc9\x94\xc9\xaa"};
    const char* arpa[]={"AW","AY","EY","OW","OY"};
    for (unsigned i=0;i<5;++i) {
        FormantLyric lyric{"display","reading","en-US","ipa",{ipa[i]}};
        auto p=planVowelGlide(lyric,1154);
        require(p.issue==Issue::approximation && p.split48==769);
        require(p.first[0]=="aaeoo"[i] && p.second[0]=="uiiui"[i]);
        require(lyric.text=="display" && *lyric.pronunciation=="reading" && lyric.symbols.front()==ipa[i]);
        lyric.alphabet="arpabet"; lyric.symbols={arpa[i]};
        auto q=planVowelGlide(lyric,1152);
        require(q.issue==Issue::approximation && q.split48==768);
        require(!std::strcmp(q.first,p.first) && !std::strcmp(q.second,p.second));
        require(planVowelGlide(lyric,1151).issue==Issue::tooShort);
    }
    FormantLyric bad{"x",{},"en","arpabet",{"AY1"}};
    require(planVowelGlide(bad,2000).issue==Issue::unsupported);
    bad.symbols={"AA","IH"};
    require(planVowelGlide(bad,2000).issue==Issue::sequence);
    bad.alphabet="other";
    require(planVowelGlide(bad,2000).issue==Issue::alphabet);
    bad.language="ja";
    require(planVowelGlide(bad,2000).issue==Issue::language);
    std::cout<<"PASS vowel routes 5 IPA and 5 ARPAbet, explicit approximation\n";
}

static void japaneseCV() {
    using I=JapaneseCV::Issue;
    const char* arpa[]={"B","CH","D","DH","F","G","HH","JH","K","L","M","N","P","R","S","SH","T","TH","V","W","Y","Z","ZH"};
    const char* ipa[]={"b","t\xca\x83","d","\xc3\xb0","f","\xc9\xa1","h","d\xca\x92","k","l","m","n","p","\xc9\xb9","s","\xca\x83","t","\xce\xb8","v","w","j","z","\xca\x92"};
    const char* ja[]={"b","t\xcd\xa1\xc9\x95","d","z","\xc9\xb8","\xc9\xa1","h","d\xcd\xa1\xca\x91","k","\xc9\xbe","m","n","p","\xc9\xbe","s","\xc9\x95","t","s","v","w","j","z","d\xcd\xa1\xca\x91"};
    using C=JapaneseConsonant;
    using CI=C::Issue;
    using Mode=C::Mode;
    const Mode modes[]={Mode::voicedStop,Mode::unvoiced,Mode::voicedStop,Mode::none,
        Mode::unvoiced,Mode::voicedStop,Mode::unvoiced,Mode::none,Mode::unvoiced,Mode::none,
        Mode::nasal,Mode::nasal,Mode::unvoiced,Mode::none,Mode::unvoiced,Mode::unvoiced,
        Mode::unvoiced,Mode::unvoiced,Mode::none,Mode::none,Mode::none,Mode::none,Mode::none};
    for (unsigned i=0;i<23;++i) {
        FormantLyric line{"display","reading","en-US","arpabet",{"AA",arpa[i]}};
        const auto left=planJapaneseConsonant(line,1);
        const auto right=planJapaneseConsonant({"x",{},"en-GB","ipa",{ipa[i]}},0);
        require(left.index==1 && right.index==0 && left.mode==right.mode && left.issue==right.issue);
        for (auto p:{left,right}) {
            require(p.mode==modes[i] && !std::strcmp(p.sourceIpa,ipa[i]));
            if (modes[i]==Mode::none) require(p.issue==CI::unsupported && !p.target);
            else {
                require(!std::strcmp(p.target,ja[i]));
                require(p.issue==(std::strcmp(ipa[i],ja[i])?CI::approximation:CI::exact));
            }
        }
        require(line.symbols[1]==arpa[i] && line.text=="display" && line.pronunciation=="reading");
    }
    auto ng=planJapaneseConsonant({"x",{},"en","arpabet",{"NG"}},0);
    auto velar=planJapaneseConsonant({"x",{},"en","ipa",{"ŋ"}},0);
    for (auto p:{ng,velar})
        require(p.mode==Mode::nasal && p.issue==CI::approximation && !std::strcmp(p.target,"ɴ"));
    require(planJapaneseCV({"x",{},"en","arpabet",{"NG","AA"}},3120).issue==I::onset);
    require(planJapaneseConsonant({"x",{},"en","ipa",{"g"}},0).issue==CI::unknown);
    require(planJapaneseConsonant({"x",{},"en","arpabet",{"S"}},1).issue==CI::sequence);
    require(planJapaneseConsonant({"x",{},"en","x-sampa",{"S"}},0).issue==CI::alphabet);
    require(planJapaneseConsonant({"x",{},"es","ipa",{"s"}},0).issue==CI::language);
    std::cout<<"PASS isolated English consonants, 24 IPA/ARPAbet pairs and diagnostics\n";
    for (unsigned i=0;i<23;++i) {
        FormantLyric word{"display","reading","en","arpabet",{arpa[i],"AA"}};
        auto a=planJapaneseCV(word,2400);
        auto b=planJapaneseCV({"x",{},"en-US","ipa",{ipa[i],"\xc9\x91"}},2400);
        for (auto p:{a,b}) {
            require(p.issue==I::approximation && !std::strcmp(p.onset,ja[i]));
            require(p.onsetChanged==bool(std::strcmp(ipa[i],ja[i])));
            require(!std::strcmp(p.first,"a") && !p.second && !p.split48);
        }
        require(word.symbols[0]==arpa[i] && *word.pronunciation=="reading");
    }
    auto plan=[](const char* onset,const char* vowel) {
        return planJapaneseCV({"x",{},"en-GB","arpabet",{onset,vowel}},2400);
    };
    require(!std::strcmp(plan("S","IY").onset,"\xc9\x95"));
    require(!std::strcmp(plan("T","UW").onset,"t\xcd\xa1s"));
    require(!std::strcmp(plan("HH","IH").onset,"\xc3\xa7"));
    auto glide=plan("L","AY");
    require(glide.onsetChanged && glide.split48==1600 && *glide.second=='i');
    require(plan("NG","AA").issue==I::onset && plan("S","AA1").issue==I::nucleus);
    require(planJapaneseCV({"x",{},"en","ipa",{"s","t","i"}},2400).issue==I::sequence);
    require(planJapaneseCV({"x",{},"en","ipa",{"i"}},0).issue==I::timing);
    require(planJapaneseCV({"x",{},"es","ipa",{"i"}},2400).issue==I::language);
    require(planJapaneseCV({"x",{},"en","other",{"i"}},2400).issue==I::alphabet);
    std::cout<<"PASS CV 23 onset pairs, context and diagnostics\n";
}

static void groups() {
    using I=JapaneseCV::Issue;
    FormantLyric input{"unit","reading","en","arpabet",{"S","K","AY","N"}};
    std::vector<SyllableGroup> spans{{1,15000,"AA"},{2,39000},{1,22500,"AA"}};
    auto automatic=timeJapaneseSyllable(input,"AA",61500,{1400,2000,1900});
    require(automatic.issue==I::approximation && automatic.parts.size()==3);
    require(automatic.parts[1].start48==3536 && automatic.parts[2].start48==63500);
    require(automatic.parts[1].target.split48==39976);
    require(timeJapaneseSyllable(input,"AA",5000,{1400,2000,1900}).issue==I::timing);
    require(timeJapaneseSyllable(input,"",61500).issue==I::sequence);
    require(timeJapaneseSyllable(input,"AA",61500,{1,2}).issue==I::sequence);
    require(timeJapaneseSyllable(input,"AA",UINT64_MAX).issue==I::timing);
    require(timeJapaneseSyllable({"x",{},"en","ipa",{"s","k","i","n"}},"i",4800).parts.size()==3);
    require(timeJapaneseSyllable({"x",{},"en","ipa",{"i","i"}},"i",4800).issue==I::sequence);
    require(timeJapaneseSyllable({"x",{},"en","ipa",{"s","k"}},"i",4800).issue==I::nucleus);
    std::cout<<"PASS automatic 48 kHz syllable timing and refusals\n";
    auto proposal=planJapaneseSyllable(input,spans);
    require(proposal.issue==I::approximation && proposal.parts.size()==3);
    require(proposal.parts[1].start48==15000 && proposal.parts[1].target.split48==26000);
    require(proposal.parts[2].start48==54000 && proposal.parts[2].support);
    require(proposal.parts[2].firstPhone==3 && *proposal.parts[2].target.onset=='n');
    require(input.symbols.size()==4 && input.symbols.back()=="N");
    spans[0].support="AW";
    require(planJapaneseSyllable(input,spans).issue==I::nucleus);
    spans[0].support="AA"; spans[1].duration48=UINT64_MAX;
    require(planJapaneseSyllable(input,spans).issue==I::timing);
    spans[1].duration48=1400;spans.pop_back();
    require(planJapaneseSyllable(input,spans).issue==I::sequence);
    input.symbols={"S","K","AY"};spans[0].support="";
    require(planJapaneseSyllable(input,spans).parts.empty());
    std::cout<<"PASS cluster source mapping and diagnostics\n";
}

static void literalKana() {
    using I=KanaWord::Issue;
    using T=KatakanaTiming::Issue;
    auto word=[](const std::string& text){return readKanaWord({text,{},"ja"});};
    const auto street=word("ストリート");
    require(street.issue==I::ok && street.units.size()==4 && street.units[2].morae==2);
    require(street.units[0].support && street.units[1].support && street.units[3].support);
    auto quick=timeKanaWord(street,0,4,9600);
    require(quick.issue==T::ok && quick.edges48==std::vector<uint32_t>({0,1200,2400,8400,9600}));
    require(timeKanaWord(street,0,4,38400).edges48==
            std::vector<uint32_t>({0,7680,15360,30720,38400}));
    auto custom=readKanaWord({"street","ストリート","ja-JP"});
    require(custom.issue==I::ok && !custom.units.front().support);
    require(timeKanaWord(custom,0,4,9600).edges48[1]==1920);
    const auto nasal=word("あん");
    require(nasal.units[1].nasal && timeKanaWord(nasal,0,2,17200).edges48[1]==10000);
    const auto joined=word("きゃしゅちょピョファヴォ");
    require(joined.issue==I::ok && joined.units.size()==6 && joined.units[0].bytes==6 &&
            joined.render.syllables[0].symbols==std::vector<std::string>({"kʲ","a"}) &&
            joined.render.syllables[1].symbols==std::vector<std::string>({"ɕ","ɯ"}));
    const auto decomposed=word("か\u3099ハ\u309aう\u3099");
    const auto composed=word("がパゔ");
    require(decomposed.issue==I::ok && decomposed.units[2].byteOffset==12);
    for (unsigned i=0;i<3;++i) require(decomposed.render.syllables[i].symbols==
                                      composed.render.syllables[i].symbols);
    const auto closed=readKanaWord({"マッカ",{},"ja"},true);
    require(closed.issue==I::ok && closed.units.size()==2 && closed.units[0].closureAfter &&
            closed.units[0].bytes==6 && closed.units[1].byteOffset==6);
    require(timeKanaWord(closed,0,2,24800).edges48==std::vector<uint32_t>({0,14800,24800}));
    require(kanaVowelFrames(closed.units[0],14800)==10000);
    require(timeKanaWord(closed,0,1,1).issue==T::duration);
    require(readKanaWord({"っか",{},"ja"},true).issue==I::closure);
    require(readKanaWord({"まっっか",{},"ja"},true).issue==I::closure);
    require(readKanaWord({"まっー",{},"ja"},true).issue==I::kana);
    require(readKanaWord({"まっ",{},"ja"},true).units.front().closureAfter);
    require(word("ーあ").issue==I::kana && word("あっか").issue==I::closure);
    require(word("あんゃ").issue==I::kana && word("あA").byteOffset==3);
    require(word("あA").render.syllables.empty() && word("あA").units.empty());
    require(readKanaWord({"あ","","ja"}).issue==I::input);
    require(readKanaWord({"あ",{},"ja","ipa",{"a"}}).issue==I::input);
    require(readKanaWord({"あ",{},"en"}).issue==I::language);
    require(timeKanaWord(street,1,4,1000).issue==T::range);
    require(timeKanaWord(street,0,4,3).issue==T::duration);
    require(timeKanaWord(street,0,4,UINT32_MAX).edges48.back()==UINT32_MAX);
    std::string many;
    for (unsigned i=0;i<64;++i) many+="ま";
    require(word(many).issue==I::ok && word(many+"ま").issue==I::limit);
    std::cout<<"PASS words literal kana long, support, nasal, digraph, voicing and limits\n";
}

static void alignedWords() {
    using K=KatakanaWord;
    using I=K::Issue;
    auto align=[](std::string reading,std::vector<std::string> phones) {
        const LexiconKey key{"local","1","v"};
        auto word=splitEnglishWord(key,"en","test",phones);
        require(word.issue==EnglishWord::Issue::ok);
        return alignKatakanaWord({"test",reading,"en"},key,{word.entry});
    };
    auto lot=align("ノット",{"N","AA1","T"});
    require(lot.issue==I::ok && lot.links.size()==2 && lot.links[1].bytes==6 &&
            lot.render.syllables[0].symbols.back()=="o" && lot.render.syllables[0].pronunciation=="ノット");
    auto street=align("ストリート",{"S","T","R","IY1","T"});
    require(street.issue==I::ok && street.links.size()==4 &&
            street.links[2].role==K::Role::nucleus && street.links[2].bytes==6 &&
            street.render.stress[2]==LexicalStress::primary &&
            street.render.stress[3]==LexicalStress::unspecified);
    auto lights=align("ライツ",{"L","AY1","T","S"});
    require(lights.issue==I::ok && lights.links[1].role==K::Role::offglide &&
            lights.links[2].phoneCount==2);
    auto hands=align("ハンズ",{"HH","AE1","N","D","Z"});
    require(hands.issue==I::ok && hands.links.back().phoneCount==2);
    auto little=align("リトル",{"L","IH1","T","AH0","L"});
    require(little.issue==I::ok && little.render.syllables[1].symbols.back()=="o");
    require(align("リトル",{"L","IH1","T","AH1","L"}).issue==I::mismatch);
    require(align("ママア",{"M","AA","M","AH"}).issue==I::mismatch);
    require(align("まま",{"M","AA","M","AH"}).issue==I::kana);
    require(align("ノッ",{"N","AA","T"}).issue==I::mismatch);
    auto wrong=align("マナ",{"M","AA1","M","AH0"});
    require(wrong.issue==I::mismatch && wrong.syllable==1 && wrong.byteOffset==3 &&
            wrong.links.empty() && wrong.render.syllables.empty());
    require(alignKatakanaWord({"test","ママ","en","ipa",{"m","a"}},{},{}).issue==I::input);
    using T=KatakanaTiming::Issue;
    const auto paper=align("ペイパー",{"P","EY1","P","ER0"});
    auto timed=timeKatakanaWord(paper,0,3,11520);
    require(timed.issue==T::ok && timed.edges48==std::vector<uint32_t>({0,4039,5536,11520}));
    auto part=timeKatakanaWord(paper,0,2,8880);
    require(part.edges48==std::vector<uint32_t>({0,6480,8880}));
    require(timeKatakanaWord(paper,2,1,4800).edges48.back()==4800);
    require(timeKatakanaWord(lot,0,2,5760).edges48==std::vector<uint32_t>({0,4224,5760}));
    require(timeKatakanaWord(street,0,4,16176).edges48==
            std::vector<uint32_t>({0,3312,4848,14640,16176}));
    require(timeKatakanaWord(street,0,4,4800).edges48==
            std::vector<uint32_t>({0,1370,2005,4165,4800}));
    require(timeKatakanaWord(street,0,2,10100).edges48[1]==6900);
    require(timeKatakanaWord(lights,0,3,14400).edges48[2]==14400-101*48);
    require(timeKatakanaWord(hands,0,3,14400).edges48[2]==14400-69*48);
    require(timeKatakanaWord(wrong,0,2,4800).issue==T::alignment);
    require(timeKatakanaWord(paper,1,3,4800).issue==T::range);
    require(timeKatakanaWord(paper,0,3,3).issue==T::duration);
    require(timeKatakanaWord(paper,0,3,UINT32_MAX).edges48.back()==UINT32_MAX);
    auto corrupt=paper;
    corrupt.links[1].firstPhone=UINT32_MAX;
    auto rejected=timeKatakanaWord(corrupt,0,3,4800);
    require(rejected.issue==T::alignment && rejected.unit==1 && rejected.edges48.empty());
    std::cout<<"PASS words weighted long vowel, stress, cluster, cap, slices and bounds\n";
    std::cout<<"PASS words katakana onset, LOT, closure, offglide, coda, no partials\n";
}

static void romanChecks() {
    using C=ConnectedLyrics;
    using I=C::Issue;
    using W=WordPronunciation;
    const LexiconKey key{"local","1","main"};
    const auto to=splitEnglishWord(key,"en","to",{"T","UW1"}).entry;
    const C::Note note{"note",0,480};
    auto mixed=planSungTokens({"歌","KYA, to ん cl shi ー","und"},key,{to},note);
    require(mixed.issue==I::ok && mixed.phrase.words.size()==6 &&
            mixed.phrase.words[1].offset==5 && mixed.phrase.words[3].offset==12);
    const auto& row=mixed.assignment.rows.front();
    require(row.parts.size()==6 && row.parts[0].symbols==std::vector<std::string>({"kʲ","a"}) &&
            row.parts[1].symbols==to.syllables[0] && row.parts[2].kind==PhoneAllocation::Kind::nasal &&
            row.parts[3].release==LyricAssignment::Release::sh && row.parts.back().symbols[0]=="i");
    require(mixed.phrase.units[0].render.syllables[0].text=="歌" &&
            mixed.phrase.units[1].render.syllables[0].pronunciation=="KYA, to ん cl shi ー");
    for (unsigned hz:{44100u,48000u,96000u}) {
        auto timed=planLyricFrames(hz,hz,mixed.phrase,row);
        require(timed.timing.issue==PhoneAllocation::Issue::none && timed.slots.size()==7 &&
                timed.slots[4].closure && timed.timing.edges.back()==hz);
    }
    auto jp=planSungTokens({"to",{},"ja"},key,{to},note);
    require(jp.issue==I::ok && jp.assignment.rows[0].parts[0].symbols==std::vector<std::string>({"t","o"}));
    auto miss=planSungTokens({"to",{},"und"},key,{},note);
    require(miss.issue==I::ok && miss.phrase.words[0].dictionary.issue==W::Issue::missing);
    require(planSungTokens({"to",{},"en"},key,{},note).issue==I::phrase);
    auto version=planSungTokens({"to",{},"und"},{"local","2","main"},{to},note);
    require(version.issue==I::phrase && version.phrase.words[0].dictionary.issue==W::Issue::version);
    require(planSungTokens({"to",{},"und"},{"local","1","alt"},{to},note).issue==I::phrase);
    auto dup=planSungTokens({"to",{},"und"},key,{to,to},note);
    require(dup.issue==I::phrase && dup.phrase.words[0].dictionary.issue==W::Issue::ambiguous);
    require(planSungTokens({"ka qqq",{},"und"},key,{},note).assignment.rows.empty());
    auto manual=planSungTokens({"to",{},"ja","ipa",{"a"}},key,{to},note);
    require(manual.issue==I::ok && manual.phrase.units[0].render.source==W::Source::manual);
    auto stop=planSungTokens({"xtsu SA nn",{},"ja-JP"},key,{},note);
    require(stop.issue==I::ok && stop.assignment.rows[0].parts[0].release==LyricAssignment::Release::s &&
            stop.assignment.rows[0].parts.back().symbols[0]=="ɴ");
    unsigned count=0;
    LiveFormantVoice voice;
    require(voice.reset(48000));
    for (std::string stem:{"","k","g","s","z","t","d","n","h","b","p","m","r","y","w","sh","j",
                           "ch","ts","f","v","ky","gy","ny","hy","by","py","my","ry","sy","zy","ty","kw","gw"})
        for (char v:std::string("aiueo")) {
            auto r=planSungTokens({stem+v,{},"ja"},key,{},note);
            require(r.issue==I::ok);
            const auto& tokens=r.assignment.rows[0].parts[0].symbols;
            require(tokens.size()==(stem.empty()?1u:2u) && tokens.back()==(v=='u'?"ɯ":std::string(1,v)));
            require(voice.start(60,.8,{{710,1190,2650},stem.empty()?"":tokens.front(),100}));
            float pcm[4800];
            require(voice.render(pcm,4800) && *std::max_element(pcm,pcm+4800)>.00001f);
            ++count;
        }
    std::cout<<"PASS roman "<<count<<" PCM, mixed tokens, dictionary precedence and diagnostics\n";
}

static void connectedChecks() {
    using C=ConnectedLyrics;
    using I=C::Issue;
    using R=LyricAssignment::Release;
    using K=PhoneAllocation::Kind;
    const std::vector<LyricAssignment::Item> ids={{"a"},{"b"}};
    const std::vector<LyricAssignment::Link> links={{{"a"},{"x"}},{{"b"},{"y"}}};
    auto pair=[&](std::string first,std::string second,int start,bool chord=false) {
        std::vector<C::Note> notes={{"y",start,start+10},{"x",0,10}};
        if (chord) notes.push_back({"z",start,start+10});
        return planConnectedLyrics(first+" "+second,{{first,{},"ja"},{second,{},"ja"}},
                                   {},{},ids,notes,links);
    };
    auto held=pair("っ","し",10);
    require(held.issue==I::ok);
    const auto& stop=held.assignment.rows[1].parts.front();
    require(stop.kind==K::closure && stop.release==R::sh);
    for (auto start:{9,11}) require(pair("っ","し",start).assignment.rows[1].parts[0].release==R::none);
    require(pair("っ","し",10,true).assignment.rows[1].parts[0].release==R::none);
    auto silent=pair("ッ","か",10);
    auto s=pair("あっ","さ",10);
    require(s.assignment.rows[1].parts[0].release==R::s);
    auto inside=planConnectedLyrics("あっし",{{"あっし",{},"ja"}},{},{},{{"u"}},
                                    {{"n",0,10}},{{{"u"},{"n"}}});
    require(inside.issue==I::ok && inside.assignment.rows[0].parts[0].release==R::sh);
    auto prefix=pair("し","ーか",10);
    require(prefix.issue==I::ok && prefix.assignment.rows[0].parts.size()==2 &&
            prefix.assignment.rows[0].parts[0].symbols[0]=="i" &&
            prefix.phrase.units[1].kana.units[0].byteOffset==3 &&
            prefix.phrase.units[1].render.syllables[0].text=="ーか");
    auto combined=pair("あ","っし",14);
    require(combined.issue==I::ok && combined.assignment.rows[0].parts[0].release==R::sh &&
            planLyricFrames(48000,4800,combined.phrase,combined.assignment.rows[0]).slots.size()==2);
    auto vowel=pair("きょ","ー",14);
    require(vowel.issue==I::ok && vowel.assignment.rows[0].parts.front().symbols==
            std::vector<std::string>{"o"});
    require(pair("ん","ー",10).assignment.rows[0].parts.front().kind==K::nasal);
    require(pair("ー","あ",10).issue==I::missingVowel);
    require(alignLyricPhrase("ー",{{"ー",{},"ja"}},{},{}).issue==LyricPhrase::Issue::kana);
    auto seed=planConnectedLyrics("ー",{{"ー",{},"ja"}},{},{},{{"u"}},{{"n",0,1}},
                                   {{{"u"},{"n"}}},"a");
    require(seed.issue==I::ok && seed.assignment.rows[0].parts[0].symbols[0]=="a");
    ArpabetBank bank("test","1");
    VocalLine::Sound sound;
    require(resolveClosure(stop,bank,sound)==ClosureSound::missing);
    require(resolveClosure(silent.assignment.rows[1].parts[0],bank,sound)==ClosureSound::silence);
    std::vector<unsigned char> raw(9600);
    for (unsigned i=1;i<raw.size();i+=2) raw[i]=i%4==1?16:240;
    auto packet=VocalSample::packet48(raw.data(),raw.size(),48000);
    require(bank.add("SH",packet.data(),packet.size())==ArpabetBank::Issue::added);
    require(resolveClosure(stop,bank,sound)==ClosureSound::ready);
    for (unsigned hz:{44100u,48000u,96000u}) {
        const auto n=hz/10;
        auto t=planLyricFrames(hz,n,held.phrase,held.assignment.rows[1]);
        require(t.timing.edges==std::vector<unsigned>({0,n}) && t.slots.front().closure);
        auto u=planLyricFrames(hz,n,vowel.phrase,vowel.assignment.rows[0]);
        require(u.timing.issue==PhoneAllocation::Issue::none && u.slots.front().count==1);
        auto f=planLyricFrames(hz,n,inside.phrase,inside.assignment.rows[0]);
        const auto dry=planPhoneFrames(hz,n,{{K::vowel},{K::closure},{K::vowel}});
        require(f.timing.edges==dry.edges && f.slots[1].closure);
        LiveVocalScore score;
        require(score.prepare(hz,hz,{{0.,double(n),1,60,.8f,{{},&sound}}}).issue==LiveVocalScore::Issue::ok);
        std::vector<float> pcm(n);
        require(score.render(pcm.data(),n,{0,60}) && *std::max_element(pcm.begin(),pcm.end())>.001f);
        std::cout<<"PASS linked closure "<<hz<<" isolated SH, sustained vowel and breaks\n";
    }
    require(resolveClosure(s.assignment.rows[1].parts[0],bank,sound)==ClosureSound::missing && !sound.sample.pcm);
}

static void assignmentChecks() {
    using A=LyricAssignment;
    using I=A::Issue;
    using V=std::vector<std::string>;
    const LexiconKey key{"lex","r1","main"};
    const auto word=splitEnglishWord(key,"en","reply",{"R","IH0","P","L","AY1"});
    const auto one=splitEnglishWord(key,"en","out",{"AW1","T"});
    const auto phrase=alignLyricPhrase("reply あかん out",{{"reply",{},"en"},
        {"あかん",{},"ja"},{"out",{},"en"}},key,{word.entry,one.entry});
    require(phrase.issue==LyricPhrase::Issue::ok);
    const std::vector<A::Item> units={{"a",20},{"b",0},{"c",40}};
    std::vector<A::Item> notes={{"x",960},{"y",0},{"z",480}};
    auto assign=[&](V u,V n) {return assignLyricNotes(phrase,units,notes,{{u,n}});};
    auto a=assign({"a"},{"x","y","z"});
    require(a.issue==I::ok && a.rows[1].parts.size()==2 &&
        a.rows[1].parts[0].symbols==V({"R","IH","P"}) &&
        a.rows[1].parts[1].symbols==V({"L","AA"}) &&
        a.rows[2].parts[0].symbols==V({"AA"}) &&
        a.rows[0].parts[0].symbols==V({"AY"}) &&
        a.rows[2].parts[0].stress==LexicalStress::primary);
    auto b=assign({"b"},{"x","y","z"});
    require(b.issue==I::ok && b.rows[1].parts.size()==2 &&
        b.rows[1].parts[1].symbols==V({"k","a"}) && b.rows[2].parts[0].symbols==V({"a"}) &&
        b.rows[0].parts.size()==2 && b.rows[0].parts[1].kind==PhoneAllocation::Kind::nasal);
    auto c=assign({"c"},{"x","y","z"});
    require(c.issue==I::ok && c.rows[1].parts[0].symbols==V({"AA"}) &&
        c.rows[0].parts[0].symbols==V({"AW","T"}));
    const auto held=planLyricFrames(48000,9600,phrase,c.rows[2]);
    const auto tail=planLyricFrames(48000,9600,phrase,c.rows[0]);
    require(held.timing.edges==std::vector<unsigned>({0,9600}) &&
            tail.timing.edges==std::vector<unsigned>({0,8064,9600}) && tail.slots[1].first==1);
    const auto kana=alignLyricPhrase("かーっさん",{{"かーっさん",{},"ja"}},key,{});
    auto note=assignLyricNotes(kana,{{"v"}},{{"n"}},{{{"v"},{"n"}}});
    require(note.issue==I::ok);
    for (unsigned hz:{44100u,48000u,96000u}) {
        auto frames=planLyricFrames(hz,hz/5,kana,note.rows[0]);
        require(frames.timing.issue==PhoneAllocation::Issue::none && frames.slots.size()==4 &&
                frames.slots[1].closure && frames.slots[2].part==1 &&
                frames.timing.edges[1]==unsigned(std::round((hz/5)*2./4.2)) &&
                frames.timing.edges.back()==hz/5);
        auto explicitTime=planLyricFrames(hz,hz/5,kana,note.rows[0],{0,1000,1200,2000,hz/5});
        require(explicitTime.timing.edges[1]==1000 && explicitTime.timing.edges[3]==2000);
        auto invalid=planLyricFrames(hz,hz/5,kana,note.rows[0],{0,1000,900,2000,hz/5});
        require(invalid.timing.issue==PhoneAllocation::Issue::timing && invalid.slots.empty());
    }
    auto pairs=assign({"a","b"},{"x","y"});
    require(pairs.rows[1].labels.front()==1 && pairs.rows[0].labels.front()==0);
    notes[0].tick.reset();
    require(assign({"a","b"},{"x","y"}).rows[0].labels.front()==1);
    notes[0].tick=0;
    require(assign({"a","b"},{"y","x"}).rows[1].labels.front()==1);
    auto group=assign({"a","b"},{"x","y","z"});
    require(group.rows[0].parts.size()==5 && group.rows[2].labels[1]==1);
    auto stacked=assignLyricNotes(phrase,units,notes,{{{"a"},{"x"}},{{"c"},{"x"}}});
    require(stacked.rows[0].parts.size()==3 && stacked.rows[0].labels.size()==2);
    auto missing=assignLyricNotes(phrase,units,notes,{{{"a"},{"x"}},{{"c"},{"q"}}});
    require(missing.issue==I::link && missing.index==1 && missing.rows.empty());
    require(assign({"b"},{"x","x"}).issue==I::link);
    auto manual=alignLyricPhrase("x",{{"x",{},"ja","ipa",{"k","a","s"}}},key,{});
    require(assignLyricNotes(manual,{{"u"}},notes,{{{"u"},{"y","z"}}}).issue==I::nucleus);
    auto written=assignLyricNotes(manual,{{"u"}},notes,{{{"u"},{"y","z"},A::Nucleus{0,1}}});
    require(written.issue==I::ok && written.rows[1].parts[0].symbols==V({"k","a"}) &&
            written.rows[2].parts[0].symbols==V({"a","s"}));
    std::cout<<"PASS lyric assignment order, ties, IPA, nasal, diphthong and coda\n";
}

static void lyricPhraseChecks() {
    using I=LyricPhrase::Issue;
    const LexiconKey key{"test","1","a"};
    auto word=splitEnglishWord(key,"en","open",{"OW1","P","AH0","N"});
    std::vector<FormantLyric> units={{"花","はな","ja"},{"O",{},"en"},{"pen",{},"en"}};
    auto p=alignLyricPhrase("花, “OPEN!”",units,key,{word.entry});
    require(p.issue==I::ok && p.words.size()==2 && p.words[1].first==1 && p.words[1].count==2);
    require(p.units[0].kana.units.size()==2 && p.units[1].render.syllables[0].text=="O" &&
            p.units[2].render.syllables[0].symbols==std::vector<std::string>({"P","AH","N"}) &&
            p.units[2].render.stress.front()==LexicalStress::unstressed);
    units[1].pronunciation="オー";
    auto match=alignLyricPhrase("花 open",units,key,{word.entry});
    require(match.issue==I::ok && match.units[1].render.syllables.front().alphabet=="ipa");
    units[2].pronunciation="マ";
    auto bad=alignLyricPhrase("花 open",units,key,{word.entry});
    require(bad.issue==I::reading && bad.words[1].unit==2 &&
            bad.units[1].render.syllables.empty() && bad.units[0].kana.units.size()==2);
    units[2]={"pen",{},"en","ipa",{"a"}};
    require(alignLyricPhrase("花 open",units,key,{word.entry}).issue==I::manual);
    require(alignLyricPhrase("pen",{units[2]},key,{}).units[0].render.source==WordPronunciation::Source::manual);
    require(alignLyricPhrase("open",{{"o",{},"en"},{"p",{},"en"},{"en",{},"en"}},key,{word.entry}).issue==I::count);
    require(alignLyricPhrase("open",{{"open",{},"en"}},key,{word.entry,word.entry}).words[0].dictionary.issue==WordPronunciation::Issue::ambiguous);
    require(alignLyricPhrase("open",{{"open",{},"en"}},{"test","2","a"},{word.entry}).words[0].dictionary.issue==WordPronunciation::Issue::version);
    require(alignLyricPhrase("open",{{"one",{},"en"}},key,{word.entry}).issue==I::spelling);
    auto reading=alignLyricPhrase("x",{{"x","Open","en"}},key,{word.entry});
    require(reading.issue==I::ok && reading.units[0].render.syllables.size()==2 &&
            reading.units[0].render.syllables[1].pronunciation=="Open");
    std::cout<<"PASS lyric phrase mixed words, stress, reading and atomic rejection\n";
}

static void unsplitWords() {
    using I=EnglishWord::Issue;
    using L=LexicalStress;
    auto split=[](const std::vector<std::string>& phones){
        return splitEnglishWord({"local","2","a"},"en-US","test",phones);
    };
    {
        using MI=MelismaPlan::Issue;
        const std::vector<MelismaPlan::Note> notes={{"c",960},{"a",-120},{"b",480}};
        for (auto token:{"AW","AY","EY","OW","OY","IY"}) {
            const std::string v=token;
            const auto input=split({"T",v+"1","M"});
            auto plan=planEnglishMelisma(input,0,notes,"reading");
            require(plan.issue==MI::none && plan.rows.size()==3 && plan.stress==L::primary);
            require(plan.source.pronunciation=="reading" && plan.source.symbols==input.entry.syllables[0]);
            const std::string opening=v=="IY"?v:v=="EY"?"EH":v=="OW"||v=="OY"?"AO":"AA";
            const auto& rows=plan.rows;
            require(rows[0].note.id=="a" && rows[1].note.id=="b" && rows[2].note.id=="c");
            require(rows[0].symbols==std::vector<std::string>({"T",opening}));
            require(rows[1].symbols==std::vector<std::string>({opening}));
            require(rows[2].symbols==std::vector<std::string>({v,"M"}));
            require(rows[2].begin==1 && rows[2].end==3 && rows[2].nucleus==1);
            require(planEnglishMelisma(input,0,{{"a",0}}).rows.at(0).symbols==plan.source.symbols);
        }
        const FormantLyric kana{"display","reading","ja","ipa",{"k","j","a","n"}};
        auto mapped=planMelisma(kana,2,notes);
        require(mapped.issue==MI::none && mapped.source.text=="display");
        require(mapped.rows[0].symbols==std::vector<std::string>({"k","j","a"}));
        require(mapped.rows[1].symbols==std::vector<std::string>({"a"}));
        require(mapped.rows[2].symbols==std::vector<std::string>({"a","n"}));
        require(planMelisma(kana,2,{{"x",0},{"y",0}}).issue==MI::ambiguous);
        require(planMelisma(kana,2,{{"x",0},{"x",20}}).issue==MI::note);
        require(planMelisma(kana,4,notes).issue==MI::sequence);
        require(planEnglishMelisma(split({"AA","?"}),0,notes).rows.empty());
        auto invalid=split({"T","AY1","M"});
        invalid.spans[0].nucleus=0;
        require(planEnglishMelisma(invalid,0,notes).rows.empty());
        using K=PhoneAllocation::Kind;
        using PI=PhoneAllocation::Issue;
        auto time=planEnglishMelisma(split({"T","AY1","M"}),0,notes);
        for (unsigned hz:{44100u,48000u,96000u}) {
            const auto gate=hz/2;
            auto first=planEnglishPhoneFrames(hz,gate,time,0);
            auto middle=planEnglishPhoneFrames(hz,gate,time,1);
            auto last=planEnglishPhoneFrames(hz,gate,time,2);
            require(first.edges==std::vector<unsigned>({0,unsigned(std::round(.032*hz)),gate}));
            require(middle.edges==std::vector<unsigned>({0,gate}));
            require(last.edges==std::vector<unsigned>({0,unsigned(std::round(.451*hz)),gate}));
            auto crowded=planEnglishPhoneFrames(hz,hz/20,time,0);
            require(crowded.edges.at(1)==unsigned(std::round(.55*(hz/20))));
            const std::vector<unsigned> authored{0,hz/80,gate};
            require(planEnglishPhoneFrames(hz,gate,time,0,authored).edges==authored);
            require(planEnglishPhoneFrames(hz,gate,time,0,{0,0,gate}).issue==PI::timing);
        }
        require(planPhoneFrames(48000,3360,{{K::support},{K::vowel}}).edges.at(1)==960);
        require(planPhoneFrames(48000,14400,{{K::support},{K::vowel}}).edges.at(1)==7200);
        require(planPhoneFrames(48000,1200,{{K::closure},{K::nasal}}).edges.at(1)==480);
        require(planPhoneFrames(48000,1500,{{K::noisy},{K::stop},{K::consonant}}).edges==
                std::vector<unsigned>({0,690,1010,1500}));
        require(planPhoneFrames(48000,1,{{K::stop},{K::vowel}}).issue==PI::tooShort);
        require(planEnglishPhoneFrames(48000,1200,mapped,0).issue==PI::sequence);
        std::cout<<"PASS melisma ordered gates, five glides, single coda, stress and explicit IPA\n";
    }
    const auto word=split({"S","T","R","IY1","T","S","AY2","AH0","NG"});
    require(word.issue==I::ok && word.spans.size()==3);
    require(word.spans[0].begin==0 && word.spans[0].nucleus==3 && word.spans[0].end==5);
    require(word.spans[1].begin==5 && word.spans[1].nucleus==6 && word.spans[1].end==7);
    require(word.spans[2].begin==7 && word.spans[2].end==9);
    require(word.entry.syllables[0]==std::vector<std::string>({"S","T","R","IY","T"}));
    require(word.entry.syllables[1]==std::vector<std::string>({"S","AY"}));
    require(word.entry.syllables[2]==std::vector<std::string>({"AH","NG"}));
    require(word.entry.stress==std::vector<L>({L::primary,L::secondary,L::unstressed}));
    require(split({"IY"}).entry.stress[0]==L::unspecified);
    auto bad=split({"AA","N","IY","unknown"});
    require(bad.issue==I::unknown && bad.token==3 && bad.entry.syllables.empty() && bad.spans.empty());
    require(split({"TH1","IY"}).issue==I::stress && split({"AA3"}).issue==I::stress);
    require(split({"AA10"}).issue==I::stress && split({"HH","M"}).issue==I::noNucleus);
    require(split(std::vector<std::string>(64,"AO")).issue==I::ok);
    require(split(std::vector<std::string>(65,"AO")).issue==I::limit);
    std::vector<std::string> longUnit(33,"S");
    longUnit[0]="EH";
    require(split(longUnit).issue==I::ok);
    longUnit.push_back("S");
    require(split(longUnit).issue==I::limit);
    auto entry=word.entry;
    entry.stress.pop_back();
    require(resolveWordPronunciation({"test",{},"en-US"},entry.key,{entry}).issue==
            WordPronunciation::Issue::invalid);
    require(splitEnglishWord(entry.key,"es","test",{"AA"}).issue==I::language);
    std::cout<<"PASS words flat English, adjacent vowels, cluster, stress, coda and refusals\n";
}

static void words() {
    using I=WordPronunciation::Issue;
    using S=WordPronunciation::Source;
    LexiconKey requested{"local","2"};
    FormantLyric source{"display","mama","en"};
    std::vector<LexiconEntry> entries={
        {{"local","1","v"},"en","mama","arpabet",{{"M","AA"}}},
        {{"local","2","v"},"en","mama","arpabet",{{"M","AA"},{"M","AH"}}}};
    auto get=[&](){return resolveWordPronunciation(source,requested,entries);};
    auto result=get();
    require(result.issue==I::ok && result.source==S::reading && result.selected.version=="2");
    require(result.syllables.size()==2 && result.syllables[1].symbols[1]=="AH");
    using R=WordRevision::Issue;
    const SyllableEdit fix{1,"ipa",{"n","ɑ"}};
    auto revised=reviseWordPronunciation(get(),result,{fix});
    require(revised.issue==R::ok && !revised.manual[0] && revised.manual[1]);
    require(revised.effective[0].symbols==result.syllables[0].symbols &&
            revised.effective[1].symbols==fix.symbols && revised.effective[1].text==source.text &&
            revised.effective[1].pronunciation==source.pronunciation && result.syllables[1].symbols[0]=="M");
    auto duplicate=reviseWordPronunciation(get(),result,{fix,fix});
    require(duplicate.issue==R::duplicate && duplicate.effective.empty() && duplicate.manual.empty());
    require(reviseWordPronunciation(get(),result,{{2,"ipa",{"n"}}}).issue==R::range);
    require(reviseWordPronunciation(get(),result,{{1,"x",{"n"}}}).issue==R::alphabet);
    require(reviseWordPronunciation(get(),result,{{1,"ipa",{""}}}).issue==R::phones);
    require(reviseWordPronunciation(get(),result,{{1,"ipa",std::vector<std::string>(34,"n")}}).issue==R::limit);
    auto stale=[&](WordPronunciation prior) {
        auto rejected=reviseWordPronunciation(get(),prior,{fix});
        require(rejected.issue==R::stale && rejected.effective.empty());
    };
    auto prior=result;
    prior.selected.version="3"; stale(prior);
    prior=result;prior.selected.variant="b"; stale(prior);
    prior=result;prior.syllables[0].symbols[0]="N"; stale(prior);
    prior=result;prior.syllables[1].text="new"; stale(prior);
    prior=result;prior.syllables[0].language="es"; stale(prior);
    prior=result;prior.syllables[0].pronunciation.reset(); stale(prior);
    require(reviseWordPronunciation(get(),result,{}).effective[1].symbols[0]=="M");
    entries.push_back(entries.back());
    entries.back().key.variant="alt";
    require(get().issue==I::ambiguous);
    requested.variant="alt";
    require(get().selected.variant=="alt");
    entries.back().syllables[1].clear();
    require(get().issue==I::phones && get().syllables.empty());
    source.pronunciation.reset();
    require(get().issue==I::missing);
    source.text="mama";
    requested.variant="v";
    require(get().source==S::display);
    requested.version="9";
    require(get().issue==I::version);
    source.alphabet="ipa";source.symbols={"m","a"};
    require(get().source==S::manual && get().issue==I::ok && get().selected.id.empty());
    source.symbols.clear();
    require(get().issue==I::phones);
    source.alphabet="";source.pronunciation="";
    require(get().issue==I::invalid);
    std::cout<<"PASS words exact lookup, manual precedence, ambiguity, version and no partials\n";
}

static void polyphony() {
    {
        VocalEvent event{};
        for (const auto range:{0.f,2.f,12.f,24.f}) {
            const VocalWheel full{range,false},symmetric{range,true};
            for (unsigned value=0;value<16384;++value) {
                require(full.decode(event,31,0xef,value&127,value>>7));
                const int delta=int(value)-8192;
                require(event.channel==16 && event.offset==31 && event.action==VocalAction::bend);
                require(event.value==range*delta/(delta<0?8192.f:8191.f));
                require(symmetric.decode(event,0,0xe0,value&127,value>>7));
                require(event.value==range*delta/8192.f);
            }
        }
        const auto saved=event.value;
        require((!VocalWheel{25,true}.decode(event,0,0xe0,0,0)));
        require(!VocalWheel{}.decode(event,0,0x90,60,100) && event.value==saved);
        VocalKeyMap map;
        require(map.first(0)==VocalKeyMap::missing && !map.append(128,1) && !map.append(60,0));
        require(map.append(67,4) && map.append(65,2) && !map.append(67,1));
        require(map.first(65)==4 && map.first(67)==0 && map.first(65)==4 && map.rows()==6);
        require(!map.append(68,1019) && map.append(68,1018) && map.rows()==1024);
        require(!map.append(69,1) && map.first(128)==VocalKeyMap::missing);
        VocalKeyChoices choices;
        VocalKeyChoices::Selection selected;
        require(!choices.append(128,1) && !choices.append(67,0));
        require(choices.append(67,3) && choices.append(127,1) && choices.append(67,1020));
        require(!choices.append(0,1) && choices.first(selected,67)==0);
        const auto savedSelection=selected;
        require(choices.select(selected,4) && choices.first(selected,67)==4);
        require(!choices.select(selected,1) && !choices.select(selected,1024));
        require(choices.first(selected,67)==4 && choices.first(savedSelection,67)==0);
        require(choices.first(selected,127)==3 && choices.first(selected,128)==VocalKeyMap::missing);
        VocalMidiRun run;
        require(!run.arm(2,1,60,100,0,5,50));
        require(run.arm(2,3,60,100,1,5,50) && run.due==55);
        require(run.finishBlock(55) && run.due==0 && !run.finishBlock(1));
        require(run.advance(4,125) && run.due==125 && run.program==1);
        auto restore=run;
        require(run.cancel(4)==5 && !run.pending());
        require(restore.advance(5,0) && !restore.pending());
    }
    std::vector<unsigned char> bytes(8192,0);
    for (unsigned i=1;i<bytes.size();i+=2) bytes[i]=4;
    auto sample=VocalSample{bytes.data(),4096}.sustain(300,3900,100);
    for (unsigned hz:{44100,48000,96000}) {
        auto playerStorage=std::make_unique<VocalPolyphony>();
        auto& player=*playerStorage;
        require(player.reset(hz));
        VocalEvent a{0,1,VocalAction::on,60,1,sample,0,31};
        auto checkHeld=[&](auto& engine,auto render) {
            auto attack=a;
            attack.value=.45f;
            attack.join=true;
            require(!engine.retriggerHeld(attack) && engine.dispatch(a));
            ++attack.noteId;
            require(!engine.retriggerHeld(attack));
            --attack.noteId;
            require(engine.retriggerHeld(attack));
            auto curve=VocalLevelCurve::prepare(hz,{{0,.7},{2048,.25}});
            VocalAttackControls controls{curve.get(),91,{hz,0,hz/10,.5},87,false};
            auto reference=engine;
            auto bad=controls;
            bad.accentElapsed=hz/10;
            attack.value=.16f;
            require(!engine.retriggerExpressive(attack,bad));
            bad=controls;
            bad.levelElapsed=2048;
            require(!engine.retriggerExpressive(attack,bad));
            std::array<float,512> pcm{},expected{};
            require(render(engine,pcm) && render(reference,expected) && pcm==expected);
            attack.stress={LexicalStress::primary,0,4800};
            require(engine.retriggerExpressive(attack,controls));
            require(reference.retriggerHeld(attack));
            require(reference.setNoteLevelCurve(1,60,31,*curve,91));
            require(reference.setNoteAccent(1,60,31,controls.accent,87));
            require(render(engine,pcm) && render(reference,expected) && pcm==expected);
            require(engine.dispatch({0,1,VocalAction::pedal,0,1}));
            auto off=a;
            off.value=0;
            off.sample={};
            require(engine.dispatch(off) && !engine.retriggerHeld(attack));
            require(engine.dispatch({0,1,VocalAction::pedal,0,0}) && !engine.retriggerHeld(attack));
            require(engine.reset(hz));
        };
        {
            VocalPlayer mono;
            require(mono.reset(hz));
            checkHeld(mono,[](auto& e,auto& out){return e.process(out.data(),512,nullptr,0);});
            checkHeld(player,[](auto& e,auto& out){return e.render(out.data(),512);});
            require(player.reset(hz));
        }
        {
            auto marked=a;
            marked.stress={LexicalStress::primary,0,12000};
            require(!player.articulateStressed(marked) && player.dispatch(marked));
            std::vector<float> block(hz/4);
            const auto cut=hz/6+1;
            require(player.render(block.data(),cut));
            auto wrong=marked;
            wrong.stress.kind=LexicalStress::secondary;
            require(!player.articulateStressed(wrong));
            wrong=marked;
            ++wrong.noteId;
            require(!player.articulateStressed(wrong));
            require(player.articulateStressed(marked));
            require(player.render(block.data()+cut,unsigned(block.size())-cut));
            for (unsigned i=cut+hz/50;i<block.size();++i)
                require(std::abs(block[i]-marked.stress.gain(double(i)*48000/hz)/32)<1.e-6);
            require(!player.articulateStressed(marked));
            require(player.reset(hz) && player.dispatch(marked));
            const VocalAccent envelope{hz,0,hz/3,.8};
            const auto elapsed=hz/50;
            require(!player.setNoteAccent(1,60,32,envelope,elapsed));
            require(!player.setNoteAccent(1,60,31,envelope,envelope.end));
            require(player.setNoteAccent(1,60,31,envelope,elapsed,true));
            require(!player.setNoteAccent(1,60,31,envelope,elapsed));
            require(player.dispatch({0,1,VocalAction::gestureDepth,0,.5f}));
            require(player.render(block.data(),cut));
            require(!player.articulateStressed(marked));
            require(player.articulateLayered(marked,true));
            require(player.render(block.data()+cut,unsigned(block.size())-cut));
            for (unsigned i=hz/50;i<block.size();++i) {
                if (i>=cut && i<cut+hz/50) continue;
                const auto gain=1.+.5*(envelope.gain(i+elapsed)-1.);
                require(std::abs(block[i]-gain*marked.stress.gain(double(i)*48000/hz)/32)<1.e-6);
            }
            require(player.reset(hz));
        }
        auto b=a;
        b.noteId=32;
        auto c=a;
        c.channel=2;
        c.key=63;
        {
            auto curve=VocalLevelCurve::prepare(hz,{{0,1},{1024,.5},{2048,0}});
            require(curve && !VocalLevelCurve::prepare(hz,{{1,1},{32,0}}));
            require(!VocalLevelCurve::prepare(hz,{{0,1},{32,.5},{32,.2}}));
            require(!VocalLevelCurve::prepare(hz,{{0,1},{32,-.1}}));
            require(player.dispatch(a) && player.dispatch(b) && player.dispatch(c));
            require(!player.setNoteLevelCurve(1,60,99,*curve));
            require(!player.setNoteLevelCurve(1,60,31,*curve,2048));
            require(player.setNoteLevelCurve(1,60,31,*curve,512));
            require(!player.setNoteLevelCurve(1,60,31,*curve));
            std::vector<float> mix(3000);
            require(player.render(mix.data(),unsigned(mix.size())));
            for (unsigned i=500;i<mix.size();++i)
                require(std::abs(mix[i]-(2.+std::max(0.,.75-double(i)/2048))/32)<1.e-6);
            require(player.dispatch(a) && player.render(mix.data(),unsigned(mix.size())));
            require(std::abs(mix.back()-3.f/32)<1.e-6f);
            require(player.reset(hz));
        }
        require(player.dispatch(a) && player.dispatch(b) && player.dispatch(c));
        std::vector<float> pcm(2048);
        const auto read=[&](float expected) {
            require(player.render(pcm.data(),unsigned(pcm.size())));
            require(std::abs(pcm.back()-expected)<1.e-6f);
        };
        read(3.f/32);
        require(player.closeVowel(1,60,31) && !player.closeVowel(1,60,31));
        read(2.f/32);
        require(player.articulate(a));
        read(3.f/32);
        require(player.dispatch({0,1,VocalAction::pedal,0,1}));
        require(player.dispatch({0,1,VocalAction::off,60,0,{},0,32}));
        read(3.f/32);
        require(player.dispatch({0,1,VocalAction::pedal,0,0}));
        read(2.f/32);
        require(player.dispatch({0,1,VocalAction::release}));
        read(1.f/32);
        require(player.dispatch({0,2,VocalAction::stop}));
        read(0);
        require(player.reset(hz));
        for (int key=50;key<66;++key) {
            a.key=key;
            require(player.dispatch(a));
        }
        read(.5f);
        a.key=66;
        require(!player.dispatch(a));
        read(.5f);
        {
            auto liveStorage=std::make_unique<VocalPolyphony>(player);
            auto& live=*liveStorage;
            VocalPolyphony::Displaced previous;
            auto extra=c;
            extra.key=68;
            extra.noteId=47;
            require(live.dispatch({0,1,VocalAction::pedal,0,1}));
            require(live.dispatch({0,2,VocalAction::expression,0,.5f}));
            require(live.render(pcm.data(),512));
            auto invalid=extra;
            invalid.offset=1;
            require(!live.previewReplacement(invalid,previous) && !previous.channel);
            require(!live.dispatchReplacingFirst(invalid,previous) && !previous.channel);
            require(live.previewReplacement(extra,previous));
            require(previous.channel==1 && previous.key==50 && previous.noteId==31);
            require(live.dispatchReplacingFirst(extra,previous));
            require(previous.channel==1 && previous.key==50 && previous.noteId==31);
            require(live.previewReplacement(extra,previous) && !previous.channel);
            require(!live.closeVowel(1,50,31));
            require(live.dispatch({0,1,VocalAction::off,50,0,{},0,31}));
            auto checkpointStorage=std::make_unique<VocalPolyphony>(live);
            auto& checkpoint=*checkpointStorage;
            require(live.render(pcm.data(),1024));
            require(std::abs(pcm.front()-.5f)<1.e-6f);
            require(std::abs(pcm[1023]-15.5f/32)<1.e-6f);
            for (unsigned i=0;i<1024;++i) {
                float x=0;
                require(checkpoint.render(&x,1) && x==pcm[i]);
            }
            require(live.dispatchReplacingFirst(extra,previous) && !previous.channel);
            extra.key=69;
            require(live.dispatchReplacingFirst(extra,previous));
            require(previous.channel==2 && previous.key==68 && previous.noteId==47);
            require(live.dispatch({0,2,VocalAction::off,69,0,{},0,47}));
            require(live.render(pcm.data(),1024) && std::abs(pcm[1023]-15.f/32)<1.e-6f);
            require(live.dispatchReplacingFirst(extra,previous) && !previous.channel);
            require(live.reset(hz) && live.render(pcm.data(),1) && pcm[0]==0);
            std::cout<<"PASS replacement "<<hz<<" ownership, expression, pedal and checkpoint\n";
        }
        require(player.dispatch({0,1,VocalAction::off,51,0,{},0,31}));
        require(player.dispatch(a));
        read(.5f);
        require(player.reset(hz));
        read(0);
        std::cout<<"PASS polyphony "<<hz<<" tagged unison, pedal, release, isolation, 16 voices and reset\n";
    }
}

static void breathGates() {
    using Status=BreathGate::Status;
    for (unsigned hz:{44100,48000,96000}) {
        const auto ramp=(3*hz+500)/1000;
        const auto plan=planBreathGate(hz,-100,2*hz,hz-100);
        require(plan.status==Status::ok && plan.required48==48000 &&
                plan.end==hz-100 && plan.fade==plan.end-ramp);
        require(planBreathGate(hz,0,hz,2*hz).end==hz);
        require(planBreathGate(hz,0,hz,ramp).status==Status::tooShort);
        require(planBreathGate(hz,0,hz,ramp+1).status==Status::ok);
        require(planBreathGate(hz,0,hz,-1).status==Status::tooShort);
        require(planBreathGate(hz,INT64_MIN,INT64_MAX).status==Status::limit);
        require(planBreathGate(hz,INT64_MIN,INT64_MAX,INT64_MIN+hz).required48==48000);
        std::cout<<"PASS breath gate "<<hz<<" Hz cap, negative pickup and bounds"<<std::endl;
    }
    require(planBreathGate(0,0,10).status==Status::invalid);
    require(planBreathGate(48000,12,11).status==Status::invalid);
}

static void internalPhones(const FormantInstrument& engine,unsigned hz) {
    const unsigned char raw[]={0,128,1,0,255,127,17,241};
    require(VocalSample::packet48(raw,sizeof raw,44100).empty());
    require(VocalSample::packet48(raw,3,16000).empty());
    for (unsigned rate:{16000u,24000u,48000u}) {
        const auto packet=VocalSample::packet48(raw,sizeof raw,rate);
        const auto sample=VocalSample::prepare(packet.data(),packet.size(),60,false);
        const unsigned factor=48000/rate;
        require(sample.pcm && sample.frames==4*factor && !sample.origin);
        for (unsigned i=0;i<4;++i)
            require(!std::memcmp(sample.pcm+2*i*factor,raw+2*i,2));
        const auto single=VocalSample::packet48(raw,2,rate);
        for (unsigned i=0;i<factor;++i) require(!std::memcmp(single.data()+24+2*i,raw,2));
    }
    VocalNoteEnvelope env;
    require(!env.start(1,100) && env.reset(hz) && env.start(.5,200));
    require(env.next()==.5*(110./hz));
    for (unsigned i=1;i<hz/10;++i) env.next();
    require(std::abs(env.next()-.525)<1e-9);
    require(env.setDuration(100,true) && env.next()==.5);
    require(env.start(1,100,true) && !env.start(2,100));
    const auto ramp=unsigned(std::lround(.005*hz));
    require(std::abs(env.next()-(.5+.5/ramp))<1e-10);
    for (unsigned i=1;i<ramp;++i) env.next();
    require(env.next()==1);
    const unsigned shortTail=unsigned(std::lround(hz/36.));
    require(env.release(true)==shortTail && env.next()<1);
    require(env.release(false)==shortTail-1 && !env.setDuration(200));
    require(env.start(.8,0,true) && env.next()>.99);
    for (unsigned i=1;i<hz/2;++i) env.next();
    auto unvoiced=env;
    require(unvoiced.release(false)==shortTail);
    const unsigned longTail=unsigned(std::lround(.044*hz));
    require(env.release(true)==longTail);
    for (unsigned i=1;i<longTail;++i) require(env.next()>0);
    require(env.next()==0 && !env.active() && env.next()==0);
    require(env.start(1,300));
    for (unsigned i=0;i<hz*3/10;++i) env.next();
    require(env.release(true)==unsigned(std::lround(.036*hz)));
    using K=VocalPhoneTiming::Kind;
    VocalPhoneTiming timing;
    require(timing.mora(hz,300,K::fricative,true) && timing.segment(0).ms==65);
    require(timing.mora(hz,12,K::consonant,true) && timing.count()==2 && timing.segment(1).ms==9);
    require(timing.mora(hz,0,K::vowel,false) && timing.segment(0).ms==195);
    require(timing.mora(hz,200,K::sonorant,true) && timing.count()==3);
    require(timing.segment(0).ms==42 && timing.segment(1).ms==32 && timing.segment(2).ms==126);
    require(timing.spliceFrames()==hz*5/1000 && !timing.followTempo(90,-1));
    auto nasal=FormantSyllable::prepareNasal(engine,60,"m");
    auto glide=FormantSyllable::prepareVoiced(engine,60,"j",42);
    VocalEvent rows[3]{};
    require(engine.midi(rows[2],0,0x90,60,96,"a")==FormantInstrument::Result::ok);
    rows[0]=rows[1]=rows[2];
    rows[0].sample=nasal->sample();
    rows[1].sample=glide->sample();
    auto render=[&](unsigned block) {
        auto clock=timing;
        VocalPlayer player;
        require(player.reset(hz) && player.dispatch(rows[0]));
        std::vector<float> audio(hz/8);
        unsigned changes=0;
        for (unsigned at=0;at<audio.size();at+=block) {
            const auto end=std::min(unsigned(audio.size()),at+block);
            for (unsigned i=at;i<end;++i) {
                if (i==hz/100) {
                    require(clock.followTempo(95,.5));
                    require(clock.segment(0).ms==26 && clock.segment(1).ms==16 && clock.segment(2).ms==63);
                }
                const bool changed=clock.advance();
                if (changed) {
                    const auto k=clock.stage();
                    const auto expected=(26*hz+999)/1000-1+(k==2?(16*hz+999)/1000:0);
                    require(i==expected && k==++changes);
                    require(!player.splicePhone(rows[k],0));
                    require(player.splicePhone(rows[k],clock.spliceFrames()));
                    require(!player.referencesPacket(rows[k-1].sample.pcm));
                    double pitch=0; uint32_t left=0;
                    require(player.pitch(1,pitch,left) && pitch==60);
                }
                require(player.process(&audio[i],1,nullptr,0));
                if (changed) require(audio[i]==audio[i-1]);
            }
        }
        require(changes==2 && clock.spliceFrames()==6*hz/1000);
        auto next=rows[2];
        require(engine.midi(next,0,0x90,64,100,"i")==FormantInstrument::Result::ok);
        require(!player.splicePhone(next,clock.spliceFrames()));
        require(player.splicePhone(next,clock.spliceFrames(),true));
        float head=0;
        require(player.process(&head,1,nullptr,0) && head==audio.back());
        // Release after one sample. The six-ms correction must outlive
        // the three-ms voice release, even when no other lane is active.
        next.sample.loopStart=next.sample.loopEnd=next.sample.blend=0;
        next.value=.00001f;
        require(player.splicePhone(next,clock.spliceFrames(),true));
        require(player.process(&head,1,nullptr,0));
        require(player.dispatch({0,1,VocalAction::release}));
        std::vector<float> tail(clock.spliceFrames()+1);
        require(player.process(tail.data(),unsigned(tail.size()),nullptr,0));
        require(std::abs(head)>.0001f && std::abs(tail[tail.size()/2])>.4f*std::abs(head));
        require(tail.back()==0);
        clock.stop();
        require(!clock.advance() && !clock.count() && !clock.followTempo(100,1));
        return audio;
    };
    const auto pcm=render(113);
    require(pcm==render(257) && std::any_of(pcm.begin(),pcm.end(),[](float x){ return x>.01f; }));
    std::cout<<"PASS internal phones "<<hz<<" m j a, retime, splice and next key\n";
}

static void streamingAir() {
    for (unsigned hz:{44100,48000,96000}) {
        VocalBreath air;
        require(!air.start(.8,true,100,1) && air.reset(hz));
        require(!air.start(NAN,false,100,1) && !air.active());
        const unsigned n=hz/4;
        const auto key=UINT64_C(0x12345678abcd1234);
        require(air.start(.8,true,n,key));
        auto out=air,quiet=air,clocked=air;
        require(out.start(.8,false,n,key) && quiet.start(.4,true,n,key));
        double energy=0,delta=0;
        for (unsigned i=0;i<n;++i) {
            const auto x=air.sample(),y=out.sample();
            require(std::isfinite(x) && std::abs(x)<1 && std::isfinite(y) && std::abs(y)<1);
            require(x==clocked.sampleAt(double(i)/(n-1)) && quiet.sample()==x*.5f);
            if (!i || i==n-1) require(x==0 && y==0);
            energy+=x*x;
            delta+=(x-y)*(x-y);
            if (i==n/3) {
                auto snapshot=air,continuous=air;
                require(!snapshot.start(.8,true,n,key,n));
                for (unsigned j=0;j<512;++j) require(snapshot.sample()==continuous.sample());
            }
        }
        require(!air.active() && !clocked.active() && air.sample()==0 && energy>0 && delta>0);
        require(air.start(.8,true,n,key,n/2) && air.sample()==0);
        auto saved=air;
        for (unsigned i=0;i<n;++i) {
            const auto t=.5+.5*i/n;
            require(saved.sampleAt(t)==air.sampleAt(t));
        }
        require(air.active() && air.sampleAt(1)==0 && !air.active());
        require(saved.start(0,false,n,key) && !saved.active() && saved.sample()==0);
        std::cout<<"PASS streaming breath "<<hz<<" inhale RMS "<<std::sqrt(energy/n)<<"\n";
    }
}

int main() {
    streamingAir();
    breathGates();
    polyphony();
    literalKana();
    alignedWords();
    romanChecks();
    connectedChecks();
    assignmentChecks();
    lyricPhraseChecks();
    unsplitWords();
    words();
    groups();
    japaneseCV();
    glides();
    revisionFade();
    heldTiming();
    std::cout<<"Player bytes "<<sizeof(VocalPlayer)<<"\n";
    // Keep fixture stacks independent on hosts with a 1 MiB main stack.
    releaseRegionChecks();
    vowelOnlyEntryChecks();
    measuredBankChecks();
    bankImportChecks();
    directExpressionChecks();
    directPartChecks();
    defaultKeyboardChecks();
    partKeyboardChecks();
    sibilantPartChecks();
    livePartChecks();
    selectedBankChecks();
    mixedMidiChecks();
    liveResonanceChecks();
    mixedBankChecks();
    vocalLineChecks();
    recordedArticulation();
    recordedVowel();
    FormantBank base{"singer-a","1","vowels","1",
        {{"a",{770,1230,2650}},{"i",{300,2250,3050}},{"u",{330,860,2300}},
         {"e",{490,1960,2800}},{"o",{500,940,2490}}}};
    auto other=base;
    other.singer="singer-b";
    other.scale=1.12;
    auto a=FormantInstrument::prepare(base);
    auto b=FormantInstrument::prepare(other);
    auto upper=prepareLyric(*a,{"display","\xe3\x81\x95","ja"},1,69,100,960,17);
    auto lower=prepareLyric(*b,{"i",{},"ja","ipa",{"i"}},2,57,90,0,0);
    require(upper.issue==LyricIssue::none && upper.onset=="s" && upper.nucleus=="a");
    require(lower.issue==LyricIssue::none && lower.nucleus=="i");
    auto bad=prepareLyric(*a,{"?",{},"ja","ipa",{"?"}},1,69,100,0,0);
    require(bad.issue==LyricIssue::unsupportedNucleus && !bad.on.sample.pcm);
    for (unsigned rate:{44100,48000,96000}) {
        internalPhones(*a,rate);
        phaseJoin(rate);
        using Kind=PitchGesture::Kind;
        VocalPitchCurve pitch;
        require(preparePitchGestures(pitch,rate,0,rate,{{Kind::scoop,0,rate/4},
            {Kind::vibrato,rate/4,rate/2},{Kind::fall,rate/2,rate}})==GestureIssue::ok);
        require(pitch.points.front().cents==-70 && pitch.points.back().frame==rate);
        const auto count=pitch.points.size();
        require(preparePitchGestures(pitch,rate,0,rate,{{Kind::fall,0,rate},
            {Kind::fall,0,rate}})==GestureIssue::overlap);
        require(preparePitchGestures(pitch,rate,0,rate,{{Kind::vibrato,0,rate/20}})==GestureIssue::tooShort);
        require(preparePitchGestures(pitch,rate,0,rate*10,{{Kind::fall,0,rate*10}})==GestureIssue::limit);
        require(pitch.points.size()==count);
        // Each lane has a different phase on the worker's sampling grid.
        VocalPitchCurve layered,isolated[3];
        std::vector<PitchGesture> spans={{Kind::vibrato,0,rate},
            {Kind::scoop,rate/3,rate*2/3},{Kind::fall,rate/3+7,rate*2/3+13}};
        require(preparePitchGestures(layered,rate,0,rate,spans)==GestureIssue::ok);
        for (unsigned i=0;i<3;++i)
            require(preparePitchGestures(isolated[i],rate,0,rate,{spans[i]})==GestureIssue::ok);
        unsigned pos[4]{};
        for (unsigned frame=0;frame<rate;++frame) {
            auto read=[&](const VocalPitchCurve& c,unsigned& k) {
                if (k+1<c.points.size() && c.points[k+1].frame<=frame) ++k;
                return c.semitones(frame,k);
            };
            double sum=0;
            for (unsigned i=0;i<3;++i) sum+=read(isolated[i],pos[i]);
            require(std::abs(sum-read(layered,pos[3]))<1e-10);
        }
        {
            // A consonant can occupy the beginning or end of the gate.
            // Rebased curves must yield the full gate's pitch at every sample.
            for (bool linear:{false,true}) {
                const auto end=rate*3/4,start=rate/7;
                VocalPitchCurve authored{{{rate/10,-70},{rate/4,80},{rate/2,-30},{rate,50}},
                                          rate,0,rate,linear};
                VocalPitchCurve cut;
                require(slicePitchCurve(cut,authored,start,end)==GestureIssue::ok);
                require(cut.begin==0 && cut.end==end-start && cut.linear==linear);
                unsigned i=0,j=0;
                for (unsigned f=start;f<end;++f) {
                    if (i+1<authored.points.size() && authored.points[i+1].frame<=f) ++i;
                    if (j+1<cut.points.size() && cut.points[j+1].frame<=f-start) ++j;
                    require(std::abs(authored.semitones(f,i)-cut.semitones(f-start,j))<1.e-10);
                }
                require(slicePitchCurve(cut,authored,0,rate/20)==GestureIssue::ok);
                require(cut.points.front().cents==-70);
                require(slicePitchCurve(cut,authored,end,start)==GestureIssue::timing);
                authored.points.back().cents=2401;
                require(slicePitchCurve(cut,authored,start,end)==GestureIssue::intensity);
                require(cut.points.front().cents==-70 && cut.end==rate/20);
            }
            VocalPitchCurve longer,joined;
            require(preparePitchGestures(longer,rate,0,rate*2,
                {{Kind::vibrato,0,rate*2},{Kind::fall,0,rate*2}})==GestureIssue::ok);
            const auto cut=rate*2/3-17,finish=cut+(rate*5+500)/1000;
            require(joinPitchGestures(joined,layered,longer,cut)==GestureIssue::ok);
            unsigned old=0,fresh=0,combined=0;
            for (unsigned f=0;f<longer.end;++f) {
                auto sample=[&](const VocalPitchCurve& curve,unsigned& i) {
                    if (i+1<curve.points.size() && curve.points[i+1].frame<=f) ++i;
                    return curve.semitones(f,i);
                };
                const auto x=sample(joined,combined),y=sample(layered,old),z=sample(longer,fresh);
                require(std::isfinite(x));
                if (f<=cut) require(std::abs(x-y)<1e-10);
                if (f>=finish) require(std::abs(x-z)<1e-10);
            }
            const auto count=joined.points.size();
            require(joinPitchGestures(joined,longer,layered,rate-1)==GestureIssue::tooShort);
            require(joined.points.size()==count && joined.end==longer.end);
            require(joinPitchGestures(joined,layered,longer,rate-1)==GestureIssue::ok);
            longer.points[1].frame=0;
            require(joinPitchGestures(joined,layered,longer,cut)==GestureIssue::timing);
        }
        auto before=layered.points.size();
        spans.push_back({Kind::vibrato,rate/2,rate});
        require(preparePitchGestures(layered,rate,0,rate,spans)==GestureIssue::overlap);
        require(layered.points.size()==before);
        VocalPlayer player;
        require(player.reset(rate));
        const unsigned beat=rate/20;
        uint64_t attack=0;
        require(player.planAttack(attack,upper.on,upper.vowelFrame,beat));
        require(attack==beat-rate/50);
        auto render=[&](unsigned width,bool harmony) {
            require(player.reset(rate));
            std::vector<float> output(rate/4);
            auto first=upper.on,second=lower.on;
            first.offset=unsigned(attack);
            first.curve=&pitch;
            second.offset=beat;
            const VocalEvent score[]={first,second,{beat+rate/20,1,VocalAction::bend,0,1},
                {beat+rate/10,1,VocalAction::off,69},{beat+rate/10,2,VocalAction::off,57}};
            for (unsigned start=0;start<output.size();start+=width) {
                const unsigned n=std::min(width,unsigned(output.size())-start);
                VocalEvent local[5]{};
                unsigned used=0;
                for (auto event:score) {
                    if (!harmony && event.channel==2) continue;
                    if (event.offset<start || event.offset>=start+n) continue;
                    event.offset-=start;
                    local[used++]=event;
                }
                require(player.process(output.data()+start,n,local,used));
            }
            return output;
        };
        const auto full=render(257,true),solo=render(113,false);
        require(full==render(1,true) && full!=solo);
        require(std::equal(full.begin(),full.begin()+beat,solo.begin()));
        require(std::all_of(full.begin(),full.begin()+attack,[](float x){return x==0;}));
        require(std::any_of(full.begin()+attack,full.begin()+beat,[](float x){return x!=0;}));
        require(std::all_of(full.begin()+rate/5,full.end(),[](float x){return x==0;}));
        std::cout<<"PASS "<<rate<<" Hz, attack "<<attack<<", vowel "<<beat
                 <<", two voices, exact 1/257-frame playback\n";
    }
}
