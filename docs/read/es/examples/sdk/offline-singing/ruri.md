# OSTF 6.0.0 · offline-singing/0.2 · 瑠璃いろの mar

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/ruri.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/ruri.md) [![Español](../../../../../images/nav/lang-es.svg)](ruri.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/ruri.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/ruri.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_ruri.py) · [Renderer](../../../../../../examples/sdk/offline-singing/continuous.py) · [Tap approach](repeated-taps.md) · [Entry](tap-entry.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_ruri.py ruri-demo
~~~

~~~text
ruri.ostf · 120 → 60 BPM · 48 kHz · PCM start 19800
     瑠      璃       い       ろ      の      mar
     ɾɯ      ɾi        i       ɾo      no      maɾ
                       ↑       ↑
frame                42000   51600
lead.json · voice.lead · ɾɯ → ɾu (compact)
voice.lower · compact-wide · ɾɯ

RMS · 0–2.0975 s       2.5975–4.695 s
*-join.wav      plain → --carry-vowel
*-tap.wav       held  → held + --tap-bridge
singers.wav  extended → compact (duet)

results.json · dB          り → い          い → ろ
extended                  0.95 → 0.58     3.97 → 1.50
compact                   2.98 → 0.08     4.96 → 1.96
compact-wide              0.40 → 0.06     1.55 → 1.55
~~~

<a id="ja"></a>
## 日本語

新しい出力先を指定します。singers.wav では主旋律だけを切り替えます。compact は /ɯ/ を扱えず、候補の指定がなければ blocked.json に該当音素を記録して厳格モードの合成を停止します。ここではスコアに明記した第2候補 /u/ を主旋律だけに許可しました。下声は /ɯ/ を維持します。

左列は「りい」を一息でつなぐ指定の前後で、境界の両側20 msの実効値の差を比較します。右列は「ろ」で舌が触れる直前8 msと弾き音開始の32〜16 ms前の差です。--tap-bridge は --tap-approach と併用し、上昇が1.5 dBを超える場合に最大3 dB抑えます。先読みは2880フレーム、再開状態は8バイト増えます。

主旋律の復元、途中再開、末尾の音高編集を検証しました。明瞭さの聴感評価、自動読み、多言語一般の対応は未検証です。

<a id="en"></a>
## English

Use a new folder. Only the lead changes in singers.wav. Without a policy, strict rendering stops on compact's unsupported /ɯ/ and the test saves blocked.json. The score explicitly offers /u/ as a second choice for the lead. The lower voice retains /ɯ/.

The left column compares absolute 20 ms RMS differences across the two /i/ notes before and after marking a carry. The right compares the last 8 ms before tongue contact with 32–16 ms before tap onset. --tap-bridge requires --tap-approach and reduces rises above 1.5 dB by up to 3 dB. It adds 2880 lookahead frames and eight checkpoint bytes.

Lead restoration, restart and final pitch edits were checked. No listening ratings, automatic reading or general multilingual coverage were verified.

<a id="es"></a>
## Español

Use una carpeta nueva. En singers.wav solo cambia la voz principal. Sin preferencias, el modo estricto se detiene porque compact no admite /ɯ/ y la prueba guarda blocked.json. La canción ofrece /u/ como segunda opción para la melodía. La voz inferior conserva /ɯ/.

La columna izquierda compara la diferencia absoluta de RMS entre ventanas de 20 ms a ambos lados de la unión de las dos /i/. La derecha compara los últimos 8 ms antes del contacto con los 32–16 ms anteriores a la vibrante. --tap-bridge requiere --tap-approach y atenúa hasta 3 dB las subidas superiores a 1,5 dB. Añade 2880 fotogramas de anticipación y ocho bytes de estado.

Se verificaron la restauración de la voz, la reanudación y la edición de la última nota. Sin pruebas auditivas, lectura automática ni cobertura multilingüe general.

<a id="zh"></a>
## 简体中文

请使用新目录。singers.wav 只切换主旋律。compact 不支持 /ɯ/，未指定候选策略时严格模式停止合成，测试保存 blocked.json。歌曲明确提供 /u/ 作为主旋律的第二候选，低声部保留 /ɯ/。

左列比较两个 /i/ 连唱前后音符边界两侧 20 ms 的 RMS 绝对差。右列比较舌尖接触前最后 8 ms 与闪音开始前 32 至 16 ms 的电平。--tap-bridge 需要 --tap-approach，对超过 1.5 dB 的升幅最多衰减 3 dB。前瞻增加 2880 帧，恢复状态增加 8 字节。

已验证主旋律切换后复原、途中恢复和末音音高编辑。尚未验证听感、自动读音或通用多语言支持。
