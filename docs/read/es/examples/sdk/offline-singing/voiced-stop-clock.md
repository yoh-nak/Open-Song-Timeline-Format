# OSTF 6.0.0 · offline-singing/0.2 · --friction-clock

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/voiced-stop-clock.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/voiced-stop-clock.md) [![Español](../../../../../images/nav/lang-es.svg)](voiced-stop-clock.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/voiced-stop-clock.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/voiced-stop-clock.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Example](../../../../../../examples/sdk/offline-singing/check_voiced_stop_clock.py) · [おんがくを](mora-stop.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_voiced_stop_clock.py voiced-demo
```

```text
--glottal --friction-clock --bilabial-b --alveolar-d --velar-g
repeat.ostf      あ       ば       だ       が       ば
48 kHz closure            33000    57000    81000    105000
burst                     35472    59424    83184    107472
vowel            24000    36000    60000    84000    108000
music.ostf       お       ん       が       く       を
{profile}-ab.wav     A (no burst clock) | 500 ms | B (vburst2)
{profile}-air-ab.wav A (vburst)         | 500 ms | B (vburst2)
```

| MIDI 69 · 4 × IPA | A · min r | B · max abs(r) | max abs(Δ RMS) |
|---|---:|---:|---:|
| ba | 0.99999 | 0.89445 / 0.90356 | 0.403 dB |
| da | 0.99999 | 0.65453 / 0.66638 | 0.017 dB |
| ɡa · velar-g2 | >0.99 | 0.63492 / 0.65478 | 0.031 dB |

| MIDI 69 · max abs(r) | voice · 0–4 ms | noise · 0–4 ms | PCM · 4 ms → vowel · vburst → vburst2 | max abs(Δ RMS) |
|---|---:|---:|---:|---:|
| extended-b-air-ab.wav | 1.00000 | 0.51325 | 0.99954 → 0.99837 | 0.130 dB |
| extended-d-air-ab.wav | 1.00000 | 0.40120 | 0.99927 → 0.99841 | 0.140 dB |
| extended-ɡ-air-ab.wav | 1.00000 | 0.23086 | 0.99685 → 0.99588 | 0.058 dB |
| compact-wide-b-air-ab.wav | 1.00000 | 0.50835 | 0.99953 → 0.99841 | 0.107 dB |
| compact-wide-d-air-ab.wav | 1.00000 | 0.40260 | 0.99920 → 0.99798 | 0.164 dB |
| compact-wide-ɡ-air-ab.wav | 1.00000 | 0.26017 | 0.99691 → 0.99603 | 0.048 dB |

<a id="ja"></a>
## 日本語

息の違いだけを聴くには extended-air-ab.wav または compact-wide-air-ab.wav を使います。歌手名と -air-ab.wav の間に -b、-d、-ɡ が付くファイルでは同じ音節を4回繰り返します。旧版 vburst、0.5 秒の無音、新版 vburst2 の順で全長の RMS を揃えました。最初の 4 ms を保ち、その後の息を声部と破裂時刻に合わせて変え、母音の直前で元の波形に戻します。

2番目の表は冒頭の合成前の有声成分（息を含む）と破裂ノイズ、続く区間の出力 PCM を別々に測った結果です。同音程の声が支配的で、後半の相関は依然高いままです。

新規フォルダーに出力し、主旋律全体のRMSをそろえた A、B で「ばだがば」を比較します。B は声部と破裂時刻に合わせてノイズを変え、声帯振動との重なりに応じてノイズの音量だけを調整します。対象の子音と `--friction-clock` を併用する場合は旧キャッシュを再生成します。IPA の ɡ は U+0261 です。

表は各音節を4回繰り返す別試験です。破裂後4 msの波形の正規化内積 r を6組ずつ測りました。B は Extended、Compact Wide の順です。閉鎖と母音のPCMは一致しました。`music-ab.wav` の「ん」から「が」では、声帯モデルの位相から求めた5地点の音程が一致しました。自然さと聞き取りやすさは未試聴です。

<a id="en"></a>
## English

For the airflow change alone use extended-air-ab.wav or compact-wide-air-ab.wav. Files with -b, -d or -ɡ before -air-ab.wav repeat one syllable four times. Whole leads are RMS matched, vburst then 0.5 s silence then vburst2. The first 4 ms stay intact. Later airflow varies by voice and burst frame and returns to the original waveform at the vowel boundary.

The second table separates the initial voice including air and the burst noise before mixing, then measures output PCM after 4 ms. The same pitched voice dominates, so the later correlations remain high.

Use a new directory and compare ばだがば in the RMS-matched lead, A then B. B varies noise by voice and burst frame and scales only the noise to account for overlap with voicing. Refresh caches when using these stops with `--friction-clock`. IPA ɡ is U+0261.

Separate probes repeat each syllable four times. The table summarizes six normalized waveform dot products r in the first 4 ms per profile, B in Extended / Compact Wide order. Closure and vowel PCM matched. For ん to が in `music-ab.wav`, pitch derived from glottal phase matched at five points. Listening quality and intelligibility remain unassessed.

<a id="es"></a>
## Español

Para aislar el cambio de aire use extended-air-ab.wav o compact-wide-air-ab.wav. Los archivos con -b, -d o -ɡ antes de -air-ab.wav repiten una sílaba cuatro veces. Se igualó el RMS de la melodía completa. Tras vburst hay 0,5 s de silencio y luego vburst2. Se conservan los primeros 4 ms. Después el aire varía según la voz y el instante de la explosión y vuelve a la onda original al llegar a la vocal.

La segunda tabla separa la voz inicial con aire y el ruido antes de mezclarlos y mide el PCM de salida después de 4 ms. Predomina la misma nota y las correlaciones siguen siendo altas.

Use una carpeta nueva y compare ばだがば en la voz principal con RMS igualado, primero A y luego B. B varía el ruido según la voz y el inicio de la explosión. Solo ajusta el nivel del ruido según su superposición con la vibración glótica. Regenere la caché al combinar estas oclusivas con `--friction-clock`. El símbolo IPA ɡ es U+0261.

En pruebas separadas se repite cada sílaba cuatro veces. La tabla resume seis productos escalares normalizados r en los primeros 4 ms por perfil, con B en orden Extended / Compact Wide. El PCM del cierre y las vocales coincidió. De ん a が en `music-ab.wav` coincidió la altura calculada a partir de la fase glótica en cinco puntos. Quedan por evaluar la naturalidad y la inteligibilidad.

<a id="zh"></a>
## 简体中文

仅比较气流变化时，请使用 extended-air-ab.wav 或 compact-wide-air-ab.wav。在 -air-ab.wav 前带 -b、-d 或 -ɡ 的文件会重复同一音节四次。按整段主旋律匹配 RMS，依次播放 vburst、0.5 秒静音和 vburst2。前 4 毫秒保持不变。随后气流随声部及爆破时刻变化，到元音边界时恢复原波形。

第二张表分别测量混合前的起始有声部分（含气流）和爆破噪声，以及 4 毫秒后的输出 PCM。相同音高的歌声占主导，后段的相关性仍然很高。

指定新目录，按 A、B 顺序比较整体 RMS 匹配后主旋律的“ばだがば”。B 根据声部和爆破时刻改变噪声，并根据它与声带振动的叠加情况只调节噪声音量。合用这些塞音与 `--friction-clock` 时请重新生成缓存。IPA 字符 ɡ 为 U+0261。

另行测试时每个音节重复四次。表中汇总每个歌声在爆破开始后 4 ms 的六对波形归一化内积 r，B 按 Extended / Compact Wide 排列。闭塞段和元音的 PCM 一致。`music-ab.wav` 从 ん 到 が 的五个测量点上，根据声门相位计算的音高一致。尚未听评自然度和清晰度。
