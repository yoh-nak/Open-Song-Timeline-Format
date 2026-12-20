# Offline singing 0.2 · Explicit phoneme timing

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/timing.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/timing.md) [![Español](../../../../../images/nav/lang-es.svg)](timing.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/timing.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/timing.md)

[Español](#es)


[メリスマ / Melisma / Melisma en tres notas / 一字多音](melisma.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh)

[Score](../../../../../../examples/sdk/offline-singing/variants.ostf) · [Timing](../../../../../../examples/sdk/offline-singing/timing.json) · [Host](../../../../../../examples/sdk/offline-singing/negotiate.py) · [SDK](../../../../../../sdk/python/src/ostf_sdk/_singing_mapping.py) · [Checks](../../../../../../examples/sdk/offline-singing/check_timing.py) · [Equal counts](choices.md)

<a id="ja"></a>
## 日本語

下声が母音だけで歌う「す」と「su」に子音 s を加えます。声部、歌詞単位、発音候補を選び、元の区間内で音素の境界を指定します。元のスコアは変更しません。子音の長さはどちらも62.5 msです。

| 下声 | テンポ | 曲頭からのTick | 48 kHzのフレーム |
|---|---|---|---|
| す | 120 → 60 BPM | s 960–1080、ɯ 1080–1920 | s 24000–27000、ɯ 27000–60000 |
| su | 60 BPM | s 2880–2940、u 2940–3840 | s 108000–111000、u 111000–156000 |

リポジトリ直下で新しい出力先を指定します。試験で作る comparison/written/duet.wav と comparison/consonants/duet.wav が変更前後です。下声だけを聴くには各フォルダーの 1.wav を使います。事前確認には --inspect を追加します。

```powershell
$env:PYTHONPATH = "sdk/python/src"
$d = "examples/sdk/offline-singing"
python "$d/negotiate.py" --strict --ipa-choices "$d/timing.json" "$d/variants.ostf" timed python "$d/continuous.py" --singer extended
python "$d/check_timing.py" comparison
```

ipa-choice/2 の timing.sourceTicks は元の全境界、ticks は置き換え後の全境界、eventIds は新しい音素IDです。時刻は曲頭からの整数Tickで、終了位置を含みません。1音符に属する連続区間だけを扱います。休符を詰めたり、候補の長さを自動で決めたりしません。別のノートにまたがる場合、境界が古い場合、出力が0フレームになる場合はエンジンを呼ぶ前に停止します。

音素数や境界が変わる声部は全体を再合成します。この例では上声のWAVを再利用できます。対応表による近似は発音を選択した後に適用します。変換前後は report.json の timingChanges と ipaDecisions で確認できます。

<a id="en"></a>
## English

Run the commands above in fresh directories. Compare the lower stem (1.wav) or the two-part mix (duet.wav) under comparison/written and comparison/consonants. This experiment extends only the host policy. The standalone OSTF 6.0.0 score, offline-singing/0.2 messages and stable SDK declarations remain unchanged.

### Host policy

Use [ipa-choice/1 selection rules](choices.md) with format ipa-choice/2. Rows without timing still require equal counts. A timed row selects one written IPA sequence for one voice and unit. The top-level row eventIds and sourceSymbols identify all existing events in that unit in chronological order. The nested timing object has exactly three fields.

- sourceTicks lists all original absolute boundaries for contiguous events on one resolved note. The first value is the initial onset and the rest are exclusive ends.
- ticks lists one more integer than selected tokens. Preserve both endpoints, increase strictly and give each output event at least one frame. Use the complete tempo map, rounding absolute positions once to the nearest frame with ties to even. Subtract clipStartTick to derive signed clip offsets. Pre-roll may remain negative relative to the clip.
- eventIds supplies one fresh distinct ID per selected token. Avoid all projected source event IDs across voices and other replacements. No extra event is inferred.

The host refuses mismatches before capability queries. The engine receives ordinary timed events with the same resolved note. A timed row has no implied one-to-one correspondence. Its ipaDecisions.source is null. Read timingChanges for the source and replacement IDs, symbols, ticks and resulting frames. Follow the replacement ID into ipaDecisions for the requested symbol after [singer mapping](mapping.md). Retain the original score and sidecar for reversal. Changed event identities or boundaries force a full render of that voice.

### Measured examples

At 48 kHz the two added consonants occupy 3000 frames each, using 120 ticks at 120 BPM and 60 ticks at 60 BPM. Both stems matched fresh WAVs. Removing the sidecar restored the original mix byte for byte. A separate test authors alternate vowel sequences, splits a vowel at the tempo change and merges a consonant plus vowel including pre-roll. The split below keeps 36000 frames. The merged event spans [21000,60000).

```text
absolute tick    960            1440                       1920
absolute frame   24000          36000                      60000
original         [                  ɯ                          )
replacement      [ a  12000     )[ i  24000                    )
tempo            [ 120 BPM      )[ 60 BPM                      )
```

These Windows checks concern placement and preservation. No automatic duration model, language fluency, intelligibility, commercial engine or real-time behavior was tested.

<a id="es"></a>
## Español

La voz inferior añade s a dos vocales. Los límites explícitos de timing.json conservan el principio y el final de cada intervalo. A 120 BPM se usan 120 ticks y a 60 BPM se usan 60 ticks. Ambas consonantes duran 62,5 ms. Solo se admiten eventos contiguos de una nota. La voz superior se reutiliza y la inferior se vuelve a sintetizar. Al retirar la selección, la mezcla original se recuperó byte a byte. No se evaluó la naturalidad.

<a id="zh"></a>
## 简体中文

在低声部的两个元音前添加 s。timing.json 明确指定从歌曲开头算起的 Tick 边界，保留每段的起止位置。120 BPM 时使用 120 Tick，60 BPM 时使用 60 Tick，两个辅音都持续 62.5 毫秒。仅支持同一音符内连续的音素区间。高声部直接复用，低声部重新合成。移除选择后，混音文件与原始版本逐字节相同。未评估自然度。

Machine-assisted text · 機械支援による記述 · Texto asistido por máquina · 机器辅助编写
