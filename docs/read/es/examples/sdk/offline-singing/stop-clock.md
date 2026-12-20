# OSTF 6.0.0 · offline-singing/0.2 · --friction-clock

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/stop-clock.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/stop-clock.md) [![Español](../../../../../images/nav/lang-es.svg)](stop-clock.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/stop-clock.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/stop-clock.md)

[Español](#es)


[語末の気流 / Final airflow / Aire final / 词尾气流](stop-air.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Example](../../../../../../examples/sdk/offline-singing/check_stop_clock.py) · [Other consonants](friction-clock.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_stop_clock.py stop-demo
```

```text
--glottal --friction-clock --bilabial-p --alveolar-t --velar-k
repeat.ostf        あ       ぱ       た       か       ぱ
48 kHz closure             33000    57000    81000    105000
burst                      34848    58944    82500    106848
vowel             24000    36000    60000    84000    108000
*-ab.wav          A (previous) | 500 ms | B (-stopclock)
```

| MIDI 69 · 4 × IPA | B · max abs(r) · burst 4 ms | B · max abs(r) · air 8 ms | max abs(Δ RMS) A → B |
|---|---:|---:|---:|
| pa | 0.4694 | 0.5619 | 0.49 dB |
| ta | 0.3033 | 0.6223 | 0.91 dB |
| ka | 0.3859 | 0.6996 | 0.50 dB |

<a id="ja"></a>
## 日本語

新しいフォルダーに出力し、全体RMSを合わせた主旋律の「ぱたかぱ」を A、B の順で比較します。二声は各フォルダーの `mix.wav` です。B は声部と破裂の時刻に合わせて破裂音と息を変え、母音の直前で元の気流に戻します。対象の子音と `--friction-clock` の併用時は旧キャッシュを再生成します。

表は別の試験で、同じ音節を4回繰り返した6組の波形の正規化内積 r と変更前後の音量差を2種類の歌声で測ったものです。破裂直後4 msと母音直前8 msを測定し、A の r はすべて0.9997以上でした。自然さや聞き取りやすさは未試聴です。

<a id="en"></a>
## English

Use a new folder and compare ぱたかぱ in the RMS-matched lead, A then B. Each `mix.wav` contains both voices. B varies burst and air by voice and absolute burst frame, returning to the original airflow at the vowel boundary. Regenerate caches when combining these stops with `--friction-clock`.

Separate probes repeat each syllable four times. The table summarizes six normalized waveform dot products r per profile and level changes across two profiles. We measured the first 4 ms of the burst and last 8 ms before the vowel. All A values of r exceeded 0.9997. Naturalness and intelligibility remain unassessed by ear.

<a id="es"></a>
## Español

Use una carpeta nueva. Compare ぱたかぱ en la voz principal con RMS igualado, primero A y luego B. Cada `mix.wav` contiene ambas voces. B varía la explosión y el soplo según la voz y la posición absoluta de la explosión. El flujo original se recupera al comenzar la vocal. Regenere la caché al combinar estas oclusivas con `--friction-clock`.

En pruebas separadas se repite cada sílaba cuatro veces. La tabla resume seis productos escalares normalizados r por perfil y los cambios de nivel en dos perfiles. Se midieron los primeros 4 ms de la explosión y los últimos 8 ms antes de la vocal. En A, r superó 0,9997 en todos los casos. Quedan por evaluar la naturalidad y la inteligibilidad.

<a id="zh"></a>
## 简体中文

指定新目录，按 A、B 顺序比较整体 RMS 匹配后主旋律中的“ぱたかぱ”。各 `mix.wav` 包含两个声部。B 根据声部和爆破开始的绝对帧位置改变爆破声和气流声，在元音边界恢复原有气流。合用这些塞音与 `--friction-clock` 时请重新生成缓存。

另行测试时，每个音节重复四次。表中汇总两个歌声各六对波形的归一化内积 r 和音量变化。测量窗口为爆破开始后 4 ms 和元音前 8 ms。A 的 r 均高于 0.9997。自然度和清晰度尚未听评。
