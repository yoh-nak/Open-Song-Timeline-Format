# singing-transfer/2 · OSTFP 2.0.0 · offline-singing/0.2

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · Machine-assisted translations

[Single engine](transfer.md) · [Score](mixed.ostf) · [Sender](make_transfer.py) · [Render variants](singer_variants.py) · [Receiver](receive_variants.mjs) · [IPA rules](compact.json) · [Preview](preview_variants.py) · [ZIP tests](check_variants.py) · [Receiver tests](check_variants.mjs)

```powershell
npm --prefix sdk/typescript run build
$env:PYTHONPATH="sdk/python/src"
$python = (Get-Command python).Source
$d = "examples/sdk/offline-singing"
& $python "$d/check_variants.py"
$pin = & $python "$d/make_transfer.py" mixed.ostfp --mixed
node "$d/receive_variants.mjs" mixed.ostfp $pin stored- extended extended exact
node "$d/receive_variants.mjs" mixed.ostfp $pin fresh- compact extended allow-approximation $python
node "$d/receive_variants.mjs" mixed.ostfp $pin part- extended compact allow-approximation --frames 193001 214111 $python
node "$d/receive_variants.mjs" mixed.ostfp $pin saved-part- extended compact allow-approximation --frames 193001 214111
& $python "$d/preview_variants.py" mixed.ostfp $pin compare.wav
```

| 48 kHz mono | voice.lead | voice.lower | RMS dBFS |
|---|---|---|---|
| A · 0–4.8225 s | extended | compact | −14.446 |
| B · 5.3225–10.145 s | compact | extended | −14.446 |

| Language | ja | en | es | zh | fr |
|---|---|---|---|---|---|
| Text | す | ah | sí | 雨 | est |
| IPA vowel · extended | ɯ | ɑ | i | y | ɛ |
| IPA vowel · compact | u | a | i | i | e |

| Absolute frames · 48 kHz | Start | End (exclusive) | Frames |
|---|---:|---:|---:|
| Full body | 21000 | 252000 | 231000 |
| Render context · tempo change | 24000 | 60000 | 36000 |
| Output · tempo change | 33999 | 41001 | 7002 |
| Render context · rest | 156000 | 252000 | 96000 |
| Output · rest | 193001 | 214111 | 21110 |
| Tail | 252000 | 252480 | 480 |

## ja

**途中からの合成**　`--frames START END` は曲頭からの絶対フレームで終端を含まない。例の part-0.wav と part-1.wav は193001に配置する。音源を指定しない場合は保存音声の同じ区間を返す。上表のとおり、休符中の開始位置から再開するには156000の音素直前の状態を復元し、余分に計算した部分を除く。音素の途中で状態を初期化しない。2配役、2声部、8区間の全32件で全体合成と一致した。

応答の contextPcm は合成した範囲、resumedAt は復元位置を示す。従来のファイルに resumeIndex がない場合は全体を合成して切り出す。別のシンガーの状態が混入した場合は、その声部だけ確認済みの保存音声に切り替える。スコア編集後の状態の再利用は対象外。

同じスコアの主旋律と下声で別々のシンガーを選ぶ参照例。比較用 WAV は上表の A、0.5秒の無音、B の順。両方のミックスで全体の実効値をそろえた。元のスコアに240ティックの休符を設け、120→60 BPM、先行子音、線形と段階式のピッチを維持した。各声部は絶対フレーム21000から231000フレームと余韻480フレーム。二つの配役で4本の再合成と保存PCMが一致した。

別経路で確認したパッケージの SHA-256 を渡す。出力名は未使用のものを選ぶ。exact は近似を拒否する。allow-approximation と比較用スクリプトは表の4件を許可し、元の記号、置換先、言語、発音区間を報告する。原文と時刻は維持する。音源がない場合や再合成に失敗した場合は選んだ声部とシンガーの保存音声だけを使う。未登録のシンガーは拒否する。判定は各声部の route と reason に出る。

## en

**Range rendering.** Pass absolute integer frames as `--frames START END` with 21000 ≤ START < END ≤ 252480. Place the first output sample at START. END is exclusive. Invalid ranges fail before output. Without Python the receiver slices verified audio. With Python it restores the latest event checkpoint at or before START, or starts at the original origin before the first event. It includes 1440 frames of lookahead, limited by the body end, and keeps complete intersecting phones. It checks the echoed state and compares the returned crop with stored PCM. The table shows body context excluding the engine tail. The report gives contextPcm and resumedAt (null for a fresh start). All 32 windows matched full rendering across two casts, two voices and eight intervals.

Each render may include resumeIndex.points with eventId, frame and opaque base64 state. resumeIndex.sha256 covers the UTF-8 compact JSON array `[scoreSha256, engine.sha256, assetId, pcmSha256, capabilities.engineId, capabilities.range.stateFormat, [[eventId,frame,state],…]]` in event order. The trusted archive digest still applies. An absent index uses full rendering and cropping. A mismatched index selects verified stored audio for that voice only. The index is for the unchanged score. This example does not reuse it after edits.

The example adds a 240-tick rest to the input. The preview plays A, 500 ms silence, then B at matched whole-mix RMS. Both casts reproduced all four saved stems exactly. Place each stem at frame 21000, with 231000 body frames and a 480-frame tail. Supply an independently trusted archive SHA-256 and unused output names.

The other asset assets/transfer.json holds the embedded engine identity, null bank and model, and one source request per voice. The original 0.1 projection preserves text, pronunciation, note links, timed IPA and pitch. Each renders entry holds singer, 0.2 capabilities, event decisions, assetId, WAV and PCM digests and diagnostics. The receiver derives the 0.2 render request from the projection and checked decisions. The asset key joins voice ID and singer with a dot. The two versions use separate readers. No in-place migration.

Use exact to reject substitutions. The preview and allow-approximation accept only the local table above. Each report lists event, language, original and requested IPA and frames. Check route and reason per voice. A failed reproduction or missing engine selects only the confirmed matching cast. An unknown singer is rejected.

## es

**Síntesis parcial.** `--frames START END` usa fotogramas absolutos y excluye END. Coloque los dos WAV en START. El receptor recupera el estado anterior al fonema, incluye hasta 1440 fotogramas de anticipación y entrega solo el intervalo solicitado. contextPcm indica el tramo calculado y resumedAt el punto de reanudación. Sin índice se sintetiza todo y se recorta. Si el estado pertenece a otro cantante, solo esa voz usa el audio guardado. Sin motor se recortan las pistas verificadas. Los 32 intervalos coincidieron con la síntesis completa. Solo se admite el archivo sin editar.

El ejemplo añade un silencio de 240 ticks. La comparación reproduce A, 500 ms de silencio y B con el mismo nivel RMS. Las cuatro pistas coincidieron con la resíntesis. Cada pista comienza en el fotograma 21000 y contiene 231000 fotogramas más 480 de cola. Use un SHA-256 confirmado por separado y nombres nuevos.

exact rechaza sustituciones. La comparación y allow-approximation aceptan las cuatro aproximaciones de la tabla e indican evento, idioma, símbolos y tiempos. Se conservan la letra y los tiempos originales. Si falta el motor o falla la reproducción exacta, solo se utiliza el WAV verificado de esa voz y cantante. Un cantante desconocido se rechaza. Consulte route y reason por voz.

## zh

**区间合成**　`--frames START END` 使用绝对帧号，包含 START，不含 END。两个 WAV 都从 START 放置。接收端恢复音素开始前的状态，向后预读最多1440帧，只输出指定区间。contextPcm 表示实际计算区间，resumedAt 表示恢复位置。旧文件没有索引时先完整合成再裁剪。如果状态来自另一歌手，仅该声部切换到已验证的保存音频。没有音源时直接裁剪保存音频。32个区间均与完整合成一致。仅适用于未编辑的原始文件。

示例在输入中加入240拍点的休止。试听文件按 A、静音500毫秒、B 的顺序播放，两段混音的整体有效值一致。四条音轨重新合成后均与保存的 PCM 一致。每条音轨从绝对帧21000开始，正文231000帧，尾音480帧。请使用独立确认的 SHA-256 和新输出文件名。

exact 拒绝近似发音。试听脚本与 allow-approximation 仅允许表中四项替换，并报告事件、语言、原始音素、替换音素和时间。歌词和时刻保持不变。音源缺失或重新合成失败时，仅使用对应声部和歌手的已验证 WAV。未知歌手会被拒绝。请逐声部查看 route 和 reason。

---

参照例のみ。実DAW、聴感、言語別の自然さ、実時間処理は未検証。

Repository example only. Real DAWs, listening quality, language fluency and realtime untested.

Solo ejemplo. Sin pruebas en DAW real, de escucha, fluidez lingüística ni tiempo real.

仅为示例。未验证真实 DAW、听感、各语言自然度或实时运行。
