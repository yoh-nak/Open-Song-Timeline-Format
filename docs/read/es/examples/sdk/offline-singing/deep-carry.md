# OSTF 6.0.0 · offline-singing/0.2 · F4 → C5 · ひゅう

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/deep-carry.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/deep-carry.md) [![Español](../../../../../images/nav/lang-es.svg)](deep-carry.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/deep-carry.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/deep-carry.md)

[Español](#es)


[E5の倍音 / Harmonics at E5 / Armónicos en E5 / E5 的谐波](carry-focus.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Source phrase](blind-phrase.md) · [Previous comparison](upper-carry.md) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_deep_carry.py) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_deep_carry.py high-demo
```

```text
high.ostf · 48 kHz · origin 24000
frame     39696        42000                 45600
          F4 ─ 48 ms ↗ C5 ────── 75 ms ───── /t/
render probe           C5 ─ 180 ms ─┬─ 120 ms ─┤
                                   gain = 0 dB

extended-ab.wav · compact-ab.wav · extended-duet-ab.wav · compact-duet-ab.wav
A 0–4.36 s   | 0.50 s |   B 4.86–9.22 s
A = --upper-carry · B = A + --deep-carry
```

| F4 → C5 | RMS range · dB · A → B | H2–8 / H1 · dB · A → B | max Δ cents · raw / normalized | 300 ms probe · max Δ dB / 20 ms |
|---|---:|---:|---:|---:|
| extended · /ɯ/ | 7.93 → 2.38 | 3.2869 → 3.2870 | 21.53 / 0.299 | 0.96 |
| compact · /u/ | 5.59 → 2.64 | 7.0047 → 7.0047 | 14.91 / 0.217 | 0.93 |

<a id="ja"></a>
## 日本語

新しい high-demo に全長の RMS を揃えた比較音源を作ります。「ひゅう」の到達音は A の 0.375 秒、B の 5.235 秒からです。主旋律で「う」の響き、二声で「と」の前に声が弱くなりすぎないかを聴き比べます。元の試聴用スコアから主旋律の4音目だけを C5 に変更しました。

--carry-vowel と --upper-carry に --deep-carry を加えると、狭母音の第1フォルマント付近から上がる際に3周期ずつのエネルギーを比べます。低下が 4 dB を超える場合に補正を最大 8.5 dB まで広げ、最長 180 ms で戻します。再開用の状態は +upper-carry/2 です。キャッシュは再生成します。

表は音量合わせ前の主旋律です。境界の前 60 ms から後 30 ms まで 5 ms ごとの3周期ハン窓で RMS の振れ幅を、到達後 10～50 ms で倍音比を測りました。10 ms ごとの推定音程差は生波形と 5 ms の移動窓で音量を正規化した波形を併記しています。ゼロ交差は一致しました。右端は合成器単体で 300 ms 伸ばしたときの最初の 180 ms の測定です。

各15組のうち計7組で振れ幅が縮まり、23組は PCM が同一でした。A4 → E5 は補正対象から外れ、7.23 / 8.05 dB の振れが残ります。手入力 IPA の試験で、自然さは未試聴です。

<a id="en"></a>
## English

Use a new high-demo folder. Compare the vowel at 0.375 and 5.235 s in the RMS-matched leads and duets. Only the fourth lead note changes to C5 in this score. For marked close vowels rising away from the first resonance, --deep-carry extends --upper-carry when the three-cycle level loss exceeds 4 dB. Total support is capped at 8.5 dB and fades within 180 ms. Rebuild caches for +upper-carry/2.

Unscaled leads. Three-cycle Hann RMS every 5 ms from −60 to +30 ms, harmonic power at +10…50 ms. Pitch differences every 10 ms use raw and 5 ms level-normalized audio. Zero crossings matched. The last column covers the first 180 ms of a separate 300 ms renderer probe. Seven ranges shrank and 23 waveforms matched. A4 → E5 remains outside this correction at 7.23 / 8.05 dB. Manual IPA, listening pending.

<a id="es"></a>
## Español

Use una carpeta high-demo nueva. Compare la vocal a los 0,375 y 5,235 s con RMS igualado. Solo la cuarta nota principal cambia a C5. Si el nivel medido durante tres ciclos cae más de 4 dB al alejarse de la primera resonancia de una vocal cerrada marcada, --deep-carry amplía --upper-carry hasta 8,5 dB. La compensación termina en un máximo de 180 ms. Regenere la caché para +upper-carry/2.

Melodías sin ajustar. RMS con ventanas Hann de tres ciclos cada 5 ms de −60 a +30 ms y potencia armónica de +10 a +50 ms. Diferencias de tono cada 10 ms antes y después de normalizar el nivel en ventanas de 5 ms. Los cruces por cero coinciden. Última columna, primeros 180 ms de una prueba independiente de 300 ms. Siete rangos disminuyeron y 23 formas de onda coinciden. A4 → E5 queda fuera de la corrección con 7,23 / 8,05 dB. IPA manual, escucha pendiente.

<a id="zh"></a>
## 简体中文

使用新目录 high-demo。在整体 RMS 匹配的主唱和二重唱中对比 0.375 秒和 5.235 秒处的元音。仅将主唱第四个音改为 C5。指定的闭元音上行离开第一共振峰时，若三周期测得的降幅超过 4 dB，--deep-carry 将 --upper-carry 的总补偿上限提高至 8.5 dB，最长 180 毫秒内恢复。请为 +upper-carry/2 重新生成缓存。

表格使用匹配音量前的主唱。边界前 60 至后 30 毫秒每 5 毫秒测三周期 Hann 窗 RMS，后 10～50 毫秒测谐波功率。每 10 毫秒的音高差并列显示原始值和 5 毫秒滑窗音量归一化后的值。过零位置一致。末列为单独延长至 300 毫秒时前 180 毫秒的结果。七组波动减小，23 组波形一致。A4 → E5 不在补偿范围内，仍有 7.23 / 8.05 dB 波动。手工 IPA，尚未试听。
