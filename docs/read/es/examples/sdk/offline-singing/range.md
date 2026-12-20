# Offline singing 0.2 · Partial renders

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/range.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/range.md) [![Español](../../../../../images/nav/lang-es.svg)](range.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/range.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/range.md)

[Español](#es)


[状態を引き継ぐ部分合成 / Causal checkpoints / Síntesis con estado / 有状态的局部合成](continuous.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh)

[Contract](negotiation.md) · [Score](../../../../../../examples/sdk/offline-singing/phrase.ostf) · [Host](../../../../../../examples/sdk/offline-singing/negotiate.py) · [Receipt checks](../../../../../../examples/sdk/offline-singing/reuse.py) · [SDK](../../../../../../sdk/python/src/ostf_sdk/_singing_range.py) · [Tests](../../../../../../examples/sdk/offline-singing/check_range.py)

<a id="ja"></a>
## 日本語

5音節のスコアの下声だけを移調する例です。上声のWAVはそのまま使い、下声は前後の音素を含めて合成し直します。出力先には毎回新しいディレクトリを指定します。元のスコアと音声は変更しません。検査音を使用するため音量に注意してください。

リポジトリ直下で PowerShell 7.3 以降の標準引数渡しを使います。最初の試験で原音と編集例、比較用の一括合成を作ります。次のコマンドで音程の編集だけを再試行できます。

```powershell
$env:PYTHONPATH = "sdk/python/src"
$d = "examples/sdk/offline-singing"
python "$d/check_range.py" range-test
python "$d/negotiate.py" --reuse range-test/original --route voice.lower '["node","examples/sdk/offline-singing/harmonic.mjs"]' range-test/pitch.ostf pitch-again
```

| 編集 | 上声 | 下声 | 下声の置換範囲（48 kHz、終了位置を含まない） |
|---|---|---|---|
| 下声の中央の音を4半音上げる | 再利用 | 部分合成 | [107936, 156000) |
| さらに下声の最後の音を2半音下げる | 再利用 | 余韻まで更新 | [203936, 252960) |
| 共有歌詞「さ」を「は」に変更し上声の子音を変更 | 部分合成 | 部分合成 | [107936, 156000) |
| 上声のピッチカーブを変更 | 部分合成 | 再利用 | なし |
| テンポ変更 | 一括合成 | 一括合成 | 全体 |

中央の音の例では、直前の64フレームも次の音の影響を受けます。位相を保つため、前後の音素を丸ごと渡してから必要な部分だけを取り出します。

```text
下声 / lower · absolute frames
21000       60000        107936 108000          156000      204000       252960
|-------------[-------------|------|---------------|-----------)------------|
              [             144000 context frames              )
                            [ 48064 replaced frames )
```

上声の子音はノートより6,000フレーム早い102,000から更新します。検査用の Python エンジンは h に対応しないため診断を返し、その区間を無音にします。自然な発音や歌唱品質を評価する試験ではありません。

<a id="en"></a>
## English

Run the commands above from the repository root with new output directories. The first builds a trusted local baseline and five independent full-render comparisons. The second repeats the middle pitch edit. Keep each voice's request, report and WAV together. Pass the preceding render directory to --reuse. Omit it for a fresh full render. A missing, pre-receipt or damaged baseline requires a new render. SHA-256 binds the full job and decoded PCM. It detects accidental changes, not hostile replacements.

### Optional engine contract

The capability extension is `"range":{"mode":"independent-phonemes/1","tailHistoryFrames":256}` for the Node probe and zero history for the Python probe. Only advertise it for deterministic engines whose event signal depends on the complete phone, its resolved note, pitch curve, aligned unit and fixed controls. Phase resets at each phoneme. Output may inspect the next lookaheadFrames of signal. Release depends only on the last tailHistoryFrames of body. Change engineId for any new synthesis behavior, voice, model or preset. Do not declare this mode for global normalization, random variation or unbounded history.

- Missing range support, engine or capability changes, tempo, placement, alignment or event boundary changes cause full rendering. A matching projected voice can reuse PCM despite a changed score digest. Source bytes remain authoritative for everything outside the 0.2 projection.
- For changed notes, curves, lyric units and explicit phones, take the enclosing event span. Move its left boundary back by the declared lookahead. Extend through release if the change intersects tail history. Include complete intersecting events, required tail history and forward context. Send original note and curve coordinates, with a smaller pcm window and event list. Validate before splicing. Discard artificial intermediate tails. If context covers the entire body, render normally.
- The report describes the resulting whole stem. mode is full, partial or reused. contextPcm and contextRequestId describe a partial engine call. replacedFrames is the half-open replacement interval on the source clock. previousRequestId identifies the old stem. renderSha256 is SHA-256 of canonical job JSON followed by placed PCM bytes, as implemented in reuse.py. The host rechecks capabilities on every run.
- Windows tests compared ten WAV files byte for byte, including a chained final-note edit, a changed unsupported consonant, a pitch curve across a tempo boundary and full invalidation on tempo edit. Reusing an unchanged score made no render calls. A changed WAV byte was refused. The diagram shows 144000 frames processed to replace 48064 of 231000 body frames. This is a frame count, not a timing benchmark. No commercial engine, language quality or real-time guarantee was tested.

<a id="es"></a>
## Español

Ejecute los comandos desde la raíz usando carpetas nuevas. --reuse lee la solicitud, el informe y el WAV anteriores. Al subir cuatro semitonos la nota central inferior se conserva la voz superior. Se procesan 144000 fotogramas para sustituir 48064, incluidos los 64 de anticipación. Una edición final actualiza la cola. Cambiar el tempo fuerza la síntesis completa. Los diez WAV coincidieron byte a byte con la síntesis completa. Las pruebas usan señales sintéticas y no evalúan la calidad del canto ni el tiempo real.

<a id="zh"></a>
## 简体中文

从仓库根目录执行上面的命令，每次使用新的输出目录。--reuse 读取上次的请求、报告和 WAV。将低声部中间的音符升高四个半音后，高声部直接复用。低声部处理 144000 帧，替换含 64 帧前瞻在内的 48064 帧。修改最后一个音符时同时更新尾音。速度变化时重新合成全部声部。十个 WAV 与整体合成结果逐字节一致。测试仅使用合成信号，未评估歌声质量或实时性能。

Machine-assisted text · 機械支援による記述 · Texto asistido por máquina · 机器辅助编写
