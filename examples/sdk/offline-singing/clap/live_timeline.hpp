// SPDX-License-Identifier: MIT
#pragma once
#include "live_formants.h"
#include "live_resources.hpp"
#include "../../../../sdk/singing-dsp/include/ostf/singing/revision_fade.hpp"
#include <algorithm>
#include <array>
#include <atomic>
#include <vector>
#include <string>

namespace ostf_example {

// Host side. One exclusively owned, active, processing Live Formants instance.
// Use an activation with min_frames=1 and max_frames>=256. All calls serialized
// on the audio thread. Prime offline, before entering the device callback.
class LiveTimeline {
    friend class LiveHistory;
    friend class LiveTempo;
    struct Need { uint32_t minimum=0,declared=0; };
    struct Requirements {
        Need slots[16][2][2]{};
        bool any=false,automatic=false;
        uint16_t carry=0,alternate=0;
    };
public:
    class Routing {
        friend class LiveTempo;
        friend class LiveTimeline;
        struct Slot {
            std::array<std::string,4> id;
            uint32_t kind=0,breaths=0;
            std::vector<ostf_live_route_row_t> rows;
            bool closure=false;
            std::vector<bool> fricatives;
        };
        bool poly=false,replace=false;
        uint16_t carry=0;
        std::array<std::array<Slot,2>,16> slots;
        static std::shared_ptr<const Routing> read(const clap_plugin_t* plugin) {
            const auto* api=static_cast<const ostf_live_routing_t*>(
                plugin->get_extension(plugin,OSTF_LIVE_ROUTING_V1));
            if (!api || !api->describe || !api->row) return {};
            const auto* closures=static_cast<const ostf_live_closure_routes_t*>(
                plugin->get_extension(plugin,OSTF_LIVE_CLOSURE_ROUTES_V1));
            if (closures && !closures->row) return {};
            auto result=std::make_shared<Routing>();
            result->poly=LiveTimeline::polyphonic(plugin);
            result->replace=LiveTimeline::replacing(plugin);
            result->carry=LiveTimeline::carryMask(plugin);
            for (unsigned i=0;i<16;++i) for (unsigned j=0;j<2;++j) {
                auto& slot=result->slots[i][j];
                ostf_live_route_t info{};
                if (!api->describe(plugin,i+1,j,&info) || info.count>1024) return {};
                if (!info.count) continue;
                const auto& id=info.identity;
                if (!id.singer || !id.singer_version || !id.bank || !id.bank_version ||
                    (j && info.count!=result->slots[i][0].rows.size())) return {};
                slot.id={id.singer,id.singer_version,id.bank,id.bank_version};
                slot.kind=info.kind;
                slot.breaths=info.breaths;
                slot.rows.resize(info.count);
                slot.fricatives.resize(info.count);
                for (uint32_t k=0;k<info.count;++k) {
                    if (!api->row(plugin,i+1,j,k,&slot.rows[k])) return {};
                    if (!closures) continue;
                    uint32_t begin=0,end=0;
                    bool enabled=false;
                    if (!closures->row(plugin,i+1,j,k,&enabled,&begin,&end) ||
                        (k && enabled!=slot.closure)) return {};
                    slot.closure=enabled;
                    if (!begin && !end) continue;
                    if (!k || info.kind!=OSTF_VOICE_RECORDED || begin>=end ||
                        end>slot.rows[k].pickup48 || end-begin<240) return {};
                    slot.fricatives[k]=true;
                }
            }
            return result;
        }
    };
    using Routes=std::shared_ptr<const Routing>;
    struct Midi {
        int64_t frame;
        uint8_t status,a,b;
        uint16_t displaced=0; // worker proof only, never sent as MIDI
        uint8_t displacedProgram=0;
    };
    // One owner at a time. Prepare and reclaim on the worker, hand off
    // by pointer through the host's synchronized queue, never by value.
    class Edit {
        friend class LiveTimeline;
        friend class LiveTempo;
        std::vector<Midi> events;
        Requirements needs{};
        Routes source;
        bool poly=false,replace=false;
        unsigned rate=0;
        uint64_t base=0,next=0;
        int64_t at=0;
    public:
        Edit()=default;
        Edit(const Edit&)=delete;
        Edit& operator=(const Edit&)=delete;
    };
    enum class Result { ok, stopped, noClock, invalidLoop, stale, tooFar, pluginError };
private:
    struct Point {
        int64_t frame;
        size_t event;
        uint64_t version;
        ostf_live_checkpoint_t token;
    };
    const clap_plugin_t* plugin;
    LiveResources::Reference resources;
    Routes routes;
    bool guarded=false,poly=false,replace=false;
    const ostf_live_seek_t* seek;
    ostf_live_breath_info_t info{};
    bool queryFailed=false;
    uint16_t carry=0;
    static uint16_t carryMask(const clap_plugin_t* plugin) {
        const auto* api=static_cast<const ostf_live_breath_carry_t*>(
            plugin->get_extension(plugin,OSTF_LIVE_BREATH_CARRY_V1));
        return api && api->read ? api->read(plugin) : 0;
    }
    std::vector<Midi> events;
    std::array<Point,OSTF_LIVE_SEEK_SLOTS> points{};
    std::array<clap_event_midi_t,4096> batch{};
    std::array<float,256> scratch{};
    ostf::singing::VocalRevisionFade transition;
    int64_t transitionAt=0;
    std::vector<ostf::singing::VocalRevisionFade> tails;
    bool tailsReady=false,cued=false;
    size_t saved=0,cursor=0;
    uint64_t revision=0;
    int64_t position=0;
    unsigned hz=0,used=0;
    bool aligned=false;
    int64_t expectedFrame=0;
    static_assert(std::atomic<uint64_t>::is_always_lock_free,"requires lock-free transport counter");
    std::atomic<uint64_t> pass{1};

    // Round signed CLAP seconds once, without multiplying a large timestamp.
    int64_t frame(clap_sectime time) const noexcept {
        constexpr int64_t unit=CLAP_SECTIME_FACTOR;
        const auto remainder=(time%unit)*hz;
        return (time/unit)*hz+(remainder+(remainder<0?-unit/2:unit/2))/unit;
    }

    bool advance(float* dst,unsigned frames,bool mix=true) noexcept {
        while (frames) {
            const auto n=std::min(frames,256u);
            used=0;
            while (cursor<events.size() && events[cursor].frame<position+n) {
                if (used==batch.size()) return false;
                const auto& e=events[cursor++];
                auto& m=batch[used++];
                m.header={sizeof(m),uint32_t(e.frame-position),CLAP_CORE_EVENT_SPACE_ID,CLAP_EVENT_MIDI,0};
                m.data[0]=e.status; m.data[1]=e.a; m.data[2]=e.b;
            }
            const clap_input_events_t list{this,
                [](const clap_input_events_t* l)->uint32_t {
                    return static_cast<const LiveTimeline*>(l->ctx)->used;
                },
                [](const clap_input_events_t* l,uint32_t i) {
                    const auto& t=*static_cast<const LiveTimeline*>(l->ctx);
                    return i<t.used?&t.batch[i].header:nullptr;
                }};
            auto* out=dst?dst:scratch.data();
            clap_audio_buffer_t bus{};
            bus.channel_count=1;
            bus.data32=&out;
            clap_process_t block{};
            block.steady_time=-1;
            block.frames_count=n;
            block.in_events=&list;
            block.audio_outputs=&bus;
            block.audio_outputs_count=1;
            if (plugin->process(plugin,&block)!=CLAP_PROCESS_CONTINUE) return false;
            if (dst && mix) transition.mix(position,dst,n);
            position+=n;
            if (dst) dst+=n;
            frames-=n;
        }
        return true;
    }

    Result moveTo(int64_t target,unsigned& budget) noexcept {
        if (aligned && target==position) return Result::ok;
        size_t i=saved;
        while (i && points[i-1].frame>target) --i;
        if (!i) return Result::tooFar;
        const auto& point=points[i-1];
        const auto gap=target-point.frame;
        if (gap>budget) return Result::tooFar;
        if (!seek->restore(plugin,&point.token,point.version,point.frame)) return Result::stale;
        cursor=point.event;
        position=point.frame;
        budget-=unsigned(gap);
        if (!advance(nullptr,unsigned(gap))) return Result::pluginError;
        aligned=true;
        return Result::ok;
    }
public:
    static bool polyphonic(const clap_plugin_t* p) {
        const auto* query=static_cast<const ostf_live_key_mode_t*>(p->get_extension(p,OSTF_LIVE_KEY_MODE_V1));
        return query && query->polyphonic && query->polyphonic(p);
    }
    static bool replacing(const clap_plugin_t* p) {
        const auto* query=static_cast<const ostf_live_replacement_mode_t*>(
            p->get_extension(p,OSTF_LIVE_REPLACEMENT_MODE_V1));
        return query && query->enabled && query->enabled(p);
    }
    explicit LiveTimeline(const clap_plugin_t* p):plugin(p),poly(polyphonic(p)),replace(replacing(p)),
        seek(static_cast<const ostf_live_seek_t*>(p->get_extension(p,OSTF_LIVE_SEEK_V1))) {
        const auto* query=static_cast<const ostf_live_breath_query_t*>(
            p->get_extension(p,OSTF_LIVE_BREATH_INFO_V1));
        carry=carryMask(p);
        if (query) queryFailed=!query->read || !query->read(p,&info) || !info.rate;
    }

    // Strict mode. Null or mismatching references fail closed at prime.
    // Retain the same reference through all revisions and the full activation.
    LiveTimeline(const clap_plugin_t* p,LiveResources::Reference expected):LiveTimeline(p) {
        resources=std::move(expected);
        guarded=true;
    }
    LiveTimeline(const LiveTimeline&)=delete;
    LiveTimeline& operator=(const LiveTimeline&)=delete;

    // Copy before publishing the timeline. Never release a last owner
    // on the audio thread. Each prime creates a distinct immutable binding.
    Routes routing() const noexcept { return saved ? routes : Routes{}; }
    bool hasPlan() const noexcept { return saved!=0; }
    uint64_t planRevision() const noexcept { return revision; }

    // The only timeline field a worker may read. Keep the same timeline alive
    // until the worker has stopped. Capture before starting a scheduling job.
    uint64_t transportPass() const noexcept { return pass.load(std::memory_order_acquire); }

    // Audio only. Signal a host restart at the same frame before polling.
    void discontinuity() noexcept {
        cued=false;
        pass.fetch_add(1,std::memory_order_release);
    }
    bool acceptsPass(uint64_t id,int64_t first) const noexcept {
        return id==transportPass() && (!aligned || first==expectedFrame);
    }

    // The host supplies already tempo-mapped MIDI in stable order. The first
    // checkpoint is the origin. Include loop starts to avoid repeated preroll.
    bool prime(unsigned rate,uint64_t version,const std::vector<Midi>& midi,
               const std::vector<int64_t>& anchors) {
        if (!seek || (rate!=44100 && rate!=48000 && rate!=96000) ||
            anchors.empty() || anchors.size()>points.size() || midi.size()>4096) return false;
        constexpr int64_t bound=INT64_C(1)<<50;
        if (anchors.front() < -bound || anchors.front()>bound) return false;
        const auto end=anchors.front()+60*int64_t(rate);
        for (size_t i=1;i<anchors.size();++i)
            if (anchors[i]<=anchors[i-1] || anchors[i]>end) return false;
        int64_t last=anchors.front();
        for (const auto& e:midi) {
            if (e.frame<last || e.frame>end || e.status<128 || e.a>127 || e.b>127) return false;
            last=e.frame;
        }
        if (guarded && (!resources || resources->check(plugin).issue!=LiveResources::Issue::ok))
            return false;
        routes=guarded ? Routing::read(plugin) : Routes{};
        transition.clear();
        tailsReady=cued=false;
        events=midi;
        discontinuity();
        hz=rate;
        revision=version;
        aligned=false;
        saved=cursor=0;
        position=anchors.front();
        plugin->reset(plugin);
        for (size_t i=0;i<anchors.size();++i) {
            if (!advance(nullptr,unsigned(anchors[i]-position))) return false;
            auto& point=points[i];
            point.frame=position;
            point.event=cursor;
            point.version=revision;
            if (!seek->capture(plugin,uint32_t(i),revision,position,&point.token)) return false;
        }
        saved=anchors.size();
        return true;
    }

    // Audio thread between segments. A failed edit leaves playback intact.
    // Only events strictly before the boundary have been dispatched.
    enum class Switch { ok, stale, notAligned, changedPast, limit, captureFailed, transportChanged,
                        noInventory, missingProgram, missingBreath, packetTooShort, lengthMismatch };
private:
    // Fixed upper bound independent of score size. Only the host reads the
    // activation snapshot. The worker sends lengths, never sample pointers.
    Switch checkBreaths(const Requirements& needs,unsigned rate) const noexcept {
        if (!needs.any) return Switch::ok;
        if ((needs.carry & ~carry) || (needs.carry && !info.rate)) return Switch::noInventory;
        for (unsigned ch=0;ch<16;++ch)
            if ((needs.alternate&(1u<<ch)) && info.frames48[ch][1][0]==UINT32_MAX)
                return Switch::missingProgram;
        if (queryFailed || (!info.rate && needs.automatic) || (info.rate && rate!=info.rate)) return Switch::noInventory;
        for (unsigned ch=0;ch<16;++ch)
            for (unsigned program=0;program<2;++program)
                for (unsigned cc=0;cc<2;++cc) {
                    const auto& slot=needs.slots[ch][program][cc];
                    if (!slot.minimum) continue;
                    if (!info.rate) {
                        if (!slot.declared) return Switch::noInventory;
                        continue; // older plug-in with explicit host length
                    }
                    const auto length=info.frames48[ch][program][cc];
                    if (length==UINT32_MAX) return Switch::missingProgram;
                    if (!length) return Switch::missingBreath;
                    if (length<slot.minimum) return Switch::packetTooShort;
                    if (slot.declared && slot.declared!=length) return Switch::lengthMismatch;
                }
        return Switch::ok;
    }
public:
    Switch apply(Edit& edit) noexcept {
        if (!saved || edit.poly!=poly || edit.replace!=replace || !edit.rate || edit.rate!=hz || edit.base!=revision || edit.next<=revision ||
            (edit.source && edit.source!=routes))
            return Switch::stale;
        if (!aligned || position!=edit.at) return Switch::notAligned;
        const auto checked=checkBreaths(edit.needs,hz);
        if (checked!=Switch::ok) return checked;
        const auto origin=points[0].frame, end=origin+60*int64_t(hz);
        const auto& next=edit.events;
        if (position>end || (!next.empty() && (next.front().frame<origin || next.back().frame>end)))
            return Switch::limit;
        if (cursor>next.size() || (cursor<next.size() && next[cursor].frame<position))
            return Switch::changedPast;
        for (size_t i=0;i<cursor;++i) {
            const auto& a=events[i];
            const auto& b=next[i];
            if (a.frame!=b.frame || a.status!=b.status || a.a!=b.a || a.b!=b.b)
                return Switch::changedPast;
        }
        size_t slot=0;
        while (slot<saved && points[slot].frame<position) ++slot;
        if (slot==points.size()) --slot;
        Point boundary{position,cursor,edit.next,{}};
        if (!seek->capture(plugin,uint32_t(slot),edit.next,position,&boundary.token))
            return Switch::captureFailed;
        points[slot]=boundary;
        saved=slot+1;
        // A seek and a new edit at or before the old cut supersede
        // its entire outgoing tail. Later edits preserve the played join.
        if (position<=transitionAt) transition.clear();
        tailsReady=cued=false;
        events.swap(edit.events);
        revision=edit.next;
        edit.rate=0;
        return Switch::ok;
    }

    // Offline only, on an exclusively owned, freshly primed instance.
    // Capture raw continuations at the anchors, without future events.
    // Restore the requested incoming position last, before publication.
    bool prepareHandoffs(int64_t cut) {
        if (!saved || aligned) return false;
        size_t selected=0;
        while (selected<saved && points[selected].frame!=cut) ++selected;
        if (selected==saved) return false;
        tailsReady=cued=false;
        tails.resize(saved);
        const auto n=ostf::singing::VocalRevisionFade::frames(hz);
        std::array<float,480> raw{};
        for (size_t i=0;i<saved;++i) {
            const auto& p=points[i];
            if (!seek->restore(plugin,&p.token,p.version,p.frame)) return false;
            position=p.frame;
            cursor=events.size();
            if (!advance(raw.data(),n,false) || !tails[i].capture(hz,p.frame,raw.data(),n))
                return false;
        }
        const auto& p=points[selected];
        if (!seek->restore(plugin,&p.token,p.version,p.frame)) return false;
        position=cut;
        cursor=p.event;
        tailsReady=cued=true;
        return true;
    }

    // Audio thread, between blocks. The fresh, separately prepared instance
    // must have an exact anchor at the cut. Check score/voice identity in
    // the host before calling. Success retires this timeline.
    enum class Handoff { ok, stale, transportChanged, notAligned, changedPast,
                         missingAnchor, restoreFailed, processFailed, unprepared, resourcesChanged, selection };
    Handoff handoff(LiveTimeline& next,uint64_t base,uint64_t version,
                    uint64_t run,int64_t cut) noexcept {
        return switchTo(next,base,version,run,cut,false);
    }
    // Strict fast path. No plugin calls, including checkpoint restore.
    Handoff handoffPrepared(LiveTimeline& next,uint64_t base,uint64_t version,
                            uint64_t run,int64_t cut) noexcept {
        return switchTo(next,base,version,run,cut,true);
    }
    // An explicit first selection at the boundary. The currently held
    // note keeps its attack program, including all CC22 continuations.
    Handoff handoffAlternate(LiveTimeline& next,uint64_t base,uint64_t version,
                             uint64_t run,int64_t cut,const LiveResources::Alternate& change) noexcept {
        return switchTo(next,base,version,run,cut,true,&change);
    }
private:
    Handoff switchTo(LiveTimeline& next,uint64_t base,uint64_t version,
                     uint64_t run,int64_t cut,bool prepared,
                     const LiveResources::Alternate* change=nullptr) noexcept {
        if (!saved || !next.saved || plugin==next.plugin || hz!=next.hz ||
            revision!=base || next.revision!=version || version<=base || next.aligned)
            return Handoff::stale;
        if (run!=transportPass()) return Handoff::transportChanged;
        if (change) {
            if (!resources || !next.resources || change->before!=resources || change->after!=next.resources)
                return Handoff::resourcesChanged;
        } else if (resources!=next.resources) return Handoff::resourcesChanged;
        if (!aligned || position!=cut || expectedFrame!=cut) return Handoff::notAligned;
        size_t anchor=0;
        while (anchor<next.saved && next.points[anchor].frame<cut) ++anchor;
        if (anchor==next.saved || next.points[anchor].frame!=cut) return Handoff::missingAnchor;
        if (next.points[anchor].event!=cursor) return Handoff::changedPast;
        for (size_t i=0;i<cursor;++i) {
            const auto& a=events[i];
            const auto& b=next.events[i];
            if (change && a.status==0xc0u+(change->channel-1) && a.a) return Handoff::selection;
            if (a.frame!=b.frame || a.status!=b.status || a.a!=b.a || a.b!=b.b)
                return Handoff::changedPast;
        }
        if (change) {
            bool selected=false;
            for (size_t i=cursor;i<next.events.size() && next.events[i].frame==cut;++i) {
                const auto& e=next.events[i];
                if (unsigned(e.status&15)+1!=change->channel) continue;
                if ((e.status>>4)==12) {
                    if (selected || e.a!=1) return Handoff::selection;
                    selected=true;
                }
                if (!selected && (e.status>>4)==9 && e.b) return Handoff::selection;
            }
            if (!selected) return Handoff::selection;
        }
        if (prepared) {
            if (!next.cued || next.position!=cut) return Handoff::unprepared;
            if (change) {
                // Same playing program. Keep an existing fade, but never
                // attenuate a new attack or CC22 coincident with selection.
                next.transition=transition;
                next.transitionAt=transitionAt;
            } else {
                if (!tailsReady) return Handoff::unprepared;
                size_t i=0;
                while (i<saved && points[i].frame!=cut) ++i;
                if (i==saved || !next.transition.chain(hz,cut,tails[i],transition))
                    return Handoff::unprepared;
                next.transitionAt=cut;
            }
            next.cued=false;
            next.aligned=true;
            next.expectedFrame=cut;
            saved=0;
            discontinuity();
            return Handoff::ok;
        }
        unsigned budget=0;
        if (next.moveTo(cut,budget)!=Result::ok) return Handoff::restoreFailed;
        next.expectedFrame=cut;
        next.transitionAt=cut;
        // Do not trigger obsolete attacks while fading out the current sound.
        cursor=events.size();
        const auto n=ostf::singing::VocalRevisionFade::frames(hz);
        std::array<float,480> tail{};
        const bool ok=advance(tail.data(),n) && next.transition.capture(hz,cut,tail.data(),n);
        saved=0;
        discontinuity();
        if (!ok) {
            next.saved=0;
            return Handoff::processFailed;
        }
        return Handoff::ok;
    }

public:
    // A single host transport segment. Split at any mid-block clock update.
    // Bound total discarded work across wraps. On failure mute the entire block.
    Result render(const clap_event_transport_t* clock,uint64_t version,float* dst,
                  unsigned frames,unsigned preroll=2048) noexcept {
        cued=false;
        if (!dst || !frames) return Result::pluginError;
        const auto mute=[&](Result result) {
            std::fill_n(dst,frames,0.f);
            discontinuity();
            aligned=false;
            return result;
        };
        if (!saved || revision!=version) return mute(Result::stale);
        if (!clock) return mute(Result::noClock);
        if (!(clock->flags&CLAP_TRANSPORT_IS_PLAYING)) return mute(Result::stopped);
        if (!(clock->flags&CLAP_TRANSPORT_HAS_SECONDS_TIMELINE)) return mute(Result::noClock);
        const bool loop=clock->flags&CLAP_TRANSPORT_IS_LOOP_ACTIVE;
        auto first=frame(clock->song_pos_seconds);
        const auto begin=loop?frame(clock->loop_start_seconds):0;
        const auto end=loop?frame(clock->loop_end_seconds):first+frames;
        if (loop && (begin>=end || first>=end)) return mute(Result::invalidLoop);
        if (aligned && first!=expectedFrame) discontinuity();
        const bool wrapped=loop && end-first<=frames;
        for (unsigned pos=0;pos<frames;) {
            const auto status=moveTo(first,preroll);
            if (status!=Result::ok) return mute(status);
            const auto n=unsigned(std::min<int64_t>(frames-pos,end-first));
            if (!advance(dst+pos,n)) return mute(Result::pluginError);
            pos+=n;
            // The MIDI plan and loop checkpoint are fixed. Once one complete
            // period is rendered, duplicate only complete periods. The engine
            // is already at the correct end-of-period state for each copy.
            if (loop && first==begin && n==end-begin) {
                unsigned available=n;
                while (frames-pos>=n) {
                    const auto take=std::min(available,((frames-pos)/n)*n);
                    std::copy_n(dst+pos-available,take,dst+pos);
                    pos+=take;
                    available+=take;
                }
            }
            first=begin;
        }
        // A block may cross several wraps, including a whole number of
        // periods ending at the very same frame. Invalidate once per block.
        if (wrapped) discontinuity();
        expectedFrame=loop && position==end ? begin : position;
        return Result::ok;
    }
};
} // namespace ostf_example
