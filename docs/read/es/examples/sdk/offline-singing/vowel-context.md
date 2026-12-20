# OSTF 6.0.0 · offline-singing/0.2 · /pa/ → /pu/

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/vowel-context.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/vowel-context.md) [![Español](../../../../../images/nav/lang-es.svg)](vowel-context.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/vowel-context.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/vowel-context.md)

[Español](#es)


[低音の発声 / Low notes / Notas graves / 低音起声](low-air-flow.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Score & checks](../../../../../../examples/sdk/offline-singing/check_vowel_context.py) · [Probes](../../../../../../examples/sdk/offline-singing/check_air_handoff.py) · [Air to voice](air-handoff.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_vowel_context.py context-demo
```

```text
pa.ostf → pu.ostf · Toca «Para», Ana → Toca «Pura», Ana
48 kHz · 120 → 100 → 80 BPM · PCM start 24000
frame    124800       129600          157920     159648       160800
         resume ├──────┤ replace         p ─────── burst ────── a → u
           overlap 4800                └────── 60 ms ──────────┘
                  first PCM difference 159652 / 159653

*-lead-pa-pu.wav · *-duet-pa-pu.wav
0                  4.36     4.86                 9.22 s
├─ /pa/ 2.850 s ─────┤ 0.5 s ├─ /pu/ 7.710 s ──────┤
```

| profile | MIDI | first changed frame | old /pa/ state → /u/ dip (dB) | full /pu/ dip (dB) | reduced / 25 |
|---|---:|---:|---:|---:|---:|
| extended | 69 | 159652 | 0.76 | 0.00 | 3 |
| compact-wide | 57 | 159652 | 0.00 | 0.00 | 6 |
| compact | 69 | 159653 | 0.00 | 0.00 | 6 |

MIDI 55, 60, 65, 69, 76 × /pa pi pu pe po/ × 3 · 15/75 ↓ · 60/75 = · max 1.52 dB (compact-wide, G3 /pi/)

<a id="ja"></a>
## 日本語

新しい出力先を指定します。4本の WAV は歌詞の編集前後を音量をそろえて比較するためのものです。歌詞、発音、IPA と両声部の音素イベントを更新し、主旋律はどちらも A4 に固定しました。

/p/ の破裂音は次の母音を参照します。旧スコアの /p/ 開始時の状態は同じですが、母音開始時の状態は異なります。このスコアでは両声部ともフレーム124800から再計算し、先頭4800フレームを照合しました。部分合成は全体合成と PCM、途中再開用の状態、ミックスが一致しました。

前回の4.45 dB は F4 の /pa/ から母音開始時の状態を引き継いで A4 の /u/ だけを試した値です。実際の A4 の /pu/ では冒頭3 ms ごとの中央の落ち込みは0 dB でした。追加試験は /p/ からフレーズ末尾まで合成し、音高と母音を直接変更しています。試聴による明瞭さは未評価です。

<a id="en"></a>
## English

Use a new directory. The four RMS-matched WAVs compare lyric edits. Both scores keep the lead at A4 and update text, pronunciation, IPA and phoneme events in both parts.

The /p/ release depends on the next vowel. The state at /p/ still matches, but the old vowel state is stale. Both parts resumed at frame 124800 and verified 4800 overlapping frames. Partial PCM, checkpoints and mix matched fresh renders.

The earlier 4.45 dB dip used the vowel state from F4 /pa/ for an isolated A4 /u/. The actual A4 /pu/ had a 0 dB dip in the middle of three 3 ms windows. Additional probes varied pitch and vowel directly and rendered from /p/ through the phrase end. Intelligibility is unassessed.

<a id="es"></a>
## Español

Elige una carpeta nueva. Los cuatro WAV con RMS igualado comparan la edición de la letra. Ambas versiones mantienen la voz principal en A4 y actualizan texto, pronunciación, IPA y eventos fonéticos de ambas voces.

La liberación de /p/ depende de la vocal siguiente. El estado al inicio de /p/ coincide, pero el de la vocal anterior queda obsoleto. Ambas voces se reanudaron en el fotograma 124800 y verificaron 4800 fotogramas de solapamiento. El PCM, los estados y la mezcla coincidieron con la síntesis completa.

La caída previa de 4,45 dB usaba el estado de /pa/ en F4 para una /u/ aislada en A4. En /pu/ a A4 la caída central en tres ventanas de 3 ms fue de 0 dB. Las pruebas adicionales variaron directamente la altura y la vocal y sintetizaron desde /p/ hasta el final de la frase. Falta evaluar la claridad.

<a id="zh"></a>
## 简体中文

选择新目录。四个匹配 RMS 的 WAV 用于比较歌词编辑前后的结果。两版主旋律均为 A4，同时更新了歌词、发音、IPA 和两个声部的音素事件。

/p/ 的释放取决于后续元音。/p/ 起点的状态仍相同，但原元音起点的状态已经失效。两个声部都从第 124800 帧恢复，核对了 4800 帧重叠区。增量合成的 PCM、检查点与混音均与完整合成一致。

之前的 4.45 dB 下陷使用了 F4 的 /pa/ 元音起点状态来合成单独的 A4 /u/。实际合成 A4 /pu/ 时，三个 3 ms 窗口中间的下陷为 0 dB。额外测试直接改变音高和元音，从 /p/ 合成到乐句末尾。尚未试听评估清晰度。
