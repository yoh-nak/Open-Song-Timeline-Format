# Offline singing preview · OSTF 6.0.0

[![English](../../../../../images/nav/lang-en.svg)](README.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/singing/README.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/examples/sdk/singing/README.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/singing/README.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../../examples/sdk/singing/README.md)


[Experimental project exchange · Inter-cambio experimental ·](../note-exchange.md)

[ɯ → mi · i → no](nasal-links.md) · [ɑ → y · +2 dB](join-level.md) · [RMS · 0 / 0.5 / 1](vowel-level.md) · [Japanese](vowel-level.md#ja) · [Español](vowel-level.md#es) · [简体中文](vowel-level.md#zh)

[25–70 ms · PCM](short-tail.md) · [Japanese](short-tail.md#ja) · [Español](short-tail.md#es) · [简体中文](short-tail.md#zh)

[CV · 25 ms](short-cv.md) · [Japanese](short-cv.md#ja) · [Español](short-cv.md#es) · [简体中文](short-cv.md#zh)

[i → y → ɛ · 25 ms](short-links.md) · [Japanese](short-links.md#ja) · [Español](short-links.md#es) · [简体中文](short-links.md#zh)

[ɯ → ɑ · cents](curve-links.md) · [Japanese](curve-links.md#ja) · [Español](curve-links.md#es) · [简体中文](curve-links.md#zh)

[ɑ → s · i → y → ɛ](early-release.md) · [Japanese](early-release.md#ja) · [Español](early-release.md#es) · [简体中文](early-release.md#zh)

[IPA 24/48 kHz](timed-ipa.md) · [Japanese](timed-ipa.md#ja) · [Español](timed-ipa.md#es) · [简体中文](timed-ipa.md#zh)

[120 → 80 → 150 BPM](tempo.md) · [Japanese](tempo.md#ja) · [Español](tempo.md#es) · [简体中文](tempo.md#zh)

[a → o](vowel-links.md) · [Japanese](vowel-links.md#ja) · [Español](vowel-links.md#es) · [简体中文](vowel-links.md#zh)

[p/b/m](nasal-context.md) · [IPA ɴ](nasal.md) · [Japanese](nasal.md#ja) · [Español](nasal.md#es) · [简体中文](nasal.md#zh)

[IPA t͡ɕ t͡s](affricates.md) · [Japanese](affricates.md#ja) · [Español](affricates.md#es) · [简体中文](affricates.md#zh)

[IPA ɕ ç ɸ](friction.md) · [Japanese](friction.md#ja) · [Español](friction.md#es) · [简体中文](friction.md#zh)

[IPA ɾ](tap.md) · [Japanese](tap.md#ja) · [Español](tap.md#es) · [简体中文](tap.md#zh)

[Incremental preview](refresh.md) · [Japanese](refresh.md#ja) · [Español](refresh.md#es) · [简体中文](refresh.md#zh)

[PCM window](window.md) · [Japanese](window.md#ja) · [Español](window.md#es) · [简体中文](window.md#zh)

[/b d ɡ/ · --independent-attacks](voiced.md) · [Japanese](voiced.md#ja) · [Español](voiced.md#es) · [简体中文](voiced.md#zh)

[/p t k/](stops.md) · [Japanese](stops.md#ja) · [Español](stops.md#es) · [简体中文](stops.md#zh)

[/m n l/](sonorants.md) · [Japanese](sonorants.md#ja) · [Español](sonorants.md#es) · [简体中文](sonorants.md#zh)

[Breath release](breath.md) · [Japanese](breath.md#ja) · [Español](breath.md#es) · [简体中文](breath.md#zh)

[Phrase dynamics](dynamics.md) · [Japanese](dynamics.md#ja) · [Español](dynamics.md#es) · [简体中文](dynamics.md#zh)

[Vibrato](vibrato.md) · [Japanese](vibrato.md#ja) · [Español](vibrato.md#es) · [简体中文](vibrato.md#zh)

[Legato](legato.md) · [Japanese](legato.md#ja) · [Español](legato.md#es) · [简体中文](legato.md#zh)

[/s/ · /h/](air.md) · [Japanese](air.md#ja) · [Español](air.md#es) · [简体中文](air.md#zh)

[SMF 1 ↔ OSTF Core 6.0.0](import-smf.md) · [Japanese](import-smf.md#ja) · [Español](import-smf.md#es) · [简体中文](import-smf.md#zh)


```sh
# From the repository root, with sdk/python/src on PYTHONPATH
python examples/sdk/singing/check.py
python examples/sdk/singing/preview.py preview-out
python examples/sdk/singing/preview.py solo-out --score examples/sdk/singing/voices.ostf --tracks lead
```

[Score](../../../../../../examples/sdk/singing/voices.ostf) · [CLI](../../../../../../examples/sdk/singing/preview.py) · [Checks](../../../../../../examples/sdk/singing/check.py) · [SDK](../../../../../../sdk/python/src/ostf_sdk/_singing.py)

```text
tick     0     960   1920  2880  3840  4800  5760  6720  7680
IPA      a     o     mi    so    la    la    mi    a
         ja    ja    en    en    zh    es    es    ja
upper    F4    A4    C5    Bb4   A4    G4    F4    F4
lead     D4    F4    A4    G4    F4    E4    D4    D4
lower    D3    F3    A3    G3    F3    E3    D3    D3
```

The diagram shows three parts singing eight shared syllables. Choose a new output directory. Compare warm.wav and bright.wav over the same five seconds. source.ostf is byte-exact. voices.mid carries UTF-8 lyric events. Check plan.json for languages, substitutions and conversion losses. MIDI omits phonetics and timbre.

Internal Python preview only. Select monophonic tracks with 1–256 step tempo events. Supply IPA per syllable. Unsupported syllables become ə. No language-specific reading, lexical tone, expression playback or live switching. These defaults apply to lyric preview. Use --timed-ipa for explicit IPA events and bounded pitch curves.

### Preview limits

1–8 tracks, ≤1 MiB, ≤60 s, integer MIDI 36–84, gates ≥25 ms. One lyric unit per alignment. Further notes in that alignment sustain the vowel. IPA inventory: a i u e o ə ɯ ɑ y ɛ, optionally preceded by one of m n s h l p t k b d ɡ ɾ ɕ ç ɸ t͡ɕ t͡s. Standalone ɴ also accepts ん or ン. Consonants are approximations. Without phonetics, single kana vowels, literal vowels and single ぱぴぷぺぽ, たちつてと, かきくけこ, ばびぶべぼ, だでど, がぎぐげご, らりるれろ, さしすせそ, はひふへほ, まみむめも, なにぬねの or equivalent katakana work. Ambiguous IPA variants, missing links and overlaps raise errors. Only note gates and syllables drive synthesis. Use the original for all other semantics. MIDI format 1 requires a single supported meter. Check UTF-8 interpretation and melismas in the receiving editor. No native project conversion or external editor test is claimed.

Design background: [source and vocal tract filtering](https://www.fon.hum.uva.nl/praat/manual/Source-filter_synthesis_2__Filtering_a_source.html). This example uses weighted harmonics and synthetic resonances. No sampled voices or model weights.
