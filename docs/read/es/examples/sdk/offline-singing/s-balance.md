# OSTF 6.0.0 · offline-singing/0.2 · --s-release

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/s-balance.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/s-balance.md) [![Español](../../../../../images/nav/lang-es.svg)](s-balance.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/s-balance.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/s-balance.md)

[Español](#es)


[連続する s / Repeated s / Serie de s / 连续的 s](s-chain.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_s_balance.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Release](s-release.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_s_balance.py balance-demo
```

```text
su.ostf                           す             su
48 kHz frame                    24000          79200
extended-balance-ab.wav         A srelease → 500 ms → B srelease2
compact-wide-balance-ab.wav     A srelease → 500 ms → B srelease2
extended/mix.wav                B + harmony
```

balance.json · |RMS(s, −1…0 ms) − RMS(vowel, 0…1 ms)| · dB · IPA a e i o u y · MIDI 69 · 20 ms vowel

Singer | s (ms) | voice.seed.* | n | Mean A → B | Max A → B
---|---:|---|---:|---:|---:
extended | 20 | 0–7 | 48 | 4.57 → 3.03 | 17.54 → 8.58
compact-wide | 20 | 0–7 | 48 | 4.75 → 3.06 | 18.18 → 9.10
extended | 30 | 8–15 | 48 | 3.34 → 2.44 | 8.95 → 4.98
compact-wide | 30 | 8–15 | 48 | 3.11 → 2.32 | 8.40 → 5.34

<a id="ja"></a>
## 日本語

実効値をそろえた主旋律の「su」を聴き比べます。B は s の最後の1 msが母音の最初の1 msより3 dBを超えて強いとき、子音の末尾だけを最大10 dB抑えます。母音の波形は変わりません。表は別の切り出し試験です。声部IDでノイズを変え、192条件のうち75条件で差が縮まりました。言語別の聞き取りやすさと自然さは未評価です。旧キャッシュを再生成し、48 kHzで432フレーム増えた先読み量を取得してください。

<a id="en"></a>
## English

Compare su in the RMS-matched leads. When the last millisecond of s exceeds the first millisecond of the vowel by more than 3 dB, B attenuates only the consonant tail by up to 10 dB. Vowel PCM stays identical. Separate probes vary the noise through voice IDs. The difference fell in 75 of 192 cases. Language intelligibility and naturalness await listening tests. Rebuild old caches and negotiate the extra 432 frames of lookahead at 48 kHz.

<a id="es"></a>
## Español

Compare su con las voces principales igualadas en RMS. Si el último milisegundo de s supera al primero de la vocal en más de 3 dB, B atenúa solo el final de la consonante hasta 10 dB. El PCM de la vocal se conserva. Las pruebas independientes variaron el ruido mediante identificadores de voz. La diferencia bajó en 75 de 192 casos. Quedan por evaluar la inteligibilidad por idioma y la naturalidad. Regenere la caché y negocie los 432 fotogramas adicionales de anticipación a 48 kHz.

<a id="zh"></a>
## 简体中文

两段主唱已对齐均方根电平，请比较 su。当 s 的最后一毫秒比元音首毫秒强 3 dB 以上时，B 仅将辅音末尾衰减最多 10 dB。元音 PCM 保持不变。表中为使用不同声部标识改变噪声的独立测试，192 种条件中有 75 种的差值减小。各语言的可懂度和自然度尚未听评。请重新生成旧缓存，并协商 48 kHz 下增加的 432 帧前瞻量。
