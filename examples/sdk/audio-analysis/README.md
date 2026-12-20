# Audio Analysis · audio-analysis/1

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh)

機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Contract · JSON](contract-v1.json) · [Host · Python](analysis.py) · [Fixture](fixture.py) · [Comparison](evaluate.py) · [Tests](test_exchange.py) · [Scope](FEATURES.tsv)

<a id="ja"></a>
## 日本語

このリポジトリのPython SDKとPortable DSPを一緒に使うオフライン参照例です。スコアの形式や既存の解析APIは変更しません。下の手順では4秒のミックスから音高、発音位置、テンポ、音量を測り、選んだ4件を確認用の編集レイヤーに渡します。各コマンドは新しいファイルに書きます。提案を確認し、承認する場合だけ表示されたダイジェストを適用時に指定します。元音声とスコアは変更しません。音声の書き出しやスコアへの反映は別の操作です。

PCM16/24のモノとステレオに対応します。WAV全体のSHA-256と、実際に読み込んだ区間の交互配置float32 PCMのSHA-256を区別します。区間は元音声の先頭を0とし、終端を含みません。解析済みで値を推定できない場合は理由を、未解析の場合は種類別に範囲と理由を返します。24 kHzの歌声ではラウドネスが未対応です。スコアとフレーム0のSource Tickを指定したときだけ、SDKがスコアのPPQと記載テンポから分数のSource Tickを求めます。テンポ推定値で置き換えません。タイムストレッチ、反復展開、演奏時刻への変換は対象外です。

音高は単音の周期性、テンポは隣り合う発音の間隔が中央値の±5%に入る割合を示します。正解の確率ではありません。発音位置は直前と現在の10ミリ秒窓のRMSを使い、最初の窓は比較用です。テンポは1発音を1拍と仮定するので倍・半テンポを区別できません。音量は全チャンネルの統合LUFSとゲート通過数を返します。発音と音量の信頼度はnullです。

<a id="en"></a>
## English

This offline repository example combines the Python SDK and Portable DSP. Existing APIs and score formats stay unchanged. Measure pitch, attacks, tempo and integrated loudness in a four-second mix. Review the proposed edits before supplying the printed proposal digest. Each command creates a fresh file. Application writes a separate guide layer. Rendering and score adoption remain separate host actions.

Use mono or stereo PCM16/24. The WAV hash covers the entire file. The PCM hash covers only the processed interleaved float32 prefix. Intervals are zero-based, end-exclusive original frames. An unavailable estimate carries a reason. Unanalyzed spans are separate per metric, including loudness at 24 kHz. With a score and explicit Source Tick for frame zero, the SDK maps frames to exact fractions using global PPQ and written tempos. Estimated BPM never drives mapping. No stretch, unfolded repeats or performance clock.

Pitch confidence measures periodicity. Tempo confidence counts the fraction of adjacent intervals within 5% of the median. Neither estimates correctness probability. Attacks compare consecutive 10 ms RMS cells, using the first as context. One onset per beat is assumed, so half/double tempo remains ambiguous. Loudness uses all channels and reports gated block counts. Attacks and loudness have null confidence.

<a id="es"></a>
## Español

Este ejemplo local combina el SDK Python y Portable DSP sin cambiar el formato de la partitura ni las API existentes. Mide altura, ataques, tempo y sonoridad de una mezcla de cuatro segundos. Revisa las propuestas antes de indicar su resumen de aprobación. Cada comando crea un archivo nuevo. Aplicar crea una capa de guías separada. El audio original y la partitura se conservan.

Se admite PCM16/24 mono y estéreo. Se identifican por separado el WAV completo y el PCM float32 entrelazado procesado. Los intervalos parten del fotograma cero original y excluyen el final. Se distingue la falta de estimación de los intervalos sin analizar, incluida la sonoridad a 24 kHz. Con la partitura y el Source Tick del fotograma cero, el SDK usa PPQ global y tempos escritos para calcular fracciones exactas. No usa el tempo estimado, estiramiento ni repeticiones desplegadas.

La confianza indica periodicidad o proporción de intervalos dentro del 5% de la mediana. No es una probabilidad. Se supone un ataque por pulso. Los ataques comparan ventanas RMS de 10 ms y la sonoridad integrada cuenta bloques aceptados de todos los canales. En ambos casos la confianza es nula.

<a id="zh"></a>
## 简体中文

此离线示例结合 Python SDK 和 Portable DSP，不改变现有 API 或曲谱格式。测量四秒混音中的音高、起音、速度和响度。检查提案后再提供对应摘要。每条命令新建文件，应用只生成独立的编辑参考层。原始音频与曲谱不变，渲染和写入曲谱由宿主另行处理。

支持单声道和立体声 PCM16/24。分别标识整个 WAV 和实际处理的交错 float32 PCM。区间从原始音频第零帧开始计数，不含结束帧。无法估计的结果和未分析区间分别记录原因。24 kHz 不支持响度。提供曲谱及第零帧的 Source Tick 后，SDK 使用全局 PPQ 和谱面速度计算精确分数。不会使用估计速度，也不展开重复或进行时间拉伸。

音高置信度表示周期性，速度置信度表示与中位数相差不超过 5% 的起音间隔比例，均非正确概率。每个起音按一拍计算。起音比较相邻 10 毫秒窗口的 RMS，整体响度使用全部声道并报告通过门限的块数。两者的置信度均为空。

## Exchange · Python 3.11+ · C++17

```text
request(wav, *, start=0, end=None, channel=0, budget=192000, score=None, origin=None) -> dict
analyze(req, wav, worker, score=None) -> dict
propose(result, ids, target_lufs=-18) -> dict
apply(result, proposal, approval, wav, worker, score=None) -> dict
compare(a, b) -> list[dict]

WAV <= 64 MiB   score <= 1000000 B   channel 0..1   budget 1..192000 frames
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
OSTF_LOUDNESS_EXE=./meter python -m unittest test_exchange
```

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
