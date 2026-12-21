# OSTF Tools · VST3 and CLAP on macOS

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh)

機械支援による解説 · Machine-assisted guide · Traducción asistida · 机器辅助

<a id="ja"></a>
## 日本語

4つのバンドルはUniversal 2です。Apple Siliconのネイティブ実行とRosetta経由のx86_64実行で確認しました。Intel Mac実機は未検証です。

macOSで参照ホストがバンドルを読み込み、ゲインを変更して出力を検査します。古い値を前提にした変更を拒否し、逆操作で元の状態バイトに戻します。別プロセスでは編集済み状態を読み込んで出力を再検査します。VST3の一般プラグインとOSTF Tools対応クラスは別々に判定します。CLAPのテストは標準のパラメーター・状態拡張を使います。

バンドルは開発用のアドホック署名です。実DAWのスキャン、DAWのUndo履歴、任意の市販製品、プリセット一覧、複数インスタンスの同時使用はこの試験の範囲外です。

<a id="en"></a>
## English

All four Universal 2 bundles ran on Apple Silicon natively and as x86_64 under Rosetta. Physical Intel Macs remain untested.

The macOS reference hosts load bundles, check gain against audio, reject a stale edit, reverse the edit to the original state bytes and recall the edited state in a fresh process. The VST3 host distinguishes an OSTF Tools class from an ordinary device. CLAP uses its parameter and state extensions. Local ad hoc signatures are for development. DAW scanning and history, commercial products, preset lists and simultaneous instances remain untested here.

<a id="es"></a>
## Español

Los cuatro paquetes Universal 2 se ejecutaron en Apple Silicon de forma nativa y como x86_64 mediante Rosetta. No se probó un Mac Intel físico.

Los hosts de referencia de macOS cargan los paquetes, comparan la ganancia con el audio, rechazan cambios obsoletos y recuperan los bytes originales al deshacer. Otro proceso restaura el estado editado. El host VST3 distingue la clase OSTF Tools del dispositivo normal. CLAP usa sus extensiones de parámetros y estado. La firma ad hoc es local. No se probaron el escaneo ni el historial de un DAW, los productos comerciales, la lista de preajustes ni las instancias simultáneas.

<a id="zh"></a>
## 简体中文

四个 Universal 2 插件包均通过了 Apple Silicon 原生运行和 Rosetta 下的 x86_64 运行测试。尚未在 Intel Mac 实机上验证。

macOS 参考宿主加载插件包，核对增益与音频输出，拒绝基于旧值的修改，撤销后恢复原始状态字节，并在新进程中恢复编辑后的状态。VST3 宿主区分 OSTF Tools 类和普通设备。CLAP 使用参数与状态扩展。临时签名仅供本地开发。此测试未覆盖实际 DAW 的扫描与撤销历史、商业插件、预设列表或多实例同时运行。

## macOS 15 · Reference hosts

| Bundle | Detection / load | Read → Apply → Undo | Recall in new process | Scope |
|---|---|---|---|---|
| ToolsGain.vst3 | CFBundle + factory, 2 classes | 35% → 25% → 35% | 25%, PCM 0.25 | Tool IID, proposal 121 → 120 ticks, separate gain device |
| PortableGain.clap | clap_entry + factory | 100% → 25% → 100% | 25%, PCM 0.25 | Stereo gain, params, state |
| NoteInstrument.vst3 | Component + processor | −12.5 semitones accepted, 12x rejected | — | Controller only, no sound claim |
| SineInstrument.clap | clap_entry + factory | — | — | Native note test |

[Universal 2 results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50717603545/job/156502227192) · [Apple Silicon run](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50717310666) · [Universal 2 workflow](../.github/workflows/mac-plugins.yml) · [VST3 host](../sdk/cpp/tests/macos/host.cpp) · [CLAP host](../sdk/portable-dsp/examples/clap/host_test.cpp) · [State and PCM checks](../sdk/cpp/tests/macos/verify.py)

## ビルド · Build · Compilar · 构建

From the repository root on macOS with Xcode tools, CMake and Python 3.12. Use the pinned headers in the workflow. Set VST3_SDK_ROOT to the parent of pluginterfaces and CLAP_INCLUDE_DIR to the parent of clap/clap.h.

```sh
work="$(mktemp -d)"
archs="-DCMAKE_OSX_ARCHITECTURES=arm64;x86_64"
cmake -S sdk/portable-dsp -B "$work/core" "$archs" -DCMAKE_BUILD_TYPE=Release -DBUILD_TESTING=OFF -DPORTABLE_DSP_BUILD_C_API=ON
cmake --build "$work/core" --parallel 3
cmake --install "$work/core" --prefix "$work/install"
cmake -S sdk/cpp/tests/macos -B "$work/test" "$archs" -DCMAKE_BUILD_TYPE=Release -DBUILD_TESTING=ON \
  -DCMAKE_PREFIX_PATH="$work/install" -DCLAP_INCLUDE_DIR="$CLAP_INCLUDE_DIR" -DVST3_SDK_ROOT="$VST3_SDK_ROOT"
cmake --build "$work/test" --parallel 3 --target mac_plugins
ctest --test-dir "$work/test" -R '^mac_plugins$' --no-tests=error -V
ls "$work/test/plugins"
```

Keep each .vst3 or .clap directory intact. The test opens the bundles by path and leaves system plug-in folders untouched. These four examples do not implement the separate MIDI audition and take-adoption operations.
