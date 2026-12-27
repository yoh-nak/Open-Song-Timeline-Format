// SPDX-License-Identifier: MIT
#pragma once
#include "vocal_sample.hpp"

namespace ostf::singing {

// Worker only. Host verifies singer, tuning, phonetic identity and voiced
// ranges. All markers are local 48 kHz frames, end exclusive, no pickup.
struct RecordedNasal {
    struct Span {
        const unsigned char* packet;
        std::size_t bytes;
        unsigned key,begin,end;
    };
    enum class Issue { applied, key, packet, range, attack, phase, sustain, limit };
    std::vector<unsigned char> packet;
    unsigned key=0,vowel=0,end=0,offset=0;

    Issue prepare(const Span& body,const Span* attack=nullptr) {
        if (body.key<36 || body.key>96 || (attack && attack->key!=body.key)) return Issue::key;
        auto read=[](const Span& span,VocalSample& out) {
            out=VocalSample::prepare(span.packet,span.bytes,int(span.key),false);
            if (!out.pcm || out.origin || out.frames>192000) return Issue::packet;
            if (span.end>out.frames || span.begin>=span.end) return Issue::range;
            return Issue::applied;
        };
        VocalSample tail,head;
        auto status=read(body,tail);
        if (status!=Issue::applied) return status;
        const auto length=body.end-body.begin;
        if (length<4800) return Issue::sustain;
        unsigned prefix=0,skip=0;
        constexpr unsigned fade=240;
        if (attack) {
            status=read(*attack,head);
            if (status!=Issue::applied) return status;
            prefix=attack->end-attack->begin;
            if (prefix<480 || prefix>4800) return Issue::attack;
            // Match the final 5 ms against at most one period of the body.
            // Keep the requested prefix length even when the best phase shifts.
            const double hz=440*std::exp2((int(body.key)-69)/12.);
            const auto search=std::min(unsigned(std::ceil(48000/hz)),length-4800);
            double best=-1;
            for (unsigned shift=0;shift<=search;++shift) {
                double xx=0,yy=0,xy=0;
                for (unsigned i=0;i<fade;++i) {
                    const double x=head.at(attack->end-fade+i),y=tail.at(body.begin+shift+i);
                    xx+=x*x;yy+=y*y;xy+=x*y;
                }
                if (std::min(xx,yy)<fade*1.e-8) continue;
                const auto similarity=xy/std::sqrt(xx*yy);
                if (similarity>best) {best=similarity;skip=shift;}
            }
            if (best<.25) return Issue::phase;
        }
        const unsigned start=attack?prefix-fade:0;
        const unsigned frames=start+length-skip;
        if (frames>192000) return Issue::limit;
        if (!tail.sustainVowel(body.begin+skip,body.end).pcm) return Issue::sustain;
        std::vector<unsigned char> next(24+frames*2);
        std::memcpy(next.data(),body.packet,24);
        for (unsigned i=0;i<4;++i) next[12+i]=uint8_t(frames>>(8*i));
        auto* pcm=next.data()+24;
        std::memcpy(pcm+2*start,tail.pcm+2*(body.begin+skip),2*(length-skip));
        auto write=[&](unsigned at,double x) {
            const auto word=uint16_t(std::lround(x*32768));
            pcm[2*at]=uint8_t(word);pcm[2*at+1]=uint8_t(word>>8);
        };
        auto smooth=[](double x){return x*x*(3-2*x);};
        if (attack) {
            std::memcpy(pcm,head.pcm+2*attack->begin,2*start);
            for (unsigned i=0;i<fade;++i) {
                const auto mix=smooth(double(i)/(fade-1));
                write(start+i,(1-mix)*head.at(attack->end-fade+i)+mix*tail.at(body.begin+skip+i));
            }
        }
        for (unsigned i=0;i<96;++i)
            write(i,smooth(double(i)/96)*(attack?head.at(attack->begin+i):tail.at(body.begin+i)));
        packet.swap(next);
        key=body.key;vowel=start;end=frames;offset=skip;
        return Issue::applied;
    }
};

// Worker-only pitch matching for a verified voiced prefix. The tuning of
// the following vowel says nothing about the pitch of these source frames.
struct RecordedNasalAttack {
    struct Source {
        const unsigned char* packet;
        std::size_t bytes;
        unsigned begin,end; // exclusive, strictly before or at the CV boundary
    };
    enum class Issue { applied, key, packet, range, pitch, unstable, shift, length, join };
    struct Result {
        Issue issue;
        double measured=0;
        RecordedNasal::Issue detail=RecordedNasal::Issue::applied; // only for join
    };

    static Result prepare(RecordedNasal& output,const RecordedNasal::Span& body,
                          const Source& source,unsigned frames) {
        if (body.key<36 || body.key>96) return {Issue::key};
        auto raw=VocalSample::prepare(source.packet,source.bytes,int(body.key),false);
        if (!raw.pcm || raw.origin || raw.frames>192000) return {Issue::packet};
        std::vector<unsigned char> bytes;
        const auto result=retune(bytes,raw,source,body.key,frames);
        if (result.issue!=Issue::applied) return result;
        const double root=result.measured;
        RecordedNasal::Span prefix{bytes.data(),bytes.size(),body.key,0,frames};
        auto status=output.prepare(body,&prefix);
        return {status==RecordedNasal::Issue::applied?Issue::applied:Issue::join,root,status};
    }
private:
    friend class RecordedEnglishSyllable;
    static Result estimate(const double* x,unsigned count) {
        if (count<1440) return {Issue::range};
        std::array<double,3> estimates{};
        for (unsigned i=0;i<3;++i) {
            estimates[i]=measure(x+i*(count-1200)/2);
            if (!estimates[i]) return {Issue::pitch};
        }
        std::sort(estimates.begin(),estimates.end());
        const double root=estimates[1];
        if (estimates[2]-estimates[0]>.5) return {Issue::unstable,root};
        return {Issue::applied,root};
    }
    static Result retune(std::vector<unsigned char>& bytes,VocalSample raw,const Source& source,
                         unsigned key,unsigned frames) {
        if (source.end>raw.frames || source.begin>=source.end ||
            source.end-source.begin<1440 || source.end-source.begin>4800) return {Issue::range};
        if (frames<480 || frames>4800) return {Issue::length};
        const unsigned count=source.end-source.begin;
        std::vector<double> x(count);
        for (unsigned i=0;i<count;++i) x[i]=raw.at(source.begin+i);
        const auto pitch=estimate(x.data(),count);
        if (pitch.issue!=Issue::applied) return pitch;
        const double root=pitch.measured;
        if (std::abs(key-root)>5.01) return {Issue::shift,root};
        const double step=std::exp2((key-root)/12.);
        if ((frames-1)*step>count-1) return {Issue::length,root};

        // Windowed sinc. Truncate and renormalize at the two verified
        // boundaries, never pull open-vowel samples into the closure.
        bytes.resize(24+2*frames);
        std::memcpy(bytes.data(),"OSTFPCM1",8);
        for (unsigned i=0;i<4;++i) bytes[8+i]=uint8_t(48000u>>(8*i));
        for (unsigned i=0;i<4;++i) bytes[12+i]=uint8_t(frames>>(8*i));
        constexpr double pi=3.141592653589793;
        const double cutoff=std::min(1.,1./step);
        for (unsigned i=0;i<frames;++i) {
            const double pos=i*step;
            double sum=0,weight=0;
            for (int j=std::max(0,int(pos)-11);j<=std::min(int(count)-1,int(pos)+12);++j) {
                const double t=pi*(j-pos),z=t*cutoff;
                const double w=(z==0?1.:std::sin(z)/z)*(1+std::cos(t/12));
                sum+=w*x[j];weight+=w;
            }
            auto word=uint16_t(std::clamp(std::lround(32768*sum/weight),-32768L,32767L));
            bytes[24+2*i]=uint8_t(word);bytes[25+2*i]=uint8_t(word>>8);
        }
        return {Issue::applied,root};
    }
    static double measure(const double* x) {
        constexpr unsigned n=720;
        std::array<double,481> corr{};
        double mean=0;
        for (unsigned i=0;i<1200;++i) mean+=x[i]/1200;
        for (unsigned lag=59;lag<=480;++lag) {
            double a=0,b=0,ab=0;
            for (unsigned i=0;i<n;++i) {
                const double p=x[i]-mean,q=x[i+lag]-mean;
                a+=p*p;b+=q*q;ab+=p*q;
            }
            if (std::min(a,b)>=n*1.e-6) corr[lag]=ab/std::sqrt(a*b);
        }
        const auto best=*std::max_element(corr.begin()+60,corr.end()-1);
        for (unsigned lag=60;lag<480;++lag) {
            const double a=corr[lag-1],b=corr[lag],c=corr[lag+1];
            if (b<.9 || b<best-.025 || a>=b || b<c) continue;
            const double period=lag+.5*(a-c)/(a-2*b+c);
            if (period<60 || period>480) return 0;
            return 69+12*std::log2(48000/period/440);
        }
        return 0;
    }
};
} // namespace ostf::singing
