// SPDX-License-Identifier: MIT
#pragma once
#include "group_fade.hpp"

namespace ostf_example {
struct GainPoint {
    int64_t frame;
    float value;
};

// Prepare on the control thread, then keep immutable while in use.
template<size_t N>
class GainPlan {
    using Lanes=std::array<std::vector<GainPoint>,N>;
    Lanes lanes;
    uint32_t rate=0;
public:
    bool prepare(uint32_t hz,const Lanes& input) {
        rate=0;
        if (hz!=44100 && hz!=48000 && hz!=96000) return false;
        for (const auto& lane:input) {
            if (lane.empty() || lane.size()>4096) return false;
            int64_t previous=-1;
            for (auto p:lane) {
                if (p.frame<=previous || p.frame>int64_t(INT32_MAX)*hz || !std::isfinite(p.value))
                    return false;
                previous=p.frame;
            }
        }
        lanes=input;
        rate=hz;
        return true;
    }
    template<size_t> friend struct VoiceBus;
};

// Optional mono monitor bus for a successful group render. No normalization,
// clipping, allocation or state change to the individual voice buffers.
template<size_t N>
struct VoiceBus {
    static_assert(N==2 || N==3);
    float output[512]{};

    bool mix_checked(const float (&channels)[N][512],const std::array<float,N>& gains,
                     int64_t first,uint32_t frames,uint32_t hz,PlaybackReport& report) noexcept {
        for (auto gain:gains) if (!std::isfinite(gain)) {
            report=PlaybackReport::invalid(first,frames,hz);
            std::fill_n(output,512,0.f);
            return false;
        }
        return mix(channels,first,frames,hz,report,[&](size_t v,int64_t){return gains[v];});
    }

    bool mix_automated(const float (&channels)[N][512],const GainPlan<N>& plan,
                       int64_t first,uint32_t frames,uint32_t hz,PlaybackReport& report) noexcept {
        if (!plan.rate || plan.rate!=hz) {
            report=PlaybackReport::invalid(first,frames,hz);
            std::fill_n(output,512,0.f);
            return false;
        }
        std::array<size_t,N> cursor{};
        for (size_t v=0;v<N;++v) {
            const auto& lane=plan.lanes[v];
            cursor[v]=std::lower_bound(lane.begin(),lane.end(),first,
                [](GainPoint p,int64_t t){return p.frame<t;})-lane.begin();
        }
        return mix(channels,first,frames,hz,report,[&](size_t v,int64_t t)->double {
            const auto& lane=plan.lanes[v];
            auto& k=cursor[v];
            while (k<lane.size() && lane[k].frame<t) ++k;
            if (k==lane.size()) return lane.back().value;
            if (!k || lane[k].frame==t) return lane[k].value;
            const auto& a=lane[k-1];
            const auto& b=lane[k];
            const auto u=double(t-a.frame)/(b.frame-a.frame);
            return a.value+(double(b.value)-a.value)*u;
        });
    }

    // Both singers use the same lane. Retained players are read just once.
    // The fade runs on the 48 kHz source grid, gain points on the host grid.
    bool render_transition(const typename VoiceFade<N>::Pair& before,
                           const typename VoiceFade<N>::Pair& after,
                           int64_t start48,uint32_t length48,const GainPlan<N>& plan,
                           int64_t first,uint32_t frames,PlaybackReport& report) noexcept {
        if (!before[0] || !plan.rate || before[0]->host_rate!=plan.rate) {
            report=PlaybackReport::invalid(first,frames,before[0]?before[0]->host_rate:0);
            std::fill_n(output,512,0.f);
            return false;
        }
        float channels[N][512];
        if (!VoiceFade<N>::blend_checked(before,after,start48,length48,first,frames,channels,report)) {
            std::fill_n(output,512,0.f);
            return false;
        }
        return mix_automated(channels,plan,first,frames,plan.rate,report);
    }

private:
    template<class Gain>
    bool mix(const float (&channels)[N][512],int64_t first,uint32_t frames,
             uint32_t hz,PlaybackReport& report,Gain gain) noexcept {
        auto fail=[&]() {
            std::fill_n(output,512,0.f);
            return false;
        };
        report=PlaybackReport::invalid(first,frames,hz);
        if (!frames || frames>512 || first<0 ||
            (hz!=44100 && hz!=48000 && hz!=96000) ||
            first>int64_t(INT32_MAX)*hz-frames) return fail();
        for (uint32_t i=0;i<frames;++i) {
            double sum=0;
            for (size_t v=0;v<N;++v) sum+=double(channels[v][i])*gain(v,first+i);
            // Test before narrowing. A bus failure cannot identify a singer.
            if (!std::isfinite(sum) || std::abs(sum)>std::numeric_limits<float>::max()) {
                report={PlaybackIssue::invalid_sample,PlaybackSource::bus,-1,first,frames,hz,first+i};
                return fail();
            }
            output[i]=float(sum);
        }
        report={};
        return true;
    }
};
} // namespace ostf_example
