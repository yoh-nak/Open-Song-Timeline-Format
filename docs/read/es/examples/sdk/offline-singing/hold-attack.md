# OSTF 6.0.0 · offline-singing/0.2 · --hold-attack EVENT_ID

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/hold-attack.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/hold-attack.md) [![Español](../../../../../images/nav/lang-es.svg)](hold-attack.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/hold-attack.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/hold-attack.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[短い伸ばし音 / Short holds / Notas breves / 短延音](short-hold.md)

[Example](../../../../../../examples/sdk/offline-singing/check_hold_attack.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Preview](../../../../../../examples/sdk/offline-singing/unison_balance.py) · [Score](phrase-holds.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_hold_attack.py attack-demo
~~~

~~~text
--hold-attack lead.n1.p1.hold2 --hold-attack lead.n14.p1.hold1
48 kHz   start 21600   406080 frames   120 → 100 → 80 BPM
4 ms RMS change (dB)     −18 ms     −4 ms    0 ms    +24 ms
み /i/ G4    frame 67200   −0.13     −4.43   −4.66    −0.07
no /o/ F4  frame 251700   −0.17     −4.35   −4.68    −0.06
lead.wav / duet.wav     hold 8.46 s | silence 0.50 s | pulse 8.46 s
                        0.95 s, 4.79 s                9.91 s, 13.75 s
~~~

<a id="ja"></a>
## 日本語

「み」と「no」の途中でもう一度軽く声を出す。新しい出力先で実行し、主声と二声をそれぞれ全体のRMSをそろえて比較する。指定の18ミリ秒前から声を弱め、28ミリ秒後に戻す。区間外の主声と下声全体は元のPCMと一致した。波形から推定した音高差は最大2.04セントで、声帯振動の位相は一致した。境界からの再開と編集後の差分合成は全体合成に一致。日西混在のこの例だけを測定し、聴感とリアルタイム動作は未検証。

接続例の任意指定。--vowel-entry と併用し、後続の音素IDごとに指定する。空IDや --reattack と同じIDはエラー。同一歌詞単位で同音高、カーブなしの別ノートが接し、前後とも100ミリ秒以上の同じIPA母音のときに作用する。対象外の指定では声を弱めない。試聴補正は指定位置をまたがない。スコアとSDKの仕様は変更しない。

<a id="en"></a>
## English

Use a fresh directory. Compare the RMS-matched lead and duet pairs. The lead dips from 18 ms before each mark until 28 ms after it. Outside those windows lead PCM matched exactly, as did the entire lower stem. Estimated pitch differed by up to 2.04 cents with identical oscillator phase. Resumed and edited partial renders matched full synthesis. Only this Japanese–Spanish offline fixture was measured. Listening quality and real time remain untested.

Optional example flag. With --vowel-entry, repeat for each incoming phone ID. Empty IDs and conflicts with --reattack are errors. The dip requires adjacent distinct notes of equal pitch without curves, one lyric unit and identical IPA vowels of at least 100 ms each. Other marks produce no dip. Preview balancing never crosses a mark. Score and SDK contracts are unchanged.

<a id="es"></a>
## Español

Usa una carpeta nueva. Compara los pares de voz principal y dúo con RMS igualado. La voz baja desde 18 ms antes hasta 28 ms después de cada marca. Fuera de esos intervalos el PCM fue idéntico, al igual que toda la voz grave. La diferencia estimada de altura llegó a 2,04 cents con fase idéntica. La reanudación y la edición parcial coincidieron con la síntesis completa. Solo se midió este ejemplo japonés y español sin conexión. Faltan escucha y pruebas en tiempo real.

Opción del ejemplo con --vowel-entry, repetible por ID de fonema entrante. Un ID vacío o compartido con --reattack genera error. Se requieren notas distintas contiguas de igual altura sin curvas, una unidad de letra y vocales IPA idénticas de al menos 100 ms cada una. Otras marcas no atenúan la voz. La corrección de la mezcla se detiene en las marcas. El formato y el SDK no cambian.

<a id="zh"></a>
## 简体中文

使用新目录，比较整体 RMS 匹配的主声部和二重唱。主声部从标记前 18 毫秒开始减弱，至标记后 28 毫秒恢复。区间外的主声部和整个低声部 PCM 完全一致。估计音高差最大为 2.04 音分，振荡器相位一致。从边界恢复和编辑后的增量合成都与完整合成一致。仅离线测量此日西混合示例，听感和实时性能尚未验证。

示例可选参数，搭配 --vowel-entry，按后续音素 ID 重复指定。空 ID 或与 --reattack 重复的 ID 会报错。要求同一歌词单元的两个不同音符首尾相接、等高且没有音高曲线，两个相同的 IPA 元音各持续至少 100 毫秒。其他标记不减弱声音。试听校正不会跨过标记。格式与 SDK 契约保持不变。
