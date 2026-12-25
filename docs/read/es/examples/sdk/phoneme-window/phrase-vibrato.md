# Phrase vibrato · OSTF pitchCurves

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/phrase-vibrato.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/phrase-vibrato.md) [![Español](../../../../../images/nav/lang-es.svg)](phrase-vibrato.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/phrase-vibrato.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/phrase-vibrato.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Host](../../../../../../examples/sdk/phoneme-window/host_vibrato.py) · [Test](../../../../../../examples/sdk/phoneme-window/check_phrase_vibrato.py) · [--spread-vowel-level](vowel-vibrato.md) · [Single](bend-vibrato.md) · [Controls](host-vibrato.md)

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

Windows x64 · CPython 3.12.14 · 48 kHz mono s16le · み /mi/ · 5.25 Hz · ±32 cents

```powershell
$env:PYTHONPATH = "sdk/python/src;examples/sdk/offline-singing"
python -B -X utf8 examples/sdk/phoneme-window/check_phrase_vibrato.py build/phrase-vibrato-demo
```

```text
overlay_phrase_vibrato(score, clip, curve_ids, *, rate_hz, depth_cents,
                       delay_ms=100, rise_ms=100, release_ms=100) -> list[dict]
frame     24000            60000            108000           156000
MIDI      | 64             | 65             | 64             |
IPA     m | i ───────────────────────────────────────────────|
cent/E4   −20              +66.72           +22.72           0
```

| Profile | Frame | Reset (cent/E4) | Joined (cent/E4) | Joined Δ RMS (dB) |
|---|---:|---:|---:|---:|
| extended | 60000 | 49.88 | 66.62 | +0.222 |
| extended | 108000 | 49.53 | 23.68 | +0.096 |
| compact | 60000 | 49.97 | 67.64 | +0.067 |
| compact | 108000 | 49.47 | 24.06 | +0.185 |

## en

Pass at least two ordered curve IDs in one performance. Use full-note linear bends with matching absolute pitch at touching gates. One clock spans all notes. Apply the returned replacements together and keep the originals. Gaps, overlaps, pitch jumps and ambiguous targets raise ValueError. PitchRangeError identifies the offending point. No lyric ties are inferred. In each *-ab.wav, per-note reset precedes a half-second pause and continuous vibrato at matched RMS. Estimates use 25 ms pitch windows and adjoining 20 ms RMS windows. Both profiles matched a single long vowel byte for byte in stem and mix. Four restarts matched audio and checkpoints. No listening, changing vowel, DAW or realtime tests.

## ja

同じ歌唱データから順番に2本以上のカーブIDを渡します。音符全体を覆う直線補間カーブで、隣り合う音符の境界で絶対音高が一致する場合に、全体で1つの周期と強弱の変化を共有します。元のカーブを保存し、返された候補を一括で差し替えます。休符、重複、音程の飛び、曖昧な対象はValueError、範囲超過は位置付きのPitchRangeErrorです。歌詞の引き伸ばしは推測しません。各比較WAVは実効値を合わせ、音符別の開始、0.5秒の無音、連続ビブラートの順に収録しています。音程は25 ms、音量は境界前後各20 msで推定しました。2種類の声で、単一の長い母音と声部・ミックスがバイト単位で一致しました。4回の再開でも音声と内部状態が一致しました。試聴、異なる母音への接続、DAW、リアルタイム処理は未検証です。

## es

Pase al menos dos ID ordenados de una interpretación, con curvas lineales completas y alturas absolutas coincidentes en límites contiguos. Conserve los originales y sustituya el conjunto. Pausas, solapamientos, saltos o ambigüedad producen ValueError. PitchRangeError identifica el punto fuera de rango. No se deducen ligaduras. Cada WAV compara reinicios y vibrato continuo con RMS igualado y 0,5 s de pausa. Ventanas de 25 ms para altura y 20 ms por lado para RMS. Ambas voces coinciden con una vocal larga en pista y mezcla. Las cuatro reanudaciones conservaron audio y estados. Sin pruebas auditivas, cambios de vocal, DAW ni tiempo real.

## zh

按顺序提供同一演唱数据中至少两条曲线的 ID。线性曲线须覆盖整音符，相邻边界的绝对音高须一致。保留原曲线并整体替换。休止、重叠、跳音或歧义会触发 ValueError，PitchRangeError 标识越界点。不推断歌词延音。比较 WAV 先逐音重启，静音 0.5 秒后播放连续颤音，已匹配 RMS。音高窗口 25 ms，边界两侧 RMS 窗口各 20 ms。两种声音的声部和混音均与单个长元音逐字节一致。四次恢复的音频和状态均一致。未做听评、跨元音、DAW 或实时测试。
