# OSTF 6.0.0 · offline-singing/0.2 · Toca /ka/

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/k-burst.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/k-burst.md) [![Español](../../../../../images/nav/lang-es.svg)](k-burst.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/k-burst.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/k-burst.md)

[Español](#es)


[息から声への移行 / Air to voice / Del aire a la voz / 气声到发声](air-handoff.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Checks](../../../../../../examples/sdk/offline-singing/check_k_burst.py) · [Entry](brief-entry.md) · [Release](release-bridge.md) · [Listening](blind-phrase.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_k_burst.py velar-demo
```

```text
velar-demo/   short.ostf · compare.html · listen/ · key.json · measurements.json
48 kHz        PCM start 24000 · 120 → 100 → 80 BPM
frame       150720        152160                       153360    153600
clip time    2.640 s       2.670 s                      2.695 s   2.700 s
               k ───────────┬─────────────────────────────┬─────────┤ a
release                     0    3   6          18       25        30 ms
                            ├burst┤   ├─── air ──┤        ├─ fixed ─┤
```

| base → revised | burst − air (dB) | dip (dB) | release RMS (dBFS) |
|---|---:|---:|---:|
| extended-lead | 11.20 → 7.38 | 5.71 → 3.54 | -23.41 → -23.41 |
| compact-lead | 9.85 → 7.82 | 3.71 → 2.64 | -22.85 → -22.85 |
| compact-wide-lower | 9.83 → 7.50 | 4.73 → 3.32 | -23.68 → -23.68 |
| extended-duet | 11.90 → 8.76 | 5.98 → 4.25 | -26.14 → -26.34 |

<a id="ja"></a>
## 日本語

新しい出力先を指定し、生成した `compare.html` の各音源で2.67秒付近の「Toca」の /k/ が強すぎないか、/a/ へつながるかを比べます。4組の順序は非公開です。回答は閉じる前に保存してください。

`--k-burst-balance` は `--velar-k` と併用します。隣接する母音がある通常の IPA /k/ で、開放直後3 ms の RMS が6～18 ms の息より8 dB を超えて強ければ、破裂を最大2 dB 抑え、後続の息を最大2.5 dB 補います。開放が20 ms 以下の場合は変えません。

表は音量合わせ前の値です。落ち込みは開放の両端各5 ms のうち弱い方と、内部で最も弱い5 ms の差です。最後の5 ms と母音の PCM は一致しました。二声を重ねると開放全体は約0.20 dB 低下しました。別に /a i u e o/ を続けた15条件で落ち込みが減少。自然さと明瞭さは未試聴です。

<a id="en"></a>
## English

Use a new directory and open the generated `compare.html`. In four blinded pairs, listen around 2.67 s for the strength of /k/ and its transition into /a/ in Toca. Save before closing.

Use `--k-burst-balance` with `--velar-k`. For plain IPA /k/ adjacent to a following vowel, if RMS over the first 3 ms of release exceeds the air at 6–18 ms by more than 8 dB, reduce the burst by up to 2 dB and return up to 2.5 dB to the air. Releases of 20 ms or less are unchanged.

Before matching, dip measures the quieter of the two 5 ms ends relative to the weakest interior 5 ms. The last 5 ms and vowel PCM matched exactly. Duet release RMS fell about 0.20 dB. All 15 additional probes before /a i u e o/ reduced the dip. Listening and intelligibility remain unassessed.

<a id="es"></a>
## Español

Elige una carpeta nueva y abre `compare.html`. En los cuatro pares a ciegas escucha la intensidad de /k/ y el paso a /a/ en «Toca» cerca de 2,67 s. Guarda antes de cerrar.

Usa `--k-burst-balance` con `--velar-k`. Para /k/ en IPA sin variantes, seguida inmediatamente de una vocal, si el RMS de los primeros 3 ms de la liberación supera al del aire de 6–18 ms en más de 8 dB, se atenúa la explosión hasta 2 dB y se refuerza el aire hasta 2,5 dB. No se modifican liberaciones de 20 ms o menos.

Antes de igualar niveles se compara el extremo más débil de 5 ms con los 5 ms interiores de menor energía. Los últimos 5 ms y la vocal quedaron idénticos. El RMS de la liberación a dúo bajó unos 0,20 dB. En las 15 pruebas adicionales ante /a i u e o/ disminuyó la caída. Faltan la escucha y la evaluación de la claridad.

<a id="zh"></a>
## 简体中文

选择新目录并打开生成的 `compare.html`。在四组盲听中，比较约 2.67 秒处「Toca」的 /k/ 强度和向 /a/ 的过渡。关闭前请保存回答。

`--k-burst-balance` 与 `--velar-k` 一起使用。普通 IPA /k/ 后紧接元音时，如果释放开始 3 ms 的 RMS 比 6～18 ms 的气声高出 8 dB 以上，则爆破声最多衰减 2 dB，后续气声最多增强 2.5 dB。释放时长不超过 20 ms 时保持原样。

匹配电平前，比较两端较弱的 5 ms 与内部最弱的 5 ms。最后 5 ms 和元音的 PCM 完全一致。二重唱释放段的 RMS 下降约 0.20 dB。另测后接 /a i u e o/ 的 15 种情况，电平下陷均减小。尚未评估自然度和清晰度。
