# OSTF 6.0.0 · offline-singing/0.2 · --friction-clock

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/affricate-clock.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/affricate-clock.md) [![Español](../../../../../images/nav/lang-es.svg)](affricate-clock.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/affricate-clock.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/affricate-clock.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_affricate_clock.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [ち](affricate-tch.md) · [つ](affricate-ts.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_affricate_clock.py affricate-demo
```

```text
--glottal --friction-clock --affricate-tch --affricate-ts
repeat.ostf       あ       ち        ち        つ        つ
48 kHz · closure           33000     57000     81000     105000
burst                      34000     58000     82000     106000
vowel             24000    36000     60000     84000     108000
*-ab.wav          A  | 500 ms | B (-affclock)
```

| 4 × IPA · extended + compact-wide | A · min r | B · max abs(r) | B · 4–12 kHz |
|---|---:|---:|---:|
| t͡ɕ · 0–4 ms | 0.99997 | 0.26832 | — |
| t͡ɕ · 10.42–30.42 ms | 0.99997 | 0.05983 | 45.2–60.8% |
| t͡s · 0–4 ms | 0.99990 | 0.30523 | — |
| t͡s · 10.42–30.42 ms | 0.99997 | 0.09096 | 83.7–87.9% |

<a id="ja"></a>
## 日本語

新しいフォルダーに出力し、主旋律全体のRMSをそろえた A、B で「ちちつつ」を比較します。二声は各フォルダーの `mix.wav` です。B では声部と破裂の絶対位置に応じて破裂音と摩擦音を変えます。閉鎖と母音のPCMは音量調整前に一致しました。破擦音の設定と `--friction-clock` を併用する場合は旧キャッシュを再生成します。

表は各音を4回ずつ繰り返した別試験です。破裂開始からの時間窓で波形の正規化内積 r を6組ずつ比較し、摩擦部分は高域の電力比も測りました。聞き取りやすさと自然さは未試聴です。

<a id="en"></a>
## English

Use a new directory. Compare ちちつつ in the RMS-matched lead, A then B. Each `mix.wav` includes both voices. B varies burst and hiss by voice and absolute burst frame. Closure and vowel PCM matched before level adjustment. Refresh caches when combining an affricate with the clock option.

The table uses separate probes repeating each syllable four times. Each window starts relative to the burst. We compared six normalized waveform dot products r per profile and measured high-band power share in the hiss. Intelligibility and naturalness remain unassessed by ear.

<a id="es"></a>
## Español

Use una carpeta nueva. Compare ちちつつ en la voz principal con RMS igualado, primero A y luego B. Cada `mix.wav` contiene ambas voces. En B, la explosión y la fricción varían según la voz y la posición absoluta de la explosión. El PCM del cierre y de las vocales coincidió antes del ajuste. Regenere la caché al combinar una africada con la opción de reloj.

La tabla usa pruebas independientes con cuatro repeticiones de cada sílaba. Los intervalos empiezan respecto a la explosión. Se compararon seis productos escalares normalizados r por perfil y la proporción de potencia en la banda alta durante la fricción. Falta evaluar de oído la inteligibilidad y la naturalidad.

<a id="zh"></a>
## 简体中文

指定新目录，按 A、B 顺序比较整体 RMS 匹配后主旋律的“ちちつつ”。每个 `mix.wav` 包含两个声部。B 根据声部和爆破开始的绝对帧位置改变爆破声和摩擦声。调整音量前，闭塞段和元音的 PCM 一致。合用塞擦音和时钟选项时需重新生成缓存。

表格来自每个音节重复四次的独立测试。时间窗以爆破开始为基准，每个歌声比较六组波形的归一化内积 r，并测量摩擦段高频功率占比。尚未听评清晰度和自然度。
