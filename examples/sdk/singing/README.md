# Offline singing preview · OSTF 6.0.0

[Experimental project exchange · 歌声ファイルの相互変換 · Intercambio experimental · 工程双向转换](../note-exchange.md)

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

Internal Python preview only. Select constant-tempo monophonic tracks. Supply IPA per syllable. Unsupported syllables become ə. No language-specific reading, lexical tone, expression playback or live switching. Explicit vocal performances stop rendering.

### Preview limits

1–8 tracks, ≤1 MiB, ≤60 s, integer MIDI 36–84, gates ≥25 ms. One lyric unit per alignment. Further notes in that alignment sustain the vowel. IPA inventory: a i u e o ə ɯ ɑ, optionally preceded by one of m n s h l. Consonants are approximations. Without phonetics, single kana vowels and literal vowel symbols work. Ambiguous IPA variants, missing links and overlaps raise errors. Only note gates and syllables drive synthesis. Use the original for all other semantics. MIDI format 1 requires a single supported meter. Check UTF-8 interpretation and melismas in the receiving editor. No native project conversion or external editor test is claimed.

Design background: [source and vocal tract filtering](https://www.fon.hum.uva.nl/praat/manual/Source-filter_synthesis_2__Filtering_a_source.html). This example uses weighted harmonics and synthetic resonances. No sampled voices or model weights.
