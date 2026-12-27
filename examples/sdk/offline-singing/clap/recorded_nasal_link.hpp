// SPDX-License-Identifier: MIT
#pragma once
#include "live_formants.h"
#include "../../../../sdk/singing-dsp/include/ostf/singing/recorded_nasal.hpp"

namespace ostf_example {

// Worker only. Source and body must be host-verified recordings. The caller
// keeps the requested consonant separate from the playback nucleus.
struct RecordedNasalLink {
    using Attack=ostf::singing::RecordedNasalAttack;
    enum class Issue { ok, identity, phone, marker, preparation };
    struct Result { Issue issue; Attack::Result tuning{Attack::Issue::packet}; };
    ostf::singing::RecordedNasal sound;
    Result prepare(const ostf_live_identity_t& selected,const ostf_live_recording_t& cv,
                   const ostf_live_recording_t& body,const char* requested,
                   unsigned begin,unsigned end,unsigned frames) {
        auto same=[](const char* a,const char* b){return a && *a && b && !std::strcmp(a,b);};
        for (const auto* s:{&cv,&body}) {
            const auto& id=s->identity;
            if (!same(id.singer,selected.singer) || !same(id.singer_version,selected.singer_version) ||
                !same(id.bank,selected.bank) || !same(id.bank_version,selected.bank_version))
                return {Issue::identity};
            if (s->end>192000 || s->bytes!=24+2*s->end || s->vowel>=s->end ||
                s->pre>s->vowel || s->overlap>s->pre || s->overlap==1)
                return {Issue::marker};
        }
        if (!same(cv.language,"ja") || !same(body.language,cv.language) ||
            body.onset || !same(body.nucleus,"ɴ") || !same(cv.onset,requested) ||
            (!same(requested,"m") && !same(requested,"n")) ||
            !cv.nucleus || !*cv.nucleus) return {Issue::phone};
        if (end>cv.vowel) return {Issue::marker};
        auto r=Attack::prepare(sound,{body.packet,body.bytes,body.key,body.vowel,body.end},
                               {cv.packet,cv.bytes,begin,end},frames);
        return {r.issue==Attack::Issue::applied?Issue::ok:Issue::preparation,r};
    }
};
} // namespace ostf_example
