# render_region · offline-singing/0.2

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/render-region.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/render-region.md) [![Español](../../../../../images/nav/lang-es.svg)](render-region.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/render-region.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/render-region.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Host](../../../../../../examples/sdk/offline-singing/render_region.py) · [Test](../../../../../../examples/sdk/phoneme-window/check_render_region.py) · [render_score_region](score-region.md) · [singer_bindings / pad_ended / allow_full](region-ends.md) · [Pitch](../../../../../../examples/sdk/phoneme-window/check_lip_register.py) · [Source](lip-join.md)

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

Windows x64 · CPython 3.12.14 · 48 kHz mono s16le

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -B -X utf8 examples/sdk/phoneme-window/check_lip_join.py build/region-source
python -B -X utf8 examples/sdk/phoneme-window/check_render_region.py build/region-source
python -B -X utf8 examples/sdk/phoneme-window/check_lip_register.py build/region-source build/region-source/register.json
```

`render_region(folder: Path, source_sha256: str, routes: dict, start: int, end: int, *, singer_bindings=None, pad_ended=False, allow_full=False) -> dict`

| [start, end) | voice.lead renderStartFrame | voice.lower renderStartFrame | bytes / voice |
|---|---:|---:|---:|
| [107125, 107800) | 107000 | 60000 | 1350 |
| [107999, 108001) | 107000 | 60000 | 4 |
| [252000, 252480) | 204000 | 204000 | 960 |
| [23000, 23001) | 23000 | 23000 | 2 |

`result["pcm"]` → startFrame, frameCount, rateHz, channels, format

`result["stems"][voiceId]` → renderStartFrame, requestId, audio (bytes)

## en

Use a new directory. For an offline punch-in preview, pass trusted local receipts, the expected render source digest (after IPA projection) and one trusted command per voice. The host restores the latest checkpoint at or before the requested frame or uses the original start. It renders through the tail, compares the full suffix and states with the reference and returns only the requested PCM interval. This requires deterministic checkpoint engines and a verified prior render. Invalid intervals outside the shared extent, missing routes, changed capabilities or divergent audio raise ValueError. No direct mid-phone state, speedup, listening, DAW or realtime claim.

In 50 synthetic probes (two singers, five pitches, five preceding vowels), the middle of /ɸ/ varied by 2.04 dB and vowel bodies by 9.72 dB. No automatic level change was applied.

## ja

新しい出力先を使います。DAWで一部分を確認する用途を想定し、信頼できるローカルの合成記録、IPA変換後の合成元のSHA-256、声部ごとの起動コマンドを渡します。開始フレーム以前の最も近い再開状態、または元の開始位置から余韻の末尾まで合成します。再開以降のPCMと状態を保存済みの全体合成と照合し、指定区間だけを返します。再現可能な状態付きエンジンと検証済みの既存レンダーが必要です。共通範囲外の指定、経路不足、能力変更、波形不一致は ValueError になります。音素途中の状態を直接復元する機能ではありません。高速化、試聴、実DAW、実時間動作は未検証です。

2音源、5音程、直前の5母音による合成試験50条件で、/ɸ/ 中央の音量幅は2.04 dB、母音の安定部は9.72 dBでした。自動音量補正は加えていません。

## es

Use un directorio nuevo. Para escuchar un intervalo, pase registros locales fiables, el SHA-256 de la fuente tras convertir a IPA y un comando fiable por voz. Se recupera el último estado anterior al inicio solicitado o coincidente con él, o se usa el inicio original. Se sintetiza hasta el final de la cola, se comparan el PCM y los estados con la referencia y se devuelve solo el intervalo solicitado. Se necesitan motores deterministas con estados y una síntesis previa verificada. Un intervalo fuera de la extensión común, rutas incompletas, capacidades cambiadas o audio distinto producen ValueError. Sin restauración directa dentro del fonema ni pruebas de velocidad, escucha, DAW o tiempo real.

En 50 pruebas sintéticas con dos cantantes, cinco alturas y cinco vocales previas, el nivel central de /ɸ/ varió 2,04 dB y el de la vocal 9,72 dB. No se aplicó nivelación automática.

## zh

请使用新目录。预览片段时传入可信的本地合成记录、转换为 IPA 后的合成源 SHA-256，以及每个声部的可信启动命令。宿主从请求起点或之前最近的检查点恢复，若无则从原始起点合成。合成至尾音结束，核对恢复后的全部 PCM 和状态，仅返回指定区间。需要可重复合成并支持检查点的引擎以及已验证的完整渲染。超出共同范围、缺少路由、能力变更或音频不一致会引发 ValueError。不直接恢复音素内部状态。未验证速度、听感、实际 DAW 或实时运行。

两种歌手、五个音高和五种前接元音共 50 组合成测试中，/ɸ/ 中段电平变化范围为 2.04 dB，元音稳定段为 9.72 dB。未自动调整音量。
