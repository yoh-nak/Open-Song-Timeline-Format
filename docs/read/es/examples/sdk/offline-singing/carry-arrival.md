# OSTF 6.0.0 · offline-singing/0.2 · A4 → E5 → F4 · ひゅうー

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/carry-arrival.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/carry-arrival.md) [![Español](../../../../../images/nav/lang-es.svg)](carry-arrival.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/carry-arrival.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/carry-arrival.md)

[Español](#es)


[歌声のブラインド試聴 / Blind listening / Escucha a ciegas / 歌声盲听](blind-turn.md)

[「ひゅ」の立ち上がり / Palatal onset / Ataque palatal / 腭音后的起音](palatal-rise.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Phrase](blind-phrase.md) · [Descent](falling-carry.md) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_carry_arrival.py) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_carry_arrival.py turn-demo
```

```text
turn.ostf · 48 kHz · PCM start 24000 · 208800 frames + 480 tail
frame  33600  36000   42000   45000   48000      60000     63600    67200
lead     ç     A4 ─↗   E5 ──────╮       F4         │         │        │
B                               ╰──────  0 ¢ ──── +20 ¢ ── +25 ¢ ── 0 ¢
tempo          120 BPM ─────────────────────────── 100 BPM
IPA            ɯ        ɯ                ɯ        (compact → u)

*-lead-ab.wav · *-duet-ab.wav
A 0–4.36 s (F4 0.500 s)   | 0.50 s |   B 4.86–9.22 s (F4 5.360 s)
```

| measurements.json | RMS span (dB) A → B | max estimated Δ pitch (semitones / 10 ms) A → B |
|---|---:|---:|
| extended | 6.43 → 0.85 | 11.94 → 2.96 |
| compact | 13.99 → 1.66 | 11.22 → 2.38 |
| compact-wide | 8.51 → 1.11 | 11.72 → 2.35 |

<a id="ja"></a>
## 日本語

新しい出力先を指定し、主旋律と二声で「ひゅうー」の高音から下がる瞬間に母音が細くなるかを比べます。各テイク全体の RMS を合わせています。A は到着音にカーブがあるため下行をつなぎません。B は主旋律に `--carry-arrival` を追加。明示的に連結した同一母音で、出発音にカーブがなく、到着音の開始位置に線形カーブの先頭点がある場合、その値まで滑らかに移行します。到着後のカーブと先読み時間は変わりません。

表は音量調整前の F4 前90 ms から後30 ms を測定。音量は5 ms ごとに12 ms のハン窓を使用。急な跳躍をまたぐ周期推定には誤差があります。開始値 −45、+50 セントと途中再開を検証。カーブ先頭の編集は主旋律全体、後半のノート編集は一部を再合成し、どちらも下声を再利用して全体合成と一致しました。自然さと明瞭さは未試聴です。

<a id="en"></a>
## English

Choose a new directory. Listen for thinning as ひゅうー descends, solo and in the duet. Whole-take RMS is matched. A skips the glide into a curved note. B adds only `--carry-arrival` on the lead. For explicitly linked identical vowels, an uncurved departure can approach the first linear curve point exactly at the next onset. Subsequent curve playback and lookahead are unchanged.

The table covers −90 to +30 ms around F4 before matching. Level uses 12 ms Hann windows every 5 ms. Period estimates spanning an abrupt jump are approximate. Tests cover −45 and +50 cent starts and checkpoint resumes. Editing the first curve point rerendered the entire lead, a later note only part of it. Both reused the lower part and matched fresh renders. Listening and clarity remain unassessed.

<a id="es"></a>
## Español

Elige un directorio nuevo. Escucha si la vocal de ひゅうー pierde fuerza al bajar, a solo y a dúo. Se iguala el RMS de cada toma completa. A omite la transición hacia una nota con curva. B solo añade `--carry-arrival` a la voz principal. Entre vocales idénticas enlazadas explícitamente, si la primera nota no tiene curva, se puede alcanzar el primer punto de una curva lineal situado justo al inicio de la nota siguiente. Se conservan la curva posterior y la anticipación.

Se mide de −90 a +30 ms respecto a F4 antes del ajuste, con ventanas de Hann de 12 ms cada 5 ms para el nivel. El período estimado durante un salto brusco es aproximado. Se verificaron inicios de −45 y +50 cents y la reanudación. Editar el primer punto requirió recalcular toda la voz principal y editar una nota posterior solo una parte. Ambos casos reutilizaron la voz inferior y coincidieron con la síntesis completa. Quedan pendientes la escucha y la evaluación de la claridad.

<a id="zh"></a>
## 简体中文

请选择新目录。比较独唱和二重唱中「ひゅうー」下行时元音是否变弱。各段按整段 RMS 匹配电平。A 在目标音有曲线时跳过滑音。B 仅为主旋律增加 `--carry-arrival`。在显式连接的相同元音间，如果前一个音没有音高曲线，后一个音的线性曲线首点恰好位于起音处，则平滑过渡到该点。后续曲线和前瞻时间保持不变。

表中数据取自电平调整前 F4 起音前 90 ms 至后 30 ms。每隔 5 ms 用 12 ms 的汉恩窗测量电平。跨越突变的周期估算存在误差。已验证 −45 和 +50 音分起点以及断点续算。修改曲线首点需要重算整段主旋律，修改后段音符只需部分重算。两者均复用低声部，结果与完整合成一致。尚未试听，未评估自然度和清晰度。
