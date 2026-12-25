# note-cents/1 · --final-rest-pitch

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/rest-pitch.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/rest-pitch.md) [![Español](../../../../../images/nav/lang-es.svg)](rest-pitch.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/rest-pitch.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/rest-pitch.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Host](../../../../../../examples/sdk/offline-singing/reuse.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/phoneme-window/check_rest_pitch.py) · [Host vibrato](host-vibrato.md) · [Restart](rest-resize.md)

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

Windows x64 · CPython 3.12.14 · Node.js 24.19.0 · offline-mix/2 · 48 kHz mono s16le · extended + compact-wide

```powershell
$env:PYTHONPATH = "sdk/python/src;examples/sdk/offline-singing"
python -B -X utf8 examples/sdk/phoneme-window/check_rest_pitch.py build/rest-pitch-demo
```

```text
--shared-boundary-resume --rest-boundary-resume --final-rest-resize --final-rest-pitch
finalRestPitch = "note-cents/1"
ɛ  at = 3840 + t (clip ticks)    frame = 204000 + 50t (this fixture only)
linear  -80 ──╱ +80 ──╲ 0      step  +60 ──┐ -60 ──┌ 0
```

| MIDI | Interpolation | t (ticks) | Target (cent) | PCM estimate (cent) |
|---|---|---|---|---|
| 64 | linear | 120, 330, 420, 510, 720, 960 | −80, −40, 0, 40, 80, 40 | −79.99, −40.84, −1.05, 39.28, 80.00, 40.46 |
| 57 | step | 160, 460, 660 | 60, −60, 0 | 60.12, −59.98, −0.05 |

## en

Run in a new directory. The reference engine opts into resizing a detached final vowel with one linear or step curve within the note, ±100 cents. Both clip ticks and project frames must increase. Other curves stay fixed. Unsupported edits use normal planning. Edit and undo matched full PCM and checkpoints, including independent Node mix reconstruction. Local period estimates use 50 ms windows near the score pitch. Compare flat.wav and linear.wav at MIDI 64 with matched RMS over 1.135 s. No listening, commercial DAW, speed or realtime verification.

## ja

新しい出力先で実行します。参照エンジンでこの機能を有効にすると、休符後の最終母音に直線または段階補間のカーブを1本指定して長さを変更できます。音符内の±100セントに限定し、クリップ内のtickとプロジェクト上のフレームがともに増加することを確認します。他の音のカーブは固定です。条件外では通常の判定に戻ります。編集と取り消しで全体合成のPCM・再開状態と一致し、独立したNode.js側でもミックスを復元できました。音程は50 msの窓で指定音程付近の周期から推定しました。flat.wavとlinear.wavはMIDI 64で1.135秒間の実効値を合わせた比較用音声です。試聴、商用DAW、速度、リアルタイム処理は未検証です。

## es

Use una carpeta nueva. El motor de referencia admite una curva lineal o escalonada de ±100 cents dentro de la vocal final aislada al cambiar su duración. Los ticks del clip y los fotogramas de audio del proyecto deben aumentar. Las demás curvas no cambian. Fuera de estos límites se usa el plan habitual. Edición y reversión coinciden con el PCM y los estados completos. Node reconstruyó la mezcla. Se estimó el periodo cerca de la nota en ventanas de 50 ms. Compare flat.wav y linear.wav en MIDI 64 con RMS igualado durante 1,135 s. Sin pruebas auditivas, de DAW comercial, velocidad ni tiempo real.

## zh

请使用新目录。参考引擎可在改变休止后末元音长度时使用一条音符内的线性或阶梯曲线，范围为 ±100 音分。片段内的 tick 和项目帧都必须递增，其他曲线保持不变。超出范围时沿用常规判断。编辑及撤销的 PCM 和状态与完整合成一致，Node 独立恢复混音。用 50 ms 窗口在目标音高附近估计周期。flat.wav 和 linear.wav 使用 MIDI 64，按 1.135 秒的 RMS 匹配电平。未做听评、商用 DAW、速度或实时测试。
