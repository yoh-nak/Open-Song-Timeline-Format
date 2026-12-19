# OSTF 6.0.0 · offline-singing/0.2 · --nasal-core

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](check_nasal_core.py) · [Engine](continuous.py) · [Release](close-tail.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_nasal_core.py nasal-demo
~~~

~~~text
mi mano、なみやむ · D5 · 48 kHz mono · RMS matched
A = --phrase-v2 --breath-tail --smooth-cadence --close-support --final-breath --close-tail
B = A + --nasal-core
nasal-demo/{extended,compact-unrounded,compact}.wav   A → 0.5 s → B

frame     48960       50400     50880     51360     51840
          |    m      |  ɯ or u                         …
time                 0 ms      10 ms     20 ms     30 ms
F0 ramp A             |-----------------------------|
F0 ramp B             |---------------| 15.6 ms
~~~

| D5 | IPA | F0 0–10 ms (dBFS) | F0 10–20 ms (dBFS) | Δ RMS 0–10 ms (dB) |
|---|---|---:|---:|---:|
| extended | ɯ | −23.77 → −19.87 | −15.62 → −11.53 | +0.22 |
| compact-unrounded | ɯ | −20.60 → −18.35 | −15.60 → −11.43 | +0.63 |
| compact | ɯ → u | −18.54 → −15.52 | −12.03 → −9.05 | +1.57 |

`--nasal-core` · requires `--nasal-m --nasal-blend --close-support` · `stateFormat` + `+nasal-core/1` · `engineId` suffix `-nasalcore/1`

<a id="ja"></a>
## 日本語

「む」の先行する /m/ に続き、同じノートの頭で /ɯ/ または /u/ の基音を早く立ち上げます。ピッチカーブのない母音で、A4からD5、60から100ミリ秒にかけて補正を強めます。表は指定音高の成分を10ミリ秒ずつ測った値です。A4と子音の波形、声帯パルスの位相は一致しました。母音から再開しても全体合成と一致します。

compact の代替には日本語用の明示マップを使います。最初の20ミリ秒で測った第3倍音と第2倍音の比は、原音と代替音の間で10.55 dBから9.83 dBの差になりました。聴き分けや自然さは未評価です。

<a id="en"></a>
## English

After an anticipated /m/, bring in the fundamental of /ɯ/ or /u/ earlier at the same note’s onset. For unbent vowels the effect grows from A4 to D5 and from 60 to 100 ms. The table projects the scored frequency over 10 ms windows. A4 audio, consonant samples and pulse phase matched. Resuming at the vowel reproduced the full render’s suffix.

Compact uses an explicit Japanese map. The difference in H3/H2 between native and mapped vowels over the first 20 ms narrowed from 10.55 to 9.83 dB. Perceived distinction and naturalness remain untested.

<a id="es"></a>
## Español

Tras la /m/ anticipada, la fundamental de /ɯ/ o /u/ entra antes al comienzo de la misma nota. Sin curva de altura, la intensidad del ajuste aumenta de la4 a re5 y de 60 a 100 ms. La tabla mide la componente de la frecuencia escrita en ventanas de 10 ms. Coincidieron las muestras de la4, la consonante y la fase de los pulsos. Reanudar desde la vocal reprodujo el tramo final completo.

Compact usa un mapa explícito para japonés. La diferencia de H3/H2 entre las vocales original y aproximada en los primeros 20 ms pasó de 10,55 a 9,83 dB. Falta evaluar la distinción auditiva y la naturalidad.

<a id="zh"></a>
## 简体中文

在提前发出的 /m/ 之后，让同一音符起点的 /ɯ/ 或 /u/ 基频成分更早增强。对于没有音高曲线的元音，调整力度从 A4 到 D5、从 60 到 100 毫秒逐渐增强。表中按 10 毫秒窗口测量指定频率的分量。A4 波形、辅音采样和声门脉冲相位保持一致。从元音恢复合成所得的尾段与完整合成一致。

compact 使用明确的日语映射。前 20 毫秒内，原元音与替代元音的第三与第二谐波之比的差距从 10.55 dB 缩至 9.83 dB。听觉辨识度和自然度尚未评估。
