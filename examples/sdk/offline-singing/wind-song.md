# Offline singing 0.2 · 風の歌 / Chanson du vent · OSTF 6.0.0

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Host and score](wind_song.py) · [Test](check_wind_song.py) · [Engine](continuous.py) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_wind_song.py wind-demo
```

```text
wind.ostf · 48 kHz · 120 → 100 → 80 BPM
ja    ひゅ う ひゅ う と    か ぜ が う た う よ
      çɯ  ɯ  çɯ  ɯ to    ka ze ɡa ɯ ta ɯ jo
fr    Oh, tu es ma mu sique
      o   ty ɛ  ma my zik
      146400                 229200  232800  233280
      | Oh …              i  |   k   | tail  |
```

| Lead | ɯ → u | y → u | ɛ → e | tu · dB | mu · dB |
|---|---:|---:|---:|---:|---:|
| before · extended | 0 | 0 | 0 | +6.54 | +14.82 |
| after · compact | 6 | 2 | 1 | −19.00 | −17.27 |
| wide · compact-wide | 0 | 0 | 0 | +8.19 | +15.40 |

| /m/ · Δ dB · A → B | es → ma · 166200 | ma → mu · 184200 |
|---|---:|---:|
| extended | −11.12 → −0.54 | −7.09 → +2.52 |
| compact | −9.68 → −1.05 | −7.84 → +2.50 |
| compact-wide | −11.56 → −0.42 | −7.84 → +2.50 |

<a id="ja"></a>
## 日本語

extended-nasal-ab.wav、compact-nasal-ab.wav、compact-wide-nasal-ab.wav はそれぞれ同じ歌手の主旋律です。全長の RMS を揃え、従来版、0.5 秒の無音、改善版の順に収録しました。この曲の高い主旋律だけに --nasal-closure、--nasal-support、--nasal-balance を適用しました。表は /m/ の開始直後 10 ms の RMS から直前 10 ms の RMS を dB で引いた値です。2回目は少し強くなります。

「ひゅうひゅうと かぜがうたうよ。ああ、きみはぼくの音楽」。duet-ab.wav は主旋律を extended から compact に替えた二声の比較です。inventory-ab.wav は同じ声質の compact、compact-wide の順で主旋律だけを聴けます。各組は全長の実効値をそろえました。元の発音で二声を聴くには wide/mix.wav を使います。

wind.ostf の歌詞と発音は共通です。lead.json で主旋律に限り第2候補を許可し、変更した音素、言語、ノート、開始・終了フレームを substitutions.json に残します。許可がない compact は9件を診断して停止します。表の dB は母音開始30–80 msで約1860 Hzと930 Hzの各±350 Hzに入る第1～8倍音のパワー比です。フランス語の y と代替の u は響きが異なります。

両声部各31音素の時刻、切り替え時の下声の再利用、語末 k からの再開、主旋律の編集後の差分ミックスを確認しました。各設定9点の推定音程誤差は0.17 Hz未満です。手入力の IPA による実験で、聴感、自動読み、多言語一般、リアルタイム動作は未検証です。

<a id="en"></a>
## English

In each of extended-nasal-ab.wav, compact-nasal-ab.wav and compact-wide-nasal-ab.wav, listen to the same singer before and after a 0.5 s gap, matched for whole-lead RMS. B enables --nasal-closure, --nasal-support and --nasal-balance on this high melody alone. The table subtracts RMS in dB just before each /m/ onset from that just after it (10 ms windows). The second onset now rises slightly.

“The wind whistles and sings. Oh, you are my music.” duet-ab.wav switches the lead from extended to compact. inventory-ab.wav isolates the lead using compact then compact-wide with shared timbre. Each pair is RMS matched over the full performance. wide/mix.wav keeps the original phones in both voices.

wind.ostf preserves the common lyrics and pronunciation. lead.json permits second choices only on the lead. substitutions.json records changed phones, language, note and frame bounds. Without approval compact reports nine unsupported events and stops. The dB columns compare harmonic power near 1860 versus 930 Hz (±350 Hz, harmonics 1–8, 30–80 ms into the vowel). The substitute u changes the sound of French y.

Checks covered 31 phone intervals per voice, unchanged backing reuse, resuming at final k and an incremental mix after a lead edit. Estimated pitch error stayed below 0.17 Hz at nine probes per configuration. IPA was authored by hand. Listening, automatic pronunciation, general language coverage and real time remain untested.

<a id="es"></a>
## Español

Cada archivo extended-nasal-ab.wav, compact-nasal-ab.wav y compact-wide-nasal-ab.wav compara la misma voz con RMS igualado en toda la melodía y una pausa de 0,5 s. B activa --nasal-closure, --nasal-support y --nasal-balance solo en la melodía aguda. La tabla resta el RMS en dB de los 10 ms previos al inicio de /m/ del de los 10 ms posteriores. La segunda entrada ahora sube ligeramente.

«El viento silba y canta. Tú eres mi música». duet-ab.wav cambia la voz principal de extended a compact. inventory-ab.wav aísla esa voz con compact y compact-wide, de igual timbre. Se igualó el RMS de cada par sobre la interpretación completa. wide/mix.wav conserva la pronunciación original.

wind.ostf contiene la letra y la pronunciación comunes. lead.json permite alternativas solo en la melodía. substitutions.json registra los cambios con idioma, nota y límites en muestras. Sin permiso, compact informa de nueve eventos incompatibles y se detiene. Las columnas en dB comparan la potencia cerca de 1860 y 930 Hz (±350 Hz, armónicos 1–8, de 30 a 80 ms desde el inicio de la vocal). Sustituir y por u cambia el sonido.

Se verificaron 31 intervalos por voz, la reutilización de la segunda voz, la reanudación en la k final y la mezcla parcial tras editar la melodía. El error de tono estimado fue inferior a 0,17 Hz en nueve puntos por configuración. La transcripción IPA es manual. Faltan pruebas de escucha, pronunciación automática, cobertura lingüística general y tiempo real.

<a id="zh"></a>
## 简体中文

extended-nasal-ab.wav、compact-nasal-ab.wav 和 compact-wide-nasal-ab.wav 各自对比同一歌手的主旋律，按整段 RMS 匹配，中间静音 0.5 秒。B 仅在这首歌的高声部启用 --nasal-closure、--nasal-support 和 --nasal-balance。表中用 /m/ 起点后 10 毫秒的 RMS 分贝值减去前 10 毫秒的值。第二处现在略有上升。

「风呼呼地唱着。啊，你是我的音乐。」duet-ab.wav 将主旋律从 extended 切换为 compact。inventory-ab.wav 仅播放主旋律，依次为音色相同的 compact 和 compact-wide。每组按全长匹配均方根电平。wide/mix.wav 保留两个声部的原始发音。

wind.ostf 保留共用歌词及发音。lead.json 仅允许主旋律使用第二选择。substitutions.json 记录变更的音素、语言、音符和起止帧。未经允许，compact 报告九个不支持的事件并停止。表中 dB 比较元音开始后 30–80 毫秒内 1860 和 930 Hz 附近的功率（各 ±350 Hz，第 1–8 次谐波）。用 u 替代法语 y 会改变声音。

已核对每个声部的 31 个音素区间、低声部复用、从末尾 k 恢复合成及编辑主旋律后的局部混音。每种配置测量九处，估计音高误差低于 0.17 Hz。IPA 为手工输入。尚未试听或验证自动注音、通用多语言能力及实时运行。
