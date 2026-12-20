# Offline singing 0.2 · Bounded lookahead

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/lookahead.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/lookahead.md) [![Español](../../../../../images/nav/lang-es.svg)](lookahead.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/lookahead.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/lookahead.md)

[Español](#es)


[母音から先行子音へ / Vowel to leading s / Vocal a s / 元音到先行辅音](join.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh)

[Host](../../../../../../examples/sdk/offline-singing/negotiate.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Adapter](../../../../../../sdk/python/src/ostf_sdk/_singing_checkpoints.py) · [Tests](../../../../../../examples/sdk/offline-singing/check_lookahead.py) · [Checkpoint format](continuous.md)

<a id="ja"></a>
## 日本語

「さいせいを」の母音を比較します。--anticipate では、次の母音が休符や子音を挟まずに続くとき、現在の母音の最後の30 msで3つの共鳴周波数を次の母音に近づけます。短い母音ではその長さまでに制限します。音符や音素の時刻は動かしません。

リポジトリ直下から新しい出力先を指定します。最初のコマンドで生成する no-ahead/duet.wav と original/duet.wav は同じスコアです。2番目のコマンドは4番目の母音を変更したスコアを再合成します。合成音なので再生音量に注意してください。

```powershell
$env:PYTHONPATH = "sdk/python/src"
$d = "examples/sdk/offline-singing"
python "$d/check_lookahead.py" ahead-test
python "$d/negotiate.py" --strict --reuse ahead-test/original ahead-test/vowel.ostf another-take python "$d/continuous.py" --anticipate
```

下図は最初の編集です。単位は曲頭からのフレーム（48 kHz）。両声部とも、前の母音の開始位置に戻り、変更の影響を受けない46,560フレームを照合します。差があれば書き出しを止めます。正常時は154,560から余韻の終わりまでを置き換えます。

```text
108000                     154560       156000                252480
|<--- verify 46560 frames --->|<--1440--->|                         |
| previous vowel              | transition| edited vowel ... release|
| checkpoint                  [ replacement                         )
```

| 編集 | 母音開始 | 上声で最初に差が出た位置 | 下声で最初に差が出た位置 |
|---|---:|---:|---:|
| 4番目の i → e | 156000 | 154573 | 154579 |
| 続けて5番目の o → a | 204000 | 202568 | 202580 |

Windowsの試作エンジンで4本のWAVと音素ごとの保存状態が一括合成と一致しました。自然さ、他の言語や製品、リアルタイム性能は評価していません。

<a id="en"></a>
## English

Run the commands above from the repository root in a new directory. Compare no-ahead/duet.wav and original/duet.wav for the same two-part score. The opt-in formant engine interpolates three resonant frequencies using smoothstep over the last min(1440, current vowel length) frames before a contiguous different vowel. No interpolation across consonants, unsupported events or gaps. The previous command without --anticipate keeps its original engine identity.

### Contract extension

Use the existing [offline 0.2](negotiation.md) process transport and [checkpoint encoding](continuous.md). Declare range.mode = bounded-lookahead/1, a stable stateFormat and timing.lookaheadFrames = L. The engine must be deterministic. Output frame t may depend on input through t + L inclusive. State before frame t must depend only on inputs through t − 1 + L. The bound includes all internal preprocessing. It is independent of the silent latency prefix. Bind any change to the engine configuration to a new engineId. Global processing without a finite bound cannot opt in.

For earliest affected event start E, replacement begins at E − L. Restore the last checkpoint at or before E − L. When none is available or restoration would start at the body origin, render the whole voice. Checkpoint state is sampled before the first frame of its event. Recompute from that point through release. Compare every PCM byte in [resumedAt, E − L) with the previous placed stem before copying the suffix. A mismatch aborts output. The interval may be empty on an exact boundary. The report distinguishes resumedAt, verifiedOverlapFrames and the half-open replacedFrames. A matching overlap only checks the compared samples. The host still relies on the declared bound.

Two consecutive edits produced four byte-identical stem WAVs and matching checkpoint lists against fresh renders. First measured changes were 1420–1432 frames before vowel onset. A one-byte overlap fault was refused. Additional planner checks cover exact boundaries, lookahead spanning multiple phones and origin fallback. This local experiment adds no normative OSTF fields or stable SDK API.

<a id="es"></a>
## Español

Compare no-ahead/duet.wav y original/duet.wav para la misma partitura. Con --anticipate, las tres resonancias cambian durante los últimos 30 ms antes de otra vocal contigua. El host recupera el estado anterior y compara los 46560 fotogramas previos a la sustitución. Si cambia un byte, detiene la exportación. Cuatro WAV y los estados coincidieron con la síntesis completa. No se evaluaron naturalidad, otros idiomas, productos externos ni tiempo real.

<a id="zh"></a>
## 简体中文

比较同一份歌曲的 no-ahead/duet.wav 和 original/duet.wav。启用 --anticipate 时，连续元音交界前的 30 毫秒内，三个共振峰逐渐向下一个元音移动。主机恢复先前状态并核对替换区间之前的 46560 帧。即使只有一个字节不同也会停止输出。四个 WAV 和保存状态均与完整合成一致。未评估自然度、其他语言、外部产品或实时性能。

Machine-assisted text · 機械支援による記述 · Texto asistido por máquina · 机器辅助编写
