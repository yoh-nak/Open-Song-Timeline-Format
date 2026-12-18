# Offline singing 0.2 · --glottal --fricative-z

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](continuous.py) · [Test](check_fricative_z.py) · [IPA ɕ](fricative-sh.md) · [Index](README.md)

<a id="ja"></a>
## 日本語

「かぜのこえ」の同じスコア wind.ostf で主旋律の実効値をそろえました。silence.wav では未対応の z だけを無音にし、wind.wav では声帯の振動に摩擦音を重ねます。wind/mix.wav は下声部を加えた音源です。

kasa.wav と kaza.wav の2音目では、子音の高域比と349.23 Hzの成分を比較できます。下図は音量調整前の測定値です。時刻付き IPA が必要です。歌詞からの発音推定と自然さの試聴評価は未実施です。

<a id="en"></a>
## English

Compare RMS-matched leads from wind.ostf (かぜのこえ). In silence.wav only the unsupported z is silent. In wind.wav the glottal pulse continues under friction. Hear both parts in wind/mix.wav.

Compare the second consonants in kasa.wav and kaza.wav. The chart shows high-band share and the 349.23 Hz component before matching. Requires timed IPA. Text pronunciation and perceived naturalness remain untested.

<a id="es"></a>
## Español

Compare las voces principales de wind.ostf (かぜのこえ) al mismo nivel RMS. En silence.wav solo se silencia la z no admitida. En wind.wav el pulso glótico continúa durante la fricción. Escuche ambas voces en wind/mix.wav.

Compare la segunda consonante de kasa.wav y kaza.wav. El gráfico muestra la proporción de energía de alta frecuencia y la componente de 349,23 Hz antes del ajuste. Se requiere IPA con tiempos. No se evaluaron la pronunciación automática ni la naturalidad percibida.

<a id="zh"></a>
## 简体中文

对比同一份 wind.ostf（かぜのこえ）生成的主唱，两段音频的 RMS 已对齐。silence.wav 仅将不支持的 z 静音，wind.wav 在摩擦期间保持声门振动。wind/mix.wav 包含两个声部。

对比 kasa.wav 与 kaza.wav 的第二个辅音。下图显示调整音量前的高频能量占比和 349.23 Hz 分量。需要带时间的 IPA。尚未验证自动注音或听感自然度。

### 48 kHz · 4–12 kHz / non-DC power (Hann 20 ms) · 349.23 Hz (75 ms)

```text
                            349.23 Hz RMS (PCM16)
s   █████████████████ 86.69%       4.02
z   ███               16.26%    3337.42
```

### PowerShell · wind.ostf / kasa.ostf / kaza.ostf → WAV

```powershell
$env:PYTHONPATH = "sdk/python/src"
$r = Join-Path $env:TEMP ([guid]::NewGuid().ToString())
python examples/sdk/offline-singing/check_fricative_z.py $r
```
