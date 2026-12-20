# OSTF 6.0.0 · offline-singing/0.2 · ひゅ / か / た / tu

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/settle-entry.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/settle-entry.md) [![Español](../../../../../images/nav/lang-es.svg)](settle-entry.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/settle-entry.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/settle-entry.md)

[Español](#es)


[短い母音の出だし / Short vowel attacks / Ataques breves / 短元音起音](brief-entry.md)

[「ひゅ」の立ち上がり / Palatal onset / Ataque palatal / 腭音后的起音](palatal-rise.md)

[「ひゅう」の長母音 / Sustained vowels / Vocales sostenidas / 长元音](wind-sustain.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Wind song](wind-song.md) · [Comparison](../../../../../../examples/sdk/offline-singing/check_settle_entry.py) · [Host](../../../../../../examples/sdk/offline-singing/wind_song.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_settle_entry.py entry-demo
```

```text
wind.ostf · 48 kHz · 120 → 100 → 80 BPM
71520 /k/ ── 74400 /a/ ── 74784 … 75744 ── 76800 … 78240
                  0 ms      8 … 28 ms       50 … 80 ms
gain              0 dB ↘ 10 ── 20 ↗ 60 ms ────── 0 dB
duet-ab.wav · extended-ab.wav · compact-wide-ab.wav
A 0–4.41 s  | 0.50 s |  B 4.91–9.32 s
B = A + --settle-entry
```

| RMS (8–28 ms) − RMS (50–80 ms) · dB | extended · A → B | compact-wide · A → B |
|---|---:|---:|
| ひゅ ① /ɯ/ | 3.29 → 1.40 | 2.53 → 1.27 |
| ひゅ ② /ɯ/ | 1.40 → 1.11 | 1.99 → 1.18 |
| か /a/ | 1.64 → 1.12 | 0.74 → 0.74 |
| た /a/ | 1.84 → 1.15 | 0.82 → 0.82 |
| tu /y/ | 0.23 → 0.23 | 1.16 → 1.13 |

<a id="ja"></a>
## 日本語

新規フォルダー entry-demo に、全長の RMS を揃えた二声と各声部の比較音源を出力します。「ひゅ」の母音だけが飛び出さないか、「か」の子音が聞き取れるかを聴き比べます。表は音量合わせ前の各声部です。

風の歌では --air-level と併用します。子音の息が残り、母音の冒頭が後続部分より 1 dB を超えて強い場合、最初の 60 ms 内で最大 2.25 dB 抑えます。100 ms 以下の母音とピッチカーブ指定音は除外します。先読みは 3840 フレーム増えます。旧キャッシュは再生成します。

両声部の /ka/ を合成器単体で MIDI 55、60、65、67、69、72、76、79 の各音高で検査します。100 ms の母音では PCM が一致し、240 ms では補正範囲を確認しました。スコアでは /k/ と /a/ からの再開、主旋律の半音変更後の差分ミックスが全体合成と一致しました。手入力 IPA による試験で、聴感は未評価です。

<a id="en"></a>
## English

Use a new entry-demo folder. Compare the first ひゅ and the clarity of /k/ in the duet and solo pairs, matched by whole-file RMS. The table uses unscaled stems. With --air-level, residual air and an excess above 1 dB trigger up to 2.25 dB of attenuation within 60 ms. Curved notes and vowels up to 100 ms are excluded. Rebuild caches for 3840 extra frames of lookahead.

Direct /ka/ probes at the eight MIDI pitches above checked unchanged 100 ms vowels and bounded changes at 240 ms for both voices. Restarts at /k/ and /a/ and the incremental mix after a semitone edit matched full renders. Hand-authored IPA. Listening pending.

<a id="es"></a>
## Español

Use una carpeta entry-demo nueva. Compare la primera ひゅ y la claridad de /k/ en el dúo y las voces aisladas con RMS global igualado. La tabla usa pistas sin ajustar. Con --air-level, si queda aire y el exceso supera 1 dB, la reducción alcanza 2,25 dB en los primeros 60 ms. Se excluyen las notas con curva de tono y las vocales de hasta 100 ms. Regenere la caché por los 3840 cuadros adicionales de anticipación.

En ambas voces se probó /ka/ en las ocho alturas MIDI indicadas. Las vocales de 100 ms quedaron intactas y los cambios a 240 ms se limitaron al inicio. La reanudación en /k/ y /a/ y la mezcla parcial tras cambiar un semitono coincidieron con la síntesis completa. IPA manual. Escucha pendiente.

<a id="zh"></a>
## 简体中文

使用新目录 entry-demo。对比双声部和独唱中第一个「ひゅ」的起音及 /k/ 的清晰度。各组按全段 RMS 匹配，表中使用调整前的分轨。配合 --air-level，当辅音气流延续且元音起音高出 1 dB 以上时，在前 60 毫秒内最多衰减 2.25 dB。跳过带音高曲线的音符和不超过 100 毫秒的元音。前瞻增加 3840 帧，请重新生成缓存。

两个声部均在上述八个 MIDI 音高测试 /ka/。100 毫秒的元音完全不变，240 毫秒的元音仅起音可能变化。从 /k/ 和 /a/ 恢复合成以及主旋律升高半音后的增量混音均与完整合成一致。使用手工 IPA，尚未试听。
