# Portable DSP · 1.0.0

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/serial-dsp/stable.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/serial-dsp/stable.md) [![Español](../../../../../images/nav/lang-es.svg)](stable.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/serial-dsp/stable.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/serial-dsp/stable.md)


[English](#serial) · [日本語](#serial.ja) · [Español](#serial.es) · [简体中文](#serial.zh)

<a id="serial"></a>
## Stable offline serial DSP

TypeScript and Python · Portable DSP 1.0.0 from reset, mono/stereo offline. Windows x64, SDK 1.1.27 and development builds, 50 cases each. Native ABI and real-time hosts excluded.

Apply gain, integer delay, hard clip, tanh, biquad, FIR (inline, resource or supported WAV), limiter or compressor to a clip. Use the graph rate and interleaved Float64LE. A required compressor detector needs matching frames and port ID. Each call starts fresh. The original archive is preserved. The example doubles and inverts each channel, then waits two frames. Compensation is metadata only. Enable the declared tail to retain the last two frames.

We preserve these calls, PCM layout, timing, resource checks and failure semantics within the SDK major version. Check status before saving. A partial result stops before the failing frame and identifies the frame, channel and node where available. Invalid graphs, missing inputs or exceeded limits raise SdkError. Limits still charge the full delay. Automation, branching, preflight and profile 1.1.0 remain outside this guarantee.

[renderPortableDspSerial](../../../sdk/reference/typescript/audio.md#renderportabledspserial) · [render_portable_dsp_serial](../../../sdk/reference/python/audio.md#render_portable_dsp_serial) · [Replay](#replay)

<a id="serial.ja"></a>
## DSPの直列処理の安定範囲

TypeScript・PythonでPortable DSP 1.0.0を初期状態からモノ／ステレオでオフライン処理。Windows x64でSDK 1.1.27と開発版を各50例で確認。ネイティブABIと実時間ホストは対象外。

クリップにゲイン、整数ディレイ、ハードクリップ、tanh、biquad、FIR（係数・リソース・対応WAV）、リミッター、コンプレッサーを直列に適用します。グラフと同じレートのFloat64LEをチャンネル交互に渡します。必須の外部検出信号はフレーム数とポートIDを合わせます。毎回初期状態から始め、元のファイルは変更しません。下の例は左右をそれぞれ反転して2倍にし、2フレーム遅らせます。補正値で出力位置は動きません。末尾の2フレームを残すにはテールを含めます。

SDKの同一メジャー版内で、呼び出し方、PCM配置、時間位置、上限判定、失敗時の扱いを維持します。保存前にstatusを確認してください。partialでは失敗フレームの直前までを返し、フレーム、チャンネル、特定できる場合はノードを示します。構造不正、必須入力の不足、上限超過はSdkErrorになります。ディレイは全長で上限を判定します。オートメーション、分岐、事前検査、プロファイル1.1.0は保証の対象外です。

[renderPortableDspSerial](../../../sdk/reference/typescript/audio.md#renderportabledspserial) · [render_portable_dsp_serial](../../../sdk/reference/python/audio.md#render_portable_dsp_serial) · [再現手順](#replay)

<a id="serial.es"></a>
## DSP en serie estable sin conexión

TypeScript y Python · Portable DSP 1.0.0 desde cero, mono o estéreo sin conexión. Windows x64, 50 casos por versión en SDK 1.1.27 y desarrollo. Se excluyen la ABI nativa y el tiempo real.

Aplica ganancia, retardo entero, recorte duro, tanh, biquad, FIR (coeficientes, recurso o WAV admitido), limitador o compresor. Usa Float64LE intercalado a la frecuencia del grafo. El detector obligatorio necesita el puerto correcto y el mismo número de tramas. Cada llamada empieza desde cero y conserva el archivo. El ejemplo invierte y duplica ambos canales y los retrasa dos tramas. La compensación solo se informa. Incluye la cola para conservar las dos últimas tramas.

Dentro de la versión mayor se mantienen las llamadas, el formato PCM, los tiempos, los límites y los errores. Comprueba status antes de guardar. Si es partial, la salida termina antes de la trama fallida e indica trama, canal y nodo si se conoce. Un grafo inválido, una entrada ausente o un límite excedido producen SdkError. Se contabiliza todo el retardo. Se excluyen automatización, ramas, comprobación previa y perfil 1.1.0.

[renderPortableDspSerial](../../../sdk/reference/typescript/audio.md#renderportabledspserial) · [render_portable_dsp_serial](../../../sdk/reference/python/audio.md#render_portable_dsp_serial) · [Reproducir](#replay)

<a id="serial.zh"></a>
## 稳定的离线串联 DSP

TypeScript 和 Python 从初始状态离线处理 Portable DSP 1.0.0 单声道或立体声。在 Windows x64 上验证 SDK 1.1.27 和开发版，各 50 例。不含原生 ABI 和实时宿主。

串联应用增益、整数延迟、硬削波、tanh、biquad、FIR（内联系数、资源或支持的 WAV）、限幅器或压缩器。按图的采样率提供交错 Float64LE。必需的外部检测信号须匹配端口 ID 和帧数。每次调用从初始状态开始，保留原文件。下例把左右声道反相并放大两倍，再延迟两帧。补偿值仅作记录。包含尾音才能保留末尾两帧。

同一 SDK 主版本内保持调用方式、PCM 布局、时间位置、资源限制和错误语义。保存前检查 status。partial 仅返回失败帧之前的音频，并标明帧、声道和可确定的节点。图结构无效、缺少必要输入或超限会引发 SdkError。仍按完整延迟计算限额。自动化、分支、预检和配置版本 1.1.0 不在保证内。

[renderPortableDspSerial](../../../sdk/reference/typescript/audio.md#renderportabledspserial) · [render_portable_dsp_serial](../../../sdk/reference/python/audio.md#render_portable_dsp_serial) · [复现步骤](#replay)

<a id="replay"></a>
## 48 kHz · [serial-delay.ostfp](../../../../../../examples/sdk/serial-delay.ostfp) · delayed-inversion

| Stereo L/R | 0 | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- | --- |
| input | 1 / −0.5 | 0.25 / −1 | 0 / 0 | — | — |
| includeTail=false | 0 / 0 | 0 / 0 | −2 / 1 | — | — |
| includeTail=true | 0 / 0 | 0 / 0 | −2 / 1 | −0.5 / 2 | 0 / 0 |

`compensationFrames = 1` · [API](../../../sdk/API_REFERENCE.md) · [TypeScript SDK replay](../../../../../../tools/check_serial_dsp.mjs) · [Python SDK replay](../../../../../../tools/check_serial_dsp.py) · [SDK 1.1.27](../../../../../releases/receipts/SDK-1.1.27.json)

```sh
npm --prefix sdk/typescript ci
npm --prefix sdk/typescript run build
node tools/check_serial_dsp.mjs sdk/typescript python sdk/python/src
# Installed npm package directory + Python executable + wheel target directory
node tools/check_serial_dsp.mjs node_modules/ostf-sdk-development python site
```

Windows x64 · Node 24.22.3 · Python 3.12.14 · 35 complete + 3 partial + 12 rejected. PCM absolute tolerance 1e−12 (tanh, compressor, limiter), 0 (other vectors). Python tracemalloc peak for one inspection and render, 3 stereo frames, 4,194,304 frames of delay, no tail, one run per build, SDK 1.1.27 → development, 67,145,279 → 44,899 bytes. No process-wide or real-time guarantee.

Machine-assisted translations · 機械翻訳補助 · Traducciones asistidas · 机器辅助翻译
