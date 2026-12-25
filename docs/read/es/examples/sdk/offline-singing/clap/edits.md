# CLAP · org.ostf.example.offline-render/1 · RegionCache

[![English](../../../../../../images/nav/lang-en.svg)](../../../../../en/examples/sdk/offline-singing/clap/edits.md) [![日本語](../../../../../../images/nav/lang-ja.svg)](../../../../../ja/examples/sdk/offline-singing/clap/edits.md) [![Español](../../../../../../images/nav/lang-es.svg)](edits.md) [![简体中文](../../../../../../images/nav/lang-zh.svg)](../../../../../zh/examples/sdk/offline-singing/clap/edits.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../../examples/sdk/offline-singing/clap/edits.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Build](README.md) · [Host](../../../../../../../examples/sdk/offline-singing/clap/host.cpp) · [Worker](../../../../../../../examples/sdk/offline-singing/clap/prepare.py) · [Test](../../../../../../../examples/sdk/offline-singing/clap/check_edits.py) · [PCM](../../../../../../../examples/sdk/phoneme-window/cast_fallback.py)

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

`prepare_request(request, snapshots, registry, *, cache=None) -> (ticket, state, info)`  
`info["regionReuse"][voice_id]["mode"]` → `full` | `partial` | `reused`  
`state` → OSTFPCM1 · `info["mode"]` → live | stored

```python
from prepare import prepare_request
from xsampa_host import RegionCache

def session():
    cache = RegionCache()

    def worker(request, snapshots, registry):
        return prepare_request(request, snapshots, registry, cache=cache)

    return worker
```

```powershell
# After the README build, with the same PYTHONPATH
python -B -X utf8 examples/sdk/offline-singing/clap/check_edits.py build/singing-clap-demo
```

Windows x64 · LLVM-MinGW C++17 · CPython 3.12.14 · voice.clap 0.2.0 · 48 kHz  
`[12000,252480)` × 2 × 5 = 2,404,800 float32 samples

| snapshot | change | voice.lead | voice.lower | render calls |
|---|---|---|---|---:|
| 1 | initial | full | full | 2 |
| 2 | lead.4 +2 semitones | partial | reused | 1 |
| 3 | a.lower.4 /ɛ/ → /a/ | reused | partial | 1 |
| 4 | u.4 text est → Est | partial | partial | 2 |
| 5 | identical input | reused | reused | 0 |

## en

Share one serial worker per project session across instances. Keep a separate ticket queue per instance. Publish new immutable score and cast bytes together, updating sourceSha256 and any source-bound edits. Never pass a cache in a snapshot. The first request prepares all voices, the second reuses both. Counts exclude capability queries and independent full reference renders. A display lyric change invalidated both voices, but explicit IPA kept their audio identical. Stored playback bypasses the cache. Do not combine cache and hybrid mode.

Two plugin instances stayed open for five revisions. Every accepted state matched fresh synthesis and the 512-frame callback output matched the state, including the short final block. A stale cast was rejected before engine contact. Stale tickets could not overwrite accepted audio. Completion still requires deactivation. The output is a complete region even for a partial synthesis. No commercial DAW, live swap or real-time synthesis test.

## ja

プロジェクトごとに1つの作業スレッドで要求を順に処理し、複数のプラグインでキャッシュを共有します。ticket の管理はインスタンスごとに分けます。編集時は元のスコアと配役のバイト列を保持したまま、新しい組を発行し、sourceSha256 と元データにひも付く編集指定も更新します。キャッシュはスナップショットに含めません。最初の要求で両声部を準備し、次の要求では両方を再利用します。表の回数は能力照会と比較用の全体合成を除きます。共有の表示歌詞を変えると両声部が部分再合成されましたが、明示したIPAが同じため音声は変わりませんでした。保存音声の再生はキャッシュを経由しません。hybrid との併用はできません。

2つのプラグインを開いたまま5つの版を検証しました。全声部の採用結果は毎回の全体合成と一致し、512フレーム単位で末尾の短いブロックまで出力が一致しました。古い配役はエンジンへの送信前に拒否し、以前の ticket からの応答も採用しません。結果の差し替えは非アクティブ時に行います。部分合成でもプラグインへ渡す音声は指定区間全体です。市販DAW、再生中の無停止差し替え、リアルタイム合成は未検証です。

## es

Use un trabajador serial por sesión y una cola de tickets por instancia. Publique juntos la partitura y el reparto inmutables, actualizando sourceSha256 y las ediciones vinculadas. Mantenga la caché fuera de las versiones. La primera petición prepara ambas voces y la segunda las reutiliza. Los recuentos excluyen consultas y referencias completas. Al cambiar el texto compartido se recalcularon ambas voces sin cambiar el audio con IPA explícito. La reproducción guardada omite la caché. No se admite combinar caché y modo híbrido.

Dos instancias abiertas durante cinco versiones coincidieron con la síntesis completa y con la salida en bloques de 512 cuadros, incluido el último bloque corto. Se rechazaron el reparto obsoleto antes de consultar el motor y los tickets anteriores. Desactive antes de aplicar el resultado. Se entrega toda la región incluso tras una síntesis parcial. Sin DAW comercial, cambio en marcha ni síntesis en tiempo real.

## zh

每个项目会话使用一个串行工作线程，实例共享缓存，各自管理 ticket。编辑后一起发布新的不可变文件和声部分配，更新 sourceSha256 和关联编辑。缓存不属于快照。首次请求准备全部声部，第二次复用两者。表中不含能力查询和独立的完整合成。共享显示歌词变化时两个声部均局部重新合成，但明确指定的 IPA 未变，音频一致。保存音频播放绕过缓存。缓存不能与 hybrid 同时使用。

两个插件实例持续打开，验证五个版本。全部结果与完整合成一致，512 帧分块输出包括末尾短块也一致。过期分配在联系引擎前被拒绝，旧 ticket 无法覆盖已接受音频。提交前必须停用。局部合成仍传输整个请求区间。未验证商业 DAW、播放中无缝切换或实时合成。
