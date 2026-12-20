# OSTF 6.0.0 · offline-singing/0.2 · --mid-front-opening

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/wave-release.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/wave-release.md) [![Español](../../../../../images/nav/lang-es.svg)](wave-release.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/wave-release.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/wave-release.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[摩擦音の後の母音 / Vowels after s / Vocales tras s / 擦音后的元音](s-onset-level.md)

[Example](../../../../../../examples/sdk/offline-singing/check_wave_release.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Cycles](../../../../../../examples/sdk/offline-singing/check_low_ni.py) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_wave_release.py wave-demo
~~~

~~~text
wave.ostf   なみのね、me mece     48 kHz  start 21600   64800 + 480 frames
            120 BPM              100 BPM
text        な     み     の     ね     me     me     ce
IPA         na     mi     no     ne     me     me     se
vowel       24000  32000  40000  48000  57600  67200  76800
lead        E4     G4     C5     A4     G4     E4     D4
lower       E3     G3     C4     A3     G3     E3     D3

peak adjacent 5 ms RMS step (dB)     ね              me              me
compact lead                        2.73 → 1.92     1.43 → 0.85     1.94 → 1.35
compact lower                       0.91 → 1.53     0.57 → 0.49     1.48 → 1.39
extended lead                       3.51 → 2.21     2.16 → 1.42     2.23 → 1.75
extended lower                      0.91 → 1.92     0.58 → 0.44     2.11 → 1.68

compact-lead.wav / compact-duet.wav / extended-lead.wav / extended-duet.wav
original 1.36 s | silence 0.50 s | --mid-front-opening 1.36 s
~~~

<a id="ja"></a>
## 日本語

「ね」からスペイン語の「me」に移るところを聴き比べる。新規フォルダにスコアと全体のRMSを合わせた比較WAVを出力する。接続例の --mid-front-opening には --nasal-balance が必要。同一ノートの開始位置で /e/ に接続する40ミリ秒超の /m/ と /n/ で、閉じた時間を16ミリ秒以上残して移行を最大34ミリ秒に延ばす。言語は歌詞単位ごとに保持し、処理は明示されたIPAに従う。

母音開始前35ミリ秒から開始後15ミリ秒までの5ミリ秒窓では、下声「ね」の段差が増えた。声帯振動の1周期ごとに測ると、3か所、2声部、2プロファイル、4通りの位相で全48条件の最大音量差が縮小した。後続の /se/ 以降の差は16ビットPCMで最大3。12か所の再開は全体合成と一致。主声の切り替えで下声を再利用し、edit.ostf で2番目の「me」をE4からD4へ下げた差分合成も全体合成と一致した。この日西混在例のオフライン試験のみ。聴感、他の言語やエンジン、リアルタイムは未検証。

<a id="en"></a>
## English

Listen across Japanese ne and Spanish me. Use a new directory for scores and RMS-matched WAV pairs. The example option requires --nasal-balance. Pre-note /m/ and /n/ longer than 40 ms meeting /e/ on the same note keep at least 16 ms closed and open over up to 34 ms. Each unit retains its language. Explicit IPA drives the transition.

In 5 ms windows from 35 ms before to 15 ms after onset, lower ne had a larger peak level step. Using full glottal cycles, the peak step decreased across all 48 comparisons (three joins, two voices, two profiles, four phase origins). Differences from /se/ onward were at most three signed 16-bit PCM counts. All 12 resumes matched. Switching leads reused the lower stem. Lowering the second me from E4 to D4 in edit.ostf gave identical partial and full mixes. Only this offline Japanese–Spanish fixture was tested. Listening, other languages or engines and real time remain untested.

<a id="es"></a>
## Español

Compara el paso de ne en japonés a me en español. Usa una carpeta nueva para los archivos y los WAV con RMS igualado. La opción requiere --nasal-balance. Las nasales /m/ y /n/ de más de 40 ms que enlazan con /e/ al inicio de la misma nota conservan al menos 16 ms de cierre y se abren durante un máximo de 34 ms. Se mantiene el idioma de cada unidad y se usa el IPA explícito.

Con ventanas de 5 ms desde 35 ms antes hasta 15 ms después del inicio, el salto máximo aumentó en ne de la voz grave. Por ciclos glóticos completos bajó en las 48 comparaciones (tres enlaces, dos voces, dos perfiles y cuatro fases). Desde /se/ la diferencia máxima fue de tres unidades PCM de 16 bits. Las 12 reanudaciones coincidieron. Cambiar la voz principal reutilizó la grave. Bajar el segundo me de mi4 a re4 en edit.ostf dio mezclas parciales y completas idénticas. Solo se midió este ejemplo bilingüe sin conexión. Faltan escucha, otros idiomas y motores y tiempo real.

<a id="zh"></a>
## 简体中文

对比日语「ね」接西班牙语 me 的部分。使用新目录输出文件和整体 RMS 匹配的 WAV。该示例选项需要 --nasal-balance。超过 40 毫秒的前置 /m/、/n/ 在同一音符起点接入 /e/ 时，保留至少 16 毫秒闭合，过渡最长 34 毫秒。保留各歌词单元的语言，按明确提供的 IPA 处理。

从元音开始前 35 毫秒到开始后 15 毫秒，按 5 毫秒窗口测量时，低声部「ね」的最大音量差增大。按完整声门周期测量时，三处连接、两个声部、两种配置和四种起始相位共 48 项均减小。从 /se/ 起，16 位 PCM 最大差值为 3。12 处恢复均与完整合成一致。切换主声部时复用了低声部。edit.ostf 将第二个 me 从 E4 降至 D4，增量与完整混音一致。仅离线测试此日西混合示例，听感、其他语言和引擎、实时性能均未验证。

### の ↘ ね · [check_falling_n.py](../../../../../../examples/sdk/offline-singing/check_falling_n.py)

~~~powershell
$env:PYTHONPATH = "sdk/python/src"
python examples/sdk/offline-singing/check_falling_n.py falling-n-demo
~~~

~~~text
wave.ostf · なみのね、me mece · 120 → 100 BPM · 48 kHz
                     /o/        /n/        /e/       /m/       /e/
frame                40000      45600      48000     54720     57600
lead MIDI            72          ↘         69         ↘        67
*-lead.wav / *-duet.wav     0.50 s (control) → 2.36 s (--falling-n)
8 ms RMS range (dB)          /n/ ±12 ms       27 excerpts per lead (mean)
compact                      10.11 → 6.53        8.99 → 6.61
extended                     10.74 → 7.23        9.05 → 6.76
~~~

日本語 · 「のね」で鼻音が弱くなる箇所を音量合わせしたWAVで比較します。--falling-n は --nasal-register、--nasal-n-support、--nasal-slide と併用します。下降中の基本周波数が390〜690 Hzの範囲で /n/ の低い共鳴を基本周波数に近づけます。抜粋はMIDI 68〜76から3半音下降し、先行時間は40、50、65 msです。両音源の全54条件で音量幅が縮まりました。下声部はCompactのままで、主旋律の切り替え時に再利用しました。聴感と他の言語への効果は未評価です。

English · Compare the RMS-matched takes at the /n/ in のね. Use --falling-n with --nasal-register, --nasal-n-support and --nasal-slide. It shifts the low /n/ resonance toward a descending fundamental between 390 and 690 Hz. Excerpts descend three semitones from MIDI 68–76 with 40, 50 or 65 ms anticipation. The level range narrowed in all 54 cases. The lower Compact part was reused when switching the lead. Listening and effects in other languages remain untested.

Español · Compara la /n/ de のね en las tomas con niveles RMS igualados. Usa --falling-n con --nasal-register, --nasal-n-support y --nasal-slide. Acerca la resonancia grave de /n/ a la fundamental descendente entre 390 y 690 Hz. Los fragmentos bajan tres semitonos desde MIDI 68–76 con anticipaciones de 40, 50 o 65 ms. El rango de nivel disminuyó en los 54 casos. Al cambiar la voz principal se reutilizó la voz grave Compact. Falta evaluar la escucha y el efecto en otros idiomas.

简体中文 · 比较均方根电平匹配后的「のね」中 /n/ 的声音。--falling-n 与 --nasal-register、--nasal-n-support 和 --nasal-slide 一起使用。在 390 至 690 Hz 的下行过程中，使 /n/ 的低频共振靠近基频。测试片段从 MIDI 68 至 76 下行三个半音，辅音提前 40、50 或 65 毫秒。54 组测试的电平波动范围均缩小。切换主唱时复用了 Compact 低声部。尚未听评，也未验证其他语言的效果。
