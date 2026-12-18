# Offline singing preview · OSTF 6.0.0

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh)

```sh
# From the repository root, with sdk/python/src on PYTHONPATH
python examples/sdk/singing/check.py
python examples/sdk/singing/preview.py preview-out
python examples/sdk/singing/preview.py solo-out --score examples/sdk/singing/voices.ostf --tracks lead
```

[Score / スコア / Partitura / 乐谱](voices.ostf) · [CLI](preview.py) · [Checks](check.py) · [SDK](../../../sdk/python/src/ostf_sdk/_singing.py)

```text
tick     0     960   1920  2880  3840  4800  5760  6720  7680
IPA      a     o     mi    so    la    la    mi    a
         ja    ja    en    en    zh    es    es    ja
upper    F4    A4    C5    Bb4   A4    G4    F4    F4
lead     D4    F4    A4    G4    F4    E4    D4    D4
lower    D3    F3    A3    G3    F3    E3    D3    D3
```

<a id="ja"></a>
## 日本語

上図は同じ8音節を歌う3声の音程です。新しい出力フォルダーを指定し、warm.wav と bright.wav で同じ5秒間を比較します。原本は source.ostf に保存します。voices.mid は歌詞付きMIDIです。音素と声色はMIDIに残りません。plan.json で言語、代替発音、変換時の省略を確認できます。

Python SDKの内部試作です。一定テンポの単旋律トラックを指定します。各音節にIPAを指定し、未対応なら ə で代用します。言語別の読み推定、声調、歌唱表現の再現、再生中の声の変更には未対応です。詳細な発音時刻を持つ声部は処理を停止します。

<a id="en"></a>
## English

The diagram shows three parts singing eight shared syllables. Choose a new output directory. Compare warm.wav and bright.wav over the same five seconds. source.ostf is byte-exact. voices.mid carries UTF-8 lyric events. Check plan.json for languages, substitutions and conversion losses. MIDI omits phonetics and timbre.

Internal Python preview only. Select constant-tempo monophonic tracks. Supply IPA per syllable. Unsupported syllables become ə. No language-specific reading, lexical tone, expression playback or live switching. Explicit vocal performances stop rendering.

<a id="es"></a>
## Español

El diagrama muestra tres voces con ocho sílabas compartidas. Elija una carpeta nueva y compare los cinco segundos de warm.wav y bright.wav. source.ostf conserva el original. voices.mid incluye la letra, pero omite los fonemas y el timbre. Consulte los idiomas, sustituciones y pérdidas en plan.json.

Prototipo interno de Python para pistas monofónicas a tempo constante. Indique el AFI por sílaba. Las sílabas no admitidas se sustituyen por ə. No hay lectura automática por idioma, tonos léxicos, expresión ni cambios en vivo. Una interpretación vocal explícita detiene el proceso.

<a id="zh"></a>
## 简体中文

图中三个声部共用八个音节。请选择新目录，比较 warm.wav 和 bright.wav 的五秒音频。source.ostf 保留原始字节。voices.mid 包含歌词，省略音素和音色。可在 plan.json 查看语言、替代发音和转换损失。

这是 Python 内部原型。请选择恒定速度的单旋律音轨，为每个音节提供国际音标。暂不支持的音节用 ə 代替。暂不支持按语言自动注音、声调、演唱表情和实时换声。遇到明确的演唱表演数据会停止合成。

---

Machine-assisted text / 機械支援による記述 / Texto asistido por máquina / 机器辅助编写

### Preview limits

1–8 tracks, ≤1 MiB, ≤60 s, integer MIDI 36–84, gates ≥25 ms. One lyric unit per alignment. Further notes in that alignment sustain the vowel. IPA inventory: a i u e o ə ɯ ɑ, optionally preceded by one of m n s h l. Consonants are approximations. Without phonetics, single kana vowels and literal vowel symbols work. Ambiguous IPA variants, missing links and overlaps raise errors. Only note gates and syllables drive synthesis. Use the original for all other semantics. MIDI format 1 requires a single supported meter. Check UTF-8 interpretation and melismas in the receiving editor. No native project conversion or external editor test is claimed.

Design background: [source and vocal tract filtering](https://www.fon.hum.uva.nl/praat/manual/Source-filter_synthesis_2__Filtering_a_source.html). This example uses weighted harmonics and synthetic resonances. No sampled voices or model weights.
