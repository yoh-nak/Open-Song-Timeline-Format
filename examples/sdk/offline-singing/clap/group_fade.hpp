// SPDX-License-Identifier: MIT
#pragma once
#include "prepared_group.hpp"
#include <cmath>
#include <limits>
#include <array>

namespace ostf_example {
// Caller-owned snapshot. All positions are absolute host frames.
// A missing write and an explicitly written NaN are indistinguishable.
enum class PlaybackIssue { none, invalid_group_or_range, process_failed, invalid_sample };
enum class PlaybackSource { unspecified, retained, outgoing, incoming, mix, bus };
struct PlaybackReport {
    PlaybackIssue issue=PlaybackIssue::none;
    PlaybackSource source=PlaybackSource::unspecified;
    int voice=-1;
    int64_t first=0;
    uint32_t frames=0, rate_hz=0;
    int64_t sample=-1;
    static PlaybackReport invalid(int64_t first,uint32_t frames,uint32_t hz) noexcept {
        return {PlaybackIssue::invalid_group_or_range,PlaybackSource::unspecified,-1,first,frames,hz};
    }
};

// Two preloaded, equally routed groups of the stateless OSTFPCM1 player.
// Keep both alive until transport stops. Split blocks at transport changes.
template<size_t N>
struct VoiceFade {
    static_assert(N==2 || N==3);
    const Group &before, &after;
    // Schedule uses source frames (48 kHz). render() takes host frames.
    int64_t start;
    uint32_t length;
    float output[N][512]{};

    using Pair=std::array<const PreparedVoice*,N>;
    static Pair view(const Group& g) noexcept {
        Pair voices{};
        if (g.size()==N) for (size_t i=0;i<N;++i) voices[i]=g[i].get();
        return voices;
    }
    bool render(int64_t first, uint32_t frames) noexcept {
        PlaybackReport ignored;
        return render_checked(first,frames,ignored);
    }
    bool render_checked(int64_t first,uint32_t frames,PlaybackReport& report) noexcept {
        return blend_checked(view(before),view(after),start,length,first,frames,output,report);
    }
    // A failed block cannot expose a previous callback or a partial group.
    static bool silence(float (&channels)[N][512]) noexcept {
        for (auto& channel:channels) std::fill_n(channel,512,0.f);
        return false;
    }
    static float interpolate(float a,float b,double w) noexcept {
        // Keep the established rounding for ordinary PCM. Avoid overflow
        // in the float difference for extreme, opposite-sign inputs.
        constexpr auto half=std::numeric_limits<float>::max()/2;
        if (std::abs(a)>half || std::abs(b)>half)
            return float(double(a)+w*(double(b)-double(a)));
        return float(a+w*(b-a));
    }
    static bool blend(const Pair& before,const Pair& after,int64_t start,uint32_t length,
                      int64_t first,uint32_t frames,float (&output)[N][512]) noexcept {
        PlaybackReport ignored;
        return blend_checked(before,after,start,length,first,frames,output,ignored);
    }
    static bool blend_checked(const Pair& before,const Pair& after,int64_t start,uint32_t length,
                              int64_t first,uint32_t frames,float (&output)[N][512],
                              PlaybackReport& report) noexcept {
        report=PlaybackReport::invalid(first,frames,before[0]?before[0]->host_rate:0);
        if (!frames || frames>512 ||
            length<2 || start<0 || first<0 ||
            start>int64_t(INT32_MAX)*48000-length) return silence(output);
        if (!before[0]) return silence(output);
        const auto hz=before[0]->host_rate;
        if ((hz!=44100 && hz!=48000 && hz!=96000) ||
            first>int64_t(INT32_MAX)*hz-frames) return silence(output);
        for (size_t v=0;v<N;++v)
            if (!before[v] || !after[v] || !before[v]->started || !after[v]->started ||
                before[v]->host_rate!=hz || after[v]->host_rate!=hz) return silence(output);
        clap_event_transport_t t{};
        t.header={sizeof(t),0,CLAP_CORE_EVENT_SPACE_ID,CLAP_EVENT_TRANSPORT,0};
        t.flags=CLAP_TRANSPORT_HAS_SECONDS_TIMELINE|CLAP_TRANSPORT_IS_PLAYING;
        t.song_pos_seconds=std::llround(double(first)*CLAP_SECTIME_FACTOR/hz);
        clap_audio_buffer_t bus{};
        bus.channel_count=1;
        clap_process_t block{};
        block.transport=&t;
        block.frames_count=frames;
        block.steady_time=-1;
        block.audio_outputs=&bus;
        block.audio_outputs_count=1;
        float old[N][512], next[N][512];
        auto read=[&](const PreparedVoice* voice,float* channel,size_t index,PlaybackSource source) {
            auto p=voice->plugin;
            // A short write on a successful callback must also fail the group.
            std::fill_n(channel,frames,NAN);
            bus.data32=&channel;
            bus.constant_mask=0;
            if (p->process(p,&block)!=CLAP_PROCESS_CONTINUE) {
                report={PlaybackIssue::process_failed,source,int(index),first,frames,hz};
                return false;
            }
            for (uint32_t i=0;i<frames;++i) if (!std::isfinite(channel[i])) {
                report={PlaybackIssue::invalid_sample,source,int(index),first,frames,hz,first+i};
                return false;
            }
            return true;
        };
        // Cross-multiply in uint64_t. Do not round either endpoint to the
        // host grid, or restart the ramp at a callback boundary.
        const uint64_t begin=uint64_t(start)*hz, span=uint64_t(length-1)*hz;
        const uint64_t position=uint64_t(first)*48000;
        const bool useOld=position<begin+span, useNew=position+uint64_t(frames-1)*48000>begin;
        for (size_t v=0;v<N;++v) {
            // A retained player is processed once, with no gain calculation.
            if (before[v]==after[v]) {
                if (!read(before[v],output[v],v,PlaybackSource::retained)) return silence(output);
            } else if ((useOld && !read(before[v],old[v],v,PlaybackSource::outgoing)) ||
                       (useNew && !read(after[v],next[v],v,PlaybackSource::incoming))) return silence(output);
        }
        // One absolute-frame envelope for all voices. Unity for identical takes.
        for (uint32_t i=0;i<frames;++i) {
            const auto at=position+uint64_t(i)*48000;
            const double u=at<=begin ? 0. : at>=begin+span ? 1. : double(at-begin)/span;
            const double w=u*u*(3-2*u);
            for (size_t v=0;v<N;++v) {
                if (before[v]==after[v]) continue;
                if (at<=begin) output[v][i]=old[v][i];
                else if (at>=begin+span) output[v][i]=next[v][i];
                else {
                    output[v][i]=interpolate(old[v][i],next[v][i],w);
                    if (!std::isfinite(output[v][i])) {
                        report={PlaybackIssue::invalid_sample,PlaybackSource::mix,int(v),first,frames,hz,first+i};
                        return silence(output);
                    }
                }
            }
        }
        report={};
        return true;
    }
};
using GroupFade=VoiceFade<2>;
} // namespace ostf_example
