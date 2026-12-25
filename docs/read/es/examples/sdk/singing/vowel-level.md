# RMS · あおいうみのうえ

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/singing/vowel-level.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/singing/vowel-level.md) [![Español](../../../../../images/nav/lang-es.svg)](vowel-level.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/singing/vowel-level.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/singing/vowel-level.md)

[Español](#es)


[ɑ → y · +2 dB](join-level.md) · [English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Test](../../../../../../examples/sdk/singing/check_vowel_level.py) · [CLI](../../../../../../examples/sdk/singing/preview.py) · [Host](../../../../../../examples/sdk/singing/refresh.py)

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -X utf8 examples/sdk/singing/check_vowel_level.py build/vowel-level24
python -X utf8 examples/sdk/singing/preview.py build/level-take --score build/vowel-level24/sea.ostf --tracks lead --vowel-level lead 0.5
```

```python
# examples/sdk/singing
from check_vowel_level import sea
from refresh import PreviewSession
pcm, report = PreviewSession().render(sea(), {"lead":"warm"}, vowel_level={"lead":0.5})
assert report["vowelLevel"] == {"lead":0.5} and len(pcm) == 120000
```

```text
sea.ostf       あ    お    い    う    み    の    う    え
MIDI          62    65    69    67    65    64    62    62
RMS range dB          0       0.5       1
warm              5.055     2.526   0.018
bright            5.021     2.511   0.028

10 IPA × MIDI 36–84
warm             10.188       —     1.581
bright           11.162       —     2.162
```

Windows x64 · CPython 3.12.14 · 24 kHz PCM16 · 20 log₁₀(max RMS / min RMS)

## en

Compare warm-before.wav, warm-half.wav and warm.wav or the bright set. The six listening files have overall RMS 3000. The table uses unnormalized PCM in the middle 250 ms of each syllable and the middle 75 ms of each 100 ms probe. The probe grid excludes 0.5.

Set `--vowel-level TRACK AMOUNT` once per selected track. Zero or omission preserves existing PCM. At one, each vowel table approaches the timbre's median harmonic RMS (warm 0.338, bright 0.296). Gain is limited to ±4.5 dB and the table peak to one. Intermediate amounts scale the dB correction. Dynamics follow this adjustment. Consonant excitation, breath noise and MIDI are unchanged. Invalid tracks and amounts outside 0–1 raise ValueError in Python. No listening, perceived loudness, DAW or real-time test.

## ja

「青い海の上」を warm-before.wav、warm-half.wav、warm.wav の順、または bright の組で比較できます。試聴用の6ファイルは全体の実効値を3000に揃えました。表は音量調整前のPCMで、各音節の中央250ミリ秒と、100ミリ秒の試験音の中央75ミリ秒を測った結果です。全音域の試験では0.5を省いています。

選択した声部ごとに `--vowel-level トラックID 補正量` を1回指定します。省略または0では従来の波形を保ちます。1では各母音の波形を声質別の倍音実効値の中央値（warm 0.338、bright 0.296）に近づけます。補正は±4.5 dB以内で、波形テーブルのピークは1を超えません。中間値ではdB単位の補正量を比例配分します。歌唱の強弱はその後で適用し、子音の励振、息のノイズ、MIDIは変更しません。対象外の声部や0〜1の範囲外はPythonで ValueError になります。聴感上の音量や自然さ、実DAW、リアルタイムは未検証です。

## es

Compare warm-before.wav, warm-half.wav y warm.wav o el grupo bright. Los seis archivos tienen un valor eficaz global de 3000. La tabla usa PCM sin normalizar en los 250 ms centrales de cada sílaba y los 75 ms centrales de las pruebas de 100 ms. La matriz omite 0,5.

Use `--vowel-level PISTA CANTIDAD` una vez por pista seleccionada. Cero u omisión conserva el PCM. Uno aproxima cada vocal a la mediana eficaz armónica del timbre (warm 0,338 y bright 0,296). Límite de ±4,5 dB y pico de tabla de uno. Los valores intermedios escalan la corrección en dB. La dinámica se aplica después. Se conservan la excitación consonántica, el ruido de aire y MIDI. Pistas inválidas o valores fuera de 0–1 producen ValueError en Python. Sin escucha, sonoridad percibida, DAW ni tiempo real.

## zh

比较 warm-before.wav、warm-half.wav、warm.wav 或 bright 组。六个试听文件的整体均方根为 3000。表格采用未归一化 PCM，测量各音节中央 250 毫秒和 100 毫秒测试音中央 75 毫秒。全音域测试未测 0.5。

每个选定音轨指定一次 `--vowel-level 音轨ID 补偿量`。省略或为零时保留原始 PCM。设为 1 时使每个元音接近该音色的谐波均方根中位数（warm 0.338，bright 0.296）。增益限制在 ±4.5 dB 内，波表峰值不超过 1。中间值按比例缩放分贝补偿量。之后再应用演唱力度。辅音激励、气声噪声和 MIDI 保持不变。无效音轨或超出 0–1 的数值在 Python 中触发 ValueError。未试听或验证主观响度、实际 DAW 和实时运行。

Machine-assisted translations · 機械翻訳補助 · Traducciones asistidas · 机器辅助翻译
