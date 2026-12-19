# OSTF 6.0.0 · offline-singing/0.2 · --held-unison

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · Machine-assisted translations

[A/B](check_held_unison.py) · [Preview](duet_preview.py) · [Mix](unison_balance.py) · [Score](phrase-v6.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
py -3 examples/sdk/offline-singing/check_held_unison.py held
py -3 examples/sdk/offline-singing/duet_preview.py held/5-swap/new --held-unison
```

| あのとり · /i/ · 48 kHz | min dB · mix.wav | min dB · held-unison.wav | leadWeight |
| --- | ---: | ---: | ---: |
| 0 | −6.08 | −3.76 | 0.654 |
| 0-swap | −0.87 | −0.87 | 0.5 |
| +3 | 1.99 | 1.99 | 0.5 |
| +3-swap | 1.41 | 1.41 | 0.5 |
| +4 | −8.60 | −1.76 | 0.25 |
| +4-swap | −8.48 | −1.84 | 0.75 |
| +5 | −10.65 | −1.95 | 0.25 |
| +5-swap | −11.12 | −2.08 | 0.75 |

`10 log10(4 Σ mix² / Σ (lead² + lower²))` · 40 ms · hop 10 ms · 101 windows

```text
5-swap · bird-5.ostf · /i/ · absolute frame
221099    222059               225899                       276099  277099
  | 20 ms   |        80 ms        |                           | rest  |
  |  0.50   |  0.50 → 0.75        | 0.75                      |   0   |
  |         |                     | ← 101 windows →           |       |
```

## ja

「り」を伸ばす2声が打ち消し合うときの試聴用ミックスです。図は主旋律の比率と休符の無音を示します。1秒以上で時刻・音高・母音が一致し、両声部が無音に入る区間を調べます。冒頭20 msを残し、80 msかけて混合比を変え、語尾まで固定します。表は2声のエネルギーを基準にした最小値です。声部の聞こえ方は変わります。

`5-swap/held-ab.wav` は抜粋、`5-swap/duet-ab.wav` は全体です。音量を合わせた通常版→0.5秒→試聴版の順です。元の声部とミックスは残ります。`held-unison.json` に区間と比率を記録します。自然さは未試聴です。

## en

This optional preview addresses cancellation during the held /i/. The diagram shows lead weight followed by silence. Matching unbent vowels at the same pitch and times must last at least one second and end in silence on both stems. Keep the first 20 ms, crossfade for 80 ms and hold the new balance through release. The table shows minimum power relative to both stems. Voice prominence can change.

`5-swap/held-ab.wav` is the excerpt and `5-swap/duet-ab.wav` the full duet. RMS-matched original → 0.5 s → preview. Original stems and mix remain intact. See `held-unison.json` for regions and weights. Listening pending.

## es

La mezcla de escucha reduce la cancelación durante la /i/ sostenida. La figura muestra el peso de la melodía y el silencio. Se buscan vocales sin curva de tono, de igual altura y tiempo, que duren al menos un segundo y terminen en silencio en ambas voces. Se conservan 20 ms, se cambia la proporción durante 80 ms y se mantiene hasta el final. La tabla indica la potencia mínima relativa a las dos voces. Su protagonismo puede cambiar.

`5-swap/held-ab.wav` contiene el fragmento y `5-swap/duet-ab.wav` el dúo completo. RMS igualado, original → 0,5 s → prueba. Se conservan las voces y la mezcla original. Regiones y pesos en `held-unison.json`. Escucha pendiente.

## zh

此试听混音减少长音 /i/ 的相消。图中显示主旋律占比和静音。两个声部必须有时间和音高一致、无音高曲线、持续至少一秒且都以静音结束的相同元音。保留前20毫秒，在80毫秒内改变混合比例，之后保持到尾音结束。表中是相对于两个声部能量的最小值。声部的突出程度可能改变。

`5-swap/held-ab.wav` 是片段，`5-swap/duet-ab.wav` 是完整二重唱。均方根匹配，原版 → 0.5秒 → 试听版。保留原始分轨和混音，区间和比例见 `held-unison.json`。尚未试听。
