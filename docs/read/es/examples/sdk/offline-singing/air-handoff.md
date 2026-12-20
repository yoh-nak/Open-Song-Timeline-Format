# OSTF 6.0.0 · offline-singing/0.2 · para /pa/

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/air-handoff.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/air-handoff.md) [![Español](../../../../../images/nav/lang-es.svg)](air-handoff.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/air-handoff.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/air-handoff.md)

[Español](#es)


[低音の発声 / Low notes / Notas graves / 低音起声](low-air-flow.md)

[母音編集と子音の再合成 / Vowel edits / Edición de vocales / 元音编辑](vowel-context.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Checks](../../../../../../examples/sdk/offline-singing/check_air_handoff.py) · [Entry](brief-entry.md) · [Release](k-burst.md) · [Listening](blind-phrase.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_air_handoff.py air-demo
```

```text
air-demo/      short.ostf · compare.html · listen/ · key.json · measurements.json
48 kHz         PCM start 24000
frame         157920       159648        160800                       166200
clip time      2.790 s      2.826 s       2.850 s                     2.9625 s
                p ────────── release ──────┤ a ────────────────────────┤ ɾ
ms                                         0      3      6      9
                                           ├ first┼middle┼ last ┤
dip = max(0, min(first, last) − middle)     RMS · dB
```

| base → revised | dip (dB) | /a/ RMS (dBFS) |
|---|---:|---:|
| extended-lead | 2.885 → 0.873 | -12.932 → -12.925 |
| extended-duet | 0.000 → 0.000 | -16.154 → -16.150 |
| compact-lead | 2.080 → 0.660 | -13.446 → -13.440 |
| compact-duet | 0.000 → 0.000 | -16.432 → -16.428 |

<a id="ja"></a>
## 日本語

新しい出力先を指定し、生成した `compare.html` で2.85秒付近の「para」を比べます。主旋律2組と二声2組を音量をそろえて順不同で提示します。閉じる前に回答を保存してください。

`--air-handoff` は `--settle-entry` と併用します。子音からの息が9 ms を超えて残る母音で、冒頭の3区間を比べます。中央が両隣より1 dB を超えて弱い場合、1.5～7.5 ms の範囲で最大2.5 dB 補います。言語や /p/ の指定だけでは作動しません。

表は音量合わせ前の測定値です。/p/ と下声は変わらず、二声では元から同じ落ち込みがありません。母音開始時の状態を固定して5母音×5音高×3設定を直接試すと、30条件で低下が縮小し、45条件は同一波形でした。A4 の /u/ には4.45 dB の低下が残りました。この試験では各母音に合わせた子音を再合成していません。自然さと明瞭さは未評価です。

<a id="en"></a>
## English

Choose a new directory. Open the generated `compare.html` and compare para near 2.85 s in two lead and two duet pairs at matched RMS. Order is concealed. Save before closing.

Use `--air-handoff` with `--settle-entry`. When residual air exceeds 9 ms and the middle window is more than 1 dB below both neighbors, add up to 2.5 dB between 1.5 and 7.5 ms. Language and /p/ labels alone do not trigger it.

Before matching, /p/ and the lower part were unchanged. Neither duet initially had the lead dip. With the vowel checkpoint fixed, five vowels × five pitches × three profiles reduced dips in 30 cases and left 45 byte-identical. A4 /u/ retained a 4.45 dB dip. These probes did not resynthesize the consonant for each vowel. Listening and intelligibility remain unassessed.

<a id="es"></a>
## Español

Elige una carpeta nueva. Abre `compare.html` y compara «para» cerca de 2,85 s. Se presentan dos pares de voz principal y dos a dúo con RMS igualado y orden oculto. Guarda antes de cerrar.

Usa `--air-handoff` con `--settle-entry`. Si queda aire durante más de 9 ms y la ventana central está más de 1 dB por debajo de ambas vecinas, se añaden hasta 2,5 dB entre 1,5 y 7,5 ms. Ni el idioma ni la etiqueta /p/ bastan para activarlo.

Antes de igualar niveles, /p/ y la voz inferior quedaron idénticas. Los dúos no presentaban esa caída. Con el estado inicial de la vocal fijo, cinco vocales × cinco alturas × tres perfiles dieron 30 caídas menores y 45 formas de onda idénticas. En /u/ a A4 quedó una caída de 4,45 dB. No se volvió a sintetizar la consonante para cada vocal. Falta evaluar la naturalidad y la claridad.

<a id="zh"></a>
## 简体中文

选择新目录并打开生成的 `compare.html`，比较约 2.85 秒处的「para」。两组主旋律和两组二重唱均匹配 RMS 并隐藏顺序。关闭前请保存回答。

`--air-handoff` 与 `--settle-entry` 配合使用。当残留气声超过 9 ms，且中间窗口比两侧均低 1 dB 以上时，在 1.5～7.5 ms 之间最多补偿 2.5 dB。仅凭语言或 /p/ 标签不会触发。

匹配电平前，/p/ 和低声部均未变化。两组二重唱原本均无相同下陷。固定元音起始状态后，测试五个元音、五个音高和三种设置，30 种情况下陷减小，45 种波形完全相同。A4 的 /u/ 仍有 4.45 dB 下陷。此测试未针对每个元音重新合成辅音。尚未评估自然度和清晰度。
