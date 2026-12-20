# OSTF 6.0.0 · offline-singing/0.2 · A4 → E5 · ひゅう

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/carry-focus.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/carry-focus.md) [![Español](../../../../../images/nav/lang-es.svg)](carry-focus.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/carry-focus.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/carry-focus.md)

[Español](#es)


[高音からの下行 / Falling sustains / Descenso sostenido / 高音下行](falling-carry.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Phrase](blind-phrase.md) · [Gain](deep-carry.md) · [Resonance](carry-resonance.md) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_carry_focus.py) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_carry_focus.py focus-demo
```

```text
rise.ostf · 48 kHz · position 42000 · E5 ≈ 659 Hz · H2 ≈ 1319 Hz
extended       /ɯ/  F2 1300 Hz    ── H2 ≈ F2
compact-wide   /ɯ/  F2 1404 Hz    ── H2 < F2
compact        /u/  F2  929 Hz    ── H2 > F2

*-lead-abc.wav · *-duet-abc.wav
A 0–4.36 s   | 0.50 s |   B 4.86–9.22 s   | 0.50 s |   C 9.72–14.08 s
A   --upper-carry --deep-carry
B   A + --carry-resonance --carry-detail --carry-balance
C   B + --carry-focus
```

| A → B → C | RMS range · dB | H2 / H1 · dB | H2–8 / H1 · dB |
|---|---:|---:|---:|
| extended · /ɯ/ | 7.23 → 2.67 → 1.57 | 21.11 → 5.52 → −0.78 | 21.22 → 5.65 → −0.61 |
| compact · /u/ | 8.05 → 0.87 → 0.87 | −6.79 → −13.81 → −13.81 | −0.98 → −7.97 → −7.97 |
| compact-wide · /ɯ/ | 7.55 → 2.18 → 1.33 | 18.12 → 2.81 → −1.40 | 18.78 → 3.50 → −0.60 |

<a id="ja"></a>
## 日本語

新規フォルダー focus-demo に主旋律と二声の比較音源を作ります。全長の RMS を揃えています。extended-lead-abc.wav の 0.375 秒、5.235 秒、10.095 秒付近で、声が細くならないか、音が1オクターブ高く聞こえないかを比較します。B と C の差が今回の調整です。compact の B と C は同じ波形です。

--carry-focus は --carry-detail と併用します。長母音の第2倍音 H2 が第2フォルマント F2 に近づくとき、上の倍音への追加ゲインを最大 78% 減らします。H2 が F2 を 160 Hz 以上越えて着地する場合は適用しません。先読みと再開用の状態形式は変わりません。旧キャッシュは再生成します。

表は音量合わせ前の主旋律です。到達前 60 ms から後 30 ms まで 5 ms ごとに3周期のハン窓で RMS を測り、最大値と最小値の差を示しました。到達後 10～50 ms の基本音 H1 に対する倍音のパワー比も示します。MIDI 71～80 の3シンガー計30条件では、B で H2 が H1 より強い7条件すべてで C の H2 が H1 を下回りました。聴感上の音程と自然さは未評価です。

<a id="en"></a>
## English

Use a new focus-demo folder. In extended-lead-abc.wav compare the vowel near 0.375, 5.235 and 10.095 s for thinning or an apparent octave jump. Whole-file RMS is matched. B to C isolates this change. The compact control has identical B and C audio.

With --carry-detail, --carry-focus reduces the added upper-band gain by up to 78% near the second resonance F2. It skips arrivals with H2 at least 160 Hz above F2. Rebuild caches. Lookahead and state format are unchanged.

Unscaled leads. Three-cycle Hann RMS range every 5 ms from −60 to +30 ms, harmonic power relative to H1 at +10…50 ms. Across three profiles and MIDI 71–80, all seven cases with H2 above H1 in B fell below H1 in C. Perceived pitch and naturalness await listening.

<a id="es"></a>
## Español

Use una carpeta focus-demo nueva. En extended-lead-abc.wav compare la vocal en 0,375, 5,235 y 10,095 s. Escuche si pierde fuerza o parece saltar una octava. Se iguala el RMS global. B y C aíslan el cambio y son idénticas para compact.

Con --carry-detail, --carry-focus reduce hasta un 78 % la ganancia adicional de los armónicos superiores cerca de la segunda resonancia F2. Se omite si H2 llega al menos 160 Hz por encima de F2. Regenere la caché. No cambian la anticipación ni el formato del estado.

Melodías sin ajustar. Rango RMS con ventanas Hann de tres ciclos cada 5 ms de −60 a +30 ms, potencia armónica respecto a H1 de +10 a +50 ms. En tres perfiles y MIDI 71–80, en los siete casos con H2 por encima de H1 en B, H2 quedó por debajo de H1 en C. Falta evaluar de oído el tono y la naturalidad.

<a id="zh"></a>
## 简体中文

使用新目录 focus-demo。请对比 extended-lead-abc.wav 中 0.375、5.235 和 10.095 秒附近的元音是否变弱或听起来高了八度。各段按整体 RMS 匹配。B 与 C 仅相差本次调整，compact 的 B 和 C 波形相同。

配合 --carry-detail，--carry-focus 在第二谐波 H2 接近第二共振峰 F2 时，将高次谐波的额外增益最多降低 78%。当目标音的 H2 高出 F2 至少 160 Hz 时跳过。请重新生成缓存。前瞻和恢复状态格式不变。

表格使用音量匹配前的主唱。边界前 60 至后 30 毫秒每 5 毫秒用三周期 Hann 窗测量 RMS 极差，后 10～50 毫秒测量相对基频 H1 的谐波功率。三种歌手在 MIDI 71～80 的 30 组测试中，B 中 H2 强于 H1 的七组在 C 中均降至 H1 以下。尚未试听评估音高和自然度。
