#include "shared_setup.hpp"
#include <fstream>
#include <iostream>
#include <iterator>
#include <vector>
#include <algorithm>
#include <cstdint>

int writeWave(const char* path, const std::vector<float>& audio, unsigned channels = 1) {
    if ((channels != 1 && channels != 2) || audio.size()%channels) return 7;
    constexpr int rate = 48000;
    double peak = 0, energy = 0;
    for (double x : audio) {
        if (!std::isfinite(x)) return 8;
        peak = std::max(peak, std::abs(x));
        energy += x*x;
    }
    if (peak > 1 || peak < .01) return 9;
    std::ofstream wav(path, std::ios::binary);
    auto put = [&](std::uint32_t x, int bytes = 4) {
        while (bytes--) { wav.put(static_cast<char>(x & 255)); x >>= 8; }
    };
    const auto size = static_cast<std::uint32_t>(audio.size()*2);
    wav << "RIFF"; put(36 + size); wav << "WAVEfmt "; put(16);
    put(1,2); put(channels,2); put(rate); put(rate*2*channels); put(2*channels,2); put(16,2);
    wav << "data"; put(size);
    for (double x : audio) put(static_cast<std::uint16_t>(std::lround(x * 32767)), 2);
    wav.close();
    std::cout << path << " peak=" << peak << " rms=" << std::sqrt(energy/audio.size()) << '\n';
    return wav ? 0 : 10;
}

int play(const char* path, bool pedal, const instrument::Adsr* shape = nullptr,
         instrument::FilterSettings filter = {}) {
    constexpr int rate = 48000, beat = rate / 2;
    std::vector<float> audio(20 * beat);
    instrument::Keys synth;
    if (!synth.prepare(rate) || (shape && !synth.setAdsr(*shape))) return 1;
    if (!synth.setFilter(filter)) return 11;
    const int chords[][4] = {{48,55,64,71},{45,52,60,67},{41,48,57,64},{43,50,59,65}};
    const int lead[] = {76,79,83,81, 76,72,71,67, 69,72,76,79, 74,71,67,72};
    for (int i = 0; i < 16; ++i) {
        if (pedal && i % 4 == 0) synth.setSustain(true);
        if (i % 4 == 0)
            for (int k = 0; k < 4; ++k)
                if (!synth.noteOn(k, chords[i/4][k], .48, .65)) return 2;
        constexpr int melody = 4;
        if (!synth.noteOn(melody, lead[i], .86 - .08 * (i % 4), .95)) return 3;
        auto* p = audio.data() + i * beat;
        if (!synth.render(p, 18000) || !synth.noteOff(melody)) return 4;
        if (i % 4 == 2)
            for (int k = 0; k < 4; ++k)
                if (!synth.noteOff(k)) return 5;
        if (!synth.render(p + 18000, beat - 18000)) return 6;
        if (pedal && i % 4 == 3) synth.setSustain(false);
    }
    if (!synth.render(audio.data() + 16 * beat, 4 * beat)) return 7;
    return writeWave(path,audio);
}
bool loadSetup(instrument::SharedKeys& rack, const char* path) {
    using Setup = instrument::SharedSetup;
    std::ifstream input(path,std::ios::binary);
    if (!input) return false;
    std::array<char,Setup::maxBytes+1> bytes;
    input.read(bytes.data(),static_cast<std::streamsize>(bytes.size()));
    if (!input.eof() || input.bad()) return false;
    const std::string_view text(bytes.data(),static_cast<std::size_t>(input.gcount()));
    return Setup::restore(rack,48000,text) == Setup::Status::ok;
}

int ensemble() {
    using S = instrument::SharedKeys;
    using A = S::Action;
    S rack;
    const std::size_t route[] = {0,0,1};
    if (!rack.prepare(48000,route,3) || !rack.setAdsr(1,{4,160,.55,90}) ||
        !rack.setFilter(1,{instrument::FilterMode::lowPass,340,.85})) return 12;
    using Setup = instrument::SharedSetup;
    std::string text;
    if (Setup::encode(rack,text) != Setup::Status::ok) return 15;
    constexpr auto path = "ensemble.generated.setup";
    std::ofstream file(path,std::ios::binary);
    file << text;
    file.close();
    S restored, alternate;
    if (!file || !loadSetup(restored,path) || !loadSetup(alternate,"soft-keys.setup")) return 16;
    S::Block replay, soft, changed;
    S switched = rack, midi = rack, duet = rack;
    S::Block viaMidi, duetBlock;
    using Bank = instrument::PresetBank;
    using Mode = instrument::FilterMode;
    using instrument::Adsr;
    Bank bank;
    if (bank.store({0,0},{}) != Bank::Status::ok ||
        bank.store({0,1},{Adsr{2,110,.12,60},{Mode::highPass,360,.8}}) != Bank::Status::ok ||
        bank.store({1,0},{Adsr{190,260,.78,310},{Mode::lowPass,950,.75}}) != Bank::Status::ok ||
        bank.store({1,1},{Adsr{6,230,.48,190},{Mode::bandPass,1100,1.1}}) != Bank::Status::ok)
        return 19;
    if (bank.store({128,7},{Adsr{2,85,.16,65},{Mode::lowPass,660,.9}}) != Bank::Status::ok)
        return 22;
    const int chords[][3] = {{52,55,59},{48,52,55},{48,53,57},{50,55,59}};
    const int roots[] = {36,33,29,31};
    const int lead[] = {76,79,83,81, 76,72,71,67, 69,72,76,79, 74,71,67,72};
    constexpr std::size_t beat = 24000, frames = beat*20;
    std::vector<S::Event> score;
    for (int i=0; i<16; ++i) {
        const auto t = i*beat;
        if (i%4 == 0) {
            score.push_back({t,0,A::pedalDown});
            for (std::uint16_t k=0; k<3; ++k) {
                score.push_back({t,1,A::on,k,chords[i/4][k],.46,.65});
                score.push_back({t+beat*2,1,A::off,k});
            }
            score.push_back({t+beat*4-2400,0,A::pedalUp});
        }
        score.push_back({t,0,A::on,0,lead[i],.76,.9});
        score.push_back({t+16000,0,A::off,0});
        score.push_back({t,2,A::on,0,roots[i/4]+(i%2 ? 7 : 0),.88,.85});
        score.push_back({t+18000,2,A::off,0});
    }
    std::vector<float> mix(frames), keys(frames), bass(frames), variation(frames), programs(frames), midiMix(frames);
    S::Block block;
    for (std::size_t t=0; t<frames; t+=S::maxFrames) {
        const auto n = std::min(S::maxFrames,frames-t);
        std::array<S::Event,S::maxEvents> events;
        std::size_t count = 0;
        for (auto e : score) {
            if (e.frame < t || e.frame >= t+n) continue;
            if (count == events.size()) return 13;
            e.frame -= t;
            events[count++] = e;
        }
        if (rack.render(block,n,events.data(),count) != S::Result::ok) return 14;
        if (restored.render(replay,n,events.data(),count) != S::Result::ok ||
            replay.mix != block.mix || replay.part != block.part) return 17;
        if (alternate.render(soft,n,events.data(),count) != S::Result::ok) return 18;
        auto messages = events;
        auto midiCount = count;
        // Prepend selection so that the first note of the bar uses the new preset.
        for (int bar=0; bar<4; ++bar) {
            const auto start = bar*beat*4;
            if (start < t || start >= t+n) continue;
            if (count == events.size()) return 20;
            std::move_backward(events.begin(),events.begin()+count,events.begin()+count+1);
            events[0] = S::Event::select(start-t,0,{bar/2,bar%2});
            if (midiCount+3 > messages.size()) return 23;
            std::move_backward(messages.begin(),messages.begin()+midiCount,messages.begin()+midiCount+3);
            messages[0] = S::Event::midi(start-t,0,{0xb0,0,0});
            messages[1] = S::Event::midi(start-t,0,{0xb0,32,static_cast<std::uint8_t>(bar/2)});
            messages[2] = S::Event::midi(start-t,0,{0xc0,static_cast<std::uint8_t>(bar%2)});
            midiCount += 3;
            ++count;
        }
        if (switched.renderWithBank(changed,n,bank,events.data(),count) != S::Result::ok ||
            changed.part[1] != block.part[1]) return 21;
        if (midi.renderWithBank(viaMidi,n,bank,messages.data(),midiCount) != S::Result::ok ||
            viaMidi.part != changed.part || viaMidi.mix != changed.mix) return 24;
        // Latch a bass bank at 2 s and activate it two seconds later.
        for (const auto change : {beat*4,beat*8}) {
            if (change < t || change >= t+n) continue;
            if (midiCount == messages.size()) return 25;
            std::move_backward(messages.begin(),messages.begin()+midiCount,messages.begin()+midiCount+1);
            messages[0] = change == beat*4 ? S::Event::midi(change-t,2,{0xb1,0,1})
                                          : S::Event::midi(change-t,2,{0xc1,7});
            ++midiCount;
        }
        if (duet.renderWithBank(duetBlock,n,bank,messages.data(),midiCount) != S::Result::ok ||
            duetBlock.part[0] != changed.part[0]) return 26;
        std::copy_n(duetBlock.mix.data(),n,midiMix.data()+t);
        std::copy_n(changed.mix.data(),n,programs.data()+t);
        std::copy_n(soft.mix.data(),n,variation.data()+t);
        std::copy_n(replay.mix.data(),n,mix.data()+t);
        std::copy_n(replay.part[0].data(),n,keys.data()+t);
        std::copy_n(replay.part[1].data(),n,bass.data()+t);
    }
    std::cout << "Setup replay matched both parts and mix for " << frames << " frames\n";
    const auto split = programs.begin()+beat*8;
    if (!std::equal(programs.begin(),split,midiMix.begin()) ||
        std::equal(split,programs.end(),midiMix.begin()+beat*8)) return 27;
    std::cout << "MIDI matched direct selection; bass changed only after Program Change\n";
    if (int error = writeWave("midi-duet.wav",midiMix)) return error;
    if (int error = writeWave("programs.wav",programs)) return error;
    if (int error = writeWave("soft-ensemble.wav",variation)) return error;
    if (int error = writeWave("ensemble.wav",mix)) return error;
    if (int error = writeWave("piano-part.wav",keys)) return error;
    return writeWave("bass-part.wav",bass);
}
int channelReplay(instrument::SharedKeys source,
                  const std::vector<instrument::SharedKeys::Event>& score,
                  std::size_t frames) {
    using S = instrument::SharedKeys;
    using E = S::Event;
    using Setup = instrument::SharedSetup;
    if (!source.setMidiChannels(3,11)) return 50;
    std::string text;
    if (Setup::encode(source,text) != Setup::Status::ok) return 51;
    constexpr auto path = "channels.generated.setup";
    std::ofstream file(path,std::ios::binary);
    file << text;
    file.close();
    S restored;
    if (!file || !loadSetup(restored,path)) return 52;

    // Re-address the demo's channel messages from the restored track map.
    auto messages = score;
    messages.push_back(E::midi(0,0,{0xb0,10,25}));
    messages.push_back(E::midi(0,2,{0xb1,10,95}));
    for (auto& e : messages) {
        const auto channel = restored.midiChannelForTrack(e.track);
        if (!channel) return 53;
        e.bytes[0] = static_cast<std::uint8_t>((e.bytes[0] & 0xf0) | *channel);
    }
    std::vector<float> stereo(2*frames);
    S::StereoBlock original,replay;
    auto same = [](const S::StereoBus& a, const S::StereoBus& b) {
        return a.left == b.left && a.right == b.right;
    };
    for (std::size_t t=0; t<frames; t+=S::maxFrames) {
        const auto n = std::min(S::maxFrames,frames-t);
        std::array<E,S::maxEvents> events;
        std::size_t count=0;
        for (auto e : messages) {
            if (e.frame < t || e.frame >= t+n) continue;
            if (count == events.size()) return 54;
            e.frame -= t;
            events[count++] = e;
        }
        if (source.renderStereo(original,n,events.data(),count) != S::Result::ok ||
            restored.renderStereo(replay,n,events.data(),count) != S::Result::ok ||
            !same(original.mix,replay.mix) || !same(original.part[0],replay.part[0]) ||
            !same(original.part[1],replay.part[1])) return 55;
        for (std::size_t i=0; i<n; ++i) {
            stereo[2*(t+i)] = replay.mix.left[i];
            stereo[2*(t+i)+1] = replay.mix.right[i];
        }
    }
    std::cout << "Channel replay matched stereo mix and parts for " << frames << " frames\n";
    return writeWave("channels-recalled.wav",stereo,2);
}

int midiPerformance() {
    using S = instrument::SharedKeys;
    using E = S::Event;
    using Byte = std::uint8_t;
    const std::size_t routes[] = {0,0,1};
    S wet;
    if (!wet.prepare(48000,routes,3) || !wet.setAdsr(0,{4,230,.76,200}) ||
        !wet.setAdsr(1,{5,140,.6,85}) ||
        !wet.setFilter(1,{instrument::FilterMode::lowPass,420,.8})) return 28;
    S dry = wet, expressive = wet;
    std::vector<E> score;
    const Byte chord[][4] = {{50,57,60,65},{43,55,59,64},{48,55,59,64},{45,52,55,60}};
    const Byte melody[] = {69,72,76,72,69,65, 67,71,74,76,74,71,
                           67,71,72,76,79,76, 72,71,69,64,67,69};
    const Byte dynamics[] = {99,57,83,66,94,51};
    constexpr std::size_t step = 16000, frames = 480000;
    for (std::size_t i=0; i<24; ++i) {
        const auto t = i*step;
        const auto& notes = chord[i/6];
        if (i%6 == 0) {
            score.push_back(E::midi(t,0,{0xb0,64,127}));
            score.push_back(E::midi(t+6*step-4800,0,{0xb0,64,0}));
        }
        if (i%3 == 0) {
            score.push_back(E::midi(t,2,{0x91,static_cast<Byte>(notes[0]-12),91}));
            score.push_back(E::midi(t+33000,2,{0x81,static_cast<Byte>(notes[0]-12),0}));
        }
        const auto left = notes[1+i%3];
        score.push_back(E::midi(t,1,{0x90,left,56}));
        score.push_back(E::midi(t+7200,1,{0x90,left,0}));
        score.push_back(E::midi(t,0,{0x90,melody[i],dynamics[i%6]}));
        score.push_back(E::midi(t+10500,0,{0x80,melody[i],64}));
    }
    if (int error = channelReplay(wet,score,frames)) return error;
    std::vector<float> pedal(frames), plain(frames), shaped(frames);
    S::Block c;
    S::CombinedBlock both;
    const auto& a = both.mono;
    const auto& stereo = both.stereo;
    std::vector<float> interleaved(2*frames);
    S::Block b;
    bool different = false;
    for (std::size_t t=0; t<frames; t+=S::maxFrames) {
        const auto n = std::min(S::maxFrames,frames-t);
        std::array<E,S::maxEvents> withPedal, withoutPedal;
        std::size_t na=0, nb=0;
        for (auto e : score) {
            if (e.frame < t || e.frame >= t+n) continue;
            if (na == withPedal.size()) return 29;
            e.frame -= t;
            withPedal[na++] = e;
            if (e.bytes[0] != 0xb0) withoutPedal[nb++] = e;
        }
        if (dry.render(b,n,withoutPedal.data(),nb) != S::Result::ok) return 30;
        // Hold left, sweep right over four seconds, then return to center.
        auto panEvents = withPedal;
        auto np = na;
        auto panAt = [&](std::size_t frame, Byte value) {
            if (frame < t || frame >= t+n) return true;
            if (np == panEvents.size()) return false;
            panEvents[np++] = E::midi(frame-t,0,{0xb0,10,value});
            return true;
        };
        if (!panAt(0,0) || !panAt(336000,64)) return 34;
        for (std::size_t j=1; j<=127; ++j)
            if (!panAt(96000+192000*j/127,static_cast<Byte>(j))) return 34;
        if (wet.renderCombined(both,n,panEvents.data(),np) != S::Result::ok ||
            a.part[1] != b.part[1]) return 35;
        for (std::size_t i=0; i<n; ++i) {
            const float bass = static_cast<float>(a.part[1][i]*std::sqrt(.5));
            if (stereo.part[1].left[i] != bass || stereo.part[1].right[i] != bass) return 36;
            interleaved[2*(t+i)] = stereo.mix.left[i];
            interleaved[2*(t+i)+1] = stereo.mix.right[i];
        }
        // Four seconds of crescendo, then four of diminuendo. Bass stays fixed.
        if (na == withPedal.size()) return 32;
        if (t == 0) withPedal[na++] = E::midi(0,0,{0xb0,7,112});
        constexpr std::size_t interval = 960;
        for (auto f=((t+interval-1)/interval)*interval; f<t+n && f<=384000; f+=interval) {
            const auto distance = f < 192000 ? f : 384000-f;
            const auto value = static_cast<Byte>(20+107*distance/192000);
            if (na == withPedal.size()) return 32;
            withPedal[na++] = E::midi(f-t,1,{0xb0,11,value});
        }
        if (expressive.render(c,n,withPedal.data(),na) != S::Result::ok ||
            a.part[1] != c.part[1]) return 33;
        std::copy_n(c.mix.data(),n,shaped.data()+t);
        different |= a.part[0] != b.part[0];
        std::copy_n(a.mix.data(),n,pedal.data()+t);
        std::copy_n(b.mix.data(),n,plain.data()+t);
    }
    if (!different) return 31;
    if (int error = writeWave("midi-pan.wav",interleaved,2)) return error;
    if (int error = writeWave("midi-expression.wav",shaped)) return error;
    if (int error = writeWave("midi-pedal.wav",pedal)) return error;
    return writeWave("midi-dry.wav",plain);
}

int pitchPerformance() {
    using S = instrument::SharedKeys;
    using E = S::Event;
    using Byte = std::uint8_t;
    const std::size_t routes[] = {0,0,1};
    S bent;
    if (!bent.prepare(48000,routes,3) || !bent.setAdsr(0,{12,180,.8,150}) ||
        !bent.setFilter(1,{instrument::FilterMode::lowPass,320,.8})) return 37;
    S straight = bent, vibrato = bent, combined = bent;
    if (!vibrato.setVibrato(0,5.5,55) || !combined.setVibrato(0,5.5,55)) return 41;
    constexpr std::size_t beat=24000, frames=20*beat;
    S ranged = combined, custom = combined, recalled;
    if (!custom.setPitchBendRange(0,3,50) || !custom.setVibrato(0,6.25,35)) return 45;
    using Setup = instrument::SharedSetup;
    std::string snapshot;
    if (Setup::encode(custom,snapshot) != Setup::Status::ok) return 46;
    constexpr auto pitchPath = "pitch.generated.setup";
    std::ofstream file(pitchPath,std::ios::binary);
    file << snapshot;
    file.close();
    if (!file || !loadSetup(recalled,pitchPath)) return 47;
    std::vector<E> notes, bends, wheel, ranges;
    const Byte lead[] = {69,72,76,74, 72,69,67,69};
    const Byte roots[] = {38,41,36,33};
    for (std::size_t i=0; i<8; ++i) {
        const auto t = 2*i*beat;
        const auto root = roots[i/2];
        if (i%2 == 0) {
            constexpr Byte widths[] = {2,5,7,12};
            ranges.push_back(E::midi(t,0,{0xb0,101,0}));
            ranges.push_back(E::midi(t,0,{0xb0,100,0}));
            ranges.push_back(E::midi(t,0,{0xb0,6,widths[i/2]}));
            ranges.push_back(E::midi(t,0,{0xb0,38,0}));
            ranges.push_back(E::midi(t,0,{0xb0,101,127}));
            ranges.push_back(E::midi(t,0,{0xb0,100,127}));
        }
        notes.push_back(E::midi(t,1,{0x90,lead[i],104}));
        notes.push_back(E::midi(t+40000,1,{0x80,lead[i],0}));
        notes.push_back(E::midi(t,2,{0x91,root,90}));
        notes.push_back(E::midi(t+37000,2,{0x81,root,0}));
        wheel.push_back(E::midi(t,0,{0xb0,1,0}));
        for (int j=1; j<=30; ++j)
            wheel.push_back(E::midi(t+9600+480*j,0,{0xb0,1,static_cast<Byte>(j*4)}));
        // Track 0 controls the lead on track 1. Sweep up or down and return.
        const int excursion = i%2 ? -8192 : 8191;
        for (int j=0; j<=100; ++j) {
            const int value = 8192+excursion*std::min(j,100-j)/50;
            bends.push_back(E::midi(t+9600+240*j,0,
                {0xe0,static_cast<Byte>(value&127),static_cast<Byte>(value>>7)}));
        }
    }
    std::vector<float> dry(frames), slide(frames), shake(frames), both(frames);
    S::Block c,d,wide,original,replay;
    std::vector<float> recalledAudio(frames);
    std::vector<float> rangeAudio(frames);
    S::Block a,b;
    bool changed = false;
    for (std::size_t t=0; t<frames; t+=S::maxFrames) {
        const auto n = std::min(S::maxFrames,frames-t);
        std::array<E,S::maxEvents> events;
        std::size_t count=0;
        auto collect = [&](const std::vector<E>& source) {
            for (auto e : source) {
                if (e.frame < t || e.frame >= t+n) continue;
                if (count == events.size()) return false;
                e.frame -= t;
                events[count++] = e;
            }
            return true;
        };
        if (!collect(notes) || straight.render(a,n,events.data(),count) != S::Result::ok ||
            !collect(bends) || bent.render(b,n,events.data(),count) != S::Result::ok) return 38;
        if (a.part[1] != b.part[1]) return 39;
        count = 0;
        if (!collect(notes) || !collect(wheel) ||
            vibrato.render(c,n,events.data(),count) != S::Result::ok ||
            !collect(bends) || combined.render(d,n,events.data(),count) != S::Result::ok ||
            c.part[1] != a.part[1] || d.part[1] != a.part[1]) return 42;
        if (custom.render(original,n,events.data(),count) != S::Result::ok ||
            recalled.render(replay,n,events.data(),count) != S::Result::ok ||
            original.part != replay.part || original.mix != replay.mix) return 48;
        std::copy_n(replay.mix.data(),n,recalledAudio.data()+t);
        if (!collect(ranges) || ranged.render(wide,n,events.data(),count) != S::Result::ok ||
            wide.part[1] != a.part[1]) return 43;
        std::copy_n(wide.mix.data(),n,rangeAudio.data()+t);
        std::copy_n(c.mix.data(),n,shake.data()+t);
        std::copy_n(d.mix.data(),n,both.data()+t);
        changed |= a.part[0] != b.part[0];
        std::copy_n(a.mix.data(),n,dry.data()+t);
        std::copy_n(b.mix.data(),n,slide.data()+t);
    }
    if (!changed) return 40;
    if (!std::equal(both.begin(),both.begin()+2*beat,rangeAudio.begin()) || rangeAudio == both) return 44;
    if (recalledAudio == both) return 49;
    std::cout << "Pitch setup replay matched " << frames << " frames on both parts and mix\n";
    if (int error = writeWave("pitch-recalled.wav",recalledAudio)) return error;
    if (int error = writeWave("bend-range.wav",rangeAudio)) return error;
    if (int error = writeWave("vibrato.wav",shake)) return error;
    if (int error = writeWave("bend-vibrato.wav",both)) return error;
    if (int error = writeWave("pitch-straight.wav",dry)) return error;
    return writeWave("pitch-bend.wav",slide);
}

int glidePerformance() {
    using S = instrument::SharedKeys;
    using E = S::Event;
    using Byte = std::uint8_t;
    const std::size_t routes[] = {0,0,1};
    S plain;
    if (!plain.prepare(48000,routes,3) || !plain.setAdsr(0,{8,180,.8,65}) ||
        !plain.setAdsr(1,{5,160,.55,100}) ||
        !plain.setFilter(1,{instrument::FilterMode::lowPass,400,.8})) return 56;
    S glide = plain, switched = plain;
    using Bank = instrument::PresetBank;
    using Setup = instrument::SharedSetup;
    Bank bank;
    for (Byte i=0; i<3; ++i) {
        const instrument::Portamento setting{i!=0,i==2 ? 300. : 120.};
        if (bank.store({0,i},{instrument::Adsr{8,180,.8,65},{},setting})!=Bank::Status::ok) return 62;
    }

    S::Block changed;
    constexpr std::size_t beat=24000, frames=480000;
    const Byte melody[] = {57,64,69,67, 65,69,72,76, 74,69,65,62, 64,71,68,69};
    const Byte bass[] = {33,29,38,40};
    std::vector<E> score;
    for (std::size_t i=0; i<16; ++i) {
        const auto t=i*beat;
        score.push_back(E::midi(t,1,{0x90,melody[i],94}));
        // Overlap by 15 ms inside each phrase. Leave a gap between phrases.
        const auto stop=t+beat;
        score.push_back(E::midi(i%4==3 ? stop-4800 : stop+720,1,{0x80,melody[i],0}));
        if (i%2==0) {
            score.push_back(E::midi(t,2,{0x91,bass[i/4],86}));
            score.push_back(E::midi(t+36000,2,{0x81,bass[i/4],0}));
        }
    }
    std::vector<float> a(frames),b(frames),selected(frames);
    S::Block dry,wet;
    for (std::size_t pos=0; pos<frames; pos+=S::maxFrames) {
        const auto n=std::min(S::maxFrames,frames-pos);
        std::array<E,S::maxEvents> events;
        std::size_t count=0;
        for (auto e : score) {
            if (e.frame < pos || e.frame >= pos+n) continue;
            if (count == events.size()) return 57;
            e.frame -= pos;
            events[count++] = e;
        }
        if (plain.render(dry,n,events.data(),count)!=S::Result::ok) return 58;
        if (count+2 > events.size()) return 59;
        const auto originalCount=count;
        for (std::size_t bar=0; bar<4; ++bar) {
            const auto start=bar*beat*4;
            if (start<pos || start>=pos+n) continue;
            events[count++]=E::midi(start-pos,0,{0xc0,static_cast<Byte>(bar%3)});
        }
        if (switched.renderWithBank(changed,n,bank,events.data(),count)!=S::Result::ok ||
            changed.part[1]!=dry.part[1]) return 63;
        if (pos<=8*beat && 8*beat<pos+n) {
            std::string text;
            if (Setup::encode(switched,text)!=Setup::Status::ok) return 64;
            std::ofstream file("glide.generated.setup",std::ios::binary);
            file << text;
            file.close();
            if (!file) return 65;
        }
        std::copy_n(changed.mix.data(),n,selected.data()+pos);
        count=originalCount;
        if (pos==0) {
            events[count++] = E::midi(0,0,{0xb0,5,12});
            events[count++] = E::midi(0,0,{0xb0,65,127});
        }
        if (pos<=8*beat && 8*beat<pos+n)
            events[count++] = E::midi(8*beat-pos,0,{0xb0,5,30});
        if (glide.render(wet,n,events.data(),count)!=S::Result::ok ||
            dry.part[1]!=wet.part[1]) return 60;
        std::copy_n(dry.mix.data(),n,a.data()+pos);
        std::copy_n(wet.mix.data(),n,b.data()+pos);
    }
    if (!std::equal(a.begin(),a.begin()+beat,b.begin()) || a==b) return 61;
    for (std::size_t i=0; i<frames; ++i) {
        const auto& expected = i<4*beat || i>=12*beat ? a : b;
        if (selected[i]!=expected[i]) return 66;
    }
    if (int error = writeWave("glide-presets.wav",selected)) return error;
    if (int error = writeWave("legato.wav",a)) return error;
    return writeWave("portamento.wav",b);
}

int vibratoPresets() {
    using S = instrument::SharedKeys;
    using E = S::Event;
    using Bank = instrument::PresetBank;
    const std::size_t routes[] = {0,0,1};
    S rack;
    if (!rack.prepare(48000,routes,3)) return 67;
    const instrument::Adsr shape{8,180,.75,120};
    if (!rack.setAdsr(0,shape)) return 68;
    S direct=rack, dry=rack;
    Bank bank;
    const instrument::Vibrato settings[] = {{5,0},{4,25},{7,75},{5,0}};
    for (std::uint8_t i=0;i<4;++i)
        if (bank.store({0,i},{shape,{},{},settings[i]})!=Bank::Status::ok) return 68;
    std::vector<float> audio;
    S::Block a,b,c;
    for (std::uint8_t i=0;i<4;++i) {
        bool changed=false;
        for (int pos=0;pos<96000;pos+=480) {
            E events[4];
            std::size_t count=0;
            if (!pos) {
                events[count++]=E::midi(0,1,{0x90,69,96});
                events[count++]=E::midi(0,2,{0x91,45,65});
            } else if (pos==76800) {
                events[count++]=E::midi(0,1,{0x80,69,0});
                events[count++]=E::midi(0,2,{0x81,45,0});
            }
            if (dry.render(c,480,events,count)!=S::Result::ok) return 69;
            if (!i && !pos) events[count++]=E::midi(0,1,{0xb0,1,127});
            // Let the depth ramp settle during the gap before the next attack.
            const bool advance=pos==91200 && i<3;
            const bool select=advance || (!i && !pos);
            const auto program=static_cast<std::uint8_t>(advance ? i+1 : i);
            const auto v=settings[program];
            if (select && !direct.setVibrato(0,v.hz,v.maxCents)) return 68;
            if (direct.render(b,480,events,count)!=S::Result::ok) return 69;
            if (select) events[count++]=E::midi(0,0,{0xc0,program});
            if (rack.renderWithBank(a,480,bank,events,count)!=S::Result::ok ||
                a.part!=b.part || a.part[1]!=c.part[1]) return 70;
            changed |= a.part[0]!=c.part[0];
            audio.insert(audio.end(),a.mix.begin(),a.mix.begin()+480);
        }
        if (changed!=(settings[i].maxCents>0)) return 71;
    }
    return writeWave("vibrato-presets.wav",audio);
}

int trackReleaseDemo() {
    using S = instrument::SharedKeys;
    using E = S::Event;
    const std::size_t routes[] = {0,0,1};
    S full;
    if (!full.prepare(48000,routes,3) || !full.setAdsr(0,{8,150,.85,120}) ||
        !full.setAdsr(1,{6,170,.55,100})) return 72;
    S stopped=full, accompaniment=full;
    constexpr std::size_t frames=192000, cut=60000, tail=5760;
    const E score[] = {
        E::midi(0,1,{0xb0,64,127}), E::midi(0,1,{0x90,60,80}),
        E::midi(12000,1,{0x90,64,78}), E::midi(24000,1,{0x90,67,74}),
        E::midi(32000,1,{0x80,60,0}), E::midi(32000,1,{0x80,64,0}),
        E::midi(32000,1,{0x80,67,0}), E::midi(148800,1,{0xb0,64,0}),
        E::midi(0,2,{0x91,36,92}), E::midi(66000,2,{0x81,36,0}),
        E::midi(72000,2,{0x91,43,90}), E::midi(144000,2,{0x81,43,0}),
        E::midi(36000,0,{0x90,76,100}), E::midi(44000,0,{0x80,76,0}),
        E::midi(48000,0,{0x90,79,98}), E::midi(144000,0,{0x80,79,0})};
    std::vector<float> audio(2*frames);
    S::Block a,b,c;
    bool changed=false;
    for (std::size_t pos=0;pos<frames;pos+=S::maxFrames) {
        const auto n=std::min(S::maxFrames,frames-pos);
        E events[std::size(score)+1];
        std::size_t count=0, backing=0;
        // The accompaniment events precede the lead in the input array.
        for (auto e : score) {
            if (e.frame<pos || e.frame>=pos+n) continue;
            e.frame-=pos;
            events[count++]=e;
            if (e.track!=0) ++backing;
        }
        if (full.render(a,n,events,count)!=S::Result::ok ||
            accompaniment.render(c,n,events,backing)!=S::Result::ok) return 73;
        if (pos<=cut && cut<pos+n) events[count++]=E::releaseTrack(cut-pos,0);
        if (stopped.render(b,n,events,count)!=S::Result::ok || a.part[1]!=b.part[1]) return 74;
        for (std::size_t i=0;i<n;++i) {
            const auto t=pos+i;
            if (t<cut && a.mix[i]!=b.mix[i]) return 75;
            if (t>=cut+tail && b.mix[i]!=c.mix[i]) return 76;
            if (t>=cut+tail && a.mix[i]!=b.mix[i]) changed=true;
            audio[t]=a.mix[i];
            audio[frames+t]=b.mix[i];
        }
    }
    if (!changed) return 77;
    return writeWave("track-release.wav",audio);
}

int releaseReuseDemo() {
    using S = instrument::SharedKeys;
    using E = S::Event;
    using A = S::Action;
    const std::size_t routes[] = {0,0};
    S rack;
    if (!rack.prepare(48000,routes,2) || !rack.setAdsr(0,{5,160,.7,400}) ||
        !rack.setReleaseReuse(0,true)) return 78;
    const int pad[] = {36,43,48,52,55,59,60,62,64,67,71,74};
    const int chords[][4] = {{60,64,67,71},{62,64,67,72},{64,67,71,76},{62,67,71,74},
                             {60,64,67,72},{59,62,67,71},{55,60,64,67},{60,64,67,72}};
    std::vector<float> audio;
    S::Block block;
    for (int beat=0;beat<9;++beat) {
        E events[16];
        std::size_t count=0;
        if (!beat) {
            for (std::uint16_t i=0;i<12;++i) events[count++]={0,1,A::on,i,pad[i],.14};
        } else events[count++]=E::releaseTrack(0,0);
        if (beat==8) events[count++]=E::releaseTrack(0,1);
        else for (std::uint16_t i=0;i<4;++i)
            events[count++]={0,0,A::on,i,chords[beat][i],i==3 ? .62 : .37};
        for (int pos=0;pos<24000;pos+=480) {
            if (rack.render(block,480,events,pos ? 0 : count)!=S::Result::ok) return 79;
            audio.insert(audio.end(),block.mix.begin(),block.mix.begin()+480);
        }
    }
    return writeWave("release-reuse.wav",audio);
}

int main() {
    const instrument::Adsr pluck{2, 140, .13, 75};
    const instrument::Adsr swell{240, 320, .8, 780};
    if (int error = play("keys.wav", false)) return error;
    if (int error = play("sustain.wav", true)) return error;
    if (int error = play("pluck.wav", false, &pluck)) return error;
    if (int error = play("swell.wav", false, &swell)) return error;
    using Mode = instrument::FilterMode;
    if (int error = play("warm.wav", false, nullptr, {Mode::lowPass, 600, .8})) return error;
    if (int error = play("focus.wav", false, nullptr, {Mode::bandPass, 850, 1.5})) return error;
    if (int error = play("bright.wav", false, nullptr, {Mode::highPass, 550, .8})) return error;
    if (int error = ensemble()) return error;
    if (int error = midiPerformance()) return error;
    if (int error = pitchPerformance()) return error;
    if (int error = vibratoPresets()) return error;
    if (int error = trackReleaseDemo()) return error;
    if (int error = releaseReuseDemo()) return error;
    return glidePerformance();
}
