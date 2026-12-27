// SPDX-License-Identifier: MIT
#pragma once
#include "vocal_player.hpp"
#include <utility>

namespace ostf::singing {

struct PitchGesture {
    enum class Kind { scoop, vibrato, fall };
    Kind kind;
    uint32_t begin,end; // half-open host frames relative to trigger
    double intensity=.5;
};

enum class GestureIssue { ok, clock, timing, kind, intensity, overlap, tooShort, limit };

// Worker only. Publish to a fresh curve and pin it for the voice lifetime.
// This is one interpretation of artistic intent. Never merge with authored pitch.
inline GestureIssue preparePitchGestures(VocalPitchCurve& out,uint32_t rate,
        uint32_t begin,uint32_t end,const std::vector<PitchGesture>& spans) {
    using Kind=PitchGesture::Kind;
    if (rate!=44100 && rate!=48000 && rate!=96000) return GestureIssue::clock;
    if (begin>=end || spans.empty()) return GestureIssue::timing;
    if (spans.size()>1024) return GestureIssue::limit;
    // Use separate linear lanes. A technique may start between samples
    // of another lane, so preserve the union of their breakpoints.
    using Point=VocalPitchCurve::Point;
    std::array<std::vector<Point>,3> lanes;
    std::array<uint32_t,3> last{begin,begin,begin};
    auto* lane=&lanes[0];
    auto put=[&](uint32_t frame,double cents) {
        auto& points=*lane;
        if (!points.empty() && points.back().frame==frame) points.back().cents=cents;
        else points.push_back({frame,cents});
    };
    uint32_t previous=begin;
    for (const auto& g:spans) {
        if (g.begin<begin || g.end>end || g.begin>=g.end) return GestureIssue::timing;
        if (g.kind!=Kind::scoop && g.kind!=Kind::fall && g.kind!=Kind::vibrato) return GestureIssue::kind;
        if (!(g.intensity>=0 && g.intensity<=1)) return GestureIssue::intensity;
        if (!g.intensity) continue;
        const auto kind=static_cast<unsigned>(g.kind);
        if (g.begin<previous || g.begin<last[kind]) return GestureIssue::overlap;
        previous=g.begin;
        last[kind]=g.end;
        lane=&lanes[kind];
        if (lane->empty()) put(begin,0);
        const double length=double(g.end-g.begin)/rate;
        if (length<.020 || (g.kind==Kind::vibrato && length<=.090)) return GestureIssue::tooShort;
        // A 2 ms grid in elapsed seconds, independent of tempo and render blocks.
        bool active=false;
        for (uint64_t i=0;;++i) {
            const auto delta=(i*rate+250)/500;
            if (delta>=g.end-g.begin) break;
            if (lane->size()>=4096) return GestureIssue::limit;
            const double t=double(delta)/rate,left=length-t;
            double cents;
            if (g.kind==Kind::vibrato) {
                const double depth=std::max(0.,std::min({1.,(t-.09)/.14,left/.03}));
                cents=65*depth*std::sin(6.283185307179586*5.4*t);
            } else {
                const bool scoop=g.kind==Kind::scoop;
                const double x=std::max(0.,1-(scoop?t/.12:left/std::min(.16,.45*length)));
                cents=(scoop?-140.:-180.)*x*x;
                if (scoop && g.begin>begin) cents*=std::min(1.,t/.01);
                if (g.end<end) cents*=std::min(1.,left/.01);
            }
            active|=cents!=0;
            put(g.begin+uint32_t(delta),g.intensity*cents);
        }
        if (!active) return GestureIssue::tooShort;
        if (g.end==end && g.kind!=Kind::vibrato) put(end-1,lane->back().cents);
        put(g.end,0);
    }
    VocalPitchCurve curve{{},rate,begin,end,true};
    std::array<size_t,3> cursor{};
    uint32_t frame=begin;
    for (;;) {
        if (curve.points.size()>=4096) return GestureIssue::limit;
        double cents=0;
        uint32_t next=end;
        for (size_t i=0;i<lanes.size();++i) {
            const auto& points=lanes[i];
            if (points.empty()) continue;
            auto& index=cursor[i];
            if (index+1<points.size() && points[index+1].frame==frame) ++index;
            const auto& left=points[index];
            double value=left.cents;
            if (index+1<points.size()) {
                const auto& right=points[index+1];
                next=std::min(next,right.frame);
                value+=(right.cents-left.cents)*double(frame-left.frame)/(right.frame-left.frame);
            }
            cents+=value;
        }
        curve.points.push_back({frame,cents});
        if (frame==end) break;
        frame=next;
    }
    out=std::move(curve);
    return GestureIssue::ok;
}

// Worker. Rebase a host-frame interval of an authored or generated curve
// for a new attack. Keep the interpolated right endpoint even though the
// sounding interval is half-open. Missing outer points hold their value.
inline GestureIssue slicePitchCurve(VocalPitchCurve& out,const VocalPitchCurve& src,
                                    uint32_t first,uint32_t end) {
    if (src.rate!=44100 && src.rate!=48000 && src.rate!=96000) return GestureIssue::clock;
    if (first<src.begin || first>=end || end>src.end || src.points.empty())
        return GestureIssue::timing;
    if (src.points.size()>4096) return GestureIssue::limit;
    const auto& points=src.points;
    for (size_t i=0;i<points.size();++i) {
        const auto& p=points[i];
        if (p.frame<src.begin || p.frame>src.end || (i && p.frame<=points[i-1].frame))
            return GestureIssue::timing;
        if (!(std::abs(p.cents)<=2400)) return GestureIssue::intensity;
    }
    auto value=[&](uint32_t f) {
        const auto it=std::upper_bound(points.begin(),points.end(),f,
            [](uint32_t frame,const auto& point){return frame<point.frame;});
        if (it==points.begin()) return points.front().cents;
        const auto& left=*(it-1);
        if (!src.linear || it==points.end()) return left.cents;
        return left.cents+(it->cents-left.cents)*double(f-left.frame)/(it->frame-left.frame);
    };
    VocalPitchCurve next{{},src.rate,0,end-first,src.linear};
    next.points.push_back({0,value(first)});
    for (const auto& p:points) if (p.frame>first && p.frame<end)
        next.points.push_back({p.frame-first,p.cents});
    if (src.linear && next.points.back().cents!=value(end))
        next.points.push_back({end-first,value(end)});
    if (next.points.size()>4096) return GestureIssue::limit;
    out=std::move(next);
    return GestureIssue::ok;
}

// Worker only. Keep the already played part of a generated linear curve.
// All positions use the same trigger-relative host clock. The old voice
// need not outlive the transition: hold its last sounding value if needed.
inline GestureIssue joinPitchGestures(VocalPitchCurve& out,const VocalPitchCurve& prior,
                                       const VocalPitchCurve& revised,uint32_t cut) {
    const auto rate=prior.rate;
    if ((rate!=44100 && rate!=48000 && rate!=96000) || revised.rate!=rate)
        return GestureIssue::clock;
    if (prior.begin!=revised.begin || cut<prior.begin || cut>=prior.end || cut>=revised.end)
        return GestureIssue::timing;
    for (const auto* c:{&prior,&revised}) {
        if (c->points.size()>4096) return GestureIssue::limit;
        if (!c->linear || c->points.size()<2 || c->points.front().frame!=c->begin ||
            c->points.back().frame!=c->end) return GestureIssue::timing;
        for (size_t i=0;i<c->points.size();++i) {
            if (i && c->points[i-1].frame>=c->points[i].frame) return GestureIssue::timing;
            if (!(std::abs(c->points[i].cents)<=2400)) return GestureIssue::intensity;
        }
    }
    const auto width=(rate*5+500)/1000;
    if (revised.end-cut<=width) return GestureIssue::tooShort;
    const auto finish=cut+width;
    VocalPitchCurve next{{},rate,revised.begin,revised.end,true};
    for (const auto& p:prior.points) if (p.frame<cut) next.points.push_back(p);
    size_t left=0,right=0;
    auto value=[](const VocalPitchCurve& c,size_t& i,uint32_t frame) {
        frame=std::min(frame,c.end-1);
        while (c.points[i+1].frame<=frame) ++i;
        const auto& a=c.points[i];
        const auto& b=c.points[i+1];
        return a.cents+(b.cents-a.cents)*double(frame-a.frame)/(b.frame-a.frame);
    };
    // Keep all breakpoints within the blend and sample the smoothstep at
    // least every half millisecond. No work is added to the audio callback.
    for (auto frame=cut;;) {
        const auto a=value(prior,left,frame),b=value(revised,right,frame);
        const double x=double(frame-cut)/width,w=x*x*(3-2*x);
        next.points.push_back({frame,(1.-w)*a+w*b});
        if (frame==finish) break;
        auto step=std::min(finish-frame,rate/2000);
        if (frame<prior.end-1) step=std::min(step,prior.points[left+1].frame-frame);
        step=std::min(step,revised.points[right+1].frame-frame);
        frame+=step;
    }
    for (const auto& p:revised.points) if (p.frame>finish) next.points.push_back(p);
    if (next.points.size()>4096) return GestureIssue::limit;
    out=std::move(next);
    return GestureIssue::ok;
}
} // namespace ostf::singing
