# ɯ → mi · i → no · 24 kHz

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/singing/nasal-links.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/singing/nasal-links.md) [![Español](../../../../../images/nav/lang-es.svg)](nasal-links.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/singing/nasal-links.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/singing/nasal-links.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [48 kHz](../offline-singing/sea-links.md) · [Preview](../../../../../../examples/sdk/singing/preview.py) · [Session](../../../../../../examples/sdk/singing/refresh.py) · [WAV test](../../../../../../examples/sdk/singing/check_nasal_links.py) · [Cycle test](../../../../../../examples/sdk/singing/check_nasal_balance.py) · [Short IPA](../../../../../../examples/sdk/singing/check_brief_nasal_level.py) · [Register](../../../../../../examples/sdk/singing/check_nasal_register_level.py) · [Dynamics](dynamics.md) · [PCM A/B](../../../../../../examples/sdk/singing/check_nasal_pcm.py) · [Pitch](../../../../../../examples/sdk/singing/check_timed_nasal_pitch.py) · [Tempo](../../../../../../examples/sdk/offline-singing/check_nasal_tempo.py) · [Vowels](join-level.md)

Machine-assisted translations · 機械翻訳支援あり · Traducción asistida · 机器辅助翻译

~~~powershell
$env:PYTHONPATH = "sdk/python/src"
python -B -X utf8 examples/sdk/singing/check_nasal_balance.py
python -B -X utf8 examples/sdk/singing/check_brief_nasal_level.py
python -B -X utf8 examples/sdk/singing/check_nasal_register_level.py
python -B -X utf8 examples/sdk/singing/check_nasal_pcm.py
python -B -X utf8 examples/sdk/singing/check_timed_nasal_pitch.py
python -B -X utf8 examples/sdk/offline-singing/check_nasal_tempo.py
python -B -X utf8 examples/sdk/singing/check_nasal_links.py build/nasal-links-104
python -B -X utf8 examples/sdk/singing/preview.py build/linked-demo --score build/nasal-links-104/sea.ostf --tracks lead --independent-attacks --nasal-link lead lead3 lead4 --nasal-link lead lead4 lead5
~~~

`PreviewSession.render(source, singers, *, nasal_links=[("lead","lead3","lead4")]) → (pcm, report)`

| 青い海の上 · Windows x64 · CPython 3.12.14 | Time | Δ RMS before → after (dB) | Estimated MIDI at −35 / −12 / +15 ms |
|---|---:|---:|---|
| warm · ɯ → mi | 2.500 s | −12.619 → −2.546 | 67.001 → 66.113 → 64.998 |
| warm · i → no | 3.125 s | −12.848 → −1.440 | 64.999 → 64.535 → 63.999 |
| bright · ɯ → mi | 2.500 s | −12.223 → −1.679 | 67.002 → 66.092 → 64.997 |
| bright · i → no | 3.125 s | −12.594 → −1.037 | 64.998 → 64.533 → 63.999 |

## en

At 6.25 ms, a separate comparison with the earlier boost-only version covered 10 following vowels at three pitches per nasal. The largest warm/bright difference over 60 cases fell from 1.533 to 0.533 dB. The table below compares against no closure correction.

With timed IPA, explicit nasal links and vowel leveling, a weak closure gains up to 1.5 dB and a strong one loses up to 1 dB. The limit tapers from 8 to 24 ms. The table compares the warm/bright difference in closed-phase RMS relative to the following 20 ms of /i/. The vowel samples stayed identical. No listening result.

| ms | /m/ Δ dB | /n/ Δ dB |
|---:|---:|---:|
| 6.25 | 0.366 → 0.260 | 1.509 → 0.341 |
| 8.33 | 0.417 → 0.310 | 1.605 → 0.438 |
| 16.67 | 0.446 → 0.399 | 1.181 → 0.670 |
| 25 | 0.435 → 0.435 | 1.049 → 1.049 |

Timed IPA with explicit nasal links accepts /m/ and /n/ from 150 frames (6.25 ms) at 24 kHz. Other lead-ins still require 8 ms. The 48 kHz worker and preview agreed on vowel timing through tempo edits. Restoring the tempo restored each original PCM. The 6.25 ms case tests timing, not perceptual clarity.

With timed IPA and explicit nasal links, the last 24 ms of /m/ or /n/ (or the entire consonant if shorter) approach the vowel’s initial cents offset with a smooth cubic ramp. The vowel clock and later curve points stay fixed. With 8.33, 72.92 and 150 ms onsets, warm and bright, /m/ linear +100 cents and /n/ step −100 cents, the estimated vowel pitch error was at most 0.82 cents in 12 cases. This measures pitch, not intelligibility.

With vowel leveling and explicit nasal links, restore up to 2 dB of mixing loss while retaining the quieter nasal endpoint. At full strength the largest cycle-level shortfall fell from 1.596 dB (/m/) and 1.719 dB (/n/) to below 0.001 dB in 210 samples each. The WAV table above predates this change. The opening into the vowel now uses the same 2 dB limit. With both versions at RMS 3000, bright /no/ at 40–50 ms rose from −2.301 to −1.086 dB relative to the phrase. The largest estimated pitch change from opening compensation was 0.135 cents across four joins. Listening pending.

Use --nasal-link TRACK LEFT RIGHT in preview.py or refresh.py for a vowel followed by a touching /m/ or /n/ plus vowel. The preceding vowel approaches the nasal spectrum and pitch over at most 24 ms, with continuous oscillator phase. The score, reading and consonant gate stay unchanged. The duration is limited to one third of the available vowel and of the next note. A rest, duplicate, unsupported phone or nonadjacent pair raises ValueError. Omission keeps the original attacks. This is an internal example control, separate from the 48 kHz worker.

The first command produces sea.ostf and four before/after WAV files at RMS 3000 in signed 16-bit units. Compare within each singer. Δ RMS compares ±5 ms against the average of the two 20–40 ms flank RMS values. MIDI estimates use period matching on 16 ms windows in these two pitch ranges. Window renders and session edits matched full PCM. These are signal measurements. Listening quality, intelligibility and DAW playback remain untested.

## ja

6.25ミリ秒の鼻音について、後続母音10種類と鼻音ごとに3音高を組み合わせました。弱い音だけを補う旧版と比べ、60条件での warm と bright の最大音量差が1.533 dBから0.533 dBに縮まりました。下表は閉鎖部を補正しない場合との比較です。

時刻指定IPA・鼻音接続・母音の音量補正を併用すると、鼻音の閉鎖部が弱ければ最大1.5 dB補い、強ければ最大1 dB抑えます。8〜24ミリ秒で補正量を徐々に減らします。表は閉鎖部の実効値を後続の /i/ の先頭20ミリ秒と比べ、warm と bright の差を示したものです。この母音区間のPCMは変わりません。未試聴です。

| ms | /m/ Δ dB | /n/ Δ dB |
|---:|---:|---:|
| 6.25 | 0.366 → 0.260 | 1.509 → 0.341 |
| 8.33 | 0.417 → 0.310 | 1.605 → 0.438 |
| 16.67 | 0.446 → 0.399 | 1.181 → 0.670 |
| 25 | 0.435 → 0.435 | 1.049 → 1.049 |

時刻指定IPAで前の母音に明示的に接続した /m/・/n/ は、24 kHzで150フレーム（6.25ミリ秒）から使えます。ほかの先行子音は8ミリ秒以上です。テンポ編集後も48 kHzワーカーと試聴版で母音の開始位置が一致し、編集を戻すとそれぞれ元のPCMに戻りました。6.25ミリ秒での聞き取りやすさは未評価です。

時刻指定IPAと鼻音接続を併用すると、/m/・/n/ の末尾24 ms（短い場合は子音全体）で、母音先頭のピッチ補正値へ3次曲線で近づけます。母音開始時刻と以降のカーブは維持します。子音長8.33・72.92・150 ms、warm・bright、/m/ は線形で先頭＋100セント、/n/ はステップで先頭−100セントの12例で、母音の推定音程誤差は最大0.82セントでした。聞き取りやすさは未評価です。

母音の音量補正と鼻音接続を併用すると、鼻音の到達音量を保ちながら、音色を混ぜる際の余分な低下だけを最大2 dB補います。補正量1で各210点を調べ、周期単位の目標からの最大不足は /m/ で1.596 dB、/n/ で1.719 dBから、ともに0.001 dB未満になりました。上表のWAVは変更前の測定です。鼻音から母音に開く区間にも最大2 dBの補正を加えました。同じスコアで全体のRMSを3000にそろえると、bright の「の」の開始40〜50 msで、全体に対する音量が−2.301 dBから−1.086 dBへ変化しました。開きの補正による推定音程差は4例で最大0.135セントです。未試聴です。

「青い海の上」の「う→み」「み→の」で、前の母音から鼻音へ声の振動を保ってつなぎます。preview.py と refresh.py で --nasal-link TRACK LEFT RIGHT を指定します。直前の母音と次のノートの各3分の1を上限に、境界前の最大24ミリ秒で音色と音程を移します。発音歌詞と子音時刻はそのままです。休符越し、重複、非隣接、対象外の発音は拒否します。省略時は従来の発音です。

最初のコマンドでスコアと比較用WAVを生成します。同じ歌手の変更前後は16ビットPCMの実効値を3000に揃えています。表は境界前後5ミリ秒の実効値と両側20〜40ミリ秒の区間の実効値の平均との差です。音程は16ミリ秒の波形の周期から推定しました。区間再生・差分更新は全体合成と一致しました。24 kHzプレビュー限定で、48 kHzワーカー・DAW・聞き取りやすさ・聴感上の自然さは未検証です。

## es

A 6,25 ms se probaron diez vocales y tres alturas por nasal. Frente a la versión que solo reforzaba, la diferencia máxima entre warm y bright en 60 casos bajó de 1,533 a 0,533 dB. La tabla compara con el cierre sin corregir.

Con AFI temporal, enlace nasal y nivelación vocálica, se refuerza el cierre débil hasta 1,5 dB y se atenúa el fuerte hasta 1 dB. La corrección disminuye entre 8 y 24 ms. La tabla compara la diferencia entre warm y bright en RMS del cierre respecto a los primeros 20 ms de /i/. Esas muestras de la vocal no cambiaron. Sin escucha.

| ms | /m/ Δ dB | /n/ Δ dB |
|---:|---:|---:|
| 6.25 | 0.366 → 0.260 | 1.509 → 0.341 |
| 8.33 | 0.417 → 0.310 | 1.605 → 0.438 |
| 16.67 | 0.446 → 0.399 | 1.181 → 0.670 |
| 25 | 0.435 → 0.435 | 1.049 → 1.049 |

Con AFI temporal y enlace nasal explícito, /m/ y /n/ admiten desde 150 fotogramas (6,25 ms) a 24 kHz. Las demás consonantes previas requieren 8 ms. A 48 y 24 kHz coincidió el inicio vocálico al editar el tempo. Al deshacer se recuperó cada PCM original. Falta evaluar la claridad a 6,25 ms.

Con AFI temporal y enlace nasal explícito, los últimos 24 ms de /m/ o /n/ (o toda la consonante si dura menos) se acercan al ajuste inicial de la vocal mediante una curva cúbica. Se conservan el inicio de la vocal y los puntos siguientes. En 12 casos con 8,33, 72,92 y 150 ms, warm y bright, /m/ lineal con +100 cents y /n/ escalonado con −100 cents, el error estimado de la vocal fue de hasta 0,82 cents. Falta valorar la inteligibilidad.

Al combinar nivelación vocálica y enlaces nasales se recuperan hasta 2 dB de pérdida de mezcla sin cambiar el nivel nasal final. A intensidad máxima, el déficit máximo por ciclo pasó de 1,596 dB (/m/) y 1,719 dB (/n/) a menos de 0,001 dB en 210 puntos por consonante. La tabla WAV es anterior al cambio. La apertura hacia la vocal también limita la compensación a 2 dB. Con RMS 3000 en ambas versiones, bright /no/ a los 40–50 ms pasó de −2,301 a −1,086 dB respecto a la frase. El cambio de tono estimado por la apertura fue de hasta 0,135 cents en cuatro enlaces. Falta la escucha.

Use --nasal-link TRACK LEFT RIGHT en preview.py o refresh.py para enlazar una vocal con /m/ o /n/ más vocal. La transición ocupa hasta 24 ms antes del límite sin mover la consonante. Se rechazan silencios, duplicados y notas no contiguas. Sin esta opción se conservan los ataques. El primer comando genera cuatro WAV a RMS 3000. Se comparan los 10 ms centrales con los intervalos laterales de 20 a 40 ms. Las ventanas y ediciones coinciden con el PCM completo. Solo se midió la vista previa a 24 kHz. No se evaluaron escucha, DAW ni el proceso de 48 kHz.

## zh

6.25毫秒鼻音测试覆盖10种后续元音，每种鼻音各3个音高。与仅增益的旧版相比，60组中 warm 和 bright 的最大电平差从1.533降至0.533 dB。下表对比未校正闭合段的结果。

同时启用定时IPA、鼻音连接和元音电平调整时，鼻音闭合段过弱时最多提升1.5 dB，过强时最多衰减1 dB，8至24毫秒间逐渐减至零。表中比较闭合段相对后续 /i/ 前20毫秒的有效电平在 warm 与 bright 之间的差异。该元音区间PCM保持一致。尚未听评。

| ms | /m/ Δ dB | /n/ Δ dB |
|---:|---:|---:|
| 6.25 | 0.366 → 0.260 | 1.509 → 0.341 |
| 8.33 | 0.417 → 0.310 | 1.605 → 0.438 |
| 16.67 | 0.446 → 0.399 | 1.181 → 0.670 |
| 25 | 0.435 → 0.435 | 1.049 → 1.049 |

定时IPA显式连接前一元音时，24 kHz下的 /m/ 和 /n/ 最短为150帧（6.25毫秒）。其他先行辅音仍需8毫秒。变速后48 kHz与24 kHz元音起点一致，撤销后各自恢复原始PCM。6.25毫秒时的清晰度尚未听评。

同时启用定时IPA和显式鼻音连接时，/m/ 或 /n/ 的最后24 ms（较短时为整个辅音）通过三次曲线接近元音起点的音高偏移。元音起点和后续曲线保持不变。辅音时长8.33、72.92、150 ms，warm和bright两种音色，/m/ 线性起点＋100音分、/n/ 阶梯起点−100音分，共12例，元音估算音高误差最大0.82音分。尚未评估可懂度。

同时启用元音电平调整和鼻音连接时，保留鼻音终点电平，仅补偿混合造成的额外衰减，最多2 dB。强度为1时，各测210点，周期电平最大偏差从 /m/ 的1.596 dB和 /n/ 的1.719 dB降至不足0.001 dB。上表是修改前的WAV测量，鼻音向元音过渡时也最多补偿2 dB。两版整体RMS均为3000，bright 的 /no/ 起始后40–50 ms相对整句的电平从−2.301 dB升至−1.086 dB。四处开口补偿导致的估算音高变化最大为0.135音分。尚未听评。

在 preview.py 或 refresh.py 使用 --nasal-link TRACK LEFT RIGHT，将元音连接到相邻的 /m/ 或 /n/ 加元音。在边界前最多24毫秒内过渡音色和音高，保持声带振动相位和辅音时刻。拒绝跨休止、重复或不相邻的请求。省略时保持原有起音。首个命令生成四个 RMS 3000 的 WAV。比较中心10毫秒与两侧距边界20到40毫秒的有效值。分段和增量输出与完整 PCM 一致。仅验证24 kHz预览，未验证听感、DAW或48 kHz工作进程。
