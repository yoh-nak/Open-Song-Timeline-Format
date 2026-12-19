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
