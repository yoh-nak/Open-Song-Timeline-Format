# OSTF 6.0.0 · offline-singing/0.2 · --tap-ending

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/tide.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/tide.md) [![Español](../../../../../images/nav/lang-es.svg)](tide.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/tide.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/tide.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_tide.py) · [Renderer](../../../../../../examples/sdk/offline-singing/continuous.py) · [IPA](ruri.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_tide.py tide-demo
~~~

~~~text
tide.ostf + lead.json · JA/ES · 120 → 60 BPM · 48 kHz
19800        156000    169200 174000        234960 243600 246000 246480
瑠璃いろの     | 275 ms | m    | a             ↘     | ɾ    | tail |
tide.wav     A → 500 ms → B    (equal RMS)
ms to end            180     120      80      60    (20 ms RMS, dBFS)
compact       A   -13.19  -13.41  -13.15  -12.54
              B   -13.83  -15.26  -15.56  -15.03
compact-wide  A   -13.62  -13.59  -13.11  -13.82
              B   -14.27  -15.44  -15.51  -16.32
~~~

<a id="ja"></a>
## 日本語

「の」の後に息継ぎの間を置き、最後の mar を伸ばす。A と B は同じ二声のスコア。B は同じ歌詞単位・ノートの終端 /ɾ/ の前から最大180 ms、最大2.5 dB弱め、舌の接触中に戻す。表は音量合わせ前の各声部。最後の6 msと余韻10 msは一致。休符に吸気音は足さない。自然さの聴取評価は未実施。

<a id="en"></a>
## English

Hold mar after a silent breath gap. B adds up to 180 ms of taper (at most 2.5 dB) before final /ɾ/ on the same unit and note, restoring gain during contact. The table measures stems before matching. The last 6 ms and 10 ms tail match A exactly. No listener ratings.

Requires --tap-approach and --phrase-dynamics. Optional +tap-ending/1 adds one checkpoint byte in hundredths of a dB. Only contiguous uncurved IPA pairs ending at both note and render end qualify. The taper fits within the 260 ms phrase lookahead including the tap. Existing engines and scores need no migration.

<a id="es"></a>
## Español

Tras la pausa silenciosa se sostiene mar. En B, la vocal de la misma unidad y nota se atenúa hasta 2,5 dB durante un máximo de 180 ms antes de /ɾ/. La ganancia se recupera durante el contacto. La tabla mide cada voz antes del ajuste. Los últimos 6 ms y la cola de 10 ms coinciden con A. Sin evaluación auditiva.

<a id="zh"></a>
## 简体中文

静默换气后延长 mar。B 在同一歌词单元和音符的末尾 /ɾ/ 前最多提前 180 ms 渐弱，最大衰减 2.5 dB，舌头接触时恢复增益。表中为匹配音量前各声部的测量值。最后 6 ms 和 10 ms 尾音与 A 一致。尚未进行听感评估。
