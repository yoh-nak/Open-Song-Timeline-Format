# PCM window · 24 kHz

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/singing/window.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/singing/window.md) [![Español](../../../../../images/nav/lang-es.svg)](window.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/singing/window.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/singing/window.md)

[Español](#es)


[Automatic selection](refresh.md) · [自動判定](refresh.md#ja) · [Selección automática](refresh.md#es) · [自动选择](refresh.md#zh)

[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [CLI](../../../../../../examples/sdk/singing/preview.py) · [Test](../../../../../../examples/sdk/singing/check_window.py)

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -X utf8 examples/sdk/singing/check_window.py build/window24
python -X utf8 examples/sdk/singing/preview.py build/take-window --score build/window24/edited.ostf --tracks lead --independent-attacks --vibrato lead 5.5 20 --dynamics lead 3 6 --breath lead 170 0.7 --frames 52500 7500
```

```text
                52500        60000                     120000
base.wav   ──────┤     ɡo     ├────────────────────────────┤
warm.wav         └──── ko ────┘
patched.wav ─────┤     ko     ├────────────────────────────┤
                 2.1875 s     2.5000 s                  5 s
```

```json
{"rate":24000,"frames":120000,"pcmWindow":{"startFrame":52500,"frameCount":7500}}
```

Windows x64 · CPython 3.12.14 · mono PCM16 · 3 tracks · 7 windows × 2 phase modes · 1 edit × 7500 frames

## en

Use `--frames START COUNT` for a nonempty interval within the song, in integer frames. The CLI rejects invalid bounds before writing. The first WAV sample is at START, the end is exclusive. plan.json keeps the full song length and adds pcmWindow. Source and MIDI remain full length. Omit the option for full audio.

The check replaces one pronunciation in a fixed gate. Insert decoded warm.wav samples at startFrame in base.wav to reproduce patched.wav. Compare original.wav and edited.wav by ear only, as each has its own level adjustment. Use identical settings and include every affected interval. Legacy phase can depend on earlier notes. Independent attacks replay from the connected onset. Neither mode discovers the invalidated range after an edit. [Step tempos](tempo.md#en), up to 60 s, no DAW, listening or realtime test.

## ja

`--frames START COUNT` は曲頭からの開始位置と長さを整数フレームで指定します。空区間や曲外の指定は書き込み前に拒否します。WAVの先頭を START に配置し、終端は含めません。plan.json は全曲の長さを残して pcmWindow を加えます。スコアとMIDIは全曲分です。省略時は全曲を合成します。

検査では音符の位置を固定し、発音だけを変更します。base.wav の startFrame 位置から warm.wav のPCMに置き換えると patched.wav と一致します。original.wav と edited.wav は個別に音量を揃えた試聴用です。合成条件を揃え、変更の影響範囲をすべて指定してください。従来の位相は前の音にも依存し、独立した歌い出しを指定した場合は連結音の先頭から状態を再現します。編集による影響範囲の自動判定はありません。[テンポ変更対応](tempo.md#ja)・60秒以内です。実DAW、聴感、リアルタイムは未検証です。

## es

`--frames START COUNT` indica el inicio y la longitud en cuadros enteros. Se rechazan intervalos vacíos o fuera de la canción antes de escribir. La primera muestra se coloca en START y se excluye el final. plan.json conserva la longitud total y añade pcmWindow. El archivo original y MIDI siguen completos. Sin la opción se sintetiza todo.

La prueba cambia una pronunciación sin mover notas. Sustituya las muestras de base.wav desde startFrame por el PCM de warm.wav para obtener patched.wav. original.wav y edited.wav solo sirven para escuchar a niveles igualados. Mantenga los mismos ajustes e incluya todo el intervalo afectado. La fase puede depender de notas anteriores. Los ataques independientes reconstruyen desde el inicio ligado. No se determina automáticamente el alcance de una edición. [Tempo escalonado](tempo.md#es), hasta 60 s. Sin pruebas auditivas, de DAW ni en tiempo real.

## zh

`--frames START COUNT` 以整数帧指定起点和长度。空区间或越界会在写入前被拒绝。WAV 首样本位于 START，终点不包含在内。plan.json 保留全曲长度并增加 pcmWindow。原始文件和 MIDI 仍为全曲。省略参数则合成全曲。

测试仅修改固定音符的发音。将 warm.wav 解码后的 PCM 从 base.wav 的 startFrame 处替换即可得到 patched.wav。original.wav 和 edited.wav 分别调整过音量，仅供试听。请保持设置一致并覆盖所有受影响区间。原有相位可能依赖前面的音符。独立起音模式从连音起点重建状态。不会自动确定受影响区间。[支持阶梯式变速](tempo.md#zh)，最长60秒。未验证实际 DAW、听感和实时性能。

Machine-assisted translations · 機械翻訳補助 · Traducciones asistidas · 机器辅助翻译
