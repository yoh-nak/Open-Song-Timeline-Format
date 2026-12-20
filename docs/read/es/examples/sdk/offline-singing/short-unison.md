# OSTF 6.0.0 · offline-singing/0.2 · --short-unison

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/short-unison.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/short-unison.md) [![Español](../../../../../images/nav/lang-es.svg)](short-unison.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/short-unison.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/short-unison.md)

[Español](#es)


[ユニゾンの打ち消し · Unison cancellation · Cancelación al unísono · 齐唱抵消](unison-recovery.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_short_unison.py) · [Preview](../../../../../../examples/sdk/offline-singing/duet_preview.py) · [Processing](../../../../../../examples/sdk/offline-singing/unison_balance.py) · [Long vowels](phrase-unison.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_short_unison.py short-demo
python examples/sdk/offline-singing/duet_preview.py short-demo/e-240/0 --short-unison
~~~

`short-demo/e-240/compare.wav` · `mix.wav` → 0.5 s → `short-unison.wav` · RMS matched

`short-demo/e-240/0/short-unison.json` · `short-unison-preview/1` · absolute [startFrame, endFrame) · 48 kHz

| /h/ − vowel RMS, dB · phase 0 | 160 → 200 BPM | 240 → 200 BPM |
|---|---:|---:|
| mi mapa、はなのめ | −12.04 → −10.75 | −10.90 → −9.56 |
| mi mapa、へやのね | −14.08 → −12.46 | −13.16 → −11.52 |
| mi mapa、ほのかな | −13.13 → −11.47 | −12.40 → −10.74 |

~~~text
                     tempo change
/h/                  | vowel                                      |
dry ─────────────────┼───╲____________________________________╱───┤
                     3 ms  12 ms       ≤ 1.8 dB        12 ms  3 ms
~~~

<a id="ja"></a>
## 日本語

同じ高さで歌う2声の母音が強く重なり、先行する息が相対的に弱くなるときの試聴用。元のスコア、声部、ミックスは保持する。開始・終了・MIDI・IPAが一致する単一母音（40 ms超、300 ms未満）が対象。明示曲線、独自名前空間、音素の重なりは除く。2声の和の電力が各声部の電力の合計を1 dB超上回るとき、超過分を最大1.8 dB抑える。両端3 msと子音はそのまま。40〜55 msと240〜300 msでは効果を徐々に切り替える。

表は通常ミックスから試聴版への変化。もう一方の声を半周期ずらした試験では42区間中22区間で電力比が0.5以下になり、補正せず cancellation と記録した。歌詞の聞き取りやすさは未評価。

<a id="en"></a>
## English

Preview a two-voice unison where reinforced vowels mask the relative level of an earlier breath. The original score, stems and mix stay intact. Only single IPA vowels with matching times, symbol and MIDI pitch longer than 40 ms and shorter than 300 ms qualify. Exclude overlaps, private namespaces and explicit pitch curves. When summed waveform power exceeds the sum of individual powers by more than 1 dB, trim the excess by up to 1.8 dB. Leave consonants and the outer 3 ms untouched. Feather the effect over 40–55 and 240–300 ms of duration.

The table compares the original mix with the preview. At a half-cycle offset in the second voice, 22 of 42 regions had a power ratio at or below 0.5. They were left untouched and marked cancellation. Intelligibility remains untested.

<a id="es"></a>
## Español

Preescucha para dos voces al unísono cuando las vocales reforzadas reducen el nivel relativo del aire anterior. Conserva el archivo, las pistas y la mezcla. Solo se procesan vocales IPA individuales de más de 40 y menos de 300 ms con tiempos, símbolo y tono MIDI idénticos. Se excluyen solapamientos, espacios de nombres privados y curvas de tono explícitas. Si la potencia de la onda sumada supera en más de 1 dB la suma de potencias, se atenúa el exceso hasta 1,8 dB. Se conservan las consonantes y los 3 ms de cada extremo. La intensidad varía gradualmente entre 40–55 y 240–300 ms.

La tabla compara la mezcla original con la preescucha. Con un desfase de medio ciclo en la segunda voz, 22 de 42 regiones dieron una relación de potencia de 0,5 o menos. Se marcaron como cancellation sin modificarlas. Inteligibilidad sin evaluar.

<a id="zh"></a>
## 简体中文

两声部齐唱时，元音叠加可能使前面的气声相对变弱。试听保留原始文件、分轨与混音。只处理起止时间、符号与 MIDI 音高相同且时长大于 40 ms、小于 300 ms 的单个 IPA 元音。排除重叠音素、私有命名空间和显式音高曲线。当波形相加后的功率比各声部功率之和高出 1 dB 以上时，将超出部分最多衰减 1.8 dB。辅音和元音两端各 3 ms 保持不变。在 40–55 和 240–300 ms 时长范围内逐渐过渡。

表格对比原始混音和试听版。第二声部偏移半周期时，42 个区间中有 22 个功率比不超过 0.5，保留原音并标记为 cancellation。尚未评估歌词可懂度。

## フレーズ単位の位相選択 / Whole-take selection / Selección de toma / 整句选相

[unison_mix.py](../../../../../../examples/sdk/offline-singing/unison_mix.py) · [check_short_selection.py](../../../../../../examples/sdk/offline-singing/check_short_selection.py) · `short-unison-selection/1`

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_short_selection.py short-demo selected
python examples/sdk/offline-singing/unison_mix.py --short audition short-demo/e-240/2 short-demo/e-240/1 short-demo/e-240/3 short-demo/e-240/0
~~~

`audition/unison.wav` · `audition/unison.json` · `selected/e-240/compare.wav` (RMS matched)

| Lead phase | Lower phase | Phrases | Vowels ≤ 0.5 | Consonants ≤ 0.5 |
|---|---|---:|---:|---:|
| 0 | ½ → 0 | 6 | 22 → 0 | 18 → 0 |
| ¼ | ¾ → ¼ | 1 | 4 → 0 | 3 → 0 |

**日本語**　先頭フォルダーが比較元。主声部の波形と入力を固定し、もう一方は声帯波形の読み出し位相だけが異なる候補を渡す。時刻・音素・音高が一致し、全母音が上記の対象となるフレーズで、補正済みミックスの各音素の電力を2声の電力和と比べる。ミックスの除数2を戻した電力比が0.5以下の区間だけを数える。新たな打ち消しを生まず、最小比を下げず、該当数を減らす候補のうち、該当数が最少で最小比が最大のものを丸ごと採用。同点は入力順。対象外または改善なしなら先頭の試聴版を保つ。比較音源は意図的に半周期ずらした例→選択結果。通常設定での改善や聴感の保証はない。

**English** · Supply the baseline first. Keep the lead request and PCM fixed and vary only the second voice's pulse phase. Require matching phone timing, symbols and pitches, with all vowels eligible above. For each phone divide preview power, undoing the divisor of two, by the sum of stem powers. Count ratios ≤0.5. Only accept fewer cancellations with no new ones and no lower minimum ratio. Rank whole takes by fewest cancellations, then highest minimum ratio, then input order. Keep the first preview for ineligible phrases or no improvement. The comparison starts deliberately half a cycle apart. No default-setting or listening benefit is established.

**Español** · La primera carpeta es la referencia. Mantén fijos la solicitud y el PCM principal y varía solo la fase del pulso de la segunda voz. Deben coincidir tiempos, símbolos y alturas, con todas las vocales aptas. Por fonema se divide la potencia de la preescucha, deshaciendo el divisor dos, entre la suma de potencias de las voces. Se cuentan cocientes ≤0,5. Se exige reducir las cancelaciones sin crear otras ni bajar el mínimo. Se elige la toma completa con menos cancelaciones y mayor mínimo, desempatando por orden. Sin mejora o fuera de alcance se conserva la primera preescucha. El ejemplo empieza con medio ciclo de desfase intencionado. No se evaluó el beneficio perceptivo ni con los ajustes predeterminados.

**简体中文**　首个目录为基准。固定主声部请求及 PCM，仅改变第二声部的声门脉冲相位。音素时刻、符号及音高须一致，所有元音均须符合上文条件。按音素恢复试听混音除以二之前的功率，再除以两个声部的功率之和，统计比值 ≤0.5 的区间。仅在不增加新抵消区间、不降低最小比值且抵消总数减少时整句替换。优先选抵消数最少、最小比值最高的整句，同分按输入顺序。无改善或不适用时保留首个试听版本。对比音源故意从相差半周期开始，未验证默认设置或听感改善。

## --mixed · ユニゾンと和声の移行 / Harmony transitions / Transiciones de armonía / 和声过渡

[Fixture](../../../../../../examples/sdk/offline-singing/check_mixed_unison.py) · [CLI](../../../../../../examples/sdk/offline-singing/unison_mix.py) · 48 kHz · IPA · ja + es

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_mixed_unison.py mixed-demo
python examples/sdk/offline-singing/unison_mix.py --mixed audition-mixed mixed-demo/a/0 mixed-demo/a/p1 mixed-demo/a/1 mixed-demo/a/p3 mixed-demo/a/2 mixed-demo/a/p5 mixed-demo/a/3 mixed-demo/a/p7
~~~

~~~text
note             1    2  |  3      4       5  |  6    7
lead − lower     0    0  |  d      d       d  |  0    0   semitones
bend (cents)     ·    ·  |  ·   +30/−25    ·  |  ·    ·
~~~

| Case | d | BPM | Initial | ⅛ | ¹⁄₁₆ | max |
|---|---:|---|---:|---:|---:|---:|
| a | 3 | 160 → 200 | 5 | 0 | 0 | 0.436 dB |
| e | 7 | 240 → 200 | 6 | 6 | 2 | 0.579 dB |
| o | 12 | 160 → 200 | 4 | 2 | 2 | 0.085 dB |

`mixed-demo/a/from-0/compare.wav` · 0 → ⅞
`mixed-demo/e/fine-2/compare.wav` · ¼ → 13/16
`audition-mixed/unison.wav` · `audition-mixed/unison.json` · `mixed-unison-selection/1`

**日本語**　新規フォルダーを指定します。上の選択規則に加え、音高が異なるか片方でもピッチカーブがある音の子音と母音にはゲイン補正をかけず、各音素の RMS が基準から 1 dB 以内のテイクだけを許可します。これは作例の設定です。表は開始位相4通りでの打ち消し区間の延べ数と、保護区間の最大変化です。試験側で8候補を生成し、残った条件だけ中間の8候補を追加検査します。CLI は渡されたテイクだけを比較します。比較音源は基準、選択後の順に RMS を合わせました。自然さは未評価です。

**English** · Use new directories. In addition to the selection rules above, different pitches or a curve on either note exempt both consonants and vowels from gain trims. This example limits each protected phone’s RMS change to 1 dB from baseline. Counts sum flagged intervals over four starting phases. The last column gives the largest protected change. The fixture tries eight phases and tests eight intermediate phases only for unresolved cases. The CLI compares supplied takes only. Comparisons play the baseline then the selection at matched RMS. Naturalness is unassessed.

**Español** · Usa carpetas nuevas. Además de las reglas anteriores, si las alturas difieren o alguna nota tiene curva, se omite el ajuste de ganancia en consonantes y vocales. El ejemplo limita a 1 dB la variación RMS de cada fonema protegido respecto a la referencia. La tabla suma las cancelaciones de cuatro fases iniciales y muestra la variación máxima protegida. La prueba evalúa ocho fases y otras ocho intermedias solo en casos pendientes. La CLI compara las tomas recibidas. Se escucha primero la referencia y luego la selección con RMS igualado. No se ha evaluado la naturalidad.

**简体中文**　请使用新目录。除上述规则外，音高不同或任一音符带音高曲线时，辅音和元音均不调整增益。本例要求每个受保护音素相对于基准的 RMS 变化不超过 1 dB。表中汇总四种初始相位的抵消区间数，末列为受保护区间的最大变化。测试先比较八种相位，仅对仍有抵消的条件再试八种中间相位。命令行只比较提供的录音。试听文件先播放基准，再播放所选版本，已匹配 RMS。尚未评估自然度。

## --stops · 無声破裂音での接続 / Stop transition / Enlace en oclusivas / 清塞音处衔接

[Check](../../../../../../examples/sdk/offline-singing/check_stop_unison.py) · [CLI](../../../../../../examples/sdk/offline-singing/unison_mix.py) · `stop-unison-selection/1` · 48 kHz PCM16

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_stop_unison.py mixed-demo stops-demo
python examples/sdk/offline-singing/unison_mix.py --stops stops-preview mixed-demo/e/2 mixed-demo/e/0 mixed-demo/e/s9
~~~

~~~text
e-4   mi ma  | p [4 ms] | a …      0 → 9/16 cycles
o-2   … no   | k [4 ms] | a na     ¾ → 5/16 cycles
o-6   … no   | k [4 ms] | a na     ¾ → 5/16 cycles
~~~

`stops-demo/{e-4,o-2,o-6}/compare.wav` · RMS matched · `--mixed` → 0.5 s → `--stops`
`stops-preview/unison.json` · `wholeIndex` → `candidates` · `join.indices` → `candidates` · `[join.startFrame, join.endFrame)`

**日本語**　上の mixed-demo を使用します。下声部のテイクを、同じ /p t k/ の長さの約 2/3 の位置を中心に一度だけ切り替えます。192サンプル全てでテイク間の差が16以下のとき、滑らかな曲線でクロスフェードします。再合成したミックスで保護条件を満たし、最小比が下がらず、打ち消し区間が新たに発生せずに減った場合だけ採用します。接続時は元の候補と前後の候補を別々に記録します。12条件中3条件で接続し、残る9条件は従来のPCMと一致しました。打ち消し判定は4区間から0になりましたが、o-2 の /o/ の変化は約0.11 dBです。/t/ と聴感は未検証です。

**English** · Use mixed-demo above. Allow one smooth lower-stem crossfade centered two thirds through a shared /p t k/ if all 192 sample differences are ≤16 PCM units. Recheck the mix against the protected levels and require a strict subset of whole-take cancellations without lowering the minimum ratio. Joined reports identify the original choice and both source indices separately. Three of twelve cases joined, nine retained identical PCM. Flags fell from four to zero, but /o/ in o-2 changed by only about 0.11 dB. Listening and /t/ remain untested.

**Español** · Usa mixed-demo. Se permite un fundido suave en la voz inferior a dos tercios de una /p t k/ compartida si las 192 diferencias no superan 16 unidades PCM. La mezcla debe respetar los niveles protegidos y reducir cancelaciones sin crear otras ni bajar el mínimo. El informe separa el índice original y los dos usados en el enlace. Hubo tres enlaces en doce casos y nueve PCM idénticos. Las alertas pasaron de cuatro a cero, aunque /o/ en o-2 solo cambió unos 0,11 dB. Faltan la escucha y la prueba de /t/.

**简体中文**　使用上述 mixed-demo。仅在两声部对齐的 /p t k/ 约三分之二处允许下声部平滑交叉淡化一次，192 个采样点的差值均须不超过 16 个 PCM 单位。重新混音后须满足音量保护条件，最低比值不得降低，抵消区间须减少且不能新增。报告分别记录原选择及衔接前后的索引。12 种条件中 3 种发生衔接，另 9 种 PCM 完全相同。标记区间由 4 个减至 0 个，但 o-2 的 /o/ 仅变化约 0.11 dB。尚未验证 /t/ 或听感。

## --closure · 破裂前の接続 / Before release / Antes de la explosión / 爆破前衔接

[Check](../../../../../../examples/sdk/offline-singing/check_stop_routes.py) · [CLI](../../../../../../examples/sdk/offline-singing/unison_mix.py) · `closure-unison-selection/1` · 48 kHz PCM16

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_stop_routes.py closure-demo
python examples/sdk/offline-singing/unison_mix.py --closure closure-preview closure-demo/t/0 closure-demo/t/3
~~~

~~~text
mi mano、そのたね        /t/                        /a/
frame              44160   44784   44880          45600
lower take A         ├─────────┐      │              │
crossfade                      └─2 ms─┤              │
lower take B                          └── release ───┴── …
~~~

| Lead / lower | IPA | Phases | --mixed → --closure (≤ 0.5) | Joins |
|---|---|---:|---:|---:|
| extended / compact | t | 8 | 12 → 6 | 4 |
| compact / extended | t | 8 | 12 → 6 | 4 |
| extended / compact | m | 8 | 10 → 10 | 0 |

`closure-demo/checks/t-0/compare.wav` · `closure-demo/checks/reverse-0/compare.wav` · RMS matched · `--mixed` → 0.5 s → `--closure`

**日本語**　この作例の合成器は /p t k/ の後半で破裂します。前半末尾の96サンプルで両テイクの下声部が絶対値32以下、差が16以下の場合に限り、上記の保護条件で接続できます。破裂以降は後のテイクと全サンプル一致しました。表は8通りの基準位相にわたる打ち消し区間の延べ数です。「mi mano、そのまま」では接続せず、判定が残りました。別の合成器の破裂位置や自然さは未確認です。

**English** · This example renderer releases /p t k/ in the second half of the gate. Apply the guards above and require the last 96 samples of the first half to have absolute lower-stem values ≤32 in both takes and differences ≤16. All samples from release onward matched the second preview. Counts sum flagged intervals over eight baseline phases. The nasal control “mi mano、そのまま” retained its flags and had no joins. Release timing in other engines and perceived naturalness remain unverified.

**Español** · Este sintetizador produce la explosión de /p t k/ en la segunda mitad del fonema. Además de las condiciones anteriores, las últimas 96 muestras de la primera mitad de ambas voces inferiores deben tener magnitud ≤32 y diferencia ≤16. Desde la explosión, todas las muestras coincidieron con la segunda mezcla. Se suman los intervalos marcados en ocho fases de referencia. En «mi mano、そのまま» no hubo enlaces y persistieron las alertas. No se evaluaron otros motores ni la naturalidad percibida.

**简体中文**　本例合成器在 /p t k/ 的后半段产生爆破音。除上述保护条件外，前半段末尾 96 个采样点的两条低声部波形绝对值均须 ≤32，差值须 ≤16。从爆破开始，所有采样点均与后一混音一致。表中汇总八种基准相位的标记区间数。“mi mano、そのまま” 未衔接，原有标记保留。其他引擎的爆破时刻及听感自然度尚未验证。

## --shared · 摩擦音での接続 / Shared frication / Fricación común / 摩擦音衔接

[Check](../../../../../../examples/sdk/offline-singing/check_shared_unison.py) · [CLI](../../../../../../examples/sdk/offline-singing/unison_mix.py) · `shared-unison-selection/1` · 48 kHz PCM16

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_shared_unison.py shared-demo
python examples/sdk/offline-singing/unison_mix.py --shared shared-preview shared-demo/nasal/0 shared-demo/nasal/8
~~~

~~~text
nasal-0      mi mano     /s/                        /o/ …
frame                    34200    35223   35611   36000
0 cycles     ──────────────────────[═════════╪════════)
½ cycle                            [═════════╪════════)─────
                                        join.cutFrame
~~~

| Score | BPM | --mixed → --shared (≤ 0.5) | Joins / baselines |
|---|---|---:|---:|
| mi mano、そのまま | 160 → 200 | 10 → 2 | 6 / 8 |
| mi mano、さよなら | 200 → 160 | 7 → 4 | 2 / 8 |

`shared-demo/checks/nasal-0/compare.wav` · `shared-demo/checks/farewell-2/compare.wav` · RMS matched · `--mixed` → 0.5 s → `--shared`

**日本語**　下声部の2テイクで、同じ /s/ の中に96サンプル以上連続して完全一致する波形がある場合、最長の一致区間の中央で一度だけ切り替えます。上の保護条件を満たさなければ元の選択を維持します。JSON の startFrame と endFrame は一致区間の先頭と末尾の次を示します。各スコアで16候補を8通りの基準位相から比較しました。表は打ち消し判定の延べ数です。接続した8例の一致区間は100～777サンプルでした。自然さと歌詞の聞き取りは未評価です。

**English** · Switch the lower stem once at the midpoint of the longest bit-identical run within an aligned /s/ (minimum 96 samples). Keep the whole take if the guards above fail. JSON startFrame and endFrame delimit the shared interval, end exclusive. Counts sum flagged phones over eight baselines per score, each with 16 candidate phases. The eight joins shared 100–777 samples. Naturalness and intelligibility remain unassessed.

**Español** · La voz inferior cambia una sola vez en el centro del tramo idéntico más largo de /s/ (mínimo 96 muestras). Si no se cumplen las condiciones anteriores, se conserva la toma completa. En JSON, startFrame y endFrame delimitan el tramo común sin incluir el final. Se suman los fonemas marcados en ocho referencias por canción con 16 fases candidatas. Los ocho enlaces compartieron entre 100 y 777 muestras. No se evaluaron la naturalidad ni la inteligibilidad.

**简体中文**　仅在对齐的 /s/ 内两条低声部波形完全相同的最长连续区间中点切换一次，至少需要 96 个采样点。未满足上述保护条件时保留整段原选择。JSON 的 startFrame 和 endFrame 表示相同区间，右端不含。每首歌用八种基准相位分别比较 16 个候选，表中统计标记音素总数。八次衔接的相同区间为 100 至 777 个采样点。尚未评估自然度和歌词清晰度。
