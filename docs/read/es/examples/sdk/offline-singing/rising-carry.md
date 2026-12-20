# OSTF 6.0.0 · offline-singing/0.2 · E4 → E5 → F4

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/rising-carry.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/rising-carry.md) [![Español](../../../../../images/nav/lang-es.svg)](rising-carry.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/rising-carry.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/rising-carry.md)

[Español](#es)


[高音の音量と響き / Upper vowel levels / Intensidad en agudos / 高音元音电平](high-vowel-level.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Checks](../../../../../../examples/sdk/offline-singing/check_rising_carry.py) · [Listening](blind-turn.md) · [Descent](falling-carry.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_rising_carry.py octave-demo
```

```text
octave.ostf · 48 kHz · PCM start 24000 · 208800 frames + 480 tail
frame     33600   36000   39000   39696    42000    45000    48000
            ç      E4                       E5                F4
base                ───────────────╭─────────┬────────╮        │
revised             ───────╭─────────────────┴────────╰────────┘
                    0.250 s                  0.375 s           0.500 s
compare.html · A / B × 6 · 4.36 s each · key.json
```

| base → revised | max estimated Δ pitch (semitones / 10 ms) | RMS span (dB) | E5 H2–H8 / H1 (dB) |
|---|---:|---:|---:|
| extended | 3.86 → 3.19 | 0.65 → 0.48 | -0.62 → -0.62 |
| compact | 3.75 → 2.76 | 0.98 → 0.91 | -7.95 → -7.92 |
| compact-wide | 3.52 → 3.29 | 1.09 → 1.05 | -0.61 → -0.60 |

<a id="ja"></a>
## 日本語

新しい出力先を指定して生成した `compare.html` を開き、「ひゅうー」の上がり方と高音の響きを比べます。主旋律と二声の各組で全体の RMS を合わせ、順番を伏せています。表は補正前後の順です。回答はページを閉じる前に保存してください。

`--rising-carry` は `--carry-vowel` で指定した同じ母音の上行が8半音を超え、12半音以内のときに移行を最大24 ms 延ばします。最初の母音の前半を残し、この例では48 ms が62.5 ms になります。最小構成の先読みは48 ms から72 ms に増えます。既に下行用の先読みがあるこの例では増えません。

音量合わせ前の主旋律で、E5 前90 ms から後30 ms までの音程と、後40 ms までの音量幅（12 ms ハン窓、5 ms 間隔）を推定。倍音比は到着後10～50 ms の第2～8倍音の合計パワーと基音の比です。追加の18条件すべてで最大音程変化が縮小し、4条件で音量幅が最大0.27 dB 増加。長い母音での72 ms 移行も3設定で検証しました。出だしの音量補正と後続の下行にも小さな変化があります。自然さは未試聴です。

<a id="en"></a>
## English

Use a new directory and open the generated `compare.html`. Compare the rise and upper tone in ひゅうー. Lead and duet pairs have matched whole-take RMS and concealed order. The table shows base then revised. Save answers before closing.

For identical vowels marked with `--carry-vowel`, `--rising-carry` adds up to 24 ms for rises above eight and up to twelve semitones. It reserves the first half of the vowel. Here 48 ms becomes 62.5 ms. Minimum lookahead grows from 48 to 72 ms, already covered by the descent in this example.

Before matching, estimate pitch from −90 to +30 ms around E5 and level through +40 ms (12 ms Hann windows every 5 ms). Sum H2–H8 power relative to H1 at +10 to +50 ms. All 18 extra cases reduced peak pitch steps. Four widened the level span by up to 0.27 dB. Three long vowels reached 72 ms. Attack compensation and the subsequent descent also changed slightly. Listening pending.

<a id="es"></a>
## Español

Usa una carpeta nueva y abre `compare.html`. Compara el ascenso y el timbre agudo de ひゅうー en solo y a dúo. Se iguala el RMS de cada toma y se oculta el orden. La tabla muestra primero la base. Guarda las respuestas antes de cerrar.

Entre vocales idénticas marcadas con `--carry-vowel`, `--rising-carry` añade hasta 24 ms en ascensos de más de ocho y hasta doce semitonos. Conserva la primera mitad de la vocal. Aquí pasa de 48 a 62,5 ms. La anticipación mínima pasa de 48 a 72 ms, ya cubiertos por el descenso.

Antes del ajuste se estima el tono de −90 a +30 ms respecto a E5 y el nivel hasta +40 ms (ventanas de Hann de 12 ms cada 5 ms). Se compara la potencia de H2–H8 con H1 de +10 a +50 ms. En los 18 casos adicionales bajó el salto máximo. En cuatro aumentó el rango de nivel hasta 0,27 dB. Tres vocales largas alcanzaron 72 ms. También variaron ligeramente el ataque y el descenso. Falta la escucha.

<a id="zh"></a>
## 简体中文

请选择新目录，打开生成的 `compare.html`，比较「ひゅうー」的上行和高音音色。独唱与二重唱均按整段 RMS 匹配电平并隐藏顺序。表中先列原始条件。关闭前请保存回答。

对于用 `--carry-vowel` 标记的相同元音，上行超过八个半音且不超过十二个半音时，`--rising-carry` 最多延长过渡 24 ms，保留首个元音的前半段。本例从 48 ms 延长至 62.5 ms。最小前瞻从 48 ms 增至 72 ms，本例下行已覆盖该时长。

电平匹配前，测量 E5 前 90 ms 至后 30 ms 的音高，电平测至后 40 ms（每 5 ms 使用 12 ms 汉恩窗）。到达后 10～50 ms 比较第 2～8 次谐波总功率与基频功率。额外 18 种情况的最大音高步幅均减小，其中 4 种的电平范围最多增加 0.27 dB。三种长元音均达到 72 ms。起音补偿和后续下行也有轻微变化。尚未试听。
