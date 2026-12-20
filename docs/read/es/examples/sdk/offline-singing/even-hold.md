# OSTF 6.0.0 · offline-singing/0.2 · --even-hold-attack

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/even-hold.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/even-hold.md) [![Español](../../../../../images/nav/lang-es.svg)](even-hold.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/even-hold.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/even-hold.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[「み」の鼻音から母音へ / Nasal release in mi / Apertura de mi / 从鼻音到元音](mi-opening.md)

[Example](../../../../../../examples/sdk/offline-singing/check_even_hold.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [--short-hold-attack](short-hold.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_even_hold.py even-demo
~~~

~~~text
even.ostf · み /mi/ · 48 kHz · start 21000 · 51000 + 480 frames
120 → 60 BPM at frame 36000
G4  /m/ 21000  /i/ 24000 | 28200 | 31200 | 35400 | 40800 | 44400 | 49200 | 52200 | 57600 → 72000
C4             /i/ 24000                   | 36000 → 72000
4 ms RMS dip (dB)          min…max, 8 marks      spread before → after
compact     short          0.52…4.65             4.13 → 0.14
            even           2.30…2.44
extended    short          0.53…4.66             4.13 → 0.13
            even           2.32…2.45

compact-lead.wav / compact-duet.wav / extended-lead.wav / extended-duet.wav
short 1.0725 s | silence 0.50 s | even 1.0725 s
~~~

<a id="ja"></a>
## 日本語

「み」を伸ばしながら主声だけ8回軽く歌い直す。テンポが半分になっても同じ強さで刻みたいときは、--hold-attack で後続音素を指定し、--short-hold-attack に --even-hold-attack を追加する。短い方の母音が62.5ミリ秒以上なら振幅の減少率を27%にそろえ、50ミリ秒まで徐々にゼロにする。弱める時間は母音の長さに合わせる。指定は接続例のみで、スコアには書き込まない。

新しい出力先を使う。比較WAVは前後のRMSをそろえた。表は各境界直後4ミリ秒の主声を無指定時と比較。両プロファイルで8か所すべてから再開したPCMと状態が全体合成に一致した。母音部分の音高推定誤差は最大0.23セント。先行鼻音と移行部では無指定時と同じ最大39.06セントで、原因は未特定。日本語のこの例での測定に限る。聴感とリアルタイム動作は未検証。

<a id="en"></a>
## English

Only the lead repeats the vowel of み eight times. To keep a regular accent as the tempo halves, mark incoming phones with --hold-attack and add --even-hold-attack to --short-hold-attack. For the shorter adjacent vowel the nominal amplitude dip is 27% from 62.5 ms upward, tapering to zero at 50 ms. Ramp lengths still follow duration. This example setting stays outside the score.

Use a new directory. WAV halves match overall RMS. The table compares the first 4 ms of lead audio at each mark against unmarked singing. Resuming at all eight marks reproduced full PCM and states for both profiles. Maximum sampled pitch error was 0.23 cents on the vowel. The nasal onset and transition reached 39.06 cents, unchanged from the control and unexplained. Only this Japanese fixture was measured. Listening and real time are untested.

<a id="es"></a>
## Español

Solo la voz principal vuelve a articular ocho veces la vocal de み. Para mantener el acento al reducir el tempo a la mitad, marca los fonemas entrantes con --hold-attack y añade --even-hold-attack a --short-hold-attack. La caída nominal es del 27 % si la vocal más corta dura al menos 62,5 ms y se reduce hasta cero a los 50 ms. Las rampas siguen la duración. La opción del ejemplo queda fuera del archivo.

Usa una carpeta nueva. Las mitades del WAV tienen igual RMS global. La tabla compara los primeros 4 ms de cada marca con la voz sin marcas. Las ocho reanudaciones de ambos perfiles reprodujeron PCM y estados completos. El error estimado máximo fue de 0,23 cents en la vocal y 39,06 en el inicio nasal y la transición, igual que el control en esa zona y sin causa determinada. Solo se midió este ejemplo japonés. Faltan escucha y tiempo real.

<a id="zh"></a>
## 简体中文

只有主声部在「み」的元音中轻轻重新起音八次。速度减半时若要保持重音均匀，可用 --hold-attack 标记后续音素，并在 --short-hold-attack 基础上添加 --even-hold-attack。相邻元音中较短者达到 62.5 毫秒时，标称振幅衰减为 27%，缩短至 50 毫秒时逐渐降为零。过渡时间仍随元音长度变化。此示例选项不写入文件。

使用新目录。WAV 前后两段的整体 RMS 匹配。表中比较每个标记后 4 毫秒主声部与未标记的声音。两个配置在八处恢复的 PCM 和状态均与完整合成一致。元音音高估计最大误差为 0.23 音分。鼻音起始及过渡处为 39.06 音分，与对照相同，原因尚未确定。仅测量本日语示例，听感和实时性能未验证。
