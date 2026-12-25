# /me/ · /mo/ · offline-singing/0.2 · --high-mid-recovery

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/high-mid-recovery.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/high-mid-recovery.md) [![Español](../../../../../images/nav/lang-es.svg)](high-mid-recovery.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/high-mid-recovery.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/high-mid-recovery.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_high_mid_recovery.py) · [Slide peaks](held-slide-crest.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python -B -X utf8 examples/sdk/offline-singing/check_high_mid_recovery.py recovery
~~~

~~~text
48 kHz     MIDI 66 → 79 (875 ms) → 66       120 → 60 BPM
high note  |0–50 ms|              |300–750 ms|       |
RMS deficit (body minus onset), dB
                 /me/             /mo/
                 off → on         off → on
compact          3.69 → 1.63      4.82 → 2.01
extended         4.46 → 1.76      3.57 → 1.33
~~~

## ja

参照CLIの `--held-slide-crest` に `--high-mid-recovery` を追加すると、高音の /e/ と /o/ で直前の強い音による音量抑制が早く解けます。発振周波数と第1フォルマントに応じて音量検出のリリース時定数を65 msから最短20 msにします。ピッチカーブ付きの音符は除外します。エンジンIDが変わるため再合成してください。

Windows x64、CPython 3.12.14。「め」「も」の2音色で発振音程が一致し、持続部の音量変化は0.49 dB未満でした。途中再開8区間のPCMと状態が一致。合成リクエストを250 msと500 msで分割する試験と、＋20セントを指定する試験でもPCMの一致を確認しました。`recovery/e/compare.html` と `recovery/o/compare.html` で音量を揃えて比較できます。聴感、実DAW、リアルタイムは未評価です。

## en

Add `--high-mid-recovery` to `--held-slide-crest` in the reference CLI. For high /e/ and /o/, the level detector releases sooner after a loud sound. Its time constant falls from 65 ms to as little as 20 ms with oscillator frequency and first formant. Notes with pitch curves are excluded. Render again for the new engine ID.

Windows x64, CPython 3.12.14. Two profiles, Japanese /me/ and /mo/. Oscillator pitch stayed identical and body levels changed by under 0.49 dB. Eight resumes matched PCM and state. Renderer-only splits at 250 or 500 ms matched unsplit audio. A +20 cent curve preserved legacy PCM. Level-matched pairs in `recovery/e/compare.html` and `recovery/o/compare.html`. Listening, DAW and real-time use untested.

## es

Añada `--high-mid-recovery` a `--held-slide-crest` en la CLI de referencia. En /e/ y /o/ agudas, el detector de nivel se recupera antes tras un sonido fuerte. Su constante de tiempo baja de 65 ms hasta 20 ms según la frecuencia del oscilador y el primer formante. Se excluyen notas con curvas de tono. Vuelva a sintetizar con el nuevo identificador del motor.

Windows x64, CPython 3.12.14. Dos perfiles, /me/ y /mo/ en japonés. Frecuencia idéntica y variación del cuerpo inferior a 0,49 dB. Ocho reanudaciones idénticas en PCM y estado. Las divisiones a 250 y 500 ms en el motor conservaron el PCM, al igual que la curva de +20 cents frente al modo anterior. Pares nivelados en `recovery/e/compare.html` y `recovery/o/compare.html`. Sin evaluación auditiva, DAW ni tiempo real.

## zh

在参考命令行中为 `--held-slide-crest` 添加 `--high-mid-recovery`。高音 /e/ 和 /o/ 在强音之后更快恢复电平。根据振荡器频率和第一共振峰，电平检测器的释放时间常数由65毫秒降至最短20毫秒。排除已有音高曲线的音符。引擎标识改变后需重新合成。

Windows x64、CPython 3.12.14。两种音色演唱日语 /me/ 和 /mo/。振荡器频率一致，持续段电平变化小于0.49 dB。8次恢复的PCM和状态一致。渲染器中在250或500毫秒处分割后PCM一致，指定+20音分曲线时与旧模式一致。可在 `recovery/e/compare.html` 和 `recovery/o/compare.html` 比较音量匹配的样本。听感、DAW和实时运行尚未验证。
