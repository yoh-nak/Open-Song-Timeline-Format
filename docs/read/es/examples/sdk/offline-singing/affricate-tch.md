# Offline singing 0.2 · --glottal --affricate-tch

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/affricate-tch.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/affricate-tch.md) [![Español](../../../../../images/nav/lang-es.svg)](affricate-tch.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/affricate-tch.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/affricate-tch.md)

[Español](#es)


[「ち」「つ」の反復 / Repeated affricates / Africadas repetidas / 重复塞擦音](affricate-clock.md)

[IPA ɕ · し / Palatal fricative / Fricativa palatal / 龈腭擦音](fricative-sh.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_affricate_tch.py) · [IPA t͡s](affricate-ts.md) · [Index](README.md)

<a id="ja"></a>
## 日本語

「ちいさなて」の冒頭を、実効値をそろえた silence.wav（未対応の t͡ɕ を無音化）と hand.wav で比較できます。hand/mix.wav は下声付きです。katsa.wav（かつぁ）と kacha.wav（かちゃ）では2音目の摩擦音と「あ」への移り方を比較できます。

時刻付き IPA t͡ɕ を1音素で指定します。摩擦音の後でシンガーの「い」の響きから次の母音へ移ります。図は母音開始の55〜35ミリ秒前の高域比と、開始100〜200ミリ秒後の推定音程です。仮名からの自動選択や聴感評価は未実施です。

<a id="en"></a>
## English

Compare the start of ちいさなて in RMS-matched silence.wav (unsupported t͡ɕ silenced) and hand.wav. The mix in hand/mix.wav includes lower harmony. Compare friction and the onset of a in the second syllable of katsa.wav and kacha.wav.

Supply timed IPA t͡ɕ as one event. The singer's i resonances blend into the next vowel after the friction. The chart measures high-band share 55–35 ms before vowel onset and pitch 100–200 ms after onset. Automatic kana selection and listening evaluation remain open.

<a id="es"></a>
## Español

Compare el inicio de ちいさなて en silence.wav (t͡ɕ no admitida, silenciada) y hand.wav con el nivel RMS igualado. La mezcla hand/mix.wav incluye la voz grave. Compare la fricción y el inicio de a en la segunda sílaba de katsa.wav y kacha.wav.

Indique t͡ɕ como un solo evento del AFI con tiempos explícitos. Tras la fricción, las resonancias de la i del cantante se mezclan con la vocal siguiente. La figura mide la energía aguda relativa entre 55 y 35 ms antes de la vocal y la altura entre 100 y 200 ms después del inicio. Faltan la selección automática a partir del kana y la evaluación auditiva.

<a id="zh"></a>
## 简体中文

对比均方根电平一致的 silence.wav（不支持的 t͡ɕ 静音）与 hand.wav 中「ちいさなて」的开头。hand/mix.wav 加入了低声部。还可对比 katsa.wav 和 kacha.wav 中第二个音节的摩擦声与 a 的起音。

将带时间的 IPA t͡ɕ 指定为单个事件。摩擦声后从歌手的 i 共振过渡到下一元音。图中为元音开始前 55 至 35 毫秒的高频能量占比和开始后 100 至 200 毫秒的估计音高。尚未实现假名自动选择，也未听评。

### 48 kHz · 4–12 kHz / non-DC power · Hann 20 ms

```text
         friction                   vowel onset     F0
t͡sa     █████████████████ 84.67%    78000           349.23 Hz
t͡ɕa     ███████████       55.85%    78000           349.23 Hz
```

### PowerShell · hand.ostf / katsa.ostf / kacha.ostf → WAV / measurements.json

```powershell
$env:PYTHONPATH = "sdk/python/src"
$r = Join-Path $env:TEMP ([guid]::NewGuid().ToString())
python examples/sdk/offline-singing/check_affricate_tch.py $r
```
