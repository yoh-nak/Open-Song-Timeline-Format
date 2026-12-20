# OSTF 6.0.0 · offline-singing/0.2 · --held-unison

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/held-unison.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/held-unison.md) [![Español](../../../../../images/nav/lang-es.svg)](held-unison.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/held-unison.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/held-unison.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · Machine-assisted translations

[A/B](../../../../../../examples/sdk/offline-singing/check_held_unison.py) · [Preview](../../../../../../examples/sdk/offline-singing/duet_preview.py) · [Mix](../../../../../../examples/sdk/offline-singing/unison_balance.py) · [Score](phrase-v6.md) · [Index](README.md)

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

## --held-detail

[A/B](../../../../../../examples/sdk/offline-singing/check_held_detail.py) · `py -3 examples/sdk/offline-singing/check_held_detail.py held --verify`

`py -3 examples/sdk/offline-singing/duet_preview.py held/4-swap/new --held-detail`

| --held-unison → --held-detail | max Δ5 ms · dB | max band error · 20–100 ms · dB | min dB · 40 ms |
| --- | ---: | ---: | ---: |
| +4 | 0.706 → 0.579 | 0.227 → 0.151 | −1.760 → −2.057 |
| +4-swap | 0.692 → 0.641 | 3.712 → 3.574 | −1.839 → −2.160 |
| +5 | 0.535 → 0.481 | 0.601 → 0.384 | −1.950 → −2.454 |
| +5-swap | 0.385 → 0.342 | 3.618 → 3.504 | −2.081 → −2.633 |

`held-detail-preview/1` · `held-detail.json` · `leadWeight` · `residualLeadWeight` · `attackStepDb` · `attackBandDb`

- ja · 低い成分の混合比を保ち、それ以外は均等な配分に35%近づけます。5 ms間の音量変化は15 msのHann窓で測定し、音色の偏りは500、1500、3000 Hzの3帯域で比較します。4例で両方が小さくなり、最小相対レベルは最大0.56 dB下がりました。原調と3半音上げた4例では従来の補正を維持。実際の聞こえ方は未評価です。
- en · Keep the low-frequency blend and move the residual 35% toward equal weights. Compare 5 ms steps using 15 ms Hann windows and band errors at 500, 1500 and 3000 Hz. Both decreased in four cases, with a loss of up to 0.56 dB in minimum relative level. The original key and +3 retained the previous preview. Listening pending.
- es · Se conserva la mezcla de graves y se acerca el resto un 35% al reparto uniforme. Se miden pasos de 5 ms con ventanas Hann de 15 ms y errores de banda a 500, 1500 y 3000 Hz. Ambos bajaron en cuatro casos, con hasta 0,56 dB de pérdida del nivel relativo mínimo. En la tonalidad original y +3 se mantuvo la mezcla anterior. Escucha pendiente.
- zh · 保留低频混合比例，其余成分向等比例靠近35%。用15毫秒汉恩窗测量5毫秒间的变化，并比较500、1500和3000 Hz的频带偏差。四例中两项均减小，最低相对电平最多降低0.56 dB。原调和升三个半音的四例保持上一版混音。尚未试听。

`4-swap/vowel-ab.wav` · `4-swap/detail-ab.wav` · RMS · --held-unison → 0.5 s → --held-detail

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
