# Sirena · offline-singing/0.2 · --nucleus-vibrato

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/nucleus-vibrato.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/nucleus-vibrato.md) [![Español](../../../../../images/nav/lang-es.svg)](nucleus-vibrato.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/nucleus-vibrato.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/nucleus-vibrato.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Onset](tap-fall.md) · [Test](../../../../../../examples/sdk/offline-singing/check_nucleus_vibrato.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python -B -X utf8 examples/sdk/offline-singing/check_upper_rest_e.py original
python -B -X utf8 examples/sdk/offline-singing/check_fast_si.py original sirena
python -B -X utf8 examples/sdk/offline-singing/check_short_si.py sirena short-si
python -B -X utf8 examples/sdk/offline-singing/check_wide_tap_slide.py short-si fall
python -B -X utf8 examples/sdk/offline-singing/check_nucleus_vibrato.py fall nucleus
~~~

~~~text
/i/ at 48 kHz    400 ms      500 ms          600 ms    note end
depth               0%   →     50%       →    100%       |
lead PCM pitch range in cents, relative to MIDI 65
BPM      frames    --vibrato        + --nucleus-vibrato
90.01    28797     −0.06…+0.10       −17.68…+20.34
90       28800    −17.68…+20.35      −17.68…+20.35
~~~

## ja

参照CLIで `--vibrato` に `--nucleus-vibrato` を加えると、音符内で先に終わる母音の長さに応じてビブラートが深くなります。ピッチカーブのある音符は対象外です。`--vibrato-join` とは併用できません。エンジンIDが変わるため再合成します。

Windows x64、CPython 3.12.14。日西混在の二声の発音試験で /i/ を15 ms間隔で測定しました。3サンプルの長さの差で同じ測定時刻の音程差は最大0.015セント未満。600 msでは従来の両声部のPCMと一致。12区間、下声に−20セントを指定した部分編集も通し合成と一致しました。`nucleus/focus/compare.html` は音量を揃えた比較用です。聴感、実DAW、リアルタイムは未評価です。

## en

Add `--nucleus-vibrato` to `--vibrato` in the reference CLI for a duration ramp on vowels ending inside a note. Authored pitch curves are excluded. Incompatible with `--vibrato-join`. Render again for the new engine ID.

Windows x64, CPython 3.12.14. Japanese/Spanish duet phonetic test, /i/ sampled every 15 ms. A three-frame duration change gave less than 0.015 cent difference at matching probes. Both 600 ms stems matched legacy PCM. Twelve excerpts and a partial −20 cent lower edit matched full renders. Level-matched pairs in `nucleus/focus/compare.html`. Listening, DAW and real-time use untested.

## es

Añada `--nucleus-vibrato` a `--vibrato` en la CLI de referencia para graduar la profundidad según la duración de las vocales que terminan antes del final de la nota. Se excluyen las curvas escritas. Incompatible con `--vibrato-join`. Vuelva a sintetizar con el nuevo identificador del motor.

Windows x64, CPython 3.12.14. Prueba fonética en japonés y español, /i/ cada 15 ms. Tres muestras de diferencia dieron menos de 0,015 cents en instantes comunes. A 600 ms se conservaron ambas pistas PCM. Doce fragmentos y una edición parcial de −20 cents en la voz grave coincidieron con la síntesis completa. Pares nivelados en `nucleus/focus/compare.html`. Sin evaluación auditiva, DAW ni tiempo real.

## zh

在参考命令行中为 `--vibrato` 添加 `--nucleus-vibrato`，对早于音符结束的元音按持续时间渐增颤音深度。排除已有音高曲线的音符。不能与 `--vibrato-join` 同用。引擎标识改变后请重新合成。

Windows x64、CPython 3.12.14。日语和西班牙语二声部发音测试中每15毫秒测量 /i/。时长相差3帧时，相同时刻的音高差小于0.015音分。600毫秒时两条音轨与原PCM一致。12个片段和低声部−20音分的局部编辑与完整合成一致。`nucleus/focus/compare.html` 提供音量匹配的样本。尚未验证听感、DAW或实时运行。
