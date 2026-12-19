# OSTF 6.0.0 · offline-singing/0.2 · --s-flow

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[短い休符の前の母音 / Brief gaps / Pausas breves / 短休止](bilingual-gaps.md)

[Example](check_repeated_s.py) · [Engine](continuous.py) · [Vowel onset](s-onset-level.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_repeated_s.py repeated-demo
~~~

~~~text
repeated.ostf · 48 kHz · 66080 + 480 frames
                   120 BPM                             100 BPM
                    さ      せ       さ      せ         さ      せ
/s/                 21600   29600    43600   51600      65600   75200
/a/ or /e/          24000   32000    46000   54000      68480   78080
silence                      [40000,43600)   [62000,65600)
maximum 5 ms RMS range within /s/ (dB)    clock → clock + flow
lead                                     1.76 → 1.31
lower                                    1.90 → 1.67

compact or extended     1.387 s | silence 0.50 s | 1.387 s
-clock.wav              original                    clock
-flow.wav               clock                       clock + flow
-duet.wav               original                    clock + flow
-lead.wav               original lead               clock + flow lead
~~~

<a id="ja"></a>
## 日本語

「させ」を3回続け、間に75ミリ秒の休符を入れた。新しい出力先で実行し、前後のRMSを合わせたWAVを比べる。最初の2組で繰り返された /s/ の波形は、既存の --friction-clock で声部と開始時刻に応じて変わる。追加の --s-flow は --friction-clock と --sibilant が必要。5ミリ秒と20ミリ秒の平均パワーを比べ、摩擦音の中央だけを最大±1.5 dB調整する。先読みは17ミリ秒増える。20ミリ秒以下の /s/ は処理しない。

表は各 /s/ の両端10ミリ秒を除き、5ミリ秒ごとのRMSの最大値と最小値の差を求め、2プロファイルの各声部で最も大きな値を示した。--s-flow の有無で冒頭8ミリ秒、末尾6ミリ秒、母音、休符は完全一致。中央20ミリ秒の4〜12 kHzのパワー比の変化は0.24ポイント未満だった。16か所の再開は全体合成と一致した。日本語のこの例のみ。聴感、他言語、リアルタイムは未検証。

<a id="en"></a>
## English

Three sa–se pairs are separated by 75 ms rests. Use a new directory for RMS-matched WAV pairs. The first two pairs replayed the same friction. Existing --friction-clock varies noise by voice and absolute frame. New --s-flow requires --friction-clock and --sibilant. It compares 5 and 20 ms mean power and changes only the interior by up to ±1.5 dB. Lookahead increases by 17 ms. It skips /s/ lasting 20 ms or less.

The table shows the largest range of 5 ms RMS levels within one /s/ per voice across two profiles, excluding 10 ms at each end. With the clock active, adding flow preserved the first 8 ms, last 6 ms, vowels and rests exactly. The 4–12 kHz power share in the central 20 ms changed by less than 0.24 percentage points. All 16 resumes matched. Only this Japanese fixture was tested. Listening, other languages and real time remain untested.

<a id="es"></a>
## Español

Tres pares sa–se se separan por silencios de 75 ms. Usa una carpeta nueva para los WAV con RMS igualado. Los dos primeros pares repetían la fricción. --friction-clock varía el ruido según la voz y la posición. --s-flow requiere --friction-clock y --sibilant. Compara la potencia media de 5 y 20 ms y ajusta solo el interior hasta ±1,5 dB. Añade 17 ms de anticipación y omite las /s/ de 20 ms o menos.

La tabla indica el mayor rango de RMS de 5 ms dentro de una /s/ por voz entre dos perfiles, excluyendo 10 ms de cada extremo. Al añadir --s-flow se conservaron los primeros 8 ms, los últimos 6 ms, las vocales y los silencios. En los 20 ms centrales la proporción de potencia entre 4 y 12 kHz cambió menos de 0,24 puntos porcentuales. Coincidieron las 16 reanudaciones. Solo se probó este ejemplo japonés. Faltan escucha, otros idiomas y tiempo real.

<a id="zh"></a>
## 简体中文

三组「させ」之间各有 75 毫秒休止。使用新目录输出整体 RMS 匹配的 WAV。原先前两组重复相同的摩擦音。已有的 --friction-clock 按声部和绝对帧位置改变噪声。新增 --s-flow 需要 --friction-clock 和 --sibilant。比较 5 和 20 毫秒平均功率，仅在内部调整，幅度不超过 ±1.5 dB。前瞻增加 17 毫秒，跳过不超过 20 毫秒的 /s/。

表中排除每个 /s/ 首尾各 10 毫秒，计算各 5 毫秒 RMS 的极差，列出两个配置中每个声部的最大值。开启 --s-flow 后，开头 8 毫秒、末尾 6 毫秒、元音及休止均不变。中央 20 毫秒内 4 至 12 kHz 功率占比变化小于 0.24 个百分点。16 处恢复均与完整合成一致。仅测量此日语示例，听感、其他语言和实时性能尚未验证。
