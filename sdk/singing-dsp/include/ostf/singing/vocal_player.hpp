// SPDX-License-Identifier: MIT
#pragma once
#include <algorithm>
#include <array>
#include <cmath>
#include <cstddef>
#include <cstdint>
#include <cstring>
#include <vector>
#include <memory>

#include "vowel_spectrum.hpp"

namespace ostf::singing {
// Linear amplitude, independent of velocity, CC11 and gesture depth.
// Prepare on a worker. Pin through playback and any retained checkpoints.
class VocalLevelCurve {
public:
    struct Point { uint32_t frame; double gain; };
    VocalLevelCurve(const VocalLevelCurve&)=delete;
    VocalLevelCurve& operator=(const VocalLevelCurve&)=delete;
    static std::unique_ptr<const VocalLevelCurve> prepare(uint32_t rate,const std::vector<Point>& points) {
        if ((rate!=44100 && rate!=48000 && rate!=96000) || points.size()<2 ||
            points.size()>4096 || points.front().frame) return {};
        for (size_t i=0;i<points.size();++i)
            if (!(points[i].gain>=0 && points[i].gain<=1) ||
                (i && points[i-1].frame>=points[i].frame)) return {};
        return std::unique_ptr<const VocalLevelCurve>(new VocalLevelCurve(rate,points));
    }
private:
    friend class VocalPlayer;
    VocalLevelCurve(uint32_t rate,const std::vector<Point>& data):hz(rate),points(data) {}
    uint32_t hz;
    std::vector<Point> points;
};

// Immutable while borrowed, prepared outside the callback. All positions
// are host frames relative to the attack (including any pickup).
struct VocalPitchCurve {
    struct Point { uint32_t frame; double cents; };
    std::vector<Point> points{};
    uint32_t rate=0,begin=0,end=0;
    bool linear=false;
    double semitones(uint32_t age,unsigned index) const noexcept {
        if (age<begin || age>=end || index>=points.size()) return 0;
        const auto& left=points[index];
        double value=left.cents;
        if (linear && age>left.frame && index+1<points.size()) {
            const auto& right=points[index+1];
            value+=(right.cents-left.cents)*double(age-left.frame)/(right.frame-left.frame);
        }
        return value/100.;
    }
};

enum class LexicalStress { unspecified, unstressed, primary, secondary };

// Source clock independent of pitch. The host marks the nucleus relative
// to packet attack. Both edges return to unity for joins and releases.
struct VocalStress {
    LexicalStress kind=LexicalStress::unspecified;
    uint32_t begin48=0,duration48=0;
    bool valid() const noexcept {
        if (kind==LexicalStress::unspecified) return !begin48 && !duration48;
        return kind>=LexicalStress::unstressed && kind<=LexicalStress::secondary &&
               duration48>=1440 && begin48<=UINT32_MAX-duration48;
    }
    double gain(double frame48) const noexcept {
        const double local=frame48-begin48;
        if (kind==LexicalStress::unspecified || local<=0 || local>=duration48) return 1.;
        const double edge=std::min(1.,std::min(local,duration48-local)/240.);
        const double weight=edge*edge*(3.-2.*edge);
        if (kind==LexicalStress::unstressed) return 1.-.06*weight;
        const double progress=local/std::max(3840u,duration48);
        const double peak=kind==LexicalStress::primary?.12:.06;
        return 1.+weight*peak*std::min(1.,progress/.24)*std::exp(-2.6*progress);
    }
};

// One accent per attack. Host frames include the consonant pickup.
struct VocalAccent {
    uint32_t rate=0,begin=0,end=0;
    double intensity=0;
    // Playback-only history, copied with the event and voice checkpoints.
    // No borrowed buffers or additional work on unedited gain envelopes.
    struct Release { uint32_t cut,previousEnd; };
    std::array<Release,8> releases{};
    uint32_t count=0;
    bool valid() const noexcept {
        if (!rate) return !begin && !end && !intensity && !count;
        if ((rate!=44100 && rate!=48000 && rate!=96000) || end<=begin ||
            end-begin<rate*3/100 || !(intensity>=0 && intensity<=1) || count>releases.size())
            return false;
        for (uint32_t i=0;i<count;++i) {
            const auto& r=releases[i];
            const auto next=i+1<count?releases[i+1].previousEnd:end;
            if (r.cut<begin || r.cut>=r.previousEnd || r.previousEnd-begin<rate*3/100 ||
                r.cut>=next || next-r.cut<2 || (i && r.cut<=releases[i-1].cut)) return false;
        }
        return true;
    }
    // Worker only. cut and newEnd use trigger-relative output frames.
    bool resizeHeld(uint32_t cut,uint32_t newEnd) noexcept {
        if (!valid() || !rate || cut<begin || cut>=end || newEnd<=cut ||
            newEnd-begin<rate*3/100 || (count && cut<=releases[count-1].cut)) return false;
        if (newEnd==end) return true;
        if (newEnd-cut<2 || count==releases.size()) return false;
        releases[count++]={cut,end};
        end=newEnd;
        return true;
    }
    double gain(uint32_t age) const noexcept {
        if (!rate || age<begin || age>=end || count>releases.size()) return 1.;
        const auto envelope=[&](uint32_t stop) {
            if (age>=stop) return 1.;
            const double edge=std::min(1.,200.*std::min(age-begin,stop-1-age)/rate);
            return 1.+.38*intensity*edge*edge*(3.-2.*edge)*std::exp(-double(age-begin)/(.075*rate));
        };
        if (!count) return envelope(end);
        // Ignore future edits. Blend only transitions still in flight,
        // retaining an overlapping earlier blend at a second edit.
        auto used=count;
        while (used && age<releases[used-1].cut) --used;
        const auto stop=[&](uint32_t i){return i<count?releases[i].previousEnd:end;};
        const auto width=[&](uint32_t i) {
            return std::min((rate*5+500)/1000,stop(i+1)-1-releases[i].cut);
        };
        auto first=used;
        while (first && age-releases[first-1].cut<width(first-1)) --first;
        auto value=envelope(stop(first));
        for (auto i=first;i<used;++i) {
            const double x=double(age-releases[i].cut)/width(i),w=x*x*(3-2*x);
            value+=(envelope(stop(i+1))-value)*w;
        }
        return value;
    }
};

// Worker-prepared, host-labelled unvoiced interval from the next CV.
// The final frame is reserved for fractional interpolation at the loop edge.
class VocalFricative {
    friend class VocalPlayer;
    VocalSample loop{};
public:
    static VocalFricative prepare(const VocalSample& source,unsigned begin48,
                                 unsigned end48,unsigned pickup48) noexcept {
        VocalFricative result;
        if (!source.pcm || source.origin || source.includesAir || begin48>=end48 ||
            end48>pickup48 || pickup48>source.frames || end48-begin48<240 ||
            (source.blend && pickup48>source.loopStart)) return result;
        auto packet=source;
        packet.frames=end48;
        const auto fade=std::min(240u,(end48-begin48-1)/4);
        result.loop=packet.sustain(begin48,end48-1,fade);
        return result;
    }
    bool ready() const noexcept { return loop.pcm!=nullptr; }
};

// Host-frame offsets into a borrowed immutable gain curve and a copied
// note accent. The optional accent may overlap lexical stress.
struct VocalAttackControls {
    const VocalLevelCurve* level=nullptr;
    uint32_t levelElapsed=0;
    VocalAccent accent{};
    uint32_t accentElapsed=0;
    bool scaleAccent=false;
};

enum class VocalAction { on, off, expression, bend, air, stop, release, pedal, noteLevel, airStop, gestureDepth };
struct VocalEvent {
    unsigned offset, channel; // zero-based block frame and MIDI channel 1..16
    VocalAction action;
    int key = 0;
    float value = 0; // linear gain 0..1 or semitones for bend
    VocalSample sample{};
    unsigned elapsed = 0; // whole source frames
    std::int32_t noteId = -1; // host instance, -1 for untagged MIDI 1.0
    bool join = false; // positive note-on only, keep both packets alive through the ramp
    unsigned overlap = 0; // end of explicit join in 48 kHz packet frames, 0 = default
    double fraction = 0; // fractional source frame for one-shot seek
    // Optional phase-aligned loop, borrowing both packets. Times in host frames.
    VocalSample targetLoop{};
    unsigned delayFrames=0, blendFrames=0;
    // Continue a timed blend and oscillator phase across two tuned loops.
    unsigned blendElapsed=0;
    unsigned previousCycles=0, currentCycles=0;
    unsigned glideFrames=0; // host frames, joined loop attacks only
    unsigned releaseGap=0; // inclusive host frames after explicit key-up, zero disables
    int entryCents=0; // signed start offset over glideFrames
    unsigned entrySource=0; // relative source frame, before the first loop
    const VocalPitchCurve* curve=nullptr; // validated and pinned through reset
    unsigned curveSource=0; // withhold curve transposition through a source prefix
    VocalAccent accent{};
    bool alignVowel=false; // opt in both sustained, prefix-free recordings
    const VowelSpectrum* spectrum=nullptr; // immutable and pinned through reset
    bool scaleCurve=false,scaleAccent=false; // only for explicitly designated gestures
    unsigned depthFrames=0; // gestureDepth only, zero applies immediately
    VocalStress stress{};
};

// One complete channel message. Resolve the singer and syllable outside this
// function. A rejected message leaves the destination unchanged.
inline bool vocalMidi(VocalEvent& out,unsigned offset,unsigned status,unsigned a,unsigned b,
                      VocalSample sample={},float bendRange=2) noexcept {
    if (status>255 || a>127 || b>127) return false;
    VocalEvent e{offset,(status&15)+1,VocalAction::off,int(a)};
    switch (status>>4) {
    case 8: break;
    case 9:
        if (b) {
            if (!sample.pcm || !sample.frames) return false;
            e.action=VocalAction::on;
            e.sample=sample;
            e.value=b/127.f;
        }
        break;
    case 11:
        if (a==11) { e.action=VocalAction::expression; e.value=b/127.f; }
        else if (a==64) { e.action=VocalAction::pedal; e.value=b>=64 ? 1.f : 0.f; }
        else if (a==120 && !b) e.action=VocalAction::stop;
        else if (a==123 && !b) e.action=VocalAction::release;
        else return false;
        break;
    case 14: {
        if (!(bendRange>=0 && bendRange<=24)) return false;
        const int delta=int(a+128*b)-8192;
        e.action=VocalAction::bend;
        e.value=bendRange*delta/(delta<0 ? 8192.f : 8191.f);
        break;
    }
    default: return false;
    }
    out=e;
    return true;
}

// Explicit MIDI 1.0 wheel policy. The default reaches both endpoints.
// symmetric uses the same 8192 divisor on both sides of center.
struct VocalWheel {
    float range=2;
    bool symmetric=false;
    bool decode(VocalEvent& out,unsigned offset,unsigned status,unsigned low,unsigned high) const noexcept {
        if ((status>>4)!=14 || !vocalMidi(out,offset,status,low,high,{},range)) return false;
        if (symmetric) out.value=range*(int(low+128*high)-8192)/8192.f;
        return true;
    }
};

// One immutable table per channel and singer during playback. Register
// contiguous groups in row order. A repeated key starts the same group.
class VocalKeyMap {
    std::array<unsigned,128> starts{};
    unsigned total=0;
public:
    static constexpr unsigned missing=UINT32_MAX;
    bool append(unsigned key,unsigned count) noexcept {
        if (key>=starts.size() || starts[key] || !count || count>1024-total) return false;
        starts[key]=total+1;
        total+=count;
        return true;
    }
    unsigned first(unsigned key) const noexcept {
        return key<starts.size() && starts[key]?starts[key]-1:missing;
    }
    unsigned rows() const noexcept { return total; }
};

// Worker-built alternatives, in the same order as the prepared lyric rows.
// Copy the small Selection with the playback cursor, never the sample bank.
class VocalKeyChoices {
    std::array<uint8_t,1024> heads{};
    std::array<uint16_t,128> defaults{};
    unsigned total=0;
public:
    struct Selection {
    private:
        std::array<uint16_t,128> chosen{};
        friend class VocalKeyChoices;
    };
    bool append(unsigned key,unsigned count) noexcept {
        if (key>=defaults.size() || !count || count>heads.size()-total) return false;
        heads[total]=uint8_t(key+1);
        if (!defaults[key]) defaults[key]=uint16_t(total+1);
        total+=count;
        return true;
    }
    unsigned keyAt(unsigned row) const noexcept {
        return row<total && heads[row]?unsigned(heads[row]-1):VocalKeyMap::missing;
    }
    bool select(Selection& state,unsigned row) const noexcept {
        const auto key=keyAt(row);
        if (key==VocalKeyMap::missing) return false;
        state.chosen[key]=uint16_t(row+1);
        return true;
    }
    unsigned first(const Selection& state,unsigned key) const noexcept {
        if (key>=defaults.size() || !defaults[key]) return VocalKeyMap::missing;
        const unsigned row=(state.chosen[key]?state.chosen[key]:defaults[key])-1;
        return keyAt(row)==key?row:VocalKeyMap::missing;
    }
};

// One active gate per lane. Offsets are relative to the current block.
// An early release consumes the unsounded rows, never the next syllable.
struct VocalMidiRun {
    uint64_t due=0;
    unsigned end=0,key=0,velocity=0,program=0;
    bool pending() const noexcept { return end!=0; }
    bool arm(unsigned first,unsigned count,unsigned midiKey,unsigned gain,unsigned owner,
             uint32_t offset,uint32_t delay) noexcept {
        if (pending() || count<2 || count>1024 || first>UINT32_MAX-count ||
            midiKey>127 || !gain || gain>127 || !delay) return false;
        *this={uint64_t(offset)+delay,first+count,midiKey,gain,owner};
        return true;
    }
    bool advance(unsigned next,uint32_t delay) noexcept {
        if (!pending() || next>end || (next<end && (!delay || due>UINT64_MAX-delay))) return false;
        if (next==end) *this={};
        else due+=delay;
        return true;
    }
    bool finishBlock(uint32_t frames) noexcept {
        if (!pending()) return true;
        if (due<frames) return false;
        due-=frames;
        return true;
    }
    unsigned cancel(unsigned cursor) noexcept {
        const auto next=pending()?end:cursor;
        *this={};
        return next;
    }
};

struct VocalBendPoint {
    std::uint64_t frame; // absolute host frame on the note's channel
    float semitones;     // held until the next point
};

class VocalPlayer {
    friend class LiveFormantVoice;
    struct Lane {
        VocalStress stress{};
        uint64_t stressAge=0;
        VocalSample sample{}, incoming{};
        unsigned transition=0, duration=0, delay=0;
        double pos=0, step=1;
        const VowelSpectrum* spectrum=nullptr;
        double clock=1,phase=0,ceiling=24000;
        double scanAge=0,scanError=0,scanRatio=1,timedOrigin=0;
        unsigned timedLength=0,timedAge=0;
        bool retime(unsigned frames) noexcept {
            if (timedLength) {
                if (timedAge>=timedLength) return false;
                timedOrigin=pos;
                timedAge=0;
                timedLength=frames;
                return true;
            }
            if (!spectrum || !spectrum->traversal || scanAge+1.e-8>=spectrum->scanEnd*spectrum->progressLimit)
                return false;
            scanRatio=(spectrum->scanEnd*spectrum->progressLimit-scanAge)/(frames*clock);
            scanError=0;
            return true;
        }
        // Keep transition history per voice. Spectra can be shared by
        // simultaneous notes, including voices with different pitch bends.
        double entryAge=0;
        float entryOffset=0;
        std::uint32_t entryNoise=0;
        double entryWhite=0;
        bool entered=false;
        float shapeEntry(float signal) noexcept {
            using Entry=VowelSpectrum::Entry;
            const auto kind=spectrum->entry;
            if (kind==Entry::crossfade) return signal;
            if (kind==Entry::splice) {
                if (pos<spectrum->onset) {
                    entryOffset=signal;
                    return signal;
                }
                if (!spectrum->onset || entryAge>=144) return signal;
                if (!entered) {
                    entered=true;
                    const float last=entryOffset;
                    entryOffset-=signal;
                    entryAge=clock;
                    return last;
                }
                const auto residual=1-entryAge/144;
                entryAge+=clock;
                return signal+entryOffset*float(residual*residual);
            }
            const auto t=entryAge/48000;
            const double span=kind==Entry::fricative?.055:kind==Entry::stop?.032:.025;
            if (t>=span && (kind!=Entry::stop || t>=.150)) return signal;
            entryAge+=clock;
            const auto open=std::min(1.,t/span);
            if (kind==Entry::soft) return float(signal*open);
            entryNoise=entryNoise*1664525u+1013904223u;
            const double white=entryNoise/2147483648.-1;
            const double hiss=white-entryWhite;
            entryWhite=white;
            const double noise=kind==Entry::fricative?.10*(1-open):
                t<.009?0.:.08*std::exp(-150*(t-.009));
            return float(signal*open+hiss*noise);
        }
        bool boundedVowel() const noexcept {
            return spectrum && spectrum->last && sample.blend;
        }
        double projected(double frames48) const noexcept {
            if (boundedVowel() && released) return pos;
            return spectrum && !released && spectrum->scanning(scanAge) ?
                spectrum->sourceFrame(scanAge+frames48*scanRatio) : pos+frames48;
        }
        float level=0, previous=0, residual=0;
        unsigned fade=0, overlap=0, levelRemaining=0;
        float levelTarget=0;
        int key=-1;
        std::int32_t noteId=-1;
        bool matches(const VocalEvent& e) const noexcept {
            return key==e.key && noteId==e.noteId;
        }
        double tail=-1;
        bool released=false,alignVowel=false;
        void wrap() noexcept {
            if (sample.blend && !boundedVowel() && pos>=sample.loopEnd) {
                const unsigned next=sample.loopStart+sample.blend;
                pos=next+std::fmod(pos-sample.loopEnd,sample.loopEnd-next);
            }
        }
        void release(unsigned ramp) noexcept {
            if (released) return;
            if (!sample.blend || (pos<sample.loopStart && !(boundedVowel() && pos>=spectrum->stable))) {
                stop(ramp);
                return;
            }
            released=true;
            tail=sample.loopEnd-sample.blend;
        }
        static float mix(float a,float b,double fraction) noexcept {
            const double t=fraction*fraction*(3-2*fraction);
            return float(a+(b-a)*t);
        }
        void stop(unsigned ramp) noexcept {
            timedLength=timedAge=0;
            timedOrigin=0;
            scanRatio=1;
            residual=(sample.pcm || fade) ? previous : 0;
            fade=ramp;
            overlap=0;
            sample={};
            spectrum=nullptr;
            incoming={};
            transition=duration=delay=0;
            tail=-1;
            released=false;
            key=-1;
            noteId=-1;
        }
        void start(const VocalEvent& e,unsigned ramp) noexcept {
            stop(ramp);
            stress=e.stress;
            stressAge=0;
            sample=e.sample;
            spectrum=e.spectrum;
            entryAge=entryWhite=0;
            entryOffset=0;
            entryNoise=spectrum?spectrum->seed:0;
            entered=false;
            scanAge=scanError=0;
            phase=0;
            alignVowel=e.alignVowel;
            incoming=e.targetLoop;
            delay=e.delayFrames;
            duration=e.blendFrames;
            transition=duration-e.blendElapsed;
            pos=spectrum && spectrum->traversal ? spectrum->sourceFrame(0) : e.elapsed+e.fraction;
            wrap();
            level=e.value;
            levelRemaining=0;
            key=e.key;
            noteId=e.noteId;
        }
        float next(unsigned ramp,VowelSpectrum::Cache* cache=nullptr) noexcept {
            const float weight=overlap ? float(1.-pos/overlap) : float(fade)/ramp;
            const auto read=[this,cache](const VocalSample& source) {
                const auto at=[&](double position) {
                    return spectrum ? float(spectrum->render(position,phase,
                        spectrum->fundamental*step/clock,ceiling,position==pos?cache:nullptr)) : source.at(position);
                };
                float signal=at(pos);
                if (sample.blend) {
                    const double edge=sample.loopEnd-sample.blend;
                    if (!boundedVowel() && pos>=edge)
                        signal=mix(signal,at(sample.loopStart+(pos-edge)),(pos-edge)/sample.blend);
                    if (tail>=0)
                        signal=mix(signal,at(tail),(tail-edge)/sample.blend);
                }
                return signal;
            };
            float signal=read(sample);
            if (spectrum) signal=shapeEntry(signal);
            if (delay) --delay;
            else if (transition) {
                signal=mix(signal,read(incoming),double(duration-transition)/(duration-1));
                if (!--transition) {
                    // Preserve release state, including a loop already exited.
                    sample.pcm=incoming.pcm;
                    incoming={};
                }
            }
            if (levelRemaining) {
                level+=(levelTarget-level)/levelRemaining;
                --levelRemaining;
            }
            if (stress.duration48) {
                const double frame=double(stressAge++)*clock;
                if (frame>=stress.begin48+stress.duration48) stress={};
                else signal*=float(stress.gain(frame));
            }
            const float x=signal*level;
            previous=x+(residual-x)*weight;
            if (fade) --fade;
            if (timedLength) {
                if (timedAge<timedLength) ++timedAge;
                pos=timedAge==timedLength ? sample.frames :
                    timedOrigin+double(timedAge)*(sample.frames-timedOrigin)/timedLength;
            } else if (sample.pcm) {
                if (spectrum && pos>=spectrum->onset) {
                    phase+=step*spectrum->fundamental/48000.;
                    phase-=std::floor(phase);
                }
                const double distance=spectrum?clock:step;
                if (spectrum && !released && (spectrum->scanning(scanAge) || pos<spectrum->onset)) {
                    // Keep equivalent pickups aligned at fractional sample rates.
                    // Accumulated error at the onset otherwise delays phase by one sample.
                    const auto delta=clock*scanRatio-scanError;
                    const auto next=scanAge+delta;
                    scanError=(next-scanAge)-delta;
                    scanAge=next;
                    if (std::abs(scanAge-spectrum->onset)<1.e-8) scanAge=spectrum->onset;
                    pos=spectrum->sourceFrame(scanAge);
                } else if (!boundedVowel()) pos+=distance;
                // During release keep the outgoing spectral position fixed.
                // The oscillator and the packet tail both advance normally.
                if (pos>=overlap) overlap=0;
                if (tail>=0) {
                    tail+=distance;
                    if (tail>=sample.loopEnd) {
                        pos=tail;
                        tail=-1;
                        sample.loopStart=sample.loopEnd=sample.blend=0;
                    }
                }
                wrap();
                if (pos>=sample.frames) stop(ramp);
            }
            return previous;
        }
    };
    // Search one incoming period at a fixed cost. Sample the actual
    // outgoing loop blend, including wrap, without moving the playing lane.
    static double alignPhase(Lane old,const Lane& other,bool anchored=false) noexcept {
        const auto& next=other.sample;
        constexpr unsigned steps=64, probes=32;
        const auto period=[](const VocalSample& s) {
            return (48000./440.)*std::exp2((69.-s.root-s.rootOffset)/12.);
        };
        const double cycle=period(next),delta=period(old.sample)/probes;
        std::array<double,probes> prior{};
        std::array<double,steps*2> incoming{};
        double sum=0,power=0;
        old.step=delta;
        old.clock=delta;
        for (auto& x:prior) {
            if (anchored && old.spectrum) {
                // Compare the two timbres at the join. Advancing the scan
                // cursor here would move the vowel within a short diphthong.
                x=old.spectrum->render(old.pos,old.phase,old.spectrum->fundamental,old.ceiling);
                old.phase+=1./probes;
                if (old.phase>=1) old.phase-=1;
            } else x=old.next(1);
            sum+=x;
            power+=x*x;
        }
        power-=sum*sum/probes;
        if (power<probes*1.e-8) return -1;
        for (unsigned i=0;i<incoming.size();++i) {
            const double t=double(i)/steps;
            incoming[i]=other.spectrum ? other.spectrum->render(anchored?other.pos:t*cycle,t,other.spectrum->fundamental,other.ceiling)
                                       : next.at(t*cycle);
        }
        for (auto& x:prior) x-=sum/probes;
        std::array<double,steps+1> score{};
        unsigned best=0;
        for (unsigned i=0;i<=steps;++i) {
            double xy=0,y2=0,y=0;
            for (unsigned j=0;j<probes;++j) {
                const double value=incoming[i+2*j];
                xy+=prior[j]*value;
                y+=value;
                y2+=value*value;
            }
            y2-=y*y/probes;
            if (y2<probes*1.e-8) continue;
            score[i]=xy/std::sqrt(power*y2);
            if (i<steps && score[i]>score[best]) best=i;
        }
        if (score[best]<=.5) return -1;
        // Refine between grid points without extrapolating past the packet start.
        double shift=best;
        if (best) {
            const double a=score[best-1],b=score[best],c=score[best+1];
            if (b>=c && 2*b-a-c>1.e-9)
                shift+=.5*(c-a)/(2*b-a-c);
        }
        return shift*cycle/steps;
    }
    struct Channel {
        Lane voice, air, outgoing, fricative;
        float lastVoice=0,spliceDelta=0;
        unsigned spliceLeft=0,spliceLength=0;
        VowelSpectrum::Cache cycleCache{};
        bool followPitch=false;
        double alignedRatio=0;
        const VocalPitchCurve* curve=nullptr;
        uint32_t curveAge=0,accentAge=0;
        const VocalLevelCurve* levelCurve=nullptr;
        uint32_t levelAge=0,levelIndex=0;
        VocalAccent accent{};
        unsigned curveSource=0;
        bool scaleCurve=false,scaleAccent=false;
        float depth=1,depthTarget=1;
        unsigned depthRemaining=0;
        double curveOffset() const noexcept {
            if (!curve || voice.pos+1e-7<curveSource) return 0;
            return curve->semitones(curveAge,point)*(scaleCurve ? depth : 1.f);
        }
        unsigned point=0;
        unsigned glideAge=0, glideTotal=0, entrySource=0;
        bool waiting() const noexcept {
            // Roundoff in repeated fractional steps must not add a host frame.
            return entrySource && voice.pos+1e-7<entrySource;
        }
        // Keep only pitch, never PCM pointers or a sounding voice across silence.
        unsigned sinceOff=9601;
        double releasedPitch=0;
        int releasedKey=-1;
        void keyUp(unsigned ramp) noexcept {
            if (!pedal && voice.sample.pcm && voice.sample.blend && !voice.released && !deferred) {
                releasedPitch=voice.key+offset();
                releasedKey=voice.key;
                sinceOff=0;
            }
            noteOff(ramp);
        }
        double delta=0, targetStep=1;
        double offset() const noexcept {
            if (glideAge>=glideTotal || waiting()) return 0;
            const double t=double(glideAge)/glideTotal;
            return delta*(1-t*t*(3-2*t));
        }
        void beginGlide(const VocalEvent& e) noexcept {
            const bool held=e.glideFrames && voice.sample.pcm && voice.sample.blend &&
                            !voice.released && !deferred && voice.key!=e.key;
            // Evaluate the old curve before replacing the key, even on interruption.
            const bool recent=e.releaseGap && sinceOff<=e.releaseGap && releasedKey!=e.key;
            delta=held ? voice.key-e.key+offset() : recent ? releasedPitch-e.key : 0.;
            if (e.entryCents) delta=e.entryCents/100.;
            glideTotal=(e.entryCents || held || recent) ? e.glideFrames : 0;
            sinceOff=9601;
            glideAge=0;
            entrySource=e.entrySource;
            scaleCurve=e.scaleCurve;
            scaleAccent=e.scaleAccent;
            accent=e.accent;
            accentAge=0;
            levelCurve=nullptr;
            curve=e.curve;
            curveSource=e.curveSource;
            curveAge=point=0;
        }
        bool closing=false;
        unsigned closureLeft=0;
        std::uint64_t attack=0;
        void start(const VocalEvent& e,unsigned ramp,unsigned rate) noexcept {
            spliceLeft=0;
            if (fricative.sample.pcm) fricative.stop(ramp);
            if (closing) {
                // Do not bring back the muted predecessor during the next join.
                voice.previous*=float(closureLeft)/ramp;
                voice.fade=ramp;
                closing=false;
                closureLeft=0;
            }
            // Bound the overlap to one predecessor. During another ramp
            // restart from the last mixed value instead of stacking voices.
            outgoing = (e.join || glideTotal) && voice.sample.pcm && !voice.fade && !voice.overlap ? voice : Lane{};
            deferred=false;
            cycleCache.hz=cycleCache.target=0;
            cycleCache.moving=false;
            cycleCache.stableTarget=0;
            voice.start(e,ramp);
            voice.clock=48000./rate;
            voice.ceiling=std::min(24000.,rate*.5);
            alignedRatio=0;
            if (voice.alignVowel && outgoing.alignVowel && outgoing.sample.blend &&
                !outgoing.released && !outgoing.transition && std::abs(voice.key-outgoing.key)<=12) {
                const auto shift=alignPhase(outgoing,voice);
                if (shift>=0) {
                    if (voice.spectrum) voice.phase=shift*voice.spectrum->fundamental/48000.;
                    else voice.pos=shift;
                    alignedRatio=std::exp2((e.sample.root+e.sample.rootOffset-
                        outgoing.sample.root-outgoing.sample.rootOffset)/12.);
                }
            }
            if (outgoing.sample.pcm && e.currentCycles && outgoing.sample.blend &&
                !outgoing.sample.loopStart && !outgoing.released) {
                const auto& old=outgoing.sample;
                const double phase=std::fmod(outgoing.pos*e.previousCycles/(old.loopEnd-old.blend),1.);
                voice.pos=phase*(e.sample.loopEnd-e.sample.blend)/e.currentCycles;
                // Avoid speeding up the old high harmonics by more than an
                // octave on large upward leaps. Only the 3 ms tail is shared.
                followPitch=voice.key-old.root<=12;
                if (followPitch) outgoing.key=voice.key;
            } else followPitch=false;
            if (outgoing.sample.pcm && e.overlap) {
                voice.fade=0;
                voice.overlap=e.overlap;
            }
        }
        // Reuse an endpoint only across adjacent, unbroken curve segments.
        // A new bend, articulation, loop wrap or glide invalidates prediction.
        void trackEnvelope() noexcept {
            auto& cache=cycleCache;
            const bool adjacent=cache.moving;
            cache.moving=false;
            const auto* spectrum=voice.spectrum;
            if (!spectrum || !spectrum->tracking) return;
            // A stationary envelope has no source-space interpolation span.
            if (voice.boundedVowel() && (voice.released ||
                (!spectrum->half && voice.scanAge>=spectrum->scanEnd))) return;
            if (cache.target!=targetStep) {
                cache.target=targetStep;
                cache.stableTarget=0;
                return;
            }
            if (cache.stableTarget<8) { ++cache.stableTarget; return; }
            if (!curve || (scaleCurve && (depthRemaining || !depth)) || !curve->linear || glideTotal || curveAge<curve->begin ||
                curveAge>=curve->end || point+1>=curve->points.size() ||
                curveAge<curve->points[point].frame || voice.pos<curveSource ||
                voice.pos<spectrum->onset) return;
            if (adjacent && curveAge<cache.endAge &&
                std::abs(voice.projected((cache.endAge-curveAge)*voice.clock)-cache.endPos)<1.e-6) {
                cache.moving=true;
                return;
            }
            const auto& a=curve->points[point];
            const auto& b=curve->points[point+1];
            if (a.cents==b.cents || b.frame<=curveAge) return;
            // Stop at the knot. Very short or steep segments are cheaper
            // or more accurately evaluated using the original direct sum.
            const auto frames=std::min(b.frame-curveAge,curve->rate/400);
            if (frames<32 || std::abs(b.cents-a.cents)*frames>8.*(b.frame-a.frame)) return;
            // Tracking interpolates in source space. Never span a speed change.
            if (!voice.released && spectrum->scanning(voice.scanAge)) {
                if (voice.scanAge<spectrum->onset+240) return;
                if (voice.scanAge<spectrum->arrival &&
                    voice.scanAge+frames*voice.clock>=spectrum->arrival) return;
                if (spectrum->half) {
                    // A very long hold can project to an indistinguishable
                    // position. Avoid a zero interpolation denominator.
                    if (voice.projected(frames*voice.clock)<=voice.pos+1.e-6) return;
                } else if (voice.scanAge+frames*voice.clock*voice.scanRatio>=spectrum->scanEnd) return;
            }
            const double root=spectrum->fundamental/voice.clock;
            const double fraction=double(curveAge+frames-a.frame)/(b.frame-a.frame);
            const double finalCents=(a.cents+(b.cents-a.cents)*fraction)*(scaleCurve ? depth : 1.f);
            const double endHz=root*targetStep*std::exp2(finalCents/1200.);
            if (adjacent && cache.endAge==curveAge && std::abs(cache.endPos-voice.pos)<1.e-6)
                cache.left^=1;
            else spectrum->build(cache.table[cache.left],voice.pos,root*voice.step,voice.ceiling);
            cache.endAge=curveAge+frames;
            cache.base=voice.pos;
            cache.endPos=voice.projected(frames*voice.clock);
            spectrum->build(cache.table[1-cache.left],cache.endPos,endHz,voice.ceiling);
            cache.steady=0;
            cache.hz=0;
            cache.moving=true;
        }
        float nextVoice(unsigned ramp) noexcept {
            if (!curve) cycleCache.moving=false;
            if (curve || (glideTotal && !waiting())) {
                const double extra=curveOffset();
                voice.step=targetStep*std::exp2((offset()+extra)/12.);
                if (curve) {
                    trackEnvelope();
                    if (curveAge>=curve->end) curve=nullptr;
                    else {
                        ++curveAge;
                        if (point+1<curve->points.size() && curveAge>=curve->points[point+1].frame)
                            ++point;
                    }
                }
            }
            if (glideTotal && !waiting()) {
                entrySource=0;
                if (glideAge<glideTotal) ++glideAge;
                else glideTotal=0;
            }
            if (outgoing.sample.pcm || outgoing.fade) {
                if (alignedRatio) outgoing.step=voice.step*alignedRatio;
                voice.residual=outgoing.next(ramp);
            }
            float value=voice.next(ramp,&cycleCache);
            if (levelCurve) {
                const auto& points=levelCurve->points;
                const auto& left=points[levelIndex];
                double gain=left.gain;
                if (levelIndex+1<points.size()) {
                    const auto& right=points[levelIndex+1];
                    gain+=(right.gain-left.gain)*double(levelAge-left.frame)/(right.frame-left.frame);
                    if (++levelAge==right.frame) ++levelIndex;
                }
                value*=float(gain);
                if (!voice.sample.pcm && !voice.fade) levelCurve=nullptr;
            }
            if (accentAge<accent.end) {
                const double g=accent.gain(accentAge++);
                value*=float(scaleAccent ? 1.+(g-1.)*depth : g);
            }
            if (closing) {
                value*=float(closureLeft)/ramp;
                if (closureLeft) --closureLeft;
            }
            if (spliceLeft) {
                const bool first=spliceLeft==spliceLength;
                if (first) spliceDelta=lastVoice-value;
                const float t=float(spliceLeft--)/spliceLength;
                value=first ? lastVoice : value+spliceDelta*(t*t*(3-2*t));
            }
            lastVoice=value;
            if (!voice.fade && !voice.overlap && (outgoing.sample.pcm || outgoing.fade)) outgoing={};
            return value;
        }
        float bend=0, expression=1, target=1;
        unsigned remaining=0;
        bool pedal=false, deferred=false;
        void noteOff(unsigned ramp) noexcept {
            if (fricative.sample.pcm) fricative.stop(ramp);
            if (pedal) deferred=true;
            else {
                voice.release(ramp);
                if (!voice.sample.pcm) outgoing={};
            }
        }
    };
    std::array<Channel,16> channels{};
    unsigned rate=48000, ramp=144;
    // Deliberately survives reset. Zero never identifies a playing attack.
    std::uint64_t lastAttack=0;

    bool valid(const VocalEvent& e,bool timed=false) const noexcept {
        if ((e.scaleCurve && !e.curve) || (e.scaleAccent && !e.accent.rate) ||
            (e.depthFrames && (e.action!=VocalAction::gestureDepth || e.depthFrames>rate))) return false;
        if (e.spectrum && (e.action!=VocalAction::on || e.value<=0 || e.elapsed || e.fraction ||
            e.currentCycles || e.targetLoop.pcm || !e.spectrum->matches(e.sample) ||
            e.overlap>e.spectrum->onset || (e.alignVowel && e.spectrum->onset))) return false;
        if (e.alignVowel && (e.action!=VocalAction::on || e.value<=0 || !e.sample.blend ||
            e.sample.root<36 || e.sample.root>96 || e.key!=e.sample.root || e.sample.includesAir ||
            e.sample.loopStart<1600 || e.elapsed || e.fraction || e.overlap || e.currentCycles ||
            e.curveSource || e.entrySource || e.targetLoop.pcm)) return false;
        if (!e.stress.valid() || (e.stress.duration48 && (e.accent.rate || e.elapsed ||
            e.action!=VocalAction::on || e.value<=0 || !e.sample.blend))) return false;
        if (!e.accent.valid() || (e.accent.rate && (e.accent.rate!=rate ||
            e.action!=VocalAction::on || e.value<=0 || e.elapsed || (!timed && !e.sample.blend)))) return false;
        if (e.curveSource && (e.action!=VocalAction::on || !e.sample.blend || e.elapsed ||
                              e.curveSource>=e.sample.loopStart || e.curveSource<e.overlap))
            return false;
        if (e.curve && (e.action!=VocalAction::on || e.value<=0 || e.elapsed || (!timed && !e.sample.blend) ||
                        e.curve->rate!=rate || e.curve->points.empty() || e.curve->begin>=e.curve->end)) return false;
        if (e.entrySource && (!e.entryCents || e.entrySource>=e.sample.loopStart ||
                              e.entrySource<e.overlap)) return false;
        if (e.entryCents && (!e.glideFrames || e.releaseGap || e.entryCents < -1200 || e.entryCents>1200))
            return false;
        if (e.releaseGap && (!e.glideFrames || e.releaseGap>9600)) return false;
        if (e.glideFrames && (e.action!=VocalAction::on || e.value<=0 || !e.sample.blend || e.elapsed || (e.overlap && !e.entrySource) ||
                              e.currentCycles || e.glideFrames>(e.entryCents ? 96000u : 9600u))) return false;
        if ((e.currentCycles || e.previousCycles) &&
            (!e.currentCycles || !e.previousCycles || !e.sample.blend || e.sample.loopStart ||
             e.action!=VocalAction::on || e.value<=0 || e.elapsed)) return false;
        if (e.blendElapsed && (e.delayFrames || e.blendElapsed>=e.blendFrames)) return false;
        if (e.targetLoop.pcm || e.delayFrames || e.blendFrames) {
            const auto& a=e.sample;
            const auto& b=e.targetLoop;
            if (e.action!=VocalAction::on || e.value<=0 || !a.blend || !b.pcm ||
                e.blendFrames<2 || a.frames!=b.frames || a.origin!=b.origin ||
                a.root!=b.root || a.rootOffset!=b.rootOffset || a.includesAir!=b.includesAir ||
                a.loopStart!=b.loopStart || a.loopEnd!=b.loopEnd || a.blend!=b.blend) return false;
        }
        if (e.channel<1 || e.channel>16 || e.key<0 || e.key>127 || !std::isfinite(e.value)) return false;
        if (!(e.fraction>=0 && e.fraction<1) ||
            (e.fraction && (e.action!=VocalAction::on || e.sample.blend || e.overlap))) return false;
        if ((e.join || e.overlap) && (e.action!=VocalAction::on || e.value<=0)) return false;
        if (e.overlap && (e.elapsed || e.overlap<2 || !e.sample.blend ||
                          e.overlap>e.sample.loopStart)) return false;
        if (e.noteId < -1 || (e.noteId!=-1 && e.action!=VocalAction::on &&
                              e.action!=VocalAction::off && e.action!=VocalAction::noteLevel)) return false;
        switch(e.action) {
        case VocalAction::on:
        case VocalAction::air:
            if (e.action==VocalAction::on && e.value==0) return true;
            return e.value>=0 && e.value<=1 && e.sample.pcm && e.sample.validLoop() &&
                   !(e.action==VocalAction::air && e.sample.blend) &&
                   (e.sample.blend || e.elapsed<e.sample.frames) &&
                   e.sample.root>=0 && e.sample.root<=127 && std::abs(e.sample.rootOffset)<=.5 &&
                   e.sample.root+e.sample.rootOffset>=0 && e.sample.root+e.sample.rootOffset<=127;
        case VocalAction::noteLevel: return e.noteId>=0 && e.value>=0 && e.value<=1;
        case VocalAction::gestureDepth:
        case VocalAction::expression: return e.value>=0 && e.value<=1;
        case VocalAction::pedal: return e.value==0 || e.value==1;
        case VocalAction::bend: return std::abs(e.value)<=24;
        case VocalAction::release:
        case VocalAction::off:
        case VocalAction::airStop:
        case VocalAction::stop: return true;
        }
        return false;
    }
    double playbackStep(int key,const VocalSample& sample,float bend) const noexcept {
        return 48000./rate*std::exp2((key-sample.root+bend-sample.rootOffset)/12.);
    }
    void apply(const VocalEvent& e) noexcept {
        auto& c=channels[e.channel-1];
        switch(e.action) {
        case VocalAction::gestureDepth:
            if (c.depthTarget==e.value && (e.depthFrames || !c.depthRemaining)) return;
            c.depthTarget=e.value;
            c.depthRemaining=e.depthFrames;
            if (!e.depthFrames) c.depth=e.value;
            if (c.scaleCurve) c.cycleCache.moving=false;
            return;
        case VocalAction::airStop: c.air.stop(ramp); return;
        case VocalAction::stop: c={}; return;
        case VocalAction::pedal:
            c.pedal=e.value!=0;
            if (!c.pedal && c.deferred) {
                c.deferred=false;
                c.noteOff(ramp);
            }
            return;
        case VocalAction::release:
            c.sinceOff=9601;
            c.noteOff(ramp); c.air.stop(ramp); return;
        case VocalAction::off:
            if (c.voice.matches(e)) c.keyUp(ramp);
            return;
        case VocalAction::noteLevel:
            // Keep CC11 and the outgoing overlap independent of this note.
            if (c.voice.matches(e)) {
                c.voice.levelTarget=e.value;
                c.voice.levelRemaining=ramp;
            }
            return;
        case VocalAction::expression:
            c.target=e.value; c.remaining=ramp; return;
        case VocalAction::air:
            if (!c.voice.sample.includesAir && e.value>0) {
                c.air.start(e,ramp);
                c.air.step=48000./rate;
            }
            return;
        case VocalAction::bend: c.bend=e.value; break;
        case VocalAction::on:
            if (e.value==0) {
                if (c.voice.matches(e)) c.keyUp(ramp);
                return;
            }
            if (e.sample.includesAir) c.air.stop(ramp);
            c.beginGlide(e);
            c.start(e,ramp,rate);
            c.attack=lastAttack==UINT64_MAX ? 0 : ++lastAttack;
            break;
        }
        if (c.voice.key>=0)
            c.targetStep=c.voice.step=playbackStep(c.voice.key,c.voice.sample,c.bend);
        if (c.followPitch && c.outgoing.sample.pcm)
            c.outgoing.step=playbackStep(c.outgoing.key,c.outgoing.sample,c.bend);
    }
public:
    bool reset(unsigned hz) noexcept {
        if (hz!=44100 && hz!=48000 && hz!=96000) return false;
        for (auto& channel:channels) channel={};
        rate=hz; ramp=(3*hz+500)/1000;
        return true;
    }
    // Audio thread, between adjacent sample spans. Dispatch a controller
    // or note at the current boundary before another event at the same time.
    bool dispatch(const VocalEvent& e) noexcept {
        if (e.offset || !valid(e)) return false;
        apply(e);
        return true;
    }

    // Start a new attack only on the matching sounding, physically held note.
    // Unlike articulate(), restart the attack controls and use the new velocity.
    bool retriggerHeld(const VocalEvent& e) noexcept {
        if (e.offset || e.action!=VocalAction::on || e.value<=0 || !valid(e)) return false;
        const auto& c=channels[e.channel-1];
        if (!c.voice.matches(e) || !c.voice.sample.pcm || c.voice.released || c.deferred)
            return false;
        apply(e);
        return true;
    }

    // Validate the complete replacement before changing the sounding lane.
    bool retriggerExpressive(const VocalEvent& e,const VocalAttackControls& controls) noexcept {
        const auto* level=controls.level;
        const auto& accent=controls.accent;
        if (level ? (level->hz!=rate || controls.levelElapsed>=level->points.back().frame)
                  : controls.levelElapsed!=0) return false;
        if (!accent.valid() || (accent.rate ?
            (accent.rate!=rate || e.accent.rate || controls.accentElapsed>=accent.end) :
            (controls.accentElapsed || controls.scaleAccent))) return false;
        if (!retriggerHeld(e)) return false;
        auto& c=channels[e.channel-1];
        if (level) bindLevel(c,*level,controls.levelElapsed);
        if (accent.rate) {
            c.accent=accent;
            c.accentAge=controls.accentElapsed;
            c.scaleAccent=controls.scaleAccent;
        }
        return true;
    }

    // Audio thread. Silence only the held voice over the normal 3 ms ramp.
    // Keep its identity, pitch clock and controls until the next articulation.
    bool closeVowel(unsigned channel,int key,std::int32_t noteId=-1) noexcept {
        if (!channel || channel>channels.size() || key<0 || key>127) return false;
        auto& c=channels[channel-1];
        if (c.closing || c.deferred || !c.voice.sample.pcm || c.voice.released ||
            c.voice.key!=key || c.voice.noteId!=noteId) return false;
        c.closing=true;
        c.closureLeft=ramp;
        return true;
    }

    // Audio thread. The noise clock is independent of bend and vibrato.
    bool holdFricative(unsigned channel,int key,const VocalFricative& sound,
                       std::int32_t noteId=-1) noexcept {
        if (!sound.ready() || !closeVowel(channel,key,noteId)) return false;
        auto& c=channels[channel-1];
        VocalEvent e{0,channel,VocalAction::on,key,c.voice.level,sound.loop,sound.loop.loopStart,noteId};
        c.fricative.start(e,ramp);
        c.fricative.step=48000./rate;
        return true;
    }

    // Continue the held note with a new prepared phone, without a new attack.
    // Preserve the owner, gain ramp, expression, bend and pedal. The caller
    // retains both packets through the same bounded join used for legato.
    bool articulate(const VocalEvent& phone,bool keepGlide=true) noexcept {
        return changePhone(phone,keepGlide,false,false);
    }
private:
    bool validSplice(const VocalEvent& phone,unsigned frames,bool timed=false) const noexcept {
        return frames && frames<=rate*6/1000 && !phone.offset && phone.action==VocalAction::on &&
            phone.value>0 && !phone.overlap && !phone.currentCycles && !phone.previousCycles &&
            !phone.alignVowel && valid(phone,timed);
    }
    bool validDuration(const VocalEvent& phone,unsigned frames,unsigned duration) const noexcept {
        return duration && duration>=frames && duration<=rate*60 && !phone.sample.blend &&
            !phone.elapsed && !phone.fraction && !phone.targetLoop.pcm && !phone.spectrum &&
            !phone.sample.includesAir && !phone.stress.duration48;
    }
public:
    // Transition from the last voice sample without keeping a second
    // oscillator. Explicit packet overlap and phase joins are separate modes.
    bool splicePhone(const VocalEvent& phone,unsigned frames,bool newAttack=false) noexcept {
        return validSplice(phone,frames) && startSplice(phone,frames,newAttack);
    }
private:
    bool startSplice(const VocalEvent& phone,unsigned frames,bool newAttack) noexcept {
        auto& c=channels[phone.channel-1];
        const bool sounding=c.voice.sample.pcm || c.voice.fade || c.spliceLeft;
        if (newAttack) apply(phone);
        else if (!changePhone(phone,true,false,true)) return false;
        if (sounding) {
            c.outgoing={};
            c.voice.fade=0;
            c.spliceLeft=c.spliceLength=frames;
        }
        return true;
    }
public:
    // Between spans on the audio thread. Preserve the next source position,
    // oscillator phase and note identity. Host frames count from this boundary.
    bool retimePhone(unsigned channel,int key,unsigned remainingFrames,
                     std::int32_t noteId=-1) noexcept {
        if (!channel || channel>channels.size() || !remainingFrames || remainingFrames>rate*60)
            return false;
        auto& c=channels[channel-1];
        auto& lane=c.voice;
        if (!lane.sample.pcm || lane.key!=key || lane.noteId!=noteId ||
            lane.released || c.deferred) return false;
        if (!lane.retime(remainingFrames)) return false;
        if (!lane.timedLength) c.cycleCache.moving=false;
        return true;
    }
    // Unpitched recording on the same note clock. Hold the key silently
    // after the finite sound so a vowel can enter without another attack.
    bool spliceTimedPhone(const VocalEvent& phone,unsigned frames,unsigned duration,
                          bool newAttack=false) noexcept {
        if (!validDuration(phone,frames,duration) || !validSplice(phone,frames,true) ||
            !startSplice(phone,frames,newAttack)) return false;
        auto& lane=channels[phone.channel-1].voice;
        lane.timedLength=duration;
        lane.timedAge=0;
        return true;
    }
    bool articulateStressed(const VocalEvent& phone,bool keepGlide=true) noexcept {
        return changePhone(phone,keepGlide,true,false);
    }
    // Bind once immediately after a successful attack. Use the elapsed
    // note time on a retrigger. Articulation retains the cursor.
    bool setNoteLevelCurve(unsigned channel,int key,std::int32_t id,const VocalLevelCurve& curve,
                           uint32_t elapsed=0) noexcept {
        if (!channel || channel>channels.size() || curve.hz!=rate ||
            elapsed>=curve.points.back().frame) return false;
        auto& c=channels[channel-1];
        if (c.voice.key!=key || c.voice.noteId!=id || !c.voice.sample.pcm ||
            c.voice.released || c.deferred || c.levelCurve) return false;
        bindLevel(c,curve,elapsed);
        return true;
    }

    // At an accepted attack, before rendering. The note clock includes
    // elapsed finite consonants. Stress remains local to each nucleus.
    bool setNoteAccent(unsigned channel,int key,std::int32_t id,const VocalAccent& envelope,
                       uint32_t elapsed,bool scale=false) noexcept {
        if (!channel || channel>channels.size() || envelope.rate!=rate ||
            !envelope.valid() || elapsed>=envelope.end) return false;
        auto& c=channels[channel-1];
        if (c.voice.key!=key || c.voice.noteId!=id || !c.voice.sample.pcm ||
            c.voice.released || c.deferred || c.accent.rate) return false;
        c.accent=envelope;
        c.accentAge=elapsed;
        c.scaleAccent=scale;
        return true;
    }

    // Opt-in overlap of a note accent and lexical stress.
    bool articulateLayered(const VocalEvent& phone,bool carryStress,bool keepGlide=true) noexcept {
        return changePhone(phone,keepGlide,carryStress,true);
    }
private:
    static void bindLevel(Channel& c,const VocalLevelCurve& curve,uint32_t elapsed) noexcept {
        const auto& points=curve.points;
        const auto it=std::upper_bound(points.begin(),points.end(),elapsed,
            [](uint32_t f,const auto& p){ return f<p.frame; });
        c.levelIndex=unsigned(it-points.begin()-1);
        c.levelAge=elapsed;
        c.levelCurve=&curve;
    }
    bool changePhone(const VocalEvent& phone,bool keepGlide,bool carryStress,bool layered) noexcept {
        if (phone.accent.rate || phone.curve || phone.glideFrames || phone.offset || phone.action!=VocalAction::on || phone.value<=0 || !valid(phone))
            return false;
        auto& c=channels[phone.channel-1];
        if (!layered && phone.stress.duration48 && c.accentAge<c.accent.end) return false;
        if (!c.voice.matches(phone) || !c.voice.sample.pcm || c.voice.released || c.deferred)
            return false;
        const auto age=c.voice.stressAge;
        const auto& active=c.voice.stress;
        if (carryStress && (!active.duration48 || active.kind!=phone.stress.kind ||
            active.begin48!=phone.stress.begin48 || active.duration48!=phone.stress.duration48 ||
            double(age)*c.voice.clock>=active.begin48+active.duration48)) return false;
        auto next=phone;
        next.join=true;
        next.value=c.voice.level;
        const auto target=c.voice.levelTarget;
        const auto remaining=c.voice.levelRemaining;
        if (next.sample.includesAir) c.air.stop(ramp);
        // Never carry an unplayed marker into a different packet.
        if (!keepGlide || c.entrySource) c.glideAge=c.glideTotal=c.entrySource=0;
        c.curveSource=next.curveSource;
        c.start(next,ramp,rate);
        if (carryStress) c.voice.stressAge=age;
        c.voice.levelTarget=target;
        c.voice.levelRemaining=remaining;
        c.targetStep=c.voice.step=playbackStep(next.key,next.sample,c.bend);
        if (c.followPitch && c.outgoing.sample.pcm)
            c.outgoing.step=playbackStep(c.outgoing.key,c.outgoing.sample,c.bend);
        return true;
    }
public:
    // Next input pitch, including bend. This is a control value, not an F0 measurement.
    bool pitch(unsigned channel,double& midi,uint32_t& remaining) const noexcept {
        if (!channel || channel>channels.size()) return false;
        const auto& c=channels[channel-1];
        if (!c.voice.sample.pcm || c.voice.released || c.deferred) return false;
        midi=double(c.voice.key)+c.bend+c.offset();
        midi+=c.curveOffset();
        remaining=c.glideTotal ? c.glideTotal-c.glideAge : 0;
        return true;
    }
    // Audio thread only. Tokens are scoped to this player instance.
    std::uint64_t attackGeneration(unsigned channel,std::int32_t noteId) const noexcept {
        if (!channel || channel>channels.size() || noteId<0) return 0;
        const auto& c=channels[channel-1];
        return c.voice.sample.pcm && c.voice.noteId==noteId ? c.attack : 0;
    }
    // Audio thread only. A join may keep a predecessor alive after retrigger.
    bool referencesPacket(const unsigned char* pcm) const noexcept {
        if (!pcm) return false;
        const auto holds=[pcm](const Lane& lane) {
            return lane.sample.pcm==pcm || lane.incoming.pcm==pcm;
        };
        for (const auto& c:channels)
            if (holds(c.voice) || holds(c.outgoing) || holds(c.air) || holds(c.fricative)) return true;
        return false;
    }
private:
    friend class VocalHandoff;
    bool canReplace(unsigned channel,std::int32_t noteId,const VocalSample& expected,
                    const VocalSample& next) const noexcept {
        if (!channel || channel>channels.size() || noteId<0) return false;
        auto& c=channels[channel-1];
        auto& lane=c.voice;
        const auto& old=lane.sample;
        if (lane.spectrum || !old.pcm || !next.pcm || old.pcm!=expected.pcm || old.pcm==next.pcm ||
            lane.noteId!=noteId || lane.transition || lane.fade || lane.overlap ||
            c.outgoing.sample.pcm || c.deferred || old.blend || next.blend ||
            !next.validLoop() || old.frames!=next.frames || old.origin!=next.origin ||
            old.root!=next.root || old.rootOffset!=next.rootOffset ||
            old.includesAir!=next.includesAir) return false;
        const unsigned length=(15*rate+500)/1000;
        return lane.pos+(length-1)*lane.step<old.frames;
    }
    void beginReplacement(unsigned channel,const VocalSample& next) noexcept {
        auto& lane=channels[channel-1].voice;
        lane.incoming=next;
        lane.transition=lane.duration=(15*rate+500)/1000;
    }
public:
    // Audio thread, between process calls. Host pins both prepared one-shots
    // through reset and verifies their score/voice binding before publication.
    bool replacePacket(unsigned channel,std::int32_t noteId,const VocalSample& expected,
                       const VocalSample& next) noexcept {
        if (!canReplace(channel,noteId,expected,next)) return false;
        beginReplacement(channel,next);
        return true;
    }
    // Set the absolute playback offset from a one-shot attack in host frames.
    // Only for untransposed baked PCM, with channel bend reset to zero.
    bool seekPacket(VocalEvent& e,std::uint64_t hostFrames) const noexcept {
        if (!valid(e) || e.action!=VocalAction::on || e.value<=0 || e.sample.blend ||
            e.overlap || e.key!=e.sample.root || e.sample.rootOffset ||
            hostFrames>UINT64_MAX/48000) return false;
        const auto ticks=hostFrames*48000;
        if (ticks/rate>=e.sample.frames) return false;
        e.elapsed=unsigned(ticks/rate);
        e.fraction=double(ticks%rate)/rate;
        return true;
    }

    // Schedule before block partitioning. Source time is absolute at 48 kHz,
    // target and returned attack are absolute host frames. Ignore e.offset.
    // Keep bend constant from attack to vowel. Never truncate a pickup.
    bool planAttack(std::uint64_t& attack,const VocalEvent& e,std::uint64_t sourceVowel,
                    std::uint64_t target,float bend=0) const noexcept {
        return planBentAttack(attack,e,sourceVowel,target,bend,nullptr,0);
    }

    // Control thread. Integrate the playback steps backwards from the vowel.
    // Equal timestamps use the last value, as in process(). Events at the
    // target affect its output sample but not the distance leading up to it.
    bool planBentAttack(std::uint64_t& attack,const VocalEvent& e,std::uint64_t sourceVowel,
                        std::uint64_t target,float initial,const VocalBendPoint* points,
                        std::size_t count) const noexcept {
        const auto& sample=e.sample;
        if (e.action!=VocalAction::on || !valid(e) || e.value<=0 ||
            e.accent.rate || e.curve || (e.glideFrames && !e.entrySource) || !(std::abs(initial)<=24) || sourceVowel<sample.origin ||
            count>4096 || (count && !points)) return false;
        // A sustained nucleus may start at frame zero with no pickup.
        // Later loop positions remain ambiguous and cannot anchor attacks.
        const auto relative=sourceVowel-sample.origin;
        if ((e.entrySource && relative>e.entrySource) || relative>=sample.frames || relative<e.elapsed+e.fraction || relative<e.overlap ||
            (sample.blend && relative!=0 && relative>=sample.loopStart)) return false;
        for (std::size_t i=0;i<count;++i)
            if (!(std::abs(points[i].semitones)<=24) ||
                (i && points[i].frame<points[i-1].frame)) return false;

        double remaining=double(relative-e.elapsed)-e.fraction;
        auto end=target;
        for (std::size_t i=count;;--i) {
            const auto begin=i ? points[i-1].frame : 0;
            if (begin<=end) {
                const double step=e.spectrum ? 48000./rate : playbackStep(e.key,sample,i ? points[i-1].semitones : initial);
                const double distance=double(end-begin)*step;
                if (remaining<=distance || !i) {
                    const auto lead=std::uint64_t(std::round(remaining/step));
                    if (lead>end-begin) return false;
                    attack=end-lead;
                    return true;
                }
                remaining-=distance;
                end=begin;
            }
            if (!i) return false;
        }
    }
private:
    friend class VocalPolyphony;
    friend class VocalLine;
    float renderFrame(float* first=nullptr) noexcept {
        if (first) *first=0;
        float sum=0;
        for (auto& c:channels) {
            if (c.sinceOff<=9600) ++c.sinceOff;
            if (c.depthRemaining) {
                c.depth+=(c.depthTarget-c.depth)/c.depthRemaining;
                if (!--c.depthRemaining) c.depth=c.depthTarget;
            }
            if (c.remaining) {
                c.expression+=(c.target-c.expression)/c.remaining;
                --c.remaining;
            }
            if (c.voice.key>=0 || c.voice.fade || c.spliceLeft || c.air.key>=0 || c.air.fade ||
                c.fricative.sample.pcm || c.fricative.fade) {
                float value=c.nextVoice(ramp)+c.air.next(ramp);
                if (c.fricative.sample.pcm || c.fricative.fade) value+=c.fricative.next(ramp);
                const auto contribution=c.expression*value;
                if (first && &c==channels.data()) *first=contribution;
                sum+=contribution;
            }
        }
        return sum;
    }
public:
    // Rejected batches leave both playback and the caller's destination untouched.
    bool process(float* out,unsigned frames,const VocalEvent* events,std::size_t count) noexcept {
        if (!out || !frames || (count && !events) || count>4096) return false;
        for (std::size_t i=0;i<count;++i)
            if (!valid(events[i]) || events[i].offset>=frames ||
                (i && events[i].offset<events[i-1].offset)) return false;
        std::size_t j=0;
        for (unsigned i=0;i<frames;++i) {
            while (j<count && events[j].offset==i) apply(events[j++]);
            out[i]=std::clamp(renderFrame(),-1.f,1.f);
        }
        return true;
    }
};
} // namespace ostf::singing
