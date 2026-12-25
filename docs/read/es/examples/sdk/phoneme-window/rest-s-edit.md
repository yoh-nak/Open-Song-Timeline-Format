# /se/ · rest-edge/1 · offline-singing/0.2

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/rest-s-edit.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/rest-s-edit.md) [![Español](../../../../../images/nav/lang-es.svg)](rest-s-edit.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/rest-s-edit.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/rest-s-edit.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Test](../../../../../../examples/sdk/phoneme-window/check_rest_s_edit.py) · [--rest-s-air-clock](rest-s-clock.md) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [--rest-s-phase](rest-s-phase.md) · [Frames](frame-boundaries.md)

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

Windows x64 · CPython 3.12.14 · 48 kHz mono s16le · 960 PPQ · 120 → 60 BPM

```powershell
$env:PYTHONPATH = "sdk/python/src;examples/sdk/offline-singing"
python -B -X utf8 examples/sdk/phoneme-window/check_rest_s_edit.py build/rest-s-edit-demo
```

```text
moves = dict(sourceSha256=sha256(raw).hexdigest(), rateHz=48000, startFrame=12000,
             moves=[dict(voiceId="voice.lead", eventId="s.lead.2",
                         fromFrame=76000, toFrame=76200)])
reports, audit = bounce(raw, dest, start_frame=12000, reuse=prior, frame_moves=moves, **options)
```

| /s/ 1…13 ms · MIDI 52, 60, 72 · extended + compact-wide | n | mean absolute Δ dB off | on |
|---|---:|---:|---:|
| /se/ | 72 | 1.142 | 0.342 |
| /so/ | 72 | 1.361 | 0.299 |
| /su/ | 72 | 1.198 | 0.204 |

## en

Use a new folder. The table measures isolated changes in the first 6 ms relative to 40–100 ms per 1 ms edit. The full /se/ test moves only the lead consonant after a gap. Its length changes from 500 to 300 frames, with the vowel fixed at 76500. With --rest-s-phase and --rest-boundary-resume, edit and undo resumed at 24000 and verified 17808 overlap frames. Both matched independent full renders including checkpoints and mix. The lower voice kept its audio and state with updated source and request IDs. Preview RMS 2000. No commercial DAW, listening or realtime tests.

## ja

新しい出力先を使います。表は子音長を1ミリ秒変えたとき、母音の40～100ミリ秒に対する最初の6ミリ秒の相対レベルがどれだけ変わるかを単独試験で測ったものです。フレーズの試験では休符後の「se」で主声部の子音だけを500フレームから300フレームに短縮し、母音開始は76500に固定しました。--rest-s-phase と --rest-boundary-resume を併用し、編集と取り消しの両方で24000から再開して17808フレームを照合しました。再開用状態とミックスを含めて全体合成と一致しました。下声部は波形と状態を再利用し、入力ハッシュと要求IDを更新しました。試聴用はRMS 2000です。市販DAW、聴感、実時間動作は未検証です。

## es

Use una carpeta nueva. La tabla mide cuánto cambia el nivel de los primeros 6 ms respecto a 40–100 ms al variar /s/ en 1 ms. En la frase /se/ solo se acortó la consonante principal de 500 a 300 muestras tras la pausa. La vocal empieza en 76500. Con --rest-s-phase y --rest-boundary-resume se reanudó en 24000 y se verificaron 17808 muestras de solapamiento al editar y deshacer. Estados y mezcla coincidieron con la síntesis completa. La voz inferior conservó audio y estados con identificadores actualizados. Copias RMS 2000. Sin pruebas de DAW comercial, escucha ni tiempo real.

## zh

使用新目录。表中测量 /s/ 每变化 1 毫秒时，元音前 6 毫秒相对 40–100 毫秒的电平变化。完整 /se/ 乐句仅将休止后主声部的辅音从 500 帧缩短至 300 帧，元音起点固定为 76500。启用 --rest-s-phase 和 --rest-boundary-resume 后，编辑与撤销均从 24000 帧恢复，核对 17808 帧重叠区。状态和混音与完整合成一致。低声部复用波形和状态，更新输入摘要和请求标识。试听副本 RMS 2000。未验证商业 DAW、听感或实时运行。
