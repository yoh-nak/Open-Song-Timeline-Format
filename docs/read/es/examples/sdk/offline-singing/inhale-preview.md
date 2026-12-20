# OSTF 6.0.0 · offline-singing/0.2 · Inhale preview

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/inhale-preview.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/inhale-preview.md) [![Español](../../../../../images/nav/lang-es.svg)](inhale-preview.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/inhale-preview.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/inhale-preview.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[交互の息継ぎ / Staggered breathing / Respiración alternada / 交替换气](staggered-inhale.md)

[Host](../../../../../../examples/sdk/offline-singing/inhale_preview.py) · [Example](../../../../../../examples/sdk/offline-singing/check_inhale_preview.py) · [Dry phrase](bend-turn.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_inhale_preview.py inhale-demo
~~~

~~~text
reprise.ostf · きみと、pasito a paso、きみと
lead.wav / duet.wav · RMS matched · dry 3.6575 s | silence 0.5 s | with inhale 3.6575 s
                                              lead inhale 6.7700–6.9630 s
lead/inhale.wav + lead/inhale.json · lower/inhale.wav + lower/inhale.json
48 kHz mono PCM16 · startFrame 21600 · 175560 frames including 480 tail
/o/ end        inhale [start, end)              /kʲ/ onset
145800         [147000, 156264) lead            157800
145800         [147000, 156312) lower           157800

gap (ms)     lead (ms)   lower (ms)    RMS dBFS within the generated span
120              —            —         rejected
160            103          104         −51.72 / −51.73
250            193          194         −40.00 / −40.00
500            320          320         −40.00 / −40.00
~~~

~~~text
python examples/sdk/offline-singing/inhale_preview.py FOLDER INDEX LEFT_EVENT RIGHT_EVENT OUTPUT
INDEX 0 · LEFT_EVENT lead.n8.p1 · RIGHT_EVENT lead.n0.p0.again
INDEX 1 · LEFT_EVENT lower.n8.p1 · RIGHT_EVENT lower.n0.p0.again
~~~

<a id="ja"></a>
## 日本語

最初のコマンドで新しいフォルダにスコア、比較用WAV、吸気音だけの二声分のWAVと配置用JSONを作る。比較版の後半ではスペイン語の「so」と日本語の「き」の間に吸気音が入る。試聴用の処理で、原音、エンジンの応答、OSTF仕様は変えない。自然さの聴感は未評価。

単独コマンドは合成済みのホスト出力フォルダ、声部番号、休符の両側の音素ID、新規出力フォルダを取る。元のWAVと同じ位置に吸気トラックを重ねる。JSONの pcm.startFrame はWAV全体の配置位置、直下の startFrame と endFrame は吸気区間の絶対位置。右端は含まない。対応するIPA音素の間に120ミリ秒を超える無音が必要。既存の音や別の音素がある場合は拒否する。音色は声部IDと音素IDで決まる合成ノイズで、歌手本人の呼吸は再現しない。

<a id="en"></a>
## English

The first command creates a score, matched comparisons and separate inhale WAVs with placement JSON. Listen between Spanish so and Japanese き in the second half. The host leaves engine output and OSTF unchanged. Listening quality is unassessed.

The standalone command takes an existing host render folder, stem index, bounding phoneme IDs and a new output folder. Align the WAV with the dry stem at pcm.startFrame. Top-level startFrame and endFrame describe the absolute half-open inhale span. More than 120 ms of silence between supported IPA anchors is required. Intervening events or nonzero samples are rejected. Noise is shaped from voice and event IDs and does not model a specific singer’s respiration.

<a id="es"></a>
## Español

El primer comando genera el archivo OSTF, comparaciones y pistas WAV de inhalación con JSON. Escuche entre «so» y «き» en la segunda mitad. La salida original y OSTF se conservan. Falta la evaluación auditiva.

El comando independiente recibe la carpeta de síntesis, el índice de voz, los dos identificadores de fonema y una carpeta nueva. Alinee el WAV en pcm.startFrame. Los campos superiores startFrame y endFrame delimitan el intervalo absoluto sin incluir el final. Se exigen más de 120 ms de silencio entre fonemas IPA compatibles. Se rechazan eventos intermedios o muestras no nulas. El ruido depende de los identificadores de voz y evento y no reproduce la respiración de un cantante concreto.

<a id="zh"></a>
## 简体中文

第一条命令生成 OSTF、对比音频和独立的吸气 WAV 与定位 JSON。后半段在西班牙语 so 和日语「き」之间加入吸气声。原始合成输出和 OSTF 保持不变。尚未进行听感评价。

独立命令接收已有的合成输出目录、声部编号、两端音素 ID 和新目录。将 WAV 按 pcm.startFrame 与原声对齐。顶层 startFrame 和 endFrame 表示绝对吸气区间，不含结束帧。两个受支持的 IPA 音素之间需有超过 120 毫秒的静音。如有其他音素或非零采样则拒绝。合成噪声由声部及音素 ID 决定，不模拟特定歌手的呼吸。
