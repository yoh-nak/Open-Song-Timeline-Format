# OSTF 6.0.0 · offline-singing/0.2 · ひびく vida

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/vida.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/vida.md) [![Español](../../../../../images/nav/lang-es.svg)](vida.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/vida.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/vida.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_vida.py) · [Renderer](../../../../../../examples/sdk/offline-singing/continuous.py) · [Short vowels](manabi.md) · [Opening](b-opening.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_vida.py vida-demo
~~~

~~~text
vida.ostf + lead.json · 120 → 60 BPM · 48 kHz
               ひ       び       く        vi       da
IPA            çi       bi       kɯ / ku   bi       da
vowel frame    24000    36000    42000     48000    54000
lead MIDI      64       69       69        64       62
lower MIDI     52       57       57        52       50
extended.wav / compact.wav / duet.wav   A → 500 ms → B
singers.wav                             extended B → 500 ms → compact B

び /i/ · [36000,37700) · RMS dBFS before matching
                  A        B      harmonic distance A ↔ B
extended       −18.48   −15.44           0.000075
compact        −20.07   −15.53           0.000076
compact-wide   −15.50   −15.50           0
~~~

<a id="ja"></a>
## 日本語

高い「び」が弱くなる箇所を比べる。B では短い /i/ だけを補い、次の「く」から最後まで同じ波形を保った。compact の主旋律は指定された /u/ を使い、下声は /ɯ/ のまま。スペイン語の発音はこのスコアの指定。音高を変えた別試験では、compact の MIDI 72 は補正後も −19.46 dBFS。聞き取りやすさと自然さは未評価。

<a id="en"></a>
## English

B supports a weak high /i/ in び. PCM from the next consonant onward matched A. The compact lead uses the explicit /u/ alternative while the lower line retains /ɯ/. Spanish IPA is score-specific. The table uses the normalized harmonic distance defined in the short vowel example. A separate compact probe at MIDI 72 still measured −19.46 dBFS after support. No listener ratings.

--brief-b-support requires --b-opening. For an uncurved, same-unit and same-note /b/ → /i/ before a contiguous supported voiceless consonant, measure 2 ms to the earlier of the midpoint and 30 ms. Compare to −13.5 dBFS adjusted by phrase gain. For durations strictly between 16 and 80 ms apply up to 5 dB with 5 ms shoulders and a peak limit. A distinct engine ID adds 960 frames to the existing lookahead and reuses the opening checkpoint. No score migration.

<a id="es"></a>
## Español

B refuerza la /i/ breve de び. Desde la siguiente consonante la señal coincide con A. La melodía compact usa la alternativa /u/ y la voz grave conserva /ɯ/. La pronunciación de vida se especificó en este ejemplo. En una prueba aparte con MIDI 72, compact aún quedó en −19,46 dBFS. Sin evaluación auditiva.

<a id="zh"></a>
## 简体中文

B 补强了高音「び」中较弱的短元音 /i/。从下一个辅音开始，波形与 A 一致。compact 主旋律采用指定的备选发音 /u/，低声部保留 /ɯ/。西班牙语发音由此示例指定。单独测试 MIDI 72 时，compact 补强后仍为 −19.46 dBFS。尚未进行听感评估。
