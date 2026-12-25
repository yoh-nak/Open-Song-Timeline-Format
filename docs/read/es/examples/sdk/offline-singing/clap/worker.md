# OSTFPCM1 · offline voice worker

[![English](../../../../../../images/nav/lang-en.svg)](../../../../../en/examples/sdk/offline-singing/clap/worker.md) [![日本語](../../../../../../images/nav/lang-ja.svg)](../../../../../ja/examples/sdk/offline-singing/clap/worker.md) [![Español](../../../../../../images/nav/lang-es.svg)](worker.md) [![简体中文](../../../../../../images/nav/lang-zh.svg)](../../../../../zh/examples/sdk/offline-singing/clap/worker.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../../examples/sdk/offline-singing/clap/worker.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [--nasal-links](../sea-links.md) · [CLI](../../../../../../../examples/sdk/offline-singing/clap/render_voice.py) · [Test](../../../../../../../examples/sdk/offline-singing/clap/check_worker.py) · [Score](../../../../../../../examples/sdk/offline-singing/mixed.ostf) · [Bank](../../../../../../../examples/sdk/offline-singing/alto.formants.json) · [CLAP](README.md)

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

```powershell
cd examples/sdk/offline-singing
python -I -B -X utf8 clap/render_voice.py --score mixed.ostf --voice voice.lead --singer extended --output lead.ostfpcm
python -I -B -X utf8 clap/render_voice.py --score mixed.ostf --voice voice.lower --bank alto.formants.json --bank-sha256 9275b52f22885dc53b7fe26a5848003f8ccfdb1a2401e81a26036a2ebd646ad1 --output lower.ostfpcm
python -I -B -X utf8 clap/render_voice.py --score mixed.ostf --voice voice.lead --singer extended --start 87001 --frames 8191 --output region.ostfpcm
python -B clap/check_worker.py
```

## en

Use both `--start` and `--frames` or omit both for the complete stem. At 48 kHz the example selects absolute song frames [87001, 95192) within [21000, 252480). Keep the header origin 87001 even when the first samples are silent. The worker renders the score before slicing, so this reduces transfer size only. Empty or out-of-bounds intervals fail without creating a file.

A plug-in can take the current score as clipboard text on explicit paste. Snapshot the UTF-8 JSON to a private temporary file for --score and delete it after the worker exits. Never read commands or executable paths from the clipboard. Reissue the job after edits. Changing only display text leaves the supplied phones intact.

Launch from a background job with a trusted interpreter and SDK checkout. Select one lyrics.voices[].id and extended, compact-wide or a local formant bank pinned by SHA-256. The worker routes the whole score through one profile and exports only the requested voice. Other unsupported voices can therefore block the job. Use timed IPA or the supported X-SAMPA subset. No automatic reading. Limit input to 1 MiB and choose a new output path. On nonzero exit discard the result and report stderr. Validate size and generation before replacing the previous stem.

Read little-endian <8sIIQ> (OSTFPCM1, 48000, frame count 1–2880000, absolute start frame), then exactly count × 2 bytes of signed mono s16le. Play at song time, with silence outside the interval. Re-render after tempo, score or singer changes. Save source and dependencies separately. Windows x64 CPython measured two voices, two profiles, one pinned bank, missing voice and wrong digest rejection. Both stems start at 21000 and span 231480 frames. Only the lead has audio in the first 3000 frames. No live synthesis or commercial DAW test.

## ja

区間を書き出すには `--start` と `--frames` を両方指定します。両方を省くと声部全体です。例では曲頭を0とする48 kHzの範囲 [21000, 252480) から [87001, 95192) を取り出します。先頭が無音でもヘッダーの開始位置87001を維持してください。全体を合成してから切り出すため、軽減できるのは転送量です。空区間や範囲外の指定はファイルを作らずに拒否します。

プラグインから渡す場合は、利用者が貼り付けたスコア全文を UTF-8 の一時ファイルに保存し、--score で指定します。実行コマンドを貼り付け内容から取得せず、終了後に一時ファイルを削除します。再編集したら再度要求します。表示歌詞だけを変えても指定音素は変わりません。

信頼済みの Python と SDK をバックグラウンドで起動します。1 MiB 以下のスコアで時刻付き IPA または対応する X-SAMPA を使い、声部 ID と歌手または SHA-256 確認済み音源を指定します。全声部を同じ設定で処理し、指定した声部だけを新規出力します。他声部の未対応発音でも失敗します。終了コードが非ゼロなら標準エラーを表示し、直前の音声を維持します。成功時も長さと要求の世代を確認します。

24 バイトのヘッダーに続くモノラル PCM を曲頭基準で配置します。Windows x64 で両声部の開始は 21,000、長さは 231,480 フレームでした。先頭 3,000 フレームは主声だけが発音します。編集後は再合成が必要です。自動読み、実時間合成、市販 DAW は未検証です。

## es

Indique juntos `--start` y `--frames` u omita ambos para obtener la pista completa. El ejemplo extrae [87001, 95192) de [21000, 252480) a 48 kHz desde el inicio de la canción. Conserve el origen 87001 incluso con silencio inicial. Se sintetiza todo antes del recorte y solo se reduce la transferencia. Los intervalos vacíos o fuera de rango fallan sin crear archivo.

Al pegar explícitamente la partitura, guarde el JSON UTF-8 en un archivo temporal privado para --score y elimínelo al terminar. No ejecute órdenes del portapapeles. Repita tras editar. La letra visible no sustituye los fonemas.

Ejecute el proceso en segundo plano con Python y SDK de confianza. Use IPA temporizado o el subconjunto X-SAMPA admitido, hasta 1 MiB. El mismo perfil se aplica a todas las voces y solo se exporta la elegida. Un error en otra voz puede impedir la salida. Use una ruta nueva, compruebe el código de salida, tamaño y revisión y conserve el audio anterior si falla. En Windows x64 ambas voces empiezan en 21000 y duran 231480 muestras a 48 kHz. Solo la principal suena en las primeras 3000. Repita tras cada edición. Sin pruebas en DAW comercial ni síntesis en tiempo real.

## zh

同时指定 `--start` 和 `--frames`，或同时省略以导出完整声部。示例以曲首为零点，在 48 kHz 下从 [21000, 252480) 截取 [87001, 95192)。即使开头静音，也要保留文件头中的起点 87001。先完整合成再截取，只减少传输量。空区间或越界时拒绝请求且不创建文件。

用户主动粘贴后，将完整的 UTF-8 JSON 写入私有临时文件并传给 --score，结束后删除。不要运行剪贴板中的命令。编辑后重新提交。仅修改显示歌词不会改变已有音素。

使用可信的 Python 和 SDK 在后台处理不超过 1 MiB 的带时间 IPA 或受支持的 X-SAMPA。所有声部共用一个配置，只导出指定声部。其他声部的错误也可能导致失败。输出到新文件，检查退出码、长度和请求版本，失败时保留原音频。Windows x64 实测两个声部都从第 21000 帧开始，长度 231480 帧，前 3000 帧只有主声部发声。编辑后需重新合成。未验证商业 DAW 或实时合成。
