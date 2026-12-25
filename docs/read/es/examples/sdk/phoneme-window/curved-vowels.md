# --curved-vowel-level · offline-singing/0.2

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/curved-vowels.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/curved-vowels.md) [![Español](../../../../../images/nav/lang-es.svg)](curved-vowels.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/curved-vowels.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/curved-vowels.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/phoneme-window/check_curved_vowels.py) · [--curved-vowel-core](curved-core.md) · [Node](../../../../../../examples/sdk/phoneme-window/read_curved_vowels.mjs) · [--tuned-vowel-level](tuned-vowels.md)

Machine-assisted translations · 機械翻訳補助 · Traducción asistida · 机器辅助翻译

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -B examples/sdk/phoneme-window/check_curved_vowels.py build/curved-demo
node examples/sdk/phoneme-window/read_curved_vowels.mjs build/curved-demo
```

`continuous.py --glottal --vowel-blend --short-vowels --vowel-level --tuned-vowel-level --curved-vowel-level`

Windows x64 · CPython 3.12.14 · Node 24.19.0 · mono s16le · 48 kHz
`phrase.ostf` · いえおあい · MIDI 76 ±50 cents · [23040, 49632)
`dry-matched.wav` → `wet-matched.wav` · RMS 2200

| IPA | frame | max deviation · dB |
|---|---:|---:|
| i → e | 26112 | 1.27 → 0.77 |
| e → o | 29184 | 0.64 → 0.47 |
| o → a | 31552 | 1.63 → 1.06 |
| a → i | 34752 | 1.49 → 0.84 |

48 ms · MIDI 76 · a → i · 2.00 → 1.78 dB · RMS 2200

`short-dry-matched.wav` → `short-wet-matched.wav`

## en

Enable with --tuned-vowel-level. Linear bends starting at note onset can now receive peak attenuation and up to 1.5 dB of dip support on the outgoing vowel. Only the onset of the next curve is consulted. Multi-point steps on the outgoing note and late curve starts bypass correction. Use a separate curvedvowellevel cache. The table uses raw 10 ms RMS windows every millisecond in the last 30 ms before each change, measuring distance from the line through the first and last levels in dB. Across 72 transitions, 41 improved and 31 stayed equal. The largest change in the 16 ms autocorrelation pitch estimate centered 15 ms before each changed boundary was 0.425 cents or less. All 18 resumes matched. Node reconstructed 40 phone windows across four runs, including a 125 → 60 BPM change at frame 29952. A late edit matched full synthesis. Synthetic audio only. No listening, DAW or realtime evaluation.

## ja

--tuned-vowel-level と併用します。音符の先頭から始まる直線補間のピッチカーブに対して、直前の母音の音量の山を抑え、落ち込みを最大1.5 dB補います。次の音符のカーブは開始位置だけを参照します。直前の音符に複数点の階段状カーブがある場合や、カーブが途中から始まる場合は補正しません。curvedvowellevel のキャッシュは分けます。表は音量調整前の各境界手前30 msを対象に、10 ms窓のRMSを1 ms刻みで測り、両端をdBで結ぶ直線からの最大偏差を比較しました。72か所中41か所で減少し、31か所は同じでした。変化した境界の15 ms前を中心とする16 msの自己相関による推定音程差は最大0.425セント以内です。途中再開18件が一致しました。独立したNode受信例で、29952フレーム目の125 → 60 BPMの変更を含む4回分の音素区間40件を再計算しました。終盤の編集後も全体合成と一致しました。合成例のみで試聴、実DAW、実時間動作は未検証です。

## es

Use --tuned-vowel-level junto con esta opción. En curvas lineales desde el inicio de la nota se atenúan picos y se compensan caídas hasta 1,5 dB en la vocal saliente. Solo se consulta el inicio de la curva siguiente. Se excluyen curvas tardías y escalones múltiples en la nota saliente. Separe la caché curvedvowellevel. En los 30 ms anteriores a cada unión se midió el RMS del PCM original en ventanas de 10 ms cada milisegundo. La desviación máxima respecto a la recta entre extremos en dB disminuyó en 41 de 72 uniones y no cambió en 31. El cambio de tono estimado por autocorrelación de 16 ms centrada 15 ms antes de las uniones modificadas no superó 0,425 cents. Coincidieron los 18 reinicios. Node reconstruyó 40 intervalos en cuatro ejecuciones, incluido el cambio de 125 a 60 BPM en la muestra 29952. La edición final coincidió con la síntesis completa. Sin escucha, DAW ni tiempo real.

## zh

与 --tuned-vowel-level 一起使用。对于从音符起点开始的线性音高曲线，可衰减前一元音的峰值并补偿最多1.5分贝的下陷。下一条曲线只检查起点。延迟起始或前一音符采用多点阶梯曲线时跳过处理。单独保存 curvedvowellevel 缓存。表中在边界前30毫秒内每毫秒用10毫秒窗口测量原始PCM的RMS，比较相对首尾分贝连线的最大偏差。72处中41处减小，31处不变。在有变化的边界前15毫秒处用16毫秒窗口进行自相关估计，音高差不超过0.425音分。18次恢复均一致。Node独立重建四次运行中的40个音素区间，包括第29952帧从125到60 BPM的变化。末尾编辑后与全量合成一致。仅测合成示例，未验证听感、实际DAW或实时处理。
