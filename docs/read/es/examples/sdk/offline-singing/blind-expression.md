# OSTF 6.0.0 · offline-singing/0.2 · A/B

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/blind-expression.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/blind-expression.md) [![Español](../../../../../images/nav/lang-es.svg)](blind-expression.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/blind-expression.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/blind-expression.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Host](../../../../../../examples/sdk/offline-singing/blind_expression.py) · [Checks](../../../../../../examples/sdk/offline-singing/check_blind_expression.py) · [Player](../../../../../../examples/sdk/offline-singing/blind-turn.html) · [Index](README.md)

~~~powershell
$env:PYTHONPATH = "sdk/python/src"
python examples/sdk/offline-singing/blind_expression.py study
python examples/sdk/offline-singing/check_blind_expression.py study
# After listening · 保存後 · Tras escuchar · 保存后
python examples/sdk/offline-singing/blind_expression.py study responses.json
~~~

~~~text
3 × .ostf → 4 comparisons × 2 lead profiles → 8 pairs · 48 kHz PCM16 mono
study/
  compare.html             A or B · 16 embedded clips · 1.36–1.82 s each
  listen/01.wav … 08.wav   A | 0.5 s silence | B
  listen/responses.json    blank
  key.json                 private order, scores, lengths and digests
  …                        original scores and renders
~~~

<a id="ja"></a>
## 日本語

新しい出力先を指定し、試聴者には compare.html だけを渡します。各組で聞こえた歌詞を記録し、自然さを1（とても不自然）〜5（とても自然）で評価します。A、B、同程度の選択は別に記録します。未回答の欄は空にします。ページを閉じる前に回答を保存してください。外部への送信はありません。

集計には生成時のフォルダー全体と保存した回答が必要です。各組は同じスコアと音源で処理を一つだけ変え、全長の実効値をそろえます。変更後がAとBに各4組入ります。meanPairedDifference は両方の点数がある組だけで「変更後−変更前」を平均し、該当なしは null です。transcriptions は記入数です。表記ゆれや聞き取りの正否は個別に確認します。同じ歌詞を繰り返し聴く影響があるため、初聴での正答率は測れません。

<a id="en"></a>
## English

Use a new directory. Share only compare.html with listeners. For each pair, transcribe the lyrics heard, rate naturalness from 1 (very unnatural) to 5 (very natural), and record preference separately as A, B or tie. Leave unanswered fields blank. Save before closing. Nothing is transmitted.

Keep the whole original folder for scoring with the saved responses. Each pair changes one option on the same score and singer, matching full-clip RMS. Four revised clips occupy each side. meanPairedDifference averages revised minus base for complete rating pairs only, returning null for none. transcriptions counts entries. Check wording and spelling variants manually. Repeated lyrics preclude measuring first-hearing accuracy.

<a id="es"></a>
## Español

Usa un directorio nuevo y comparte solo compare.html. Anota la letra que oyes, puntúa la naturalidad de 1 (muy artificial) a 5 (muy natural) y elige por separado A, B o empate. Deja en blanco lo que no evalúes. Guarda antes de cerrar. No se envían datos.

Conserva toda la carpeta original para procesar las respuestas guardadas. Cada par cambia una opción con la misma voz y el mismo archivo OSTF, igualando el RMS total. Hay cuatro versiones revisadas por lado. meanPairedDifference promedia la puntuación revisada menos la original solo en pares completos y devuelve null si no hay ninguno. transcriptions cuenta las transcripciones. Revisa las variantes ortográficas manualmente. Al repetir letras no se mide el acierto a la primera escucha.

<a id="zh"></a>
## 简体中文

指定新目录，只把 compare.html 交给听评者。每组分别记录听到的歌词，按 1（很不自然）至 5（非常自然）打分，另选 A、B 或相同。未评项目留空。关闭前请保存回答。页面不会发送数据。

汇总时需保留完整的生成目录及保存的回答。每组使用相同的 OSTF 和歌手，仅切换一项处理，按整段均方根电平匹配。修改版在 A、B 各出现四次。meanPairedDifference 仅对两项评分都齐全的组计算修改版减原版的平均分差，没有完整评分时为 null。transcriptions 统计填写次数，文字差异和正确性需人工核对。歌词重复出现，无法据此衡量首次听辨正确率。

### Evaluator · 評価者用 · Evaluación · 评估者

| Score | Option | Reference |
|---|---|---|
| kasa.ostf | --brief-s | [かさ](fricative-z.md) |
| repeated.ostf | --s-inflection | [させ](repeated-s.md) |
| wave.ostf | --falling-n | [のね](wave-release.md) |
| wave.ostf | --final-breath | [me mece](breath-release.md) |

聴感未評価 · No listener ratings yet · Sin valoraciones auditivas · 尚无听评结果
