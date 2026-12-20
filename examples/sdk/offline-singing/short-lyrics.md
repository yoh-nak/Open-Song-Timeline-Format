# そらから、su casa · offline-singing/0.2

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Score and check](check_short_lyrics.py) · [Engine](continuous.py) · [Pitch curves](s-curve-tract.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_short_lyrics.py short-lyrics
python examples/sdk/offline-singing/check_short_u.py short-u
python examples/sdk/offline-singing/check_short_u_balance.py short-u-balance
~~~

`--short-s-curve` · requires `--s-curve-ease` · engineId suffix `-shortscurve/1` · `shortSCurve=true`

| 48 kHz · 180 → 200 BPM | /so/ | /su/ | /sa/ |
|---|---:|---:|---:|
| Vowel start frame | 16000 | 36800 | 46400 |
| Vowel length (ms) | 33.33 | 25 | 100 |
| Extended lead Δ dB | 9.50 → 6.21 | 9.71 → 6.67 | = |
| Extended lower Δ dB | 10.75 → 6.04 | 11.69 → 7.74 | = |
| Compact lead Δ dB | 9.82 → 6.50 | 8.84 → 7.29 | = |
| Compact lower Δ dB | 11.32 → 6.21 | 11.77 → 7.81 | = |

[short-u](check_short_u.py) · `--short-u-resonance` · requires `--short-s-curve` · `shortUResonance=true` · engineId suffix `-shortures/1`

| /su/ +14 ms · cents | Source | Sine estimate | PCM before | PCM after | Onset Δ dB |
|---|---:|---:|---:|---:|---:|
| Extended lead | 0 | −4.14 | −9.76 | −8.65 | 6.67 → 6.92 |
| Compact lead | 0 | −4.14 | −20.19 | −11.15 | 7.29 → 7.10 |
| Extended lower | 0 | +3.14 | +1.61 | +1.61 | = |
| Compact lower | 0 | +3.14 | −6.37 | −6.37 | = |

[short-u-balance](check_short_u_balance.py) · `--short-u-balance` · requires `--short-u-resonance` · `shortUBalance=true` · engineId suffix `-shortubalance/1`

| /su/ · 25 ms | MIDI | RMS dBFS · resonance off | resonance on | + balance | Onset Δ dB (on → balanced) |
|---|---:|---:|---:|---:|---:|
| extended-lead.wav | 64 | −11.48 | −12.82 | −11.64 | 8.10 → 8.10 |
| compact-lead.wav | 65 | −12.25 | −13.52 | −12.34 | 6.02 → 6.02 |

| /suk/, /sut/ · MIDI 60, 62, 64, 65, 67, 69 · 22.5, 25, 30, 35 ms | Mean absolute Δ dB | Max absolute Δ dB |
|---|---:|---:|
| Extended · 48 | 0.388 → 0.054 | 1.387 → 0.169 |
| Compact · 48 | 0.349 → 0.060 | 1.343 → 0.205 |

## ja

第3の比較 `short-u-balance` は、基音に対する2つの共鳴器の応答差から、/u/ の中ほどの音量を補う。最初の10 msは変更しない。各シンガー内で同じスコアの共鳴調整版と音量補正版を順に聴ける。2人の主旋律の音高は表の通り異なる。下表はエンジン単体で共鳴調整なしを基準に母音全体のRMSを比較した値。96件中58件は基準に近づき、24件は同じ、14件は最大0.057 dB遠ざかった。対照の /tuk/ 48件はPCM一致。聴感は未評価。

第2の比較 `short-u` では、/s/ に続く20 ms超40 ms未満の /u/ に線形ピッチカーブがあり、基音が第1フォルマントに近い場合に、同じ声門パルスで帯域幅260 Hzの共鳴を重ねる。比較は `compact-lead.wav` などで補正前、無音0.5秒、補正後の順。声門の位相差から求めた音程は指定通り。15 ms窓の相関推定は同じ位相の正弦波でも音程移行の影響を受ける。表のPCM値は知覚音程を示すものではない。Extendedの起音の音量差は約0.26 dB増えた。試聴評価は未実施。

新しい出力先の `extended-mix.wav` と `compact-mix.wav` は、同じスコアの従来版、無音0.5秒、変更版の順で音量を揃えた。/s/ 後のカーブ付き母音が20 ms超40 ms未満のとき、冒頭15 msの強弱を調整する。表は開始5 ms前から15 ms後までの隣接5 ms区間の最大音量差。語尾と次の子音は同一。14 ms時点の音程推定は指定から最大20.2セントずれた。短い窓には音程移行も含まれる。聞き取りやすさと自然さは未評価。

## en

In `short-u-balance`, the response ratio of the two resonators at the fundamental adjusts the vowel body after the first 10 ms. Each matched pair plays resonance alone then resonance with balance on the same score. Lead notes differ between singers as shown. The lower table compares whole-vowel RMS with resonance off in isolated engine probes. Of 96 cases, 58 moved closer, 24 were unchanged and 14 moved farther by at most 0.057 dB. All 48 /tuk/ controls retained identical PCM. Listening is pending.

The second comparison, `short-u`, mixes a parallel 260 Hz bandwidth resonance driven by the same glottal pulse when a linearly bent /u/ after /s/ lasts strictly between 20 and 40 ms and the fundamental approaches the first formant. Files such as `compact-lead.wav` play matched before and after takes with 0.5 s silence. Glottal phase increments followed the score. The 15 ms correlation window spans the glide even for a sine with identical phase. PCM estimates do not establish perceived pitch. Extended onset contrast rose by about 0.26 dB. Listening is pending.

In a new directory, `extended-mix.wav` and `compact-mix.wav` play matched old and new takes separated by 0.5 s. For curved vowels after /s/ lasting strictly between 20 and 40 ms, adjust the first 15 ms. The table shows maximum adjacent 5 ms level differences from −5 to +15 ms. Releases and following consonants were identical. Pitch estimates at 14 ms differed from the target by up to 20.2 cents. The short window includes the glide. Intelligibility and naturalness remain unassessed.

## es

En `short-u-balance`, la relación de respuesta de ambos resonadores en la frecuencia fundamental ajusta el cuerpo de la vocal tras los primeros 10 ms. Cada par reproduce la misma canción primero con resonancia y luego con compensación. La nota principal varía entre cantantes. La tabla inferior compara el RMS de la vocal con la referencia sin ajuste de resonancia. De 96 pruebas aisladas, 58 se acercaron, 24 quedaron iguales y 14 se alejaron hasta 0,057 dB. Los 48 controles /tuk/ conservaron el PCM. Falta la evaluación auditiva.

En la segunda comparación, `short-u`, una /u/ con curva lineal tras /s/ de más de 20 y menos de 40 ms incorpora una resonancia paralela de 260 Hz de ancho de banda cuando la fundamental se acerca al primer formante. En `compact-lead.wav` se oye primero la versión previa y luego la nueva, con 0,5 s de silencio. La fase glótica sigue la curva. La ventana de correlación de 15 ms incluye la transición incluso en una sinusoide con la misma fase. Falta evaluar la percepción del tono. El salto inicial de Extended aumentó unos 0,26 dB.

En la carpeta nueva, `extended-mix.wav` y `compact-mix.wav` presentan la versión previa y la nueva con niveles igualados y 0,5 s de silencio. Para vocales con curva tras /s/ de más de 20 y menos de 40 ms, se ajustan los primeros 15 ms. La tabla muestra el máximo salto entre ventanas contiguas de 5 ms desde −5 hasta +15 ms. Los finales y las consonantes siguientes se conservaron. A los 14 ms la desviación estimada alcanzó 20,2 cents. La ventana incluye la transición tonal. Faltan pruebas de inteligibilidad y naturalidad.

## zh

`short-u-balance` 根据两个共振器在基频处的响应比，在前 10 毫秒之后调整元音主体的音量。每组先播放共振调整版，再播放同一歌曲的音量补偿版。两位歌手的主唱音高如表所示。下表以关闭共振调整时的元音整体 RMS 为基准。96 个独立测试中，58 个更接近基准，24 个不变，14 个偏差增加，增幅不超过 0.057 dB。48 个 /tuk/ 对照的 PCM 相同。尚未评估听感。

第二组比较 `short-u` 针对 /s/ 后持续超过 20 毫秒且不足 40 毫秒、带线性音高曲线的 /u/。基频靠近第一共振峰时，同一声门脉冲驱动带宽 260 Hz 的并联共振器。`compact-lead.wav` 先播放旧版，静音半秒后播放新版。声门相位增量符合曲线。即使使用同相位正弦波，15 毫秒的相关分析窗口也会覆盖音高过渡。感知音高尚未评估。Extended 的起音电平差增加约 0.26 dB。

新目录中的 `extended-mix.wav` 和 `compact-mix.wav` 先播放旧版，静音 0.5 秒后播放新版，电平已匹配。对 /s/ 后时长大于 20 毫秒且小于 40 毫秒、带音高曲线的元音调整前 15 毫秒。表格显示从 −5 到 +15 毫秒内相邻 5 毫秒窗口间的最大电平差。尾音和后续辅音不变。第 14 毫秒的音高估计偏差最大为 20.2 音分，短窗口包含音高过渡。尚未评估可懂度和自然度。
