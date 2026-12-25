# Saved pronunciation · offline-singing/0.2

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/saved-pronunciation.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/saved-pronunciation.md) [![Español](../../../../../images/nav/lang-es.svg)](saved-pronunciation.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/saved-pronunciation.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/saved-pronunciation.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Host](../../../../../../examples/sdk/phoneme-window/xsampa_host.py) · [Test](../../../../../../examples/sdk/phoneme-window/check_saved_pronunciation.py) · [Batch](saved-batch.md) · [Candidates](candidates.md) · [Bank](singer-nasal-release.md) · [Review](singer-pitch-review.md)

Machine-assisted translations · 機械翻訳補助 · Traducción asistida · 机器辅助翻译

Windows x64 · CPython 3.12.14 · 48 kHz · mono s16le · alto.demo · 125 → 60 BPM  
`xsampa_host.render(..., saved_pronunciation=None) -> (reports, audit)`  
`before.ostf` + `origin.json` + `candidate.ostf` → `manual/0.wav` · `direct.ostf` → `fresh/0.wav`  
`unit.9` · text む · pronunciation ム · `voice.lead` m o → m M (IPA m ɯ) · `voice.lower` m o

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -B -X utf8 examples/sdk/phoneme-window/check_saved_pronunciation.py build/pronunciation-demo
```

Python · cwd `examples/sdk/phoneme-window` · PYTHONPATH = absolute `sdk/python/src`

```python
from pathlib import Path
from check_saved_pronunciation import fixture, proposal, render, route
raw, saved = proposal(fixture())
plans, audit = render(raw, Path("unused"), **route("alto.demo", True),
                      saved_pronunciation=saved, inspect_only=True, review=True)
assert audit["savedPronunciation"]["ipa"] == ["m", "ɯ"]
```

## en

Pass the candidate score as bytes. Supply before (original score bytes), origin (the record returned by propose) and voiceId. The host checks both parsed snapshots, then applies one recalled IPA or X-SAMPA candidate through ipa-choice/5. Only the chosen voice sees a temporary IPA spelling during validation. No source write-back. This example accepts one unit, the small token table and one-for-one vowel changes. Stale records, consonant or length changes and competing choice or mapping policies raise ValueError. Unsupported singer phones raise UnsupportedPhonemes. Omit the option to undo. Editing and undo resumed at frame 117360 and reused the unchanged lower request. Edited stems and mix matched fresh IPA. Spanish dictionary origin was checked in preview only. No general G2P, listening, DAW or realtime test.

## ja

候補追加後のスコアをバイト列で渡し、saved_pronunciation に追加前のバイト列 before、propose が返した由来記録 origin、対象声部 voiceId を指定します。両スコアの解析内容を照合し、IPAまたはX-SAMPAの候補を ipa-choice/5 で選択します。照合用のIPA表記は選んだ声部だけで使い、原本を変更しません。対象は対応表にある記号、1歌詞単位、同じ位置の母音の置換です。古い記録、子音や音素数の変更、別の選択・置換ポリシーとの併用は ValueError、音源の未対応音素は UnsupportedPhonemes で返します。指定を外せば取り消せます。編集・取り消しは117360フレームから再開し、下声の要求は同一でした。編集後の両声部とミックスはIPAからの全体合成に一致しました。スペイン語の試験辞書由来の候補は事前確認のみです。一般的な自動発音・試聴・実DAW・リアルタイムは未検証です。

## es

Pase los bytes con la variante y especifique before (bytes originales), origin (registro de propose) y voiceId. Tras comprobar ambas versiones, el anfitrión selecciona una variante IPA o X-SAMPA mediante ipa-choice/5. Solo la voz elegida usa el alias IPA temporal. Se conserva el original. Se admite una unidad y sustitución de vocales en las mismas posiciones de la tabla limitada. Registros obsoletos, cambios de consonantes o cantidad y políticas incompatibles producen ValueError. Un fonema no admitido produce UnsupportedPhonemes. Omita la opción para deshacer. Ambas operaciones se reanudaron en 117360 y reutilizaron la voz inferior. Pistas y mezcla coincidieron con IPA completo. El diccionario español solo se verificó en la vista previa. Sin G2P general, escucha, DAW ni tiempo real.

## zh

传入已添加候选的歌曲字节，并提供 before（原始字节）、origin（propose 返回的来源记录）和 voiceId。宿主核对两个版本后通过 ipa-choice/5 选择 IPA 或 X-SAMPA 候选。仅选中声部在验证时使用临时 IPA 表记，不回写原文件。限一个歌词单元和表内相同位置的元音替换。过期记录、辅音或音素数变化及冲突策略触发 ValueError，音源不支持的音素触发 UnsupportedPhonemes。省略选项即可撤销。编辑和撤销均从117360帧续算，低声部请求不变。编辑后的分轨及混音与完整 IPA 合成一致。西班牙语测试词典仅验证预览。未验证通用自动发音、听感、实际 DAW 或实时处理。
