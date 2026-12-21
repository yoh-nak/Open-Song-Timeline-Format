#pragma once
#include "stored_duet.hpp"
#include <functional>

namespace singing_example {
struct Rendition { std::string voice, singer; PCM pcm; };
using VoiceRenderer = std::function<Rendition(const std::string&,const std::string&)>;
struct HybridDuet {
    StoredDuet duet;
    std::map<std::string,std::string> decisions;
};

// Call on a control thread. Engines are supplied by the host, never by the archive.
inline HybridDuet renderDuet(const ostf::ByteSequence::Bytes& archive,
                             const ostf::ByteSequence::Bytes& receipt,
                             const std::string& trustedPin,
                             const std::map<std::string,VoiceRenderer>& engines,
                             bool requireFresh) {
    HybridDuet result{openStoredDuet(archive,receipt,trustedPin),{}};
    auto& duet=result.duet;
    if (requireFresh) for (const auto& item : duet.cast)
        if (!engines.count(item.first) || !engines.at(item.first))
            throw std::runtime_error(item.first+" missing-engine");
    for (auto& stem : duet.audio.stems) {
        const auto& voice=stem.first;
        const auto& singer=duet.cast.at(voice);
        const auto it=engines.find(voice);
        std::string reason="missing-engine";
        if (it!=engines.end() && it->second) {
            try {
                auto fresh=it->second(voice,singer);
                if (fresh.voice!=voice || fresh.singer!=singer) reason="identity-mismatch";
                else if (fresh.pcm.start!=stem.second.start ||
                         fresh.pcm.s16le.size()!=stem.second.s16le.size()) reason="timing-mismatch";
                else if (fresh.pcm.s16le!=stem.second.s16le) reason="pcm-mismatch";
                else {
                    // Identical samples and placement keep the verified mix valid.
                    stem.second=std::move(fresh.pcm);
                    reason="fresh";
                }
            } catch (const std::runtime_error& e) {
                reason=e.what();
                if (reason!="engine-mismatch" && reason!="pronunciation-mismatch" &&
                    reason!="missing-engine") reason="render-failed";
            } catch (const std::exception&) { reason="render-failed"; }
        }
        if (requireFresh && reason!="fresh") throw std::runtime_error(voice+" "+reason);
        result.decisions.emplace(voice,reason);
    }
    return result;
}
} // namespace singing_example
