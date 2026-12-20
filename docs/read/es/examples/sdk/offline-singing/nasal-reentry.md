# OSTF 6.0.0 · offline-singing/0.2 · --nasal-reentry

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/nasal-reentry.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/nasal-reentry.md) [![Español](../../../../../images/nav/lang-es.svg)](nasal-reentry.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/nasal-reentry.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/nasal-reentry.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_nasal_reentry.py) · [Renderer](../../../../../../examples/sdk/offline-singing/continuous.py) · [Score](tide.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_nasal_reentry.py rest-demo
~~~

~~~text
rest.ostf + lead.json · 120 → 60 BPM · 48 kHz
    の /o/     |  62.5 ms  |  /m/             | /a/       /ɾ/
              166200      169200   171360    174000        246000
                           +3…45 ms
rest.wav       A → 500 ms → B     (equal RMS)
detail.wav     −400…+600 ms around /m/ per take
10 ms RMS (dBFS)    0…10    10…20   20…30   rise (dB, first two)
compact        A   −21.60  −16.12  −15.88      5.48
               B   −22.61  −18.98  −18.22      3.64
compact-wide   A   −20.83  −14.73  −14.36      6.10
               B   −21.53  −17.49  −16.65      4.04
~~~

<a id="ja"></a>
## 日本語

「の」の後に短く間を置き、mar に入る。B は /m/ 冒頭の急な音量上昇を抑える。表は音量合わせ前の各声部の実測値。休符は無音のまま、45 ms 以降は A と同じ波形になる。休符の長さを変えると両声部を再合成し、最後の音高だけを変えると主旋律を部分合成する。聴感評価は未実施。

<a id="en"></a>
## English

A and B sing the same duet. B softens the early /m/ rise after a silent rest. Measurements use unmatched stems. PCM from 45 ms onward matches A. Changing the rest renders both voices again. Editing only the last lead pitch uses partial synthesis and reuses the lower voice. No listener ratings.

The optional flag requires --rest-entry and at least one of --nasal-m or --nasal-n. It uses the existing rest checkpoint and a distinct engine ID. No extra lookahead, state bytes or migration. Uncurved IPA /m/ and /n/ longer than 45 ms qualify after gaps strictly between 20 and 100 ms. The maximum cut is 3 dB for a gate of at least 70 ms and a gap of 55–65 ms. Direct renderer probes cover both consonants and pitch-curve exclusion. Only /m/ was measured in this duet.

<a id="es"></a>
## Español

En B se suaviza el inicio de /m/ después de la breve pausa entre の y mar. La tabla muestra cada voz antes de igualar el volumen. La pausa sigue en silencio y desde los 45 ms la señal coincide con A. Cambiar la pausa regenera ambas voces. Al editar solo la última altura de la melodía, se reutiliza la voz grave. Sin evaluación auditiva.

<a id="zh"></a>
## 简体中文

B 减缓了短暂停顿后 mar 中 /m/ 起音的音量上升。表中为匹配音量前各声部的实测值。休止处保持静音，45 ms 后的波形与 A 一致。更改休止时长会重新合成两个声部。仅编辑主旋律最后一个音的音高时，低声部可复用。尚未进行听感评估。
