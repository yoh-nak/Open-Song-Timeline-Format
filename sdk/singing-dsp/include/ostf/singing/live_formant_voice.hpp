// SPDX-License-Identifier: MIT
#pragma once
#include "vocal_phone_timing.hpp"
#include "formant_lyric.hpp"
#include "vocal_line.hpp"
#include <string_view>

namespace ostf::singing {

// One live lane. IPA is resolved at event entry. Recorded sources borrow
// immutable host data, including when the host copies a checkpoint.
class LiveFormantVoice {
public:
    enum class Glide { none, palatal, labial };
    struct Phone {
        std::array<int,3> hz; // singer-selected destination formants
        std::string_view onset{}; // empty = vowel, ɴ = sustained nasal
        unsigned ms=0;
        Glide glide=Glide::none;
        bool closure=false;
    };
    static constexpr unsigned maxGestureMs=2097151;
    struct Window {
        double intensity=0; // linear 0..1
        unsigned beginMs=0,endMs=0; // both zero = whole gesture
        bool throughEnd=false;
        bool valid() const noexcept {
            return intensity>=0 && intensity<=1 &&
                ((!beginMs && !endMs && !throughEnd) || (beginMs<endMs && endMs<=maxGestureMs));
        }
        double weight(double ms,bool symmetric=false) const noexcept {
            if (!endMs) return intensity;
            auto edge=beginMs || symmetric?ms-beginMs:20.;
            if (!throughEnd || symmetric) edge=std::min(edge,endMs-ms);
            const auto t=std::clamp(edge/20.,0.,1.);
            return intensity*t*t*(3-2*t);
        }
    };
    struct Delivery {
        Window scoop{},vibrato{},fall{},accent{};
        unsigned elapsedMs=0;
    };
private:
    struct Pole {
        double a=0,b=0,target=0,drive=0,y=0,z=0;
        double process(double x,double alpha) noexcept {
            a+=(target-a)*alpha;
            const auto v=drive*x+a*y+b*z;
            z=y; y=v;
            return v;
        }
    };
    static constexpr double pi=3.141592653589793;
    std::array<Pole,3> filters{};
    VocalNoteEnvelope env;
    unsigned rate=0,left=0,splice=1;
    std::uint64_t age=0;
    std::uint32_t random=1397;
    double phase=0,previous=0,hz=0,alpha=0,hiss=0;
    float last=0,offset=0;
    bool nasal=false,hold=false,tap=false,stop=false,fricative=false,voiced=false,closed=false;
    VocalPlayer::Lane recorded{};
    std::uint64_t serial=0;
    int midiKey=0;
    double rootHz=0,nominal=0,glideOctaves=0;
    unsigned glideFrames=0;
    bool periodic=false;
    VowelSpectrum::Wave priorCycle{};
    double priorOffset=0;
    unsigned morph=0;
    double prior(double p) const noexcept {
        p+=priorOffset;
        return VowelSpectrum::Cache::at(priorCycle,p-std::floor(p));
    }
    // Freeze a single outgoing cycle, including any unfinished transition.
    // Both timbres will be read from the incoming oscillator's pitch clock.
    void connectCycle(const VocalPlayer::Lane& next) noexcept {
        VowelSpectrum::Wave wave;
        const auto* old=recorded.spectrum;
        old->build(wave,recorded.pos,old->fundamental*recorded.step/recorded.clock,recorded.ceiling);
        if (age<morph) {
            const auto fraction=double(age)/morph;
            for (unsigned i=0;i<wave.size();++i) {
                const auto x=prior(double(i)/wave.size());
                wave[i]=float(x+fraction*(wave[i]-x));
            }
        }
        priorCycle=wave;
        priorOffset=recorded.phase-next.phase;
        morph=2*unsigned(std::lround(rate*.005));
    }
    const VocalPitchCurve* curve=nullptr;
    unsigned point=0;
    static bool validCurve(const VocalPitchCurve* c,unsigned rate) noexcept {
        if (!c) return true;
        if (c->rate!=rate || c->begin>=c->end || c->points.empty() || c->points.size()>4096 ||
            c->points.front().frame!=c->begin || c->points.back().frame>c->end) return false;
        for (unsigned i=0;i<c->points.size();++i)
            if (!(std::abs(c->points[i].cents)<=2400) ||
                (i && c->points[i-1].frame>=c->points[i].frame)) return false;
        return true;
    }
    bool bind(int key,double velocity,const VocalLine::Sound& sound,unsigned frames,
              bool startNote,bool connected) noexcept {
        using Mode=VocalLine::Mode;
        using Join=VocalLine::Join;
        const auto& sample=sound.sample;
        const auto* spec=sound.spectrum;
        const bool timed=sound.mode==Mode::timed;
        if (!rate || !frames || frames>rate*60 || key<0 || key>127 ||
            sound.mode<Mode::sustain || sound.mode>Mode::timed ||
            sound.join<Join::standard || sound.join>Join::consonant ||
            sound.splice>frames || !sample.pcm || !sample.frames || sample.frames>2880000 ||
            sample.includesAir || !sample.validLoop() || timed==bool(sample.blend) ||
            sample.root<0 || sample.root>127 || !(std::abs(sample.rootOffset)<=.5) ||
            sample.root+sample.rootOffset<0 || sample.root+sample.rootOffset>127 ||
            (spec && (timed || !spec->matches(sample))) ||
            (sound.mode==Mode::traversal && (!spec || !spec->traversal)) ||
            (timed && sound.stress!=LexicalStress::unspecified) ||
            (!startNote && sound.curve) || !validCurve(sound.curve,rate)) return false;
        const unsigned duration48=unsigned((48000ULL*frames+rate/2)/rate);
        VocalEvent e{0,1,VocalAction::on,key,1,sample};
        e.spectrum=spec;
        if (sound.stress!=LexicalStress::unspecified)
            e.stress={sound.stress,0,std::max(1440u,duration48)};
        if (!e.stress.valid()) return false;
        VocalPlayer::Lane next;
        next.clock=48000./rate;
        next.ceiling=std::min(24000.,rate*.5);
        next.start(e,0);
        if (timed) next.timedLength=frames;
        if (sound.mode==Mode::traversal && !next.retime(frames)) return false;
        const bool join=env.active() && (!startNote || connected);
        const auto ms=std::max(1u,unsigned((1000ULL*frames+rate/2)/rate));
        if (startNote) {
            if (!begin(key,velocity,ms,connected,!timed && !sound.curve &&
                       (sound.join==Join::vowel || sound.join==Join::sonorant))) return false;
            curve=sound.curve;
        } else if (!env.setDuration(ms,true)) return false;
        const unsigned cap=sound.join==Join::vowel?6:sound.join==Join::sonorant?5:3;
        const unsigned budget=sound.join==Join::standard?frames:std::max(1u,7*frames/20);
        splice=sound.splice?sound.splice:std::min(budget,rate*cap/1000);
        left=join?splice:0;
        bool blend=false;
        if (join && periodic && recorded.spectrum && spec && !spec->onset &&
            spec->entry<=VowelSpectrum::Entry::splice &&
            (sound.join==Join::vowel || sound.join==Join::sonorant)) {
            const double shift=VocalPlayer::alignPhase(recorded,next,true);
            if (shift>=0) {
                next.phase=shift*spec->fundamental/48000.;
                next.phase-=std::floor(next.phase);
            }
            if (recorded.spectrum->cycles && recorded.spectrum->entry<=VowelSpectrum::Entry::splice) {
                connectCycle(next);
                blend=true;
            }
        }
        if (!blend) morph=0;
        periodic=false;
        recorded=next;
        rootHz=440*std::exp2((sample.root+sample.rootOffset-69)/12.);
        age=0;
        return true;
    }
    bool begin(int key,double velocity,unsigned ms,bool connected,bool vowel) noexcept {
        const bool carry=connected && env.canLink();
        const bool recent=!env.remaining || env.tail-env.remaining<=rate*(ms && ms<=150?.012:.003);
        const bool glide=carry && periodic && vowel && key!=midiKey && recent;
        if (serial==UINT64_MAX || !env.start(velocity,ms,connected)) return false;
        if (!carry) { phase=0; filters={}; }
        ++serial;
        midiKey=key;
        curve=nullptr;
        point=0;
        delivery={};
        hz=440*std::exp2((key-69)/12.);
        glideFrames=glide?std::max(1u,unsigned(std::lround(rate*.001*(ms?std::min(22.,ms*.25):22.)))):0;
        glideOctaves=glide?std::log2(nominal/hz):0;
        if (!glide) nominal=hz;
        return true;
    }
    double source(double pitch) noexcept {
        if (!recorded.sample.pcm) return tone(pitch);
        ++age;
        if (recorded.timedLength && recorded.timedAge>=recorded.timedLength) return 0;
        if (!recorded.timedLength && (!recorded.spectrum || recorded.pos>=recorded.spectrum->onset))
            periodic=true;
        recorded.step=recorded.clock*pitch/rootHz;
        const auto p=recorded.phase;
        const auto value=recorded.next(1);
        if (age>morph) return value;
        const auto x=prior(p);
        return x+(value-x)*(double(age-1)/morph);
    }
    Delivery delivery{};
    void modulate(double depth,double& pitch,double& level) const noexcept {
        const auto& d=delivery;
        const double t=double(env.age)/rate+d.elapsedMs*.001,ms=t*1000;
        double cents=0;
        if (d.scoop.intensity) {
            const auto u=std::max(0.,1-std::max(0.,t-.001*d.scoop.beginMs)/.12);
            cents-=140*depth*d.scoop.weight(ms)*u*u;
        }
        if (d.vibrato.intensity && t>.09)
            cents+=65*depth*d.vibrato.weight(ms,true)*std::min(1.,(t-.09)/.14)*std::sin(2*pi*5.4*t);
        if (d.fall.intensity && (d.fall.endMs || env.span)) {
            const double duration=.001*(d.fall.endMs?d.fall.endMs-d.fall.beginMs:env.span);
            const double elapsed=d.fall.endMs?t-.001*d.fall.beginMs:double(age)/rate;
            const double tail=std::min(.16,duration*.45);
            const auto u=std::clamp((elapsed-duration+tail)/tail,0.,1.);
            cents-=180*depth*d.fall.weight(ms)*u*u;
        }
        if (cents) pitch*=std::exp2(cents/1200);
        if (d.accent.intensity)
            level*=1+.38*depth*d.accent.weight(ms)*std::exp(-std::max(0.,t-.001*d.accent.beginMs)/.075);
    }
    static bool valid(const Phone& p) noexcept {
        const auto& f=p.hz;
        if (p.ms>16383 || p.glide<Glide::none || p.glide>Glide::labial ||
            f[0]<180 || f[0]>1100 || f[1]<550 || f[1]>3300 || f[2]<1600 || f[2]>4500 ||
            f[1]-f[0]<100 || f[2]-f[1]<100) return false;
        if (p.closure) return p.onset.empty() && p.glide==Glide::none;
        return lyric_detail::liveOnset(p.onset);
    }
    void configure(const Phone& p,bool join) noexcept {
        periodic=false;
        morph=0;
        age=0;
        closed=p.closure;
        auto s=p.onset;
        const bool soft=s.size()>=2 && s.substr(s.size()-2)=="ʲ";
        const bool rounded=s.size()>=2 && s.substr(s.size()-2)=="ʷ";
        if (soft || rounded) s.remove_suffix(2);
        hold=s=="ɴ";
        nasal=hold || s=="n" || s=="m";
        tap=s=="ɾ";
        stop=s=="k" || s=="ɡ" || s=="t" || s=="d" || s=="p" || s=="b";
        fricative=s=="s" || s=="ɕ" || s=="z" || s=="d͡ʑ" || s=="t͡ɕ" ||
                  s=="t͡s" || s=="h" || s=="ç" || s=="ɸ" || s=="v";
        voiced=s=="ɡ" || s=="d" || s=="b" || s=="z" || s=="d͡ʑ" || s=="v";
        hiss=(s=="h" || s=="ç" || s=="ɸ")?0:(s=="ɕ" || s=="d͡ʑ")?.13:.19;
        auto opening=p.hz;
        if (soft || p.glide==Glide::palatal || s=="j" || s=="ɕ" || s=="d͡ʑ" || s=="t͡ɕ") {
            opening[0]=305; opening[1]=2200;
        } else if (rounded || p.glide==Glide::labial || s=="w" || s=="b" || s=="p" || s=="m") {
            opening[0]=280; opening[1]=800;
        } else if (nasal || tap || s=="t" || s=="d") {
            opening[0]=280; opening[1]=1570;
        } else if (s=="k" || s=="ɡ") {
            opening[0]=380; opening[1]=1800;
        }
        constexpr int width[]={90,120,175};
        for (unsigned i=0;i<3;++i) {
            const double r=std::exp(-pi*width[i]/rate);
            auto coefficient=[&](int f){return 2*r*std::cos(2*pi*f/rate);};
            auto& pole=filters[i];
            pole.a=coefficient(opening[i]);
            pole.target=coefficient(p.hz[i]);
            pole.b=-r*r;
            pole.drive=(1-r)*(i?.65:1.);
        }
        double seconds=s.empty() && !closed?.006:nasal || tap?.005:.003;
        if (p.ms) seconds=std::min(seconds,p.ms*.00035);
        splice=std::max(1u,unsigned(seconds*rate));
        left=join?splice:0;
    }
    double tone(double pitch) noexcept {
        const double t=double(age++)/rate;
        if (closed) return 0;
        const double step=std::min(.45,pitch/rate);
        phase+=step; phase-=std::floor(phase);
        // Polynomial correction across the sawtooth discontinuity.
        double edge=2*phase-1;
        if (phase<step) {
            const double u=phase/step;
            edge-=2*u-u*u-1;
        } else if (phase>1-step) {
            const double u=(phase-1)/step;
            edge-=u*u+2*u+1;
        }
        const double sine=std::sin(2*pi*phase);
        const double pulse=.82*edge+.18*sine;
        random=random*1664525u+1013904223u;
        const double white=random/2147483648.-1;
        const double high=white-previous;
        previous=white;
        double drive=pulse+.012*white,direct=0;
        if (stop || fricative) {
            const auto open=std::min(1.,t/(stop?.042:.075));
            const double noise=stop?(t<.014?0:std::exp(-95*(t-.014))):1-open;
            drive=pulse*(open+(voiced?.4:0)*(1-open))+white*noise*.38;
            direct=(hiss?high*hiss:white*.1)*noise;
        } else if (nasal) {
            const auto mix=hold?1:1-std::min(1.,t/.065);
            drive*=1-.88*mix;
            direct=mix*.46*sine;
        } else if (tap && t>.009 && t<.022) drive*=.1;
        double sum=0;
        for (auto& f:filters) sum+=f.process(drive,alpha);
        return .45*std::tanh(sum)+direct;
    }
public:
    bool reset(unsigned sampleRate,std::uint32_t seed=1397) noexcept {
        VocalNoteEnvelope fresh;
        if (!fresh.reset(sampleRate)) return false;
        const auto generation=serial;
        *this={}; serial=generation; env=fresh; rate=sampleRate; random=seed;
        alpha=1-std::exp(-1/(.017*rate));
        return true;
    }
    bool start(int key,double velocity,const Phone& p,bool connected=false) noexcept {
        if (key<0 || key>127 || !valid(p)) return false;
        const bool join=connected && env.active();
        if (!begin(key,velocity,p.ms,connected,!p.closure && (p.onset.empty() || p.onset=="ɴ"))) return false;
        recorded={};
        configure(p,join);
        return true;
    }
    bool articulate(const Phone& p) noexcept {
        if (!valid(p) || !env.setDuration(p.ms,true)) return false;
        recorded={};
        configure(p,true);
        return true;
    }
    // Borrow the dry sound (and its optional first-phone curve) through
    // playback and checkpoint use. Duration and splice are host frames.
    bool startRecorded(int key,double velocity,const VocalLine::Sound& sound,unsigned frames,
                       bool connected=false) noexcept {
        return bind(key,velocity,sound,frames,true,connected);
    }
    bool articulateRecorded(const VocalLine::Sound& sound,unsigned frames) noexcept {
        return bind(midiKey,0,sound,frames,false,true);
    }
    bool retimeRecorded(unsigned remainingFrames) noexcept {
        if (!recorded.sample.pcm || !remainingFrames || remainingFrames>rate*60 ||
            !env.active() || env.remaining || age>rate*60) return false;
        const auto ms=std::max(1u,unsigned(((age+remainingFrames)*1000+rate/2)/rate));
        if (ms>16383) return false;
        if ((recorded.timedLength || (recorded.spectrum && recorded.spectrum->traversal)) &&
            !recorded.retime(remainingFrames)) return false;
        return env.setDuration(ms);
    }
    std::uint64_t attack() const noexcept { return env.active()?serial:0; }
    unsigned release(std::uint64_t owner) noexcept {
        return owner && owner==attack()?release():0;
    }
    bool setDelivery(const Delivery& d) noexcept {
        if (!env.active() || env.remaining || d.elapsedMs>maxGestureMs || !d.scoop.valid() ||
            !d.vibrato.valid() || !d.fall.valid() || !d.accent.valid()) return false;
        if (!env.age && d.scoop.intensity && !d.scoop.beginMs) {
            glideFrames=0;
            nominal=hz;
        }
        delivery=d;
        return true;
    }
    bool retime(unsigned totalMs) noexcept { return !recorded.sample.pcm && env.setDuration(totalMs); }
    unsigned release() noexcept { return env.release(periodic); }
    bool active() const noexcept { return env.active(); }
    // Semitones include bend and gestures. Level combines expression and accents.
    bool render(float* out,unsigned count,double semitones=0,double level=1,double depth=1) noexcept {
        if (!rate || !out || !count || !(std::abs(semitones)<=48) || !(level>=0 && level<=2) ||
            !(depth>=0 && depth<=1))
            return false;
        const auto bend=std::exp2(semitones/12);
        for (unsigned i=0;i<count;++i) {
            nominal=hz;
            if (env.age<glideFrames) {
                const double u=double(env.age)/glideFrames;
                nominal*=std::exp2(glideOctaves*(1-u*u*(3-2*u)));
            }
            double fundamental=nominal*bend,scale=level;
            if (depth && env.active()) modulate(depth,fundamental,scale);
            if (curve && env.active() && env.age<curve->end) {
                while (point+1<curve->points.size() && env.age>=curve->points[point+1].frame) ++point;
                fundamental*=std::exp2(curve->semitones(unsigned(env.age),point)/12.);
            }
            const auto gain=env.next();
            float value=env.active()?float(gain*scale*source(fundamental)):0;
            if (left) {
                if (left==splice) offset=last-value;
                const float t=float(left)/splice;
                value=left==splice?last:value+offset*(t*t*(3-2*t));
                --left;
            }
            last=out[i]=value;
        }
        return true;
    }
};
} // namespace ostf::singing
