# OSTF 6.0.0 · offline-singing/0.2 · ひびき聴く

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/hibiki.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/hibiki.md) [![Español](../../../../../images/nav/lang-es.svg)](hibiki.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/hibiki.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/hibiki.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_hibiki.py) · [Renderer](../../../../../../examples/sdk/offline-singing/continuous.py) · [High /i/](periodic-i.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_hibiki.py hibiki-demo
~~~

~~~text
hibiki.ostf + lead.json · 120 → 60 BPM · 48 kHz
                ひ       び       き       聴       く
lead MIDI       67       69       72       69       67
lower MIDI      55       57       60       57       55
vowel frame     24000    36000    42000    48000    54000
short /i/ ms             35.42    31.25    37.50
extended.wav · compact.wav · compact-wide.wav
extended-duet.wav · compact-duet.wav    A → 500 ms → B (equal RMS)

max − min over the three short /i/ gates · RMS dB
                            A        B
extended lead              4.10     1.29
compact lead               4.75     0.65
compact-wide lower         2.54     0.80
~~~

<a id="ja"></a>
## 日本語

「び・き・き」の上行と下行を聴き比べる。A は --quick-voicing と --air-level を使用。B は --periodic-i も有効にし、主旋律では弱い高音を補い、下声では /k/ の後に強く出る母音を抑えた。表は各声部の短い3母音で最大と最小の音量差を示す。抑揚の自然さは未評価。

<a id="en"></a>
## English

Compare the rising and falling bi–ki–ki. A includes --quick-voicing and --air-level. B adds --periodic-i. It supports the high lead and reduces strong lower vowels after /k/. The table compares the loudest and quietest of three short vowels within each stem. No listener ratings.

The combination of --periodic-i and --air-level now has a distinct engine ID. After a carried air release, before another supported voiceless gate, uncurved /i/ between 20 and 70 ms can lose up to 3 dB if its periodic core exceeds −13.5 dBFS adjusted for phrase level. Attenuation fades out from 335 to 420 Hz. The higher-register boost starts above 440 Hz. The combined adjustment uses the existing checkpoint and lookahead. No score migration.

<a id="es"></a>
## Español

Compara la subida y bajada de bi–ki–ki. A usa --quick-voicing y --air-level. B añade --periodic-i, refuerza la melodía aguda y atenúa las vocales fuertes tras /k/ en la voz grave. La tabla indica la diferencia entre la vocal más fuerte y la más débil de las tres. Sin evaluación auditiva.

<a id="zh"></a>
## 简体中文

请对比「び・き・き」上行和下行的音量变化。A 使用 --quick-voicing 和 --air-level。B 加入 --periodic-i，补强主旋律高音并减弱低声部 /k/ 后过强的元音。表中列出每个声部三个短元音的最大与最小音量差。尚未进行听感评估。
