// SPDX-License-Identifier: MIT
#pragma once
#include "vowel_spectrum.hpp"
#include "bank_note.hpp"

namespace ostf::singing {

// Worker-side proposal for a single isolated consonant + vowel recording.
// All markers are relative to the untrimmed 48 kHz packet. The caller
// retains the bytes and approves the proposed tuning and markers.
struct RecordedArticulation {
    enum class Issue { none, packet, boundary, silent, periodicity };
    Issue issue=Issue::packet;
    VocalSample sample{};
    unsigned attack48=0,voiced48=0,stable48=0,last48=0;

    static RecordedArticulation analyze(const unsigned char* packet,std::size_t bytes,
                                        unsigned protected48=0) {
        RecordedArticulation result;
        auto src=VocalSample::prepare(packet,bytes,0,false);
        if (!src.pcm || src.origin || src.frames>192000 || src.frames<3600) return result;
        if (protected48>src.frames-2880) {
            result.issue=Issue::boundary;
            return result;
        }
        double peak=0;
        for (unsigned i=protected48;i<src.frames;++i)
            peak=std::max(peak,std::abs(double(src.at(i))));
        if (peak<.001) {
            result.issue=Issue::silent;
            return result;
        }
        result.issue=Issue::periodicity;
        // Remove DC and use normalized correlation over adjacent windows.
        // Search for the shortest strong peak, then refine at source rate.
        constexpr unsigned hop=240,span=960;
        auto correlate=[&](unsigned pos,unsigned lag,unsigned stride) {
            double xx=0,yy=0,xy=0,sx=0,sy=0;
            for (unsigned j=0;j<span;j+=stride) {
                const double x=src.at(pos+j),y=src.at(pos+j+lag);
                sx+=x; sy+=y; xx+=x*x; yy+=y*y; xy+=x*y;
            }
            const double n=span/stride;
            xx-=sx*sx/n;
            yy-=sy*sy/n;
            if (std::min(xx,yy)<n*std::max(1.e-7,peak*peak*.0004)) return 0.;
            return (xy-sx*sy/n)/std::sqrt(xx*yy);
        };
        std::vector<unsigned> periods;
        for (unsigned at=protected48;at+span+744<=src.frames;at+=hop) {
            std::array<double,125> corr{};
            double best=0;
            for (unsigned k=9;k<=124;++k) {
                corr[k]=correlate(at,k*6,6);
                best=std::max(best,corr[k]);
            }
            unsigned lag=0;
            for (unsigned k=10;k<124;++k) {
                // A period halfway between coarse bins may score lower than
                // its octave. Apply the relative threshold after refinement.
                if (corr[k]<.68 || corr[k]<=corr[k-1] || corr[k]<corr[k+1]) continue;
                double score=.68;
                for (unsigned j=k*6-4;j<=k*6+4;++j) {
                    const double r=correlate(at,j,2);
                    if (r>score) { score=r; lag=j; }
                }
                if (lag && score>=.93*best) break;
                lag=0;
            }
            periods.push_back(lag);
        }
        // Select a sustained run. A separated transient must not move the
        // onset into the noisy prefix. Allow one missing analysis window.
        unsigned begin=0,end=0;
        for (unsigned i=0;i<periods.size();++i) {
            if (!periods[i]) continue;
            unsigned last=i;
            for (unsigned j=i+1;j<periods.size() && j<=last+2;++j) {
                if (!periods[j]) continue;
                const double ratio=double(periods[j])/periods[i];
                if (ratio<.76 || ratio>1.32) break;
                last=j;
            }
            if (last+1-i>end-begin) { begin=i; end=last+1; }
        }
        if (end-begin<5) return result;
        std::vector<unsigned> voiced;
        for (unsigned i=begin;i<end;++i) if (periods[i]) voiced.push_back(periods[i]);
        if (voiced.size()<4) return result;
        std::sort(voiced.begin(),voiced.end());
        const auto period=voiced[voiced.size()/2];
        const double midi=69+12*std::log2(48000./(440*period));
        if (midi<36 || midi>96) return result;
        const auto first=protected48+begin*hop;
        const auto last=protected48+(end-1)*hop+span;
        const auto stable=first+std::max(480u,2*period);
        if (stable+period>=last || last-first<2880 ||
            last-first<4*(std::ceil(1.32*period)+1)) return result;
        double front=0;
        for (unsigned i=0;i<first;++i) front=std::max(front,std::abs(double(src.at(i))));
        unsigned attack=0;
        while (attack<first && std::abs(src.at(attack))<std::max(.001,.025*front)) ++attack;
        src.root=int(std::round(midi));
        src.rootOffset=midi-src.root;
        src.loopStart=stable;
        src.loopEnd=last+period;
        src.blend=period;
        if (!src.validLoop()) return result;
        result.issue=Issue::none;
        result.sample=src;
        result.attack48=attack>96?attack-96:0;
        result.voiced48=first;
        result.stable48=stable;
        result.last48=last;
        return result;
    }

    // Worker only. Reuse the approved analysis without detecting a new
    // root after trimming. A successful result borrows the destination.
    RecordedArticulation fitGate(const unsigned char* packet,std::size_t bytes,
                                 unsigned gate48,bool linked,BankNote::Pickup& destination,
                                 bool allowCompression=false) const {
        const auto raw=VocalSample::prepare(packet,bytes,0,false);
        if (issue!=Issue::none || !raw.pcm || raw.pcm!=sample.pcm ||
            raw.frames!=sample.frames || raw.origin || packet==destination.packet.data() ||
            !sample.validLoop() || !sample.blend || attack48>voiced48 ||
            voiced48>=sample.loopStart || voiced48>=stable48 || stable48>=last48 ||
            last48>=raw.frames || gate48<964)
            throw std::invalid_argument("invalid recorded gate");
        // On a short joined note consume the complete approved lead-in.
        unsigned budget=gate48/2;
        if (linked && gate48<=7200) budget=std::min(budget,voiced48-attack48);
        auto next=BankNote::fitPickup(packet,bytes,voiced48,voiced48,attack48,budget,allowCompression);
        const unsigned removed=voiced48-next.pre;
        auto result=*this;
        result.attack48-=next.trimmed;
        result.voiced48-=removed;
        result.stable48-=removed;
        result.last48-=removed;
        result.sample.frames-=removed;
        result.sample.loopStart-=removed;
        result.sample.loopEnd-=removed;
        destination=std::move(next);
        result.sample.pcm=destination.packet.data()+24;
        return result;
    }
};
} // namespace ostf::singing
