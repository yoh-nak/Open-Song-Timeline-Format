# C++17 · singing-host/1

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/native-singing.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/native-singing.md) [![Español](../../../../../images/nav/lang-es.svg)](native-singing.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/native-singing.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/native-singing.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[C++17 OSTFP](stored-duet.md) · [CLI](../../../../../../examples/sdk/offline-singing/native_singing.cpp) · [C++](../../../../../../examples/sdk/offline-singing/singing_native.hpp) · [CPython](../../../../../../examples/sdk/offline-singing/native_singing.py) · [Test](../../../../../../examples/sdk/offline-singing/check_native_singing.py) · [Node.js](singing-host.md) · [Score](../../../../../../examples/sdk/offline-singing/duet.ostf)

~~~powershell
# Windows x64 · CPython 3.12 + headers/python312.lib · LLVM-MinGW · Node.js on PATH
$python = (Get-Command python).Source
$clang = (Get-Command clang++).Source
& $python -B -X utf8 examples/sdk/offline-singing/check_native_singing.py $clang new-output
~~~

~~~text
duet.ostf → C++17 → CPython project() → continuous.py + harmonic.mjs
                      ↓
             plan.json + owned PCM → shutdown → read() → blocks.f32

48 kHz       21000       24000         36000          60000    60480    60960
lead         | /s/       | /a/          120→60 BPM    | tail   |
lower        | silence   | /a/                        | tail            |
mix          |──────────────── 39960 frames ─────────────────────────────|
~~~

| read · startFrame | 20888 | 23964 | 35999 | 60000 | 60900 | 60960 |
|---|---:|---:|---:|---:|---:|---:|
| frames inside mix / 257 | 145 | 257 | 257 | 257 | 60 | 0 |

## ja

外部アプリが歌声を事前に合成し、再生位置に合わせて読み出す例です。上のコマンドをリポジトリまたはキットのルートから実行し、新しい出力先を指定します。図の主旋律は母音合成、下声は時刻確認用の信号です。表は各257フレームのうち音声範囲と重なる数で、無音部分も含みます。先頭を21000フレームに置き、余韻は声部ごとに保持します。

ホストが信頼できる実行ファイルと引数を声部ごとに指定します。CPythonを初期化した専用プロセスで事前検査と合成を行い、スコアやエンジンを変更したら再検査します。音声の読み出しにはPythonは不要です。DAWの共有インタープリターを終了しないでください。実DAW、プラグインABI、実時間合成、歌声の自然さは未検証です。

## en

A standalone app renders before playback. Run the command at the repository or kit root with a new output directory. The diagram shows a formant lead and a lower timing probe. Counts include silence inside each 257-frame read. Place the mix at frame 21000 and retain individual tails. Assign trusted engine commands per voice. Reinspect after edits or engine changes. Only the dedicated process owns interpreter shutdown. Never finalize a DAW's shared runtime. Playback reads need no Python. No real DAW, plug-in ABI, live synthesis or listening validation.

## es

La aplicación prepara el audio antes de reproducirlo. Ejecutar desde la raíz del repositorio o kit con una carpeta nueva. La figura muestra una voz por formantes y una señal de prueba. La tabla cuenta las muestras dentro de la mezcla en bloques de 257, incluidos los silencios. Colocar la mezcla en 21000 y conservar cada cola. Elegir comandos de confianza por voz y repetir la inspección al editar. Solo el proceso dedicado cierra su propio intérprete. La lectura posterior no requiere Python. Sin pruebas en DAW, ABI de complementos, síntesis en vivo ni evaluación auditiva.

## zh

独立应用先合成再播放。请从仓库或工具包根目录运行命令并指定新目录。图中主声部为共振峰合成，低声部为时序测试信号。表格列出每个 257 帧区块中与混音重叠的帧数，包括静音。混音起点为第 21000 帧，各声部保留独立尾音。由宿主为各声部指定可信命令，编辑后重新检查。仅独立进程可关闭自己创建的解释器，不可关闭 DAW 的共享运行时。读取已生成音频无需 Python。未验证真实 DAW、插件 ABI、实时合成或听感。

## Example interface

* `singing_example::Routes` maps UTF-8 voice IDs to argv vectors. See [the executable](../../../../../../examples/sdk/offline-singing/native_singing.cpp) for isolated initialization and absolute paths. The host owns the GIL during both calls. Keep process startup, score inspection and rendering off the audio thread.
* `inspect(const std::string& score, const Routes&) → Plan` takes exact OSTF bytes. Inspect `ready`, `id` and UTF-8 `json` before rendering. The plan includes units, IPA, note and phoneme frames, pitch curves, timing, engine IDs and unsupported events. Update engine identity when model resources change.
* `render(const std::string& score, const Routes&, const std::string& planId) → Audio` checks the plan again. Stale IDs, unsupported phones, bad replies and missing routes throw `std::runtime_error`. The example CLI returns 2 for a blocked inspection and 1 on errors. Pass an optional saved plan ID after `ROOT PYTHON NODE SCORE NEW_DIR` to check a prior selection. Use existing absolute tool paths and a fresh folder.
* `Audio::mix` and `Audio::stems.at(voiceId)` own mono 48000 Hz signed 16-bit little-endian PCM. `PCM::start` is absolute. `PCM::read(int64_t at, float* out, size_t count) → size_t` writes count floats, divides by 32768, pads outside the half-open interval with zeros and returns overlap. Supply writable storage. Keep PCM alive and immutable. No audio callback deadline tested.
* The check compiles with Windows x64 LLVM-MinGW Clang 23.1.6, CPython 3.12.14 and Node.js 24.19.0. Compare `native/*.s16le` with Node stems and `node/mix.wav`, and the plan fields with `node/plan.json`. The two paths share projection and validation. This tests language bindings and placement, not independent score parsers. No SDK export or ABI guarantee.
