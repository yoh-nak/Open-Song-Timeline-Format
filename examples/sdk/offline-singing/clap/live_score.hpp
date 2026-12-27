// SPDX-License-Identifier: MIT
#pragma once
#include "live_phrase.hpp"
#include "../../../../sdk/singing-dsp/include/ostf/singing/pitch_gesture.hpp"
#include <deque>
#include <cmath>
#include <cstring>
#include <istream>
#include <stdexcept>
#include <string>

namespace ostf_example {
// Private live_score.py handoff. Construct once on the worker and keep alive
// through LiveRecall::restore. The producing host retains IDs and diagnostics.
class LiveScore {
    std::deque<std::string> strings;
    static uint64_t number(std::istream& in,unsigned bytes=4) {
        uint64_t value=0;
        for (unsigned i=0;i<bytes;++i) {
            const int c=in.get();
            if (c<0) throw std::invalid_argument("short score packet");
            value|=uint64_t(c)<<(8*i);
        }
        return value;
    }
    const char* field(std::istream& in,bool optional=true) {
        const auto n=number(in);
        if (n>4096) throw std::invalid_argument("score string length");
        if (!n && optional) return nullptr;
        auto& s=strings.emplace_back(size_t(n),'\0');
        if (!in.read(s.data(),n) || s.find('\0')!=std::string::npos)
            throw std::invalid_argument("invalid score string");
        return s.c_str();
    }
public:
    uint32_t ppq;
    std::vector<LiveTempo::Change> tempo;
    std::vector<LivePhrase::Note> notes;
    struct Curve {
        struct Span { ostf::singing::PitchGesture::Kind kind; uint64_t start,end; double intensity; };
        std::vector<Span> spans{};
        uint64_t accentBegin=0,accentEnd=0;
        double accent=0;
        bool active() const { return accent || !points.empty() || !spans.empty(); }
        bool linear=false;
        std::vector<std::pair<uint64_t,double>> points{};
    private:
        friend class LiveScore;
        ostf::singing::VocalAccent liveAccent{};
        // Playback-only state. Never serialize the splice as authored pitch.
        ostf::singing::VocalPitchCurve baseline{},joined{};
    };
    std::vector<Curve> curves;
    // Fresh inactive candidate only, after LiveRecall::restore. Discard it
    // on failure. Rebuild all bindings after clock or rate changes.
    uint32_t bindPitch(const clap_plugin_t* plugin,unsigned channel,unsigned program,unsigned hz) const {
        LiveTempo clock;
        if (clock.prepare(hz,ppq,tempo)!=LiveTempo::Result::ok) return OSTF_LIVE_TIMING;
        if (!plugin || curves.size()!=notes.size()) return OSTF_LIVE_ARGUMENT;
        unsigned row=0;
        for (unsigned i=0;i<notes.size();++i) {
            const auto issue=bindCurve(plugin,channel,program,hz,clock,row,notes[i],curves[i]);
            if (issue) return issue;
            row+=unsigned(notes[i].units.size());
        }
        return OSTF_LIVE_OK;
    }
    // Worker only, on a private score. Publish the updated rows and curves
    // together, then restore and bind a fresh inactive instrument.
    LivePhrase::Result resizeHeld(LivePhrase& line,unsigned hz,unsigned channel,
                                  unsigned index,uint64_t cut,uint64_t end) {
        using Code=LiveTempo::Result;
        using Issue=LivePhrase::Issue;
        if (index>=notes.size() || curves.size()!=notes.size()) return {Issue::note,index};
        LiveTempo clock;
        if (clock.prepare(hz,ppq,tempo)!=Code::ok) return {Issue::clock,index};
        auto revised=notes;
        LivePhrase prepared;
        const auto status=prepared.resizeHeld(clock,channel,revised,index,cut,end);
        if (status.issue!=Issue::ok) return status;
        const auto& note=notes[index];
        auto curve=curves[index];
        const LivePhrase::Result timing{Issue::timing,index};
        // Share the phone anchor. A consonant already sounding locks the
        // upcoming vowel, including the pickup before a note's beat.
        auto anchor=cut;
        for (const auto& u:note.units)
            if (u.start<cut) anchor=std::max(anchor,u.vowel);
        int64_t a,b,c;
        if (clock.sourceFrame(anchor,a)!=Code::ok || clock.sourceFrame(note.end,b)!=Code::ok ||
            clock.sourceFrame(end,c)!=Code::ok || a>=b || a>=c ||
            b-a>UINT32_MAX || c-a>UINT32_MAX) return timing;
        auto moveTick=[&](uint64_t& tick) {
            if (tick<note.start || tick>note.end) return false;
            if (tick<=anchor || note.end==end) return true;
            if (tick==note.end) { tick=end; return true; }
            int64_t f;
            if (clock.sourceFrame(tick,f)!=Code::ok || f<=a || f>=b) return false;
            const auto product=uint64_t(f-a)*uint64_t(c-a),den=uint64_t(b-a);
            const auto q=product/den,r=product%den;
            const auto target=a+int64_t(q+(r*2>den || (r*2==den && (q&1))));
            return clock.sourceTick(target,end,tick)==Code::ok && tick>anchor && tick<end;
        };
        if (curve.active() && end!=note.end) {
            // Splitting a linear ramp at the old host-frame value protects
            // the portion before the edit from a changed future slope.
            auto& points=curve.points;
            if (curve.linear) for (size_t i=1;i<points.size();++i) {
                const auto left=points[i-1],right=points[i];
                if (!(left.first<anchor && anchor<right.first)) continue;
                size_t count=0;
                for (const auto& lane:curves) count+=lane.points.size();
                if (count>=4096) return {Issue::limit,index};
                int64_t x,y,z;
                if (clock.frame(left.first,x)!=Code::ok || clock.frame(anchor,y)!=Code::ok ||
                    clock.frame(right.first,z)!=Code::ok || x>=y || y>=z) return timing;
                const double value=left.second+(right.second-left.second)*double(y-x)/(z-x);
                points.insert(points.begin()+i,{anchor,value});
                break;
            }
            for (auto& p:points) if (!moveTick(p.first)) return timing;
            for (auto& span:curve.spans)
                if (!moveTick(span.start) || !moveTick(span.end)) return timing;
            if (curve.accent && (!moveTick(curve.accentBegin) || !moveTick(curve.accentEnd)))
                return timing;
        }
        using namespace ostf::singing;
        const auto& oldCurve=curves[index];
        if (oldCurve.accent && oldCurve.accentBegin<=anchor && anchor<oldCurve.accentEnd &&
            curve.accentEnd!=oldCurve.accentEnd) {
            int64_t trigger,left,right,at,next;
            if (clock.frame(note.units.front().start,trigger)!=Code::ok ||
                clock.frame(oldCurve.accentBegin,left)!=Code::ok ||
                clock.frame(oldCurve.accentEnd,right)!=Code::ok ||
                clock.frame(anchor,at)!=Code::ok || clock.frame(curve.accentEnd,next)!=Code::ok ||
                left<trigger || at<left || at>=right || next<=at ||
                right-trigger>UINT32_MAX || next-trigger>UINT32_MAX) return timing;
            auto& gain=curve.liveAccent;
            if (!gain.count) gain={hz,uint32_t(left-trigger),uint32_t(right-trigger),curve.accent};
            if (gain.rate!=hz || gain.begin!=left-trigger || gain.end!=right-trigger ||
                gain.intensity!=curve.accent) return timing;
            // When both releases are still in the future the ordinary
            // envelope is already identical through this cut.
            if (gain.count || std::min(right,next)-at<=(hz+199)/200) {
                if (gain.count==gain.releases.size()) return {Issue::limit,index};
                if (!gain.resizeHeld(uint32_t(at-trigger),uint32_t(next-trigger))) return timing;
            }
        }
        const bool active=std::any_of(oldCurve.spans.begin(),oldCurve.spans.end(),
            [anchor](const auto& span){return span.start<anchor && anchor<span.end;});
        const bool join=end!=note.end && (active || oldCurve.joined.rate);
        VocalPitchCurve prior;
        if (join) {
            if (bindCurve(nullptr,channel,0,hz,clock,0,note,oldCurve,&prior)!=OSTF_LIVE_OK)
                return timing;
            curve.joined={};
            curve.baseline={};
        }
        VocalPitchCurve generated;
        if (bindCurve(nullptr,channel,0,hz,clock,0,revised[index],curve,
                      join?&generated:nullptr)!=OSTF_LIVE_OK) return timing;
        if (join) {
            int64_t start,at;
            if (clock.frame(note.units.front().start,start)!=Code::ok ||
                clock.frame(anchor,at)!=Code::ok || at<start || at-start>UINT32_MAX) return timing;
            const auto issue=joinPitchGestures(curve.joined,prior,generated,uint32_t(at-start));
            if (issue==GestureIssue::limit) return {Issue::limit,index};
            if (issue!=GestureIssue::ok) return timing;
            curve.baseline=std::move(generated);
        }
        notes.swap(revised);
        curves[index]=std::move(curve);
        line=std::move(prepared);
        return {Issue::ok};
    }
    // Worker. Use the same score clock and gesture interpretation as direct binding.
    static uint32_t compilePitch(ostf::singing::VocalPitchCurve& out,const LiveTempo& clock,
                                 uint64_t start,uint64_t end,const Curve& curve) {
        if (curve.accent || curve.accentBegin || curve.accentEnd || !curve.active() ||
            curve.points.size()>4096 || (!curve.spans.empty() && !curve.linear))
            return OSTF_LIVE_ARGUMENT;
        const LivePhrase::Note gate{start,end,127,{{start,start,end,{}}}};
        return bindCurve(nullptr,1,0,clock.sampleRate(),clock,0,gate,curve,&out);
    }
private:
    // A null plug-in validates the timing without touching an instrument.
    static uint32_t bindCurve(const clap_plugin_t* plugin,unsigned channel,unsigned program,
            unsigned hz,const LiveTempo& clock,unsigned row,const LivePhrase::Note& n,const Curve& curve,
            ostf::singing::VocalPitchCurve* capture=nullptr) {
        if (curve.liveAccent.count && !curve.accent) return OSTF_LIVE_TIMING;
        if (curve.joined.rate && (!curve.linear || curve.spans.empty())) return OSTF_LIVE_TIMING;
        const auto* pitch=plugin?static_cast<const ostf_live_pitch_t*>(
            plugin->get_extension(plugin,OSTF_LIVE_PITCH_V1)):nullptr;
        if (curve.active()) {
            if (plugin && !pitch && (!curve.points.empty() || !curve.spans.empty())) return OSTF_LIVE_MISSING;
            int64_t at,begin,end;
            if (clock.frame(n.units.front().start,at)!=LiveTempo::Result::ok ||
                clock.frame(n.start,begin)!=LiveTempo::Result::ok ||
                clock.frame(n.end,end)!=LiveTempo::Result::ok ||
                begin<at || end<=begin || end-at>UINT32_MAX) return OSTF_LIVE_TIMING;
            std::vector<ostf_live_point_t> points;
            for (const auto& point:curve.points) {
                int64_t f;
                if (clock.frame(point.first,f)!=LiveTempo::Result::ok || f<begin || f>end)
                    return OSTF_LIVE_TIMING;
                if ((!points.empty() && points.back().frame>=uint32_t(f-at)) ||
                    !(std::abs(point.second)<=2400)) return OSTF_LIVE_TIMING;
                points.push_back({uint32_t(f-at),point.second});
            }
            if (!curve.spans.empty()) {
                using namespace ostf::singing;
                if (!points.empty()) return OSTF_LIVE_ARGUMENT;
                std::vector<PitchGesture> spans;
                for (const auto& g:curve.spans) {
                    int64_t left,right;
                    if (clock.frame(g.start,left)!=LiveTempo::Result::ok ||
                        clock.frame(g.end,right)!=LiveTempo::Result::ok || left<begin || right>end ||
                        right<=left) return OSTF_LIVE_TIMING;
                    spans.push_back({g.kind,uint32_t(left-at),uint32_t(right-at),g.intensity});
                }
                VocalPitchCurve generated;
                if (preparePitchGestures(generated,hz,uint32_t(begin-at),uint32_t(end-at),spans)
                    !=GestureIssue::ok) return OSTF_LIVE_TIMING;
                if (curve.joined.rate) {
                    // Reject stale frame-based edits after clock or gesture changes.
                    const auto& ref=curve.baseline;
                    if (ref.rate!=hz || ref.begin!=generated.begin || ref.end!=generated.end ||
                        ref.points.size()!=generated.points.size() ||
                        !std::equal(ref.points.begin(),ref.points.end(),generated.points.begin(),
                            [](auto a,auto b){return a.frame==b.frame && a.cents==b.cents;}))
                        return OSTF_LIVE_TIMING;
                }
                const auto& effective=curve.joined.rate?curve.joined:generated;
                if (capture) *capture=effective;
                if (plugin) for (const auto& x:effective.points) points.push_back({x.frame,x.cents});
            }
            if (capture && !points.empty() && curve.spans.empty()) {
                ostf::singing::VocalPitchCurve authored{{},hz,uint32_t(begin-at),uint32_t(end-at),curve.linear};
                for (const auto& point:points) authored.points.push_back({point.frame,point.cents});
                *capture=std::move(authored);
            }
            if (plugin && !points.empty()) {
                const auto issue=pitch->set(plugin,channel,program,row,hz,uint32_t(begin-at),
                    uint32_t(end-at),curve.linear,points.data(),uint32_t(points.size()));
                if (issue) return issue;
            }
            if (curve.accent) {
                const auto* api=plugin?static_cast<const ostf_live_accent_t*>(
                    plugin->get_extension(plugin,OSTF_LIVE_ACCENT_V1)):nullptr;
                if (plugin && !api) return OSTF_LIVE_MISSING;
                int64_t left,right;
                if (clock.frame(curve.accentBegin,left)!=LiveTempo::Result::ok ||
                    clock.frame(curve.accentEnd,right)!=LiveTempo::Result::ok ||
                    left<begin || right>end || right<=left) return OSTF_LIVE_TIMING;
                if (!ostf::singing::VocalAccent{hz,uint32_t(left-at),uint32_t(right-at),curve.accent}.valid())
                    return OSTF_LIVE_TIMING;
                const auto& gain=curve.liveAccent;
                if (gain.count) {
                    if (!gain.valid() || gain.rate!=hz || gain.begin!=left-at ||
                        gain.end!=right-at || gain.intensity!=curve.accent) return OSTF_LIVE_TIMING;
                    if (!plugin) return OSTF_LIVE_OK;
                    const auto* edits=static_cast<const ostf_live_accent_edits_t*>(
                        plugin->get_extension(plugin,OSTF_LIVE_ACCENT_EDITS_V1));
                    if (!edits) return OSTF_LIVE_MISSING;
                    std::array<ostf_live_accent_edit_t,8> history{};
                    for (unsigned i=0;i<gain.count;++i)
                        history[i]={gain.releases[i].cut,gain.releases[i].previousEnd};
                    return edits->set(plugin,channel,program,row,hz,gain.begin,gain.end,
                                      gain.intensity,history.data(),gain.count);
                }
                if (!plugin) return OSTF_LIVE_OK;
                const auto issue=api->set(plugin,channel,program,row,hz,uint32_t(left-at),
                    uint32_t(right-at),curve.accent);
                if (issue) return issue;
            }
        }
        return OSTF_LIVE_OK;
    }
public:
    LiveScore(const LiveScore&)=delete;
    LiveScore& operator=(const LiveScore&)=delete;
    explicit LiveScore(std::istream& in) {
        const auto version=number(in);
        if (version!=0x3150534c && version!=0x3250534c && version!=0x3350534c)
            throw std::invalid_argument("expected LSP1, LSP2 or LSP3");
        unsigned budget=4096,gestures=1024;
        ppq=uint32_t(number(in));
        const auto changes=number(in),count=number(in);
        if (!ppq || !changes || changes>256 || !count || count>1024)
            throw std::invalid_argument("score limits");
        for (unsigned i=0;i<changes;++i)
            tempo.push_back({number(in,8),uint32_t(number(in)),uint32_t(number(in))});
        unsigned remaining=1024;
        for (unsigned i=0;i<count;++i) {
            LivePhrase::Note note{number(in,8),number(in,8),0,{}};
            const auto key=uint32_t(number(in));
            note.velocity=unsigned(number(in));
            const auto rows=number(in);
            if (!rows || rows>remaining) throw std::invalid_argument("score rows");
            remaining-=unsigned(rows);
            for (unsigned k=0;k<rows;++k) {
                LivePhrase::Unit u{number(in,8),number(in,8),number(in,8),{}};
                u.lyric={key,field(in,false),field(in),field(in),field(in),field(in,false),-1,0,0};
                note.units.push_back(u);
            }
            Curve curve;
            if (version!=0x3150534c) {
                const auto count=number(in),mode=number(in);
                if (count>budget || mode>1) throw std::invalid_argument("pitch limits");
                budget-=unsigned(count);
                curve.linear=mode!=0;
                for (unsigned j=0;j<count;++j) {
                    const auto tick=number(in,8),bits=number(in,8);
                    double cents;
                    static_assert(sizeof(cents)==sizeof(bits));
                    std::memcpy(&cents,&bits,sizeof(bits));
                    if (tick<note.start || tick>note.end || !(std::abs(cents)<=2400) ||
                        (j && tick<=curve.points.back().first)) throw std::invalid_argument("pitch point");
                    curve.points.emplace_back(tick,cents);
                }
            }
            if (version==0x3350534c) {
                const auto n=number(in);
                if (n>gestures) throw std::invalid_argument("gesture limits");
                gestures-=unsigned(n);
                uint64_t lastEnd[3]{};
                for (unsigned j=0;j<n;++j) {
                    const auto kind=number(in),a=number(in,8),b=number(in,8),bits=number(in,8);
                    double intensity;
                    std::memcpy(&intensity,&bits,sizeof(bits));
                    if (kind>3 || a<note.start || b>note.end || a>=b || !(intensity>0 && intensity<=1))
                        throw std::invalid_argument("invalid gesture");
                    if (kind==3) {
                        if (curve.accent) throw std::invalid_argument("duplicate accent");
                        curve.accentBegin=a;
                        curve.accentEnd=b;
                        curve.accent=intensity;
                        continue;
                    }
                    if (!curve.points.empty() || a<lastEnd[kind] ||
                        (!curve.spans.empty() && a<curve.spans.back().start))
                        throw std::invalid_argument("conflicting pitch");
                    lastEnd[kind]=b;
                    curve.linear=true;
                    curve.spans.push_back({static_cast<ostf::singing::PitchGesture::Kind>(kind),a,b,intensity});
                }
            }
            curves.push_back(std::move(curve));
            notes.push_back(std::move(note));
        }
        if (in.peek()!=std::char_traits<char>::eof()) throw std::invalid_argument("trailing score bytes");
    }
};
} // namespace ostf_example
