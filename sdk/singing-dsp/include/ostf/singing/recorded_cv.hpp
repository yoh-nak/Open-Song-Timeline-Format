// SPDX-License-Identifier: MIT
#pragma once
#include "formant_syllable.hpp"

namespace ostf::singing {

// Worker only. The host authenticates the selected singer and the vowel-only
// recording, including its integer tuning. No pitch or phone substitution.
struct RecordedCV {
    enum class Issue { proposed, applied, key, nucleus, onset, timing, packet, sustain, limit };
    struct Source {
        const unsigned char* packet;
        std::size_t bytes;
        unsigned key,vowel; // first usable recorded vowel frame at 48 kHz
        std::string_view nucleus;
    };
    std::vector<unsigned char> packet;
    unsigned key=0,vowel=0,end=0;
    Issue prepare(const FormantInstrument& bank,const Source& source,unsigned target,
                  std::string_view onset,std::string_view nucleus,unsigned frames,
                  std::uint32_t seed,bool accept) {
        if (target<36 || target>96 || target!=source.key) return Issue::key;
        if (nucleus.empty() || nucleus!=source.nucleus ||
            std::none_of(bank.bank().vowels.begin(),bank.bank().vowels.end(),
                         [&](const auto& row){return row.ipa==nucleus;})) return Issue::nucleus;
        if (onset.empty()) return Issue::onset;
        if (frames<480 || frames>14400) return Issue::timing;
        const auto src=VocalSample::prepare(source.packet,source.bytes,int(target),false);
        if (!src.pcm || src.origin || src.frames>192000 || source.vowel>=src.frames) return Issue::packet;
        const auto length=src.frames-source.vowel;
        if (length+frames>192000) return Issue::limit;
        if (!src.sustainVowel(source.vowel,src.frames).pcm) return Issue::sustain;
        std::unique_ptr<FormantSyllable> head;
        try { head=FormantSyllable::prepare(bank,target,onset,nucleus,frames,seed); }
        catch (const std::invalid_argument&) { return Issue::onset; }
        if (!accept) return Issue::proposed;

        const unsigned total=frames+length;
        std::vector<unsigned char> result(24+2*total);
        std::memcpy(result.data(),source.packet,24);
        for (unsigned i=0;i<4;++i) result[12+i]=uint8_t(total>>(8*i));
        auto* pcm=result.data()+24;
        std::memcpy(pcm,head->sample().pcm,2*frames);
        std::memcpy(pcm+2*frames,src.pcm+2*source.vowel,2*length);
        // Different phases at the boundary. Bring both sides to zero
        // without overlaying synthetic vowel energy on the recording.
        auto edge=[&](unsigned index,double t) {
            auto* p=pcm+2*index;
            const int word=p[0]+256*p[1];
            const auto value=uint16_t(std::lround((word>=32768?word-65536:word)*t*t*(3-2*t)));
            p[0]=uint8_t(value);p[1]=uint8_t(value>>8);
        };
        for (unsigned i=0;i<96;++i) edge(frames-1-i,double(i)/96);
        for (unsigned i=0;i<144;++i) edge(frames+i,double(i)/144);
        packet.swap(result);
        key=target;vowel=frames;end=total;
        return Issue::applied;
    }
};
} // namespace ostf::singing
