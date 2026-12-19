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

## /e/ → /o/ ↑

[Short rises / 短い上行 / Ascensos breves / 短上行](check_rising_curves.py) · `-vowelarrival2/1`

```powershell
py -3 examples/sdk/offline-singing/check_rising_curves.py rising-curves
```

| /e/ → /o/ · +718 ¢ | A → B (max ¢/sample) |
|---|---:|
| 40 ms | 2.2437 → 1.6828 |
| 50 ms | 2.2437 → 1.3462 |
| 62.5 ms | 2.1540 → 1.0770 |

**JA** 上行時は短い方の母音の最後の3分の1まで滑音を延ばせます。30〜40 msで徐々に適用します。上のコマンドは同じ環境変数で新しいフォルダーに出力します。ここでの A は旧版の滑音長を再現し、B は新版です。例は `extended-7.wav`。3・7半音、始点±18セントの24例で最大変化が約25〜50%縮小し、100 msの8例は同一でした。境界±25 msを2.5 ms刻みで測った20 ms RMSの最低値と両端の小さい方との差は最大1.4443 dBから1.4547 dBへ増加しました。音量と聴感は改善を確認できていません。

**EN** Rising slides can use the final third of the shorter vowel, phased in across 30–40 ms. Use the same environment and a fresh folder. Here A reconstructs the old duration and B uses the new one, e.g. `extended-7.wav`. Across 24 rises of 3 or 7 semitones with ±18 cent offsets, peak steps fell by about 25–50%. Eight 100 ms controls were identical. The worst 20 ms RMS dip below the quieter endpoint grew from 1.4443 to 1.4547 dB (±25 ms, 2.5 ms spacing). Level and perceptual improvement remain unproven.

**ES** El ascenso puede ocupar el último tercio de la vocal más corta, con aplicación gradual entre 30 y 40 ms. Use el mismo entorno y una carpeta nueva. Aquí A reproduce la duración anterior y B usa la nueva. En 24 ascensos de 3 o 7 semitonos con ±18 cents, el salto máximo bajó un 25–50% aproximadamente. Ocho controles de 100 ms fueron idénticos. La caída máxima de RMS de 20 ms respecto al extremo más bajo aumentó de 1,4443 a 1,4547 dB (±25 ms cada 2,5 ms). No se ha demostrado una mejora de nivel ni de percepción.

**ZH** 上行滑音可使用较短元音的最后三分之一，在 30–40 ms 之间逐渐启用。沿用相同环境，使用新文件夹。此处 A 重现旧时长，B 使用新时长。24 个上行 3 或 7 个半音、起点偏移 ±18 音分的样例中，最大步长约减少 25–50%。8 个 100 ms 对照完全一致。在边界前后 25 ms 每隔 2.5 ms 测量 20 ms RMS，相对两端较低值的最大下降从 1.4443 增至 1.4547 dB。音量及听感改善尚未证实。

## /o/ → /i/ · -vowelarrival3/1

[測定例 · Measurement · Medición · 测量](check_curved_o.py)

```powershell
py -3 examples/sdk/offline-singing/check_curved_o.py curved-o
```

| lower · +682 ¢ | 40 ms dip A → B (dB) | 50 ms dip A → B (dB) |
|---|---:|---:|
| extended | 1.4547 → 0.8532 | 0.3001 → 0.0694 |
| compact | 0.4339 → 0.1489 | 0.0517 → 0.0155 |

**JA** 上の環境変数を使い、新しい出力先を指定します。ノート頭から線形カーブがある短い「お」が「い」へ続き、後半が前半より0.5 dBを超えて強い場合に、前半だけを最大1 dB補います。適用範囲は30 ms超60 ms未満です。上表は直前の試験と同じ20 ms RMSで測った下声の落ち込みです。24例中4例で縮小、20例で同値。うち18例はPCMも同一でした。`extended-lower.wav` は下声、`extended-mix.wav` は二重唱で、補正なし、0.5秒の無音、補正ありの順です。聴感は未評価です。

**EN** Use the environment above and a fresh directory. For /o/ with an initial linear pitch curve before /i/, gates longer than 30 ms and shorter than 60 ms can receive up to 1 dB in the first half when the second half is over 0.5 dB louder. The same 20 ms RMS dip decreased in four cases and stayed equal in 20, including 18 identical PCM controls. Play `extended-lower.wav` or `extended-mix.wav` for matched bypass and correction with a 0.5 s gap. Listening pending.

**ES** Use el entorno anterior y una carpeta nueva. Para /o/ con curva lineal inicial antes de /i/, entre 30 y 60 ms, se refuerza la primera mitad hasta 1 dB si la segunda supera a la primera en más de 0,5 dB. La caída de RMS de 20 ms disminuyó en cuatro casos y se mantuvo en 20, con 18 PCM idénticos. En `extended-lower.wav` y `extended-mix.wav` se oye primero la versión sin ajuste y tras 0,5 s la corregida. Evaluación auditiva pendiente.

**ZH** 沿用上述环境并使用新目录。当 /i/ 前的 /o/ 从音符起点带有线性曲线，时长大于 30 ms 且小于 60 ms，后半段比前半段强 0.5 dB 以上时，前半段最多提升 1 dB。20 ms RMS 下降量在 4 例中减小，20 例不变，其中 18 例 PCM 完全一致。`extended-lower.wav` 和 `extended-mix.wav` 依次播放未补偿版、0.5 秒静音、补偿版。听感尚未评估。

## --curved-oi-level

[再現例 · Example · Ejemplo · 示例](check_oi_handoff.py)

```powershell
py -3 examples/sdk/offline-singing/check_oi_handoff.py oi-handoff
```

| /o i a/ · MIDI 71 · 40 ms | /i/ center (dBFS) | dip (dB) |
|---|---:|---:|
| extended | −20.677 → −16.223 | 7.044 → 2.068 |
| compact | −17.545 → −14.531 | 4.410 → 0.211 |

**JA** 同じMIDI音高で短い「お」から「い」へ移るとき、基本周波数が「い」の第1フォルマントを超え、「お」の後半が弱まった場合に最大5 dB補います。`--phrase-v3 --vowel-arrival` に追加する任意設定です。再開状態に補正量を保存し、従来のキャッシュと区別します。上表の落ち込みは「お」「あ」の各開始10 ms後の小さい方と「い」の最小値との差です。15 msのHann窓で2.5 msごとに測定しました。上声12例のうち7例で縮小し、下声12例はPCM不変です。`extended-upper.wav` と `extended-mix.wav` は補正前、0.5秒の無音、補正後の順です。聴感は未評価です。

**EN** Add this option to `--phrase-v3 --vowel-arrival` for a short curved /o/ into /i/ at equal MIDI pitch. Above the first /i/ formant, a measured /o/ decline can trigger up to 5 dB of support. The new checkpoint suffix `+oilevel/1` stores the gain separately from old caches. Dip compares the quieter level 10 ms into /o/ and /a/ with the minimum in /i/ (15 ms Hann, 2.5 ms hop). Seven of 12 upper dips decreased. All 12 lower stems stayed identical. Play `extended-upper.wav` or `extended-mix.wav` for matched bypass and correction separated by 0.5 s. Listening pending.

**ES** Añada esta opción a `--phrase-v3 --vowel-arrival` para /o/ breve con curva seguida de /i/ a la misma altura MIDI. Por encima del primer formante de /i/, una caída en /o/ permite hasta 5 dB de refuerzo. El estado `+oilevel/1` guarda la ganancia. La caída compara el menor nivel a 10 ms del inicio de /o/ y /a/ con el mínimo de /i/ (Hann de 15 ms cada 2,5 ms). Disminuyó en 7 de 12 voces superiores. Las 12 inferiores permanecieron idénticas. Los WAV reproducen primero la versión sin ajuste y tras 0,5 s la corregida. Escucha pendiente.

**ZH** 在 `--phrase-v3 --vowel-arrival` 后添加此选项。带曲线的短 /o/ 接同一 MIDI 音高的 /i/ 时，若基频高于 /i/ 的第一共振峰且 /o/ 音量下降，可提升最多 5 dB。状态 `+oilevel/1` 保存增益。以 /o/、/a/ 起点后 10 ms 的较低电平和 /i/ 最低电平之差衡量下降量（15 ms Hann 窗，步长 2.5 ms）。12 个高声部中 7 个改善，12 个低声部 PCM 不变。WAV 先播放未补偿版，静音 0.5 秒后播放补偿版。尚未进行听感评估。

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
