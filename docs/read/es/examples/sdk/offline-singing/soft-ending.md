# Offline singing 0.2 · --glottal --phrase-dynamics --soft-ending

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/soft-ending.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/soft-ending.md) [![Español](../../../../../images/nav/lang-es.svg)](soft-ending.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/soft-ending.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/soft-ending.md)

[Español](#es)


[「musique」の語尾 / Final stop / Oclusiva final / 词尾塞音](stop-ending.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_soft_ending.py) · [Dynamics](dynamics.md) · [Index](README.md)

<a id="ja"></a>
## 日本語

ending-ab.wav は「ふう、さむい」の最後の「い」を、強弱のみ、強弱と声帯の変化の順で再生します。実効値をそろえた約0.6秒の抜粋です。語尾の最大260ミリ秒で声帯が閉じる時間を徐々に長くし、息を増やします。100ミリ秒未満の母音は対象外です。

図は終了75〜35ミリ秒前の第1〜3倍音に対する第4〜12倍音の比の変化です。「あ」「え」は測定用の置換です。自然さは未試聴です。

<a id="en"></a>
## English

ending-ab.wav plays the final i of ふう、さむい twice with matched RMS, first with dynamics alone, then with slower glottal closure and more airflow noise. Each excerpt lasts about 0.6 s. The effect spans up to 260 ms and skips vowels shorter than 100 ms.

The figure shows the change in the ratio of harmonics 4–12 to 1–3 during the window 75–35 ms before the end. The a and e substitutions are acoustic probes. Listening evaluation is pending.

<a id="es"></a>
## Español

ending-ab.wav reproduce la i final de ふう、さむい con igual nivel RMS, primero con dinámica y luego añadiendo un cierre glótico más lento y más ruido de aire. Cada extracto dura unos 0,6 s. El efecto dura hasta 260 ms y excluye vocales de menos de 100 ms.

La figura muestra el cambio en la relación entre los armónicos 4–12 y 1–3 entre 75 y 35 ms antes del final. Las vocales a y e son pruebas acústicas. Falta la evaluación auditiva.

<a id="zh"></a>
## 简体中文

ending-ab.wav 先播放仅有力度变化的「ふう、さむい」末尾的 i，再播放加上声门闭合减慢和更多气流噪声的版本。两段均方根电平一致，各约 0.6 秒。效果最长 260 毫秒，不处理短于 100 毫秒的元音。

图中为结束前 75 至 35 毫秒内第 4–12 次谐波与第 1–3 次谐波能量比的变化。a 和 e 仅用于声学测试。自然度尚未听评。

### Δ H4–12 / H1–3 · 48 kHz · 40 ms Hann

```text
       −16 dB          0
i       ███████████████│  −14.62 dB
a                ██████│   −6.49 dB
e      ████████████████│  −15.95 dB
```

### PowerShell · winter.ostf → plain-i.wav / soft-i.wav / ending-ab.wav / soft-i/mix.wav / measurements.json

```powershell
$env:PYTHONPATH = "sdk/python/src"
$r = Join-Path $env:TEMP ([guid]::NewGuid().ToString())
python examples/sdk/offline-singing/check_soft_ending.py $r
```
