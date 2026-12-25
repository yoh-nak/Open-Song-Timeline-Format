# stem-patch/1 · offline-singing/0.2

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/stem-patch.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/stem-patch.md) [![Español](../../../../../images/nav/lang-es.svg)](stem-patch.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/stem-patch.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/stem-patch.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [offline-cast-worker/1](../offline-singing/cast-worker.md) · [Python](../../../../../../examples/sdk/phoneme-window/stem_patch.py) · [Test](../../../../../../examples/sdk/phoneme-window/check_stem_patch.py) · [Node.js](mix-patch.md) · [Edit](rest-s-edit.md) · [Air](rest-s-clock.md)

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

Windows x64 · CPython 3.12.14 · 48 kHz mono s16le · 32 s max · /se/ · MIDI 52 · 100 ms /e/

```powershell
$env:PYTHONPATH = "sdk/python/src;examples/sdk/offline-singing"
python -B -X utf8 examples/sdk/phoneme-window/check_stem_patch.py build/stem-patch-demo
```

`make_stem_patch(before, after, voice_id) -> (dict, bytes)`

`apply_stem_patch(pcm, header, payload, *, voice_id, origin, before_id, after_id, after_sha256) -> bytes`

```text
header, payload = make_stem_patch(folder/"base", folder/"edited", "voice.lead")
updated = apply_stem_patch(pcm, header, payload, voice_id="voice.lead", origin=12000,
                           before_id=old_request_id, after_id=new_request_id,
                           after_sha256=expected_pcm_digest)
```

| voice.lead · 417960 bytes | startFrame | endFrame | changed frames | .s16le bytes |
|---|---:|---:|---:|---:|
| extended | 76002 | 108169 | 11031 | 64334 |
| compact-wide | 76002 | 108725 | 10062 | 65446 |

## en

After rendering, compare verified directories by voice ID. Require identical layout including tail length. Transfer the JSON header and one raw PCM span [startFrame,endFrame) in absolute song frames, including unchanged samples between differences. Identical audio sends zero bytes at origin. Supply request IDs and the expected full output PCM SHA-256 independently from trusted host state. A stale binding, invalid interval or digest mismatch raises ValueError. A separate Python process without SDK imports reconstructed both stems on edit and undo. The next note at 81300 still differed. The checkpoint at 172500 matched. This updates audio only. Never replace synthesis state from this patch. No timing speedup, listening, DAW or realtime claim.

## ja

合成後の検証済みディレクトリを声部IDで照合します。余韻を含めて同じ長さ・形式の音声を対象に、JSONヘッダーと曲頭基準の区間 [startFrame,endFrame) の生PCMを渡します。区間内の変化しないサンプルも含みます。波形が一致すれば開始位置 origin で0バイトです。変更前後の要求IDと変更後のPCM全体のSHA-256はホストの信頼できる記録から別途渡します。古い指定、区間不正、ハッシュ不一致は ValueError です。SDKを読み込まない別のPythonプロセスで編集・取り消しとも両声部を復元しました。次の音が始まる81300では差が残り、172500の再開用状態は一致しました。差し替え対象は音声だけです。合成状態は別途管理します。速度向上、聴感、実DAW、実時間動作は未検証です。

## es

Compare carpetas verificadas por identificador de voz tras sintetizar. Se exige el mismo formato y longitud incluida la cola. Transfiera la cabecera JSON y el PCM del intervalo absoluto [startFrame,endFrame), incluidas las muestras iguales intermedias. Si el audio coincide se envían cero bytes en origin. Aporte por separado los identificadores y el SHA-256 del PCM final completo desde el host de confianza. Una asociación obsoleta, intervalo inválido o resumen incorrecto genera ValueError. Otro proceso Python sin SDK reconstruyó ambas voces al editar y deshacer. En 81300 aún había diferencias. El estado en 172500 coincidió. Solo se sustituye audio, no estados de síntesis. Sin medir velocidad, escucha, DAW ni tiempo real.

## zh

合成后按声部 ID 比较已验证的目录。格式及含尾音的长度必须相同。传输 JSON 头与歌曲绝对帧区间 [startFrame,endFrame) 的原始 PCM，含区间内未变的采样。音频一致时在 origin 发送零字节。从可信宿主记录另行提供前后请求 ID 和目标完整 PCM 的 SHA-256。过期绑定、无效区间或摘要不符引发 ValueError。独立 Python 进程未导入 SDK，成功复原编辑和撤销后的两个声部。下一音符起点 81300 仍有差异，172500 的状态一致。仅替换音频，合成状态单独管理。未验证速度、听感、实际 DAW 或实时运行。
