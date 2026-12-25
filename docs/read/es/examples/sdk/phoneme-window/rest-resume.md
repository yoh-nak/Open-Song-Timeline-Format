# rest-edge/1 · offline-singing/0.2

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/rest-resume.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/rest-resume.md) [![Español](../../../../../images/nav/lang-es.svg)](rest-resume.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/rest-resume.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/rest-resume.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Test](../../../../../../examples/sdk/phoneme-window/check_rest_resume.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Host](../../../../../../sdk/python/src/ostf_sdk/_singing_checkpoints.py) · [Frames](frame-pickups.md) · [Shared edges](joint-edit.md)

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -B -X utf8 examples/sdk/phoneme-window/check_rest_resume.py build/rest-demo
```

Windows x64 · CPython 3.12.14 · alto.demo · 48 kHz mono s16le · PCM [12000, 220980)

| Case | Rest [start, end) in project frames | Silent frames | First PCM change | Resume | Verified overlap (frames) |
|---|---|---:|---:|---:|---:|
| base | [66000, 70500) | 4500 | — | — | — |
| short | [66000, 67200) | 1200 | 60273 | 21000 | 792 |
| release | [61500, 70500) | 9000 | 48165 | 21000 | 792 |
| both + /s i/ → /s a/ | [61500, 66000) | 4500 | 48165 | 21000 | 792 |
| late | [171300, 172500) | 1200 | 124668 | 76500 | 21792 |

## en

Use a new output directory. Add `--rest-boundary-resume` to the bounded `--shared-boundary-resume` example only if the engine can restart before the preceding phone including lookahead. A shorter pause can change the preceding vowel. The host requires a positive internal gap in ticks and frames before and after editing. With the older policy, closed rests or changed outer edges, render the affected voice in full. Reject a mismatched overlap. The table shows separate lead edits. Fresh and resumed PCM, mix and restart state matched. The late edit reused 64,500 frames before restart. No listening, speed, DAW or realtime evaluation.

## ja

出力先には新しいディレクトリを指定します。休符を縮めると直前の母音も変わります。先読み分を含めて直前の音素より前から再開できる場合に限り、先読み上限を設定した `--shared-boundary-resume` の例に `--rest-boundary-resume` を追加します。編集前後とも内部の休符がティックとフレームの両方で正の長さを持つことが条件です。旧方式、休符の消失、声部の外端変更では対象声部を全体合成し、重複部分の不一致はエラーにします。表の各編集で主声部の波形、ミックス、再開状態が全体合成と一致しました。後半の編集では再開位置までの64,500フレームを再利用しました。試聴、速度、実機DAW、リアルタイム動作は未評価です。

## es

Use un directorio nuevo. Una pausa más corta puede cambiar la vocal anterior. Añada `--rest-boundary-resume` al ejemplo `--shared-boundary-resume` con anticipación limitada solo si el motor puede reiniciarse antes del fonema anterior con ese margen. La pausa interna debe seguir siendo positiva en ticks y fotogramas de audio. Con la política anterior, una pausa eliminada o extremos externos modificados, se regenera la voz afectada completa. Se rechaza un solapamiento distinto. En cada edición el PCM, la mezcla y el estado coincidieron con la síntesis completa. La edición tardía reutilizó 64 500 fotogramas previos. Sin pruebas de escucha, velocidad, DAW ni tiempo real.

## zh

请使用新的输出目录。缩短停顿会影响前一个元音。仅当引擎能从前一个音素之前留足前瞻量的位置恢复时，才在限定前瞻量的 `--shared-boundary-resume` 示例中添加 `--rest-boundary-resume`。编辑前后的内部停顿以 tick 和音频帧计都须为正。旧策略、停顿消失或声部外端变化时，完整合成受影响声部。重叠部分不一致则报错。表中各次编辑的主声部 PCM、混音和恢复状态均与完整合成一致。后段编辑复用了恢复点前的 64,500 帧。未评估听感、速度、实际 DAW 或实时运行。
