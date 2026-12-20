# Offline singing 0.2 · F4 ↔ C5 · OSTF 6.0.0

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/carry-resonance.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/carry-resonance.md) [![Español](../../../../../images/nav/lang-es.svg)](carry-resonance.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/carry-resonance.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/carry-resonance.md)

[Español](#es)


[E5の倍音 / Harmonics at E5 / Armónicos en E5 / E5 的谐波](carry-focus.md)

[高い長母音 / Upper sustains / Vocales agudas sostenidas / 高音延音](upper-carry.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Test and host](../../../../../../examples/sdk/offline-singing/check_carry_resonance.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Long vowels](long-vowel.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_carry_resonance.py high-demo
```

```text
high-wind.ostf     ひゅ     う        ひゅ     う
MIDI               65  →  72        72  →  65
48 kHz                    30000           42000
A   --glottal --legato --carry-vowel lead.n0.p1 lead.n1.p0 --carry-vowel lead.n2.p1 lead.n3.p0
B   A + --carry-resonance
```

| RMS range (dB) | F4 → C5 · A | B | C5 → F4 · A | B |
|---|---:|---:|---:|---:|
| extended · ɯ | 10.15 | 1.90 | 7.43 | 1.20 |
| compact · u | 8.50 | 1.78 | 5.83 | 1.87 |
| compact-wide · ɯ | 8.52 | 1.87 | 6.37 | 1.69 |

<a id="ja"></a>
## 日本語

「風の歌」の主旋律で「ひゅう」を上行と下行に変えました。extended-ab.wav は主旋律、duet-ab.wav は二声です。全長の実効値をそろえて A、B の順に収録しました。B では指定した長音で基本周波数が第1フォルマントを35 Hz超えて上がると、共鳴位置も上げます。発音の違いを聴くには compact-ab.wav と compact-wide-ab.wav を比較します。

表は音符境界の60 ms前から18 ms後まで6 msごとに始まる12 ms窓の実効値の最大と最小の差です。別に3設定で各13音程を直接合成し、28条件で変動幅が縮小、11条件でPCMが同一でした。2音目からの再開と、2回目の「う」の編集後の差分ミックスは全合成に一致しました。冒頭の「う」を編集すると先読みが曲頭に届き全合成になります。母音の聞き分け、自然さ、リアルタイム動作は未評価です。

<a id="en"></a>
## English

The lead in Wind Song sings ひゅう up and down. extended-ab.wav isolates the lead and duet-ab.wav includes both voices. Each plays A then B with full-take RMS matched. On marked carries B raises the first formant when the fundamental exceeds it by more than 35 Hz. Compare compact-ab.wav and compact-wide-ab.wav for the two pronunciations.

The table reports the maximum minus minimum RMS level in 12 ms windows starting every 6 ms from −60 to +18 ms around each boundary. Direct synthesis of 13 intervals per profile reduced the range in 28 cases and left 11 PCM outputs identical. Resuming at the second note and editing the second pair’s destination matched full renders. Editing the first destination requires a full render here because lookahead reaches the start. Vowel recognition, naturalness and real time remain untested.

<a id="es"></a>
## Español

La melodía de Canción del viento canta ひゅう en ascenso y descenso. extended-ab.wav aísla la melodía y duet-ab.wav incluye ambas voces. Cada archivo presenta A y B con RMS igualado sobre la toma completa. En los enlaces marcados B eleva el primer formante cuando la fundamental lo supera en más de 35 Hz. Compare compact-ab.wav y compact-wide-ab.wav para oír ambas pronunciaciones.

La tabla mide la diferencia entre el máximo y el mínimo de nivel RMS en ventanas de 12 ms iniciadas cada 6 ms desde −60 hasta +18 ms respecto al cambio de nota. Con 13 intervalos por perfil, la variación disminuyó en 28 casos y el PCM quedó idéntico en 11. La reanudación en la segunda nota y la edición parcial del segundo par coincidieron con la síntesis completa. Editar el primer destino exige aquí una síntesis completa porque la anticipación alcanza el inicio. Faltan pruebas de reconocimiento de vocales, naturalidad y tiempo real.

<a id="zh"></a>
## 简体中文

《风之歌》的主旋律用「ひゅう」上行和下行。extended-ab.wav 是主旋律，duet-ab.wav 是二重唱。每个文件按全长匹配均方根电平，先播放 A 再播放 B。对于标记的长音，当基频超过第一共振峰频率 35 Hz 以上时，B 会提高第一共振峰。可比较 compact-ab.wav 和 compact-wide-ab.wav 的两种发音。

表中为均方根电平最大值与最小值之差。窗口长 12 毫秒，从音符交界前 60 毫秒至交界后 18 毫秒，每 6 毫秒取一次。每种配置另测 13 个音程，28 例波动减小，11 例 PCM 完全相同。从第二个音符恢复合成及编辑第二组的目标音后，局部合成与完整合成一致。编辑第一组的目标音时，前瞻范围覆盖开头，需要完整合成。尚未评估元音辨识、自然度和实时运行。
