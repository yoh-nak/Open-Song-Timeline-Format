# Offline clip jobs · separation-host/1

[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh)

[Source Separation 2026.12.21-rc.4](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.21-rc.4) · [C ABI](../../../sdk/source-separation/include/ostf_separation.h) · [clip_job.hpp](clip_job.hpp) · [main.cpp](main.cpp) · [FEATURES.tsv](FEATURES.tsv)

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

[block_job.hpp](block_job.hpp) · [blocks.cpp](blocks.cpp) · [CMake](CMakeLists.txt)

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
