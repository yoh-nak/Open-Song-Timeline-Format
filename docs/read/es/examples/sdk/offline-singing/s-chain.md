# OSTF 6.0.0 · offline-singing/0.2 · --soft-s + --sibilant

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/s-chain.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/s-chain.md) [![Español](../../../../../images/nav/lang-es.svg)](s-chain.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/s-chain.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/s-chain.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_s_chain.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Release](s-release.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_s_chain.py chain-demo
```

```text
chain.ostf              さ       せ       す       そ       さ
edited.ostf             さ       せ       さ       そ       さ
s frame                21000    39600    61200    82800   104400
vowel frame            24000    43200    64800    86400   108000
tempo                  120 → 100 BPM at frame 36000
chain/mix.wav          48000 Hz · mono s16le · 21000 + 108600 + 480 tail
partial/mix.wav        edited.ostf · partial × 2
extended-ab.wav        lead · A → 500 ms → B linked
compact-wide-ab.wav    harmony · A → 500 ms → B linked
```

measurements.json · min 3 ms RMS (dBFS) · A → B

s frame | Extended | Compact Wide
---:|---:|---:
39600 | −39.00 → −35.01 | −33.68 → −29.60
61200 | −34.65 → −30.49 | −30.17 → −26.13
82800 | −35.34 → −31.95 | −34.94 → −30.71
104400 | −38.10 → −35.58 | −33.15 → −27.37

<a id="ja"></a>
## 日本語

声部ごとに実効値をそろえた比較音源です。B は前の音の共鳴が残るとき、s の立ち上がりを最大7 msから最短2.5 msへ早めます。先頭と休符後は従来どおりです。表は調整前の値で、子音開始の2 ms前から3 ms後まで1 ms刻みで窓を置きました。中央の「す」を「さ」に変えると、両声部で直前の s の最後の6 msにも変化があり、差分ミックスは全体の再合成と一致しました。旧キャッシュは再生成してください。聴感上の明瞭さと自然さは未評価です。

<a id="en"></a>
## English

Each stem is RMS-matched for comparison. B shortens the s attack from 7 ms toward 2.5 ms when resonance remains, keeping the original isolated attack after a reset. The table uses unmatched levels with windows starting every millisecond from −2 to +3 ms around each s. Editing the middle す to さ also changed the final 6 ms region of the preceding s in both voices. The partial mix matched a fresh render. Rebuild old caches. Intelligibility and naturalness await listening tests.

<a id="es"></a>
## Español

Cada voz se compara con el mismo nivel RMS. B acorta el ataque de s de 7 ms hasta 2,5 ms si queda resonancia. Tras una pausa se conserva el ataque aislado. La tabla usa niveles antes del ajuste con ventanas cada milisegundo desde −2 hasta +3 ms respecto al inicio de s. Al cambiar す por さ en el centro también cambió la zona final de 6 ms de la s precedente en ambas voces. La mezcla parcial coincidió con la regeneración completa. Regenere la caché. Quedan por evaluar la inteligibilidad y la naturalidad.

<a id="zh"></a>
## 简体中文

各声部的比较音频已对齐均方根电平。B 在前音仍有共鸣时将 s 的起音从 7 ms 逐渐缩短至 2.5 ms，停顿后保留原起音。表中为调平前的值，窗口起点从 s 起音前 2 ms 到起音后 3 ms，间隔 1 ms。将中间的“す”改为“さ”时，两个声部中前置 s 的最后 6 ms 内也有变化。局部合成的混音与完整重算一致。请重新生成旧缓存。可懂度和自然度尚未听评。
