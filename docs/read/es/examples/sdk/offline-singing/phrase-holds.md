# OSTF 6.0.0 · offline-singing/0.2 · --phrase-unison

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/phrase-holds.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/phrase-holds.md) [![Español](../../../../../images/nav/lang-es.svg)](phrase-holds.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/phrase-holds.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/phrase-holds.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_phrase_holds.py) · [Measurement](../../../../../../examples/sdk/offline-singing/check_phrase_unison.py) · [Processing](../../../../../../examples/sdk/offline-singing/unison_balance.py) · [Single notes](phrase-unison.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_phrase_holds.py hold-demo
python examples/sdk/offline-singing/duet_preview.py hold-demo/compact --phrase-unison
~~~

~~~text
なみのまに、みかづきうかぶ。Mi mano te toca
48 kHz · start 21600 · 405600 + 480 frames · 120 → 100 → 80 BPM
absolute frames      み /i/ G4                    no /o/ F4
lead                 30000 | 48000 | 67200 | 85920   218400 | 251700 | 288600
lower                30000 | 57000 | 85920           218400 | 240000 | 265200 | 288600
tempo change         60000                           247200
40 ms RMS range      original → preview (dB)
extended             3.10 → 1.45                     3.50 → 1.87
compact              3.47 → 1.77                     3.34 → 1.54
extended.wav / compact.wav    original 8.46 s | 0.50 s | preview 8.46 s
~~~

<a id="ja"></a>
## 日本語

主声が「み」を3音、下声が2音に分けても、ひと息の母音として音量を整える。「no」では分け方を逆にした。各声部で同じ歌詞単位に順に対応する同音高のノートが境界で接し、対応済みの同じIPA母音が続く場合にまとめる。再発音、隙間、重なり、ピッチカーブをまたがない。両声部で母音の開始・終了、記号、音高が一致し、1秒以上の区間が対象。eventIds は各声部の先頭、複数音素の場合の eventGroups は声部別の全IDを示す。

新しい出力先で実行する。比較用WAVは全体のRMSをそろえた。表は母音の最初の500ミリ秒と最後の250ミリ秒を除いた音量の振れ幅。各境界の前後120ミリ秒で声部別に推定した音高の変化は10ミリ秒ごとに最大8.32セント。「no」の下声末尾をD4に変えると「み」だけが補正され、差分合成と全体合成が一致した。日西混在のこの例のみをオフラインで測定。自然さの聴取評価とリアルタイム動作は未検証。

<a id="en"></a>
## English

The lead divides み into three notes and the lower voice into two. For no the counts reverse. Within each voice, consecutive notes in one single-unit lyric alignment must meet exactly with the same pitch and supported IPA vowel. Reattacks, gaps, overlaps and pitch curves break the run. Both voices must agree on outer frames, symbol and pitch for at least one second. eventIds keeps the two onset IDs. For split runs eventGroups lists all IDs by voice.

Use a new output directory. The WAV pairs match overall RMS. The table excludes the first 500 and last 250 ms of each vowel. Within ±120 ms of each boundary the largest estimated pitch step per stem was 8.32 cents per 10 ms. Changing only the last lower note of no to D4 left only み corrected. Partial and full renders matched. Offline measurements cover this Japanese–Spanish example only. Listening quality and real-time operation remain untested.

<a id="es"></a>
## Español

La voz principal divide み en tres notas y la grave en dos. En no se invierten las cantidades. Cada voz debe enlazar notas consecutivas de una misma unidad de letra con igual altura y vocal IPA admitida. Un nuevo ataque, hueco, solapamiento o curva de altura corta la unión. Las voces deben coincidir en límites, símbolo y altura durante al menos un segundo. eventIds conserva los dos inicios y eventGroups enumera todos los identificadores por voz si hay divisiones.

Usa una carpeta nueva. Los WAV igualan el RMS global. La tabla omite los primeros 500 y últimos 250 ms de cada vocal. A ±120 ms de cada límite, el mayor paso estimado por voz fue de 8,32 cents en 10 ms. Al cambiar a re4 la última nota grave de no solo se corrigió み. Coincidieron la síntesis parcial y la completa. Solo se midió este ejemplo japonés y español sin conexión. Faltan pruebas de escucha y de tiempo real.

<a id="zh"></a>
## 简体中文

主声部把「み」分成三个音符，低声部分成两个，「no」则相反。每个声部中，同一歌词单元依次对应的音符必须首尾相接，音高和支持的 IPA 元音相同。重新起音、间隙、重叠和音高曲线会中断合并。两个声部的起止帧、符号和音高必须一致，时长至少一秒。eventIds 保留两个起始事件，分段时 eventGroups 按声部列出全部事件 ID。

请使用新目录。比较 WAV 的整体 RMS 已匹配。表中排除元音开头 500 毫秒和结尾 250 毫秒。各分界点前后 120 毫秒内，各声部每 10 毫秒的最大估计音高变化为 8.32 音分。仅把「no」的低声部末音改为 D4 后，只校正了「み」，增量合成与完整合成一致。仅离线测量了此日西混合示例，尚未验证听感和实时性能。
