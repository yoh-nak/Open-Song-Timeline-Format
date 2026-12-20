# Offline singing 0.2 · --glottal --alveolar-t --bilabial-p --release-bridge

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/release-bridge.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/release-bridge.md) [![Español](../../../../../images/nav/lang-es.svg)](release-bridge.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/release-bridge.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/release-bridge.md)

[Español](#es)


[/k/ の破裂と息 / Velar release / Explosión velar / 软腭塞音释放](k-burst.md)

[「と」の破裂音 / Burst in と / Explosión de と /「と」的爆破音](t-burst.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_release_bridge.py) · [Score source](../../../../../../examples/sdk/offline-singing/check_quick_voicing.py) · [Index](README.md)

<a id="ja"></a>
## 日本語

「ぱたぱたと」の破裂から母音までを聴き比べます。音量をそろえた4秒の抜粋は、変更前と変更後を交互に2回再生します。--release-bridge は t か p の有効化が必要です。破裂の後に息の音が弱くなる部分を最大3 dB持ち上げ、開放区間の最初と最後の5 ms、後続母音はそのまま保ちます。15 ms以下の開放区間と休符を挟む場合は補正しません。

下図は開放区間の両端のうち小さい方の実効値に対する、内部の最も弱い5 msの落ち込みです。別の同音高・同時刻の試験で、破裂直後の高域成分の違いも測りました。自然さや聞き分けやすさは未評価です。

<a id="en"></a>
## English

Listen to the release into the vowel in ぱたぱたと. Each four-second RMS-matched excerpt plays before and after twice. --release-bridge requires t or p enabled. It raises local dips by up to 3 dB, preserving the first and last 5 ms of the release and the entire vowel. Releases of 15 ms or less and gaps bypass correction.

The figure measures the weakest interior 5 ms window relative to the quieter endpoint RMS. A separate same-pitch, same-clock probe checks high-frequency contrast at the burst. Naturalness and perceptual discrimination remain unrated.

<a id="es"></a>
## Español

Escuche la transición a la vocal en ぱたぱたと. Los cuatro segundos de audio alternan dos veces el antes y el después con nivel eficaz igualado. --release-bridge requiere activar t o p. Compensa caídas locales hasta 3 dB sin cambiar los primeros y últimos 5 ms de la apertura ni la vocal. Las pausas y las aperturas de hasta 15 ms quedan intactas.

Se compara la ventana interior de 5 ms más débil con el menor nivel eficaz de los extremos. Una prueba aparte con el mismo tono y tiempos mide el contraste de altas frecuencias al inicio. Falta evaluar la naturalidad y la distinción auditiva.

<a id="zh"></a>
## 简体中文

请听「ぱたぱたと」中爆破音到元音的过渡。4 秒片段已匹配有效值，调整前后交替播放两次。--release-bridge 需要启用 t 或 p。局部低谷最多提升 3 dB，保留释放段首尾各 5 ms 和整个后续元音。释放段不超过 15 ms 或存在间隔时不调整。

下表以两端较低的有效值为基准，测量内部最弱的 5 ms 窗口的电平下降。另用相同音高和时序的片段测量爆破开始时的高频差异。自然度和听辨效果尚未评估。

```text
flutter.ostf · 48 kHz · 120 → 60 BPM
dB                ぱ           た           ぱ           た           と           mean
extended         1.67→0.80    5.44→3.23    3.51→0.78    2.44→0.44    5.35→4.17    3.68→1.88
compact-wide     0.55→0.37    7.10→4.78    2.38→0.55    4.09→1.41    5.21→4.05    3.87→2.23

4–11.8 kHz / 0.2–23.8 kHz · 5 ms
                  t        p
extended         86.27%   0.67%
compact-wide     86.35%   0.70%

extended-ab.wav      A B A B      extended/mix.wav
compact-wide-ab.wav  A B A B      compact-wide/mix.wav
```

```sh
PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_release_bridge.py release-output
```

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_release_bridge.py release-output
```
