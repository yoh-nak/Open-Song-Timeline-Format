# render_score_region · offline-singing/0.2 · offline-singer/1

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/score-region.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/score-region.md) [![Español](../../../../../images/nav/lang-es.svg)](score-region.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/score-region.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/score-region.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Host](../../../../../../examples/sdk/phoneme-window/xsampa_host.py) · [gap_plan](gaps.md) · [frame_moves / region](edge.md) · [Test](../../../../../../examples/sdk/phoneme-window/check_score_region.py) · [RegionCache](cache.md) · [pitch_edit / region](edit-r.md) · [event_plan](region-events.md) · [Bank](formant-bank.md) · [Verified rerender](region-ends.md)

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

Windows x64 · CPython 3.12.14 · 48 kHz mono s16le

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -B -X utf8 examples/sdk/phoneme-window/check_score_region.py build/score-region-demo
```

`render_score_region(source, default, start, end, *, singer_bindings, routes=None, language_policies=None, saved_pronunciation=None, start_frame=None, voice_ends=False, reviewed_sha256=None, event_plan=False, pitch_edit=None, cache=None, boundaries=None, frame_moves=None, tolerance_frames=0, gap_plan=False) -> (region | None, audit)`

```python
from check_formant_bank import fixture, selection
from xsampa_host import render_score_region

source, _ = fixture()
region, audit = render_score_region(source, start=107125, end=133000,
                                    start_frame=12000, **selection())
assert region and not audit["diagnostics"]
assert len(region["mix"]) == 51750
assert region["stems"]["voice.lead"]["paddingFrames"] == 0
```

| [start, end) | frameCount | voice.lead paddingFrames | voice.lower paddingFrames |
|---|---:|---:|---:|
| [107125, 133000) | 25875 | 0 | 0 |
| [240000, 252480) | 12480 | 12000 | 0 |

## en

For the first DAW preview use OSTF bytes, trusted default and per-voice commands and pinned identities for all voices. No stored WAV is required. The host checks the whole score, renders it through the tails in memory and slices absolute frames. start_frame fixes the full origin. voice_ends=True enables distinct endings in both render and render_score_region. region contains pcm, stems by voice ID (audio bytes, requestId, renderStartFrame, paddingFrames) and mix bytes. A changed /i/ bank affected only the lead. Both casts matched subsequent full WAVs. Unknown notation returns None with diagnostics. UnsupportedPhonemes carries original and projected symbols in notation. Out-of-range intervals or stale review digests raise ValueError before synthesis. No listening, DAW, speed or realtime tests.

## ja

DAWで初めて試聴する際は、OSTFのバイト列、ホストが管理する既定および声部別の起動コマンド、全声部の音源識別情報を渡します。保存済みWAVは不要です。スコア全体を確認し、余韻までメモリ上で合成して絶対フレーム指定で切り出します。start_frame は全体の開始位置です。render と render_score_region の両方で voice_ends=True にすると声部別の終了位置を使えます。region は pcm、声部ID別の stems（audio バイト列、requestId、renderStartFrame、paddingFrames）、mix バイト列を返します。音源の /i/ の変更で主声部だけが変わり、両設定で後から書き出した全体合成と一致しました。未知の表記は None と診断を返し、未対応音素は UnsupportedPhonemes の notation に原記号と変換後の記号を記録します。範囲外や古い確認記録は合成前に ValueError になります。聴感、実DAW、速度、実時間動作は未検証です。

## es

Para la primera escucha use bytes OSTF, comandos fiables por defecto y por voz e identidades fijadas para todas las voces. No se necesita un WAV previo. Se comprueba y sintetiza la obra completa en memoria con las colas y se recorta por fotogramas absolutos. start_frame fija el origen. voice_ends=True permite finales distintos en render y render_score_region. region contiene pcm, stems por voz (audio en bytes, requestId, renderStartFrame, paddingFrames) y mix en bytes. Cambiar /i/ afectó solo a la voz principal. Ambas versiones coincidieron con los WAV completos. Una grafía desconocida devuelve None y diagnósticos. UnsupportedPhonemes incluye los símbolos originales y convertidos en notation. Un intervalo inválido o una revisión caducada produce ValueError antes de sintetizar. Sin pruebas de escucha, DAW, velocidad ni tiempo real.

## zh

首次预览时提供 OSTF 字节、宿主管理的默认及分声部命令和全部声部的固定音源标识。不需要已有 WAV。宿主检查整个文件，在内存中完整合成至尾音结束，再按绝对帧截取。start_frame 指定整体起点。render 和 render_score_region 都可用 voice_ends=True 设置独立终点。region 包含 pcm、按声部 ID 分组的 stems（audio 字节、requestId、renderStartFrame、paddingFrames）和 mix 字节。修改音库的 /i/ 只影响主声部，两种设置均与随后生成的完整 WAV 一致。未知标记返回 None 和诊断；未支持的音素在 UnsupportedPhonemes 的 notation 中保留原始及转换后符号。越界或过期确认在合成前触发 ValueError。未验证听感、实际 DAW、速度或实时运行。
