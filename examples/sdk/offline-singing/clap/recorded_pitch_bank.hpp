// SPDX-License-Identifier: MIT
#pragma once
#include "live_formants.h"
#include "../../../../sdk/singing-dsp/include/ostf/singing/recorded_vowel.hpp"
#include "../../../../sdk/singing-dsp/include/ostf/singing/bank_note.hpp"
#include <array>
#include <string>

namespace ostf_example {

// Worker only. One explicit source for each desired key and phone. Never
// search for a nearby singer, phoneme or pitch. Source packets must already
// be tuned to their declared integer key and verified by the host.
class RecordedPitchBank {
    struct Entry {
        std::array<std::string,7> names;
        std::vector<unsigned char> bytes;
    };
    std::vector<Entry> entries;
    std::vector<ostf_live_recording_t> packets;
public:
    struct Request { unsigned source,key; };
    enum class Issue { ok, limit, source, identity, interval, duplicate, packet, tuning };
    struct Result { Issue issue; unsigned index=0; };
    RecordedPitchBank()=default;
    RecordedPitchBank(const RecordedPitchBank&)=delete;
    RecordedPitchBank& operator=(const RecordedPitchBank&)=delete;
    RecordedPitchBank(RecordedPitchBank&&)=default;
    RecordedPitchBank& operator=(RecordedPitchBank&&)=default;
    const auto& samples() const noexcept { return packets; }

    Result prepare(const std::vector<ostf_live_recording_t>& input,
                   const std::vector<Request>& requests,size_t byteBudget) {
        using namespace ostf::singing;
        if (requests.empty() || requests.size()>1024) return {Issue::limit};
        RecordedPitchBank next;
        next.entries.resize(requests.size());
        for (unsigned i=0;i<requests.size();++i) {
            const auto& request=requests[i];
            if (request.source>=input.size()) return {Issue::source,i};
            auto sample=input[request.source];
            const auto& id=sample.identity;
            auto& data=next.entries[i];
            const char* fields[]={id.singer,id.singer_version,id.bank,id.bank_version,
                                  sample.language,sample.nucleus,sample.onset};
            auto& names=data.names;
            for (unsigned j=0;j<names.size();++j) {
                if (j==6 && !fields[j]) continue;
                if (!fields[j] || !*fields[j]) return {Issue::identity,i};
                names[j]=fields[j];
                if (j<4 && names[j]!=next.entries.front().names[j]) return {Issue::identity,i};
            }
            if (sample.key<36 || sample.key>96 || request.key<36 || request.key>96 ||
                std::abs(int(request.key)-int(sample.key))>12) return {Issue::interval,i};
            for (unsigned j=0;j<i;++j)
                if (request.key==next.packets[j].key && names==next.entries[j].names)
                    return {Issue::duplicate,i};
            if (!sample.packet || sample.end>192000 || sample.bytes!=24+2*sample.end)
                return {Issue::packet,i};
            if (sample.bytes>byteBudget) return {Issue::limit,i};
            byteBudget-=sample.bytes;
            data.bytes.assign(sample.packet,sample.packet+sample.bytes);
            try {
                BankNote::prepare(data.bytes,sample.key,sample.vowel,sample.end,sample.pre,sample.overlap);
            } catch (const std::invalid_argument&) { return {Issue::packet,i}; }
            if (sample.key!=request.key) {
                try {
                    data.bytes=transposeRecordedVowel(data.bytes,sample.key,sample.vowel,request.key);
                    BankNote::prepare(data.bytes,request.key,sample.vowel,sample.end,sample.pre,sample.overlap);
                } catch (const std::invalid_argument&) { return {Issue::tuning,i}; }
            }
            sample.key=request.key;
            sample.packet=data.bytes.data();
            sample.identity={names[0].c_str(),names[1].c_str(),names[2].c_str(),names[3].c_str()};
            sample.language=names[4].c_str();
            sample.nucleus=names[5].c_str();
            sample.onset=names[6].empty()?nullptr:names[6].c_str();
            next.packets.push_back(sample);
        }
        *this=std::move(next);
        return {Issue::ok};
    }
};
} // namespace ostf_example
