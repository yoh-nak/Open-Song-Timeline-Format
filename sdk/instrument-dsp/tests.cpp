#include "shared_setup.hpp"
#include <iostream>
#include <vector>
#include <limits>
#include <iterator>
#include <algorithm>
#define CHECK(expr) do { if (!(expr)) { std::cerr << #expr << " failed at " << __LINE__ << '\n'; return 1; } } while (false)

double amplitude(const std::vector<float>& x, int rate, int hz, int start) {
    double a = 0, b = 0;
    for (int i = 0; i < rate/10; ++i) {
        const double phase = 6.283185307179586 * i * hz / rate;
        a += x[start+i] * std::sin(phase);
        b += x[start+i] * std::cos(phase);
    }
    return std::hypot(a,b) * 20 / rate;
}

int sharedTests(int rate) {
    using S = instrument::SharedKeys;
    using A = S::Action;
    using R = S::Result;
    const std::size_t routes[] = {0,0,1,0};
    const S::Event score[] = {
        {512,0,A::pedalUp}, {127,0,A::off,7}, {0,1,A::on,7,60},
        {0,0,A::on,7,60}, {0,2,A::on,7,36}, {64,0,A::pedalDown},
        {127,2,A::off,7}, {1300,1,A::off,7}
    };
    std::vector<float> reference(2048);
    for (std::size_t width : {64,127,512}) {
        S rack;
        CHECK(rack.prepare(rate,routes,width == 64 ? 3 : 4));
        CHECK(rack.setAdsr(0,{0,0,1,0}) && rack.setAdsr(1,{0,0,1,0}));
        CHECK(rack.setFilter(1,{instrument::FilterMode::lowPass,300}));
        instrument::Keys single, bass;
        CHECK(single.prepare(rate) && single.setAdsr({0,0,1,0}));
        single.reset();
        CHECK(single.noteOn(0,60,1,1));
        CHECK(bass.prepare(rate) && bass.setAdsr({0,0,1,0}) &&
              bass.setFilter({instrument::FilterMode::lowPass,300}) && bass.noteOn(0,36,1,1));
        std::vector<float> one(2048), low(2048);
        CHECK(single.render(one.data(),2048));
        CHECK(bass.render(low.data(),127) && bass.noteOff(0) && bass.render(low.data()+127,1921));
        S::Block out;
        for (std::size_t pos=0; pos<2048; pos+=width) {
            const auto n = std::min(width,2048-pos);
            S::Event local[8];
            std::size_t count = 0;
            for (auto e : score) {
                if (e.frame < pos || e.frame >= pos+n) continue;
                e.frame -= pos;
                local[count++] = e;
            }
            CHECK(rack.render(out,n,local,count) == R::ok);
            for (std::size_t i=0; i<n; ++i) {
                const auto t = pos+i;
                CHECK(out.part[0][i] == one[t]*(t<512 ? 2 : t<1300 ? 1 : 0));
                CHECK(out.part[1][i] == low[t]);
                CHECK(out.mix[i] == out.part[0][i]+out.part[1][i]);
                if (width == 64) reference[t] = out.mix[i];
                else CHECK(reference[t] == out.mix[i]);
            }
        }
    }
    S rack;
    S::Block out;
    CHECK(rack.prepare(rate,routes,3));
    const S::Event first{0,1,A::on,0,60};
    CHECK(rack.render(out,64,&first,1) == R::ok);
    auto control = rack;
    const auto before = out;
    const std::size_t bad[] = {2};
    CHECK(!rack.prepare(rate,bad,1));
    S::Event excess[16];
    for (std::uint16_t i=0; i<16; ++i) excess[i] = {i,0,A::on,i,60};
    CHECK(rack.render(out,64,excess,16) == R::noteRejected);
    CHECK(rack.render(out,64,excess,65) == R::invalidBlock);
    const S::Event invalid[] = {{64,0,A::off},{0,3,A::off}};
    for (auto& e : invalid) CHECK(rack.render(out,64,&e,1) == R::invalidEvent);
    CHECK(out.mix == before.mix && out.part == before.part);
    S::Block expected;
    CHECK(control.render(expected,64) == R::ok && rack.render(out,64) == R::ok);
    CHECK(out.part == expected.part && out.mix == expected.mix);
    rack.reset();
    CHECK(rack.setAdsr(0,{0,0,1,0}));
    // Track 0 pedal precedes track 1 release even when submitted last.
    const S::Event tie[] = {{0,1,A::on,1,60},{0,1,A::off,1},{0,0,A::pedalDown}};
    CHECK(rack.render(out,64,tie,3) == R::ok && out.mix[1] != 0);
    return 0;
}

int setupTests(int rate) {
    using S = instrument::SharedKeys;
    using Setup = instrument::SharedSetup;
    using Status = Setup::Status;
    using Mode = instrument::FilterMode;
    S rack, restored;
    std::string text = "keep";
    CHECK(Setup::encode(rack,text) == Status::unprepared && text == "keep");
    const std::size_t routes[] = {1,0,1};
    CHECK(rack.prepare(rate,routes,3));
    CHECK(rack.setAdsr(1,{.25,123.45678901234567,.3333333333333333,0}));
    CHECK(rack.setFilter(0,{Mode::highPass,400,.7}));
    CHECK(rack.setFilter(1,{Mode::bandPass,1000,1.3}));
    CHECK(Setup::encode(rack,text) == Status::ok);
    const S::Event notes[] = {{0,0,S::Action::on,1,60},{12,1,S::Action::on,1,55},
                              {15,2,S::Action::on,1,69},{18,0,S::Action::pedalDown}};
    S::Block a,b;
    CHECK(rack.render(a,512,notes,4) == S::Result::ok);
    std::string live;
    CHECK(Setup::encode(rack,live) == Status::ok && live == text);
    restored = rack;
    CHECK(Setup::restore(restored,rate,live) == Status::ok);
    CHECK(restored.render(b,512,notes,4) == S::Result::ok && a.part == b.part && a.mix == b.mix);
    CHECK(Setup::encode(restored,live) == Status::ok && live == text);
    CHECK(Setup::restore(rack,rate,"SharedKeys 5") == Status::unsupportedVersion);
    CHECK(Setup::restore(rack,rate,std::string(2049,' ')) == Status::tooLarge);
    CHECK(Setup::restore(rack,0,text) == Status::invalidRate);
    CHECK(Setup::restore(rack,rate,"SharedKeys 1 routes 17") == Status::invalidRoute);
    CHECK(Setup::restore(rack,rate,"SharedKeys 1 routes 1 2") == Status::invalidRoute);
    CHECK(Setup::restore(rack,rate,text+" extra") == Status::malformed);
    CHECK(Setup::restore(rack,rate,text.substr(0,text.find("bandPass"))) == Status::invalidFilter);
    CHECK(Setup::restore(rack,rate,"SharedKeys 1 routes 1 0 part adsr 1 2 nan 4 bypass part default bypass")
          == Status::invalidEnvelope);
    CHECK(Setup::restore(rack,32000,"SharedKeys 1 routes 1 0 part default bypass part default lowPass 15000 1")
          == Status::invalidFilter);
    CHECK(rack.render(a,512) == S::Result::ok && restored.render(b,512) == S::Result::ok);
    CHECK(a.part == b.part && a.mix == b.mix);
    const auto basic = "SharedKeys 1\r\nroutes 1 0\r\npart default bypass\r\npart default bypass\r\n";
    CHECK(Setup::restore(rack,rate,basic) == Status::ok);
    CHECK(rack.render(a,512) == S::Result::ok && a.part == S::Block{}.part);
    CHECK(Setup::encode(rack,live) == Status::ok);
    CHECK(live == "SharedKeys 1\nroutes 1 0\npart default bypass\npart default bypass\n");
    return 0;
}

int bankTests(int rate) {
    using S = instrument::SharedKeys;
    using E = S::Event;
    using R = S::Result;
    using Bank = instrument::PresetBank;
    using B = Bank::Status;
    using Mode = instrument::FilterMode;
    using Setup = instrument::SharedSetup;
    Bank bank;
    const instrument::Preset shortTone{instrument::Adsr{0,0,.25,5},{Mode::lowPass,750,.9}};
    CHECK(bank.store({0,7},{}) == B::ok);
    CHECK(bank.store({1,7},shortTone) == B::ok);
    CHECK(bank.store({1,7},{instrument::Adsr{-1,0,0,0},{}}) == B::invalidPreset);
    CHECK(bank.store({1,7},{{},{Mode::lowPass,0,1}}) == B::invalidPreset);
    CHECK(bank.store({-1,7},{}) == B::invalidAddress && bank.store({0,128},{}) == B::invalidAddress);
    CHECK(bank.store({16383,127},{{},{Mode::highPass,20000,.7}}) == B::ok);
    CHECK(bank.find({1,7})->envelope->sustain == .25 && !bank.find({0,7})->envelope);
    CHECK(!bank.find({0,8}));
    for (int i=3; i<128; ++i) CHECK(bank.store({2,i},{}) == B::ok);
    CHECK(bank.store({3,0},{}) == B::full && bank.store({2,127},shortTone) == B::ok);

    const std::size_t routing[] = {0,0,1};
    S live, manual;
    CHECK(live.prepare(rate,routing,3));
    manual = live;
    const E score[] = {{0,2,S::Action::on,0,36},{73,1,S::Action::on,0,64},
                       E::select(73,0,{1,7}),{73,0,S::Action::on,0,72}};
    S::Block a,b;
    CHECK(live.renderWithBank(a,512,bank,score,4) == R::ok);
    CHECK(manual.render(b,73,score,1) == R::ok);
    CHECK(std::equal(b.mix.begin(),b.mix.begin()+73,a.mix.begin()));
    CHECK(manual.setAdsr(0,*shortTone.envelope) && manual.setFilter(0,shortTone.filter));
    E start[] = {score[1],score[3]};
    start[0].frame = start[1].frame = 0;
    CHECK(manual.render(b,439,start,2) == R::ok);
    for (int p=0; p<2; ++p)
        CHECK(std::equal(b.part[p].begin(),b.part[p].begin()+439,a.part[p].begin()+73));
    std::string saved, reference;
    CHECK(Setup::encode(live,saved) == Setup::Status::ok);
    CHECK(Setup::encode(manual,reference) == Setup::Status::ok && saved == reference);
    CHECK(saved.find("routes 3 0 0 1") != std::string::npos);

    const auto previous = a;
    const E invalid[] = {E::select(1,0,{0,7}), E::select(99,2,{3,0})};
    CHECK(live.renderWithBank(a,512,bank,invalid,2) == R::missingProgram);
    CHECK(live.render(a,512,invalid,1) == R::missingProgram);
    CHECK(a.part == previous.part && a.mix == previous.mix);
    CHECK(live.selectProgram(0,bank,{0,128}) == R::invalidEvent);
    CHECK(live.selectProgram(2,bank,{1,7}) == R::invalidBlock);
    if (rate <= 44100) CHECK(live.selectProgram(0,bank,{16383,127}) == R::incompatibleProgram);
    CHECK(live.render(a,512) == R::ok && manual.render(b,512) == R::ok);
    CHECK(a.part == b.part && a.mix == b.mix);
    CHECK(live.selectProgram(0,bank,{0,7}) == R::ok);
    CHECK(Setup::encode(live,saved) == Setup::Status::ok);
    CHECK(saved == "SharedKeys 1\nroutes 3 0 0 1\npart default bypass\npart default bypass\n");
    CHECK(live.render(a,512) == R::ok && manual.render(b,512) == R::ok);
    CHECK(a.part[1] == b.part[1] && a.part[0] != b.part[0]);
    return 0;
}

int midiTests(int rate) {
    using S = instrument::SharedKeys;
    using E = S::Event;
    using R = S::Result;
    using Bank = instrument::PresetBank;
    using B = Bank::Status;
    Bank bank;
    CHECK(bank.store({0,7},{}) == B::ok);
    CHECK(bank.store({130,7},{instrument::Adsr{0,0,.25,25},{}}) == B::ok);
    CHECK(bank.store({16383,127},{instrument::Adsr{1,10,.7,200},{}}) == B::ok);
    const std::size_t routes[] = {0,0,1};
    S midi, direct;
    CHECK(midi.prepare(rate,routes,3) && direct.prepare(rate,routes,3));
    CHECK(midi.setMidiChannels(15,9));
    CHECK(!midi.setMidiChannels(9,9) && !midi.setMidiChannels(-1,9) && !midi.setMidiChannels(0,16));
    S::Block a,b;
    const E latch[] = {E::midi(21,1,{0xbf,32,2}),E::midi(4,0,{0xbf,0,1}),
                       E::midi(3,2,{0xb9,0,127}),E::midi(6,2,{0xb9,32,127}),
                       {0,0,S::Action::on,0,60}};
    CHECK(midi.render(a,64,latch,5) == R::ok);
    CHECK(direct.render(b,64,latch+4,1) == R::ok && a.part == b.part);
    const E changes[] = {E::midi(17,0,{0xcf,7}),E::midi(31,2,{0xc9,127}),
                         {17,1,S::Action::on,1,67},{31,2,S::Action::on,0,36}};
    const E ref[] = {E::select(17,0,{130,7}),E::select(31,2,{16383,127}),changes[2],changes[3]};
    CHECK(midi.renderWithBank(a,512,bank,changes,4) == R::ok);
    CHECK(direct.renderWithBank(b,512,bank,ref,4) == R::ok && a.part == b.part && a.mix == b.mix);
    const auto before = a;
    const E rejected[] = {E::midi(0,1,{0xbf,0,0}),E::midi(1,1,{0xcf,7})};
    CHECK(midi.renderWithBank(a,128,bank,rejected,2) == R::missingProgram);
    const auto check = [&](E e) { return midi.renderWithBank(a,64,bank,&e,1); };
    CHECK(check(E::midi(0,0,{0xb9,32,1})) == R::channelMismatch);
    CHECK(check(E::midi(0,0,{0xbf,39,100})) == R::unsupportedMidi);
    CHECK(check(E::midi(0,0,{0xaf,60,99})) == R::unsupportedMidi);
    CHECK(check(E::midi(0,0,{0xcf,128})) == R::invalidEvent);
    CHECK(check(E::midi(0,0,{0xbf,0})) == R::invalidEvent);
    CHECK(check(E::midi(0,0,{0xcf,7,0})) == R::invalidEvent);
    CHECK(check(E::midi(0,0,{0xbf,0,1,2})) == R::invalidEvent);
    CHECK(check(E::midi(0,0,{})) == R::invalidEvent);
    CHECK(a.mix == before.mix && a.part == before.part);
    CHECK(midi.renderWithBank(a,128,bank,changes,1) == R::ok);
    CHECK(direct.renderWithBank(b,128,bank,ref,1) == R::ok && a.part == b.part);
    midi.reset();
    CHECK(check(E::midi(0,0,{0xcf,7})) == R::ok);
    std::string saved;
    CHECK(instrument::SharedSetup::encode(midi,saved) == instrument::SharedSetup::Status::ok);
    CHECK(saved.find("part default bypass") != std::string::npos);
    CHECK(check(E::midi(0,0,{0xbf,32,2})) == R::ok);
    CHECK(midi.prepare(rate,routes,3) && check(E::midi(0,0,{0xcf,7})) == R::ok);
    return 0;
}

int midiNotes(int rate) {
    using S = instrument::SharedKeys;
    using E = S::Event;
    using A = S::Action;
    using R = S::Result;
    const std::size_t routes[] = {0,0,1};
    S midi;
    CHECK(midi.prepare(rate,routes,3) && midi.setAdsr(0,{0,0,1,0}));
    S direct = midi;
    S::Block a,b;
    const E messages[] = {
        E::midi(0,0,{0x90,60,127}), E::midi(3,0,{0x90,60,41}),
        E::midi(8,1,{0x90,60,97}), E::midi(14,0,{0x80,60,50}),
        E::midi(30,1,{0xb0,64,64}), E::midi(37,0,{0x90,60,0}),
        E::midi(49,1,{0xb0,64,63}), E::midi(85,1,{0x80,60,127})
    };
    const E ref[] = {
        {0,0,A::on,0,60},{3,0,A::on,1,60,41/127.0},{8,1,A::on,0,60,97/127.0},
        {14,0,A::off,0},{30,1,A::pedalDown},{37,0,A::off,1},{49,1,A::pedalUp},{85,1,A::off,0}
    };
    CHECK(midi.render(a,127,messages,8) == R::ok && direct.render(b,127,ref,8) == R::ok);
    CHECK(a.part == b.part && a.mix == b.mix && a.mix[84] != 0 && a.mix[86] == 0);
    auto send = [&](E e) { return midi.render(a,64,&e,1); };
    CHECK(send(E::midi(0,0,{0x90,60})) == R::invalidEvent);
    CHECK(send(E::midi(0,0,{0x91,60,1})) == R::channelMismatch);
    CHECK(send(E::midi(0,0,{0x90,60,128})) == R::invalidEvent);
    CHECK(send(E::midi(0,0,{0x90,60,1})) == R::ok);
    CHECK(!midi.setMidiChannels(3,1) && midi.setMidiChannels(0,2));
    const E fail[] = {E::midi(0,0,{0x80,60,0}),E::midi(1,0,{0x90,129,1})};
    CHECK(midi.render(a,64,fail,2) == R::invalidEvent);
    CHECK(send(E::midi(1,0,{0x80,60,0})) == R::ok && a.mix[0] != 0 && a.mix[1] == 0);
    CHECK(send(E::midi(0,0,{0xb0,64,127})) == R::ok && !midi.setMidiChannels(3,1));
    midi.reset();
    CHECK(midi.setMidiChannels(0,1));
    // An expired press still consumes its own off, not a newer note's.
    CHECK(midi.setAdsr(0,{0,0,0,0}) && send(messages[0]) == R::ok);
    CHECK(midi.setAdsr(0,{0,0,1,0}) && send(messages[0]) == R::ok);
    CHECK(send(E::midi(0,0,{0x80,60,0})) == R::ok && a.mix[2] != 0);
    CHECK(send(E::midi(0,0,{0x80,60,0})) == R::ok && a.mix[2] == 0);
    const E mixed[] = {{0,0,A::on,0,60},messages[0],E::midi(2,0,{0x80,60,0}),{9,0,A::off,0}};
    CHECK(midi.render(a,64,mixed,4) == R::ok && a.mix[4] != 0 && a.mix[10] == 0);
    CHECK(midi.setAdsr(0,{0,0,0,0}));
    std::array<E,64> full;
    full.fill(messages[0]);
    CHECK(midi.render(a,64,full.data(),64) == R::ok && send(messages[0]) == R::noteRejected);
    CHECK(send(messages[3]) == R::ok && send(messages[0]) == R::ok);
    CHECK(midi.prepare(rate,routes,3) && midi.setMidiChannels(2,3));
    return 0;
}

int levelTests(int rate) {
    using S = instrument::SharedKeys;
    using E = S::Event;
    using R = S::Result;
    const std::size_t routes[] = {0,0,1};
    const std::size_t n = (rate+100)/200;
    const std::size_t start = 73, up = start+n+25, turn = up+n/2, end = turn+n+51;
    const E score[] = {E::midi(0,0,{0x90,69,110}),E::midi(0,2,{0x91,45,87}),
        E::midi(start,1,{0xb0,7,0}),E::midi(start+47,0,{0xb0,7,0}),
        E::midi(start+n,1,{0xb0,11,64}),E::midi(up,1,{0xb0,7,100}),
        // Both pairs have product 6400. Swap the controller tracks on return.
        E::midi(up+17,1,{0xb0,11,80}),E::midi(up+17,0,{0xb0,7,80}),
        E::midi(up+35,0,{0xb0,11,64}),E::midi(up+35,1,{0xb0,7,100}),
        E::midi(turn,0,{0xb0,11,127})};
    std::vector<float> reference(end);
    for (std::size_t width : {64,127,512}) {
        S rack,plain;
        CHECK(rack.prepare(rate,routes,3) && plain.prepare(rate,routes,3));
        S::Block a,b;
        for (std::size_t pos=0; pos<end; pos+=width) {
            const auto frames = std::min(width,end-pos);
            E local[std::size(score)];
            std::size_t count=0;
            for (auto e : score) {
                if (e.frame < pos || e.frame >= pos+frames) continue;
                e.frame -= pos;
                local[count++] = e;
            }
            CHECK(rack.render(a,frames,local,count) == R::ok);
            CHECK(plain.render(b,frames,score,pos == 0 ? 2 : 0) == R::ok);
            CHECK(a.part[1] == b.part[1]);
            for (std::size_t i=0; i<frames; ++i) {
                const auto t = pos+i;
                const double s = static_cast<double>(n);
                const double middle = 100.*64/(127*127);
                const double pivot = middle*static_cast<double>(turn-up)/s;
                double gain = 1;
                if (t >= turn) gain = pivot+(100./127-pivot)*std::min(1.,double(t-turn+1)/s);
                else if (t >= up) gain = middle*double(t-up+1)/s;
                else if (t >= start) gain = std::max(0.,1-double(t-start+1)/s);
                CHECK(std::abs(a.part[0][i]-b.part[0][i]*gain) < 2e-8);
                if (gain == 0) CHECK(a.part[0][i] == 0);
                if (width == 64) reference[t] = a.mix[i];
                else CHECK(a.mix[i] == reference[t]);
            }
        }
        const auto before = a;
        auto control = rack;
        const E fail[] = {E::midi(0,0,{0xb0,11,0}), E::midi(61,1,{0xb0,7,128})};
        CHECK(rack.render(a,64,fail,2) == R::invalidEvent && a.part == before.part);
        CHECK(rack.render(a,512) == R::ok && control.render(b,512) == R::ok && a.mix == b.mix);
        rack.reset();
        plain.reset();
        CHECK(rack.render(a,512,score,2) == R::ok && plain.render(b,512,score,2) == R::ok);
        CHECK(a.part == b.part);
    }
    return 0;
}

int releaseReuseTests(int rate) {
    using S = instrument::SharedKeys;
    using E = S::Event;
    using A = S::Action;
    using R = S::Result;
    const std::size_t routes[] = {0,0,1};
    S full;
    CHECK(!full.setReleaseReuse(0,true) && full.prepare(rate,routes,3));
    CHECK(!full.setReleaseReuse(2,true) && full.setAdsr(0,{1,40,.7,150}));
    S backing=full, tail=full;
    E chord[16];
    for (std::uint16_t i=0;i<15;++i) chord[i]={0,1,A::on,i,40+i,.14};
    chord[15]=E::midi(0,0,{0x90,72,90});
    S::Block a,b,c;
    CHECK(full.render(a,421,chord,16)==R::ok);
    CHECK(backing.render(b,421,chord,15)==R::ok && tail.render(c,421,chord+15,1)==R::ok);
    const E replace[] = {E::releaseTrack(0,0), E::midi(0,0,{0x90,76,100})};
    const auto before=a;
    CHECK(full.render(a,64,replace,2)==R::noteRejected && a.mix==before.mix);
    CHECK(full.setReleaseReuse(0,true));
    const E foreign[] = {E::releaseTrack(0,0),{0,1,A::on,18,70}};
    CHECK(full.render(a,64,foreign,2)==R::noteRejected);
    const E pedal[] = {{0,0,A::pedalDown},E::midi(0,0,{0x80,72,0}),replace[1]};
    CHECK(full.render(a,64,pedal,3)==R::noteRejected);
    const auto n=static_cast<std::size_t>(std::round(rate*.005));
    for (std::size_t pos=0;pos<n+100;pos+=127) {
        CHECK(full.render(a,127,replace,pos ? 0 : 2)==R::ok);
        CHECK(backing.render(b,127,replace+1,pos ? 0 : 1)==R::ok);
        CHECK(tail.render(c,127,replace,pos ? 0 : 1)==R::ok);
        for (std::size_t i=0;i<127;++i) {
            if (pos+i>=n) CHECK(a.mix[i]==b.mix[i]);
            else {
                const double gain=double(n-pos-i)/double(n);
                CHECK(std::abs(a.mix[i]-b.mix[i]-gain*c.mix[i])<1e-7);
            }
        }
    }
    // Four simultaneous tails fit. A fifth fails atomically until the fade ends.
    E burst[6]={E::releaseTrack(0,1)};
    for (std::uint16_t i=1;i<=5;++i) burst[i]={0,1,A::on,i,60+i,.2};
    const auto saved=a;
    CHECK(full.render(a,1,burst,6)==R::noteRejected && a.mix==saved.mix);
    CHECK(full.render(a,1,burst,5)==R::ok);
    for (std::size_t left=n-2;left;) {
        const auto size=std::min(left,S::maxFrames);
        CHECK(full.render(a,size)==R::ok);
        left-=size;
    }
    CHECK(full.render(a,1,burst+5,1)==R::noteRejected);
    CHECK(full.render(a,1)==R::ok && full.render(a,1,burst+5,1)==R::ok);
    full.reset();
    CHECK(full.render(a,127,chord,16)==R::ok && full.render(a,64,replace,2)==R::noteRejected);
    return 0;
}

int releaseTrackTests(int rate) {
    using S = instrument::SharedKeys;
    using E = S::Event;
    using A = S::Action;
    using R = S::Result;
    const std::size_t routes[] = {0,0,1};
    S rack;
    CHECK(rack.prepare(rate,routes,3) && rack.setAdsr(0,{0,0,1,2}));
    S solo=rack;
    const E start[] = {
        {0,1,A::pedalDown}, E::midi(0,1,{0x90,60,91}), E::midi(0,1,{0x90,67,80}),
        E::midi(21,1,{0x80,67,0}), {0,1,A::on,7,55}, E::midi(0,2,{0x91,36,93}),
        E::midi(0,0,{0x90,60,101}), E::midi(0,0,{0x90,60,87}),
        E::midi(21,0,{0x80,60,0}), {0,0,A::on,7,72}};
    S::Block a,b;
    CHECK(rack.render(a,256,start,std::size(start))==R::ok);
    CHECK(solo.render(b,256,start,6)==R::ok && a.part[0]!=b.part[0]);
    const auto before=a;
    auto control=rack;
    const E fail[] = {E::releaseTrack(0,0),E::midi(45,0,{0xb0,7,128})};
    CHECK(rack.render(a,64,fail,2)==R::invalidEvent && a.part==before.part && a.mix==before.mix);
    const E invalid=E::releaseTrack(0,3);
    CHECK(rack.render(a,64,&invalid,1)==R::invalidEvent);
    const E stop[] = {E::releaseTrack(73,0),E::releaseTrack(91,0)};
    CHECK(rack.render(a,512,stop,2)==R::ok && solo.render(b,512)==R::ok);
    S::Block unchanged;
    CHECK(control.render(unchanged,512)==R::ok);
    CHECK(std::equal(a.mix.begin(),a.mix.begin()+73,unchanged.mix.begin()));
    const auto end=73+static_cast<std::size_t>(std::round(rate*.002));
    CHECK(!std::equal(a.part[0].begin()+73,a.part[0].begin()+end,b.part[0].begin()+73));
    CHECK(std::equal(a.part[0].begin()+end,a.part[0].end(),b.part[0].begin()+end));
    CHECK(a.part[1]==b.part[1]);
    // Reuse the ID and MIDI key. The new offs are still sustained by track 1.
    const E again[] = {E::releaseTrack(0,0), {0,0,A::on,7,72}, E::midi(0,0,{0x90,60,101}),
        {12,0,A::off,7}, E::midi(12,0,{0x80,60,0})};
    CHECK(rack.render(a,512,again,std::size(again))==R::ok && solo.render(b,512)==R::ok);
    CHECK(!std::equal(a.part[0].begin()+410,a.part[0].end(),b.part[0].begin()+410));
    const E finish[] = {{0,1,A::pedalUp},E::midi(1,1,{0x80,60,0}),{2,1,A::off,7}};
    CHECK(rack.render(a,512,finish,3)==R::ok && solo.render(b,512,finish,3)==R::ok);
    CHECK(std::all_of(a.part[0].begin()+400,a.part[0].end(),[](float v){return v==0;}));
    CHECK(a.part[1]==b.part[1]);
    return 0;
}

int combinedTests(int rate) {
    using S = instrument::SharedKeys;
    using E = S::Event;
    using R = S::Result;
    using Bank = instrument::PresetBank;
    Bank bank;
    CHECK(bank.store({0,1},{{},{},{},instrument::Vibrato{6,75}})==Bank::Status::ok);
    const std::size_t routes[] = {0,0,1};
    auto sameBus=[](const S::StereoBus& x,const S::StereoBus& y) {
        return x.left==y.left && x.right==y.right;
    };
    auto sameStereo=[&](const S::StereoBlock& x,const S::StereoBlock& y) {
        return sameBus(x.mix,y.mix) && sameBus(x.part[0],y.part[0]) && sameBus(x.part[1],y.part[1]);
    };
    for (std::size_t width : {64,127,512}) {
        S rack;
        CHECK(rack.prepare(rate,routes,3));
        S mono=rack, stereo=rack;
        S::CombinedBlock both;
        S::Block m;
        S::StereoBlock s;
        const E start[] = {E::midi(0,1,{0x90,69,103}),E::midi(0,2,{0x91,40,89}),
            E::midi(7,1,{0xb0,1,91}),E::midi(width-1,0,{0xb0,7,90}),
            E::midi(width-1,1,{0xb0,11,71}),E::midi(width-1,0,{0xb0,10,0}),
            E::midi(width-1,2,{0xb1,10,127})};
        const E turn[] = {E::midi(0,0,{0xc0,1}),E::midi(1,0,{0xb0,10,115}),
            E::midi(1,1,{0xb0,11,127}),E::midi(2,2,{0xb1,7,63})};
        // Switch after just one sample of gain and pan motion, then retarget.
        const std::size_t lengths[] = {width,1,17,31,3,19,512,512};
        for (std::size_t k=0;k<std::size(lengths);++k) {
            const auto n=lengths[k];
            const auto* events=k==0 ? start : k==3 ? turn : nullptr;
            const auto count=k==0 ? std::size(start) : k==3 ? std::size(turn) : 0;
            CHECK(mono.renderWithBank(m,n,bank,events,count)==R::ok);
            CHECK(stereo.renderStereoWithBank(s,n,bank,events,count)==R::ok);
            if (k==1 || k==5) {
                S::Block out;
                CHECK(rack.render(out,n)==R::ok && out.mix==m.mix && out.part==m.part);
            } else if (k==2 || k==4) {
                S::StereoBlock out;
                CHECK(rack.renderStereo(out,n)==R::ok && sameStereo(out,s));
            } else {
                if (k==3) {
                    const auto before=both;
                    const E fail[] = {E::midi(0,0,{0xb0,7,0}),E::select(n-1,1,{0,2})};
                    CHECK(rack.renderCombinedWithBank(both,n,bank,fail,2)==R::missingProgram);
                    CHECK(both.mono.mix==before.mono.mix && both.mono.part==before.mono.part);
                    CHECK(sameStereo(both.stereo,before.stereo));
                    CHECK(rack.renderCombinedWithBank(both,n,bank,events,count)==R::ok);
                } else CHECK(rack.renderCombined(both,n,events,count)==R::ok);
                CHECK(both.mono.mix==m.mix && both.mono.part==m.part && sameStereo(both.stereo,s));
            }
        }
    }
    return 0;
}

int panTests(int rate) {
    using S = instrument::SharedKeys;
    using E = S::Event;
    using R = S::Result;
    const std::size_t routes[] = {0,0,1};
    const std::size_t n = (rate+100)/200, left=73, right=left+n+40, center=right+n+40;
    const std::size_t end = center+n+40;
    const E events[] = {E::midi(0,1,{0x90,69,110}), E::midi(0,2,{0x91,48,99}),
        E::midi(5,0,{0xb0,11,96}), E::midi(left,0,{0xb0,10,0}),
        // Track 1 wins even though its event comes first in the input.
        E::midi(left+35,1,{0xb0,10,0}), E::midi(left+35,0,{0xb0,10,127}),
        E::midi(right,1,{0xb0,10,127}),
        E::midi(right+20,1,{0xb0,10,64}), E::midi(right+20,1,{0xb0,10,127}),
        E::midi(center,0,{0xb0,10,64})};
    std::vector<float> l(end),r(end);
    for (std::size_t width : {64,127,512}) {
        S synth,mono;
        CHECK(synth.prepare(rate,routes,3) && mono.prepare(rate,routes,3));
        S::Block m;
        S::StereoBlock out;
        for (std::size_t pos=0; pos<end; pos+=width) {
            E local[std::size(events)];
            std::size_t count=0;
            const auto frames = std::min(width,end-pos);
            for (auto e : events) {
                if (e.frame < pos || e.frame >= pos+frames) continue;
                e.frame -= pos;
                local[count++] = e;
            }
            CHECK(synth.renderStereo(out,frames,local,count) == R::ok);
            CHECK(mono.render(m,frames,local,count) == R::ok);
            for (std::size_t i=0; i<frames; ++i) {
                const auto t = pos+i;
                const double x = m.part[0][i];
                auto phase = [&](std::size_t start) {
                    return std::min(1.,double(t-start+1)/double(n));
                };
                const double pan = t < left ? 0 : t < right ? -phase(left) :
                                   t < center ? 2*phase(right)-1 : 1-phase(center);
                const double angle = (pan+1)*std::atan(1.);
                const auto& p = out.part[0];
                CHECK(std::abs(p.left[i]-x*std::cos(angle)) < 2e-8);
                CHECK(std::abs(p.right[i]-x*std::sin(angle)) < 2e-8);
                CHECK(std::abs(std::hypot(double(p.left[i]),double(p.right[i]))-std::abs(x)) < 2e-8);
                if (pan == -1) CHECK(p.right[i] == 0 && p.left[i] == x);
                if (pan == 1) CHECK(p.left[i] == 0 && p.right[i] == x);
                const auto bass = static_cast<float>(m.part[1][i]*std::sqrt(.5));
                CHECK(out.part[1].left[i] == bass && out.part[1].right[i] == bass);
                CHECK(out.mix.left[i] == p.left[i]+bass && out.mix.right[i] == p.right[i]+bass);
                if (width == 64) { l[t] = out.mix.left[i]; r[t] = out.mix.right[i]; }
                else CHECK(l[t] == out.mix.left[i] && r[t] == out.mix.right[i]);
            }
        }
        synth.reset();
        mono.reset();
        CHECK(synth.renderStereo(out,127,events,4) == R::ok);
        CHECK(mono.render(m,127,events,4) == R::ok);
        const auto before = out;
        const E fail[] = {E::midi(0,0,{0xb0,10,127}),E::midi(42,0,{0xb0,10,128})};
        CHECK(synth.renderStereo(out,64,fail,2) == R::invalidEvent);
        CHECK(out.mix.left == before.mix.left && out.mix.right == before.mix.right);
        S::StereoBlock continued;
        CHECK(mono.renderStereo(continued,512) == R::ok);
        CHECK(synth.renderStereo(out,512) == R::ok);
        CHECK(out.mix.left == continued.mix.left && out.mix.right == continued.mix.right);
        instrument::PresetBank bank;
        CHECK(bank.store({0,1},{}) == instrument::PresetBank::Status::ok);
        const E select = E::select(0,0,{0,1});
        CHECK(synth.renderStereoWithBank(out,512,bank,&select,1) == R::ok);
        CHECK(out.part[0].right[511] == 0 && out.part[0].left[511] != 0);
        synth.reset();
        CHECK(synth.renderStereo(out,64,events,2) == R::ok && out.mix.left == out.mix.right);
    }
    return 0;
}

double measuredPitch(const std::vector<float>& samples, int rate) {
    double first=0, last=0;
    int crossings=0;
    for (std::size_t i=1; i<samples.size(); ++i) {
        const double x=samples[i-1], y=samples[i];
        if (x <= 0 && y > 0) {
            last=double(i-1)-x/(y-x);
            if (!crossings) first=last;
            ++crossings;
        }
    }
    return crossings > 1 ? (crossings-1)*double(rate)/(last-first) : 0;
}

int pitchTests(int rate) {
    using S = instrument::SharedKeys;
    using E = S::Event;
    using R = S::Result;
    const std::size_t routes[] = {0,0,1};
    S rack;
    CHECK(rack.prepare(rate,routes,3));
    const E start[] = {{0,1,S::Action::on,9,69,1,0}, E::midi(1,0,{0xb0,64,127}),
                       {2,1,S::Action::off,9}};
    S::Block out;
    CHECK(rack.render(out,256,start,3) == R::ok);
    std::vector<float> x(rate/5);
    for (int value : {8192,16383,0,8193,8192}) {
        const auto bend=E::midi(0,0,{0xe0,static_cast<std::uint8_t>(value&127),
                                        static_cast<std::uint8_t>(value>>7)});
        for (std::size_t pos=0; pos<x.size(); pos+=127) {
            const auto n=std::min<std::size_t>(127,x.size()-pos);
            CHECK(rack.render(out,n,&bend,pos == 0 ? 1 : 0) == R::ok);
            std::copy_n(out.part[0].data(),n,x.data()+pos);
        }
        const double hz=measuredPitch(x,rate);
        const double expected=440*std::pow(2.,(value-8192)/(value<8192 ? 49152. : 49146.));
        CHECK(std::abs(hz-expected)<.001);
        if (rate==48000) std::cout << "bend " << value << " Hz " << hz << '\n';
    }
    auto ref=rack;
    const E fail[] = {E::midi(0,0,{0xe0,0,0}),E::midi(71,0,{0xe0,128,0})};
    CHECK(rack.render(out,127,fail,2) == R::invalidEvent);
    const E wrong=E::midi(0,0,{0xe1,0,64});
    CHECK(rack.render(out,127,&wrong,1) == R::channelMismatch);
    const E shortMsg=E::midi(0,0,{0xe0,0});
    CHECK(rack.render(out,127,&shortMsg,1) == R::invalidEvent);
    const E change=E::midi(73,0,{0xe0,127,127});
    S::Block plain;
    CHECK(rack.render(out,127,&change,1) == R::ok && ref.render(plain,127) == R::ok);
    CHECK(std::equal(out.mix.begin(),out.mix.begin()+74,plain.mix.begin()));
    CHECK(out.mix[74] != plain.mix[74]);
    rack.reset();
    ref.reset();
    CHECK(rack.render(out,127,start,3) == R::ok && ref.render(plain,127,start,3) == R::ok);
    CHECK(out.mix == plain.mix);
    instrument::Keys keys;
    CHECK(keys.prepare(rate) && keys.setPitchBend(16383));
    CHECK(!keys.setPitchBend(-1) && !keys.setPitchBend(16384));
    CHECK(keys.noteOn(1,69,1,0) && keys.render(x.data(),x.size()));
    CHECK(std::abs(measuredPitch(x,rate)-493.883301)<.001);
    if (rate==32000) {
        // A8's second partial crosses the guard band during a bend.
        instrument::Keys single;
        keys.reset();
        CHECK(single.prepare(rate) && keys.noteOn(1,117,1,1) && single.noteOn(1,117,1,0));
        std::vector<float> y(x.size());
        CHECK(keys.render(x.data(),256) && single.render(y.data(),256));
        CHECK(x[200] != y[200]);
        CHECK(keys.setPitchBend(16383) && single.setPitchBend(16383));
        CHECK(keys.render(x.data(),x.size()) && single.render(y.data(),y.size()) && x==y);
        CHECK(keys.setPitchBend(8192) && single.setPitchBend(8192));
        CHECK(keys.render(x.data(),256) && single.render(y.data(),256) && x[200]!=y[200]);
    }
    return 0;
}

int vibratoTests(int rate) {
    using S = instrument::SharedKeys;
    using E = S::Event;
    using R = S::Result;
    const std::size_t routes[] = {0,0,1};
    S synth;
    CHECK(!synth.setVibrato(2,5,50) && synth.setVibrato(0,5,50));
    CHECK(synth.prepare(rate,routes,3));
    CHECK(!synth.setVibrato(0,0,50) && !synth.setVibrato(0,5,101));
    CHECK(!synth.setVibrato(0,std::numeric_limits<double>::quiet_NaN(),50));
    instrument::Keys direct;
    CHECK(!direct.setModulation(127) && direct.prepare(rate));
    CHECK(!direct.setModulation(-1) && !direct.setModulation(128));
    for (int bend : {8192,16383}) {
        synth.reset();
        direct.reset();
        const int wheel = bend == 8192 ? 127 : 64;
        const double hz = bend == 8192 ? 5 : 6;
        const double depth = bend == 8192 ? 50 : 75;
        CHECK(synth.setVibrato(0,hz,depth) && direct.setVibrato(hz,depth));
        CHECK(direct.setModulation(wheel) && direct.setPitchBend(bend));
        CHECK(direct.noteOn(1,69,1,0));
        const E events[] = {E::midi(0,0,{0xb0,1,static_cast<std::uint8_t>(wheel)}),
            E::midi(0,0,{0xe0,static_cast<std::uint8_t>(bend&127),static_cast<std::uint8_t>(bend>>7)}),
            {0,1,S::Action::on,1,69,1,0}};
        std::vector<float> x(rate), y(rate);
        CHECK(direct.render(y.data(),y.size()));
        S::Block out;
        for (std::size_t pos=0; pos<x.size(); pos+=127) {
            const auto n = std::min<std::size_t>(127,x.size()-pos);
            CHECK(synth.render(out,n,events,pos ? 0 : 3) == R::ok);
            std::copy_n(out.part[0].data(),n,x.data()+pos);
        }
        CHECK(x == y);
        // Estimate instantaneous pitch from successive upward zero crossings.
        const double center = bend == 8192 ? 440 : 440*std::pow(2.,1./6);
        double previous=0, lo=1e6, hi=-1e6, last=0, first=0, priorCents=0;
        int periods=0;
        for (int i=rate/100; i<rate; ++i) {
            if (x[i-1] > 0 || x[i] <= 0) continue;
            const double crossing = i-1-x[i-1]/(double(x[i])-x[i-1]);
            if (previous > 0) {
                const double cents = 1200*std::log2(rate/(crossing-previous)/center);
                lo = std::min(lo,cents);
                hi = std::max(hi,cents);
                if (priorCents < 0 && cents >= 0) {
                    const double time = (previous+crossing)/2;
                    if (!periods) first=time;
                    last=time;
                    ++periods;
                }
                priorCents=cents;
            }
            previous=crossing;
        }
        CHECK(periods>=4 && last>first);
        const double speed = rate*(periods-1)/(last-first);
        CHECK(std::abs(speed-hz)<.04);
        CHECK(std::abs(hi-depth*wheel/127)<.1 && std::abs(lo+depth*wheel/127)<.1);
        if (rate==48000) std::cout << "LFO " << speed << " Hz, cents " << lo << " to " << hi << '\n';
        auto original = synth;
        const E reject[] = {E::midi(2,0,{0xb0,1,0}),E::midi(55,0,{0xb0,1,128})};
        CHECK(synth.render(out,64,reject,2) == R::invalidEvent);
        S::Block ref;
        CHECK(synth.render(out,512)==R::ok && original.render(ref,512)==R::ok && out.mix==ref.mix);
        const E stop = E::midi(0,0,{0xb0,1,0});
        for (std::size_t pos=0; pos<x.size(); pos+=512) {
            const auto n=std::min<std::size_t>(512,x.size()-pos);
            CHECK(synth.render(out,n,&stop,pos ? 0 : 1)==R::ok);
            std::copy_n(out.mix.data(),n,x.data()+pos);
        }
        x.erase(x.begin(),x.begin()+rate/100);
        CHECK(std::abs(measuredPitch(x,rate)-center)<.001);
    }
    return 0;
}

int rangeTests(int rate) {
    using S = instrument::SharedKeys;
    using E = S::Event;
    using R = S::Result;
    const std::size_t routes[] = {0,0,1};
    S rack;
    CHECK(rack.prepare(rate,routes,3));
    S::Block out;
    const E start[] = {{0,1,S::Action::on,0,69,1,0},E::midi(0,0,{0xe0,127,127}),
                       E::midi(1,0,{0xb0,101,0}),E::midi(2,1,{0xb0,100,0})};
    CHECK(rack.render(out,512,start,4) == R::ok);
    auto send = [&](E e) { return rack.render(out,64,&e,1); };
    auto cc = [&](std::uint8_t code,std::uint8_t value) {
        return send(E::midi(0,1,{0xb0,code,value}));
    };
    auto measure = [&]() {
        std::vector<float> samples(rate/5);
        for (std::size_t pos=0; pos<samples.size(); pos+=512) {
            auto n = std::min<std::size_t>(512,samples.size()-pos);
            if (rack.render(out,n) != R::ok) return -1.;
            std::copy_n(out.part[0].data(),n,samples.data()+pos);
        }
        return measuredPitch(samples,rate);
    };
    CHECK(cc(6,12) == R::ok);
    const auto high = measure();
    CHECK(std::abs(high-880)<.001);
    CHECK(cc(38,50) == R::ok);
    const auto fine = measure();
    CHECK(std::abs(fine-880*std::exp2(.5/12))<.001);
    CHECK(cc(38,100) == R::invalidEvent);
    CHECK(send(E::midi(0,0,{0xe0,0,0})) == R::ok);
    const auto low = measure();
    CHECK(std::abs(low-220*std::exp2(-.5/12))<.001);
    if (rate==48000) std::cout << "RPN pitch Hz " << high << ", " << fine << ", " << low << '\n';
    CHECK(cc(101,127) == R::ok && cc(100,127) == R::ok && cc(6,0) == R::ok);
    CHECK(std::abs(measure()-low)<.001);
    CHECK(cc(101,0) == R::ok && cc(100,0) == R::ok);
    const E bad[] = {E::midi(0,1,{0xb0,6,0}),E::midi(41,1,{0xb0,38,127})};
    CHECK(rack.render(out,64,bad,2) == R::invalidEvent && std::abs(measure()-low)<.001);
    CHECK(cc(38,0) == R::ok && cc(6,0) == R::ok && std::abs(measure()-440)<.001);
    CHECK(cc(99,1) == R::ok && cc(6,3) == R::unsupportedMidi);
    CHECK(cc(101,0) == R::ok && cc(100,1) == R::ok && cc(38,1) == R::unsupportedMidi);
    rack.reset();
    CHECK(rack.render(out,512,start,2) == R::ok && cc(6,12) == R::ok);
    CHECK(std::abs(measure()-493.883301)<.001);

    instrument::Keys rich, pure;
    std::vector<float> x(rate/10), y(rate/10);
    for (auto* voice : {&rich,&pure}) {
        CHECK(voice->prepare(rate) && voice->noteOn(0,127,1,voice == &rich ? 1 : 0));
        CHECK(voice->setPitchBendRange(127,99) && !voice->setPitchBendRange(128));
        CHECK(voice->setPitchBend(16383) && voice->setModulation(127));
    }
    CHECK(rich.render(x.data(),x.size()) && std::all_of(x.begin(),x.end(),[](float v){return v==0;}));
    CHECK(pure.render(y.data(),y.size()));
    for (auto* voice : {&rich,&pure})
        CHECK(voice->setPitchBendRange(24) && voice->setPitchBend(0));
    CHECK(rich.render(x.data(),x.size()) && pure.render(y.data(),y.size()));
    CHECK(x != y && std::all_of(x.begin(),x.end(),[](float v){return std::isfinite(v);}));
    return 0;
}

int pitchSetupTests(int rate) {
    using S = instrument::SharedKeys;
    using E = S::Event;
    using Setup = instrument::SharedSetup;
    using Status = Setup::Status;
    const std::size_t routes[] = {0,0,1};
    S source, restored;
    CHECK(!source.setPitchBendRange(0,7));
    CHECK(source.prepare(rate,routes,3));
    CHECK(!source.setPitchBendRange(2,7) && !source.setPitchBendRange(0,1,100));
    CHECK(source.setPitchBendRange(0,12,50) && source.setPitchBendRange(1,0,25));
    CHECK(source.setVibrato(0,6.25,42.5) && source.setVibrato(1,.1,100));
    const std::string header = "SharedKeys 2\nroutes 3 0 0 1\npart default bypass\npart default bypass\n";
    const std::string first = "bend 12 50 vibrato 6.25 42.5\n";
    const std::string text = header+first+"bend 0 25 vibrato 0.1 100\n";
    std::string saved;
    CHECK(Setup::encode(source,saved)==Status::ok && saved==text);
    CHECK(Setup::restore(restored,rate,text)==Status::ok);
    const E events[] = {E::midi(0,0,{0xe0,127,127}),E::midi(3,0,{0xb0,1,120}),
                        E::midi(0,2,{0xe1,0,0}),E::midi(1,2,{0xb1,1,95}),
                        E::midi(0,1,{0x90,69,100}),E::midi(0,2,{0x91,52,105})};
    S::Block a,b;
    CHECK(source.render(a,512,events,6)==S::Result::ok);
    CHECK(restored.render(b,512,events,6)==S::Result::ok && a.part==b.part);
    CHECK(Setup::encode(restored,saved)==Status::ok && saved==text);
    CHECK(Setup::restore(restored,rate,header+first)==Status::invalidBendRange);
    CHECK(Setup::restore(restored,rate,header+first+"bend 2 100 vibrato 1 1")==Status::invalidBendRange);
    CHECK(Setup::restore(restored,rate,header+first+"bend 2 0 vibrato nan 1")==Status::invalidVibrato);
    CHECK(Setup::restore(restored,rate,header+first+"bend 2 0 vibrato 12 101")==Status::invalidVibrato);
    CHECK(Setup::restore(restored,rate,text+"extra")==Status::malformed);
    CHECK(restored.render(b,512)==S::Result::ok && source.render(a,512)==S::Result::ok && a.part==b.part);
    CHECK(Setup::restore(restored,rate,text)==Status::ok);
    CHECK(restored.render(b,512,events+4,2)==S::Result::ok);
    S plain;
    CHECK(plain.prepare(rate,routes,3) && plain.render(a,512,events+4,2)==S::Result::ok && a.part==b.part);
    const std::string legacy = "SharedKeys 1\nroutes 3 0 0 1\npart default bypass\npart default bypass\n";
    CHECK(Setup::restore(restored,rate,legacy)==Status::ok);
    CHECK(Setup::encode(restored,saved)==Status::ok && saved==legacy);
    plain.reset();
    CHECK(restored.render(b,512,events,6)==S::Result::ok && plain.render(a,512,events,6)==S::Result::ok);
    CHECK(a.part==b.part);
    const E range[] = {E::midi(0,1,{0xb0,101,0}),E::midi(0,1,{0xb0,100,0}),E::midi(0,1,{0xb0,6,9})};
    CHECK(restored.render(b,64,range,3)==S::Result::ok);
    CHECK(Setup::encode(restored,saved)==Status::ok && saved==header+"bend 9 0 vibrato 5 50\nbend 2 0 vibrato 5 50\n");
    CHECK(Setup::restore(restored,rate,legacy)==Status::ok && restored.setVibrato(1,7,50));
    CHECK(Setup::encode(restored,saved)==Status::ok && saved==header+"bend 2 0 vibrato 5 50\nbend 2 0 vibrato 7 50\n");
    return 0;
}

int channelTests(int rate) {
    using S = instrument::SharedKeys;
    using E = S::Event;
    using R = S::Result;
    using Setup = instrument::SharedSetup;
    using Status = Setup::Status;
    const std::size_t routes[] = {1,0,1};
    S rack, restored;
    CHECK(!rack.midiChannelForTrack(0));
    CHECK(rack.prepare(rate,routes,3) && rack.setMidiChannels(15,0));
    CHECK(!rack.midiChannelForTrack(3));
    std::string text, saved;
    const std::string body = "\nroutes 3 1 0 1\npart default bypass\npart default bypass\n";
    const std::string base = "SharedKeys 3"+body+"bend 2 0 vibrato 5 50\nbend 2 0 vibrato 5 50\n";
    CHECK(Setup::encode(rack,text)==Status::ok && text==base+"channels 15 0\n");
    CHECK(Setup::restore(restored,rate,text)==Status::ok);
    CHECK(restored.midiChannelForTrack(0)==0 && restored.midiChannelForTrack(1)==15 &&
          restored.midiChannelForTrack(2)==0);
    CHECK(Setup::encode(restored,saved)==Status::ok && saved==text);
    const E correct[] = {E::midi(0,0,{0x90,60,88}), E::midi(1,1,{0x9f,48,97}),
                         E::midi(3,2,{0xb0,64,127}), E::midi(4,0,{0x80,60,0})};
    S::Block a,b;
    CHECK(restored.render(a,128,correct,4)==R::ok && rack.render(b,128,correct,4)==R::ok);
    CHECK(a.part==b.part && a.part[0][100]!=0 && a.part[1][100]!=0);
    for (auto bad : {"","channels 0","channels 3 3","channels 16 1","channels 0 -1","channels 4 1.5"})
        CHECK(Setup::restore(restored,rate,base+bad)==Status::invalidChannels);
    CHECK(Setup::restore(restored,rate,text+"channels 0 1")==Status::malformed);
    const E wrong[] = {E::midi(0,1,{0x90,60,88}),E::midi(0,0,{0xbf,64,0})};
    for (auto& event : wrong) CHECK(restored.render(a,128,&event,1)==R::channelMismatch);
    CHECK(restored.render(a,128)==R::ok && rack.render(b,128)==R::ok && a.part==b.part);
    CHECK(Setup::encode(restored,saved)==Status::ok && saved==text);
    rack.reset();
    CHECK(rack.setVibrato(1,7,25) && rack.setPitchBendRange(0,7,50));
    CHECK(Setup::encode(rack,text)==Status::ok && Setup::restore(restored,rate,text)==Status::ok);
    CHECK(Setup::encode(restored,saved)==Status::ok && saved==text);
    CHECK(restored.setMidiChannels(0,1) && Setup::encode(restored,saved)==Status::ok);
    CHECK(saved.find("SharedKeys 2\n")==0);
    CHECK(Setup::restore(rack,rate,saved)==Status::ok && rack.midiChannelForTrack(0)==1);
    CHECK(rack.setMidiChannels(4,5) && Setup::restore(rack,rate,"SharedKeys 1"+body)==Status::ok);
    CHECK(rack.midiChannelForTrack(1)==0 && rack.midiChannelForTrack(2)==1);
    CHECK(Setup::restore(rack,rate,base+"channels 0 1")==Status::ok);
    CHECK(Setup::encode(rack,saved)==Status::ok && saved=="SharedKeys 1"+body);
    return 0;
}

int glideTests(int rate) {
    using S = instrument::SharedKeys;
    using E = S::Event;
    using A = S::Action;
    using R = S::Result;
    const std::size_t routes[] = {0,0,1};
    S rack;
    CHECK(!rack.setPortamento(0,true,400));
    CHECK(rack.prepare(rate,routes,3) && rack.setAdsr(0,{0,0,1,0}));
    CHECK(!rack.setPortamento(2,true,400) && !rack.setPortamento(0,true,5001));
    CHECK(!rack.setPortamento(0,true,std::numeric_limits<double>::quiet_NaN()));
    const auto clean=rack;
    S::Block a,b;
    const E first[] = {E::midi(0,0,{0xb0,5,40}),E::midi(0,0,{0xb0,65,64}),
                       {0,1,A::on,1,69,1,0}};
    CHECK(rack.render(a,127,first,3)==R::ok);
    const E second[] = {{0,1,A::on,2,81,1,0},{0,1,A::off,1}};
    std::vector<float> x(rate/2), y(rate/2);
    auto reference=clean;
    CHECK(reference.setPortamento(0,true,400) && reference.render(b,127,first+2,1)==R::ok);
    auto render = [&](S& s,std::vector<float>& result,std::size_t width) {
        for (std::size_t pos=0; pos<result.size(); pos+=width) {
            const auto n=std::min(width,result.size()-pos);
            if (s.render(a,n,second,pos ? 0 : 2)!=R::ok) return false;
            std::copy_n(a.mix.data(),n,result.data()+pos);
        }
        return true;
    };
    CHECK(render(rack,x,127) && render(reference,y,512) && x==y);
    const int length=rate*2/5;
    double phase=0;
    for (int i=0; i<rate/2; ++i) {
        const double expected=.17*std::exp(-double(i)/(rate*1.65))*std::sin(phase);
        CHECK(std::abs(x[i]-expected)<1e-6);
        phase += 6.283185307179586*440*std::exp2(std::min(1.,double(i)/length))/rate;
    }
    const double mid=measuredPitch(std::vector<float>(x.begin()+length/2-rate/100,
                                                      x.begin()+length/2+rate/100),rate);
    const double end=measuredPitch(std::vector<float>(x.begin()+length,x.end()),rate);
    CHECK(std::abs(mid-440*std::sqrt(2.))<2 && std::abs(end-880)<.001);
    if (rate==48000) std::cout << "Glide middle " << mid << " Hz, end " << end << " Hz\n";

    for (int mode=0; mode<5; ++mode) {
        auto on=clean, off=clean;
        CHECK(on.setPortamento(0,true,mode==4 ? 0 : 200));
        E begin[] = {E::midi(0,1,{0x90,60,95}),E::midi(1,0,{0xb0,64,127}),
                     E::midi(3,1,{0x80,60,0})};
        const auto count=mode==1 ? 3 : 1;
        CHECK(on.render(a,128,begin,count)==R::ok && off.render(b,128,begin,count)==R::ok);
        E follow[] = {E::midi(0,0,{0xb0,65,63}),E::midi(1,mode==0 ? 0u : 1u,{0x90,72,95})};
        const int skip=mode==2 ? 0 : 1;
        CHECK(on.render(a,256,follow+skip,2-skip)==R::ok && off.render(b,256,follow+skip,2-skip)==R::ok);
        CHECK((a.mix!=b.mix)==(mode==3));
    }
    return 0;
}

int glidePresetTests(int rate) {
    using S = instrument::SharedKeys;
    using E = S::Event;
    using R = S::Result;
    using Bank = instrument::PresetBank;
    using B = Bank::Status;
    using Setup = instrument::SharedSetup;
    using Status = Setup::Status;
    using instrument::Portamento;
    Bank bank;
    CHECK(bank.store({0,0},{})==B::ok);
    CHECK(bank.store({0,1},{{},{},Portamento{true,187.5}})==B::ok);
    CHECK(bank.store({0,2},{{},{},Portamento{false,300}})==B::ok);
    CHECK(bank.store({0,1},{{},{},Portamento{true,5001}})==B::invalidPreset);
    CHECK(bank.store({0,1},{{},{},Portamento{false,std::numeric_limits<double>::quiet_NaN()}})==B::invalidPreset);
    CHECK(bank.find({0,1})->portamento->milliseconds==187.5);
    const std::size_t routes[] = {0,0,1};
    S rack, restored;
    CHECK(rack.prepare(rate,routes,3) && rack.setMidiChannels(3,11));
    CHECK(rack.setVibrato(1,6,35) && rack.setPitchBendRange(0,7));
    CHECK(rack.selectProgram(0,bank,{0,1})==R::ok && rack.selectProgram(1,bank,{0,2})==R::ok);
    CHECK(rack.selectProgram(0,bank,{0,0})==R::ok);
    std::string text, saved;
    CHECK(Setup::encode(rack,text)==Status::ok);
    CHECK(text.find("SharedKeys 4\n")==0);
    CHECK(text.find("channels 3 11\nglide on 187.5\nglide off 300\n")!=std::string::npos);
    CHECK(Setup::restore(restored,rate,text)==Status::ok);
    CHECK(Setup::encode(restored,saved)==Status::ok && saved==text);
    S::Block a,b;
    const E notes[] = {E::midi(0,1,{0x93,57,90}), E::midi(75,1,{0x93,69,99}),
                       E::midi(87,1,{0x83,57,0}), E::midi(0,2,{0x9b,36,100})};
    CHECK(rack.render(a,256,notes,4)==R::ok && restored.render(b,256,notes,4)==R::ok);
    CHECK(a.part==b.part);
    const auto prefix = text.substr(0,text.rfind("glide"));
    for (auto suffix : {"","glide off -1","glide on inf","glide maybe 100","glide on 5001"})
        CHECK(Setup::restore(restored,rate,prefix+suffix)==Status::invalidPortamento);
    const E fail[] = {E::select(0,0,{0,2}),E::select(123,0,{0,9})};
    CHECK(restored.renderWithBank(b,256,bank,fail,2)==R::missingProgram);
    CHECK(Setup::encode(restored,saved)==Status::ok && saved==text);
    const E disable = E::midi(0,0,{0xc3,2});
    CHECK(restored.renderWithBank(b,256,bank,&disable,1)==R::ok);
    CHECK(rack.render(a,256)==R::ok && a.part==b.part);
    CHECK(Setup::encode(restored,saved)==Status::ok &&
          saved.find("glide off 300\nglide off 300\n")!=std::string::npos);
    const E next = E::midi(0,1,{0x93,64,95});
    CHECK(restored.render(b,256,&next,1)==R::ok && rack.render(a,256,&next,1)==R::ok);
    CHECK(a.part[0]!=b.part[0] && a.part[1]==b.part[1]);
    restored.reset();
    CHECK(Setup::encode(restored,saved)==Status::ok && saved.find("SharedKeys 3\n")==0);
    CHECK(Setup::restore(rack,rate,saved)==Status::ok);
    CHECK(Setup::encode(rack,text)==Status::ok && text==saved);
    return 0;
}

int vibratoPresetTests(int rate) {
    using S = instrument::SharedKeys;
    using E = S::Event;
    using R = S::Result;
    using Bank = instrument::PresetBank;
    using B = Bank::Status;
    using Setup = instrument::SharedSetup;
    using V = instrument::Vibrato;
    Bank bank;
    CHECK(bank.store({0,0},{})==B::ok);
    CHECK(bank.store({0,1},{{},{},{},V{7.25,80}})==B::ok);
    CHECK(bank.store({0,2},{{},{},{},V{.1,0}})==B::ok);
    CHECK(bank.store({0,3},{{},{},{},V{12,100}})==B::ok);
    for (auto bad : {V{0,30},V{12.1,20},V{5,-1},V{6,101},
                     V{std::numeric_limits<double>::quiet_NaN(),0},
                     V{5,std::numeric_limits<double>::infinity()}})
        CHECK(bank.store({0,1},{{},{},{},bad})==B::invalidPreset);
    CHECK(bank.find({0,1})->vibrato->maxCents==80);
    const std::size_t routes[] = {0,0,1};
    S rack, reference;
    CHECK(rack.prepare(rate,routes,3));
    reference=rack;
    const E start[] = {E::midi(0,1,{0xb0,1,83}),E::midi(0,1,{0x90,69,90}),
                       E::midi(0,2,{0xb1,1,111}),E::midi(0,2,{0x91,45,80})};
    S::Block a,b;
    CHECK(rack.render(a,256,start,4)==R::ok && reference.render(b,256,start,4)==R::ok);
    for (int i=0;i<5;++i) {
        CHECK(rack.render(a,256)==R::ok && reference.render(b,256)==R::ok);
    }
    const E change = E::midi(73,0,{0xc0,1});
    CHECK(rack.renderWithBank(a,256,bank,&change,1)==R::ok);
    CHECK(reference.render(b,73)==R::ok);
    CHECK(std::equal(b.mix.begin(),b.mix.begin()+73,a.mix.begin()));
    CHECK(reference.setVibrato(0,7.25,80) && reference.render(b,183)==R::ok);
    CHECK(std::equal(b.mix.begin(),b.mix.begin()+183,a.mix.begin()+73));
    CHECK(rack.selectProgram(0,bank,{0,0})==R::ok);
    std::string text,saved;
    CHECK(Setup::encode(rack,text)==Setup::Status::ok && text.find("vibrato 7.25 80")!=std::string::npos);
    S restored;
    CHECK(Setup::restore(restored,rate,text)==Setup::Status::ok);
    CHECK(Setup::encode(restored,saved)==Setup::Status::ok && saved==text);
    const E failed[] = {E::select(0,0,{0,2}),E::select(16,0,{0,9})};
    CHECK(rack.renderWithBank(a,256,bank,failed,2)==R::missingProgram);
    for (int i=0;i<15;++i) {
        if (i==5) {
            const E mute=E::select(0,0,{0,2});
            CHECK(rack.renderWithBank(a,256,bank,&mute,1)==R::ok);
            CHECK(reference.setVibrato(0,.1,0));
        } else {
            if (i==10) {
                CHECK(rack.selectProgram(0,bank,{0,3})==R::ok);
                CHECK(reference.setVibrato(0,12,100));
            }
            CHECK(rack.render(a,256)==R::ok);
        }
        CHECK(reference.render(b,256)==R::ok && a.part==b.part);
    }
    return 0;
}

// Two different wheel/preset pairs request the same depth during a ramp.
// Compare with a performance that keeps the original pair until the next CC.
int simultaneousVibratoTests(int rate) {
    using S = instrument::SharedKeys;
    using E = S::Event;
    using Bank = instrument::PresetBank;
    using Byte = std::uint8_t;
    Bank bank;
    CHECK(bank.store({0,1},{{},{},{},instrument::Vibrato{5,100}})==Bank::Status::ok);
    const std::size_t routes[] = {0,0,1};
    constexpr std::size_t end=4099;
    using Sample = std::array<float,6>;
    std::vector<Sample> reference(end);
    for (int mode : {0,1,2,3}) {
        // Reference, program first, wheel first, then a genuinely different target.
        const std::size_t programTrack=mode==2 ? 1 : 0;
        const std::size_t wheelTrack=1-programTrack;
        const Byte wheel=mode==3 ? 25 : 50;
        const E score[] = {
            E::midi(0,1,{0x90,69,100}), E::midi(0,2,{0x91,45,86}),
            E::midi(0,2,{0xb1,10,100}), E::midi(448,0,{0xb0,1,100}),
            E::midi(512,wheelTrack,{0xb0,1,wheel}),
            E::midi(mode==0 ? 2032u : 512u,programTrack,{0xc0,1}),
            E::midi(2032,1,{0xb0,1,127}), E::midi(3072,1,{0x80,69,0})};
        for (std::size_t width : {64,127,512}) {
            S synth;
            CHECK(synth.prepare(rate,routes,3));
            S::StereoBlock out;
            bool different=false;
            for (std::size_t pos=0;pos<end;pos+=width) {
                const auto frames=std::min(width,end-pos);
                E events[std::size(score)];
                std::size_t count=0;
                for (auto e : score) {
                    if (mode==0 && e.frame==512) continue;
                    if (e.frame<pos || e.frame>=pos+frames) continue;
                    e.frame-=pos;
                    events[count++]=e;
                }
                CHECK(synth.renderStereoWithBank(out,frames,bank,events,count)==S::Result::ok);
                for (std::size_t i=0;i<frames;++i) {
                    const Sample sample{out.part[0].left[i],out.part[0].right[i],
                        out.part[1].left[i],out.part[1].right[i],out.mix.left[i],out.mix.right[i]};
                    const auto t=pos+i;
                    if (mode==0 && width==64) reference[t]=sample;
                    if (mode!=3 || t<512) CHECK(sample==reference[t]);
                    else {
                        CHECK(sample[2]==reference[t][2] && sample[3]==reference[t][3]);
                        if (t<2032 && sample[0]!=reference[t][0]) different=true;
                    }
                }
            }
            CHECK(different==(mode==3));
        }
    }
    return 0;
}

int main() {
    for (int rate : {32000,44100,48000,96000,192000}) {
        CHECK(simultaneousVibratoTests(rate) == 0);
        CHECK(vibratoPresetTests(rate) == 0);
        CHECK(vibratoTests(rate) == 0);
        CHECK(rangeTests(rate) == 0);
        CHECK(pitchTests(rate) == 0);
        CHECK(levelTests(rate) == 0);
        CHECK(panTests(rate) == 0);
        CHECK(releaseReuseTests(rate) == 0);
        CHECK(releaseTrackTests(rate) == 0);
        CHECK(combinedTests(rate) == 0);
        CHECK(midiNotes(rate) == 0);
        CHECK(midiTests(rate) == 0);
        CHECK(bankTests(rate) == 0);
        CHECK(glidePresetTests(rate) == 0);
        CHECK(glideTests(rate) == 0);
        CHECK(channelTests(rate) == 0);
        CHECK(pitchSetupTests(rate) == 0);
        CHECK(setupTests(rate) == 0);
        CHECK(sharedTests(rate) == 0);
        instrument::Keys a,b;
        std::vector<float> x(rate), y(rate);
        CHECK(!a.render(x.data(),1) && !a.prepare(0));
        CHECK(a.prepare(rate) && b.prepare(rate));
        CHECK(!a.start(16,69,1,1) && !a.start(0,128,1,1));
        CHECK(!a.start(0,69,1,std::numeric_limits<double>::quiet_NaN()));
        CHECK(a.start(0,69,1,1) && b.start(0,69,1,1));
        CHECK(!a.start(0,67,1,1) && !a.prepare(999));
        CHECK(a.render(x.data(),rate));
        for (int n=0; n<rate; n+=127)
            CHECK(b.render(y.data()+n,std::min(127,rate-n)));
        CHECK(x == y);
        const auto early = amplitude(x,rate,880,rate/100);
        const auto late = amplitude(x,rate,880,rate*8/10);
        CHECK(amplitude(x,rate,440,rate/100) > .15);
        CHECK(early > .06 && late < early * .2);
        b.reset();
        CHECK(b.start(0,69,.5,1) && b.render(y.data(),rate));
        CHECK(std::abs(amplitude(y,rate,880,rate/100)/early - .25) < .002);
        CHECK(a.stop(0) && a.render(x.data(),rate) && x.back() == 0);
        for (int i=0;i<16;++i) CHECK(a.start(i,127,1,1));
        CHECK(a.render(x.data(),rate));
        CHECK(amplitude(x,rate,12544,rate/100) > 2);
        if (rate == 32000) CHECK(amplitude(x,rate,6912,rate/100) < .002);
        a.reset();
        CHECK(a.render(x.data(),rate) && std::all_of(x.begin(),x.end(),[](float s){return s==0;}));
        // Match pedal articulations against explicit manual key durations.
        a.reset();
        b.reset();
        CHECK(!a.noteOn(1, -1, 1, 1) && !a.noteOff(1));
        CHECK(a.noteOn(1,69,1,1) && b.start(0,69,1,1));
        CHECK(!a.noteOn(1,60,1,1));
        a.setSustain(true);
        CHECK(a.noteOff(1) && !a.noteOff(1));
        CHECK(a.render(x.data(),rate) && b.render(y.data(),rate) && x == y);
        CHECK(a.noteOn(1,69,.5,1) && b.start(1,69,.5,1));
        a.setSustain(false);
        CHECK(b.stop(0));
        CHECK(a.render(x.data(),rate) && b.render(y.data(),rate) && x == y);
        CHECK(a.noteOff(1) && b.stop(1));
        a.setSustain(true); // Does not recapture a release in progress.
        CHECK(a.render(x.data(),rate) && b.render(y.data(),rate) && x == y);
        a.reset();
        for (unsigned id=0; id<16; ++id) CHECK(a.noteOn(id,60,1,1));
        CHECK(!a.noteOn(16,61,1,1));
        CHECK(a.noteOff(5) && !a.noteOn(16,61,1,1));
        CHECK(a.render(x.data(),rate) && a.noteOn(16,61,1,1));
        CHECK(!a.noteOn(17,61,1,1));
        a.setSustain(true);
        CHECK(a.noteOff(16) && a.render(x.data(),rate) && !a.noteOn(17,61,1,1));
        a.setSustain(false);
        CHECK(a.render(x.data(),rate) && a.noteOn(17,61,1,1));
        a.setSustain(true);
        CHECK(a.prepare(rate) && a.noteOn(0,69,1,1) && a.noteOff(0));
        CHECK(a.render(x.data(),rate) && x.back() == 0);
        // Compare linear segments with their analytic values at every frame.
        instrument::detail::Envelope env;
        const int n = rate / 100;
        const instrument::Adsr shape{20, 10, .4, 10};
        const auto near = [](double u, double v) { return std::abs(u-v) < 1e-9; };
        env.start(rate, shape);
        for (int i=0; i<2*n; ++i) CHECK(near(env.next(), double(i)/(2*n)));
        for (int i=0; i<n; ++i) CHECK(near(env.next(), 1-.6*i/n));
        CHECK(near(env.next(), .4));
        for (int gate : {n, 2*n+n/2, 4*n}) {
            env.start(rate, shape);
            for (int i=0; i<gate; ++i) env.next();
            const double level = gate == n ? .5 : gate == 4*n ? .4 : 1-.6*(gate-2*n)/n;
            env.release();
            for (int i=0; i<n; ++i) CHECK(near(env.next(),level*(1-double(i)/n)));
            CHECK(env.done() && env.next() == 0);
        }
        a.reset();
        b.reset();
        CHECK(a.setAdsr(shape) && b.setAdsr(shape));
        CHECK(!a.setAdsr({-1,0,1,0}) && !a.setAdsr({0,30001,1,0}));
        CHECK(!a.setAdsr({0,0,1.1,0}) && !a.setAdsr({0,0,1,std::numeric_limits<double>::infinity()}));
        CHECK(a.noteOn(1,69,1,1) && b.start(0,69,1,1));
        a.setSustain(true);
        CHECK(a.noteOff(1));
        a.useDefaultEnvelope();
        CHECK(a.render(x.data(),n));
        CHECK(b.render(y.data(),n/2) && b.render(y.data()+n/2,n-n/2));
        CHECK(std::abs(x[n/2]) > .01);
        a.setSustain(false);
        CHECK(b.stop(0));
        CHECK(a.render(x.data()+n,n-1) && !a.start(0,69,1,1));
        CHECK(a.render(x.data()+2*n-1,1) && b.render(y.data()+n,n));
        CHECK(std::equal(x.begin(),x.begin()+2*n,y.begin()));
        CHECK(a.start(0,69,1,1) && a.stop(0) && !a.start(0,69,1,1));
        a.reset();
        CHECK(a.setAdsr({0,0,1,0}) && a.start(0,69,1,1));
        CHECK(a.render(x.data(),n) && std::abs(x[1]) > .001);
        CHECK(a.stop(0) && a.start(0,69,1,1));
        a.reset();
        CHECK(a.setAdsr({0,10,0,10}) && a.start(0,69,1,1));
        CHECK(a.render(x.data(),n) && a.start(0,69,1,1));
        a.useDefaultEnvelope();
        b.useDefaultEnvelope();
        using Mode = instrument::FilterMode;
        for (auto mode : {Mode::lowPass, Mode::bandPass, Mode::highPass}) {
            instrument::detail::PartFilter f;
            for (int hz : {100,1000,10000}) {
                CHECK(f.configure(rate,{mode,1000}));
                for (int i=0; i<rate/5; ++i)
                    x[i] = static_cast<float>(f.process(std::sin(6.283185307179586*i*hz/rate)));
                const double gain = amplitude(x,rate,hz,rate/10);
                if (hz == 1000) {
                    const double target = mode == Mode::bandPass ? 1 : std::sqrt(.5);
                    CHECK(std::abs(gain-target) < 1e-5);
                    std::cout << " " << gain;
                } else if (mode == Mode::bandPass) CHECK(gain < .15);
                else if ((hz == 100) == (mode == Mode::lowPass)) CHECK(gain > .999);
                else CHECK(gain < .011);
            }
            for (double freq : {20., rate*.45}) {
                CHECK(f.configure(rate,{mode,freq,12}));
                for (int i=0; i<rate; ++i) {
                    const double z = f.process(i == 0 ? 1. : 0.);
                    CHECK(std::isfinite(z) && std::abs(z) < 3);
                }
            }
        }
        instrument::Keys p,r;
        CHECK(!p.setFilter({Mode::lowPass,500}));
        for (auto* voice : {&p,&r}) {
            CHECK(voice->prepare(rate) && voice->setFilter({Mode::lowPass,500}));
            CHECK(voice->noteOn(3,69,1,1));
        }
        CHECK(p.render(x.data(),127));
        CHECK(!p.setFilter({Mode::highPass,rate*.46}));
        CHECK(!p.setFilter({Mode::bandPass,500,0}));
        CHECK(!p.setFilter({Mode::lowPass,std::numeric_limits<double>::quiet_NaN()}));
        CHECK(p.render(x.data()+127,rate-127) && r.render(y.data(),rate));
        CHECK(x == y && amplitude(x,rate,880,rate/100) < early*.4);
        p.reset();
        CHECK(p.render(x.data(),rate) && std::all_of(x.begin(),x.end(),[](float s){return s==0;}));
        CHECK(p.setFilter({}) && p.noteOn(3,69,1,1));
        CHECK(p.render(x.data(),rate) && amplitude(x,rate,880,rate/100) == early);
        CHECK(p.prepare(96000) && p.setFilter({Mode::highPass,20000}));
        CHECK(p.noteOn(3,69,1,1) && !p.prepare(32000) && p.noteOff(3));
        std::cout << " gains | ";
        std::cout << rate << " Hz OK, H2 early=" << early << " late=" << late << '\n';
    }
}
