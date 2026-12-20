# OSTF 6.0.0 · offline-singing/0.2 · --s-release

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/s-release.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/s-release.md) [![Español](../../../../../images/nav/lang-es.svg)](s-release.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/s-release.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/s-release.md)

[Español](#es)


[弱い母音への移行 / Quiet vowel onsets / Inicio suave / 轻起音](s-balance.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_s_release.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [s filter](sibilant-support.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_s_release.py release-demo
```

```text
su.ostf                  す                    su
IPA                     s → ɯ                 s → u
48 kHz frame         23712 → 24000         78912 → 79200
extended-ab.wav        A → 500 ms → B (+ --s-release)
compact-wide-ab.wav    A → 500 ms → B (+ --s-release)
extended/mix.wav       B + harmony
```

measurements.json · 1 ms RMS · dBFS · 48 kHz

Singer | IPA | s [−1, 0) ms A → B | Vowel [0, 1) ms A = B
---|---|---:|---:
extended | s → ɯ | −56.75 → −38.63 | −38.33
compact-wide | s → ɯ | −56.75 → −39.72 | −38.36
extended | s → u | −51.73 → −41.71 | −44.76
compact-wide | s → u | −51.73 → −40.33 | −43.36

<a id="ja"></a>
## 日本語

主旋律の実効値をそろえて「す」と「su」を聴き比べます。表は調整前の値です。B は直後のIPA母音に合わせて s の末尾に息の成分を加えます。処理は最大6 ms、子音の後半に限定し、最後のサンプルと母音の波形を保ちます。休符をまたぎません。既定は無効で、--glottal と --sibilant が必要です。母音の長さとMIDI音高を (20 ms, 60)、(40 ms, 69)、(75 ms, 81) とした別試験でも確認しました。自然さと明瞭さは未試聴です。

<a id="en"></a>
## English

Compare す and su in the RMS-matched leads. The table uses levels before matching. B adds breath shaped by the adjacent IPA vowel within the last half of s, up to 6 ms. The final sample and vowel PCM stay identical. Gaps exclude this effect. It defaults off and requires --glottal and --sibilant. Separate probes paired vowel duration and MIDI pitch at (20 ms, 60), (40 ms, 69) and (75 ms, 81). Naturalness and intelligibility await listening tests.

<a id="es"></a>
## Español

Compare す y su con las voces principales igualadas en RMS. La tabla usa los niveles antes del ajuste. B añade aire filtrado según la vocal AFI contigua en la segunda mitad de s, hasta 6 ms. La última muestra y el PCM de la vocal se conservan. No se aplica si hay una pausa. Está desactivado por defecto y requiere --glottal y --sibilant. Las pruebas adicionales combinaron duración y altura MIDI en (20 ms, 60), (40 ms, 69) y (75 ms, 81). Quedan por evaluar la naturalidad y la inteligibilidad.

<a id="zh"></a>
## 简体中文

两段主唱已对齐均方根电平，请比较“す”和 su。表中为调平前的电平。B 在 s 的后半段按紧邻的 IPA 元音加入气声，最长 6 ms。最后一个采样点和元音 PCM 保持不变。有停顿时不处理。此选项默认关闭，需要 --glottal 和 --sibilant。另测了元音时长与 MIDI 音高组合 (20 ms, 60)、(40 ms, 69) 和 (75 ms, 81)。自然度和可懂度尚未听评。
