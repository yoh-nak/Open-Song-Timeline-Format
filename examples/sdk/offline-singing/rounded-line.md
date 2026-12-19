# OSTF 6.0.0 · offline-singing/0.2 · --line compact-wide

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Host](mixed_entries.py) · [Engine](continuous.py) · [Test](check_rounded_line.py) · [IPA](compact-wide.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_rounded_line.py demo
python examples/sdk/offline-singing/mixed_entries.py demo/line.ostf demo/wide --line compact-wide
~~~

~~~text
line.ostf · 48 kHz · 120 → 60 BPM · 375 ms/note
frame               108000       126000       144000       162000
                    sí           雨           y            ah
compact             i            i            i            a
compact-wide        i            y            i            ɑ
line.wav · RMS matched
0.50 s · 雨 compact           2.50 s · 雨 compact-wide

brief.ostf · MIDI 76 · 75 / 25 / 87.5 ms · compact-wide
brief.wav · RMS matched
0.30 s · 雨 control           1.40 s · 雨 briefcore

25 ms · distance to sustained vowel · H1…H8 · smaller = closer
MIDI      /i/             /y/             /u/
74        0.397 → 0.212   0.364 → 0.193   0.322 → 0.147
76        0.482 → 0.029   0.459 → 0.029   0.206 → 0.016
79        0.423 → 0.031   0.438 → 0.035   0.048 → 0.034
~~~

<a id="ja"></a>
## 日本語

line.wav で「雨」の響きと歌い直しの違いを聴き比べます。compact-wide は compact の5母音と同じ共鳴設定を使い、/y/ などを近似せずに歌います。コーラスは extended のままです。brief.wav は同じ音源で短い高音の補正だけを比較します。

--short-close-support と --vowel-core を併用すると、12〜50 msの狭母音で基音の補強が早く立ち上がります。540〜640 Hzで徐々に効果を強めます。エンジンIDに briefcore が加わり、以前のキャッシュは無効です。表では合成器で中央母音を入れ替え、同じ音高で伸ばした母音との距離を測りました。中央の約16.7 msで第1〜8倍音の振幅を正規化して比較しています。声調、聞き取りやすさ、自然さは未評価です。

<a id="en"></a>
## English

Compare the colour and re-entry of 雨 in line.wav. Compact-wide retains the five compact resonance settings and sings /y/ directly. The chorus stays extended. In brief.wav only the short high-note correction changes.

Together --short-close-support and --vowel-core bring in fundamental support earlier for close vowels lasting 12–50 ms, gradually increasing the effect from 540 to 640 Hz. The briefcore engine ID suffix invalidates older renders. The table uses renderer probes with different middle vowels. It measures Euclidean distance from a sustained reference at the same pitch using normalized amplitudes of harmonics 1–8 over the central 16.7 ms. Tone, intelligibility and naturalness are untested.

<a id="es"></a>
## Español

Compara el timbre y el nuevo ataque de 雨 en line.wav. Compact-wide mantiene las resonancias de las cinco vocales de compact y canta /y/ directamente. El coro sigue con extended. En brief.wav solo cambia la corrección del agudo breve.

Al combinar --short-close-support y --vowel-core, el refuerzo de la fundamental se adelanta en vocales cerradas de 12–50 ms. El efecto aumenta entre 540 y 640 Hz. El sufijo briefcore invalida la caché anterior. La tabla sustituye la vocal central en el sintetizador y mide la distancia euclídea a una vocal sostenida del mismo tono con amplitudes normalizadas de los armónicos 1–8 en los 16,7 ms centrales. No se han evaluado el tono léxico, la inteligibilidad ni la naturalidad.

<a id="zh"></a>
## 简体中文

在 line.wav 中比较“雨”的音色和重新起音。compact-wide 沿用 compact 五个元音的共鸣设置，直接合成 /y/。和声仍用 extended。brief.wav 只比较短高音修正前后的差异。

同时启用 --short-close-support 和 --vowel-core 时，12 至 50 毫秒的闭元音会更早获得基频增强，效果在 540 至 640 Hz 之间逐渐增强。引擎标识符增加 briefcore 后缀，旧缓存失效。表中在合成器内替换中间元音，取中央约 16.7 毫秒的第 1 至 8 次谐波归一化振幅，计算与同音高长元音的欧氏距离。尚未评估声调、可懂度或自然度。

### /i/ ↔ /y/ · [check_front_join.py](check_front_join.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_front_join.py front-demo
~~~

~~~text
high.ostf · MIDI 76 · compact-wide · 48 kHz
frame      108000        111600       112800          117000
           | sí · /i/    | 雨 · /y/   | y · /i/        |
              75 ms         25 ms         87.5 ms
high.wav · RMS matched
0.30 s · 雨 briefcore             1.40 s · 雨 briefcore + briefjoin
8 ms RMS · −12…+12 ms · 2 ms step · max − min (dB)
i → y     4.797 → 0.353
y → i     5.129 → 0.805
20 ms Hann · 5 cent grid · MIDI 76
ms from 雨 center     −24      0     +24
offset (cents)          0      0       0
~~~

日本語 · 同じ高さで「sí・雨・y」と歌うとき、短い「雨」の前後で声が途切れそうになるか聴き比べます。--close-join を上記の2設定と併用すると、MIDI 73以上で隣接する同音高の /i/ と /y/ が基音の補強を引き継ぎます。短い方が12〜28 msの範囲で徐々に強めます。音程カーブ、明示した歌い直し、休符、/u/ はこの追加処理の対象外です。brief.wav はこの処理を外した比較です。聴感は未評価です。

English · Listen for dips on either side of 雨. Adding --close-join to the two controls above lets contiguous /i/ and /y/ share fundamental support at the same MIDI pitch from 73 up. The shorter gate sets the ramp from 12 to 28 ms. Pitch curves, marked reattacks, rests and /u/ are excluded from this addition. The earlier brief.wav comparison isolates support depth with this handoff disabled. Audibility is untested.

Español · Escucha si baja el nivel a ambos lados de 雨. Al añadir --close-join a las dos opciones anteriores, /i/ e /y/ contiguas con la misma altura MIDI a partir de 73 comparten el refuerzo de la fundamental. La vocal más corta determina la transición entre 12 y 28 ms. Se excluyen curvas de tono, reataques marcados, pausas y /u/. En brief.wav se desactiva esta transferencia. Falta la evaluación auditiva.

简体中文 · 请比较“雨”前后的音量是否下陷。在上述两项设置上启用 --close-join 后，MIDI 73 及以上同音高且相邻的 /i/ 与 /y/ 共享基频增强。较短元音的时长从 12 增至 28 毫秒时逐渐加强衔接。音高曲线、标记的重新起音、休止和 /u/ 不参与此项处理。brief.wav 的比较关闭了此项衔接。尚未试听评估。
