# --air-valley · offline-singing/0.2

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/air-valley.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/air-valley.md) [![Español](../../../../../images/nav/lang-es.svg)](air-valley.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/air-valley.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/air-valley.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Test](../../../../../../examples/sdk/phoneme-window/check_air_valley.py) · [airvalley2](valley-cycles.md) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [IPA ↔ X-SAMPA](fricative-map.md) · [Air handoff](../offline-singing/air-handoff.md)

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

Windows x64 · CPython 3.12.14 · 48 kHz mono s16le · /ɸ/ → /ɯ/ @ 24000 · /ɕ/ → /i/ @ 108000

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -B -X utf8 examples/sdk/phoneme-window/check_air_valley.py build/valley-demo
```

| Singer | /ɯ/ RMS dip before (dB) | After (dB) | /i/ PCM |
|---|---:|---:|---|
| extended | 3.61 | 2.00 | = |
| compact-wide | 2.65 | 2.45 | = |

## en

Use a new output directory. Compare each singer's before and after WAVs at whole-file RMS 2000. The table uses raw PCM and compares 0–3 ms with the quieter of 3–6 and 6–9 ms. Add `--air-valley` to `--air-handoff --air-onset-level` to lift both middle windows by up to 2 dB only when both are below both outer windows (0–3 and 9–12 ms). Applies to note-aligned vowels with over 9 ms incoming air, excluding marked palatal openings. The default is unchanged. A late consonant edit matched fresh PCM, restart state and mix. No listening, DAW or realtime evaluation.

## ja

新しい出力先を指定し、各シンガーの補正前後を全区間のRMSが2000のWAVで比較できます。表は正規化前の波形で、母音開始から0～3ミリ秒と、3～6、6～9ミリ秒のうち小さい方との音量差です。`--air-handoff --air-onset-level` に `--air-valley` を追加すると、中央の2区間がともに前後の区間（0～3、9～12ミリ秒）を下回る場合に最大2 dB補います。ノートと同時に始まり、息の移行が9ミリ秒を超える母音が対象です。専用の口蓋音処理中は除きます。既定動作は変わりません。後半の子音変更後に波形、再開状態、ミックスが全体合成と一致しました。聴感、実DAW、実時間動作は未評価です。

## es

Use un directorio nuevo. Compare los WAV de cada cantante con RMS global 2000. La tabla compara el PCM original de 0–3 ms con el menor nivel de 3–6 y 6–9 ms. Añada `--air-valley` a `--air-handoff --air-onset-level`. Solo si ambos tramos centrales quedan por debajo de los dos extremos (0–3 y 9–12 ms) se elevan hasta 2 dB. Se aplica a vocales alineadas con la nota con más de 9 ms de aire entrante, salvo aperturas palatales marcadas. El valor predeterminado se conserva. Tras editar una consonante posterior coincidieron PCM, estado y mezcla con la síntesis completa. Sin pruebas de escucha, DAW ni tiempo real.

## zh

使用新目录。每位歌手的前后对比 WAV 全文件 RMS 均为 2000。表中用原始 PCM 比较 0–3 毫秒与 3–6、6–9 毫秒中较低的电平。给 `--air-handoff --air-onset-level` 添加 `--air-valley`，仅当中间两段均低于前后两段（0–3、9–12 毫秒）时，最多提升 2 dB。适用于与音符同时开始且气声过渡超过 9 毫秒的元音，排除专门标记的腭音起始。默认行为不变。修改后段辅音后，PCM、恢复状态和混音与完整合成一致。未评估听感、实际 DAW 或实时运行。
