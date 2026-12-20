# OSTF 6.0.0 · offline-singing/0.2 · う → ひゅ /ɯ ç ɯ/

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/linked-palatal.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/linked-palatal.md) [![Español](../../../../../images/nav/lang-es.svg)](linked-palatal.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/linked-palatal.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/linked-palatal.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Wind song](wind-song.md) · [Aspiration](palatal-flow.md) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Comparison](../../../../../../examples/sdk/offline-singing/check_linked_palatal.py) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_linked_palatal.py linked-demo
```

```text
wind.ostf · 48 kHz · ひゅう → ひゅう
                   33600  33792     34320           36000
                /ɯ/  |─────── /ç/ ───────────────────| /ɯ/
A · friction         └───────────────↗ 15 ms
B · friction         └─────↗ 4 ms
A,B · aspiration     └───────────────↗ 15 ms

duet-ab.wav · extended-ab.wav · compact-wide-ab.wav
A 0–4.41 s  | 0.50 s |  B 4.91–9.32 s
B = A + --linked-palatal
```

| 2nd /ç/ | 0–5 ms RMS · dBFS · A → B | 2–8 kHz · 0–5 vs 15–40 ms · dB · A → B |
|---|---:|---:|
| extended | −34.59 → −30.78 | −20.27 → −5.45 |
| compact-wide | −42.13 → −33.11 | −23.09 → −6.54 |

<a id="ja"></a>
## 日本語

新しい linked-demo フォルダーに全長の RMS を合わせた二声と各声部の比較音源を作ります。2回目の「ひゅ」の子音は A の 0.25 秒、B の 5.16 秒で始まります。前の「う」との間が途切れないか、息が強すぎないかを聴き比べます。

風の歌では --palatal-h と --palatal-flow に --linked-palatal を加えました。前の音の共鳴が残るとき、子音の長さが 30～40 ms の間で摩擦音の立ち上がりを 15 ms から 4 ms へ徐々に短縮します。休符後と 30 ms 以下の子音は従来通りです。先読みは増えません。旧キャッシュは再生成します。

表は音量合わせ前の分離音声です。右列は 5 ms のハン窓で測った 2～8 kHz のパワーを dB に換算し、最初の窓から後半5窓の平均を引いた値です。両声部とも最初の 15 ms 以外の PCM と再開用の状態が一致しました。3種類のシンガーで各4種類のノイズを試しました。手入力 IPA の実験で、聞き取りやすさは未評価です。

<a id="en"></a>
## English

Use a new linked-demo folder. In the RMS-matched pairs listen for a gap or excessive hiss at the second /ç/ at 0.25 s and 5.16 s. Wind adds --linked-palatal to --palatal-h and --palatal-flow. With residual resonance the friction rise shortens from 15 to 4 ms as duration grows from 30 to 40 ms. After rests and up to 30 ms it stays unchanged. Rebuild caches. No additional lookahead.

Unscaled stems. Subtract the mean of five 5 ms Hann-windowed band powers in dB from the first window. Both voices retained identical PCM outside the first 15 ms of this consonant and identical checkpoints. Four noise seeds per singer, three singers, manual IPA. Intelligibility pending listening.

<a id="es"></a>
## Español

Use una carpeta linked-demo nueva. En los pares con RMS igualado escuche si hay una pausa o ruido excesivo en la segunda /ç/ a los 0,25 y 5,16 s. Wind añade --linked-palatal a --palatal-h y --palatal-flow. Con resonancia residual, el ataque de la fricción pasa de 15 a 4 ms al aumentar la duración de 30 a 40 ms. Tras una pausa o hasta 30 ms no cambia. Regenere la caché. No aumenta la anticipación.

En las pistas sin ajustar se resta de la primera ventana la media en dB de cinco ventanas Hann de 5 ms en la banda indicada. En ambas voces el PCM fuera de los primeros 15 ms de esta consonante y los estados de reanudación coinciden. Cuatro semillas por cantante, tres cantantes, IPA manual. Falta evaluar la inteligibilidad de oído.

<a id="zh"></a>
## 简体中文

使用新目录 linked-demo。在整体 RMS 匹配的音频中对比 0.25 秒和 5.16 秒处第二个 /ç/ 是否出现停顿或过强的摩擦声。Wind 在 --palatal-h 和 --palatal-flow 的基础上启用 --linked-palatal。前音仍有共鸣时，辅音时长从 30 增至 40 毫秒，摩擦声起音从 15 逐渐缩至 4 毫秒。休止后或时长不超过 30 毫秒时不变。请重新生成缓存，无需增加前瞻。

表格使用匹配音量前的分轨。右栏为第一个 5 毫秒 Hann 窗的频带功率分贝值减去后面五个参考窗的分贝平均值。两个声部在该辅音前 15 毫秒之外的 PCM 及恢复状态完全一致。三种歌手各测试四个噪声种子，使用手工 IPA。尚未试听评估清晰度。
