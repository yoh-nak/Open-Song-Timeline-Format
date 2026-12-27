// SPDX-License-Identifier: MIT
#pragma once
#include "vocal_schedule.hpp"
#include "ostf/byte_sequence.hpp"
#include <memory>
#include <stdexcept>
#include <string>

namespace ostf_example {

// Expected voice and mapping are supplied by the host. The receipt must come
// directly from a successful, trusted render_voice.py --recording-receipt job.
struct RecordedInput {
    std::string voice;
    ostf::ByteSequence::Bytes mapping;
    std::string receipt;
    ostf::ByteSequence::Bytes packet;
    float gain=1;
};

namespace recorded_detail {
struct Binding {
    using Bytes=ostf::ByteSequence::Bytes;
    static std::string identity(const Bytes& bytes,std::size_t limit) {
        if (bytes.empty()) throw std::invalid_argument("empty recorded input");
        return ostf::ByteSequence::capture(bytes,limit).identify().sha256;
    }
    static bool validId(const std::string& s) noexcept {
        if (s.empty() || s.size()>128) return false;
        for (std::size_t i=0;i<s.size();++i) {
            const auto c=s[i];
            if ((c>='0' && c<='9') || (c>='A' && c<='Z') || (c>='a' && c<='z')) continue;
            if (!i || (c!='-' && c!='_' && c!='.' && c!=':')) return false;
        }
        return true;
    }
    static std::uint64_t frame(std::uint64_t f,unsigned rate) noexcept {
        // OSTFPCM1's bounded origin fits this product at 96 kHz.
        const auto n=f*rate, q=n/48000, r=n%48000;
        return q+(r>24000 || (r==24000 && (q&1)));
    }
    static VocalSample verify(const RecordedInput& in,const std::string& source,Bytes& packet) {
        if (!validId(in.voice)) throw std::invalid_argument("invalid voice ID");
        if (in.packet.size()>24+2*2880000 || in.receipt.size()>16384)
            throw std::invalid_argument("oversized recorded result");
        packet=in.packet;
        // A full rendered phrase is played at unity pitch, including any air.
        const auto sample=VocalSample::prepare(packet.data(),packet.size(),60,true);
        if (!sample.pcm) throw std::invalid_argument("invalid OSTFPCM1");
        // Strict stdout profile, not a general JSON parser. ID alphabet
        // excludes JSON escapes. Reject reserialized or extra fields.
        const auto expected=std::string(R"({"format": "recorded-render/1", "voiceId": ")")+in.voice+
            R"(", "sourceSha256": ")"+source+
            R"(", "recordingsSha256": ")"+identity(in.mapping,1048576)+
            R"(", "packetSha256": ")"+identity(packet,24+2*2880000)+
            R"(", "rateHz": 48000, "firstFrame": )"+std::to_string(sample.origin)+
            R"(, "frames": )"+std::to_string(sample.frames)+"}";
        if (in.receipt!=expected+"\n" && in.receipt!=expected+"\r\n")
            throw std::invalid_argument("recorded binding mismatch: "+in.voice);
        return sample;
    }
};
} // namespace recorded_detail

template<std::size_t N>
class RecordedHost : private recorded_detail::Binding {
    static_assert(N>=2 && N<=16);
    using Bytes=ostf::ByteSequence::Bytes;
    std::array<std::string,N> voices;
    std::array<Bytes,N> storage;
    std::array<std::unique_ptr<VocalHandoff>,N> transfers;
    VocalPlayer player;
    VocalSchedule<N> plan;
    std::string source;
    RecordedHost()=default;

public:
    // Control thread. No partial plan escapes failure. All decoding and
    // digest work completes before exposing borrowed views to the player.
    static std::unique_ptr<RecordedHost> prepare(unsigned rate,const Bytes& score,
                                               const std::array<RecordedInput,N>& inputs) {
        if (rate!=44100 && rate!=48000 && rate!=96000)
            throw std::invalid_argument("unsupported recorded rate");
        std::unique_ptr<RecordedHost> host(new RecordedHost);
        host->source=identity(score,1048576);
        std::array<std::vector<VocalCue>,N> lanes;
        for (std::size_t i=0;i<N;++i) {
            const auto& in=inputs[i];
            for (std::size_t j=0;j<i;++j)
                if (host->voices[j]==in.voice) throw std::invalid_argument("duplicate voice");
            host->voices[i]=in.voice;
            const auto sample=verify(in,host->source,host->storage[i]);
            host->transfers[i]=std::make_unique<VocalHandoff>(host->player,unsigned(i+1),0,sample);
            lanes[i].push_back({frame(sample.origin,rate),frame(sample.origin+sample.frames,rate),
                                host->transfers[i].get(),in.gain});
        }
        if (!host->plan.prepare(host->player,rate,lanes))
            throw std::invalid_argument("invalid recorded schedule");
        return host;
    }
    // Compare host-validated tempo anchor pins and routing before publication.
    bool matches(const RecordedHost& next,const std::string& oldHash,
                 const std::string& newHash) const noexcept {
        return voices==next.voices && source==oldHash && next.source==newHash;
    }
    VocalSchedule<N>& schedule() noexcept { return plan; }
};
} // namespace ostf_example
