# Offline singing 0.2 · Pitch after note-off

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/coda.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/coda.md) [![Español](../../../../../images/nav/lang-es.svg)](coda.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/coda.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/coda.md)

[Español](#es)


[母音の立ち上がり / Vowel onset / Inicio de la vocal / 元音起音](onset.md)

[母音から先行子音へ / Vowel to leading s / Vocal a s / 元音到先行辅音](join.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Score](../../../../../../examples/sdk/offline-singing/coda.ostf) · [Host](../../../../../../examples/sdk/offline-singing/negotiate.py) · [Transport](../../../../../../sdk/python/src/ostf_sdk/_singing_transport.py) · [Python](../../../../../../examples/sdk/offline-singing/continuous.py) · [Node](../../../../../../examples/sdk/offline-singing/harmonic.mjs) · [Comparison](../../../../../../examples/sdk/offline-singing/check_coda.py) · [Index](README.md)

<a id="ja"></a>
## 日本語

音符の終了後も同じ母音が続くとき、`--hold-end-pitch` を指定すると、音符内の最後のサンプルの音高を母音の終わりまで保ちます。下図ではノートが終わる直前のフレーム59999の値を使います。60000で切り替わる step の値は使いません。後から始まる子音 s には引き継ぎません。スコアのノート、音素時刻、ピッチカーブは変更しません。

指定を省くと、この例ではノート終了後の補正が0セントに戻ります。指定した場合、対象の声部でエンジンが保持に対応していなければ合成前に停止します。音素自体の対応は別に検査します。Nodeの例では s は未対応で、通常は診断と無音、厳格モードでは合成を拒否します。

<a id="en"></a>
## English

Use `--hold-end-pitch` to keep the last in-note pitch while the same phone continues past note-off. Here the last in-note sample is frame 59999. A step at 60000 is outside the gate. A later s starts a separate event. Notes, phone times and curves remain intact.

Without the option these examples reset the offset to zero after note-off. Enabling it requires support on affected voices before rendering. IPA coverage is checked separately. The Node probe reports and silences s, or fails in strict mode.

<a id="es"></a>
## Español

Con `--hold-end-pitch`, si el mismo fonema continúa después de la nota, conserva la altura de la última muestra de la nota, aquí el fotograma 59999. El cambio escalonado en 60000 queda fuera. La s posterior empieza otro evento. Se conservan las notas, los tiempos y las curvas.

Sin la opción, estos ejemplos vuelven a cero cents al terminar la nota. Si el motor de una voz afectada no admite la opción, se cancela antes de sintetizar. La cobertura IPA se comprueba aparte. El ejemplo Node informa y silencia la s o la rechaza en modo estricto.

<a id="zh"></a>
## 简体中文

使用 `--hold-end-pitch` 时，若同一音素延续到音符结束后，则保持音符内最后一个采样的音高。本例使用第 59999 帧，忽略第 60000 帧的阶跃变化。后续的 s 是独立事件。原有音符、音素时刻和曲线保持不变。

默认情况下，示例引擎在音符结束后将偏移归零。启用该选项时，若相关声部的引擎不支持此功能，宿主会在合成前停止。IPA 支持单独检查。Node 示例会报告不支持的 s 并静音，严格模式下则拒绝合成。

### 48 kHz · song frames

```text
                 21000   24000           60000          72000    78000
lead note                [ MIDI 69       )
lead phones      [ s     )[ a            | a continued  )[ s     ) +480
lower note               [ MIDI 65       )
lower phones             [ a             | a continued  ) +960
```

| Measured at frames [63000, 67800) | Default | hold-last-frame/1 |
|---|---:|---:|
| Python extended · linear | 440.00 Hz | 466.16 Hz |
| Node harmonic · step | 349.23 Hz | 369.99 Hz |

### PowerShell · Python 3.11+ · Node.js

```powershell
$env:PYTHONPATH = "sdk/python/src"
$d = "examples/sdk/offline-singing"
python "$d/check_coda.py" coda-demo
python "$d/negotiate.py" --inspect --hold-end-pitch --strict --voice-ends --mix "$d/coda.ostf" preview python "$d/continuous.py" --singer extended
```

Use a new coda-demo directory. Compare default/mix.wav and held/mix.wav. The test routes the lower voice to Node. The inspection uses Python on both voices. The tail differs by 480 frames on the lower voice.

### Experimental process extension

- Capabilities advertise endPitchModes containing "hold-last-frame/1". The host requests endPitch = "hold-last-frame/1" only if a projected event crosses its assigned curved note's end strictly. The check is event.startFrame < note.endFrame < event.endFrame. The mode applies to all such events in that voice. No language or vowel classification is inferred.
- Evaluate the existing pitch curve at note.endFrame − 1 and retain that cents offset through event.endFrame exclusive. A new event does not inherit it. The option does not extend the gate, synthesize missing phones or prescribe the engine tail.
- The render reply must echo endPitch. A missing or different acknowledgement invalidates the buffer. Inspection and per-voice reports expose the selected mode. Capabilities and mode enter the request digest, so previous renders with different settings require fresh synthesis. Existing engines remain usable without the option. No OSTF score change.

2声の音高と子音の区間を検証。発音の自然さ、多言語全般、実時間動作は未評価です。

Two voices checked for pitch and consonant timing. Naturalness, general multilingual accuracy and real-time operation remain untested.

Se verificaron la altura y la duración de las consonantes en dos voces. No se evaluaron naturalidad, precisión multilingüe general ni tiempo real.

已核对两个声部的音高及辅音时序。未评估自然度、通用多语言准确度或实时性能。
