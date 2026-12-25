# Offline singing preview · OSTF 6.0.0

[![English](../../../../../images/nav/lang-en.svg)](README.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/singing/README.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/examples/sdk/singing/README.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/singing/README.md)

[ɑ → s · i → y → ɛ](../../../../../../examples/sdk/singing/early-release.md#en) · [IPA 24/48 kHz](../../../../../../examples/sdk/singing/timed-ipa.md#en) · [120 → 80 → 150 BPM](../../../../../../examples/sdk/singing/tempo.md#en)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../../examples/sdk/singing/README.md)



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
