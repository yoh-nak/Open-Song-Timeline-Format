<a id="offline-singing-preview--ostf-600"></a>
# オフライン歌声合成プレビュー · OSTF 6.0.0

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/singing/README.md) [![日本語](../../../../../images/nav/lang-ja.svg)](README.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/examples/sdk/singing/README.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/singing/README.md)

[ɑ → s · i → y → ɛ](../../../../../../examples/sdk/singing/early-release.md#ja) · [IPA 24/48 kHz](../../../../../../examples/sdk/singing/timed-ipa.md#ja) · [120 → 80 → 150 BPM](../../../../../../examples/sdk/singing/tempo.md#ja)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../../examples/sdk/singing/README.md)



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

1〜8トラック、1 MiB以下、60秒以下、整数MIDIノート番号36〜84、発音長25 ms以上に対応します。各対応付けに歌詞単位は1つです。同じ対応付けの後続ノートでは母音を伸ばします。IPAは a i u e o ə ɯ ɑ y ɛ と、それらの前に置く m n s h l p t k b d ɡ ɾ ɕ ç ɸ t͡ɕ t͡s のいずれか1音に対応します。単独の ɴ は「ん」「ン」にも対応します。子音は近似です。音素指定がない場合は、かなの母音、母音記号、「ぱぴぷぺぽ・たちつてと・かきくけこ・ばびぶべぼ・だでど・がぎぐげご・らりるれろ・さしすせそ・はひふへほ・まみむめも・なにぬねの」と対応するカタカナの各1文字を使えます。曖昧なIPA、参照の欠落や重なりはエラーです。合成には発音長と音節を使い、その他の情報は原本を参照してください。MIDI format 1は対応する拍子1種類が必要です。受け取り側でUTF-8とメリスマの解釈を確認してください。他製品のプロジェクト変換と外部エディターでの試験は対象外です。

設計資料 [音源と声道のフィルタリング](https://www.fon.hum.uva.nl/praat/manual/Source-filter_synthesis_2__Filtering_a_source.html)。この例では重み付き倍音と合成共鳴を使います。収録音声やモデルの重みは使いません。
