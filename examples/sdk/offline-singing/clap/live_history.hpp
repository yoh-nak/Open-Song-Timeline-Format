// SPDX-License-Identifier: MIT
#pragma once
#include "live_timeline.hpp"

namespace ostf_example {

// Borrow independent active instances. Keep the plans exclusive and alive
// until the host has retired this object. Append only before publication.
class LiveHistory {
    using Plan=LiveTimeline;
    struct Clip {
        Plan* plan;
        LiveTimeline::Routes binding;
        uint64_t revision;
        int64_t start,end;
    };
    std::array<Clip,16> clips{};
    unsigned count=0;
    using Fade=ostf::singing::VocalRevisionFade;
    struct Change { int64_t at; unsigned target; };
    std::array<Change,256> changes{};
    unsigned used=0,width=0;

    // All sources advance, including muted ones. Locate the last change by
    // absolute frame so that a seek never restarts an attack or a fade.
    void mix(unsigned slot,int64_t at,float* dst,const float* src,unsigned n) const noexcept {
        if (!used) {
            for (unsigned j=0;j<n;++j) dst[j]+=src[j];
            return;
        }
        auto next=std::upper_bound(changes.begin(),changes.begin()+used,at,
            [](int64_t frame,const Change& c){return frame<c.at;});
        for (unsigned j=0;j<n;++j,++at) {
            if (next!=changes.begin()+used && next->at==at) ++next;
            const unsigned target=next==changes.begin()?0:(next-1)->target;
            if (next!=changes.begin() && at-(next-1)->at<width) {
                const unsigned before=next==changes.begin()+1?0:(next-2)->target;
                if (slot==before || slot==target)
                    dst[j]+=Fade::blend(slot==before?src[j]:0.f,slot==target?src[j]:0.f,
                                         unsigned(at-(next-1)->at),width);
            } else if (slot==target) dst[j]=src[j];
        }
    }
    uint64_t revision;
public:
    using Result=Plan::Result;
    explicit LiveHistory(uint64_t version):revision(version) {}
    LiveHistory(const LiveHistory&)=delete;
    LiveHistory& operator=(const LiveHistory&)=delete;

    // Offline. 'start' places the first checkpoint (including any pickup).
    // Check that the host provided enough space to let the release finish.
    bool append(Plan& p,uint64_t version,int64_t start,unsigned length) {
        constexpr int64_t bound=INT64_C(1)<<50;
        if (used || count==clips.size() || !p.saved || !p.routes || !p.resources ||
            p.revision!=version || start < -bound || start>bound ||
            (count && (clips[0].plan->hz!=p.hz || clips[count-1].start>start)) ||
            length>60*p.hz || length<256 || p.events.empty() ||
            p.events.back().frame>=p.points[0].frame+length-256) return false;
        for (unsigned i=0;i<count;++i)
            if (clips[i].plan->plugin==p.plugin) return false;
        std::array<float,256> tail{};
        unsigned budget=length;
        p.discontinuity();
        p.aligned=false;
        const bool ok=p.moveTo(p.points[0].frame+length-256,budget)==Result::ok &&
                      p.advance(tail.data(),256);
        p.aligned=false;
        if (!ok || std::any_of(tail.begin(),tail.end(),[](float x){return x!=0;})) return false;
        clips[count++]={&p,p.routes,version,start,start+length};
        return true;
    }

    // Offline only. The first accepted switch changes the whole history
    // from additive clips to alternatives, starting with clip zero.
    bool select(int64_t at,unsigned target) noexcept {
        if (used==changes.size() || target>=count ||
            target==(used?changes[used-1].target:0u)) return false;
        const auto& a=clips[0];
        const auto duration=Fade::frames(a.plan->hz);
        if (!duration || at<a.start || at>a.end-duration ||
            (used && at<changes[used-1].at+duration)) return false;
        for (unsigned i=0;i<count;++i) {
            const auto& c=clips[i];
            if (c.start!=a.start || c.end!=a.end || !c.plan->saved ||
                c.plan->routes!=c.binding || c.plan->revision!=c.revision) return false;
        }
        width=duration;
        changes[used++]={at,target};
        return true;
    }

    // Audio. Sum without normalization. One discard budget across all clips
    // and loop wraps. A failed seek must not expose a partial mix.
    Result render(const clap_event_transport_t* clock,uint64_t version,float* dst,
                  unsigned frames,unsigned preroll=2048) noexcept {
        if (!dst || !frames) return Result::pluginError;
        std::fill_n(dst,frames,0.f);
        if (!count || version!=revision) return Result::stale;
        if (!clock) return Result::noClock;
        if (!(clock->flags&CLAP_TRANSPORT_IS_PLAYING)) return Result::stopped;
        if (!(clock->flags&CLAP_TRANSPORT_HAS_SECONDS_TIMELINE)) return Result::noClock;
        for (unsigned i=0;i<count;++i) {
            const auto& c=clips[i];
            if (!c.plan->saved || c.plan->routes!=c.binding || c.plan->revision!=c.revision)
                return Result::stale;
        }
        const auto& time=*clips[0].plan;
        const bool loop=clock->flags&CLAP_TRANSPORT_IS_LOOP_ACTIVE;
        auto first=time.frame(clock->song_pos_seconds);
        const auto begin=loop?time.frame(clock->loop_start_seconds):0;
        const auto end=loop?time.frame(clock->loop_end_seconds):first+frames;
        if (loop && (begin>=end || first>=end)) return Result::invalidLoop;
        std::array<float,256> buffer{};
        for (unsigned offset=0;offset<frames;) {
            const auto n=unsigned(std::min<int64_t>(frames-offset,end-first));
            for (unsigned i=0;i<count;++i) {
                auto& c=clips[i];
                auto from=std::max(first,c.start);
                const auto until=std::min(first+n,c.end);
                if (from>=until) continue;
                auto& p=*c.plan;
                auto result=p.moveTo(p.points[0].frame+(from-c.start),preroll);
                while (result==Result::ok && from<until) {
                    const auto take=unsigned(std::min<int64_t>(256,until-from));
                    if (!p.advance(buffer.data(),take)) { result=Result::pluginError; break; }
                    mix(i,from,dst+offset+(from-first),buffer.data(),take);
                    from+=take;
                }
                if (result!=Result::ok) {
                    p.aligned=false;
                    std::fill_n(dst,frames,0.f);
                    return result;
                }
                p.expectedFrame=p.position;
            }
            offset+=n;
            if (loop && first==begin && n==end-begin) {
                unsigned have=n;
                while (frames-offset>=n) {
                    const auto take=std::min(have,((frames-offset)/n)*n);
                    std::copy_n(dst+offset-have,take,dst+offset);
                    offset+=take;
                    have+=take;
                }
            }
            first=begin;
        }
        return Result::ok;
    }
};
} // namespace ostf_example
