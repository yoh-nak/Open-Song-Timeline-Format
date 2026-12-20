# OSTF 6.0.0 · offline-singing/0.2 · --long-breath + --breath-variation

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/glottal-air.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/glottal-air.md) [![Español](../../../../../images/nav/lang-es.svg)](glottal-air.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/glottal-air.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/glottal-air.md)

[Español](#es)


[高音の立ち上がり / High vowel entries / Ataques agudos / 高音起音](voiced-entry.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_glottal_air.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Breath](long-breath.md) · [Entry](breath-variation.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_glottal_air.py air-demo
```

```text
repeat.ostf             あ             あ             あ
48 kHz frame          252000         276000         300000
MIDI                     69             69             69
                      400 ms |100 ms| 400 ms |100 ms| 500 ms
extended-ab.wav       A → 500 ms → B
compact-wide-ab.wav   A → 500 ms → B
extended/mix.wav      B + harmony
```

measurements.json · residual correlation · A → B · 48 kHz

Singer | 1 ↔ 2 | 2 ↔ 3 | max abs Δ RMS (dB) | max abs Δ pitch (Hz)
---|---:|---:|---:|---:
extended | 0.99997 → 0.09393 | 0.97348 → 0.02299 | 0.00546 | 0.01203
compact-wide | 0.99995 → 0.16900 | 0.95002 → 0.00416 | 0.00492 | 0.01355

<a id="ja"></a>
## 日本語

音量をそろえた主旋律の最後の「あ」3回を聴き比べます。B では母音の気流音を声部IDと絶対フレーム位置から生成し、休符後に同じノイズが繰り返されるのを防ぎます。表は調整前の測定値です。各母音の開始120〜220 msの波形と、その25 ms後の波形との差を取ります。440 Hzの11周期分をずらして周期成分を抑え、隣り合う音の差分波形を比較しました。差分には振幅変化も含まれます。併用時は旧キャッシュを再生成してください。自然さの聴感評価は未実施です。

<a id="en"></a>
## English

Compare the final three あ in the RMS-matched leads. B draws vowel airflow noise from the voice ID and absolute frame, avoiding a repeated noise sequence after rests. Before matching, subtract samples 25 ms apart over 120–220 ms from each onset. This shift spans 11 cycles at 440 Hz. Correlate adjacent residuals, which can also contain amplitude changes. Rebuild combined caches. Naturalness awaits listening tests.

<a id="es"></a>
## Español

Compare las tres últimas あ en las voces principales igualadas en RMS. B genera el ruido de aire de las vocales según el identificador de voz y la posición absoluta para evitar repeticiones tras las pausas. Antes del ajuste se restan muestras separadas por 25 ms entre 120 y 220 ms desde cada ataque. El desfase equivale a 11 ciclos a 440 Hz. La correlación compara residuos consecutivos, que también pueden incluir cambios de amplitud. Regenere la caché combinada. Falta evaluar la naturalidad.

<a id="zh"></a>
## 简体中文

主唱已对齐均方根电平，请比较最后三个“あ”。B 根据声部标识和绝对帧位置生成元音气流噪声，避免休止后重复同一段噪声。调平前，在每次起音后 120 至 220 ms 内，将相隔 25 ms 的采样值相减。该间隔相当于 440 Hz 的 11 个周期。表中比较相邻差分波形的相关性，差分中也可能包含振幅变化。请重新生成组合模式的缓存。自然度尚未听评。
