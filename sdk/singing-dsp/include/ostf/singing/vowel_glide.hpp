// SPDX-License-Identifier: MIT
#pragma once
#include "formant_lyric.hpp"
#include <cstdint>

namespace ostf::singing {

// A proposal for a five-vowel bank, never an edit to the source lyric.
// Targets point to static IPA strings. The caller must accept the loss.
struct VowelGlide {
    enum class Issue { approximation, language, alphabet, sequence, unsupported, tooShort };
    Issue issue;
    const char* first=nullptr;
    const char* second=nullptr;
    uint64_t split48=0; // relative to vowel onset, excluding consonant
};

inline VowelGlide planVowelGlide(const FormantLyric& source,uint64_t duration48) noexcept {
    using Issue=VowelGlide::Issue;
    if (source.language!="en" && source.language!="en-US" && source.language!="en-GB")
        return {Issue::language};
    const bool ipa=source.alphabet=="ipa";
    if (!ipa && source.alphabet!="arpabet") return {Issue::alphabet};
    if (source.symbols.size()!=1 || source.symbols[0].empty()) return {Issue::sequence};
    struct Pair { const char *ipa,*arpabet,*first,*second; };
    constexpr Pair pairs[]={
        {"a\xca\x8a","AW","a","u"}, {"a\xc9\xaa","AY","a","i"},
        {"e\xc9\xaa","EY","e","i"}, {"o\xca\x8a","OW","o","u"},
        {"\xc9\x94\xc9\xaa","OY","o","i"}
    };
    for (const auto& pair:pairs) {
        if (source.symbols.front()!=(ipa?pair.ipa:pair.arpabet)) continue;
        if (duration48<1152) return {Issue::tooShort};
        return {Issue::approximation,pair.first,pair.second,
                duration48/3*2+(duration48%3*2)/3};
    }
    return {Issue::unsupported};
}
} // namespace ostf::singing
