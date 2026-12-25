# IPA ↔ X-SAMPA · 21 · timed-xsampa/1

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/fricative-map.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/fricative-map.md) [![Español](../../../../../images/nav/lang-es.svg)](fricative-map.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/fricative-map.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/fricative-map.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Test](../../../../../../examples/sdk/phoneme-window/check_fricative_notation.py) · [Tokens](../../../../../../examples/sdk/phoneme-window/check_candidates.py) · [Timing](timed-notation.md) · [Host](../../../../../../examples/sdk/phoneme-window/xsampa_host.py) · [Rest edits](rest-resume.md)

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

Windows x64 · CPython 3.12.14 · 48 kHz mono s16le · `extended` → `compact-wide`

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -B -X utf8 examples/sdk/phoneme-window/check_fricative_notation.py build/fricative-demo
```

```json
{
  "ipa":    ["s","a","i","ɯ","ɑ","t","m","n","e","o","u","y","ɛ","h","z","k","p","ɕ","ɸ","ç","ɾ"],
  "xsampa": ["s","a","i","M","A","t","m","n","e","o","u","y","E","h","z","k","p","s\\","p\\","C","4"]
}
```

| IPA | X-SAMPA | Event | Frames [start, end) |
|---|---|---|---|
| ɸ | `p\` | s.lead | [21000, 24000) |
| ɕ | `s\` | s.lead.2 | [102000, 108000) |

## en

Use a new output directory. Each string represents one event. The backslash is escaped in JSON. Candidates, timed edits and host input now share 21 pairs. Unknown tokens still block conversion. The two fricatives above require `--glottal --bilabial --fricative-sh` in this test. Without these options preflight identified both events. For each singer the IPA and X-SAMPA stems and mix matched byte for byte. Switching lead preserved the lower stem. The two `*-matched.wav` previews target whole-file RMS 2000. No listening, product, DAW or realtime verification.

## ja

新しい出力先を指定します。各文字列は1音素で、JSONではバックスラッシュを二重に書きます。発音候補、時刻付き音素の編集、ホスト入力で同じ21組を使います。未登録記号があれば変換を止めます。今回の2音素には `--glottal --bilabial --fricative-sh` を指定し、省略時は合成前に両イベントを検出しました。各シンガーでIPAとX-SAMPAの声部別WAVとミックスがバイト単位で一致し、主声部の切替時に下声を再利用しました。比較用の `*-matched.wav` は全区間のRMSを2000に揃えます。試聴、製品連携、実DAW、実時間動作は未検証です。

## es

Use un directorio nuevo. Cada cadena representa un evento y la barra inversa se duplica en JSON. Las opciones de pronunciación, los eventos y el host comparten 21 pares. Un símbolo desconocido detiene la conversión. Sin `--glottal --bilabial --fricative-sh` se detectaron ambos eventos antes de sintetizar. Para cada cantante, las pistas y la mezcla de IPA y X-SAMPA fueron idénticas en bytes. Se reutilizó la voz inferior al cambiar la principal. Los archivos `*-matched.wav` tienen un RMS objetivo de 2000 sobre el archivo completo. Sin pruebas de escucha, productos, DAW ni tiempo real.

## zh

请使用新目录。每个字符串对应一个事件，JSON 中反斜杠需转义。发音候选、定时音素和宿主共享 21 组映射。未知符号会阻止转换。省略 `--glottal --bilabial --fricative-sh` 时，合成前即可查出两个事件。每位歌手的 IPA 和 X-SAMPA 分轨与混音逐字节一致。切换主声部时复用了低声部。`*-matched.wav` 的全文件目标 RMS 为 2000。未验证听感、产品互通、实际 DAW 或实时运行。
