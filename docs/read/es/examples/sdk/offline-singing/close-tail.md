# OSTF 6.0.0 · offline-singing/0.2 · --close-tail

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/close-tail.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/close-tail.md) [![Español](../../../../../images/nav/lang-es.svg)](close-tail.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/close-tail.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/close-tail.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_close_tail.py) · [日本語 /ɯ/](../../../../../../examples/sdk/offline-singing/check_unrounded_tail.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Vibrato](smooth-cadence.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_close_tail.py close-demo
python examples/sdk/offline-singing/check_unrounded_tail.py ja-demo
~~~

~~~text
close-demo/i-74/extended.wav   mi mano、なみまに
close-demo/u-74/compact.wav    なみのね、mi menú
ja-demo/extended.wav          mi mano、なみやむ
ja-demo/compact-unrounded.wav mi mano、なみやむ
ja-demo/native-vs-mapped.wav  /ɯ/ → 0.5 s → /u/ (B → B)
A   --phrase-v2 --breath-tail --smooth-cadence --close-support --final-breath
B   A + --close-tail
    A → 0.5 s → B   RMS matched · 48 kHz mono

D5   vowel onset           support fade   source fade    end      tail end
     50400                 87792          88128          88800    89280
~~~

| IPA | Profile | Δ5 dB | Δ10 dB | Δ20 dB |
|---|---|---:|---:|---:|
| i | extended | 10.46 → 9.72 | 12.29 → 10.74 | 8.00 → 5.39 |
| i | compact | 11.29 → 10.45 | 13.70 → 11.90 | 8.85 → 5.95 |
| u | extended | 12.23 → 10.92 | 13.59 → 11.22 | 7.46 → 5.09 |
| u | compact | 14.29 → 12.03 | 12.91 → 10.86 | 8.41 → 5.74 |
| ɯ | extended | 13.27 → 11.31 | 10.77 → 9.15 | 7.23 → 5.02 |
| ɯ | compact-unrounded | 13.53 → 11.30 | 10.77 → 9.86 | 7.61 → 5.31 |

`--close-tail` · requires `--close-support --final-breath` · `closeTail` · `ɯ ∈ supportedIPA` → `-closetail-ja/1` · otherwise `-closetail/1`

<a id="ja"></a>
## 日本語

曲末の長い /i/、/u/、/ɯ/ で高音の共鳴と声の減衰を近づけ、最後に息を残します。ピッチカーブがなく、ノート全体を占める母音が450ミリ秒を超え、指定音高が440 Hzを超えると徐々に有効になります。表はノート末尾の5、10、20ミリ秒と同じ長さの直前区間との RMS 落差です。

MIDI 50、62、74で4母音と2シンガーを試し、D5の4例だけが変化しました。声帯パルスの位相は一致しました。末尾480フレームの残響は少し強くなり、最終サンプルはゼロです。/u/ はスペイン語の例で、別途、日本語の /ɯ/ をD5で検証しました。compact は未対応を1件報告し、policy.json 指定時だけ /u/ で代替します。声部を入れ替えても時刻と原文を保ち、片方を再利用したミックスは全体合成と一致しました。聴感は未評価です。

<a id="en"></a>
## English

Coordinate resonance, voicing and air on long final /i/, /u/ and /ɯ/. The control fades in above 440 Hz and 450 ms for a vowel spanning the note without an authored pitch curve. Each column compares the RMS drop from the preceding equal window to the final 5, 10 or 20 ms of the note.

Across MIDI 50, 62 and 74, four vowels and two singers, only four D5 cases changed. Glottal phase matched. The 480-frame filter tail grew slightly stronger and ended at zero. Spanish /u/ was tested. A separate D5 test covers Japanese /ɯ/. Compact reports one unsupported event and substitutes /u/ only with policy.json. Swapping the singers preserved timing and source units. Reusing one stem gave a byte-identical mix to a fresh render. Listening is pending.

<a id="es"></a>
## Español

Coordina resonancia, voz y aire al final de /i/, /u/ y /ɯ/ largas. Actúa gradualmente por encima de 440 Hz y 450 ms cuando la vocal ocupa toda la nota sin curva de altura escrita. Cada columna mide la caída RMS entre los últimos 5, 10 o 20 ms de la nota y el intervalo anterior de igual duración.

Con cuatro vocales, dos cantantes y notas MIDI 50, 62 y 74, solo cambiaron cuatro casos de re5. La fase glótica se conservó. La cola de 480 muestras aumentó ligeramente y terminó en cero. Se probó /u/ en español. Otra prueba en re5 incluye /ɯ/ en japonés. Compact informa de un evento no admitido y solo usa /u/ con policy.json. El intercambio de cantantes conservó tiempos y texto. La mezcla que reutilizó una pista coincidió byte por byte con la síntesis completa. Falta la escucha.

<a id="zh"></a>
## 简体中文

协调末尾长元音 /i/、/u/ 和 /ɯ/ 的共鸣、发声衰减和气声。当元音占满整个音符、没有指定音高曲线，且音高超过 440 Hz、时长超过 450 毫秒时逐渐生效。各列比较音符最后 5、10、20 毫秒与前一等长窗口的 RMS 降幅。

测试了 MIDI 50、62、74，四个元音和两个歌手，仅 D5 的四例发生变化。声门脉冲相位保持一致，480 帧滤波尾音略有增强，最后一个采样点为零。测试使用西班牙语 /u/。另在 D5 测试了日语 /ɯ/。compact 报告一个不支持的音素事件，仅在指定 policy.json 时用 /u/ 替代。交换歌手后时间和原文保持不变。复用一个声部的混音与完整合成逐字节一致。听感尚未评估。
