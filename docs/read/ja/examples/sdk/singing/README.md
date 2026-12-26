<a id="offline-singing-preview--ostf-600"></a>
# オフライン歌声合成プレビュー · OSTF 6.0.0

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/singing/README.md) [![日本語](../../../../../images/nav/lang-ja.svg)](README.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/examples/sdk/singing/README.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/singing/README.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../../examples/sdk/singing/README.md)


[Experimental project exchange · 歌声ファイルの相互変換 · Intercambio experimental · 工程双向转换](../note-exchange.md)

[→ mi・i → no](nasal-links.md) · [ɑ → y · +2 dB](join-level.md) · [RMS · 0 / 0.5 / 1](vowel-level.md) · [日本語](vowel-level.md#ja) · [Español](vowel-level.md#es) · [简体中文](vowel-level.md#zh)

[25～70 ms・PCM](short-tail.md) · [日本語](short-tail.md#ja) · [Español](short-tail.md#es) · [简体中文](short-tail.md#zh)

[CV・25ミリ秒](short-cv.md) · [日本語](short-cv.md#ja) · [Español](short-cv.md#es) · [简体中文](short-cv.md#zh)

[i → y → ɛ · 25 ミリ秒](short-links.md) · [日本語](short-links.md#ja) · [Español](short-links.md#es) · [简体中文](short-links.md#zh)

[ɯ → ɑ · セント](curve-links.md) · [日本語](curve-links.md#ja) · [Español](curve-links.md#es) · [简体中文](curve-links.md#zh)

[ɑ → s · i → y → ɛ](early-release.md) · [日本語](early-release.md#ja) · [Español](early-release.md#es) · [简体中文](early-release.md#zh)

[IPA 24/48 kHz](timed-ipa.md) · [日本語](timed-ipa.md#ja) · [Español](timed-ipa.md#es) · [简体中文](timed-ipa.md#zh)

[120 → 80 → 150 BPM](tempo.md) · [日本語](tempo.md#ja) · [Español](tempo.md#es) · [简体中文](tempo.md#zh)

[a → o](vowel-links.md) · [日本語](vowel-links.md#ja) · [Español](vowel-links.md#es) · [简体中文](vowel-links.md#zh)

[ん → p/b/m, k/ɡ](nasal-context.md) · [IPA ɴ](nasal.md) · [日本語](nasal.md#ja) · [Español](nasal.md#es) · [简体中文](nasal.md#zh)

[IPA t͡ɕ t͡s](affricates.md) · [日本語](affricates.md#ja) · [Español](affricates.md#es) · [简体中文](affricates.md#zh)

[IPA ɕ ç ɸ](friction.md) · [日本語](friction.md#ja) · [Español](friction.md#es) · [简体中文](friction.md#zh)

[IPA ɾ](tap.md) · [日本語](tap.md#ja) · [Español](tap.md#es) · [简体中文](tap.md#zh)

[イントレメンタルプレビュー](refresh.md) · [日本語](refresh.md#ja) · [Español](refresh.md#es) · [简体中文](refresh.md#zh)

[PCMウィンドウ](window.md) · [日本語](window.md#ja) · [Español](window.md#es) · [简体中文](window.md#zh)

[/b d ll / - 独立アタック](voiced.md) · [日本語](voiced.md#ja) · [Español](voiced.md#es) · [简体中文](voiced.md#zh)

[/p t k/](stops.md) · [日本語](stops.md#ja) · [Español](stops.md#es) · [简体中文](stops.md#zh)

[/m n l/](sonorants.md) · [日本語](sonorants.md#ja) · [Español](sonorants.md#es) · [简体中文](sonorants.md#zh)

[Breathリリース](breath.md) · [日本語](breath.md#ja) · [Español](breath.md#es) · [简体中文](breath.md#zh)

[フレーズの動的](dynamics.md) · [日本語](dynamics.md#ja) · [Español](dynamics.md#es) · [简体中文](dynamics.md#zh)

[Vibrato](vibrato.md) · [日本語](vibrato.md#ja) · [Español](vibrato.md#es) · [简体中文](vibrato.md#zh)

[Legato](legato.md) · [日本語](legato.md#ja) · [Español](legato.md#es) · [简体中文](legato.md#zh)

[/s/ · /h/](air.md) · [日本語](air.md#ja) · [Español](air.md#es) · [简体中文](air.md#zh)

[SMF 1 ↔ OSTF コア 6.0.0](import-smf.md) · [日本語](import-smf.md#ja) · [Español](import-smf.md#es) · [简体中文](import-smf.md#zh)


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

上図は同じ8音節を歌う3声の音程です。新しい出力フォルダーを指定し、warm.wav と bright.wav で同じ5秒間を比較します。source.ostf は原本とバイト単位で一致します。voices.mid にはUTF-8の歌詞イベントが入ります。言語、代替発音、変換時の省略は plan.json で確認できます。MIDIでは音素と声色が省略されます。

Python SDKの内部試作です。テンポ指定が1〜256件の単旋律トラックを指定し、各音節にIPAを入力します。未対応の音節は ə に置き換わります。言語別の読み推定、声調、歌唱表現の再生、再生中の切り替えは未対応です。以上は既定の歌詞プレビューの条件です。時刻指定のIPAと対応範囲内の音程曲線は --timed-ipa で読み込めます。

<a id="preview-limits"></a>
### プレビューの対応範囲

1–8 tracks, ≤1 MiB, ≤60 s, integer MIDI 36–84, gates ≥25 ms. One lyric unit per alignment. Further notes in that alignment sustain the vowel. IPA inventory: a i u e o ə ɯ ɑ y ɛ, optionally preceded by one of m n s h l p t k b d ɡ ɾ ɕ ç ɸ t͡ɕ t͡s. Standalone ɴ also accepts ん or ン. Consonants are approximations. Without phonetics, single kana vowels, literal vowels and single ぱぴぷぺぽ, たちつてと, かきくけこ, ばびぶべぼ, だでど, がぎぐげご, らりるれろ, さしすせそ, はひふへほ, まみむめも, なにぬねの or equivalent katakana work. Ambiguous IPA variants, missing links and overlaps raise errors. Only note gates and syllables drive synthesis. Use the original for all other semantics. MIDI format 1 requires a single supported meter. Check UTF-8 interpretation and melismas in the receiving editor. No native project conversion or external editor test is claimed.

設計資料 [音源と声道のフィルタリング](https://www.fon.hum.uva.nl/praat/manual/Source-filter_synthesis_2__Filtering_a_source.html)。この例では重み付き倍音と合成共鳴を使います。収録音声やモデルの重みは使いません。
