# --local-late-core · IPA

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/local-late-core.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/local-late-core.md) [![Español](../../../../../images/nav/lang-es.svg)](local-late-core.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/local-late-core.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/local-late-core.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/phoneme-window/check_local_late_core.py) · [--gate-s-release](gate-s.md) · [Prior measurements](late-linked.md) · [Metric](linked-vowels.md)

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

Windows x64 · CPython 3.12.14 · mono 48 kHz s16le · extended / compact

```powershell
$env:PYTHONPATH = "sdk/python/src;examples/sdk/offline-singing"
python -B -X utf8 examples/sdk/phoneme-window/check_local_late_core.py build/local-late-demo
```

```text
--linked-vowel-core → --late-linked-core → --local-late-core
fast.ostf      i | m     | a                         | i
frame          60000   61200   61488          62512  62800
                         | 6 ms | core change | 6 ms |
```

| 96 direct probes | --late-linked-core | + --local-late-core |
|---|---:|---:|
| Changed margins vs baseline | 16 | 0 |
| Maximum absolute PCM difference in first / last 6 ms | 2 / 151 | 0 / 0 |
| Median harmonic distance vs held vowel (baseline 0.1272) | 0.0251 | 0.0251 |

## en

Use a new output folder. For a delayed, explicitly assigned vowel this option adds the central resonance correction after level processing. If signed 16-bit headroom runs out, one gain scales the entire correction. The two synthetic limit tests cover both signs. In the 96 probes the consonant, vowel margins and following vowel matched the baseline. Both reference voices restarted at all three gates of the score. Each RMS-matched WAV plays the baseline without late support, then the local option after 0.5 s. Spectral evidence only. No listening, DAW or realtime tests.

## ja

新規出力先を指定します。音符の途中から入る割り当て済み母音について、音量処理後に中央の共鳴の差分を加えます。16ビットの範囲を超えるときは補正分だけを音素内で一律に縮小します。上限と下限を模擬信号で検証しました。96条件で子音、短母音の両端各6 ms、次の母音は補正なしと一致しました。スコアは2種類の声で各3か所から再開できました。比較WAVは実効値を合わせ、遅い起音への補正なし、0.5秒の無音、新方式の順に収録しています。倍音構成の測定であり、試聴、DAW、リアルタイム処理は未検証です。

## es

Use una carpeta nueva. Para una vocal asignada que empieza dentro de la nota, la corrección central se añade tras ajustar el nivel. Si falta margen de 16 bits, se reduce toda la corrección con una sola ganancia. Se probaron ambos límites con señales sintéticas. En 96 pruebas la consonante, los márgenes de 6 ms y la vocal siguiente coincidieron con la referencia. Ambas voces se reanudaron en tres puntos. Cada WAV compara la referencia sin apoyo tardío y la nueva opción con RMS igualado y 0,5 s de silencio. Sin evaluación auditiva, DAW ni tiempo real.

## zh

使用新目录。对于明确分配且在音符内部起音的元音，在电平处理后加入中央共鸣修正。若超出 16 位范围，统一缩小该音素的修正量。用模拟信号验证了上下限。96 项测试中辅音、短元音首尾各 6 ms 及下一元音均与基准一致。两种声音各验证三个恢复点。WAV 先播放未启用延迟起音修正的基准，静音 0.5 秒后播放新版，已匹配 RMS。未验证听感、DAW 或实时处理。
