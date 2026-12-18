# OSTF 6.0.0 · offline-singing/0.2 · --friction-clock

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](continuous.py) · [Example](check_voiced_stop_clock.py) · [おんがくを](mora-stop.md) · [Index](README.md)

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
*-ab.wav         A (previous) | 500 ms | B (-vburst)
```

| MIDI 69 · 4 × IPA | A · min r | B · max abs(r) | max abs(Δ RMS) |
|---|---:|---:|---:|
| ba | 0.99999 | 0.89445 / 0.90356 | 0.403 dB |
| da | 0.99999 | 0.65453 / 0.66638 | 0.017 dB |
| ɡa · velar-g2 | >0.99 | 0.63492 / 0.65478 | 0.031 dB |

<a id="ja"></a>
## 日本語

新規フォルダーに出力し、主旋律全体のRMSをそろえた A、B で「ばだがば」を比較します。B は声部と破裂時刻に合わせてノイズを変え、声帯振動との重なりに応じてノイズの音量だけを調整します。対象の子音と `--friction-clock` を併用する場合は旧キャッシュを再生成します。IPA の ɡ は U+0261 です。

表は各音節を4回繰り返す別試験です。破裂後4 msの波形の正規化内積 r を6組ずつ測りました。B は Extended、Compact Wide の順です。閉鎖と母音のPCMは一致しました。`music-ab.wav` の「ん」から「が」では、声帯モデルの位相から求めた5地点の音程が一致しました。自然さと聞き取りやすさは未試聴です。

<a id="en"></a>
## English

Use a new directory and compare ばだがば in the RMS-matched lead, A then B. B varies noise by voice and burst frame and scales only the noise to account for overlap with voicing. Refresh caches when using these stops with `--friction-clock`. IPA ɡ is U+0261.

Separate probes repeat each syllable four times. The table summarizes six normalized waveform dot products r in the first 4 ms per profile, B in Extended / Compact Wide order. Closure and vowel PCM matched. For ん to が in `music-ab.wav`, pitch derived from glottal phase matched at five points. Listening quality and intelligibility remain unassessed.

<a id="es"></a>
## Español

Use una carpeta nueva y compare ばだがば en la voz principal con RMS igualado, primero A y luego B. B varía el ruido según la voz y el inicio de la explosión. Solo ajusta el nivel del ruido según su superposición con la vibración glótica. Regenere la caché al combinar estas oclusivas con `--friction-clock`. El símbolo IPA ɡ es U+0261.

En pruebas separadas se repite cada sílaba cuatro veces. La tabla resume seis productos escalares normalizados r en los primeros 4 ms por perfil, con B en orden Extended / Compact Wide. El PCM del cierre y las vocales coincidió. De ん a が en `music-ab.wav` coincidió la altura calculada a partir de la fase glótica en cinco puntos. Quedan por evaluar la naturalidad y la inteligibilidad.

<a id="zh"></a>
## 简体中文

指定新目录，按 A、B 顺序比较整体 RMS 匹配后主旋律的“ばだがば”。B 根据声部和爆破时刻改变噪声，并根据它与声带振动的叠加情况只调节噪声音量。合用这些塞音与 `--friction-clock` 时请重新生成缓存。IPA 字符 ɡ 为 U+0261。

另行测试时每个音节重复四次。表中汇总每个歌声在爆破开始后 4 ms 的六对波形归一化内积 r，B 按 Extended / Compact Wide 排列。闭塞段和元音的 PCM 一致。`music-ab.wav` 从 ん 到 が 的五个测量点上，根据声门相位计算的音高一致。尚未听评自然度和清晰度。
