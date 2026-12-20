# OSTF 6.0.0 · offline-singing/0.2 · --long-breath

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/long-breath.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/long-breath.md) [![Español](../../../../../images/nav/lang-es.svg)](long-breath.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/long-breath.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/long-breath.md)

[Español](#es)


[母音の気流音 / Vowel airflow / Aire en las vocales / 元音气流声](glottal-air.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_long_breath.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Short rests](rest-dynamics.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_long_breath.py long-demo
```

```text
long.ostf        あ      あ      あ       ま            い
48 kHz frame   24000   60000  108000  342000…390000  396000…444000
                                            125 ms
long-ab.wav    A rest-dynamics → 500 ms → B + long-breath
lead/mix.wav   B + harmony · mono s16le · 420000 + 480 tail
```

measurements.json · 100 ms RMS · lead · dBFS

Time (s) | A | B | Δ pitch (cents)
---:|---:|---:|---:
3.50 | −12.73 | −12.73 | 0.000
4.00 | −12.85 | −12.86 | 0.003
5.00 | −12.93 | −13.27 | 0.029
6.00 | −13.83 | −14.80 | −0.095
7.20 | −12.65 | −14.22 | 0.023
7.85 | −13.07 | −14.10 | 0.000

Rest (ms) | い +100…200 ms · B − A (dB)
---:|---:
20 | −1.82
125 | −1.03
250 | 0.00

<a id="ja"></a>
## 日本語

実効値をそろえた主旋律で、長い「あ」の後半と息継ぎ後の「い」を聴き比べます。表は調整前の値で、時刻は歌い始めを基準にしています。B は3.85秒から8秒までに息による音量を最大2 dB下げ、その後は維持します。既定では無効で、--phrase-dynamics と --rest-dynamics が必要です。下表は「い」の開始を固定し、直前の母音の終端だけを変えた試験です。休符は無音のままです。息継ぎの自然さは未試聴です。

<a id="en"></a>
## English

Compare the later part of the sustained あ and the return to い in the RMS-matched leads. Times start at the first sung frame. The tables use levels before matching. B gradually lowers the breath contribution by up to 2 dB from 3.85 to 8 seconds and holds it there. This option defaults off and requires --phrase-dynamics and --rest-dynamics. The second test varies only the preceding vowel end, keeping い fixed and the rest silent. Naturalness awaits listening tests.

<a id="es"></a>
## Español

Compare el final de la あ sostenida y la entrada de い en las voces principales igualadas en RMS. Las tablas usan niveles previos al ajuste y tiempos desde el inicio del canto. B reduce gradualmente el nivel respiratorio hasta 2 dB entre 3,85 y 8 segundos y lo mantiene después. La opción está desactivada por defecto y requiere --phrase-dynamics y --rest-dynamics. La segunda prueba varía solo el final de la vocal anterior y mantiene fija la entrada de い y la pausa en silencio. Falta evaluar la naturalidad.

<a id="zh"></a>
## 简体中文

两段主唱已对齐均方根电平，请比较长音“あ”的后半段和换气后的“い”。表中为调平前的数值，时间从开始演唱算起。B 在 3.85 至 8 秒之间将气息电平逐渐降低最多 2 dB，之后保持不变。此选项默认关闭，需要 --phrase-dynamics 和 --rest-dynamics。第二项测试仅改变前一个元音的结束时刻，保持“い”的起点不变，休止期间保持静音。换气自然度尚未听评。
