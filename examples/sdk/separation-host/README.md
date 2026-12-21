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
