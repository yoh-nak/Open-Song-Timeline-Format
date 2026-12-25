# offline-singing/0.2 · parallel_vowels.py --connected-s

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/connected-s.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/connected-s.md) [![Español](../../../../../images/nav/lang-es.svg)](connected-s.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/connected-s.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/connected-s.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/parallel_vowels.py) · [Score and host](../../../../../../examples/sdk/offline-singing/connected_si.py) · [Input](../../../../../../examples/sdk/offline-singing/mixed.ostf)
[Render](../../../../../../examples/sdk/offline-singing/check_connected_si.py) · [Controls and duet](../../../../../../examples/sdk/offline-singing/check_connected_controls.py) · [Context](../../../../../../examples/sdk/offline-singing/check_connected_context.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/check_connected_si.py" phrase
python -B -X utf8 "$d/check_connected_controls.py" phrase
python -B -X utf8 "$d/check_connected_context.py" phrase
~~~

~~~text
Windows x64 · CPython 3.12.14 · Python SDK 1.1.27 · 48 kHz s16 mono
python parallel_vowels.py --singer compact|extended --connected-s
formants-{compact,extended}-parallel-connected-s/1   connectedS=true
phrase/connected.ostf   PPQ 960   100 → 80 BPM   start 28800   resume 136800
phrase/{compact,extended}/{prior,connected}[-duet].wav   162480 frames   RMS 2048 ± 0.1
text             あ  sí   え  sí   い  sí   お  sí   う  sí
lead MIDI        50  48   53  48   51  48   46  48   45  48
/i/ elapsed ms      300      900     1500     2250     3000
Max adjacent 10 ms RMS drop around /s/ (dB)    phase-si → connected-s
lead compact    5.95→5.02  8.49→4.30  11.05→4.68   9.82→4.62  9.71→8.92
lead extended   7.00→5.05  8.28→4.20  11.38→4.89  10.64→4.64  9.62→8.85
duet compact    2.68→2.92  3.81→3.12   2.22→2.38   4.37→4.35  2.61→2.68
duet extended   2.80→2.71  4.40→3.90   2.57→2.77   4.21→4.17  2.53→2.68
Lead /i/ first 4 ms RMS SD in dB over five entries
                 cycle-si   phase-si   connected-s
compact             2.396      1.744         1.744
extended            2.473      1.829         1.829
~~~

## ja

[2声のミックス](connected-mix.md#ja)

[従来の処理](phase-si.md#ja)に、/s/ 直前の母音末尾40 msを最大7 dB弱める選択肢を追加しました。末尾1 msと子音を保持します。日本語の母音とスペイン語の sí を交互に歌う練習用スコアで、低声部は母音のみ。compactは指定の対応表で /ɯ/ を /u/ に置き換えます。位相は操作していません。表は子音前40 msから開始後10 msまでの最大低下幅です。主旋律は全10箇所で低下幅が減り、2声では5箇所で増えました。音程編集の部分合成と全合成が一致し、下声は再利用。休符10 ms、母音50 ms、子音12 msの単体試験では従来と一致。聴感、言語別の明瞭度、実機DAW、リアルタイム動作は未検証です。

## en

[Duet mix](connected-mix.md#en)

The [prior mode](phase-si.md#en) gains an optional taper of up to 7 dB in the last 40 ms before /s/. The final millisecond and consonant stay intact. The exercise alternates Japanese vowels with Spanish sí, with vowels alone below. The supplied mapping converts /ɯ/ to /u/ for compact. Phase follows the phrase. Maximum drop from 40 ms before to 10 ms after /s/ onset decreased at all ten lead entries but increased in five duet cases. Pitch edits matched full renders with backing reused. Isolated controls with a 10 ms gap, 50 ms vowel or 12 ms consonant were unchanged. Listening, language intelligibility, actual DAWs and real time remain untested.

## es

[Mezcla del dúo](connected-mix.md#es)

El [modo anterior](phase-si.md#es) admite una atenuación opcional de hasta 7 dB durante los últimos 40 ms antes de /s/. Conserva el último milisegundo y la consonante. El ejercicio alterna vocales japonesas y sí en español, con solo vocales en la voz grave. La tabla de compact sustituye /ɯ/ por /u/. La fase sigue la frase. La caída máxima desde 40 ms antes hasta 10 ms después del inicio de /s/ disminuyó en las diez entradas principales y aumentó en cinco mezclas. Las ediciones de tono coincidieron con la síntesis completa reutilizando la voz grave. Sin cambios con pausa de 10 ms, vocal de 50 ms o consonante de 12 ms en pruebas aisladas. Sin evaluar escucha, inteligibilidad por idioma, DAW real ni tiempo real.

## zh

[二重唱混音](connected-mix.md#zh)

在[原模式](phase-si.md#zh)上可选地将 /s/ 前40毫秒内的元音最多衰减7 dB，保留最后1毫秒和辅音。练习交替使用日语元音与西班牙语 sí，低声部只唱元音。compact按映射表将 /ɯ/ 转为 /u/。相位自然延续。从 /s/ 开始前40毫秒至开始后10毫秒，主旋律十处的最大降幅均减小，二重唱混音中有五处增大。音高编辑复用低声部，与完整合成一致。单独测试中，10毫秒休止、50毫秒元音或12毫秒辅音的结果不变。尚未验证听感、各语言清晰度、真实DAW和实时运行。
