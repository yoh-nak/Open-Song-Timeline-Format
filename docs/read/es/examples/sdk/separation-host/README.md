# Offline clip jobs · separation-host/1

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/separation-host/README.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/separation-host/README.md) [![Español](../../../../../images/nav/lang-es.svg)](README.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/separation-host/README.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/separation-host/README.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh)

[Source Separation 2026.12.21-rc.4](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.21-rc.4) · [C ABI](../../../../../../sdk/source-separation/include/ostf_separation.h) · [clip_job.hpp](../../../../../../examples/sdk/separation-host/clip_job.hpp) · [main.cpp](../../../../../../examples/sdk/separation-host/main.cpp) · [FEATURES.tsv](../../../../../../examples/sdk/separation-host/FEATURES.tsv)

<a id="examples"></a>
## Examples / 実装例 / Ejemplos / 示例

| English · 日本語 · Español · 简体中文 | separation-host |
|---|---|
| Separation · 分離 · Separación · 分离 | [1 C++](#en) · [2 Blocks](#blocks) · [3 WAV](#wav) |
| Sessions · セッション · Sesiones · 会话 | [4 Import](#import) · [5 Session](#session) · [6 TrackSet](#set) |
| Mix · ミックス · Mezcla · 混音 | [7 Render](#remix) · [8 Controls](#controls) · [9 Undo](#history) · [10 Cancel](#cancel) |
| Jobs · ジョブ · Tareas · 任务 | [11 Queue](#queue) · [12 Status](#status) · [13 Cancel preparation](#prepare-cancel) · [14 Clips](#clip-counts) |
| Results · 結果 · Resultados · 结果 | [15 Failure](#failure) · [16 Finish](#finish-result) · [17 Submit](#submit-result) · [18 Capacity](#queue-status) · [19 Cancel waiting](#cancel-queued) · [20 Collect](#collect) |
| Preview · 試聴 · Vista previa · 预览 | [21 Mix](#preview) · [22 Solo](#solo) · [23 A/B](#compare) |
| Quality · 品質 · Calidad · 质量 | [24 PCM16](#reconstruction) · [25 HPSS](#quality) · [26 Stereo](#stereo-quality) · [27 L/R](#interaction) · [28 A/B](#modes) |
| One WAV · 1本から比較 · Un WAV · 单个 WAV | [29 S/L/R](#prepare-modes) · [30 WAV × 2](#export-modes) · [31 Import](#import-modes) · [32 Check](#verify-modes) · [33 Range](#verify-range) · [34 Spans](#error-spans) |
| Navigation · 位置移動 · Navegación · 导航 | [35 L/R](#error-regions) |

<a id="en"></a>
## English

Build against the installed rc.4 library. Replace PREFIX with the absolute install
directory and put the compiler runtime on PATH. This host example lives outside the
release ZIP. It uses the C ABI directly and needs no Python or TypeScript package.

~~~sh
cmake -S examples/sdk/separation-host -B build-host -DCMAKE_PREFIX_PATH=PREFIX -DCMAKE_BUILD_TYPE=Release
cmake --build build-host --config Release
ctest --test-dir build-host -C Release --output-on-failure
~~~

Use one Slot per clip. On the editor thread, call begin(Method::hpss) or
begin(Method::pitch, guide) to copy a snapshot. Send the move-only Job to a worker.
Return its Completion to the editor thread for finish. Only Outcome::applied
replaces the pair. Cancellation and failure leave the current pair unchanged.
An edit clears that clip's current pair. Call edit even on undo or a change of
placement. A new job supersedes older work without waiting for it to stop.

~~~text
editor    begin A ───── edit / undo ── begin B ─── finish B ✓ ── finish A ✗
worker A       └───────────────────────────────────────────────────────┘
worker B                                    └────────────┘
~~~

~~~cpp
using namespace separation_host;
Slot slot(clip);
auto task = std::async(std::launch::async, [job = slot.begin(Method::hpss)]() mutable {
    return Slot::render(std::move(job));
});
// On the editor thread once ready, with the same live slot
auto outcome = slot.finish(task.get());
if (outcome == Outcome::applied) {
    auto both = slot.tracks(); // immutable pair at both->origin
}
~~~

Include clip_job.hpp and &lt;future&gt;. Keep the future alive and consume it after
readiness, outside audio callbacks. Keep the DLL loaded until workers finish.
Callbacks must not throw. Handle host allocation and future exceptions in the
editor without publishing a result. The test waits at a deterministic barrier.
A production UI should dispatch completion asynchronously. Use a fresh slot
when reopening a clip. Discard a completion if the slot no longer exists.
The example copies full clips and stages full outputs. It has no real-time,
DAW, plug-in format or persistent project transaction support.

<a id="ja"></a>
## 日本語

公開版rc.4をインストールし、上記の PREFIX に絶対パスを指定します。コンパイラのランタイムは PATH に追加します。この例はリポジトリにあり、公開済みZIPには含まれません。

クリップごとに Slot を用意します。編集側で begin を呼び、音声とガイドのコピーをワーカーに渡します。HPSS は Method::hpss、音高指定は Method::pitch とガイドを選びます。処理が終わったら編集側で finish を呼び、applied の場合だけ2出力をまとめて使います。再編集や移動、元に戻す操作では必ず edit を呼びます。図では後から始めた B だけが反映されます。キャンセルや失敗では直前の成功結果を保持し、編集時にはそのクリップの結果を無効にします。

閉じたクリップの結果は破棄し、開き直したら新しい Slot を使います。全ワーカーが終了するまでDLLを保持してください。音声全体をコピーするオフラインの参照例です。実DAW、プラグイン形式、プロジェクトの保存処理は対象外です。

<a id="es"></a>
## Español

Instale rc.4 y sustituya PREFIX por su ruta absoluta. El ejemplo está en el repositorio, fuera del ZIP. Use un Slot por clip. En el editor, begin copia el audio y la guía. Ejecute render en un hilo de trabajo y finish en el editor. Solo applied sustituye ambas pistas. Llame a edit al modificar, mover o deshacer. En el diagrama se aplica B y se descarta A. Un fallo o una cancelación conserva el último resultado válido. Al reabrir, cree otro Slot. Mantenga la biblioteca cargada hasta que terminen los trabajos. El ejemplo copia clips completos y funciona sin conexión. No cubre DAW, formatos de plug-in ni guardado del proyecto.

<a id="zh"></a>
## 简体中文

安装 rc.4，将 PREFIX 换成安装目录的绝对路径。示例位于仓库中，未包含在已发布的 ZIP 内。每个片段使用独立的 Slot。在编辑线程调用 begin 复制音频和引导音符，在工作线程执行 render，再由编辑线程调用 finish。仅在返回 applied 时一起替换两条音轨。编辑、移动或撤销时都要调用 edit。图中仅应用 B，丢弃 A。取消或失败会保留上一次有效结果。重新打开片段时创建新的 Slot。所有任务完成前请保持动态库处于加载状态。此离线示例复制完整片段，未验证实际 DAW、插件格式或项目保存。

Machine-assisted translations · 機械翻訳を含みます · Traducción asistida · 机器辅助翻译

<a id="blocks"></a>
## Block delivery · separation-host/2

[block_job.hpp](../../../../../../examples/sdk/separation-host/block_job.hpp) · [blocks.cpp](../../../../../../examples/sdk/separation-host/blocks.cpp) · [CMake](../../../../../../examples/sdk/separation-host/CMakeLists.txt)

~~~text
immutable source → overlapping reads → HPSS / pitch-comb
                                         ↓
                                private float files × 2
                                         ↓
editor revision → finish → applied → tracks → read(role, start, n, dst)
                         ↘ stale / failed / cancelled → discard
~~~

Use the same build commands above. The separation_blocks executable uses the
installed rc.4 callback ABI. For one clip, keep a BlockSlot on the editor thread.
Pass a Source with a stable ID, unsigned timeline origin, frame count, channels,
rate and an independently owned random-access reader. The reader must return
exactly n frames of interleaved float PCM in [−1, 1]. Repeated requests for
a frame must return identical audio. Never capture a live editor by reference.

~~~cpp
using namespace separation_host;
BlockSlot slot;
auto job = slot.begin(source, Method::hpss);
auto task = std::async(std::launch::async, [j = std::move(job)]() mutable {
    return BlockSlot::render(std::move(j), 65521);
});
// In the editor's completion handler after the future becomes ready
if (slot.finish(task.get()) == Outcome::applied) {
    auto pair = slot.tracks();
    std::vector<float> first(pair->channels);
    if (!pair->read(0, 0, 1, first.data())) throw std::runtime_error("track read");
}
~~~

Include block_job.hpp, future and stdexcept. For pitch-comb pass Method::pitch
and a nonempty vector of note spans to begin. Only render runs on a worker.
Its optional third argument receives the staged frame count and returns true
to cancel. A throw from a reader or progress function becomes an I/O failure.
The editor calls cancel to keep the prior pair, or invalidate on edit, undo or
removal to clear it. Starting another job supersedes the previous one.
A stopped job can report the entire staged length. Only finish may publish it.

Read either role at clip-relative frame offsets. Supply space for n × channels
floats. Place frame i at origin + i. Check the boolean result before consuming
any samples. File seeks and reads are serialized and unsuitable for an audio
callback. Both files close on last reference release. Reserve 8 × channels ×
frames bytes per pair plus filesystem overhead, including any older pair still
in use. Audio buffers scale with the block and algorithm context. Guide storage
scales with note count. No persistent project files are produced.

### 日本語

長尺では BlockSlot をクリップごとに用意し、変更されない入力を任意の位置から
読める Source を渡します。SDKが前後を重ねて読み込むため、同じ区間には同じ音を
返します。編集側で begin、ワーカーで render、編集側で finish を呼び、applied の
場合だけ2出力を反映します。中止は cancel、再編集・取り消し・削除は invalidate
を呼びます。read の位置はクリップ先頭からのフレーム数です。読み込み失敗時は
その区間を使いません。2出力の一時領域は1組あたり 8 × チャンネル数 × フレーム数
バイトに管理領域を加えた量です。最後の参照を解放すると消えます。オフライン専用です。

### Español

Para clips largos, use un BlockSlot por clip y una fuente inmutable con lectura
aleatoria. Ejecute render en el hilo de trabajo. En el editor, use cancel para
conservar el par anterior e invalidate al editar o deshacer. Solo applied permite
usar las dos salidas. read toma posiciones relativas al clip. Cada par temporal
requiere 8 × canales × fotogramas bytes más los gastos del sistema de archivos.
Se elimina al soltar la última referencia. Solo para uso sin conexión.

### 简体中文

每个长片段使用独立的 BlockSlot 和支持随机读取的不可变音源。在工作线程执行
render。编辑线程用 cancel 保留上一组结果，编辑或撤销时用 invalidate 清除旧结果。
仅在 finish 返回 applied 后使用两路输出。read 的位置相对于片段起点。每组临时文件
需要 8 × 声道数 × 帧数 字节及文件系统开销。释放最后一个引用后文件自动删除。仅供离线处理。

### Measured on Windows x64 / Windows x64での実測

Clang 23.1.6 · Release · installed rc.4 DLL · generated PCM · 8 kHz · block 65,521

| Method / 方式 | Channels / ch | Frames / フレーム | Writes / 書込回数 | Largest read / 最大読込フレーム | Peak error / 最大再合成誤差 |
|---|---:|---:|---:|---:|---:|
| HPSS | 1 | 1,440,037 | 22 | 69,859 | 7.45058e-9 |
| HPSS | 2 | 720,037 | 11 | 69,858 | 2.98023e-8 |
| pitch-comb | 1 | 1,440,037 | 22 | 66,903 | 9.31323e-9 |
| pitch-comb | 2 | 720,037 | 11 | 66,903 | 2.23517e-8 |

Reads include analysis context. The counts describe callback sizes, not peak
resident memory. At 48 kHz, both tracks matched the planar render exactly
over 13,037 frames when read backwards in chunks of up to 997 frames.
The three CTest cases cover both hosts and unavailable temporary storage.
No real DAW, physical disk exhaustion or non-Windows host was tested.

読み込みには解析に必要な前後の区間を含みます。表はコールバックで渡した
フレーム数で、プロセスの使用メモリは未測定です。48 kHzでは13,037フレームを
末尾側から最大997フレームずつ取り出し、両出力とも全体処理との完全一致を確認
しました。実DAW、ディスク満杯時、Windows以外の環境は未検証です。

<a id="wav"></a>
## WAV delivery · separation-host/3

[wav_host.py](../../../../../../examples/sdk/separation-host/wav_host.py) · [check_wav_host.py](../../../../../../examples/sdk/separation-host/check_wav_host.py) · [separation-result/1](../../../sdk/source-separation/README.md#separation-result)

Run from the repository root with Python 3.12 and the installed rc.4 shared library.
Replace LIBRARY with its path. On Windows add --dll-dir RUNTIME if needed.
Use a new folder for each render. The Python example calls the block C ABI
directly and imports the repository's [ctypes definitions](../../../../../../sdk/source-separation/examples/result.py).
It needs no Python SDK package or model.

~~~sh
python examples/sdk/separation-host/wav_host.py LIBRARY input.wav attacks --origin 96000
python examples/sdk/separation-host/wav_host.py LIBRARY input.wav notes --guide guide.json --block 4093
python examples/sdk/separation-host/check_wav_host.py LIBRARY
~~~

Example guide.json for a 48 kHz source of at least 24,000 frames

~~~json
[{"start_frame":0,"frames":24000,"frequency_hz":220}]
~~~

~~~text
PCM16 WAV → snapshot → overlapping reads → two float tracks → one shared scale
                                                            ↓
source + guide check → publish folder ← result.json + two PCM16 WAVs
~~~

Without a guide the roles are harmonic and percussive. A guide selects
pitched-target and residual. Import each file at its input_start on the original
sample clock. Check the WAV hashes and original file input_sha256. To recover
the amplitude before quantization, divide signed PCM16 samples by pcm16_scale.
Both roles share one scale. The output preserves audio length and placement,
not ancillary RIFF chunks. Use a host that reads 64-bit frame integers exactly.

The source is copied to scratch storage using 64 KiB reads. Reserve the source
file size plus 12 bytes per channel per frame and filesystem overhead. The
block size (1–65536 frames) limits writes. Input reads include context.
The optional Python progress(staged, total) callback can return true to cancel
at a block boundary. The original file is hashed again before publication and
the guide bytes and file revisions are checked. Keep exclusive control of the
destination and serialize edits at final handoff. These checks do not lock
external writers or detect every possible edit followed by an exact restore.
A folder rename publishes closed files together. No DAW project is modified.

### 日本語

リポジトリ直下で上のコマンドを実行します。LIBRARY を公開版rc.4の共有ライブラリの
パスに置き換えます。入力はモノラルまたはステレオのPCM16 WAVです。ガイドなしでは
調波成分と打楽器成分、音高ガイド付きでは指定音高の成分と残差を保存します。
出力先には未作成のフォルダーを指定してください。result.json の input_start に
2本を同じ開始位置で配置します。元の振幅に換算するには符号付き整数のサンプル値を
共通の pcm16_scale で割ります。入力のコピーに加え、チャンネルごとに1フレーム
12バイトと管理領域が必要です。保存直前に入力とガイドを再確認します。外部の書き込みは
ロックしないため、最終反映時の編集と保存先の管理はホスト側で行います。

### Español

Use una carpeta nueva y una entrada WAV PCM16 mono o estéreo. Sin guía se
guardan las componentes armónica y percusiva. Con guía se guardan el objetivo
tonal y el residuo. Coloque ambas pistas en input_start y divida las muestras
enteras por pcm16_scale. Reserve espacio para la copia original y 12 bytes por
canal y fotograma. Se comprueban fuente y guía al final. El anfitrión debe
serializar la publicación y controlar la carpeta de destino.

### 简体中文

输入为单声道或立体声 PCM16 WAV，输出目录必须尚不存在。无引导时保存谐波与打击
成分，有引导时保存目标音高成分与残差。将两条音轨放在 input_start，整数采样值除以
pcm16_scale 可换算振幅。除输入副本外，每声道每帧需预留 12 字节及文件系统开销。
发布前会复核输入和引导文件。宿主应控制目标目录并同步最后的编辑与发布操作。

### Replay evidence / 再現試験

On Windows x64 with Python 3.12.14 and the installed rc.4 DLL, the CLI produced
byte-identical WAVs to the whole-clip example for both methods, mono and stereo
at 48 kHz (70,037 frames, 4,093-frame blocks). Peak reconstruction error after
PCM16 conversion was 3.141 × 10⁻⁵ or less. Add --takes DIRECTORY to the check
command for the four [pinned MIT recordings](../../../../../../sdk/source-separation/tests/other-voices.json)
(Human Voice Dataset, Copyright © 2014 vocobox). All eight 44.1 kHz renders
matched the reference hashes. These compare delivery, not separation quality.

48 kHzの合成音4条件と44.1 kHzの歌声8条件で一括処理と一致しました。
途中・最終ブロックのキャンセル、入力・ガイドの変更、WAVの欠損、メタデータ・
2本目の保存失敗、既存出力先の計8条件で、不完全な結果は公開されませんでした。

<a id="import"></a>
## Pair placement · separation-host/4

[track_import.py](../../../../../../examples/sdk/separation-host/track_import.py) · [check_track_import.py](../../../../../../examples/sdk/separation-host/check_track_import.py) · [WAV export](#wav)

Use the folders from the commands above. Supply the source and the intended
timeline origin independently of the manifest. Only the test needs the DLL.
Run from the repository root with Python 3.12.

~~~sh
python examples/sdk/separation-host/track_import.py input.wav attacks --origin 96000
python examples/sdk/separation-host/track_import.py input.wav notes --origin 0 --guide guide.json
python examples/sdk/separation-host/check_track_import.py LIBRARY
~~~

The CLI loads both tracks, prints their roles, positions, lengths, channels and
rate, then closes the timeline. To retain them in an offline editor, use the
following sequence with pathlib.Path arguments and a worker executor.

~~~python
from track_import import Timeline, prepare
timeline = Timeline(source, origin, guide_path)  # None for HPSS
future = executor.submit(prepare, timeline.begin(), folder)
# After completion on the serialized host thread
with future.result() as pending:
    timeline.commit(pending)
first_role, second_role = timeline.tracks  # two roles, each contains all channels
first_frame = first_role.read(origin, 1)
timeline.close()
~~~

~~~text
host selection + result.json + two WAVs
                  ↓ validate and copy
pending pair → commit → role 0  [origin, origin + frames)
                      → role 1  [origin, origin + frames)
~~~

begin() supersedes older requests. Call cancel() on edits, undo or removal.
commit() rechecks the source and guide, then replaces one pair. A failed
import leaves the previous pair available. A successful replacement or close()
ends its lifetime. Read absolute integer frames, receiving interleaved floats
with the shared PCM16 scale undone. Serialize reads, commits and close. Reserve
temporary storage for the source, both tracks and any previous pair. Keep
external edits serialized at handoff. This session is temporary and does not
write a DAW project. The host trusts the producer. Hashes, roles, clocks and
reconstruction check consistency, not authenticity or musical isolation.
Only the two rc.4 methods exported by wav_host.py are accepted. Missing source
hashes, malformed or stale pairs raise ValueError or file/decoder errors.

### 日本語

上のコマンドで保存したフォルダーを指定します。元のWAV、ホストが把握している
開始フレーム、音高指定時のガイドを別に渡します。検証後に2トラックを同時に配置し、
失敗した場合は前の2トラックを保持します。図の2行は左右のチャンネルではなく、
それぞれが全チャンネルを含む分離結果です。read にはタイムライン上の絶対フレームを
指定します。編集や取り消しの際は cancel を呼び、反映時は外部の変更と読み出しを
直列化します。確認用の一時コピーを使い、終了時に close で解放します。参照ホスト内の
配置までが対象です。実DAWのプロジェクトには書き込みません。

### Español

Indique el WAV de origen, la posición inicial y, si procede, la guía. El editor
valida ambas pistas antes de sustituir el par. Use posiciones absolutas al leer.
Llame a cancel al editar y a close al terminar. Las copias son temporales y no
se guarda un proyecto de DAW.

### 简体中文

单独提供源 WAV、时间线起始帧和可选的音高引导文件。两条音轨均通过验证后才一起替换，
失败时保留原有音轨。读取时使用绝对帧位置。编辑时调用 cancel，结束时调用 close。
示例仅使用临时副本，不写入实际 DAW 工程。

<a id="session"></a>
## Save and reopen · separation-host/5

[track_session.py](../../../../../../examples/sdk/separation-host/track_session.py) · [check_track_session.py](../../../../../../examples/sdk/separation-host/check_track_session.py) · [Pair placement](#import)

Use the folders created in [WAV delivery](#wav). The save and open commands
use the Python standard library and this repository. Only the test needs the
installed separation library. Select a new destination each time.

~~~sh
python examples/sdk/separation-host/track_session.py save input.wav attacks components-session --origin 96000
python examples/sdk/separation-host/track_session.py save input.wav notes notes-session --origin 0 --guide guide.json
python examples/sdk/separation-host/track_session.py open notes-session
python examples/sdk/separation-host/check_track_session.py LIBRARY
~~~

~~~text
Timeline.commit → save_session(timeline, destination) → new folder
    session.json       format, integer origin and JSON digests
    source.wav         original PCM16 WAV bytes
    result.json        unchanged placement, roles, scale and audio digests
    guide.json         original guide bytes when pitch-guided
    two role WAVs      harmonic + percussive / pitched-target + residual
folder → open_session(folder) → verified Timeline → Track.read(origin, frames)
~~~

The host retains the source snapshot until replacement or close. Save copies
the last committed pair, including unknown result metadata. It never follows
the original input paths. Move the whole folder to relocate it. The host checks
the JSON digests, WAV hashes, sample clocks and reconstruction on reopen.
Serialize saves and edits, and control the output directory exclusively.
Files are staged beside the destination and renamed together. File errors or
invalid content raise exceptions. Always close the timeline when finished.

~~~python
from track_session import open_session, save_session
candidate = open_session(folder)  # keep the existing session if validation fails
try:
    first, second = candidate.tracks
    first_frame = first.read(first.start, 1)
    save_session(candidate, new_folder)
finally:
    candidate.close()
~~~

The local separation-host-session/1 folder holds one pair. It includes the
original recording. Check permission before sharing. Allow disk space for the
three WAVs in temporary storage and again in the destination. No crash recovery,
authenticity guarantee, OSTFP serialization or DAW project write is implied.

### 日本語

[WAVの書き出し](#wav)で作ったフォルダーを上の save に指定します。
新しい保存先には元の録音も含まれるため、共有前に利用条件を確認してください。
音高指定時は元のガイドも含めます。フォルダーごと移動すれば、元の場所や分離用DLLに
依存せず open で復元できます。復元時はファイルのハッシュ、フレーム位置、再合成を
再確認します。検証後にだけ使用中のセッションと入れ替え、不要になったら close を呼びます。

配置済みの1組を保存する参照例です。既存の保存先には上書きしません。保存時は
一時領域と保存先のそれぞれにWAV 3本分と管理領域を確保してください。停電復旧や
真正性の保証、OSTFPや実DAWのプロジェクトへの保存は対象外です。

### Español

Use save con una carpeta nueva y mueva la carpeta completa. Incluye la grabación
original, ambas pistas y la guía cuando corresponda. open verifica los archivos
antes de devolver la sesión. Mantenga la sesión anterior hasta que termine la
validación. Cierre la sesión con close. El ejemplo guarda un solo par y no
escribe un proyecto de DAW ni OSTFP.

### 简体中文

用 save 保存到新目录，移动时请保留整个目录。目录中包含原始录音、两条音轨和可选的
音高引导文件。open 验证文件后才返回会话。验证成功前保留当前会话，用完后调用 close。
此示例仅保存一对音轨，不写入实际 DAW 工程或 OSTFP。

<a id="set"></a>
## Multiple placements · separation-host/6

[track_set.py](../../../../../../examples/sdk/separation-host/track_set.py) · [check_track_set.py](../../../../../../examples/sdk/separation-host/check_track_set.py) · [Single pair](#session)

Use two saved sessions at the same rate. The CLI takes an ID, an absolute
start frame and a session directory for each clip. The example below assumes
48 kHz. Only the test command needs the installed rc.4 library.

~~~sh
python examples/sdk/separation-host/track_set.py save song-set --rate 48000 --clip A 0 components-session --clip B 10000 notes-session
python examples/sdk/separation-host/track_set.py open song-set
python examples/sdk/separation-host/check_track_set.py LIBRARY
~~~

~~~python
from pathlib import Path
from track_set import TrackSet
song = TrackSet.open(Path("song-set"))
try:
    song.move("B", 12000)
    blocks = song.read(11000, 4096)
    song.save(Path("song-revision"))
finally:
    song.close()
~~~

Each placement keeps its original source frame and an independent current
position. move shifts both roles together. read(start, frames) returns only
intersections with the half-open window, in placement order then role order.
Block.offset counts frames from the window start. Block.pcm contains interleaved
floats with the shared file gain undone. Gaps return no samples. Mix and pan
in the host. Keep operations serialized outside the audio callback.

Measured fixture, relative to frame 18,014,398,509,482,021 at 48 kHz.
The ranges include the left boundary and exclude the right one.

~~~text
A       mono HPSS         [     0,  70037)
B       stereo pitch-comb [ 10000,  80037)
A-copy  mono HPSS         [ 70046, 140083)
~~~

The Windows x64 test compared every sample in 4,093-frame windows against
the original pairs, moved the saved folder and checked rejection of a damaged
second pair. The separation-host-set/1 directory holds set.json and numbered
single-pair sessions. IDs never select filesystem paths. Each placement stores
its own source and both WAVs, even for repeated audio. Keep exclusive access
to a new destination. Open a replacement before closing the current set.
A failed open leaves the current set untouched. No resampling, real-time
playback, native DAW project or OSTFP writing is included.

### 日本語

同じサンプルレートの保存済みセッションを、クリップID、配置フレーム、フォルダーの順に
指定します。move で2出力を一緒に移動しても分離時の開始位置は変わりません。図は
48 kHzで検証した3組の相対位置です。終了フレームは区間に含みません。read は指定区間と
重なる部分だけを返します。offset は読み出し区間の先頭からのフレーム数、pcm は
チャンネル交互の浮動小数点サンプルです。ミックスはホスト側で行います。

各配置に元音源と2出力が含まれ、同じ音源を複数回配置すると保存容量も増えます。
保存先は新規フォルダーを指定してください。新しいセットを開けた後で古いセットを
閉じます。自動リサンプリング、実DAW、OSTFPへの書き込みは対象外です。

### Español

Use sesiones con la misma frecuencia de muestreo. Cada ID identifica un par.
move desplaza ambas pistas sin cambiar el origen. read devuelve las intersecciones
sin mezclarlas. offset se mide en fotogramas desde el inicio de la ventana.
Cada carpeta nueva guarda las fuentes y ambas pistas por posición. Abra el nuevo
conjunto antes de cerrar el anterior. No se escribe un proyecto DAW ni OSTFP.

### 简体中文

各组必须使用相同采样率。每个片段 ID 对应两条音轨。move 同时移动两条音轨并保留原始
起点。read 只返回与指定区间重叠的部分，不混音。offset 是相对读取窗口起点的帧数。
每次放置都保存源音频及两路输出。请使用新目录，成功打开新集合后再关闭旧集合。
不写入实际 DAW 工程或 OSTFP。

<a id="remix"></a>
## separation-host/7 · Offline mix / 再ミックス / Mezcla / 混音

[remix.py](../../../../../../examples/sdk/separation-host/remix.py) · [check_remix.py](../../../../../../examples/sdk/separation-host/check_remix.py) · [TrackSet](#set)

```sh
python examples/sdk/separation-host/remix.py song-set mix.wav 0 80037 --gain A harmonic 0.5 --mute A percussive
python examples/sdk/separation-host/check_remix.py LIBRARY
```

```text
A harmonic   × 0.5 ─┬─ L + B pitched-target L + B residual L → mix.wav L
                    └─ R + B pitched-target R + B residual R → mix.wav R
A percussive × 0   (mute)
```

`remix.render(timeline, destination, start, frames, gains=(), *, block=4093, progress=None) -> float`

**English** — Use the saved set above with mono A and stereo B. The last two numbers
select the first frame and length. The return value is the absolute sample peak.
Each (clip ID, role, linear gain) defaults to unity. Zero mutes. Mono feeds both
channels equally, gaps are silent. Settings apply only to this render.
Use blocks of 1–65536 frames and a new Path on a filesystem supporting hard links.
Unknown or duplicate tracks, negative or nonfinite gain and oversized RIFF raise
ValueError. Float overflow or I/O errors abort export. The stereo float32 WAV
can exceed ±1. Check the peak before playback. No limiter or resampling.

**日本語** — 上のセットでAをモノ、Bをステレオとした例です。開始フレームと長さを指定し、
左右を通した絶対ピークを取得します。クリップIDと出力名ごとに線形倍率を指定します。
既定は1、0でミュートです。モノは左右に同じ値を送り、空白は無音になります。設定は今回の出力だけに適用します。
分割幅は1～65536フレームです。ハードリンク対応の保存先に新規ファイルを指定します。
不明または重複するトラック、負の倍率や非有限値、RIFF上限超過はValueErrorになります。
浮動小数点の範囲超過や入出力エラー時は書き出しを中止します。リミッターやリサンプリングはありません。
ステレオfloat32 WAVの値は±1を超える場合があるため、再生前にピークを確認してください。

**Español** — Indique inicio y duración en fotogramas. A mono alimenta ambos canales,
B conserva el estéreo. Los huecos son silencio. El nivel lineal por ID y salida vale
1 por defecto y 0 silencia solo en esta mezcla. Use bloques de 1 a 65536 y una ruta
nueva con enlaces físicos. Se rechazan pistas desconocidas o repetidas, niveles negativos
o no finitos y tamaños fuera de RIFF. Los errores de lectura o desbordamiento abortan
la exportación. Compruebe el pico absoluto devuelto antes de escuchar el WAV float32
estéreo sin limitador ni remuestreo. Puede superar ±1.

**简体中文** — 指定起始帧和帧数。单声道 A 同时送入左右声道，B 保持立体声，空白处补零。
按片段 ID 和输出名设置线性增益，默认 1，0 为静音，仅本次生效。每块 1 至 65536 帧。
请在支持硬链接的文件系统中指定新文件。拒绝未知或重复的音轨、负数或非有限增益以及超出
RIFF 限制的长度。溢出或读写失败时中止导出。立体声 float32 WAV 不限幅、不重采样，
可能超出 ±1，播放前请检查返回的绝对峰值。

<a id="controls"></a>
## separation-host/8 · Saved mix / ミックスの保存 / Mezcla guardada / 保存混音

[track_set.py](../../../../../../examples/sdk/separation-host/track_set.py) · [remix.py](../../../../../../examples/sdk/separation-host/remix.py) · [check_controls.py](../../../../../../examples/sdk/separation-host/check_controls.py) · [TrackSet](#set)

```sh
python examples/sdk/separation-host/track_set.py edit song-set muted --gain A harmonic 0.25 --mute A harmonic
python examples/sdk/separation-host/track_set.py edit muted restored --unmute A harmonic
python examples/sdk/separation-host/remix.py restored restored.wav 0 80037
python examples/sdk/separation-host/check_controls.py LIBRARY
```

```text
A harmonic    0.25 × mute → 0    → move +83 frames → save → open → unmute → 0.25
B harmonic    1.00        → 1.00 → unchanged       → save → open →          1.00
```

`TrackSet.set_control(clip_id, role, **changes) -> None` · `TrackSet.control(clip_id, role) -> Control`

**English** — Set gain, muted or both. A keeps its gain while muted. B can use the same
recording independently. Unknown tracks, invalid gains (see above) and non-boolean mute
raise ValueError without changing either field. read returns the original tracks.
Temporary render gains replace saved gains but never cancel mute.
Save to a new folder. Default controls use separation-host-set/1 (gain 1, mute off).
Custom settings use separation-host-set/2 with both roles required for every clip.
Older readers reject /2. Reset all controls to defaults to save /1 again.

**日本語** — gain と muted は片方ずつでも同時でも変更できます。同じ録音を使うBには
影響しません。存在しない出力、不正な倍率（上記参照）、真偽値以外の muted は
ValueError となり、両方の設定を保持します。read は元の分離音を返します。
書き出し時の一時倍率は保存した倍率に優先しますが、ミュートは維持します。
保存先は新規フォルダーです。全出力が倍率1、ミュート解除なら従来の /1 で保存します。
変更時は各クリップの両出力の設定を必須とする /2 で保存します。旧版で開くには
全設定を既定値に戻して別途保存してください。

**Español** — Cambie gain y muted juntos o por separado. B conserva sus ajustes aunque
use el mismo audio. Una pista desconocida, un nivel inválido o un silencio no booleano
provocan ValueError sin modificar nada. read devuelve las pistas originales. El nivel
temporal sustituye al guardado y respeta el silencio. Guarde en otra carpeta. Con nivel 1
y silencio desactivado en todas las pistas se escribe /1. En otro caso se escribe /2
con ambas salidas por clip. Para lectores antiguos restablezca los valores iniciales.

**简体中文** — gain 和 muted 可以单独或一起修改。即使 B 使用同一录音也不受影响。
未知音轨、无效增益或非布尔静音值会触发 ValueError，原设置保持不变。read 返回原始分离音轨。
临时增益覆盖保存的增益，但不会取消静音。请保存到新目录。所有输出均为增益 1 且未静音时
保存为 /1，否则保存为 /2，每个片段必须包含两路设置。旧版无法读取 /2，请恢复默认值后另存。

<a id="history"></a>
## separation-host/9 · Mix history / 編集履歴 / Historial / 编辑历史

[track_set.py](../../../../../../examples/sdk/separation-host/track_set.py) · [check_history.py](../../../../../../examples/sdk/separation-host/check_history.py) · [Saved mix](#controls)

`TrackSet.edit_controls(edits) -> bool` · `TrackSet.undo_controls() -> bool` · `TrackSet.redo_controls() -> bool`

Run in the example directory with the [two placements](#set).

```python
from pathlib import Path
from track_set import TrackSet

song = TrackSet.open(Path("song-set"))
try:
    changed = song.edit_controls({
        ("A", "harmonic"): {"gain": 0.25},
        ("B", "residual"): {"gain": 0.4, "muted": True},
        ("B", "pitched-target"): {"gain": 0.5},
    })
    if changed:
        song.undo_controls()
        song.redo_controls()
finally:
    song.close()
```

```text
                      edit    undo    redo
A harmonic       1 → 0.25  →  1   →  0.25
B residual       1 → mute  →  1   →  mute (gain 0.4)
B pitched-target 1 → 0.50  →  1   →  0.50
```

`python check_history.py LIBRARY`

**English** — Map each (clip ID, role) to gain, muted or both. Invalid targets or fields
raise ValueError without changing controls or history. False means no change or no
available step. Only a real edit clears redo. Single set_control calls count too.
The last 128 mix steps stay in memory. Moves are independent. Reopening restores
the saved mix with empty history.

**日本語** — クリップIDと出力名の組ごとに gain と muted の一方または両方を指定します。
対象や値が不正なら ValueError となり、設定も履歴も変わりません。変更がない場合や
戻す操作がない場合は False を返します。実際に変更したときだけ、やり直し履歴を消します。
set_control を含め直近128回分をメモリーに保持します。音量を戻してもクリップの位置は
変わりません。開き直すと保存時の設定から始まり、履歴は空になります。

**Español** — Indique gain o muted, o ambos, por ID y salida. Un destino o valor inválido
produce ValueError sin cambios. False indica que nada cambió o no hay pasos disponibles.
Solo un cambio real borra la opción de rehacer. Se guardan en memoria 128 pasos, incluido
set_control. Las posiciones no cambian. Al abrir se recupera la mezcla sin historial.

**简体中文** — 按片段 ID 和输出名设置 gain、muted 或两者。目标或值无效时抛出 ValueError，
设置和历史不变。无变化或无可用步骤时返回 False。只有实际修改才会清空重做记录。
内存保留最近 128 步，包括 set_control。撤销不改变片段位置。重新打开时恢复已保存的混音，历史为空。

<a id="cancel"></a>
## separation-host/10 · Cancel export / 出力の中断 / Cancelar / 取消导出

[remix.py](../../../../../../examples/sdk/separation-host/remix.py) · [check_remix_cancel.py](../../../../../../examples/sdk/separation-host/check_remix_cancel.py) · [Mix](#remix)

```sh
python examples/sdk/separation-host/remix.py song-set preview.wav 0 70116 --progress --cancel-file stop.flag
python examples/sdk/separation-host/check_remix_cancel.py LIBRARY
```

```python
from pathlib import Path
from track_set import TrackSet
from remix import render, RemixCancelled

def progress(done, total):
    print(done, total)
    return done >= 8186

song = TrackSet.open(Path("song-set"))
try:
    render(song, Path("try.wav"), 0, 70116, progress=progress)
except RemixCancelled:
    print("Cancelled")
finally:
    song.close()
```

```text
0 / 70116 → 4093 / 70116 → 8186 / 70116 → cancel → no WAV
0 / 70116 → 4093 / 70116 → … → 70116 / 70116 → close → link → peak
```

**English** — Run on a worker. progress(done, total) runs synchronously before the first
read and after each block. Counts are frames relative to the export window. Return
true to raise RemixCancelled (InterruptedError), even at the final count. Other callback
errors propagate. Do not edit or close the set in the callback. Only a successful return
confirms publication. The CLI reports counts on stderr and exits 130 if the marker
exists at a check. The caller owns the marker. Use a fresh path for each job.

**日本語** — ワーカー上で実行します。初回読み出し前と各ブロックの書き込み後に、
出力区間内の処理済みフレーム数と総数を同期通知します。最後の通知でも真を返すと
RemixCancelled（InterruptedError）で中断します。通知内の例外は呼び出し側に伝わります。
通知中はセットを編集したり閉じたりしないでください。出力の確定は正常終了で判断します。
CLIは標準エラーに進捗を表示し、確認時に指定ファイルが存在すると終了コード130で中断します。
停止用ファイルは呼び出し側で管理し、処理ごとに別のパスを指定してください。

**Español** — En un hilo de trabajo, progress recibe los fotogramas procesados y totales
antes de leer y tras cada bloque. Devolver verdadero lanza RemixCancelled incluso al final.
Las excepciones se propagan. No modifique ni cierre el conjunto al recibir avisos.
Solo el retorno normal confirma el archivo. La CLI informa por stderr y sale con 130 si
detecta el marcador. Gestione una ruta de marcador distinta por trabajo.

**简体中文** — 在工作线程中运行。首次读取前及每块写入后，同步通知导出区间的已处理帧数和总帧数。
即使在最后一次通知时返回真也会触发 RemixCancelled。回调异常向上传递。回调内请勿编辑或关闭集合。
正常返回后才算导出成功。命令行向标准错误输出进度，检测到标记文件时以 130 退出。
调用方应为每个任务管理独立的标记文件路径。

<a id="queue"></a>
## separation-host/11 · Background export / 非同期出力 / Exportación en segundo plano / 后台导出

[mix_queue.py](../../../../../../examples/sdk/separation-host/mix_queue.py) · [check_mix_queue.py](../../../../../../examples/sdk/separation-host/check_mix_queue.py) · [Saved set](#set)

`MixQueue(timeline, folder)` · `submit(destination, start, frames) -> Job` ·
`cancel(job) -> None` · `finish(job) -> str` · `close() -> None` · `TrackSet.revision -> int`

```python
from pathlib import Path
import time
from mix_queue import MixQueue
from track_set import TrackSet

folder = Path("song-set")
song = TrackSet.open(folder)
queue = MixQueue(song, folder)
try:
    song.set_control("A", "harmonic", gain=0.5)
    job = queue.submit(Path("background.wav"), 0, 70116)
    while (state := queue.finish(job)) == "pending":
        time.sleep(0.02)
    print(state)
finally:
    queue.close()
    song.close()
```

```text
editor   submit A → edit → undo → finish A (stale) → submit B → finish B (published)
worker      └── open → render → stage ──┘               └── open → render → stage ──┘
```

`python check_mix_queue.py LIBRARY`

**English** — Poll from the creating editor thread, e.g. on a timer. This console
example sleeps between polls. One worker reopens the saved set per job and applies
current positions and controls captured at submit. Keep the same ordered clips and
save a new set after adding audio. Up to eight outstanding jobs, one per new path.
Call finish until published, stale or cancelled. Any real edit, including undo,
increments revision and invalidates earlier work. Errors propagate from finish.
Consumed tickets raise KeyError. close cancels, waits and discards unpublished files.
Cancellation is cooperative, including during [input verification](#prepare-cancel). Use offline only.

**日本語** — 作成した編集スレッドからタイマーなどで finish を呼びます。上の例は端末用です。
ワーカー1本が依頼ごとに保存済みセットを開き、依頼時の配置と音量・ミュートを反映します。
クリップと順序は保存時と同じにします。追加後は別途保存し、新しいキューを作ります。
同時に保持できるのは別々の新規出力先で最大8件です。pending の間は再確認し、
published（確定）、stale（編集で失効）、cancelled（中断）で終了します。
Undoを含む変更で revision が進みます。処理エラーは finish で伝わり、使用済みの依頼は
KeyError になります。close は中断を要求し、終了を待って未確定の出力を破棄します。
[入力検証中の中断](#prepare-cancel)にも対応します。オフライン専用です。

**Español** — Consulte finish con un temporizador en el hilo creador. Un trabajador abre
el conjunto guardado y aplica las posiciones y niveles capturados. Conserve los clips
en orden y vuelva a guardar tras añadir audio. Hasta ocho trabajos con rutas nuevas
distintas. pending continúa hasta published, stale o cancelled. Editar o deshacer
invalida trabajos anteriores. finish propaga errores y reutilizar un ticket da KeyError.
close cancela, espera y descarta resultados pendientes. Se puede cancelar durante
la [verificación](#prepare-cancel). Solo sin conexión.

**简体中文** — 在创建队列的编辑线程上定时调用 finish。单个工作线程重新打开保存的集合并应用提交时的
位置和混音设置。保持片段与顺序不变，添加音频后重新保存并新建队列。最多八个任务，各用不同的新路径。
pending 时继续查询，直到 published、stale 或 cancelled。编辑或撤销会使旧任务失效。
finish 传递错误，重复使用已消费的任务会触发 KeyError。close 请求取消、等待并丢弃未发布的输出。
[验证输入时](#prepare-cancel)也可取消。仅供离线使用。

<a id="status"></a>
## separation-host/12 · Job status / 処理状況 / Estado del trabajo / 任务状态

[mix_queue.py](../../../../../../examples/sdk/separation-host/mix_queue.py) · [check_mix_status.py](../../../../../../examples/sdk/separation-host/check_mix_status.py) · [MixQueue](#queue)

`MixQueue.status(job) -> JobStatus` · `phase: str` · `staged_frames: int` ·
`total_frames: int` · `stale: bool` · [Clip counts / 検証件数](#clip-counts)

```python
def poll(queue, job):
    view = queue.status(job)
    print(view.phase, view.staged_frames, view.total_frames, view.stale)
    if view.phase in ("ready", "failed", "cancelled"):
        return queue.finish(job)
    return "pending"
```

```text
queued → preparing → rendering (0 → 4093 → … → 2880000) → ready → finish
                     cancelling → cancelled                        ├─ published
                     failed → finish → exception                   └─ stale
```

`python check_mix_status.py LIBRARY`

**English** — Call poll on the editor timer until it stops returning pending or raises.
status takes an immutable snapshot without consuming the job. Counts cover the requested
window, including silence. Polls may skip blocks. Even a full count or ready does not
publish a WAV. stale tracks edits independently of the worker phase. finish checks again
and can still fail, for example if another writer created the file. After consumption
status raises KeyError. Use the creating thread while the queue is open.

**日本語** — 編集スレッドのタイマーから poll を呼び、pending の間だけ繰り返します。
status はジョブを消費せず、その時点の値を返します。フレーム数は無音を含む指定区間内の値です。
照会間隔によっては途中の値を飛ばします。全フレーム処理済みでも ready でも出力は未確定です。
stale は処理段階とは独立して編集による失効を示します。finish が再確認し、保存先の競合などは
例外で通知します。確定・破棄後の再照会は KeyError になります。キューを作成したスレッドで、
閉じる前に使ってください。

**Español** — Llame a poll desde el hilo creador mientras devuelva pending. status
devuelve una captura inmutable sin consumir el trabajo. Cuenta el intervalo con silencios
y puede saltar bloques. Ni el total ni ready publican el WAV. stale indica si hubo
ediciones. finish lo comprueba de nuevo y puede lanzar una excepción por conflicto.
Después de consumir el trabajo, status lanza KeyError.

**简体中文** — 在创建队列的编辑线程上定时调用 poll，仅在返回 pending 时继续。
status 返回不可变快照，不消耗任务。帧数包括所选区间内的静音，轮询可能跳过部分块。
达到总帧数或 ready 时仍未发布 WAV。stale 独立表示编辑导致的失效。finish 再次检查，
遇到文件冲突等情况会抛出异常。任务被消费后再查询会触发 KeyError。

<a id="prepare-cancel"></a>
## separation-host/13 · Cancel preparation / 準備中の中断 / Cancelar la preparación / 取消准备

[mix_queue.py](../../../../../../examples/sdk/separation-host/mix_queue.py) · [check_prepare_cancel.py](../../../../../../examples/sdk/separation-host/check_prepare_cancel.py) · [Status](#status)

```python
def stop_export(queue, job):
    queue.cancel(job)
    return queue.finish(job)
```

```text
preparing → cancelling → cancelled → finish → cancelled
              0 staged frames                 no WAV
```

`python check_prepare_cancel.py LIBRARY`

**English** — Use the existing cancel call on the editor thread. If finish returns pending,
poll again with the [status example](#status). Verification checks the stop request between
64 KiB digest blocks and 8192-frame reconstruction blocks. It releases previously opened
pairs and partial snapshots. A pending file read or JSON parse can still delay cancellation.
This does not guarantee a maximum response time. No change to the saved set or ABI.

**日本語** — 編集スレッドで従来の cancel を呼びます。finish が pending を返したら
[状態照会の例](#status)で確認を続けます。音源のコピーとハッシュ照合は64 KiBごと、
再合成の検証は8,192フレームごとに停止要求を確認します。中断時は検証済みの組も含め、
ワーカーが作った一時ファイルを解放します。実行中の読み取りやJSON解析の終了を待つ場合があり、
応答時間の上限は保証しません。保存形式とABIは従来どおりです。

**Español** — Llame a cancel desde el editor. Si finish devuelve pending, siga
[consultando](#status). Se comprueba la cancelación entre bloques de 64 KiB al verificar
los archivos y de 8192 fotogramas al comparar la reconstrucción. Se liberan los archivos
temporales de todos los pares. Una lectura o el análisis de JSON pueden retrasar la
cancelación sin plazo garantizado. No cambia el formato ni la ABI.

**简体中文** — 在编辑线程调用 cancel。如果 finish 返回 pending，请继续[查询](#status)。
文件复制和哈希校验每 64 KiB 检查一次，重建验证每 8192 帧检查一次。取消时释放工作线程
创建的临时文件，包括已验证的音轨组。正在执行的读取或 JSON 解析可能延迟取消，
不保证响应时间上限。保存格式和 ABI 不变。

<a id="clip-counts"></a>
## separation-host/14 · Verified clips / 検証済みクリップ / Clips verificados / 已验证片段

[mix_queue.py](../../../../../../examples/sdk/separation-host/mix_queue.py) · [check_prepare_cancel.py](../../../../../../examples/sdk/separation-host/check_prepare_cancel.py) · [check_mix_status.py](../../../../../../examples/sdk/separation-host/check_mix_status.py)

`JobStatus.verified_clips: int` · `JobStatus.total_clips: int`

```python
def progress_label(queue, job):
    view = queue.status(job)
    return (f"{view.phase}  {view.verified_clips}/{view.total_clips} clips  "
            f"{view.staged_frames}/{view.total_frames} frames")
```

```text
preparing    1/2 clips      0/70116 frames
cancelled    1/2 clips      0/70116 frames
retry → ready 2/2 clips  70116/70116 frames
```

```sh
python check_prepare_cancel.py LIBRARY
python check_mix_status.py LIBRARY
```

**English** — Poll from the editor as in the [status example](#status). Count all placements
captured at submission, including repeated audio and clips outside the export window.
Both outputs count together after verification against the saved index and the editor
snapshot. A cancelled or failed job retains the last completed count until finish.
These appended fields default to zero for older four-argument constructors. Use actual
queue snapshots for progress. Clip counts do not estimate time or confirm publication.

**日本語** — [状態照会の例](#status)と同様に編集スレッドから取得します。母数は依頼時の
全配置数で、同じ録音の再配置や書き出し区間外のクリップも含みます。両出力を検証し、
保存した索引と依頼時の情報に一致した組を1件と数えます。中断・失敗時も finish まで
検証済み件数を参照できます。従来の4引数で JobStatus を作ると追加項目は0になります。
表示にはキューが返す値を使います。件数から残り時間や出力の確定は判断できません。

**Español** — Consulte el estado desde el editor. Se cuentan todas las posiciones al enviar
el trabajo, incluso repeticiones y clips fuera del intervalo. Cada par cuenta una vez tras
verificar ambas salidas, el índice y los datos del editor. Si se cancela o falla, el recuento
se conserva hasta finish. Con cuatro argumentos los campos nuevos valen cero. Use el estado
de la cola. El recuento no predice el tiempo ni confirma la publicación.

**简体中文** — 在编辑线程查询状态。总数包括提交时的所有片段位置，包括重复放置和导出范围外的片段。
两路输出均通过验证且与保存的索引和提交时的编辑信息一致后计为一组。取消或失败时保留已验证数，
直到调用 finish。使用原有四个参数构造时新增字段默认为零。请使用队列返回的状态。
片段数不能用于估算剩余时间或确认文件已发布。

<a id="failure"></a>
## separation-host/15 · Failure details / 失敗の詳細 / Detalles del fallo / 失败详情

[mix_queue.py](../../../../../../examples/sdk/separation-host/mix_queue.py) · [check_mix_failure.py](../../../../../../examples/sdk/separation-host/check_mix_failure.py) · [JobStatus](#status)

`JobStatus.failure: JobFailure | None` · `JobFailure(stage: str, code: str, clip_index: int | None, role: str | None)`

```python
def failure_label(queue, job):
    error = queue.status(job).failure
    if error is None:
        return ""
    where = "" if error.clip_index is None else f"clip {error.clip_index + 1}"
    return " ".join(filter(None, (where, error.role, error.stage, error.code)))
```

```text
clip 2 residual read io
clip 2 binding invalid
render permission
```

`python check_mix_failure.py LIBRARY`

**English** — Read failure before finish consumes a failed job. clip_index is zero-based
in the submitted placements, including clips outside the window. Keep that order when
edits make a result stale. Stages are set, clip, controls, binding, setup, read and render.
Only read identifies a role. Unknown locations use None. Codes classify exceptions as
missing, permission, io, invalid, overflow or unexpected. Validation errors use invalid
even when a required file is absent. Other phases return None. The snapshot omits paths,
IDs and exception text. finish still raises the original exception, which can include
private data. Handle publication errors separately. No change to saved files or C ABI.

**日本語** — 失敗したジョブを finish で回収する前に failure を確認します。clip_index は
依頼時の全配置を0から数えた番号です。編集後も依頼時の並びで参照してください。処理段階は
セット全体（set）、クリップ（clip）、設定（controls）、照合（binding）、準備（setup）、
読み出し（read）、書き出し（render）です。read の場合は出力名も返します。特定できない項目は
None です。原因はファイル不在（missing）、権限（permission）、入出力（io）、検証エラー（invalid）、
数値超過（overflow）、その他（unexpected）に分類します。必須ファイルの欠落を検証で検出した
場合も invalid です。失敗以外では failure は None です。状態にはパス・ID・例外文を含めません。
finish が再送出する元の例外には個人情報が含まれ得ます。出力確定時の失敗は別途処理してください。
保存形式とC ABIは従来どおりです。

**Español** — Consulte failure antes de finish. El índice parte de cero en el orden de envío
de todos los clips. Solo read indica la salida. Los campos desconocidos y failure fuera
del estado failed valen None. Los códigos clasifican excepciones. La validación puede
devolver invalid si falta un archivo. El estado omite rutas, identificadores y mensajes.
finish relanza la excepción original, que puede incluir datos privados. Gestione aparte
los errores al publicar. El formato y la ABI no cambian.

**简体中文** — 在 finish 回收失败任务前查询 failure。索引从零开始，按提交时全部片段的顺序计算。
只有 read 阶段会标明输出角色。未知字段及非失败状态下的 failure 为 None。代码按异常类型分类，
验证时发现缺少文件也可能返回 invalid。状态不含路径、ID 或异常原文。finish 仍会抛出可能包含
个人信息的原始异常。发布文件时的错误需另行处理。保存格式和 C ABI 不变。

<a id="finish-result"></a>
## separation-host/16 · Export result / 出力確定結果 / Resultado de exportación / 导出结果

[mix_queue.py](../../../../../../examples/sdk/separation-host/mix_queue.py) · [check_mix_failure.py](../../../../../../examples/sdk/separation-host/check_mix_failure.py) · [JobFailure](#failure)

`MixQueue.finish_result(job) -> JobResult` · `JobResult(state: str, failure: JobFailure | None, cleanup_failure: JobFailure | None)`

```python
def poll_result(queue, job):
    result = queue.finish_result(job)
    print(result.state)
    for issue in (result.failure, result.cleanup_failure):
        if issue is not None:
            print(issue.stage, issue.code, issue.clip_index, issue.role)
    return result.state
```

```text
ready → link → conflict  → failed     + publish/conflict
             → success   → published  + cleanup/permission (if cleanup failed)
```

`python check_mix_failure.py LIBRARY`

**English** — Call from the editor thread. Poll again only for pending. Each job can
be consumed once by finish_result or the original finish. Terminal states are
published, failed, cancelled and stale. The new result contains no paths or exception
messages. A worker failure keeps its stage. A destination already created by another
writer yields publish/conflict. Inspect cleanup_failure separately in every state.
If published, keep the WAV even when temporary files may remain. Invalid tickets,
thread misuse and submission errors still raise. Saved files and C ABI are unchanged.

**日本語** — 編集スレッドから呼び、pending の間だけ再照会します。finish_result と従来の
finish のどちらかで1回だけ回収できます。終了状態は published（確定）、failed（失敗）、
cancelled（中断）、stale（失効）です。結果にパスや例外文は含みません。ワーカーの失敗では
元の処理段階を保持し、確定時に保存先が既にあれば publish/conflict を返します。
cleanup_failure は状態とは別に確認します。published なら一時ファイルが残ってもWAVは
保存済みです。無効なジョブ、スレッドの誤用、依頼時のエラーは引き続き例外になります。
保存形式とC ABIは変わりません。

**Español** — Consulte desde el hilo del editor solo mientras devuelva pending. Consuma
una vez con finish_result o finish. Estados finales: published, failed, cancelled y stale.
El resultado omite rutas y mensajes. Un archivo creado por otro proceso produce
publish/conflict. Revise cleanup_failure aparte. Si aparece published, conserve el WAV
aunque queden temporales. Los errores de envío, hilo o identificador aún lanzan excepciones.

**简体中文** — 在编辑线程调用，仅在 pending 时继续轮询。使用 finish_result 或 finish 回收一次。
结束状态为 published、failed、cancelled 和 stale。结果不含路径或异常原文。保存时目标已存在则
返回 publish/conflict。另行检查 cleanup_failure。published 表示 WAV 已保存，即便临时文件
可能残留。提交失败、线程错误或无效任务仍会抛出异常。

<a id="submit-result"></a>
## separation-host/17 · Submission / 受付結果 / Admisión / 提交结果

[mix_queue.py](../../../../../../examples/sdk/separation-host/mix_queue.py) · [check_submit_result.py](../../../../../../examples/sdk/separation-host/check_submit_result.py) · [JobResult](#finish-result)

`MixQueue.submit_result(destination, start, frames) -> Submission` ·
`Submission.job: Job | None` · `Submission.failure: JobFailure | None`

```python
def request_export(queue, destination, start, frames):
    result = queue.submit_result(destination, start, frames)
    if result.failure is not None:
        print(result.failure.stage, result.failure.code)
    return result.job
```

```text
submit_result → rejected → failure.stage = submit
              → accepted → job → status → finish_result
```

`python check_submit_result.py LIBRARY`

**English** — Use on the queue owner thread. Rejections have no ticket and expose no
paths. Check the range (range), WAV size (riff_limit), input set (empty), destination
(destination, missing, conflict, permission, io), pending path (duplicate) or capacity
(queue_full). Collect finished jobs before retrying. Admission does not verify saved
audio or reserve the output file. The accepted job contains the destination and stays
local. Closed queues and wrong threads still raise. Legacy submit keeps its exception
interface and checks the RIFF limit during rendering.

**日本語** — キューを作成したスレッドから呼びます。拒否時はジョブを発行せず、
パスを含まない理由を返します。区間（range）、WAV上限（riff_limit）、空のセット（empty）、
保存先（destination、missing、conflict、permission、io）、同じ保存先への依頼（duplicate）、
上限8件（queue_full）を区別できます。満杯なら完了したジョブを回収して再依頼します。
受付後に音源を検証し、出力先は確定時に再確認します。受付済みの job は保存先を含むため
ホスト内で扱います。閉じたキューや別スレッドからの呼び出しは例外になります。
従来の submit は例外方式を維持し、RIFF上限をレンダリング時に確認します。

**Español** — Use el hilo creador. El rechazo no entrega tarea ni revela rutas. Revise
intervalo (range), tamaño (riff_limit), conjunto (empty), destino (destination, missing,
conflict, permission, io), duplicación (duplicate) o cupo (queue_full). Recoja las tareas
terminadas antes de reintentar. La admisión no valida aún el audio ni reserva el archivo.
Mantenga el ticket con su ruta en el anfitrión. Una cola cerrada o un hilo incorrecto
generan excepciones. Se conserva submit.

**简体中文** — 在创建队列的线程上调用。拒绝时不分配任务，原因不含路径。检查范围（range）、
大小（riff_limit）、空集合（empty）、目标（destination、missing、conflict、permission、io）、
重复路径（duplicate）或容量（queue_full）。队列已满时先回收已完成的任务再重试。
受理后才验证音频，受理时不预留文件。任务包含目标路径，仅在宿主内使用。队列关闭或线程错误仍会
抛出异常。保留原有 submit 接口。

<a id="queue-status"></a>
## separation-host/18 · Queue capacity / キューの空き状況 / Capacidad de la cola / 队列容量

[mix_queue.py](../../../../../../examples/sdk/separation-host/mix_queue.py) · [check_queue_status.py](../../../../../../examples/sdk/separation-host/check_queue_status.py) · [check_submit_result.py](../../../../../../examples/sdk/separation-host/check_submit_result.py) · [Submission](#submit-result)

`MixQueue.queue_status() -> QueueStatus` · `capacity`, `available`, `queued`, `running`,
`completed`, `ready`, `stale`, `failed`, `cancelled` (int)

```python
def show_capacity(queue):
    view = queue.queue_status()
    print(view.available, view.queued, view.running, view.completed)
    return view.available > 0
```

```text
                     available   queued   running   completed   capacity
8 jobs submitted         0         7         1          0           8
7 queued jobs cancelled  0         0         1          7           8
7 results collected      7         0         1          0           8
```

`python check_queue_status.py LIBRARY` · `python check_submit_result.py LIBRARY`

**English** — Poll on the editor thread to display remaining slots. Each immutable snapshot
counts every outstanding ticket once. Running includes preparation, rendering and cancellation
in progress. Completed counts uncollected results only (ready + stale + failed + cancelled).
Only successful worker results split into ready and stale. Recheck when finishing. Polling
does not reserve a slot or publish a WAV. Collect each ticket with finish or finish_result.

**日本語** — 編集スレッドから照会し、追加で依頼できる件数を表示します。各ジョブを1回だけ数え、
取得した値は後から変わりません。running は準備中・書き出し中・中断処理中です。
completed は未回収の終了件数で、確定待ち（ready）、失効（stale）、失敗（failed）、
中断済み（cancelled）の合計です。正常に処理を終えた結果だけを確定待ちと失効に分けます。
照会では枠の予約やWAVの確定は行いません。finish または finish_result で結果を回収すると枠が空きます。

**Español** — Consulte desde el hilo del editor. Cada captura inmutable cuenta cada tarea
una vez. running incluye preparación, mezcla y cancelación en curso. completed suma solo
los resultados pendientes de recoger (ready, stale, failed y cancelled). Solo los éxitos
se dividen entre ready y stale. Consultar no reserva plazas ni publica audio. Recoja cada
resultado con finish o finish_result para liberar su plaza.

**简体中文** — 在编辑线程查询可用名额。每份不可变快照只统计每个任务一次。running 包括准备、
渲染和正在取消的任务。completed 仅统计尚未回收的结束任务，等于 ready、stale、failed 和
cancelled 之和。只有处理成功的任务才区分 ready 和 stale。查询不会预留名额或发布 WAV。
使用 finish 或 finish_result 回收结果后才释放名额。

<a id="cancel-queued"></a>
## separation-host/19 · Cancel waiting exports / 待機中の依頼の取り消し / Cancelar en cola / 取消等待任务

[mix_queue.py](../../../../../../examples/sdk/separation-host/mix_queue.py) · [check_cancel_queued.py](../../../../../../examples/sdk/separation-host/check_cancel_queued.py) · [QueueStatus](#queue-status)

`MixQueue.cancel_queued(jobs=None) -> tuple[Job, ...]`

```python
def discard_waiting(queue, selected):
    stopped = queue.cancel_queued(selected)
    return [queue.finish_result(job) for job in stopped]
```

```text
                     running   queued   ready   failed   cancelled   available
before                  1        5        1       1          0           0
select two waiting      1        3        1       1          2           0
handoff, cancel one     1        1        2       1          3           0
cancel all waiting      1        0        2       1          4           0
```

`python check_cancel_queued.py LIBRARY`

**English** — On the editor thread, pass selected tickets, an empty list for none,
or omit the argument for all waiting exports. Each ticket is checked at cancellation
time. If work has started, it continues. Ready and failed results remain available.
The returned tuple contains newly cancelled tickets once in selection order.
Unknown or consumed tickets raise KeyError before any cancellation. Collect results
to free slots. Use cancel(job) to request a stop during processing.

**日本語** — 編集スレッドから取り消したい依頼を指定します。空のリストなら対象は0件、
引数を省略すると待機中の全件が対象です。各依頼の取り消し時点で処理が始まっていれば
続行します。確定待ちや失敗の結果も保持します。戻り値は今回取り消した依頼だけで、
指定順に重複を除いて返します。不明・回収済みの依頼が含まれると、取り消し前に
KeyError になります。枠を空けるには結果を回収します。実行中も止める場合は cancel(job)
を使います。

**Español** — Desde el editor, pase los trabajos seleccionados, una lista vacía para
ninguno u omita el argumento para todos los pendientes. Si un trabajo ya empezó,
continúa. Se conservan los resultados listos y fallidos. Se devuelven solo las nuevas
cancelaciones en orden, sin duplicados. Un identificador desconocido o ya recogido
produce KeyError antes de cancelar. Recoja los resultados para liberar plazas.

**简体中文** — 在编辑线程传入所选任务。空列表表示不取消，省略参数表示取消所有等待任务。
逐个取消时若任务已开始则继续执行，保留已就绪或失败的结果。按选择顺序返回本次新取消的任务，
只返回一次。未知或已回收的任务会在取消前触发 KeyError。回收结果后才释放名额。

<a id="collect"></a>
## separation-host/20 · Review exports / 出力の選択 / Revisar resultados / 选择导出结果

[mix_queue.py](../../../../../../examples/sdk/separation-host/mix_queue.py) · [check_queue_status.py](../../../../../../examples/sdk/separation-host/check_queue_status.py) · [JobResult](#finish-result)

`MixQueue.completed_jobs() -> tuple[Job, ...]` · `MixQueue.discard_result(job) -> JobResult`

```python
def collect_selected(queue, save, discard):
    if save & discard:
        raise ValueError("Choose one action per job")
    results = {}
    for job in queue.completed_jobs():
        if job in save:
            results[job] = queue.finish_result(job)
        elif job in discard:
            results[job] = queue.discard_result(job)
    return results
```

```text
completed_jobs() → (A, B)   → no WAV
discard_result(A)           → discarded
completed_jobs() → (B,)     → no WAV
finish_result(B)            → published
```

`python check_queue_status.py LIBRARY`

**English** — Pass two sets of local tickets. On the editor thread, list ready, stale,
failed and cancelled jobs in submission order. Listing keeps all slots occupied.
Leave undecided tickets untouched. Discard releases one slot without writing to the
destination. A fresh success becomes discarded. Other terminal outcomes and cleanup
warnings remain visible. Pending work continues. A consumed ticket raises KeyError.
Publishing still rechecks freshness. Decisions take effect individually.

**日本語** — 保存するジョブと破棄するジョブを別々の集合で渡します。編集スレッドで
確定待ち・失効・失敗・中断済みのジョブを依頼順に取得できます。一覧の取得だけでは枠は
空きません。未選択のジョブは保留します。破棄すると保存先には触れずに1枠を解放し、
有効な成功結果は discarded になります。失効・失敗・中断の区別と後片付けの警告は残ります。
処理中は pending を返して続行し、回収済みのジョブは KeyError になります。
保存時に失効を再確認します。各ジョブの決定は個別に反映されます。

**Español** — Pase dos conjuntos de tareas locales. Desde el editor, consulte resultados
listos, caducados, fallidos y cancelados en orden de envío. Consultar no libera plazas.
Descartar un éxito vigente devuelve discarded y libera una plaza sin tocar el destino.
Se conservan los demás estados y avisos de limpieza. Las tareas pendientes continúan.
Reutilizar una tarea recogida produce KeyError. Cada decisión se aplica por separado.

**简体中文** — 分别传入要保存和丢弃的本地任务集合。在编辑线程按提交顺序列出已就绪、失效、
失败和已取消的任务。查询不释放名额，未选择的结果继续保留。丢弃有效成功结果返回 discarded，
释放一个名额且不触碰目标文件。保留其他结束状态及清理警告。尚未完成的任务返回 pending 并继续。
重复回收会触发 KeyError。保存时重新检查是否失效，逐项执行决定。

<a id="preview"></a>
## separation-host/21 · Preview a mix / 保存前の試聴用データ / Vista previa / 混音预览

[mix_queue.py](../../../../../../examples/sdk/separation-host/mix_queue.py) · [check_preview.py](../../../../../../examples/sdk/separation-host/check_preview.py) · [Review exports](#collect)

`MixQueue.preview(job, offset, frames) -> MixPreview` · `start: int` · `frames: int` ·
`rate: int` · `pcm: tuple[float, ...]` · `peak: float`

```python
def preview_head(queue, job):
    view = queue.status(job)
    if view.phase == "ready" and not view.stale:
        return queue.preview(job, 0, min(65536, view.total_frames))
```

```text
48 kHz    [0, 65536) + [65536, 70140) → 70140 stereo frames
ready → preview → preview → finish_result  → published
                          → discard_result → discarded
```

`python check_preview.py LIBRARY`

**English** — On the editor thread, copy 1–65,536 frames within the export window.
offset is relative to that window. start is the absolute timeline frame. pcm holds
interleaved left and right float32 values. peak is the absolute maximum for this block.
Values can exceed ±1. Adjust playback gain in the host. Never perform this file read in
an audio callback. Preview leaves the ticket intact. Invalid ranges, non-ready or stale
jobs and invalid staged data raise ValueError. File access can raise OSError. Consumed
tickets raise KeyError. Staged file identity, size and timestamps are checked before
publication. These checks do not authenticate content.

**日本語** — 編集スレッドから出力区間内の1～65,536フレームを取得します。offset は出力先頭からの
相対位置、start はタイムライン上の絶対フレーム、rate はHzです。pcm は左右交互のfloat32値、
peak は取得区間の絶対最大値です。±1を超える場合があるので、ホストで再生音量を調整してください。
ファイルを読み込むため、オーディオコールバックからは呼びません。試聴用データを取得しても
保存・破棄の選択は残ります。範囲外、確定待ち以外、失効、データ異常は ValueError、読み取り失敗は
OSError、回収済みは KeyError です。保存直前にも一時ファイルの識別情報・サイズ・時刻を照合します。
内容の真正性を保証する仕組みはありません。

**Español** — Copie de 1 a 65 536 fotogramas en el hilo del editor. offset es relativo
a la exportación y start es absoluto. pcm alterna izquierda y derecha en float32.
El pico absoluto puede superar 1. Ajuste el volumen en el anfitrión. Evite leer en el
callback de audio. Puede guardar o descartar después. Un rango, estado o dato inválido
produce ValueError, la lectura puede dar OSError y una tarea recogida da KeyError.
La verificación de metadatos antes de publicar no autentica el contenido.

**简体中文** — 在编辑线程读取导出区间内的 1 至 65,536 帧。offset 相对导出起点，start 为时间线绝对帧。
pcm 是左右交错的 float32 值。区间绝对峰值可能超过 1，请在宿主中调整播放增益。不要在音频回调中读文件。
预览后可保存或丢弃。范围、状态或数据无效时抛出 ValueError，读取失败可能抛出 OSError，已回收任务
抛出 KeyError。发布前检查文件标识、大小和时间戳，不能保证内容真实性。

<a id="solo"></a>
## separation-host/22 · Solo preview / 個別試聴 / Escucha individual / 单轨预览

[remix.py](../../../../../../examples/sdk/separation-host/remix.py) · [mix_queue.py](../../../../../../examples/sdk/separation-host/mix_queue.py) · [check_solo.py](../../../../../../examples/sdk/separation-host/check_solo.py) · [MixPreview](#preview)

`remix.preview_solo(timeline, clip_id, role, start, frames, *, pre_fader=False) -> MixPreview`

`MixQueue.preview_solo(job, clip_id, role, offset, frames, *, pre_fader=False) -> MixPreview`

`TrackSet.read(start, frames, *, only=None) -> tuple[Block, ...]`

```python
from pathlib import Path
from remix import preview_solo
from track_set import TrackSet

song = TrackSet.open(Path("song-set"))
try:
    solo = preview_solo(song, "A", "percussive", 0, 4096, pre_fader=True)
    print(solo.start, solo.rate, solo.frames, solo.peak)
finally:
    song.close()
```

```text
48 kHz      0     13            92                  70050  70129 70140
A mono            [ harmonic / percussive             )
B stereo                        [ pitched-target / residual )
B residual  [ silence           | B residual L/R            | silence )
```

`python check_solo.py LIBRARY`

**English** — Use absolute timeline frames for direct access. For a fresh ready job,
use the same export-relative offset as preview. Both read the selected separated track,
pad gaps with silence and duplicate mono to stereo. The default applies gain and mute.
pre_fader=True bypasses both for this read. Settings and history stay unchanged.
Use 1–65,536 frames on a non-audio thread. Unknown tracks, invalid ranges and unavailable
jobs raise ValueError. Consumed jobs raise KeyError. For unpadded raw blocks pass
only=(clip_id, role) to read. The host handles playback and level protection.

**日本語** — 直接取得する場合はタイムラインの絶対フレームを指定します。失効していない
確定待ちジョブでは preview と同じ出力先頭からの相対位置を使います。選んだ分離音だけを読み、
配置の前後は無音、モノは左右同じ値で返します。通常は音量とミュートを反映し、
pre_fader=True では今回だけ両方を無視します。設定と履歴は変わりません。
オーディオ処理以外のスレッドで1～65,536フレームずつ取得します。未知の出力や範囲外、
試聴できない状態は ValueError、回収済みは KeyError です。無音を補わずに元の分離音を
読む場合は read に only=(clip_id, role) を渡します。実際の再生と音量保護はホスト側で行います。

**Español** — Use inicio absoluto o, para una tarea lista y vigente, el desplazamiento
relativo de preview. Se rellena con silencio y se duplica el mono. pre_fader=True omite
nivel y silencio sin editar el historial. Lea entre 1 y 65 536 fotogramas fuera del hilo
de audio. Pista, rango o estado incorrectos producen ValueError y tareas recogidas KeyError.
Use only=(clip_id, role) con read para bloques sin relleno. El anfitrión controla la reproducción.

**简体中文** — 直接读取时使用时间线绝对帧。有效且已就绪的任务使用与 preview 相同的导出相对偏移。
片段前后补零，单声道复制到左右两路。默认应用增益和静音，pre_fader=True 仅本次忽略两者，不改变历史。
在非音频线程每次读取 1 至 65,536 帧。未知音轨、无效范围或状态触发 ValueError，已回收任务触发 KeyError。
如需未补零的原始片段，向 read 传入 only=(clip_id, role)。播放和音量保护由宿主负责。

<a id="compare"></a>
## separation-host/23 · Original vs solo / 原音との比較 / Original y pista / 原音对比

[remix.py](../../../../../../examples/sdk/separation-host/remix.py) · [track_set.py](../../../../../../examples/sdk/separation-host/track_set.py) · [mix_queue.py](../../../../../../examples/sdk/separation-host/mix_queue.py) · [check_compare.py](../../../../../../examples/sdk/separation-host/check_compare.py)

`remix.compare_solo(timeline, clip_id, role, start, frames, *, pre_fader=False) -> Comparison`

`MixQueue.compare_solo(job, clip_id, role, offset, frames, *, pre_fader=False) -> Comparison`

`Comparison.source` and `Comparison.solo` each hold a [MixPreview](#preview).

```python
from pathlib import Path
from remix import compare_solo
from track_set import TrackSet

song = TrackSet.open(Path("song-set"))
try:
    clip = song.placements[0]
    ab = compare_solo(song, clip.clip_id, clip.roles[0], clip.start, 4096, pre_fader=True)
    print(ab.source.start, ab.solo.start, ab.source.peak, ab.solo.peak)
finally:
    song.close()
```

```text
python check_compare.py LIBRARY
48 kHz · B · 70,140 frames
                 0       92                   70129    70140
source           |   0   | PCM16 / 32768      |   0    |
solo             |   0   | residual           |   0    |
```

**日本語**　同じクリップの原音と選択成分を切り替えて確認するためのステレオPCMです。
原音には検証済みの保存コピーを使い、音量とミュートはソロ側だけに適用します。
`pre_fader=True` で両設定を無視します。絶対位置か、最新の ready ジョブの先頭からの
相対位置で1～65,536フレームを指定します。配置範囲外は無音です。範囲や成分が無効な場合、
編集後の古いジョブ、読み取り失敗時は例外となり、片側だけの結果は返しません。オフライン専用です。

**English**　Switch between a verified original clip and its selected role. Only the solo
uses gain and mute. Set `pre_fader=True` to bypass both. Request 1–65,536 stereo
frames at an absolute position or relative to a current ready job. Both sides use
silence outside the placement. Invalid ranges or roles, stale jobs and read errors
raise exceptions without a partial pair. Offline only.

**Español**　Compare la copia verificada del original con una pista. Solo la pista
usa ganancia y silencio. Use `pre_fader=True` para omitir ambos. Pida de 1 a 65 536
fotogramas estéreo en posición absoluta o relativa a un trabajo ready vigente.
Fuera del clip hay silencio. Un rango o pista inválidos, un trabajo obsoleto o un
fallo de lectura generan una excepción sin resultados parciales. Solo sin conexión.

**简体中文**　对比已验证的原音副本和所选分量。增益和静音只影响分量，
`pre_fader=True` 可略过两项设置。指定绝对位置或当前 ready 任务的相对位置，
每次读取 1 至 65,536 个立体声帧。片段外补零。范围或分量无效、任务过期或读取失败时
抛出异常，不返回单侧结果。仅限离线处理。

<a id="reconstruction"></a>
## separation-host/24 · Reconstruction / 再合成誤差 / Reconstrucción / 重建误差

[track_set.py](../../../../../../examples/sdk/separation-host/track_set.py) · [track_import.py](../../../../../../examples/sdk/separation-host/track_import.py) · [check_reconstruction.py](../../../../../../examples/sdk/separation-host/check_reconstruction.py)

`TrackSet.measure_reconstruction(clip_id, start, frames, *, block=65536, checkpoint=uninterrupted) -> Reconstruction`

```python
from pathlib import Path
from track_set import TrackSet

song = TrackSet.open(Path("song-set"))
try:
    clip = song.placements[0]
    report = song.measure_reconstruction(clip.clip_id, clip.start, clip.frames)
    print(report.clip_id, report.start, report.source_start, report.frames, report.rate, report.limit)
    for ch, error in enumerate(report.channels):
        print(ch, error.peak, error.peak_frame, error.rms, error.over_limit)
finally:
    song.close()
```

`python check_reconstruction.py LIBRARY` · Windows x64 · rc.4 · 48 kHz · 70,037 frames

| PCM16 | peak | RMS | limit | over_limit |
|---|---:|---:|---:|---:|
| HPSS mono | 3.11414e-5 | 1.28275e-5 | 3.12764e-5 | 0 |
| pitch-comb L | 3.14047e-5 | 1.12886e-5 | 3.15509e-5 | 0 |
| pitch-comb R | 1.95291e-5 | 1.99860e-7 | 3.15509e-5 | 0 |

```text
e = abs(input_pcm16 / 32768 - (a_pcm16 + b_pcm16) / pcm16_scale)
limit = 1 / pcm16_scale + 1e-7
peak = max(e)    rms = sqrt(mean(e²))    over_limit = count(e > limit)
```

**日本語**　保存した2成分の合計を原音と照合します。音量・ミュートと配置外の無音を除き、
実測区間のタイムライン開始位置、原音開始位置、長さをフレーム単位で返します。
各チャンネルの最大絶対誤差、最初の最大位置（タイムライン絶対位置）、実効値、許容値超過数を
確認できます。合成信号での保存精度の測定で、成分間の漏れは評価しません。
ブロックは1～65,536フレームです。範囲外のみの指定、無効な引数、処理中の編集は
ValueError になります。各ブロック前と完了前の checkpoint() で例外を送出すると中止し、途中結果は返しません。

**English**　Check the saved pair against its input before gain and mute. Only the
overlap counts. Start, source origin of the overlap and length are in frames.
Each ChannelError gives the absolute peak, its first absolute timeline frame, RMS
and count above tolerance in source channel order. Synthetic PCM16 results measure
reconstruction only, not leakage. Use blocks of 1–65,536 frames. Empty overlap,
invalid ranges or edits during measurement raise ValueError. Raise from checkpoint()
before any block or at completion to cancel without a partial report.

**Español**　Compare ambas pistas guardadas con el original antes de aplicar ganancia
y silencio. Se mide solo la intersección, con inicio en la línea de tiempo, inicio
en el original y duración en fotogramas. Cada canal indica pico absoluto, primera
posición absoluta del pico, RMS y recuento sobre el límite. La prueba sintética
no mide filtraciones. Use bloques de 1 a 65 536 fotogramas. Sin intersección, con
rangos inválidos o cambios durante la medición se lanza ValueError. Una excepción
en checkpoint() antes de cada bloque o al final cancela sin informe parcial.

**简体中文**　将保存的两路分量相加并与原音比较，忽略增益和静音。仅统计重叠区间，
以帧返回时间线起点、原音起点和长度。每个通道返回最大绝对误差、首次峰值的时间线绝对帧、
均方根误差和超限帧数。合成信号测试不衡量串音。每块 1 至 65,536 帧。无重叠、范围无效或
测量中发生编辑时抛出 ValueError。在每块之前或结束前由 checkpoint() 抛出异常可取消，不返回部分结果。

<a id="quality"></a>
## separation-host/25 · HPSS leakage and attacks / 漏れと打音 / Filtración y ataques / 串音与瞬态

[hpss_quality.py](../../../../../../examples/sdk/separation-host/hpss_quality.py) · [check_hpss_quality.py](../../../../../../examples/sdk/separation-host/check_hpss_quality.py) ·
[JSON](../../../../../../examples/sdk/separation-host/hpss-quality.json) · [MIT fixture and float probe](../../../../../../sdk/source-separation/examples/measure_hpss.py)

`hpss_quality.measure_hpss(song, harmonic_id, percussive_id, mix_id, hit_frames, *, block=65536, checkpoint=uninterrupted) -> dict`

```sh
python check_hpss_quality.py LIBRARY
```

Windows x64 · Python 3.12.14 · installed rc.4 · mono PCM16 · 48 kHz · 192,017 frames · 8 hits

| Energy ratio · エネルギー比 · Relación de energía · 能量比 | dB |
|---|---:|
| H alone → P / 調波のみ → 打楽器 | −21.03 |
| P alone → H / 打楽器のみ → 調波 | −10.94 |
| Mix → H error / 混合時の調波誤差 | −16.97 |
| Mix → P error / 混合時の打楽器誤差 | −6.28 |

```text
                 −5 ms       0        10 ms     20 ms
peak search        [──────────────────────────────)
attack energy                [──────────)
peak shift         0 frames × 8
peak change        −0.96 … −0.48 dB
attack energy      −1.98 … −1.47 dB
max_delta_vs_float_db = 0.00034642 dB
```

**日本語**　保存・再読込した調波のみ、打音のみ、両者の和の3クリップを指定します。
各原音の先頭を揃え、配置・音量・ミュートを無視します。単独入力では反対側の出力、
混合入力では各出力と正解との差のエネルギーを元成分に対する比で示します。
合成信号8打のピーク位置は一致し、最初の10 msのエネルギーは低下しました。
保存後と直接浮動小数点処理の各dB値の差は最大0.00035 dBでした。
比較試験の0.001 dBは両経路の一致を確認する目安です。実演や楽器別分離の評価には使えません。

**English**　Select three reopened clips containing harmonic alone, percussion alone
and their sum. Align source starts and ignore placement, gain and mute. Solo leakage
uses the opposite output energy. Mixed error uses the energy of each estimate minus
its reference. Both are relative to the corresponding isolated input. All eight
synthetic peaks stayed aligned while the first 10 ms lost energy. The 0.001 dB
check compares saved and direct float metrics only. This test covers
neither performances nor instrument isolation.

**Español**　Seleccione tres clips reabiertos con sonido armónico, percusión y su suma.
Se alinean los inicios originales sin aplicar posición, ganancia ni silencio.
La filtración mide la energía en la salida contraria y el error en mezcla mide la
energía de la diferencia con la referencia, ambas relativas al componente aislado.
Los ocho picos sintéticos conservaron su posición y perdieron energía en los primeros
10 ms. El límite de 0,001 dB compara solo la ruta guardada con la de coma flotante.
No se evaluaron interpretaciones ni separación por instrumento.

**简体中文**　选取重新打开的三个片段，分别为单独的调波音、打击音和两者之和。
对齐原音起点，忽略摆放位置、增益和静音。单独输入测另一输出的能量，混合输入测
各输出与参考之差的能量，均相对于对应的独立输入。八个合成峰值位置一致，前 10 ms
能量下降。0.001 dB 仅用于比较保存后和直接浮点处理的指标。未评估真实演奏或乐器分离。

| Contract · 共通条件 · Condiciones · 条件 | Value · 値 · Valor · 值 |
|---|---|
| Inputs / 入力 / Entradas / 输入 | 3 × mono HPSS, 48 kHz, equal frames, PCM16 H + P = mix |
| hit_frames | 0-based source frames, 240 ≤ t ≤ frames − 960, Δt ≥ 1200, ≥ 1 hit |
| block | 1…65536 frames, peak window fixed at 1200 |
| ValueError | Invalid inputs, silent reference, edits / 入力不整合・無音の参照・編集中 / Datos inválidos, referencia muda o edición / 输入无效、参考静音或编辑 |
| checkpoint() | Raise to cancel before blocks, hits or return / 例外で中止 / Excepción para cancelar / 抛出异常取消 |
| JSON null | Zero output energy or missing peak shift / 出力エネルギーゼロ・ピーク位置不明 / Energía nula o pico ausente / 零输出能量或无峰值位移数据 |

<a id="stereo-quality"></a>
## separation-host/26 · Stereo HPSS / ステレオ評価 / HPSS estéreo / 立体声评估

[hpss_quality.py](../../../../../../examples/sdk/separation-host/hpss_quality.py) · [check_hpss_stereo.py](../../../../../../examples/sdk/separation-host/check_hpss_stereo.py) ·
[JSON](../../../../../../examples/sdk/separation-host/hpss-stereo.json) · [Mono / 共通条件 / Condiciones / 共通条件](#quality)

`measure_hpss_stereo(song, harmonic_id, percussive_id, mix_id, left_hits, right_hits, *, block=65536, checkpoint=uninterrupted) -> dict`

```sh
python check_hpss_stereo.py LIBRARY
```

Windows x64 · Python 3.12.14 · installed rc.4 · MIT synthetic · 48 kHz · PCM16 · 192,017 frames

| dB | left | right |
|---|---:|---:|
| H alone → P | −21.03 | −21.01 |
| P alone → H | −10.94 | −10.74 |
| Mix → H error | −16.49 | −12.05 |
| Mix → P error | −5.80 | −4.88 |
| Peak change | −1.01 … −0.61 | −1.86 … −1.53 |
| First 10 ms energy change | −2.59 … −1.83 | −4.55 … −3.49 |

```text
L   12000      36000      60000     …   180000
R      17536      41536      65536  …      185536
                             ↑  block 2
R(H) = −0.5 × reverse(L harmonic reference)
R(P) = −0.75 × delay(L percussive reference, 5536 frames)
```

**日本語**　3つのステレオ素材を使い、原音先頭からの打音位置を左右別に指定します。
各側に上記モノラルと同じ条件・戻り値が適用されます。モノラル用関数は従来どおりです。
左右各8打のピーク移動は0フレーム。別試験で左右交換後の両出力は完全に入れ替わり、片側を
無音にするとその側の両出力はゼロでした。左右で素材が異なるため、減衰量の差は左右の処理差を示しません。

**English**　Use three stereo clips and source-relative hit frames per side. Each
side follows the mono validation and result format. The mono call is unchanged.
All 16 peak shifts were zero. Separate tests gave exact channel swaps and zero
output on the silent side for both roles. Different inputs prevent attributing
the attenuation difference to channel order.

**Español**　Use tres clips estéreo y posiciones de golpes relativas al origen
por canal. Cada lado conserva las condiciones y el formato mono. Los 16 picos
mantuvieron su posición. Al invertir los canales se invirtieron ambas salidas
exactamente. El lado silencioso permaneció en cero. Las señales distintas impiden
atribuir la diferencia de atenuación al orden de los canales.

**简体中文**　使用三个立体声片段，分别指定左右声道相对于原音起点的打击帧。
每侧沿用单声道的校验规则和结果格式。16 个峰值均未偏移。另行交换声道后两个分量
均精确互换，静音侧的两个输出均为零。左右信号不同，不能把衰减差异归因于声道顺序。

<a id="interaction"></a>
## separation-host/27 · Stereo interaction / 左右の影響 / Interacción estéreo / 声道相互影响

[hpss_quality.py](../../../../../../examples/sdk/separation-host/hpss_quality.py) · [check_hpss_interaction.py](../../../../../../examples/sdk/separation-host/check_hpss_interaction.py) ·
[JSON](../../../../../../examples/sdk/separation-host/hpss-interaction.json) · [Fixture / 素材 / Señales / 素材](#stereo-quality)

`measure_hpss_interaction(song, baseline_id, variant_id, fixed_side, hit_frames, *, block=65536, checkpoint=uninterrupted) -> dict`

```sh
python check_hpss_interaction.py LIBRARY
```

Windows x64 · Python 3.12.14 · installed rc.4 · MIT synthetic · 48 kHz · PCM16 · 192,017 frames

```text
fixed_side     H + P ─────────────────────────────────────────
opposite       silence → H        tone
                       H → H + P  aligned (Δt = 0)
                       H → H + P  offset  (|Δt| = 5536 frames)
delta_db[role] = 10 log10(Σ(variant − baseline)² / Σfixed_input²)
```

| Opposite · 反対側 · Opuesto · 对侧 | Fixed L · P Δ dB | Fixed R · P Δ dB | L 0–10 ms dB | R 0–10 ms dB |
|---|---:|---:|---:|---:|
| tone | −34.09 | −20.20 | −0.61 … −0.36 | −2.52 … −1.73 |
| aligned | −30.18 | −28.03 | −0.79 … −0.09 | −0.89 … +1.08 |
| offset | −38.39 | −33.37 | 0 | 0 |

**日本語**　同じ長さのステレオHPSS結果2組を指定します。固定側（left / right）の
原音が1サンプルでも異なると ValueError になります。打音位置は原音先頭から指定し、
[共通条件](#quality)を使います。delta_db は固定側の各成分の出力差を原音に対して
測った値で、差がゼロなら null です。attacks は固定側の打楽器出力を変更前と比較します。
各条件8打でピーク移動はゼロ。打音をずらすと冒頭10 msは変わらず、全区間では差が出ました。
左右共通の分離比率による影響を含むため、この数値だけで反対側の音の混入量は判断できません。

**English**　Select two equal-length stereo HPSS pairs. Any mismatch in the fixed
input (left or right) raises ValueError. Use source-relative hit frames and the
[common limits](#quality). Each delta_db compares output differences to fixed
input energy, with null for zero difference. Attacks compare fixed percussion to
its baseline output. All 8 peaks per case stayed aligned. Offset hits changed the
full output but left the first 10 ms energy unchanged. The shared mask affects
these differences, so they do not quantify audio bleed across channels.

**Español**　Use dos pares HPSS estéreo de igual duración. Un cambio en la entrada
fija (left o right) genera ValueError. Indique golpes desde el inicio según las
[condiciones comunes](#quality). delta_db compara la energía de la diferencia con
la entrada fija y devuelve null si no hay diferencia. Los ataques se comparan con
la percusión inicial. Los ocho picos por caso mantuvieron su posición. Los golpes
desplazados cambiaron la salida total sin alterar la energía de los primeros 10 ms.
La máscara compartida influye en la diferencia, que no mide la diafonía.

**简体中文**　选择两组等长立体声 HPSS 结果。固定侧（left 或 right）原音不一致时抛出
ValueError。按[共通条件](#quality)从原音起点指定打击帧。delta_db 比较输出差值能量与
固定侧原音能量，差值为零时返回 null。瞬态以固定侧原打击输出为基准。每组八次峰值均无偏移。
错开的打击改变了整体输出，但前 10 ms 能量不变。共用掩码也会影响差值，不能据此量化声道串音。

<a id="modes"></a>
## separation-host/28 · Linked vs independent / 左右共通・独立 / Canales vinculados o independientes / 联动与独立处理

[hpss_modes.py](../../../../../../examples/sdk/separation-host/hpss_modes.py) · [check_hpss_modes.py](../../../../../../examples/sdk/separation-host/check_hpss_modes.py) ·
[JSON](../../../../../../examples/sdk/separation-host/hpss-modes.json) · [MIT fixture / 試験素材 / Señales / 素材](#stereo-quality)

`preview_hpss_modes(song, stereo_id, left_id, right_id, role, offset, frames) -> ModePreview`

```python
from hpss_modes import preview_hpss_modes

def compare_drums(song):
    ab = preview_hpss_modes(song, "S", "L", "R", "percussive", 65530, 17)
    return ab.linked.pcm, ab.independent.pcm
```

```text
python check_hpss_modes.py LIBRARY

S (L,R) → HPSS         → linked       (L,R)
L       → HPSS mono ┐
R       → HPSS mono ┘  → independent  (L,R)

balance_error_db = 10 log10(E_L / E_R) output − 10 log10(E_L / E_R) reference
correlation = Σ(L × R) / √(E_L × E_R)
```

Windows x64 · Python 3.12.14 · installed rc.4 · synthetic PCM16 · 48 kHz · 192,017 frames

| Percussive · 打楽器 · Percusión · 打击 | L/R error (dB) | correlation | L 0–10 ms (dB) | R 0–10 ms (dB) |
|---|---:|---:|---:|---:|
| Offset · linked | +1.83 | 0.151 | −2.59 … −1.83 | −4.55 … −3.49 |
| Offset · independent | +0.42 | 0.090 | −1.98 … −1.47 | −2.04 … −1.69 |
| Centered · linked | +0.95 | 0.966 | −1.29 … −1.01 | −1.87 … −1.60 |
| Centered · independent | −0.04 | 0.956 | −1.98 … −1.47 | −1.32 … −0.86 |

**日本語**　保存済みのステレオ1組と、同じ原音の左右を別々に分離したモノラル2組を使います。
原音先頭からの指定区間だけを照合し、ステレオの配置位置に揃えた音量・ミュート適用前の
[MixPreview](#preview)を2つ返します。打音を左右でずらした条件と、打音を左右同一にした
条件で各側8打を測定しました。後者では独立処理の音量差が小さく、共通処理の相関が1に近くなりました。
聴感上の定位は未評価です。既定の分離処理は変わりません。

**English**　Use one saved stereo pair plus two mono pairs separated from its left
and right inputs. Only the requested source-relative window is checked. Both
pre-fader previews use the stereo placement clock. Each side had eight hits,
either offset or identical across channels. With identical hits the independent
pass had less level imbalance and the linked pass had correlation closer to one.
Perceived location was not tested. The default separation is unchanged.

**Español**　Use un par estéreo guardado y dos pares mono de sus canales. Se verifica
solo el intervalo solicitado desde el inicio del audio. Ambas vistas usan la posición
estéreo antes de aplicar volumen y silencio. Se midieron ocho golpes por lado,
desplazados o idénticos. Con golpes idénticos, el proceso independiente redujo el
desequilibrio y el vinculado conservó mejor la correlación. No se evaluó la posición
percibida. El método predeterminado se mantiene.

**简体中文**　使用已保存的一组立体声结果及左右输入分别得到的两组单声道结果。
只核对从原音起点算起的指定区间。两份预览按立体声片段对齐，忽略音量和静音。
每侧八次打击，分别测试错开和相同的打击信号。打击相同时，独立处理的电平差较小，
联动处理的相关性更接近 1。未评估听感定位，默认处理保持不变。

| Contract · 条件 · Condiciones · 条件 | Value · 値 · Valor · 值 |
|---|---|
| role | harmonic / percussive |
| offset, frames | 0 ≤ offset, 1 ≤ frames ≤ 65536, offset + frames ≤ source frames |
| ValueError | Invalid range, role, clip IDs, shape or source mismatch / 範囲・成分・ID・構成・原音の不一致 / Intervalo, pista, ID, formato u origen incorrectos / 范围、分量、标识、格式或原音不符 |

<a id="prepare-modes"></a>
## separation-host/29 · One stereo WAV / ステレオ1本から比較 / Un WAV estéreo / 单个立体声 WAV

[hpss_modes.py](../../../../../../examples/sdk/separation-host/hpss_modes.py) · [check_prepare_modes.py](../../../../../../examples/sdk/separation-host/check_prepare_modes.py) ·
[A/B](#modes) · [wav_host.py](../../../../../../examples/sdk/separation-host/wav_host.py) · [track_session.py](../../../../../../examples/sdk/separation-host/track_session.py) · [track_set.py](../../../../../../examples/sdk/separation-host/track_set.py)

`prepare_hpss_modes(lib, source, destination, *, origin=0, block=65521, progress=None, checkpoint=uninterrupted) -> Path`

```sh
python hpss_modes.py LIBRARY input.wav new-set --origin 0 --block 4093
python check_prepare_modes.py LIBRARY
```

```python
from pathlib import Path
from hpss_modes import preview_hpss_modes
from track_set import TrackSet

song = TrackSet.open(Path("new-set"))
try:
    n = min(song.placements[0].frames, 4096)
    ab = preview_hpss_modes(song, "S", "L", "R", "percussive", 0, n)
    print(ab.linked.peak, ab.independent.peak)
finally:
    song.close()
```

```text
PCM16 WAV → snapshot → S stereo → L mono → R mono → verify → new-set/
                       audible    muted    muted              set.json
                                                              pair-0/  pair-1/  pair-2/
progress(key, done, total)    key ∈ {S,L,R}    done, total = frames per pass
origin ≥ 0    origin + frames ≤ 2⁶⁴ − 1    1 ≤ block ≤ 65536
```

**日本語**　オフラインでステレオPCM16 WAVから比較用の3組を作ります。origin は原音と
配置の開始フレームです。Sだけを通常のミックスに使い、独立処理は ab.independent.pcm
から取得します。左右のモノラルをそのままミックスに足すと音が重なります。
progress が真を返すと InterruptedError、checkpoint() の例外でも中止します。
進捗は各処理で数え直します。保存が確定するのは関数が正常に戻った時点です。
親フォルダは事前に用意し、保存先には新しい名前を指定してください。原音と結果の一時コピー用に
空き容量が必要です。WindowsでDLLの依存先を指定する場合は --dll-dir DIR を追加します。

**English**　Prepare three offline pairs from one stereo PCM16 WAV. Origin sets
both source and placement start. Only S contributes to the default mix. Select
ab.independent.pcm for independent stereo instead of summing mono clips.
Return true from progress for InterruptedError or raise from checkpoint() to cancel.
Progress restarts each pass. Only a successful return confirms publication.
Use a new name under an existing parent with space for temporary audio copies.
On Windows append --dll-dir DIR if required.

**Español**　Prepare tres pares sin conexión desde un WAV PCM16 estéreo. Origin
fija el inicio del original y de los clips. Solo S entra en la mezcla inicial.
Use ab.independent.pcm para el estéreo independiente. Para cancelar, devuelva
verdadero desde progress (InterruptedError) o lance una excepción en checkpoint().
El progreso se reinicia en cada pasada. Espere el retorno correcto antes de usar
el conjunto. Elija un nombre nuevo en una carpeta existente con espacio para
copias temporales. En Windows añada --dll-dir DIR si hace falta.

**简体中文**　从单个立体声 PCM16 WAV 离线生成三组结果。origin 指定原音和片段起始帧。
默认混音只使用 S，独立处理请读取 ab.independent.pcm。progress 返回真会触发
InterruptedError，也可在 checkpoint() 中抛出异常取消。每轮重新计算进度，函数成功返回
后方可使用结果。请选择已有目录下的新名称，并为临时副本预留空间。Windows 如有需要可加
--dll-dir DIR。

| Errors · エラー · Errores · 错误 | Condition · 条件 · Condición · 条件 |
|---|---|
| FileExistsError | Destination exists / 保存先が既存 / Destino existente / 目标已存在 |
| ValueError | Wrong PCM shape, range or changed source / 形式・範囲不正、原音変更 / Formato, rango u origen modificado / 格式、范围错误或原音变更 |
| OSError | File failure / 入出力失敗 / Fallo de archivo / 文件读写失败 |

`wav_host.export`, `track_session.save_session`, `TrackSet.save` — optional keyword
`checkpoint=uninterrupted` · 任意の中止確認 · control opcional de cancelación · 可选取消检查。

<a id="export-modes"></a>
## separation-host/30 · Export a pair / 2成分の書き出し / Exportar el par / 导出两个分量

[export_modes.py](../../../../../../examples/sdk/separation-host/export_modes.py) · [check_export_modes.py](../../../../../../examples/sdk/separation-host/check_export_modes.py) ·
[S/L/R](#prepare-modes) · [A/B](#modes)

`export_hpss_mode(song, destination, mode, *, block=65536, progress=None, checkpoint=uninterrupted) -> Path`

```sh
python export_modes.py new-set drums-and-tone independent --block 4093
python export_modes.py new-set linked-pair linked
python check_export_modes.py LIBRARY
```

```python
from pathlib import Path
from export_modes import export_hpss_mode
from track_set import TrackSet

song = TrackSet.open(Path("new-set"))
try:
    folder = export_hpss_mode(song, "new-pair", "independent")
    print(folder / "pair.json")
finally:
    song.close()
```

```text
linked         S(L,R) ─┐                 ┌ harmonic.wav    L,R float32
                       ├ choose one mode ┼ percussive.wav  L,R float32
independent    (L,R) ──┘                 └ pair.json       separation-host-stereo/1

WAV frame i → input_start + i → timeline_start + i
0 ≤ i < frames     1 ≤ block ≤ 65536
```

**日本語**　保存済みの3組から1方式を選び、調波・打楽器成分をそれぞれステレオで書き出します。
追加の分離処理は不要です。独立方式は左右を別チャンネルに戻します。全区間で原音を照合し、
音量・ミュート適用前の試聴値をそのまま保存します。ピークが1を超える場合も正規化しません。
開始位置はWAVに埋め込まず、付属JSONの10進文字列で保持します。DAWに配置するときは
両方とも S の timeline_start を整数フレームとして使います。これは参照例専用の形式です。

**English**　Choose one mode from a saved S/L/R set without rerunning separation.
Independent mode routes L and R to separate channels. The entire input is checked.
Both files match pre-fader previews, including peaks above unity. The example-only
sidecar stores starts as decimal strings outside the WAVs. Parse them as integers
and place both files at S's timeline_start.

**Español**　Elija un modo del conjunto S/L/R sin repetir la separación. El modo
independiente mantiene L y R en canales distintos. Se verifica toda la entrada.
Se conservan las muestras previas al volumen y silencio, incluso los picos superiores
a uno. El JSON de este ejemplo guarda los inicios como cadenas decimales fuera
de los WAV. Conviértalas a enteros y coloque ambos archivos en timeline_start de S.

**简体中文**　从已保存的 S/L/R 中选择一种方式，无需再次分离。独立方式将左右音频分别写入
对应声道。全程核对原音，保留音量和静音处理前的预览值，包括超过 1 的峰值。起点以十进制
字符串保存在示例专用 JSON 中，未嵌入 WAV。解析为整数并将两个文件放在 S 的 timeline_start。

| Contract · 条件 · Condiciones · 条件 | Behavior · 動作 · Comportamiento · 行为 |
|---|---|
| pair.json | mode, capability, method/version, model/license, runtime, source and result hashes, rate, frames, input_start, timeline_start, outputs with role, file, peak and SHA-256 |
| InterruptedError | progress(done, total) → true / --cancel-file PATH exists / 中止ファイルあり / existe el archivo de cancelación / 取消文件存在 |
| checkpoint() | Raise to cancel / 例外で中止 / Excepción para cancelar / 抛出异常取消 |
| ValueError | Mode, input, edit during export or RIFF limit / 方式・入力・処理中の編集・RIFF上限 / Modo, entrada, edición o límite RIFF / 模式、输入、导出时编辑或 RIFF 限制 |
| FileExistsError / OSError | New folder only, staged pair / 新規フォルダに2本一括保存 / Solo carpeta nueva, publicación conjunta / 仅新目录，两路一起保存 |

<a id="import-modes"></a>
## separation-host/31 · Standalone import / 別ホストへの読み込み / Importación independiente / 独立导入

[import_modes.py](../../../../../../examples/sdk/separation-host/import_modes.py) · [check_import_modes.py](../../../../../../examples/sdk/separation-host/check_import_modes.py) ·
[separation-host-stereo/1](#export-modes)

`StereoPair.open(folder, *, expected_sha256=None, checkpoint=...) -> StereoPair`

`StereoPair.read(start, frames) -> PairWindow` · `StereoPair.close() -> None`

```sh
python -I -S import_modes.py new-pair
python check_import_modes.py LIBRARY
```

```python
from import_modes import StereoPair

with StereoPair.open("new-pair") as pair:
    print(pair.mode, pair.rate, pair.frames, pair.input_start, pair.timeline_start)
    print(pair.manifest_sha256)
    window = pair.read(pair.timeline_start, 4096)
    print(window.start, window.frames, window.harmonic[:2], window.percussive[:2])
```

```text
48 kHz           0   13                        70050  70140
harmonic L/R     | 0 |     70,037 frames         | 0 |
percussive L/R   | 0 |     70,037 frames         | 0 |
                     ↑ timeline_start
input frame = input_start + (timeline frame − timeline_start)
```

**日本語**　読み込みには Python 標準ライブラリと import_modes.py だけを使います。
検証用の出力を作るテストには分離ライブラリが必要です。2本のWAVの長さ・形式・有限値・
ピーク・SHA-256を確認し、一時ファイルに保持します。絶対位置から1～65,536フレームを
指定すると、両成分を左右交互の順に返し、配置外は無音にします。原音やS/L/R一式は不要です。
配置位置などの変更を検出するには、別途保存した pair.json のSHA-256を expected_sha256
に渡します。これを省くとJSON自体の差し替えは検出できません。オフライン専用です。

**English**　The reader needs only import_modes.py and the Python standard library.
The test uses the separation library to generate its inputs. Both WAVs are checked
for length, format, finite samples, peak and SHA-256 before use. Allow temporary
disk space for both tracks. Read 1–65,536 frames at an absolute timeline position.
Both outputs are interleaved L/R with silence outside the placement. No original
or S/L/R set is needed. Supply a separately retained pair.json SHA-256 as
expected_sha256 to detect manifest changes including edits to placement. Otherwise
the manifest itself is trusted. Offline only.

**Español**　El lector solo necesita import_modes.py y la biblioteca estándar de
Python. La prueba genera entradas con la biblioteca de separación. Se verifican
longitud, formato, muestras finitas, pico y SHA-256 de ambos WAV. Reserve espacio
temporal para las dos pistas. Lea de 1 a 65 536 fotogramas desde una posición
absoluta, con canales L/R intercalados y silencio fuera del clip. No se requiere
el original ni el conjunto S/L/R. Para detectar cambios de posición u otros cambios
en pair.json, pase su SHA-256 guardado por separado como expected_sha256. Si se
omite, se confía en el manifiesto. Solo para uso sin conexión.

**简体中文**　读取只需 import_modes.py 和 Python 标准库。测试生成输入时需要分离库。
两份 WAV 均校验长度、格式、有限采样值、峰值及 SHA-256，需为两轨预留临时磁盘空间。
从时间线绝对帧读取 1 至 65,536 帧，左右交错排列，片段外补零。无需原音或 S/L/R 集合。
将单独保存的 pair.json 的 SHA-256 传给 expected_sha256 可检测位置等元数据变更，
省略时信任清单内容。仅限离线使用。

| Contract · 条件 · Condiciones · 条件 | Behavior · 動作 · Comportamiento · 行为 |
|---|---|
| ValueError | Invalid pair, clock, window or closed reader / 不整合・時刻・区間・終了後の読取 / Par, posición o intervalo inválidos o lector cerrado / 数据、时钟、区间无效或已关闭 |
| OSError | I/O failure / 入出力失敗 / Fallo de archivo / 文件读写失败 |
| checkpoint() | Raise to cancel before returning either track / 例外で両方中止 / Excepción para cancelar ambas pistas / 抛出异常取消两轨 |

<a id="verify-modes"></a>
## separation-host/32 · Original WAV check / 原音との照合 / Verificación del original / 原音核对

[import_modes.py](../../../../../../examples/sdk/separation-host/import_modes.py) · [check_import_modes.py](../../../../../../examples/sdk/separation-host/check_import_modes.py) · [StereoPair](#import-modes)

`StereoPair.measure_reconstruction(source, *, start=None, frames=None, block=65536, limit=None, max_spans=0, max_regions=0, checkpoint=...) -> dict`

```sh
python -I -S import_modes.py new-pair --source input.wav --limit 0.00004
python check_import_modes.py LIBRARY
```

```python
from import_modes import StereoPair

with StereoPair.open("new-pair") as pair:
    result = pair.measure_reconstruction("input.wav", block=4093)
    for side in ("left", "right"):
        ch = result[side]
        print(side, ch["peak"], ch["rms"], ch["peak_input_frame"], ch["peak_timeline_frame"])
```

```text
error[i] = abs(PCM16[i] / 32768 − (harmonic[i] + percussive[i]))
peak_input_frame    = input_start    + first argmax(error)
peak_timeline_frame = timeline_start + first argmax(error)
over_limit = count(error > limit)
```

Windows x64 · Python 3.12.14 · rc.4 exports · synthetic stereo PCM16 · 48 kHz · 70,037 frames

| Mode | Channel | Peak | RMS | > 0.00004 | > 0.00004 after P right +1 frame |
|---|---|---:|---:|---:|---:|
| linked | L | 3.08658e−5 | 1.26121e−5 | 0 | 0 |
| linked | R | 1.77529e−5 | 2.52282e−7 | 0 | 3,560 |
| independent | L | 3.11279e−5 | 1.28277e−5 | 0 | 0 |
| independent | R | 0 | 0 | 0 | 36 |

**日本語**　元のステレオPCM16 WAVを一時コピーし、ファイル全体のSHA-256を照合します。
一致した原音と2成分の合計を左右別に比較し、最大絶対誤差の最初の位置を原音と配置先の
両方で返します。最終列は右の打楽器成分だけを1フレーム循環移動した試験です。
0.00004 はこの素材の試験値です。成分間の漏れや配置先の正しさは判定できません。
配置情報の変更検出には [expected_sha256](#import-modes) を使います。

**English**　The reader snapshots the original stereo PCM16 WAV and checks its
whole-file SHA-256 before comparing the sum of both roles per channel. The first
peak is reported on both clocks. The last column rotates only the right percussion
by one frame. The limit is specific to this fixture. Reconstruction cannot establish
isolation or validate placement. Pin [expected_sha256](#import-modes) to detect
changes to the placement metadata.

**Español**　Se copia el WAV PCM16 estéreo original a un archivo temporal y se verifica
su SHA-256 completo antes de comparar la suma de las pistas por canal. Se indica
el primer máximo en ambos relojes. La última columna desplaza circularmente un
fotograma solo la percusión derecha. El límite es propio de la prueba. La medición
no acredita aislamiento ni posición. Use [expected_sha256](#import-modes) para
detectar cambios en la posición guardada.

**简体中文**　将原始立体声 PCM16 WAV 复制到临时文件并核对整个文件的 SHA-256，再逐声道比较
两个分量之和与原音。首次最大误差同时标注原音和时间线帧。末列只将右侧打击分量循环移动一帧。
阈值仅适用于本测试。重建误差不能证明分离度或放置位置正确。使用 [expected_sha256](#import-modes)
检测位置元数据的变化。

| Contract · 条件 · Condiciones · 条件 | Behavior · 動作 · Comportamiento · 行为 |
|---|---|
| block, limit | 1…65536 frames, finite limit ≥ 0. None → over_limit = null |
| CLI --limit | Requires --source. JSON + exit 1 if exceeded / 超過時は終了値1 / código 1 al superar el límite / 超限时退出码为 1 |
| ValueError | Source mismatch, range or closed pair / 原音不一致・範囲・終了後の測定 / Original distinto, rango o par cerrado / 原音不匹配、范围错误或已关闭 |
| checkpoint() | Raise to cancel without a partial report / 例外で中止・途中結果なし / Excepción para cancelar sin informe parcial / 抛出异常取消，不返回部分结果 |

<a id="verify-range"></a>
## separation-host/33 · Timeline selection / 選択区間の照合 / Selección temporal / 时间线选区

[import_modes.py](../../../../../../examples/sdk/separation-host/import_modes.py) · [check_import_modes.py](../../../../../../examples/sdk/separation-host/check_import_modes.py) · [StereoPair.measure_reconstruction](#verify-modes)

`StereoPair.open_reference(source, *, checkpoint=...) -> ContextManager[Reference]`

`Reference.measure(start=None, frames=None, *, block=65536, limit=None, max_spans=0, max_regions=0, checkpoint=...) -> dict`

```sh
python -I -S import_modes.py new-pair --source input.wav --start 0 --frames 4096 --limit 0.00004
```

```python
from import_modes import StereoPair

with StereoPair.open("new-pair") as pair, pair.open_reference("input.wav") as ref:
    for start in (pair.timeline_start, pair.timeline_start + pair.frames - 1):
        report = ref.measure(start, 4096)
        print(report["timeline_start"], report["frames"], report["left"]["rms"])
```

```text
T = timeline_start, N = 70,037
request    [T − 13 ─────────────── T + N + 90)
measured          [T ────── T + N)              70,037 frames
request                  [T + N − 1 ────────→
measured                 [T + N − 1, T + N)          1 frame
```

**日本語**　開始位置はタイムラインの絶対フレーム、長さは正のフレーム数です。両方を省くと
従来の全区間レポートを返します。指定時は原音と重なる部分だけを集計し、実測範囲の
input_start と timeline_start を10進文字列、frames を整数で返します。CLIでは
reconstruction 内の値です。open_reference は原音全体を一度照合して一時コピーを保持します。
同じスレッドで順番に測定し、原音を更新したら開き直します。重なりなし、片方だけの指定、
範囲外の値、終了後の使用は ValueError です。

**English**　Supply an absolute timeline start and a positive frame count together.
Omit both for the existing whole-clip report. Only overlapping frames contribute.
Selected reports give actual input_start and timeline_start as decimal strings
and frames as an integer under reconstruction in the CLI. open_reference verifies
and snapshots the entire original once. Measure serially on one thread and reopen
after edits. No overlap, partial or invalid arguments and closed references raise ValueError.

**Español**　Indique juntos el inicio absoluto y la cantidad positiva de fotogramas.
Omita ambos para medir el clip completo. Solo cuenta la intersección. La sección
reconstruction de la CLI devuelve los inicios efectivos input_start y timeline_start
como cadenas decimales y frames como entero. open_reference verifica y copia el original
completo una vez. Mida en serie en un hilo y vuelva a abrir tras cambios. Una selección
vacía, incompleta o inválida y una referencia cerrada generan ValueError.

**简体中文**　同时指定时间线绝对起始帧和正帧数，省略两者则沿用整段报告。只统计与原音重叠
的部分。命令行的 reconstruction 中，实际起点 input_start 和 timeline_start 为十进制字符串，
frames 为整数。open_reference 一次校验并暂存整份原音，在同一线程依次测量，修改原音后需重新打开。
无重叠、参数缺失或无效、引用关闭后使用均抛出 ValueError。

<a id="error-spans"></a>
## separation-host/34 · Find errors / 誤差区間の抽出 / Localizar errores / 定位误差区间

[import_modes.py](../../../../../../examples/sdk/separation-host/import_modes.py) · [check_import_modes.py](../../../../../../examples/sdk/separation-host/check_import_modes.py) ·
[StereoPair.measure_reconstruction](#verify-modes) · [Reference.measure](#verify-range)

```sh
python -I -S import_modes.py new-pair --source input.wav --limit 0.00004 --max-spans 16
```

```python
from import_modes import StereoPair

with StereoPair.open("new-pair") as pair, pair.open_reference("input.wav") as ref:
    report = ref.measure(limit=0.00004, max_spans=16)
    for side in ("left", "right"):
        row = report[side]
        print(side, row["span_count"], row["next_timeline_start"])
        for span in row["spans"]:
            peak = int(span["peak_timeline_frame"])
            window = pair.read(peak, 1)
            print(span["timeline_start"], span["frames"], window.start, span["peak"])
```

Windows x64 · Python 3.12.14 · rc.4 · [70,037 frames, P right +1 frame](#verify-modes) · limit = 0.00004

| Mode | L spans | R spans | R frames > limit |
|---|---:|---:|---:|
| linked | 0 | 236 | 3,560 |
| independent | 0 | 18 | 36 |

```text
frame          0 1 2 3 | 4 5 6 7
error > limit  . x x x | x . x .
spans          [1, 5)        [6, 7)
                       ↑ block boundary
```

**日本語**　左右別に許容値を超えた連続フレームをまとめます。選択範囲の端で区切り、
処理ブロックをまたぐ区間はつなぎます。max_spans は各側の先頭1～4,096件を指定し、
limit が必要です。既定の0は従来の集計のみです。span_count は総区間数、over_limit は
総フレーム数です。続きは各側の next_timeline_start から元の選択終端まで再測定します。
null なら残りはありません。上表は人工的にずらした試験で、方式の優劣を示しません。

**English**　Group consecutive frames strictly above limit per side. Runs stop at
selection edges and continue across blocks. With limit set, max_spans returns
the first 1–4096 runs per side. Zero preserves the old summary. span_count counts
all runs and over_limit counts all affected frames. Remeasure each side from its
next_timeline_start to the original selection end unless null. The table shows
an injected shift, not a ranking of methods.

**Español**　Se agrupan por canal los fotogramas consecutivos por encima de limit,
sin dividirlos entre bloques y respetando la selección. Con limit, max_spans devuelve
los primeros 1–4096 intervalos por lado. Cero conserva el resumen anterior.
span_count cuenta todos los intervalos y over_limit los fotogramas afectados.
Para continuar mida desde next_timeline_start de cada lado hasta el final original,
salvo si es null. El desfase de prueba no clasifica los métodos.

**简体中文**　每侧分别合并严格超过 limit 的连续帧，跨块保持连续，在选区边界截断。
指定 limit 后，max_spans 可返回每侧最早的 1 至 4096 个区间，默认 0 保留原摘要。
span_count 为区间总数，over_limit 为超限帧总数。每侧从 next_timeline_start
重新测量到原选区末尾，值为 null 表示没有剩余区间。表中为人为错位测试，不代表方式优劣。

| spans[] | Frames · フレーム · Fotogramas · 帧 |
|---|---|
| input_start, timeline_start, frames | Start on each clock and length / 両時刻と長さ / Inicios y longitud / 两个起点及长度 |
| peak, peak_input_frame, peak_timeline_frame | First maximum / 最初の最大値と位置 / Primer máximo / 首次最大值及位置 |

<a id="error-regions"></a>
## separation-host/35 · Stereo navigation / 左右の誤差区間をまとめる / Navegación estéreo / 双声道区间导航

[import_modes.py](../../../../../../examples/sdk/separation-host/import_modes.py) · [check_import_modes.py](../../../../../../examples/sdk/separation-host/check_import_modes.py) ·
[StereoPair.measure_reconstruction](#verify-modes) · [Reference.measure](#verify-range) · [max_spans](#error-spans)

```sh
python -I -S import_modes.py new-pair --source input.wav --limit 0.00004 --max-regions 16
```

```python
from import_modes import StereoPair

with StereoPair.open("new-pair") as pair, pair.open_reference("input.wav") as ref:
    start = pair.timeline_start
    end = start + pair.frames
    page = ref.measure(start, end-start, limit=0.00004, max_regions=16)["timeline"]
    for span in page["spans"]:
        peak = int(span["peak_timeline_frame"])
        window = pair.read(peak, 1)
        print(window.start, span["peak_side"], span["peak"])
    if page["next_timeline_start"] is not None:
        start = int(page["next_timeline_start"])
        page = ref.measure(start, end-start, limit=0.00004, max_regions=16)["timeline"]
```

Windows x64 · Python 3.12.14 · rc.4 · 48 kHz · 70,037 frames · injected errors · limit = 0.125

```text
offset        4091 4092 | 4093 4094 4095 4096 4097    65535 65536    70036
L > limit       x    x  |    .    .    .    .    x        x     x        x
R > limit       .    x  |    x    x    .    x    .        x     x        .
region          1    1  |    1    1    .    2    2        3     3        4
                        ↑ block
peak_side         right                     right           both       left
```

**日本語**　limit と max_regions（1～4,096）を指定すると、左右どちらかが超過した
連続フレームを timeline.spans に時系列順で返します。左右が同時に超過しても
over_limit には1回だけ数えます。各区間には left_frames、right_frames と、最初の
最大誤差の側 peak_side（left / right / both）が付きます。span_count は選択範囲内の
総区間数です。続きは next_timeline_start から同じ終端まで再測定します。左右別の
max_spans とは独立して指定でき、既定の0では timeline を追加しません。

**English**　With limit and max_regions (1–4096), timeline.spans lists consecutive
frames where either side exceeds the limit. over_limit counts each frame once.
Each span adds left_frames, right_frames and peak_side at the first maximum
(left, right or both). span_count includes omitted runs. Resume by measuring
from next_timeline_start to the original end unless null. The default zero omits
timeline. The per-side max_spans cap is independent.

**Español**　Con limit y max_regions (1–4096), timeline.spans agrupa fotogramas
consecutivos donde al menos un canal supera el límite. over_limit cuenta cada
fotograma una vez. Cada intervalo incluye left_frames, right_frames y peak_side
en el primer máximo (left, right o both). span_count incluye los omitidos.
Si next_timeline_start no es null, mida desde allí hasta el final original.
El valor cero omite timeline y no afecta a max_spans por canal.

**简体中文**　指定 limit 和 max_regions（1–4096）后，timeline.spans 按时间顺序合并任一侧
超限的连续帧。over_limit 不重复计数。每个区间包含 left_frames、right_frames 和首次最大
误差所在侧 peak_side（left、right 或 both）。span_count 包括未列出的区间。
next_timeline_start 非 null 时从该帧重新测量到原终点。默认 0 不输出 timeline，
与各侧的 max_spans 上限互不影响。

<a id="external"></a>
## External separation requests / 外部からの分離依頼 / Solicitudes externas / 外部分离请求

Design only · 設計案、未実装 · Solo diseño · 仅设计

**日本語** — 外部デバイス（EXT）の操作とLLMのツール呼び出しを、ホストが同じ分離要求に変換する想定です。
たとえば「選択区間の打楽器成分を取り出す」という依頼では、ホストが利用権限、音源の版、フレーム範囲を確認し、
SDKの能力照会で利用可能な方式を選びます。HPSSの調波・打楽器成分と、音符区間・周波数を要する
pitch-combの対象音・残差を区別します。ボーカルやベースなどの楽器別分離には適格な方式が必要です。
未対応ならその旨を返し、HPSSで代用しません。ホストはローカルで処理し、依頼IDに対応する状態、
出力の役割、入力とのフレーム対応、許可された結果参照を返します。音声の外部送信やプロジェクトへの
適用は別の許可を要する操作とします。取り消し・失効時は結果を適用しません。

**English** — The host would translate device (EXT) actions and LLM tool calls into the same request.
Check authorization, source revision, frame range and SDK capabilities before local execution.
Distinguish HPSS harmonic/percussive from pitch-comb target/residual with timed pitch guidance.
Return unsupported for instrument requests without a qualified method. Never substitute HPSS.
Return status, roles, frame mapping and permitted result references by request ID.
Sending audio and applying edits require separate authorization. Discard cancelled or stale results.

**Español** — El anfitrión convertiría órdenes de dispositivos (EXT) y llamadas de herramientas de LLM
en la misma solicitud. Verificaría permisos, versión del audio, intervalo y capacidades del SDK antes
del proceso local. HPSS separa componentes armónicos y percusivos. pitch-comb requiere notas con tiempos
y frecuencias para extraer un objetivo y su residuo. Sin método apto para instrumentos, se indicaría
que no hay soporte, sin sustituirlo por HPSS. Se devolverían estado, funciones, posición y referencias
autorizadas por solicitud. Enviar audio y aplicar cambios requieren permisos separados. Se descartan
resultados cancelados o caducados.

**简体中文** — 计划由宿主将外部设备（EXT）操作和 LLM 工具调用转换为同一种请求。
本地处理前核对权限、音源版本、帧范围和 SDK 能力。HPSS 输出谐波与打击成分，
pitch-comb 根据音符区间与频率输出目标音和残差。乐器分离缺少合格方法时返回不支持，不用 HPSS 替代。
按请求 ID 返回状态、输出角色、帧映射和获准的结果引用。外发音频与应用编辑分别授权，取消或过期的结果不予应用。
