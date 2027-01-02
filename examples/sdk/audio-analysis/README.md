# Audio Analysis · audio-analysis/1 + audio-analysis/2

[日本語](#ja) · [English](#en) · [Timing / 時刻補正 / Ajuste temporal / 时间校正](timing.md) · [Español](#es) · [简体中文](#zh)

[Plugin display data proposal / プラグイン表示データの設計案 / Propuesta de visualización / 插件显示数据提案](display-data.md)

[External analysis plan / 外部解析の設計案 / Plan de análisis externo / 外部分析计划](external-analysis.md)

[Peak search / ピーク探索 / Picos / 峰值搜索](octave-boundary.md)

[Takes / 実録音 / Grabaciones / 录音](search-transfer.md)

[Periods / 周期検出 / Períodos / 周期检测](period-limits.md)

[Continuity / 前後の音高 / Continuidad / 音高连续性](period-context.md)

[Note boundaries / 音符境界 / Límites de nota / 音符边界](period-harmonics.md)

[Validation / 別区間での検証 / Validación / 分段验证](boundary-validation.md)

[Pitch offsets / 音高差 / Desviaciones / 音高偏差](signed-offsets.md)

[Half period / 半周期 / Medio período / 半周期](half-period.md)

[Pitch ceiling / 音高探索の上限 / Límite de frecuencia / 音高上限](pitch-ceiling.md)

[Octave checks / 高音域の照合 / Revisión de octavas / 高音核对](ceiling-context.md)

[Harmonic bands / 倍音帯域 / Bandas armónicas / 谐波频带](octave-bands.md)

[Fixed vote / 固定判定 / Voto fijo / 固定判定](band-validation.md)

[Double period / 2倍周期 / Periodo doble / 双倍周期](double-period.md)

[Adjacent periods / 前後の周期 / Periodos vecinos / 相邻周期](adjacent-period.md)

[Local periods / 周期の再探索 / Periodos locales / 周期重搜](period-drift.md)

[Shared shifts / 共通の音高変位 / Desplazamiento común / 共同音高偏移](shared-drift.md)

[Instrument comparison / 楽器別の周期比較 / Por instrumento / 分乐器比较](period-transfer.md)

[Ceiling groups / 上限別の候補 / Grupos por límite / 上限分组](ceiling-groups.md)

[Upper-only context / 高い上限だけの推定 / Solo límite alto / 仅高上限](wide-context.md)

[Odd harmonics / 奇数次倍音 / Armónicos impares / 奇次谐波](odd-bands.md)

[Detection limits / 検出限界 / Límites de detección / 检测限度](odd-limits.md)

[Repeated detection / 倍音の再検出 / Detección repetida / 重复检测](odd-repeat.md)

[Power sums / 帯域パワー合計 / Suma de potencias / 频带功率求和](odd-sum.md)

[Window levels / 窓ごとの音量差 / Niveles por ventana / 分窗电平](odd-normalized.md)

[Weight limits / 重みの上限 / Límites de peso / 权重上限](odd-capped.md)

[Local noise / 局所雑音の推定 / Ruido local / 局部噪声](local-noise.md)

[Noise smoothing / 雑音推定の平滑化 / Suavizado de ruido / 噪声估计平滑](noise-smoothing.md)

[Causal estimates / 先読みなしの雑音推定 / Estimación causal / 因果噪声估计](causal-noise.md)

[Variable blocks / 可変長ブロック / Bloques variables / 可变长度块](noise-blocks.md)

[Stereo noise / ステレオ雑音推定 / Ruido estéreo / 立体声噪声估计](stereo-noise.md)

[Mid/Side noise / Mid/Side雑音推定 / Ruido Mid/Side / Mid/Side噪声估计](ms-noise.md)

[Mono fold-down / モノラル化による減衰 / Suma mono / 单声道混合](ms-delay.md)

[Mono retention / モノラル残存率 / Potencia retenida / 单声道保留比例](ms-gain.md)

[Band correlation / 帯域別相関 / Correlación local / 局部相关性](ms-correlation.md)

[Rolling correlation / 相関の時間集計 / Correlación móvil / 滑动相关性](ms-rolling.md)

[Stereo blocks / 相関の可変長入力 / Bloques estéreo / 立体声分块](ms-blocks.md)

[Stereo rates / 相関のレート指定 / Muestreo estéreo / 立体声采样率](ms-rates.md)

[Measurement bins / 測定点と時間 / Frecuencias y tiempos / 频点与时长](ms-measurement.md)

[Meter duration / 集計時間の指定 / Duración del medidor / 统计时长](ms-duration.md)

[Polarity response / 極性反転への応答 / Inversión de polaridad / 极性反转响应](ms-response.md)

[Stereo stability / 相関の安定性 / Estabilidad estéreo / 相关稳定性](ms-stability.md)

[Weak correlation / 弱い相関の警告 / Correlación débil / 弱相关警告](ms-alerts.md)

[Alert hysteresis / 警告の開始と解除 / Histéresis de avisos / 警告迟滞](ms-release.md)

[Alert timing / 警告のフレーム位置 / Posición de avisos / 警告帧位置](ms-alert-frames.md)

[Review intervals / 警告の確認区間 / Intervalos de revisión / 警告检查区间](ms-alert-review.md)

[Audition groups / 試聴区間の統合 / Grupos de escucha / 回听区间合并](ms-auditions.md)

[Audition context / 試聴の前後の余白 / Márgenes de escucha / 回听前后余量](ms-context.md)

[Audition PCM / 試聴用PCM / PCM para escucha / 回听PCM](ms-pcm.md)

[Recheck alerts / 保存警告の再検証 / Verificar avisos / 重新验证警告](ms-recheck.md)

[Review ticks / 試聴区間のSource Tick / Posiciones Source Tick / 回听区间的Source Tick](ms-ticks.md)

[Review markers / 確認用マーカー候補 / Marcadores de revisión / 检查标记候选](ms-markers.md)

[Stereo selection / ステレオ区間測定 / Selección estéreo / 立体声区间测量](stereo-selection.md)

[Marker PCM / 候補IDで試聴 / PCM por ID / 标记PCM](ms-marker-pcm.md)

[Octave probe / オクターブ候補の検証 / Prueba de octavas / 八度候选验证](octave-probe.md)

[Octave context / 前後の窓とオクターブ判定 / Contexto de octava / 八度判断与相邻窗口](octave-context.md)

[Level and phase / 振幅比と位相差 / Amplitud y fase / 振幅比与相位差](noise-phase.md)

[Joint peak estimation / 近接ピークの同時推定 / Estimación conjunta de picos / 相邻峰值联合估计](noise-joint.md)

[Multiple upper peaks / 複数の高域ピーク / Varios picos altos / 多个高频峰值](noise-multi.md)

[Upper-band peaks / 高域ピーク / Picos de alta frecuencia / 高频峰值](noise-peaks.md)

[Noise correlation / 雑音の相関 / Correlación del ruido / 噪声相关性](noise-covariance.md)

[Noise and upper partials / 相関雑音と高次倍音 / Ruido y parciales / 相关噪声与高次谐波](noise-shapes.md)

[Pitch under noise / 雑音下の音高推定 / Tono con ruido / 噪声下的音高估计](noise-grid.md)

[Synthetic pitch controls / 合成音の音高検証 / Pruebas de tono sintético / 合成音音高验证](tone-controls.md)

[Spectral peak ranks / スペクトルピークの順位 / Orden de picos / 频谱峰排名](string-ranks.md)

[Window boundaries / 解析窓の境界 / Límites de ventana / 窗口边界](string-boundary.md)

[Window comparison / 解析窓の比較 / Comparación de ventanas / 分析窗比较](string-windows.md)

[Harmonic changes / 倍音の変化 / Cambios armónicos / 谐波变化](string-harmonics.md)

[False positives / 誤検出の内訳 / Falsos positivos / 误检分类](string-audit.md)

[Skipping weak peaks / 弱い候補の見送り / Omitir picos débiles / 跳过弱峰](string-gate.md)

[String spacing / 弦楽器の発音間隔 / Intervalos de cuerda / 弦乐起音间隔](string-spacing.md)

[Weak peak ranking / 弱いピークの選別 / Selección de picos débiles / 弱峰筛选](string-ranking.md)

[Repeated string starts / 弦楽器の同音再発音 / Repeticiones de cuerda / 弦乐同音再发音](string-misses.md)

[String onset timing / 弦楽器の発音時刻 / Ataques de cuerda / 弦乐起音时间](strings-advance.md)

[Instrument timing / 楽器別の発音時刻 / Tiempo por instrumento / 分乐器起音时间](instruments.md)

[Pre-onset level / 発音直前の音量 / Nivel previo / 起音前电平](prelevel.md)

[Onset shift audit / 発音時刻の補正検証 / Ajuste de ataques / 起音偏移核对](shift.md)

[Attack timing / 発音時刻 / Tiempo de ataque / 起音时刻](attack.md)

[Short bursts / 短い過渡音 / Transitorios breves / 短暂瞬态](burst.md)

[Emerging peaks / 新しいピーク / Picos emergentes / 新出现的峰](emergence.md)

[Partial growth / 倍音の変化 / Cambio de parciales / 分音变化](growth.md)

[Envelopes / 音量変化 / Envolventes / 音量包络](envelope.md)

[Balanced takes / 録音別比較 / Comparación por toma / 分录音比较](balanced.md)

[Harmonic coincidence / 位相変化の同時性 / Coincidencia armónica / 谐波同步变化](coincidence.md) · [Phase / 位相 / Fase / 相位](phase.md) · [Repeats / 同音再発音 / Repeticiones / 同音再发音](repeat.md) · [Harmonics / 倍音 / Armónicos / 谐波](harmonics.md) · [Transients / 瞬間的な立ち上がり / Transitorios / 瞬态](transient.md) · [Persistence / 持続性 / Persistencia / 持续性](persistence.md) · [Candidates / 発音候補 / Candidatos / 起音候选](candidates.md) · [Refinement / 個別推定 / Ajuste individual / 逐个定位](refinement.md)

機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[v1 · JSON](contract-v1.json) · [v2 · JSON](contract-v2.json) · [Block tests](test_blocks.py) · [Onsets / 発音位置 / Ataques / 起音](onsets.md) · [Host · Python](analysis.py) · [Fixture](fixture.py) · [Comparison](evaluate.py) · [Tests](test_exchange.py) · [Scope](FEATURES.tsv)

<a id="ja"></a>
## 日本語

長い区間には audio-analysis/2 と予算を明示します。既定は従来どおり192,000フレームです。下図の境界で打音を1回検出し、20 ms後の再検出を抑えます。読み込み単位を変えても音高窓、直前の音量、発音間隔を維持します。ラウドネスは同じ区間を別途連続測定します。別の依頼には状態を引き継ぎません。元ファイルの複製と結果はメモリを使います。

このリポジトリのPython SDKとPortable DSPを一緒に使うオフライン参照例です。スコアの形式や既存の解析APIは変更しません。下の手順では4秒のミックスから音高、発音位置、テンポ、音量を測り、選んだ4件を確認用の編集レイヤーに渡します。各コマンドは新しいファイルに書きます。提案を確認し、承認する場合だけ表示されたダイジェストを適用時に指定します。元音声とスコアは変更しません。音声の書き出しやスコアへの反映は別の操作です。

PCM16/24のモノとステレオに対応します。WAV全体のSHA-256と、実際に読み込んだ区間の交互配置float32 PCMのSHA-256を区別します。区間は元音声の先頭を0とし、終端を含みません。解析済みで値を推定できない場合は理由を、未解析の場合は種類別に範囲と理由を返します。24 kHzの歌声ではラウドネスが未対応です。スコアとフレーム0のSource Tickを指定したときだけ、SDKがスコアのPPQと記載テンポから分数のSource Tickを求めます。テンポ推定値で置き換えません。タイムストレッチ、反復展開、演奏時刻への変換は対象外です。

音高は単音の周期性、テンポは隣り合う発音の間隔が中央値の±5%に入る割合を示します。正解の確率ではありません。発音位置は直前と現在の10ミリ秒窓のRMSを使い、最初の窓は比較用です。テンポは1発音を1拍と仮定するので倍・半テンポを区別できません。音量は全チャンネルの統合LUFSとゲート通過数を返します。発音と音量の信頼度はnullです。

<a id="en"></a>
## English

Select audio-analysis/2 and raise the budget for longer selections. The default stays at 192,000 frames. At the boundary below one attack survives and the repeat 20 ms later is suppressed. Reads preserve pitch windows, previous RMS and attack intervals. Loudness uses a separate continuous pass. Separate requests reset state. The source snapshot and results still consume memory.

This offline repository example combines the Python SDK and Portable DSP. Existing APIs and score formats stay unchanged. Measure pitch, attacks, tempo and integrated loudness in a four-second mix. Review the proposed edits before supplying the printed proposal digest. Each command creates a fresh file. Application writes a separate guide layer. Rendering and score adoption remain separate host actions.

Use mono or stereo PCM16/24. The WAV hash covers the entire file. The PCM hash covers only the processed interleaved float32 prefix. Intervals are zero-based, end-exclusive original frames. An unavailable estimate carries a reason. Unanalyzed spans are separate per metric, including loudness at 24 kHz. With a score and explicit Source Tick for frame zero, the SDK maps frames to exact fractions using global PPQ and written tempos. Estimated BPM never drives mapping. No stretch, unfolded repeats or performance clock.

Pitch confidence measures periodicity. Tempo confidence counts the fraction of adjacent intervals within 5% of the median. Neither estimates correctness probability. Attacks compare consecutive 10 ms RMS cells, using the first as context. One onset per beat is assumed, so half/double tempo remains ambiguous. Loudness uses all channels and reports gated block counts. Attacks and loudness have null confidence.

<a id="es"></a>
## Español

Para ampliar el intervalo, elija audio-analysis/2 y aumente el límite predeterminado de 192 000 fotogramas. En el límite ilustrado se detecta un ataque y se descarta la repetición 20 ms después. Las lecturas conservan las ventanas de tono, el RMS anterior y los intervalos. La sonoridad usa otra pasada continua. Cada solicitud reinicia el estado. La copia y los resultados ocupan memoria.

Este ejemplo local combina el SDK Python y Portable DSP sin cambiar el formato de la partitura ni las API existentes. Mide altura, ataques, tempo y sonoridad de una mezcla de cuatro segundos. Revisa las propuestas antes de indicar su resumen de aprobación. Cada comando crea un archivo nuevo. Aplicar crea una capa de guías separada. El audio original y la partitura se conservan.

Se admite PCM16/24 mono y estéreo. Se identifican por separado el WAV completo y el PCM float32 entrelazado procesado. Los intervalos parten del fotograma cero original y excluyen el final. Se distingue la falta de estimación de los intervalos sin analizar, incluida la sonoridad a 24 kHz. Con la partitura y el Source Tick del fotograma cero, el SDK usa PPQ global y tempos escritos para calcular fracciones exactas. No usa el tempo estimado, estiramiento ni repeticiones desplegadas.

La confianza indica periodicidad o proporción de intervalos dentro del 5% de la mediana. No es una probabilidad. Se supone un ataque por pulso. Los ataques comparan ventanas RMS de 10 ms y la sonoridad integrada cuenta bloques aceptados de todos los canales. En ambos casos la confianza es nula.

<a id="zh"></a>
## 简体中文

长区间请指定 audio-analysis/2 并提高默认的 192,000 帧预算。下图中边界处只检测到一次起音，20 ms 后的重复被抑制。跨块保留音高窗口、前一段 RMS 和起音间隔。响度另做一次连续测量。新的请求会重置状态。源文件快照和结果仍占用内存。

此离线示例结合 Python SDK 和 Portable DSP，不改变现有 API 或曲谱格式。测量四秒混音中的音高、起音、速度和响度。检查提案后再提供对应摘要。每条命令新建文件，应用只生成独立的编辑参考层。原始音频与曲谱不变，渲染和写入曲谱由宿主另行处理。

支持单声道和立体声 PCM16/24。分别标识整个 WAV 和实际处理的交错 float32 PCM。区间从原始音频第零帧开始计数，不含结束帧。无法估计的结果和未分析区间分别记录原因。24 kHz 不支持响度。提供曲谱及第零帧的 Source Tick 后，SDK 使用全局 PPQ 和谱面速度计算精确分数。不会使用估计速度，也不展开重复或进行时间拉伸。

音高置信度表示周期性，速度置信度表示与中位数相差不超过 5% 的起音间隔比例，均非正确概率。每个起音按一拍计算。起音比较相邻 10 毫秒窗口的 RMS，整体响度使用全部声道并报告通过门限的块数。两者的置信度均为空。

## Exchange · Python 3.11+ · C++17

```text
request(wav, *, start=0, end=None, channel=0, budget=192000, score=None, origin=None, contract="audio-analysis/1") -> dict
analyze(req, wav, worker, score=None, *, block_frames=4096) -> dict
propose(result, ids, target_lufs=-18) -> dict
apply(result, proposal, approval, wav, worker, score=None) -> dict
compare(a, b) -> list[dict]

WAV <= 64 MiB   score <= 1000000 B   channel 0..1   budget 1..192000 (v1) / 1..1920000 (v2) frames
                 24000 Hz    44100 Hz    48000 Hz
pitch / onset / tempo   +           +           +
integrated loudness     -           +           +

48 kHz    0        4800         28800                      192000
mix       |---------^-------------^--- ... -------------------|
Source Tick         96            576                        3840
pitch     [0 --------------------------------- 190464) [1536 tail]
onset     [0 ------------------------------------------- 192000)
tempo     [0 ------------------------------------------- 192000)
loudness  [0 ------------------------------------------- 192000)
```

`ValueError` for invalid selections, stale inputs, missing estimates selected for editing or a mismatched approval. SDK errors propagate for unsupported score clocks. `FileExistsError` protects previous outputs. The caller supplies a trusted worker path. The digest binds a reviewed local proposal and does not authenticate a reviewer. Application remeasures the original snapshot before writing. A changed engine result requires review again.

```sh
cd examples/sdk/audio-analysis
d=../../../sdk
c++ -std=c++17 -O2 -I$d/portable-dsp/include $d/portable-dsp/examples/loudness_meter.cpp -o meter
python fixture.py take
python analysis.py --output result.json analyze take/request.json take/mix.wav ./meter --score take/guide.ostf
python analysis.py --output edits.json propose result.json pitch@8192-10240 onset@4320-5280 tempo@0-192000 loudness@0-192000
# Review edits.json first. Replace APPROVED_DIGEST with the printed proposal digest.
python analysis.py --output guides.json apply result.json edits.json take/mix.wav ./meter --score take/guide.ostf --approved-sha256 APPROVED_DIGEST
python analysis.py --output second.json analyze take/request.json take/mix.wav ./meter --score take/guide.ostf
python analysis.py --output delta.json compare result.json second.json
OSTF_LOUDNESS_EXE=./meter python -m unittest test_exchange test_blocks
```

## Block continuity · Windows x64 · test_long_selection

```text
48 kHz     start 37             192037    192997          216037      240054
read A     [ 192000 frames      )[ 48017 frames                       )
read B     [317)[317)...        |          |                |         )
onset                           +          x (20 ms)        +
tempo      9 attacks, 8 intervals of 24000 frames, 120 BPM
```

```sh
python analysis.py --output longer.json request mix.wav --contract audio-analysis/2 --budget 1920000
python analysis.py --output odd.json analyze longer.json mix.wav ./meter --block-frames 317
python analysis.py --output wide.json analyze longer.json mix.wav ./meter --block-frames 192000
python analysis.py --output delta.json compare odd.json wide.json
```

`block_frames` ∈ [1, 192000] controls the feature reader only. Invalid sizes and excess budgets raise ValueError. Use the same contract for all stages. Re-run from the source when changing versions. No digest or approval transfers between versions.

## Shared renders · 48 kHz fixture

```sh
python $d/portable-dsp/examples/c-api/portable_dsp_shift_wav.py take/tone.wav take/shift.wav --start-frame 6000 --frame-count 12000 --cents 100
cmake -S $d/source-separation -B separation-build -DBUILD_SHARED_LIBS=ON -DCMAKE_BUILD_TYPE=Release
cmake --build separation-build
python $d/source-separation/examples/separate.py separation-build/libostf_separation.so take/stems take/mix.wav
PYTHONPATH=$d/python/src python ../singing/preview.py take/voice --score take/guide.ostf --tracks guide
python evaluate.py take ./meter
```

Use the actual library and executable filenames on Windows or macOS. [HPSS](../../../sdk/source-separation/README.md) · [Pitch edit](../../../sdk/portable-dsp/examples/c-api/portable_dsp_shift_wav.py) · [Singing](../singing/preview.py)

```text
Windows x64 · 8 notes · 120 BPM · first pitch 220.0021 Hz · −19.1769 LUFS
100 cent edit    first note error +0.0192 cents    outside edit unchanged
HPSS sum         RMS 0.0000002413 FS               each component RMS error ≈ 0.02212 FS
24 kHz preview   8/8 measured                      max |pitch error| 0.1081 cents
```

Compare whole windows inside each note whose centers fall between 100 ms after its start and 50 ms before its end. Report the median pitch error per note or null. Reference syllables are synthetic. The sum tests reconstruction, while the two component errors measure separation. These numbers do not establish vocal naturalness or isolation on music.

音符内に収まり、窓の中心が開始100ミリ秒後から終了50ミリ秒前までにある音高を比較します。各音の中央値を使い、測れなければnullです。ステムの和が一致しても各成分が分離できたとは限りません。合成素材の結果から実曲の分離精度や歌声の自然さは判断できません。

Se usa la mediana de ventanas completas dentro de la nota cuyo centro queda entre 100 ms después del inicio y 50 ms antes del final. Sin estimación se indica null. La suma no demuestra aislamiento ni se evalúa la naturalidad vocal.

在音符内部选择中心位于起音后 100 毫秒至结束前 50 毫秒的完整窗口，取音高的中位数。缺失时返回 null。重建误差不能证明各分量分离准确，也未评价人声自然度。
