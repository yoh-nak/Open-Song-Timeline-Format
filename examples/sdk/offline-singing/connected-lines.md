# OSTF 6.0.0 · offline-singing/0.2 · --vowel-arrival

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · Machine-assisted translations

[Engine](continuous.py) · [Example](check_connected_lines.py) · [Baseline](phrase-v3.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
py -3 examples/sdk/offline-singing/check_connected_lines.py connected-lines
```

| IPA | frame @ 48 kHz | lead A → B (¢/sample) | lower A → B (¢/sample) |
|---|---:|---:|---:|
| a → o | 181099 | 282 → 0.166535 | 312 → 0.178150 |
| o → a | 311099 | 282 → 0.181312 | 312 → 0.200600 |

`lines.ostf` · 104 → 84 → 72 → 96 → 66 BPM · 2 × 21 notes · mono s16le per voice · start 24923 + 359812 frames + 480 tail

## ja

「あおい」の「お」に書いた音程へ、直前の「あ」から滑らかに移る例です。A は `--phrase-v3`、B はさらに `--vowel-arrival` を指定します。別音節の異なる IPA 母音がノート境界で接し、前音にカーブがなく、次の線形カーブが境界から始まる場合に限り、前音の末尾で最大1オクターブ移動します。次のカーブはそのままです。

新しい出力先を指定します。`ao.wav` は「あ→お」の前後各300 ms、`duet.wav` は全体です。RMS を合わせた A、0.5秒の無音、B の順です。表は境界前72 msから境界までの音源位相から求めた最大音程変化です。日西混在の明示 IPA と2設定の交換を確認しました。聴感、他言語、実時間動作は未評価です。

## en

Use a fresh directory. A uses `--phrase-v3`. B adds `--vowel-arrival` to approach the opening pitch of a linear curve from an uncurved preceding vowel, up to one octave. Distinct IPA vowels on different syllables must meet at the note boundary where the curve begins. The written curve stays intact.

Play `ao.wav` (±300 ms) or `duet.wav` (full), RMS matched A, 0.5 s silence, B. The table shows maximum oscillator pitch steps over 72 ms through the boundary. Tests cover explicit Japanese/Spanish IPA and a two-profile swap. Listening, other languages and real-time operation remain untested.

## es

Use una carpeta nueva. A usa `--phrase-v3`. B añade `--vowel-arrival` para alcanzar el inicio de una curva lineal desde la vocal anterior sin curva, hasta una octava. Las vocales IPA distintas de sílabas diferentes deben coincidir en el límite de las notas donde empieza la curva. La curva escrita se conserva.

Escuche `ao.wav` (±300 ms) o `duet.wav` (completo), A y B con RMS igualado y 0,5 s de silencio entre ambos. La tabla muestra el salto máximo del oscilador en los 72 ms hasta el límite incluido. Se probaron IPA explícito japonés y español y el intercambio de dos perfiles. Faltan evaluación auditiva, otros idiomas y tiempo real.

## zh

使用新目录。A 使用 `--phrase-v3`，B 加上 `--vowel-arrival`。不同音节的两个不同 IPA 元音在音符边界相接，前音没有曲线且后音的线性曲线从边界开始时，前音末尾向曲线起点滑动，最多一个八度。原曲线保持不变。

试听 `ao.wav`（前后各 300 ms）或 `duet.wav`（全段）。A、B 的 RMS 已匹配，中间静音 0.5 秒。表中为边界前 72 ms 至边界处振荡器的最大音高步长。已验证日语和西班牙语混合的显式 IPA 以及两个声线配置互换。尚未验证听感、其他语言或实时运行。
