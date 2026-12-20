# OSTF 6.0.0 · offline-singing/0.2 · --palatal-i-level

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/ki-chi-shi.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/ki-chi-shi.md) [![Español](../../../../../images/nav/lang-es.svg)](ki-chi-shi.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/ki-chi-shi.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/ki-chi-shi.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[きみとちいさなほし / A little star / Una estrellita / 一颗小星星](little-star.md)

[Example](../../../../../../examples/sdk/offline-singing/check_ki_chi_shi.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [ひ](palatal-i-level.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_ki_chi_shi.py ki-demo
~~~

~~~text
ki-chi-shi.ostf · 48 kHz · PCM start 21600 · 74400 frames + 480 tail
lead.wav / duet.wav · RMS matched · off 1.56 s | silence 0.50 s | on 1.56 s
                         120 BPM                         100 BPM
                       200 ms vowels                   90 ms vowels
                        き     ち     し               き     ち     し
IPA                     kʲi    t͡ɕi    ɕi               kʲi    t͡ɕi    ɕi
/i/ frame              24000  36000  48000            74400  81600  88800
RMS 12–30 ms minus RMS 45–75 ms (dB)
compact  F4   off       1.34   0.83   1.29             1.90   1.09    —
              on        0.63   0.61   0.63             0.65   0.62    —
extended C4   off       1.58   1.01   1.12             1.99   1.19    —
              on        0.64   0.62   0.62             0.65   0.62    —
~~~

<a id="ja"></a>
## 日本語

新規フォルダにスコアと比較WAVを出力する。前半と後半で同じ「き・ち・し」を聴き比べる。各声部は一定の音高。表は音量合わせ前の値。palatalilevel2 は /ɕ/ 専用の再開情報にも対応し、語尾の減衰が始まる前に測定を終える。母音が75ミリ秒以下、または減衰前の区間が60ミリ秒以下なら補正しない。末尾の「し」は後者に当たり、両声部とも波形は不変。聴感は未評価。

<a id="en"></a>
## English

The new folder contains the score and RMS-matched WAVs. Compare ki, chi and shi at a fixed pitch per part. Measurements precede matching. The palatalilevel2 engine identifier covers the dedicated /ɕ/ checkpoint marker and excludes the planned release from the reference. Vowels at most 75 ms long or with at most 60 ms before release are skipped. The last shi falls in the latter group and stayed identical in both parts. Listening is pending.

<a id="es"></a>
## Español

La nueva carpeta contiene el archivo OSTF y los WAV igualados en RMS. Compare ki, chi y shi a una altura fija por voz. La tabla precede al ajuste. palatalilevel2 admite la marca específica de /ɕ/ y excluye el descenso final. Se omiten las vocales de hasta 75 ms o con hasta 60 ms antes del descenso. El último shi pertenece al segundo grupo y se conserva en ambas voces. Falta la evaluación auditiva.

<a id="zh"></a>
## 简体中文

新文件夹包含 OSTF 和 RMS 匹配的 WAV。比较各声部固定音高的「き、ち、し」。表中数据在匹配前测量。palatalilevel2 支持 /ɕ/ 专用的续接标记，测量时排除计划的尾音衰减。元音不超过 75 毫秒或衰减前不超过 60 毫秒时不调整。最后一个「し」属于后者，两个声部的波形均保持不变。尚未进行听感评价。
