# OSTF 6.0.0 · offline-singing/0.2 · F4 → A4 · ひゅう

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/upper-carry.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/upper-carry.md) [![Español](../../../../../images/nav/lang-es.svg)](upper-carry.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/upper-carry.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/upper-carry.md)

[Español](#es)


[C5への上行 / Rise to C5 / Ascenso a C5 / 上行至 C5](deep-carry.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Score](blind-phrase.md) · [Comparison](../../../../../../examples/sdk/offline-singing/check_upper_carry.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Lower register](low-carry.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_upper_carry.py upper-demo
```

```text
ana.ostf · 48 kHz · clip origin 24000
frame    36000      39696             42000        44880    45600
         F4 ─────────└── 48 ms ↗ ───── A4 ────────────────── /t/
gain                 0 dB ────────── ≤2.75 dB ──↘ 0 dB
extended-ab.wav · compact-ab.wav · extended-duet-ab.wav · compact-duet-ab.wav
A 0–4.36 s  | 0.50 s |  B 4.86–9.22 s
A = blind_phrase.py revised · B = A + --upper-carry (lead)
```

| F4 → A4 | RMS range · dB · A → B | H2–8 / H1 · dB · A → B | max Δ cents · raw / normalized |
|---|---:|---:|---:|
| extended · /ɯ/ | 3.84 → 1.50 | 0.8536 → 0.8528 | 4.23 / 0.074 |
| compact · /u/ | 3.87 → 1.58 | 1.2794 → 1.2788 | 4.07 / 0.038 |

<a id="ja"></a>
## 日本語

新しい upper-demo に全長の RMS を揃えた比較音源を出力します。A の 0.375 秒、B の 5.235 秒付近で「う」が細くならないか、母音の響きが保たれるかを聴き比べます。元のブラインド試聴の条件は変えていません。

--upper-carry は --carry-vowel で指定した 48 ms の上行で、基本音が狭母音の第1フォルマント付近から離れるときの落ち込みを測ります。共鳴周波数を維持し、音量を最大 2.75 dB 補い、次の母音で最長 66 ms かけて戻します。再開用の状態に +upper-carry/1 を追加します。旧キャッシュは再生成します。

表は音量合わせ前の主旋律です。RMS は境界の前 60 ms から後 30 ms まで 5 ms 刻みの3周期ハン窓、倍音比は到達後 10～50 ms のパワー比です。10 ms 刻みの推定音程差は生波形で当初の 3 セント以内という目安を超えました。5 ms の移動窓で音量を正規化した結果を併記しました。ゼロ交差と再開時の発振位相は一致しました。

各15組の音程移行で計21組の振れ幅が縮まり、9組の PCM は同一でした。F4 → C5 は補正後も 7.93 / 5.59 dB の振れが残ります。手入力 IPA での試験で、自然さは未試聴です。

<a id="en"></a>
## English

Use a new upper-demo folder. Compare the sustained vowel around 0.375 and 5.235 s in the RMS-matched pairs. The original blind pack is unchanged. On marked 48 ms --carry-vowel rises leaving the first resonance of a close vowel, --upper-carry adds up to 2.75 dB without retuning and returns to unity within 66 ms. Rebuild caches for +upper-carry/1.

Unscaled leads. Three-cycle Hann RMS every 5 ms from −60 to +30 ms, harmonic power at +10…50 ms. Raw pitch estimates every 10 ms exceeded the initial 3-cent difference target. The table also shows differences after moving 5 ms level normalization. Zero crossings and checkpoint phases matched. Across 30 probes, 21 ranges shrank and nine waveforms were identical. F4 → C5 still spans 7.93 / 5.59 dB. Manual IPA, listening pending.

<a id="es"></a>
## Español

Use una carpeta upper-demo nueva. Compare la vocal larga a los 0,375 y 5,235 s con RMS igualado. La prueba a ciegas original se conserva. Al alejarse de la primera resonancia de una vocal cerrada durante un ascenso marcado de 48 ms, --upper-carry con --carry-vowel compensa hasta 2,75 dB sin modificar las resonancias y vuelve al nivel original en 66 ms como máximo. Regenere la caché para +upper-carry/1.

Melodías sin ajustar. RMS con ventanas Hann de tres ciclos cada 5 ms de −60 a +30 ms y potencia armónica de +10 a +50 ms. Las diferencias de tono estimadas cada 10 ms superaron el objetivo inicial de 3 cents. También se muestran tras normalizar el nivel con ventanas móviles de 5 ms. Coincidieron los cruces por cero y la fase al reanudar. De 30 pruebas, 21 redujeron el rango y nueve conservaron el PCM. F4 → C5 aún presenta 7,93 / 5,59 dB. IPA manual, escucha pendiente.

<a id="zh"></a>
## 简体中文

使用新目录 upper-demo。在整体 RMS 匹配的音频中对比 0.375 和 5.235 秒处的延音。原盲听条件不变。对于 --carry-vowel 指定的 48 毫秒上行，基频离开闭元音第一共振峰时，--upper-carry 在不改变共振频率的情况下最多补偿 2.75 dB，最长 66 毫秒内恢复。请为 +upper-carry/1 重新生成缓存。

表格使用匹配音量前的主唱。边界前 60 至后 30 毫秒每 5 毫秒测量三周期 Hann 窗 RMS，后 10～50 毫秒测谐波功率。原波形每 10 毫秒估算的音高差超过最初的 3 音分目标，表中并列给出 5 毫秒滑窗归一化后的结果。过零位置与恢复时的振荡相位一致。30 组中 21 组波动减小，9 组 PCM 相同。F4 → C5 仍有 7.93 / 5.59 dB 波动。手工 IPA，尚未试听。
