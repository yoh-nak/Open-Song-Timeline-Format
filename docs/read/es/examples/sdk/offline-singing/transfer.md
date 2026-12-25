# singing-transfer/1 · OSTFP 2.0.0 · OSTF 6.0.0

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/transfer.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/transfer.md) [![Español](../../../../../images/nav/lang-es.svg)](transfer.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/transfer.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/transfer.md)

[Español](#es)


[混在言語と配役変更 · Mixed languages and singer changes · Idiomas y cantantes · 多语言与歌手切换](variants-transfer.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · Machine-assisted translations

[Offline I/O](README.md) · [Python sender](../../../../../../examples/sdk/offline-singing/make_transfer.py) · [Node receiver](../../../../../../examples/sdk/offline-singing/receive_transfer.mjs) · [Package tests](../../../../../../examples/sdk/offline-singing/check_transfer.py) · [Engine tests](../../../../../../examples/sdk/offline-singing/check_transfer.mjs) · [Input](../../../../../../examples/sdk/offline-singing/phrase.ostf)

```powershell
npm --prefix sdk/typescript run build
$env:PYTHONPATH="sdk/python/src"
$python = (Get-Command python).Source
$d = "examples/sdk/offline-singing"
& $python "$d/check_transfer.py"
$pin = & $python "$d/make_transfer.py" voices.ostfp
node "$d/receive_transfer.mjs" voices.ostfp $pin saved-
node "$d/receive_transfer.mjs" voices.ostfp $pin fresh- $python
```

```mermaid
flowchart LR
  A[OSTFP + trusted SHA-256] --> B{Score, requests, WAV verified?}
  B -->|no| X[Reject]
  B -->|yes| C{Dependencies and phones available?}
  C -->|no| D[Stored stems]
  C -->|yes| E{Full PCM matches?}
  E -->|no| D
  E -->|yes| F[Reproduced stems]
```

| Absolute frame @ 48 kHz | 21000 | 24000 | 36000 | 60000 | 192000–204000 | 252000 |
|---|---|---|---|---|---|---|
| Lead | /s/ | /a/ | 120→60 BPM, +50 cents | B4 | rest | end |
| Lower | silence | /a/ | +100 cents step | next note | rest | end |

## ja

別のホストでスコアと確認用の声部を開き、音源が揃ったときだけ再合成を試す参照例。SDK 1.1.27 のソースと既存の offline-singing/0.1 を使う。規格への追加や公開APIの変更はない。上の図は受信判定、表は両声部の共通時計を示す。生成先には未使用の名前を指定する。saved-0.wav と saved-1.wav は先頭を絶対フレーム21000に置く。fresh- も同じ。出力の route と errors で採用経路を確認する。

**再生**　受信側は別経路で確認したパッケージ全体の SHA-256 を必要とする。上の同一マシン例では生成直後の値を使う。ハッシュだけでは作者や聴感品質は保証されない。Manifest の audioSource が声部別WAV、other が assets/transfer.json。スコアの原本、声部ID、歌詞、読み、音素、ピッチ、WAVと生PCMの照合が一つでも失敗すれば出力しない。保存レンダーの検証に音源は不要。

**再合成**　engine、voicebank、model はそれぞれ id、version、sha256 の完全一致が必要。null は不要を表す。実際の試験音源は tone.py 版1で、後二者は不要。外部モデルと音源バンクは照合条件のみ模擬した。実行するプログラムは受信側が選ぶ。未対応発音は声部、イベント、言語、体系、名前空間、記号で報告する。素材不足、未対応、実行失敗、PCM不一致では両声部を保存音声に戻す。

**範囲**　日本語の明示IPA /s a/、一声部一クリップ、単一ノートへの対応、二段階テンポに限定。ノート内の線形セント値はテンポ変更点で補間し、段階変化は指定点で切り替える。途中からの合成は交差する音素の先頭から計算し、要求範囲だけを返す。状態を持つ音源への一般化、実DAW、混在言語の発音品質、聴感、リアルタイム動作は未検証。

## en

This repository example uses SDK 1.1.27 sources and offline-singing/0.1. No adopted schema or public API changes. The diagram shows selection and the table shows the shared clock. Use fresh output names. Place both mono PCM16 WAVs at absolute frame 21000. Inspect route and errors even for fresh- outputs.

**Playback.** Supply a separately trusted SHA-256 of the whole ZIP. The local example uses the sender's value. It proves neither authorship nor listening quality. Manifest audioSource assets contain WAV stems. The other asset assets/transfer.json holds profile, scoreSha256, engine, voicebank, model and voices. Each voice carries the original request, assetId equal to voice.id, wavSha256, pcmSha256 and empty diagnostics. Reject inconsistent score bytes, requests, asset bindings, PCM format or hashes before writing. No engine is needed to decode stored audio.

**Reconstruction.** Each required dependency matches local id, version and sha256. Null means unnecessary. Only tone.py version 1 runs here, with no bank or model. Bank and model checks use simulated descriptors. Never execute commands from a project. Report unsupported pronunciation by voice, event, language, alphabet, namespace and symbol. Missing dependencies, unsupported events, execution failure or nonidentical PCM select both stored stems.

**Timing.** One clip per voice, one note per alignment, Japanese IPA /s a/, no namespace. Request units preserve text, pronunciation and phonetics. Resolve a missing noteId via the unique alignment. Add clip.start to note and phone offsets, including negative consonant offsets. Pitch points are relative to the target note in ticks. Split linear cents at tick 1440 and retain step changes. For this fixture frame(t) = 25 min(t,1440) + 50 max(0,t−1440). Intervals are half-open. Render complete intersecting phones before cropping. This relies on the probe resetting phase per phone. No real DAW, stateful model, multilingual quality, listening or realtime validation.

## es

Ejemplo del repositorio con el SDK 1.1.27 y offline-singing/0.1, sin cambios normativos. El diagrama muestra la selección y la tabla el reloj común. Use nombres nuevos y sitúe ambos WAV mono PCM16 en el fotograma 21000. Compruebe route y errors.

**Reproducción.** Confirme el SHA-256 del OSTFP por separado. El ejemplo local usa el valor del emisor. No acredita autoría ni calidad. Los WAV son recursos audioSource. El recurso other contiene assets/transfer.json. Se comprueban el archivo original, las voces, la letra, la pronunciación, los fonemas, el tono y los resúmenes de WAV y PCM. Si fallan se rechaza el paquete. No hace falta motor.

**Resíntesis.** engine, voicebank y model exigen id, version y sha256 idénticos. null indica que no se necesita. tone.py versión 1 no requiere banco ni modelo. Solo se simularon sus descriptores. El receptor elige el ejecutable. Se identifican voz, evento, idioma, alfabeto, espacio de nombres y símbolo incompatibles. Ante incompatibilidad, ausencia, fallo o diferencias de PCM se usan las dos pistas guardadas.

**Alcance.** Japonés IPA /s a/, un clip por voz y una nota por enlace. Se interpolan los cents lineales al cambiar el tempo y se conservan los escalones. Se sintetizan fonemas completos antes de recortar. Sin validación auditiva, DAW real, modelos con estado, calidad multilingüe ni tiempo real.

## zh

此仓库示例使用 SDK 1.1.27 和 offline-singing/0.1，未修改正式规范或公共 API。流程图表示接收端的选择，表格表示共同时间轴。请使用新文件名，将两个单声道 PCM16 WAV 放在绝对帧 21000，并查看 route 和 errors。

**播放**　通过独立渠道确认整个 OSTFP 的 SHA-256。本地示例使用发送端给出的值。哈希不能证明作者身份或听感。audioSource 保存分声部 WAV，other 保存 assets/transfer.json。接收端核对原始文件、声部、歌词、读音、音素、音高以及 WAV 和 PCM 的摘要。核对失败时拒绝输出。播放无需音源。

**重新合成**　engine、voicebank、model 的 id、version、sha256 必须完全一致。null 表示无需该项。tone.py 第1版无需音库和模型，仅模拟了两者的依赖检查。由接收端选择程序。按声部、事件、语言、音素体系、命名空间和符号报告不支持的发音。缺少资源、发音不支持、执行失败或 PCM 不一致时，两个声部均使用已保存的音频。

**范围**　仅验证日语 IPA /s a/，每声部一个片段，每个对应关系一个音符。变速点按音分线性插值，阶梯曲线保持原来的跳变。区间合成先处理完整音素再裁剪。尚未验证真实 DAW、有状态模型、多语言听感和实时运行。

## Windows · Python 3.12.14 · Node.js 24.19.0

| Probe | Lead Hz | Lower Hz | Unsupported events |
|---|---|---|---|
| [tone/1](../../../../../../examples/sdk/offline-singing/tone.py) | 446.34 → 459.51 | 220.01 → 233.07 | 0 |
| [harmonic/1](../../../../../../examples/sdk/offline-singing/harmonic.mjs) | 446.34 → 459.51 | 220.01 → 233.07 | s.lead, s.lead.2 |

tone/1 · 2 × 231000 frames · PCM = stored · [33999,41001), [92731,112003), [193000,203000), [193001,214111) · 8/8 identical
