# Offline singing preview · OSTF 6.0.0

[Experimental project exchange · 歌声ファイルの相互変換 · Intercambio experimental · 工程双向转换](../note-exchange.md)

[ɯ → mi · i → no](nasal-links.md) · [ɑ → y · +2 dB](join-level.md) · [RMS · 0 / 0.5 / 1](vowel-level.md) · [日本語](vowel-level.md#ja) · [Español](vowel-level.md#es) · [简体中文](vowel-level.md#zh)

[25–70 ms · PCM](short-tail.md) · [日本語](short-tail.md#ja) · [Español](short-tail.md#es) · [简体中文](short-tail.md#zh)

[CV · 25 ms](short-cv.md) · [日本語](short-cv.md#ja) · [Español](short-cv.md#es) · [简体中文](short-cv.md#zh)

[i → y → ɛ · 25 ms](short-links.md) · [日本語](short-links.md#ja) · [Español](short-links.md#es) · [简体中文](short-links.md#zh)

[ɯ → ɑ · cents](curve-links.md) · [日本語](curve-links.md#ja) · [Español](curve-links.md#es) · [简体中文](curve-links.md#zh)

[ɑ → s · i → y → ɛ](early-release.md) · [日本語](early-release.md#ja) · [Español](early-release.md#es) · [简体中文](early-release.md#zh)

[IPA 24/48 kHz](timed-ipa.md) · [日本語](timed-ipa.md#ja) · [Español](timed-ipa.md#es) · [简体中文](timed-ipa.md#zh)

[120 → 80 → 150 BPM](tempo.md) · [日本語](tempo.md#ja) · [Español](tempo.md#es) · [简体中文](tempo.md#zh)

[a → o](vowel-links.md) · [日本語](vowel-links.md#ja) · [Español](vowel-links.md#es) · [简体中文](vowel-links.md#zh)

[ん → p/b/m, k/ɡ](nasal-context.md) · [IPA ɴ](nasal.md) · [日本語](nasal.md#ja) · [Español](nasal.md#es) · [简体中文](nasal.md#zh)

[IPA t͡ɕ t͡s](affricates.md) · [日本語](affricates.md#ja) · [Español](affricates.md#es) · [简体中文](affricates.md#zh)

[IPA ɕ ç ɸ](friction.md) · [日本語](friction.md#ja) · [Español](friction.md#es) · [简体中文](friction.md#zh)

[IPA ɾ](tap.md) · [日本語](tap.md#ja) · [Español](tap.md#es) · [简体中文](tap.md#zh)

[Incremental preview](refresh.md) · [日本語](refresh.md#ja) · [Español](refresh.md#es) · [简体中文](refresh.md#zh)

[PCM window](window.md) · [日本語](window.md#ja) · [Español](window.md#es) · [简体中文](window.md#zh)

[/b d ɡ/ · --independent-attacks](voiced.md) · [日本語](voiced.md#ja) · [Español](voiced.md#es) · [简体中文](voiced.md#zh)

[/p t k/](stops.md) · [日本語](stops.md#ja) · [Español](stops.md#es) · [简体中文](stops.md#zh)

[/m n l/](sonorants.md) · [日本語](sonorants.md#ja) · [Español](sonorants.md#es) · [简体中文](sonorants.md#zh)

[Breath release](breath.md) · [日本語](breath.md#ja) · [Español](breath.md#es) · [简体中文](breath.md#zh)

[Phrase dynamics](dynamics.md) · [日本語](dynamics.md#ja) · [Español](dynamics.md#es) · [简体中文](dynamics.md#zh)

[Vibrato](vibrato.md) · [日本語](vibrato.md#ja) · [Español](vibrato.md#es) · [简体中文](vibrato.md#zh)

[Legato](legato.md) · [日本語](legato.md#ja) · [Español](legato.md#es) · [简体中文](legato.md#zh)

[/s/ · /h/](air.md) · [日本語](air.md#ja) · [Español](air.md#es) · [简体中文](air.md#zh)

[SMF 1 ↔ OSTF Core 6.0.0](import-smf.md) · [日本語](import-smf.md#ja) · [Español](import-smf.md#es) · [简体中文](import-smf.md#zh)

[![English](../../../docs/images/nav/lang-en.svg)](../../../docs/read/en/examples/sdk/singing/README.md) [![日本語](../../../docs/images/nav/lang-ja.svg)](../../../docs/read/ja/examples/sdk/singing/README.md) [![Español](../../../docs/images/nav/lang-es.svg)](../../../docs/read/es/examples/sdk/singing/README.md) [![简体中文](../../../docs/images/nav/lang-zh.svg)](../../../docs/read/zh/examples/sdk/singing/README.md)

```sh
# From the repository root, with sdk/python/src on PYTHONPATH
python examples/sdk/singing/check.py
python examples/sdk/singing/preview.py preview-out
python examples/sdk/singing/preview.py solo-out --score examples/sdk/singing/voices.ostf --tracks lead
```

[Score](voices.ostf) · [CLI](preview.py) · [Checks](check.py) · [SDK](../../../sdk/python/src/ostf_sdk/_singing.py)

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
