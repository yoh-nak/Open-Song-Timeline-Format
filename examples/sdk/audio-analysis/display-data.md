# Plugin analysis data / プラグイン表示用の解析データ / Datos para visualizar / 插件分析显示数据

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · [Audio Analysis](README.md) · [External analysis](external-analysis.md)

**設計案・未実装 / Proposal only / Solo propuesta / 仅设计** · 機械翻訳支援 / Machine-assisted translations / Traducción asistida / 机器辅助翻译

`develop` · source review · `39a8ca78ef0f101b06d1b061801678357d91de28` · Portable DSP C ABI 1 preview · `audio-analysis/2` offline example

## 根拠 / Source map / Fuentes / 源码索引

| ID | 実装 / Implementation / Implementación / 实现 | 宣言・例 / Declarations and examples / Declaraciones y ejemplos / 声明与示例 |
|---|---|---|
| A | SDK · PCM audit | [Python](../../../sdk/python/src/ostf_sdk/audio_analysis.py) · [TypeScript](../../../sdk/typescript/src/audio-analysis-entry.ts) · [audio-analysis/2](contract-v2.json) |
| B | C++17 · Peak, RMS, FFT | [SpectrumAnalyzer::push → Status, Frame](../../../sdk/portable-dsp/include/portable_dsp/spectrum_analyzer.hpp) · [BandMeter::push](../../../sdk/portable-dsp/include/portable_dsp/band_meter.hpp) · [SpectralProfile](../../../sdk/portable-dsp/include/portable_dsp/spectral_profile.hpp) |
| C | C++17 · LUFS, LU, True Peak | [LoudnessMeter::capabilities, progress, read_live, read, read_range](../../../sdk/portable-dsp/include/portable_dsp/loudness_meter.hpp) |
| D | C++17 · L/R, M/S | [StereoAnalyzer::Frame](../../../sdk/portable-dsp/include/portable_dsp/stereo_analyzer.hpp) |
| E | Effects · C99 / C11 examples | [duck_create_metered, duck_read_meter](../effects-host/duck_insert.h) · [duck_display_publish, duck_display_take](../effects-host/duck_display.h) · [peak_enable_output_meter, peak_read_output_meter](../effects-host/peak_insert.h) · [peak_display_publish, peak_display_take](../effects-host/peak_display.h) · [display_stress.cpp](../effects-host/display_stress.cpp) |
| F | C++17 · DSP | [Compressor](../../../sdk/portable-dsp/include/portable_dsp/compressor.hpp) · [SamplePeakLimiter](../../../sdk/portable-dsp/include/portable_dsp/sample_peak_limiter.hpp) · [Biquad](../../../sdk/portable-dsp/include/portable_dsp/biquad.hpp) · [Delay](../../../sdk/portable-dsp/include/portable_dsp/delay.hpp) |
| G | C ABI · Portable DSP | [c_api.h](../../../sdk/portable-dsp/include/portable_dsp/c_api.h) · `portable_dsp_c_abi_version`, `portable_dsp_c_capability_id`, `portable_dsp_c_design_peaking_eq`, `portable_dsp_c_compressor_settings`, `portable_dsp_c_reverb_inspect` |
| H | API / ABI | [API Reference](../../../sdk/reference/README.md) · [ABI Reference](../../../sdk/abi/README.md) · [API generator](../../../tools/build_api_reference.py) · [ABI generator](../../../tools/build_abi_reference.py) |

```text
                proposed data flow / 将来案 / propuesta / 设计
PCM in ──┬──→ DSP ──┬──→ PCM out
         │          │        applied state + revision
         └── taps ──┴────────────┘
                    ↓
    processing owner → bounded SPSC → host reader → plugin GUI
                                         ├──→ bounded history
                                         └──→ authorized summaries → Web / AI
```

```text
Illustrative fields only / 項目例 / Campos ilustrativos / 字段示例
streamId  sourceId?  instanceId  bus  tap  segment  sequence  configRevision
clock  rateHz  channelLayout  startFrame  endFrameExclusive  latencyFrames
kind  version  unit  validity  reason?  dropped  gapRanges  payload
FFT example   Fs=48000   [0,1024) → [256,1280)   513 bins   Δf=46.875 Hz
GR example    minimumGain=0.5 → maximumReductionDb=+6.0206
```

<a id="ja"></a>
## 日本語

### 1　取得できる値と不足する情報

エフェクトの前後を比較する場合も、音源の出力だけを監視する場合も、同じ解析器を使う。音源に入力バスがなければ入力は未対応とする。Aの言語別入口はWAVEの比較とPCM監査を扱う。オフライン参照例の元音声識別、対象範囲、未解析理由を再利用する。これらの入口やGにはB〜Dの共通ライブ読出し機能がない。

| 表示 | 再利用できるもの | 必要な追加設計 |
|---|---|---|
| 入出力レベル、Peak、RMS | Bは単一チャンネル1024フレームの窓掛け前の線形ピークとRMS。Eは区間ピーク | 入力・出力・サイドチェーンを区別。処理前に入力を測定。ブロックと解析窓の集計範囲を保存 |
| LUFS、True Peak | Cは44.1/48 kHz、モノ・ステレオ。再生時は400 ms、3 s、最大値、Sample Peak、True Peak。プログラム先頭からのピークは区間最大値と区別 | 能力と現在の有効値を分離。統合値とLRAはオフライン。無音や窓不足を0 LUFSにしない |
| FFT、スペクトログラム | Bは周期Hann、1024点、256フレーム間隔、513ビンの複素値・振幅・パワー。帯域の平滑値や保持値、参照統計もある | readyのみを時系列に保存。正規化、周波数間隔、欠落列を渡す。統計だけでは履歴を復元できない |
| 波形、オシロスコープ、ベクトルスコープ | ホスト所有のPCM。Dの相関値から左右の軌跡は復元できない | 時間区画の最小・最大、トリガー位置付き短区間、同期した左右点列を別々に要求。点数を制限 |
| 相関、幅、Mid/Side | Dは左右・M/SのRMS、直流を含む相関、M/Sパワー、ビンごとの右−左の位相。M/Sは和・差の半分 | 幅は算式と版を指定。例はSパワー÷(Mパワー＋Sパワー)。分母ゼロや無効位相は欠測 |
| Gain Reduction | Eのduckは補償・ミックス前の連動ゲイン最小値と終値、左右入出力ピーク。peakはバイパス合成後の最終上限制御の前後ピーク、最小ゲイン、制限フレーム数 | Eは参照例。F/Gの内部ゲイン全体は取得できない。測定段、連動グループ、適用前後、窓を明示。正の減衰量は −20 log10(gain)。ゼロは別状態。入出力ピーク比で代用しない |
| EQ応答、コンプレッサー入出力曲線 | F/Gの係数設計としきい値、比率、ニー等の設定 | 適用済み設定の版に基づく静的照会を処理外で検討。周波数Hz→振幅dB・位相rad、入力dBFS→出力dBFS。補償の有無を明示。動的な減衰と区別 |
| Reverb、Delay | Gのオフライン残響情報は尾部・遅延長など。FのDelayは設定フレーム数をホストが把握できる | 適用中の遅延、フィードバック、ミックス、尾部の実測エネルギーは提供元ごとに判定。推定残響長と実測を区別し、内部バッファを公開しない |

### 2　共通の受け渡し案

- SDKが数値、単位、時刻、欠測、受け渡しを担当し、ホストが権限と経路を管理する。プラグインが描画、操作、配色、配置、アニメーションを選ぶ。表示周期とDSPの周期を分ける。ノブ操作は既存のパラメーター経路で扱う。
- 上の項目例では半開区間を使う。原音・処理・出力の時計を分け、先読み遅延を明記する。シーク、ループ、レート変更で区間番号を更新し、古い履歴を切る。元音声への対応が不明ならSource Tickを作らない。Cの相対位置は選択開始位置を加算し、既に絶対位置のprogressには再加算しない。
- Eの単一生産者・単一消費者方式を出発点とする。処理担当だけがDSPを読み、成功した非空ブロックや完成した窓を事前確保領域へ公開する。GUIから処理中のハンドルを直接読まない。コールバックでは確保、待機、再試行ループ、描画、通信を避ける。重い解析は許可された有限コピーをワーカーへ渡す。処理期限の保証は別途測定する。
- メーターは区間最大・最小と最新値を区別し、RMSを結合する場合は重複しない区間の二乗和と標本数を使う。履歴は固定容量とし、満杯なら新規列を落として次回に欠落数と範囲を伝える。消費側は空・使用中なら次の更新まで待つ。複数画面への配布は処理外で行う。破棄前に双方を停止する。
- GのABI版確認と能力ID列挙を踏襲する。必要性が実証された場合だけ、任意の版付き能力、別の読取ハンドル、サイズ付き固定幅ヘッダー、呼出側バッファへのコピーを検討する。既存構造体は変更しない。未対応・空・準備中・容量不足・区間変更を区別する。容量不足では必要量を返して未消費とし、所有権やC++型を境界越しに渡さない。
- DAW、VST3、CLAP、AU、独立ホストへの接続は利用側で行う。外部アプリ、Web、AIにはホストが許可した読み取り専用の要約か範囲限定データを渡す。PCMや内部ポインターの自動送信は行わない。

### 3　将来の着手条件

既存の解析とDSP開発を継続する。独立した複数の利用側で不足が再現した時点で、まずメーターとFFTの最小範囲を検討する。CとC++で同一PCMを分割して照合し、無音、短入力、左右逆相、バイパス、先読みとドレイン、シーク、遅い読取、満杯、旧ライブラリ、処理時間と音声不変性を検証する。実装後にHのAPI Referenceへ意味・単位・例、ABI Referenceへヘッダー宣言・サイズ・寿命・エラーを掲載する。今回の根拠はソース調査のみ。GUI、ホスト動作、リアルタイム性能は未検証。

<a id="en"></a>
## English

### 1　Available data and gaps

Use the same analyzers before and after an effect or at an instrument output. An absent input bus is unsupported. A exposes WAVE comparison and PCM audits. Reuse source identity, selection and gap reasons from the offline example. Neither those language entries nor G expose a common live reader for B–D.

| Display | Reuse | Proposed work |
|---|---|---|
| Input/output levels, Peak, RMS | B reports linear peak and RMS before windowing over 1024 samples of one channel. E reports interval peaks | Identify input, output and sidechain. Measure before in-place mutation. Preserve block and window spans |
| LUFS, True Peak | C supports 44.1/48 kHz mono/stereo. Playback includes 400 ms and 3 s readings, maxima, sample and true peaks over the prefix | Distinguish capabilities from available values and prefix peaks from interval peaks. Integrated and LRA are offline. Never substitute 0 LUFS for silence or short input |
| FFT, spectrogram | B has periodic Hann, 1024 points, hop 256, 513 complex bins, amplitude and power, band smoothing and holds, reference statistics | Keep ready columns with normalization, frequency spacing and gaps. Statistics alone lose time order |
| Waveform, oscilloscope, vectorscope | [Offline marker extrema](ms-marker-pcm.md) with absolute L/R frame positions. [Offline synchronous L/R points](ms-marker-pcm.md) at one sample peak per window, up to 4096 points per batch. D correlation cannot reconstruct paired points | Separate bounded bucket extrema, triggered slices and synchronous L/R pairs |
| Correlation, width, Mid/Side | [Direct selections](stereo-selection.md) can locate mono loss intervals without markers. Use refilter_stereo_selection on a pinned windowed result to adjust thresholds without reopening files. With the original WAV, audition_stereo_interval returns synchronized stereo and mono PCM for one detected interval. Optional pre_frames and post_frames extend both clips inside the measured selection while interval.frames stays fixed. Use stereo_selection_bands for the full selection even without detections. Set blocks_per_point to group 1024-frame FFT blocks into up to 4096 offline points. Draw each point over its actual source frames. With include_levels=True, use levels.input.dbfs for absolute RMS dBFS and monoFoldDown.changeDb for relative change. For separate L/R meters use include_channels=True and read levels.left.dbfs and levels.right.dbfs. Zero RMS has null dbfs. With include_balance=True, channelBalance.balance is positive toward the right. Check status before displaying rightMinusLeftDb. With include_correlation=True, show zero-lag correlation on a signed scale. Leave gaps for null values. With correlation_floor_dbfs, distinguish weak channels using correlationLevel.status while retaining the raw correlation. For stereo_selection_bands with below_correlation, draw correlationIntervals on the corresponding bandIndex lanes using half-open source frames. With group_intervals=True use correlationGroups for navigation and overlaps for exact simultaneous spans. Set min_simultaneous_bands for simultaneousDuration.totalFrames and continuous ranges across membership changes. For threshold controls, request pin_history=True and use refilter_band_history with an independently retained historyId. Use audition_band_ranges with that history ID for full-band stereo and mono PCM from simultaneousDuration.ranges. For score-bound history, propose_band_markers returns read-only markers with exact Source Tick boundaries and local evidence for each active band. Use audition_band_markers with separate history and proposal pins to retrieve full-band PCM by candidate ID. Draw marker.frames separately from the padded stereo.frames. Supply the original score to map every endpoint to Source Tick, including across tempo changes. Use stereo_loss_bands for per-band side energy from the verified WAV. With include_mono=True, read monoFoldDown.status before showing retained or changeDb. A null dB value can indicate silence or cancellation. Use rank_stereo_intervals to order detections by integrated side energy and audition_stereo_intervals to compare several intervals from one WAV read. [Offline audition windows](ms-marker-pcm.md) report full-band correlation, RMS and side power fraction per window or across unique selected frames with and without audition context. Optional mono fold-down reports power retention and dB change. Distinguish silence and cancellation when dB is unavailable. Mono loss intervals group consecutive windows below a power retention threshold. Silent windows and windows below the optional input power floor separate intervals. The duration filter counts actual frames. Saved mono measurements support threshold changes without file reads. For interval overlays use intervals_only and use mono_loss_evidence to verify the selected row and retrieve its interval windows. Use audition_mono_loss for original stereo PCM and optionally include_mono=True for a synchronized float32le half-sum. The host must invalidate stale selections. D reports L/R and M/S RMS, correlation including DC, M/S power and per-bin R−L phase. M/S are half sum and half difference | Version width definitions such as S power divided by M plus S power. Mark zero denominators and undefined phase unavailable |
| Gain reduction | E duck reports linked minimum and final gain before makeup and mix, and L/R input/output peaks. Peak measures the final cap after bypass blending, before/after peaks, minimum gain and limited frames | E is example code. F/G lack general internal gain readback. Specify stage, link group, placement and window. Positive attenuation is −20 log10(gain). Represent zero separately. Input/output peak ratios cannot replace applied gain |
| EQ response, compressor transfer | F/G coefficient design, threshold, ratio and knee settings | Consider off-thread static queries bound to the applied revision. Hz to dB and phase in rad, input to output dBFS with explicit makeup. Keep actual dynamic reduction separate |
| Reverb, delay | G inspects offline tail and latency. Host knows configured F delay frames | Negotiate applied delay, feedback, mix and measured tail energy separately. Distinguish predictions from measurements. Keep internal buffers private |

### 2　Proposed handoff

- SDK supplies measurements, units, timing, gaps and handoff. Host controls routing and permissions. Plugins choose rendering, controls, color, layout and animation. Decouple refresh from processing. Keep knob changes on existing parameter paths.
- Use half-open spans on named source, processing or output clocks with explicit lookahead latency. Start a new segment and clear history on seek, loop or rate change. Require a source mapping for Source Tick. Add the selection origin to relative C readings only once. Progress is already absolute.
- Start from E’s one-producer, one-consumer bridge. Only the processing owner reads DSP state. Publish completed windows or successful nonempty blocks into preallocated storage. GUI never polls the active DSP handle. Avoid callback allocation, waiting, spinning, drawing and network access. Offload heavier work via bounded authorized copies. Measure deadlines separately.
- Separate extrema and latest values. Merge RMS via sums of squares and counts over disjoint ranges. Drop incoming columns on full history and report count and ranges at the next opportunity. Empty or busy readers retry next tick. Fan out off-thread. Stop both owners before disposal.
- Follow G’s ABI version and capability enumeration. Only if needed, consider optional versioned capabilities, a separate reader, sized fixed-width headers and caller-owned copies. Leave old structures intact. Distinguish unsupported, empty, warming up, insufficient capacity and segment change. Report required capacity without consuming on short buffers. Keep ownership and C++ types local.
- Consumers handle DAW, VST3, CLAP, AU and standalone bindings. External apps, Web and AI receive authorized read-only summaries or bounded pages through the host. No automatic PCM or pointer forwarding.

### 3　When to implement

Continue current DSP and analysis work. Reproduce gaps in independent consumers before considering meters and FFT first. Compare C and C++ on identical PCM with varied blocks. Test silence, short input, opposite polarity, bypass, lookahead, drain, seek, stalled readers, overflow, older libraries, processing time and unchanged audio. After implementation, put semantics, units and examples in H’s API Reference and declarations, sizes, lifetimes and errors in the ABI Reference. Source review only. No GUI, host or real-time verification here.

<a id="es"></a>
## Español

### 1　Datos disponibles y necesidades

Reutilizar los analizadores antes y después de un efecto o a la salida de un instrumento. Si no existe bus de entrada, indicar que no se admite. A compara WAVE y audita PCM. Reutilizar identidad, selección y motivos de lagunas del ejemplo sin conexión. Ni esas entradas ni G ofrecen una lectura común en vivo de B–D.

| Vista | Disponible | Propuesta |
|---|---|---|
| Niveles de entrada y salida, Peak, RMS | B mide pico lineal y RMS antes de aplicar la ventana en 1024 muestras de un canal. E mide picos por intervalo | Distinguir entrada, salida y cadena lateral. Medir antes de sobrescribir. Conservar los intervalos de bloque y ventana |
| LUFS, True Peak | C admite 44,1/48 kHz mono y estéreo. En reproducción ofrece 400 ms y 3 s, máximos, pico de muestra y pico real acumulados | Separar capacidad y validez, picos acumulados y por intervalo. Integrada y LRA sin conexión. No sustituir silencio ni falta de muestras por 0 LUFS |
| FFT, espectrograma | B ofrece Hann periódica, 1024 puntos, salto 256, 513 valores complejos, amplitud y potencia, suavizado y retención por banda y estadísticas de referencia | Guardar columnas listas, normalización, paso en Hz y lagunas. Las estadísticas pierden el orden temporal |
| Forma de onda, osciloscopio y vectorscopio | PCM del anfitrión. La correlación de D no reconstruye los puntos | Limitar por separado extremos por intervalo, segmentos con disparo y pares L/R sincronizados |
| Correlación, anchura, Mid/Side | D mide RMS L/R y M/S, correlación con componente continua, potencia M/S y fase R−L por frecuencia. M/S son semisuma y semidiferencia | Versionar la anchura, por ejemplo potencia S dividida por la suma de potencias M y S. Marcar denominador cero y fase indefinida |
| Reducción de ganancia | En E duck mide ganancia enlazada mínima y final antes de compensar y mezclar, y picos L/R de entrada y salida. Peak mide el tope final tras mezclar el bypass, picos antes y después, ganancia mínima y tramas limitadas | E es un ejemplo. F/G carecen de consulta general de ganancia interna. Indicar etapa, grupo, punto y ventana. Atenuación positiva −20 log10(ganancia). Separar el cero. El cociente de picos no sustituye la ganancia aplicada |
| Respuesta de EQ y curva del compresor | F/G diseñan coeficientes y reciben umbral, relación y rodilla | Consultar fuera del hilo de audio la revisión aplicada. Hz a dB y fase en rad, entrada a salida en dBFS con compensación explícita. Separar la reducción dinámica |
| Reverberación y retardo | G inspecciona cola y latencia sin conexión. El anfitrión conoce las tramas de retardo en F | Negociar retardo aplicado, realimentación, mezcla y energía medida de cola. Distinguir predicción y medición. Mantener privados los búferes |

### 2　Entrega propuesta

- El SDK entrega medidas, unidades, tiempos y lagunas. El anfitrión controla rutas y permisos. El complemento elige dibujo, controles, colores, distribución y animación. Separar refresco y proceso. Mantener la vía actual de parámetros.
- Intervalos semiabiertos en el reloj de origen, proceso o salida con latencia explícita. Cambiar segmento y limpiar historial al saltar, repetir o cambiar frecuencia. Exigir correspondencia de origen para Source Tick. Sumar el inicio de selección solo a lecturas relativas de C. El progreso ya es absoluto.
- Partir del puente de E con un productor y un consumidor. Solo el propietario de proceso lee el DSP. Publicar ventanas completas o bloques válidos no vacíos en memoria reservada. La interfaz nunca consulta el procesador activo. Evitar reservas, esperas, reintentos activos, dibujo y red en audio. Derivar tareas pesadas mediante copias acotadas autorizadas. Medir los plazos aparte.
- Distinguir extremos y último valor. Combinar RMS con sumas de cuadrados y conteos de tramos disjuntos. Si se llena el historial, descartar columnas entrantes e informar después de cantidad y rangos. Si está vacío u ocupado, volver al próximo refresco. Distribuir fuera del hilo de audio y detener ambos extremos antes de liberar.
- Seguir la versión ABI y enumeración de capacidades de G. Si se justifica, añadir capacidades opcionales versionadas, lector separado, cabeceras de ancho fijo con tamaño y copias del llamador. Mantener estructuras previas. Diferenciar no admitido, vacío, en preparación, espacio insuficiente y cambio de segmento. Indicar tamaño sin consumir si falta espacio. Mantener propiedad y tipos C++ locales.
- El consumidor adapta DAW, VST3, CLAP, AU y anfitriones independientes. Aplicaciones externas, Web e IA reciben resúmenes autorizados de solo lectura o páginas limitadas. No enviar PCM ni punteros automáticamente.

### 3　Cuándo implementar

Continuar el desarrollo actual. Reproducir carencias en consumidores independientes antes de abordar medidores y FFT. Comparar C y C++ con idéntico PCM y distintos bloques. Probar silencio, entrada breve, polaridad opuesta, bypass, anticipación, drenaje, saltos, lector detenido, desbordamiento, bibliotecas antiguas, tiempo y audio intacto. Tras implementar, documentar semántica, unidades y ejemplos en API Reference de H, y declaraciones, tamaños, vigencia y errores en ABI Reference. Solo revisión de código, sin validar interfaz, anfitrión ni tiempo real.

<a id="zh"></a>
## 简体中文

### 1　现有数据与缺口

效果器前后和乐器输出共用分析器。没有输入总线时标记输入不支持。A的语言入口提供WAVE比较和PCM审计。复用离线示例的音源标识、选区和未分析原因。这些入口及G均未提供B至D的通用实时读取接口。

| 显示 | 可复用 | 拟补充 |
|---|---|---|
| 输入输出电平、Peak、RMS | B提供单通道1024帧加窗前的线性峰值与RMS。E提供区间峰值 | 区分输入、输出和侧链。在覆盖输入前测量。保留处理块和分析窗范围 |
| LUFS、True Peak | C支持44.1/48 kHz单声道及立体声。播放时提供400 ms和3 s读数、最大值、累计采样峰值及真峰值 | 分开能力和当前有效性，区分累计峰值和区间峰值。综合响度与LRA离线计算。静音或长度不足时不能填0 LUFS |
| FFT、频谱图 | B使用周期Hann窗、1024点、步长256，含513个复数频点、幅度、功率、频带平滑及保持值、参考统计 | 仅保存就绪列，附归一化、频率间隔及缺失列。统计值无法还原时序 |
| 波形、示波器、立体声矢量图 | 宿主持有PCM。D的相关系数无法还原成对轨迹 | 分别限量提供分段极值、带触发位置的短片段和同步左右点对 |
| 相关性、宽度、Mid/Side | D提供左右和M/S的RMS、含直流的相关系数、M/S功率及各频点右减左相位。M/S为半和与半差 | 宽度公式带版本，例如S功率除以M与S功率之和。分母为零或相位无效时标记缺测 |
| 增益衰减 | E的duck测补偿及混合前的联动最小和最终增益、左右输入输出峰值。peak测旁通混合后最终限幅前后峰值、最小增益和限幅帧数 | E为示例。F/G缺少通用内部增益读取。标注阶段、联动组、测量点和区间。正衰减量为−20 log10(增益)。零单独标记。输入输出峰值比不能替代实际增益 |
| EQ响应与压缩器曲线 | F/G的系数设计和阈值、压缩比、拐点设置 | 在音频线程外查询已应用版本的静态响应。Hz对应dB与弧度相位，输入输出用dBFS，标明是否补偿。动态衰减另列 |
| 混响与延迟 | G离线查询尾音和延迟长度。宿主知道F的延迟帧数 | 分别协商当前延迟、反馈、混合及实测尾音能量。区分预测与实测，保持内部缓冲区私有 |

### 2　数据交接方案

- SDK提供数值、单位、时间、缺测及交接。宿主管理路由与权限。插件决定绘制、控件、颜色、布局与动画。刷新和处理独立，旋钮沿用参数通路。
- 使用半开区间并区分源、处理、输出时钟，标明前瞻延迟。跳转、循环或采样率变化时换段并清除历史。Source Tick需要源映射。C的相对读数只加一次选区起点，进度已是绝对位置。
- 沿用E的单生产者单消费者思路。仅处理方读取DSP，向预分配存储发布完整窗口或成功的非空块。GUI不直接读取活动处理器。音频回调避免分配、等待、自旋、绘图与网络。较重任务以授权的有限副本交给工作线程。另测处理期限。
- 分开极值和最新值。仅对不重叠区间用平方和与样本数合并RMS。历史已满则丢弃新列，下次报告数量和范围。空或忙时等下一次刷新。多端分发在音频线程外进行，销毁前停止两端。
- 沿用G的ABI版本和能力枚举。确有需要时考虑带版本的可选能力、独立读取句柄、带大小的定宽头和调用者缓冲区。保留旧结构。区分不支持、空、准备中、容量不足、换段。空间不足时报告所需容量且不消费。所有权及C++类型留在本地。
- 使用方适配DAW、VST3、CLAP、AU和独立宿主。外部应用、Web和AI只经宿主取得授权只读摘要或有限分页。不自动外发PCM或指针。

### 3　实施条件

继续现有开发。先在独立使用方复现缺口，再考虑电平表和FFT。用相同PCM和不同分块比较C与C++。测试静音、短输入、左右反相、旁通、前瞻、排空、跳转、慢读取、溢出、旧库、处理时间及音频不变性。实现后在H的API Reference记录含义、单位和示例，在ABI Reference记录声明、大小、生命周期和错误。本次仅检查源码，未验证GUI、宿主或实时性能。
