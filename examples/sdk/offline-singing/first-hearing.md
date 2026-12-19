# OSTF 6.0.0 · offline-singing/0.2 · 初聴 / First hearing / Primera escucha / 首次听写

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Generator](first_hearing.py) · [Player template](first-hearing.html) · [Audio checks](check_first_hearing.py) · [Simulated controls](check_first_hearing.mjs) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/first_hearing.py hearing
python examples/sdk/offline-singing/check_first_hearing.py hearing
node examples/sdk/offline-singing/check_first_hearing.mjs
# 保存後 · After listening · Tras escuchar · 保存后
python examples/sdk/offline-singing/first_hearing.py hearing hearing.json
~~~

~~~text
8 .ostf × 2 profiles → 16 RMS-matched lead clips · 48 kHz, mono PCM16
21600                 48000                     86400     86880
| 120 BPM              | 100 BPM                  | 10 ms tail |
|                  1.35 s                         |
hearing/A.html     JA → ES × 4     ES → JA × 4     randomized order
hearing/B.html     same order, opposite singer on every phrase
hearing/key.json   evaluator only
~~~

<a id="ja"></a>
## 日本語

新しいフォルダーに生成し、試聴者ごとに A.html か B.html の片方だけを渡します。各版では8つの異なる歌詞を聴きます。初回の回答を確定すると編集できなくなり、聴き直し用の別欄が使えます。空欄は未回答です。ページを閉じる前に hearing.json を保存します。再読み込みは新しいセッションになります。

集計には元のフォルダー全体と回答を使います。firstMatch は確定済みの初回、repeatMatch は再生を2回以上終えた回答です。空白・句読点・大文字小文字・全半角・基本のかな表記の違いを吸収して全文一致を数えます。漢字の読みや別の正しい表記は自動判定せず、原文と回答で確認します。再生回数はこのページ内で完了した回数です。過去の試聴経験は判定できません。自然さは[別の比較](blind-expression.md)で記録します。

<a id="en"></a>
## English

Generate into a new folder and give each listener only A.html or B.html. Each contains eight distinct lyrics. Locking the first answer makes it read-only and allows a separate replay answer. Blanks are unanswered. Save hearing.json before closing. Reloading starts a new session.

Keep the original folder for scoring. firstMatch counts locked first responses and repeatMatch uses responses after two or more completed plays. Exact matching normalizes spacing, punctuation, case, width and basic kana variants. Review kanji readings and alternative spellings manually. Play counts cover completed plays on this page only. Prior exposure is unknown. Record naturalness [separately](blind-expression.md).

<a id="es"></a>
## Español

Genera una carpeta nueva y entrega solo A.html o B.html a cada oyente. Hay ocho letras distintas. Al confirmar la primera respuesta queda bloqueada y se puede repetir el audio para escribir otra respuesta. Los campos vacíos no cuentan. Guarda hearing.json antes de cerrar. Recargar inicia otra sesión.

Conserva la carpeta original para evaluar. firstMatch usa las primeras respuestas confirmadas y repeatMatch las registradas tras dos reproducciones completas o más. Se compara el texto completo normalizando espacios, puntuación, mayúsculas, ancho y variantes básicas de kana. Revisa manualmente los kanji y otras grafías. Solo se cuentan las reproducciones completas de esta página. No se conoce la exposición previa. Evalúa la naturalidad [por separado](blind-expression.md).

<a id="zh"></a>
## 简体中文

生成到新目录，每位听评者只拿到 A.html 或 B.html 其中一份。每份含八段不同歌词。确认首次回答后该栏只读，重听后可在另一栏输入。空白算作未回答。关闭前保存 hearing.json。刷新会开始新会话。

汇总时保留原目录。firstMatch 统计已确认的首次回答，repeatMatch 统计完整播放至少两次后的回答。全文匹配会统一空格、标点、大小写、全半角和基本假名写法。汉字读音和其他可能正确的写法需人工复核。只记录本页完整播放的次数，无法确定此前是否听过。自然度请[单独评估](blind-expression.md)。

## 母音の入り / Vowel onset / Entrada de vocal / 元音起始

[PCM comparison](check_air_onset.py) · [Engine](continuous.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_air_onset.py hearing comparison
~~~

| IPA | n | dB before | dB after | lower |
|---|---:|---:|---:|---:|
| s | 8 | 10.12 | 7.17 | 8 |
| t | 12 | 8.15 | 5.91 | 12 |
| k | 16 | 5.40 | 4.53 | 15 |
| h | 4 | 5.12 | 5.03 | 2 |
| p | 4 | 4.56 | 4.14 | 3 |

`--s-release --s-onset-level --air-onset-level --s-tract-bridge` · `--air-onset-level` → requires `--settle-entry` · 48 kHz

**日本語**　初聴の後に比較してください。新しい出力先に、同じ主旋律を旧設定、0.5秒の無音、新設定の順でRMSをそろえて保存します。上記4項目を併用し、空気音後の補正は息の後の弱い母音の最初の6 msだけを最大4.5 dB持ち上げます。表は母音開始の10 ms前から30 ms後まで、隣り合う5 ms区間のRMS差の絶対値を測り、接続ごとの最大値を平均したものです。112か所中40か所で低下し、残りは同じでした。自然さと聞き取りやすさは未評価です。

**English** · Listen after transcription. A new folder receives RMS-matched leads in the order previous, 0.5 s silence, current. The four options above are combined. The airflow correction lifts only the first 6 ms of weak vowels after airflow by up to 4.5 dB. From −10 to +30 ms around each vowel, average the largest absolute difference between adjacent 5 ms RMS levels per join. Of 112 joins, 40 decreased and the rest stayed equal. Naturalness and intelligibility remain untested.

**Español** · Escuche después del dictado. La carpeta nueva contiene voces con igual RMS en orden anterior, silencio de 0,5 s y actual. Se combinan las cuatro opciones indicadas. La corrección del flujo de aire eleva hasta 4,5 dB los primeros 6 ms de vocales débiles tras el flujo de aire. Entre −10 y +30 ms respecto al inicio de la vocal se promedia el máximo por unión de las diferencias absolutas entre niveles RMS consecutivos de 5 ms. De 112 uniones, 40 bajaron y las demás quedaron iguales. Falta evaluar naturalidad e inteligibilidad.

**简体中文**　请先听写再试听。新目录中的主唱音频按旧设置、静音 0.5 秒、新设置排列，RMS 已匹配。同时开启以上四项。气流补偿仅将气流后较弱的元音前 6 ms 提升最多 4.5 dB。在元音开始前 10 ms 至开始后 30 ms 内，取相邻 5 ms 窗口的 RMS 电平差绝对值的最大值，再按衔接点求平均。112 处中 40 处降低，其余不变。自然度和清晰度尚未听评。

## /s/ → 母音 / Vowel / Vocal / 元音

[Isolated comparison](check_s_tract.py) · `--s-tract-bridge` + `--s-release`

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_s_tract.py hearing tract
~~~

~~~text
           −6 ms         −1 ms        0
/s/ ─────────┤ + resonances ├─────────┤ vowel ─────
5 ms step       7.88 → 7.17 dB   (n = 8)
~~~

**日本語**　初聴後に、追加処理のみを切り替えた同音量の比較を聴けます。/s/ の末尾で次の母音の共鳴を強めます。最後の1 msと母音は8例すべてで同一。6例で段差が縮まり、/se/ の2例は不変です。8サンプル移動平均と一次差分のRMS変化は平均でそれぞれ +6.70、+0.055 dB。周波数成分の目安で、聞き取りやすさは未評価です。

**English** · After transcription, compare matched clips toggling only this option. It strengthens the next vowel’s resonances under fading /s/. The last millisecond and vowel stayed identical in all eight cases. Six steps decreased and two /se/ steps stayed equal. Mean RMS changes of an eight-sample moving average and first difference were +6.70 and +0.055 dB. These are spectral proxies. Intelligibility remains untested.

**Español** · Tras el dictado, compare las muestras niveladas cambiando solo esta opción. Se refuerzan las resonancias de la vocal siguiente al final de /s/. El último milisegundo y la vocal se conservaron en los ocho casos. Se redujeron seis saltos y dos de /se/ quedaron iguales. El RMS de la media móvil de ocho muestras y de la primera diferencia cambió en promedio +6,70 y +0,055 dB. Son indicadores espectrales. Falta evaluar la inteligibilidad.

**简体中文**　听写后可试听仅切换此选项的RMS 匹配参考片段。该选项在 /s/ 末尾加强后续元音的共鸣。八处的最后 1 ms 和元音均不变。六处电平差减小，两处 /se/ 不变。八点移动平均与一阶差分的 RMS 平均变化为 +6.70 和 +0.055 dB。两者仅反映频谱趋势，可懂度尚未听评。
