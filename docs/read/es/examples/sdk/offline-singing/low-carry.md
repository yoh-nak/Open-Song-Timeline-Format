# OSTF 6.0.0 · offline-singing/0.2 · ひゅう · F3 → A3 / G3 → A3

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/low-carry.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/low-carry.md) [![Español](../../../../../images/nav/lang-es.svg)](low-carry.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/low-carry.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/low-carry.md)

[Español](#es)


[高い長母音 / Upper sustains / Vocales agudas sostenidas / 高音延音](upper-carry.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Wind song](wind-sustain.md) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Comparison](../../../../../../examples/sdk/offline-singing/check_low_carry.py) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_low_carry.py low-demo
```

```text
wind.ostf · 48 kHz · compact-wide
                −48 ms      −26 ms     0 ms        +37.5 ms
pitch              └────────────────── A3 ────────────────
gain                          0 dB ↗   ≤1.25 dB   ↘ 0 dB
frame 1                      28752     30000        31800
frame 2                      40752     42000        43800
low-demo/duet-ab.wav · low-demo/lower-ab.wav
A 0–4.41 s  | 0.50 s |  B 4.91–9.32 s
A = --carry-vowel pairs · B = A + --low-carry
```

| Join | RMS range · dB · A → B | Max pitch difference · cents | H3–12 / H1–2 · dB · A → B |
|---|---:|---:|---:|
| F3 → A3 | 1.56 → 0.67 | 1.98 | −10.5430 → −10.5415 |
| G3 → A3 | 1.13 → 0.68 | 0.71 | −10.7073 → −10.7077 |

<a id="ja"></a>
## 日本語

新規フォルダー low-demo に全長の RMS を合わせた二声と下声の比較音源を出力します。最初の2回の「ひゅう」で、音が上がるときに下声が細くならないか聴き比べます。風の歌の --sustain では下声で有効です。

--low-carry は --carry-vowel で指定した 48 ms の移行の両端で各3周期のエネルギーを比較し、低音での落ち込みを最大 1.25 dB 補います。次の母音の半分または 40 ms の短い方で元に戻します。再開用の状態にゲインを保存します。旧キャッシュは再生成してください。

表は音量合わせ前の下声です。境界の前 60 ms から後 30 ms まで、3周期のハン窓で 5 ms ごとに測った RMS の最大差、10 ms ごとの推定音程の補正前後差、到達後 5 ms から4周期の倍音のパワー比を示します。合成器単体の12組では2組の振れ幅が縮まり、残り10組は PCM が一致しました。手入力 IPA での測定で、聴感は未評価です。

<a id="en"></a>
## English

Use a new low-demo folder. Listen for a thinning lower voice on both rises in the RMS-matched solo and duet pairs. Wind --sustain enables --low-carry on the lower part. It compares three cycles at either end of marked 48 ms glides and lifts low-register dips by up to 1.25 dB. Gain returns to unity within half the next vowel or 40 ms, whichever is shorter. Rebuild caches for the new checkpoint gain.

Unscaled lower stem, −60 to +30 ms. RMS range uses three-cycle Hann windows every 5 ms. Pitch differences compare estimates every 10 ms. Harmonic power ratios use four cycles starting 5 ms after arrival. Two of twelve renderer probes reduced the range, ten had identical PCM. Manual IPA, listening pending.

<a id="es"></a>
## Español

Use una carpeta low-demo nueva. Escuche si la voz grave pierde fuerza en ambas subidas del dúo y del solo con RMS igualado. En Wind, --sustain activa --low-carry en la voz grave. Compara tres ciclos en cada extremo del enlace marcado de 48 ms y compensa hasta 1,25 dB. Vuelve a la ganancia original en media vocal o 40 ms, lo que sea menor. Regenere la caché para guardar la ganancia al reanudar.

La tabla usa la voz grave sin ajustar de −60 a +30 ms. Se midió el rango RMS con ventanas Hann de tres ciclos cada 5 ms y la diferencia de tono cada 10 ms. La relación de potencia armónica usa cuatro ciclos a partir de 5 ms tras la llegada. Dos de doce pruebas redujeron el rango y diez conservaron el PCM. IPA manual, escucha pendiente.

<a id="zh"></a>
## 简体中文

使用新目录 low-demo。在整体 RMS 匹配的双声部和独唱中，听辨两次上行时低声部是否变弱。Wind 的 --sustain 为低声部启用 --low-carry。比较指定的 48 毫秒过渡两端各三个周期的能量，最多补偿 1.25 dB。在下一元音时长的一半或 40 毫秒内恢复原增益，取较短者。请重新生成缓存以保存恢复合成所需的增益。

表格使用匹配音量前的低声部。从边界前 60 到后 30 毫秒，每 5 毫秒用三周期 Hann 窗测量 RMS，每 10 毫秒比较估计音高。谐波功率比取到达后 5 毫秒开始的四个周期。十二组测试中两组波动减小，十组 PCM 完全一致。手工 IPA，尚未试听。
