# offline-singing/0.2 · support_si.py

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/support-si.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/support-si.md) [![Español](../../../../../images/nav/lang-es.svg)](support-si.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/support-si.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/support-si.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Monitor](../../../../../../examples/sdk/offline-singing/support_si.py) · [Verification](../../../../../../examples/sdk/offline-singing/check_support_si.py) · [Score](../../../../../../examples/sdk/offline-singing/register_si.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/register_si.py" short
python -B -X utf8 "$d/support_si.py" short
python -B -X utf8 "$d/check_support_si.py" short
python -B -X utf8 "$d/check_register_si.py" short
~~~

~~~text
Windows x64 · CPython 3.12.14 · Python SDK 1.1.27 · 48000 Hz mono s16
short/{original,reverse}/prior.wav → lifted.wav    RMS 2048 ±0.1
monitor.wav → supported.wav    [28800,191280)    support.json
2 assignments × 2 stems · /i/ RMS vs preceding vowel [−60,−10) ms before /s/
MIDI 69   −7.467…−4.658 dB → −5.923…−4.386 dB
MIDI 81   −15.154…−13.351 dB → −7.679…−7.267 dB
max |pitch error| after gain     +15 ms 0.61 cents    center 0.04 cents
~~~

## ja

[強弱と音程](intent-si.md#ja)

[短い音符の例](register-si.md#ja)で、同じフォルダーの prior.wav と lifted.wav を比較します。連続する母音と /si/ のうち、MIDI 64を超え、直前の母音より4 dB以上弱い /i/ を試聴用ミックスで補います。差のうち4 dBを超えた分の最大70%を補い、上限は9 dBです。最初の5 msは保持し、10 msで上げ、最後の8 msで戻します。休符越し、対象ノートにピッチカーブがある場合、50 ms未満の母音は見送ります。

表は声部単独の測定です。8か所で中央の音程が一致し、入力振幅を60%にした比較でも強弱の順序を保持しました。強弱の差は縮みます。意図した弱音かどうかは自動判別できません。差分と全体の出力は一致しました。共通コードを使う参照実装2本での検証です。聴感、各言語の明瞭度、他社製品、実機DAW、リアルタイム動作は未評価です。

## en

[Dynamics](intent-si.md#en)

Compare prior.wav and lifted.wav within each [short note assignment](register-si.md#en). This optional monitor supports contiguous vowel–/si/ sequences above MIDI 64. Recover up to 70% of the deficit beyond 4 dB, capped at 9 dB. Leave the first 5 ms intact, rise over 10 ms and return over the last 8 ms. Skip gaps, target notes with pitch curves and vowels shorter than 50 ms.

The table measures individual stems. All eight center pitches matched. Scaling the input to 60% preserved level ordering, with less contrast. The monitor cannot identify intentional softness. Partial and full outputs matched. Two reference processes share code. Listening, language intelligibility, third-party products, DAWs and real-time operation remain untested.

## es

[Dinámica](intent-si.md#es)

Compare prior.wav y lifted.wav en cada [asignación](register-si.md#es). La mezcla opcional refuerza /i/ tras vocal y /s/ contiguas por encima de MIDI 64. Recupera hasta el 70% del déficit que excede 4 dB, con tope de 9 dB. Conserva los primeros 5 ms, sube en 10 ms y vuelve en los últimos 8 ms. Omite pausas, notas de destino con curva de tono y vocales menores de 50 ms.

La tabla mide voces individuales. Coincidió el tono central en ocho casos. Al reducir la amplitud al 60% se conservó el orden de niveles con menor contraste. No se distingue la suavidad intencional. Coincidieron las salidas parcial y completa. Los procesos comparten código. Sin evaluar escucha, inteligibilidad por idioma, terceros, DAW ni tiempo real.

## zh

[力度与音高](intent-si.md#zh)

在每种[短音符分配](register-si.md#zh)中比较 prior.wav 和 lifted.wav。可选监听混音对连续元音及 /si/ 中高于 MIDI 64 的 /i/ 进行补偿。超过4 dB的差额最多补偿70%，上限9 dB。保留前5毫秒，用10毫秒渐增，最后8毫秒回落。跳过休止、目标音符带音高曲线及不足50毫秒的元音。

表中数据按单声部测量。8处中点音高均一致。输入振幅降至60%后仍保持强弱顺序，但对比减小。无法自动识别有意的弱唱。局部与完整输出一致。两个参考进程共享部分代码。尚未评估听感、各语言清晰度、第三方产品、真实 DAW 和实时运行。
