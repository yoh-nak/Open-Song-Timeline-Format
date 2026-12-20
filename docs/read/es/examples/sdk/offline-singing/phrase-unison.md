# OSTF 6.0.0 · offline-singing/0.2 · --phrase-unison

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/phrase-unison.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/phrase-unison.md) [![Español](../../../../../images/nav/lang-es.svg)](phrase-unison.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/phrase-unison.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/phrase-unison.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[複数ノートの伸ばし音 / Split holds / Notas ligadas / 跨音符延音](phrase-holds.md)

[Example](../../../../../../examples/sdk/offline-singing/check_phrase_unison.py) · [Preview](../../../../../../examples/sdk/offline-singing/duet_preview.py) · [Processing](../../../../../../examples/sdk/offline-singing/unison_balance.py) · [Lyrics](moon.md) · [Filter](balanced-hold.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_phrase_unison.py phrase-demo
python examples/sdk/offline-singing/duet_preview.py phrase-demo/extended --phrase-unison
~~~

~~~text
なみのまに、みかづきうかぶ。Mi mano te toca
48 kHz · start 21600 · 405600 + 480 frames · 120 → 100 → 80 BPM
absolute frames       み /i/ G4             no /o/ F4            ca /a/ octave
                       [30000, 85920)        [218400, 288600)     [319200, 427200)
tempo change           60000                 247200
40 ms RMS windows      38                    68
extended (dB range)    2.70 → 1.15           4.44 → 2.82          unchanged
compact  (dB range)    3.23 → 1.82           3.61 → 1.99          unchanged

within each hold       original 80 ms | 20 ms fade-in | correction | original ≥220 ms
extended.wav / compact.wav    original 8.46 s | 0.50 s | preview 8.46 s
~~~

<a id="ja"></a>
## 日本語

「なみ」の「み」と「mano」の「no」を二声で同じ音程に伸ばし、それぞれの途中でテンポを変えた。表は母音の最初の500ミリ秒と最後の250ミリ秒を除き、40ミリ秒の窓を10ミリ秒ずつ動かして測った音量の最大値と最小値の差。比較用WAVは前後のRMSをそろえた。

「no」の下声をF4からD4に変えると「み」だけを補正した。差分合成と全体合成は試聴用ミックスまで一致した。先行子音、25セントのピッチカーブを含む区間、休符、最後の「ca」は元の波形を維持した。この例の数値だけでは、歌詞の聞き取りやすさや自然さは判定できない。未試聴。

<a id="en"></a>
## English

Use a fresh example directory. Run the standalone flag alone on two verified offline-mix/1 receipts. It writes phrase-unison.wav and phrase-unison.json with PCM placement, request IDs, absolute half-open frame ranges, event IDs, decisions and available measurements. The score, stems, checkpoints and original mix stay intact. Inconsistent clocks or stale receipts raise ValueError.

In this single-note example each voice has one nonoverlapping, explicitly supported IPA vowel lasting at least one second within one note. Both gates, symbols and written MIDI pitches must match exactly. Notes targeted by pitch curves are skipped. This does not require identical instantaneous vibrato. Each eligible pair uses its own vowel-only preview and, if needed, the guarded shelf. Insufficient energy leaves that region dry. In this fixture the vowel-only adjustment passed in all four measured joins. The first 80 ms and last 220 ms remain dry. The measurement omits 500 ms at the start and 250 ms at the end. Window hop is 10 ms.

The two lead profiles used different IPA candidates for three Japanese units. Editing the lower Spanish no from F4 to D4 removed only that correction. The edited preview matched a fresh render. No listening, external engine or real-time tests.

<a id="es"></a>
## Español

En esta frase japonesa y española, las voces sostienen al unísono «み» y «no» de «mano» durante sendos cambios de tempo. La tabla muestra la diferencia entre los niveles RMS máximo y mínimo. Al bajar «no» de fa4 a re4 en la segunda voz, solo se corrigió «み». La síntesis parcial coincidió con la completa. Se conservaron las consonantes anticipadas, los silencios y «ca» a la octava. Los WAV comparan ambas versiones al mismo nivel RMS. Faltan pruebas de escucha y de tiempo real.

<a id="zh"></a>
## 简体中文

日语和西班牙语混合乐句中的「み」和「mano」的「no」为齐唱延长音，两处均有速度变化。表中是均方根电平的最大值与最小值之差。将低声部的「no」从 F4 降至 D4 后，只补偿「み」。局部合成与完整合成一致。先行辅音、休止段和相差八度的「ca」保留原波形。对比音频的两段均方根电平一致。听感及实时性能尚未验证。
