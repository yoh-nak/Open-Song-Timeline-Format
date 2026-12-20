# OSTF 6.0.0 · offline-singing/0.2 · --tap-release

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/tap-release.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/tap-release.md) [![Español](../../../../../images/nav/lang-es.svg)](tap-release.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/tap-release.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/tap-release.md)

[Español](#es)


[歌い出しの弾き音 / Tap entries / Vibrante inicial / 起始闪音](tap-entry.md)

[連続する弾き音 / Repeated taps / Vibrantes sucesivas / 连续闪音](repeated-taps.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_tap_release.py) · [Renderer](../../../../../../examples/sdk/offline-singing/continuous.py) · [Contact](tap-level.md) · [Timing](staggered-preview.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_tap_release.py tap-demo
~~~

~~~text
pira.ostf · ああ、ひゅうとそらへとびたい。Toca «Pira», Ana
48 kHz · 120 → 100 → 80 BPM · PCM start 24000
lead.wav / lower.wav / duet.wav · RMS
0         base          4.36    4.86     --tap-release     9.22 s
├─ そら ───── Pira ──────┤       ├─ そら ───── Pira ─────────┤
   1.35     3.0375                6.21     7.8975   (/a/)

              /ɾ/     │ /a/
       −10    −6      0       12      20              50 ms
        ├── gain ─────┤
              ├── R ──┼── A ───┤       ├───── B ───────┤

results.json · RMS dB · R − max(A, B)
                         そら            Pira
extended              0.34 → 0.34     2.36 → 0.84
compact-wide          1.66 → 0.62     1.49 → 0.63
~~~

<a id="ja"></a>
## 日本語

新しい出力先を指定します。各 WAV は同じスコアの補正前と補正後を実効値でそろえたものです。表は各声部の音量合わせ前の測定です。弾き音の最後の6 ms が後続母音の両区間より0.55 dBを超えて強いときだけ、開放側の10 msを最大2.5 dB抑えます。閉鎖の開始と後続母音の波形を保ちます。

--tap-release には --glottal --tap-r --tap-smooth が必要です。補正は弾き音34〜44 ms、母音50〜70 msの範囲で徐々に有効になります。専用のエンジン ID を使い、先読みを2880フレーム増やします。Pira から Piro への編集で部分合成と全体合成を照合します。明瞭さと自然さは未試聴です。

<a id="en"></a>
## English

Use a new folder. Each RMS-matched WAV plays the same score before and after processing. The table uses original stem levels. If the final 6 ms of the tap exceed both vowel windows by more than 0.55 dB, the last 10 ms can be reduced by up to 2.5 dB. Contact onset and the vowel waveform stay intact.

--tap-release requires --glottal --tap-r --tap-smooth. Strength ramps over 34–44 ms of tap duration and 50–70 ms of vowel duration. A separate engine ID adds 2880 frames of lookahead. The Pira to Piro edit compares partial and fresh rendering. No listening ratings.

<a id="es"></a>
## Español

Use una carpeta nueva. Cada WAV igualado por RMS reproduce la misma canción antes y después. La tabla usa los niveles originales. Si los últimos 6 ms de la vibrante simple superan ambas ventanas de la vocal en más de 0,55 dB, se atenúan los últimos 10 ms hasta 2,5 dB. Se conservan el inicio del contacto y la onda de la vocal.

--tap-release requiere --glottal --tap-r --tap-smooth. La intensidad aumenta gradualmente para duraciones de 34–44 ms de la vibrante y de 50–70 ms de la vocal. Un ID de motor distinto añade 2880 fotogramas de anticipación. Se compara la síntesis parcial y completa al cambiar Pira por Piro. Sin evaluación auditiva.

<a id="zh"></a>
## 简体中文

请指定新目录。各 WAV 按 RMS 匹配，依次播放同一歌曲处理前后的声音。表中使用原始分轨电平。闪音末尾 6 ms 比后续元音两个窗口均高出 0.55 dB 以上时，仅对末尾 10 ms 最多衰减 2.5 dB。保留闭合起点和元音波形。

--tap-release 需要 --glottal --tap-r --tap-smooth。闪音时长在 34–44 ms、元音时长在 50–70 ms 时逐步增加校正强度。使用独立的引擎 ID，前瞻增加 2880 帧。将 Pira 改为 Piro 后比较局部和完整合成。尚未进行听感评价。
