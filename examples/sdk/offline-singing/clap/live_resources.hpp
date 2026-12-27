// SPDX-License-Identifier: MIT
#pragma once
#include "live_formants.h"
#include <cstring>
#include <memory>
#include <utility>
#include <vector>

namespace ostf_example {

// One frozen reference for all tempo revisions of a trusted voice assignment.
// Main/offline only. No borrowed packet, module or string survives capture.
class LiveResources {
public:
    using Reference=std::shared_ptr<const LiveResources>;
    enum class Issue { ok, unavailable, invalid, limit, mismatch };
    struct Result {
        Issue issue;
        uint32_t channel=0,program=0,row=UINT32_MAX,field=0;
    };
private:
    struct Field { uint32_t channel,program,row,field,bytes; };
    std::vector<Field> fields;
    std::vector<uint8_t> bytes;
    LiveResources()=default;
    struct Receiver {
        LiveResources* output;
        const LiveResources* reference;
        size_t remaining,at=0,offset=0;
        Result result{Issue::ok};
        static bool CLAP_ABI accept(void* context,uint32_t channel,uint32_t program,
                uint32_t row,uint32_t field,const void* data,uint32_t n) noexcept {
            auto& r=*static_cast<Receiver*>(context);
            if (r.result.issue!=Issue::ok) return false;
            auto fail=[&](Issue reason) {
                r.result={reason,channel,program,row,field};
                return false;
            };
            if (!channel || channel>16 || program>1 || !field || field>OSTF_RESOURCE_EXHALE ||
                (n && !data)) return fail(Issue::invalid);
            if (r.output) {
                if (r.remaining<sizeof(Field) || n>r.remaining-sizeof(Field)) return fail(Issue::limit);
                r.remaining-=sizeof(Field)+size_t(n);
                try {
                    r.output->fields.push_back({channel,program,row,field,n});
                    const auto* b=static_cast<const uint8_t*>(data);
                    if (n) r.output->bytes.insert(r.output->bytes.end(),b,b+n);
                } catch (...) {return fail(Issue::limit);}
            } else {
                const auto& ref=*r.reference;
                if (r.at>=ref.fields.size()) return fail(Issue::mismatch);
                const auto& f=ref.fields[r.at];
                if (channel!=f.channel || program!=f.program || row!=f.row ||
                    field!=f.field || n!=f.bytes ||
                    (n && std::memcmp(ref.bytes.data()+r.offset,data,n))) return fail(Issue::mismatch);
            }
            ++r.at;
            r.offset+=n;
            return true;
        }
        Result visit(const clap_plugin_t* p) {
            if (!p || !p->get_extension) return {Issue::unavailable};
            const auto* api=static_cast<const ostf_live_resources_t*>(
                p->get_extension(p,OSTF_LIVE_RESOURCES_V1));
            if (!api || !api->visit) return {Issue::unavailable};
            const bool complete=api->visit(p,this,accept);
            if (result.issue!=Issue::ok) return result;
            if (!complete || !at) return {Issue::invalid};
            if (reference && at!=reference->fields.size()) {
                const auto& f=reference->fields[at];
                return {Issue::mismatch,f.channel,f.program,f.row,f.field};
            }
            return result;
        }
    };
public:
    static Result capture(Reference& out,const clap_plugin_t* p,size_t budget) {
        std::shared_ptr<LiveResources> snapshot;
        try { snapshot.reset(new LiveResources); }
        catch (...) { return {Issue::limit}; }
        Receiver writer{snapshot.get(),nullptr,budget};
        auto result=writer.visit(p);
        if (result.issue==Issue::ok) out=std::move(snapshot);
        return result;
    }
    // Worker-side proof for a deliberate replacement of program 1.
    // Keep both snapshots alive. The audio thread only compares pointers.
    class Alternate {
        friend class LiveResources;
        friend class LiveTimeline;
        Reference before,after;
        uint32_t channel=0;
    };
    static Result prepareAlternate(Alternate& out,const Reference& before,
            const Reference& after,uint32_t channel,uint32_t kind,
            const ostf_live_identity_t& requested) noexcept {
        if (!before || !after || before==after || !channel || channel>16 ||
            (kind!=OSTF_VOICE_SYNTH && kind!=OSTF_VOICE_RECORDED))
            return {Issue::invalid,channel,1};
        const char* names[]={requested.singer,requested.singer_version,
                             requested.bank,requested.bank_version};
        for (auto* name:names) if (!name || !*name) return {Issue::invalid,channel,1};
        struct Cursor {
            const LiveResources& source;
            size_t index=0,offset=0;
            const Field* peek() const noexcept {
                return index<source.fields.size()?&source.fields[index]:nullptr;
            }
            const uint8_t* data() const noexcept { return source.bytes.data()+offset; }
            void advance() noexcept { offset+=source.fields[index++].bytes; }
            bool same(const Cursor& other) const noexcept {
                const auto* a=peek();
                const auto* b=other.peek();
                return a && b && a->channel==b->channel && a->row==b->row &&
                    a->field==b->field && a->bytes==b->bytes &&
                    (!a->bytes || !std::memcmp(data(),other.data(),a->bytes));
            }
        };
        Cursor a{*before},b{*after},base{*after};
        auto slot=[&](const Field& f) { return f.channel==channel && f.program==1; };
        auto phone=[&]() {
            while (auto* f=base.peek()) {
                if (f->channel==channel && !f->program && f->field==OSTF_RESOURCE_PHONE)
                    return true;
                base.advance();
            }
            return false;
        };
        unsigned ids=0,phones=0;
        bool changed=false;
        while (const auto* f=b.peek()) {
            if (slot(*f)) {
                if (f->field==OSTF_RESOURCE_ID) {
                    const bool match=ids==0 ? f->bytes==1 && *b.data()==kind :
                        ids<=4 && f->bytes==std::strlen(names[ids-1]) &&
                        !std::memcmp(b.data(),names[ids-1],f->bytes);
                    if (!match) return {Issue::mismatch,channel,1,f->row,f->field};
                    if (!a.peek() || !slot(*a.peek()) || a.peek()->field!=OSTF_RESOURCE_ID ||
                        !a.same(b)) changed=true;
                    if (a.peek() && slot(*a.peek()) && a.peek()->field==OSTF_RESOURCE_ID)
                        a.advance();
                    ++ids;
                } else if (f->field==OSTF_RESOURCE_PHONE) {
                    if (!phone() || !base.same(b))
                        return {Issue::mismatch,channel,1,f->row,f->field};
                    base.advance();
                    ++phones;
                }
            } else {
                while (a.peek() && slot(*a.peek())) a.advance();
                if (!a.same(b) || a.peek()->program!=f->program)
                    return {Issue::mismatch,f->channel,f->program,f->row,f->field};
                a.advance();
            }
            b.advance();
        }
        while (a.peek() && slot(*a.peek())) a.advance();
        if (a.peek()) return {Issue::mismatch,a.peek()->channel,a.peek()->program,
                              a.peek()->row,a.peek()->field};
        if (ids!=5 || !phones || phone()) return {Issue::mismatch,channel,1};
        // A changed packet under the same identity is not a singer selection.
        if (!changed) return {Issue::mismatch,channel,1,UINT32_MAX,OSTF_RESOURCE_ID};
        out.before=before;
        out.after=after;
        out.channel=channel;
        return {Issue::ok};
    }
    Result check(const clap_plugin_t* p) const {
        Receiver reader{nullptr,this,0};
        return reader.visit(p);
    }
};
} // namespace ostf_example
