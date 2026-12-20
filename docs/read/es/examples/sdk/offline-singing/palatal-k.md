# Offline singing 0.2 · --glottal --velar-k --palatal-k

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/palatal-k.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/palatal-k.md) [![Español](../../../../../images/nav/lang-es.svg)](palatal-k.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/palatal-k.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/palatal-k.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_palatal_k.py) · [IPA k](velar-k.md) · [Index](README.md)

<a id="ja"></a>
## 日本語

kaka.wav（かか）と kakya.wav（かきゃ）の2音目を、実効値をそろえて比較できます。ki.wav と voice.wav は「きみのこえ」の冒頭だけを k と kʲ で歌い分ける例です。voice/mix.wav には下声も入ります。

時刻付き IPA kʲ を1つの音素として指定します。破裂音の後でシンガーの「い」の響きから次の母音へ最大56ミリ秒で移ります。図は「あ」の開始後10〜30ミリ秒の倍音比です。仮名からの自動選択や聞き分けの評価は未実施です。

<a id="en"></a>
## English

Compare the second syllables of RMS-matched kaka.wav and kakya.wav. In ki.wav and voice.wav the initial consonant of きみのこえ changes from k to kʲ. The lower voice is included in voice/mix.wav.

Supply timed IPA kʲ as one event. After the burst the singer's i resonances blend into the following vowel over up to 56 ms. The figure measures harmonic ratios 10–30 ms into a. Automatic kana selection and listening evaluation remain open.

<a id="es"></a>
## Español

Compare la segunda sílaba de kaka.wav y kakya.wav con el nivel RMS igualado. En ki.wav y voice.wav la consonante inicial de きみのこえ cambia de k a kʲ. La mezcla voice/mix.wav incluye la voz grave.

Indique kʲ como un solo evento del AFI con tiempos explícitos. Tras la explosión, las resonancias de la i del cantante se mezclan con la vocal siguiente durante un máximo de 56 ms. La figura mide la relación de armónicos entre 10 y 30 ms tras el inicio de a. Faltan la selección automática a partir del kana y la evaluación auditiva.

<a id="zh"></a>
## 简体中文

对比均方根电平一致的 kaka.wav 与 kakya.wav 的第二个音节。ki.wav 和 voice.wav 中「きみのこえ」的起始辅音从 k 变为 kʲ。voice/mix.wav 包含低声部。

将带时间的 IPA kʲ 指定为单个音素事件。爆破后，从歌手的 i 共振过渡到下一个元音，最长 56 毫秒。图中测量 a 开始后 10 至 30 毫秒的谐波比。尚未实现假名自动选择，也未听评。

### 48 kHz · (H6 + H7) / (H2 + H3) · power · Hann 20 ms

```text
                  −24 dB                   0  F0 (100–200 ms)
ka                   ██████████████████████│  349.23 Hz  −21.90 dB
kʲa                                  ██████│  349.23 Hz   −5.95 dB
```

### PowerShell · kaka.ostf / kakya.ostf / voice.ostf → WAV / measurements.json

```powershell
$env:PYTHONPATH = "sdk/python/src"
$r = Join-Path $env:TEMP ([guid]::NewGuid().ToString())
python examples/sdk/offline-singing/check_palatal_k.py $r
```
