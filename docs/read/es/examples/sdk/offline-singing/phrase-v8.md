# OSTF 6.0.0 · offline-singing/0.2 · --phrase-v8

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/phrase-v8.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/phrase-v8.md) [![Español](../../../../../images/nav/lang-es.svg)](phrase-v8.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/phrase-v8.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/phrase-v8.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · Machine-assisted translations

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Score generator and test](../../../../../../examples/sdk/offline-singing/check_phrase_v8.py) · [IPA choices](../../../../../../examples/sdk/offline-singing/wind_song.py) · [Host](../../../../../../examples/sdk/offline-singing/negotiate.py) · [v7](phrase-v7.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
py -3 examples/sdk/offline-singing/check_phrase_v8.py duet-v8
py -3 examples/sdk/offline-singing/check_phrase_v8.py duet-v8 --verify
```

A = `connected_singer(profile) + --phrase-v7` · B = `connected_singer(profile) + --phrase-v8`

```text
--phrase-v7 --short-vowels --brief-overlap --vowel-core --brief-nucleus
--vowel-rise --vowel-portamento --portamento-balance --fricative-z
--z-blend --z-slide --z-entry --z-opening --z-curve --z-anticipation
```

| 48 kHz · frame | 386400 | 389280 | 429000 | 429600 |
|---|---:|---:|---:|---:|
| extended IPA | y | ɛ | z | i |
| compact IPA | u | e | z | i |
| A max cents/frame | → | 0.750 | → | 700 |
| B max cents/frame | → | 0.3125 | → | 0.912 |

## Vibrato · 位相 · Fase · 相位

[Duet example](../../../../../../examples/sdk/offline-singing/duet_vibrato.py) · A `--phrase-v8` · B adds `--vibrato-phase -65` to the lower voice

```powershell
$env:PYTHONPATH="sdk/python/src"
py -3 examples/sdk/offline-singing/duet_vibrato.py duet-phase
py -3 examples/sdk/offline-singing/duet_vibrato.py duet-phase --verify
```

| Lower voice | /i/ start frame | A pitch correlation | B pitch correlation |
|---|---:|---:|---:|
| extended | 196800 | 0.926 | 0.069 |
| extended | 429600 | 0.953 | 0.116 |
| compact | 196800 | 0.919 | 0.051 |
| compact | 429600 | 0.948 | 0.097 |

JA · 上下声部の長音が同時に始まり終わる場合に、音程の揺れが重なりすぎない下声の位相を5度刻みで探す。指定カーブは除外し、選んだ位相は編集後も固定する。表は675 msの /i/ で発音後270～610 msに10 ms間隔で測ったPCMの音程偏差の相関。比較音源は全体が `duet-ab.wav`、語尾が `ending-ab.wav`。配役交換版は `-swap` 付き。数値は聴感評価ではない。

EN · The host searches in 5° steps for one lower phase that reduces shared pitch motion on aligned long vowels. It excludes written bends and pins the result across edits. The table correlates PCM pitch deviations every 10 ms from 270 to 610 ms into each 675 ms /i/. Full duet and ending files above also have swapped versions. Listening pending.

ES · El anfitrión busca en pasos de 5° una fase de la voz inferior que reduzca la coincidencia del vibrato en vocales largas alineadas. Excluye curvas escritas y conserva la fase al editar. La tabla compara las desviaciones de tono del PCM cada 10 ms entre 270 y 610 ms de cada /i/ de 675 ms. Hay audios completos y finales con ambos repartos. Sin evaluación auditiva.

ZH · 宿主按 5° 步长为起止对齐的长元音选择低声部相位，减少音高波动同步。排除手写曲线，编辑时保留所选相位。表中为每个 675 毫秒 /i/ 从第 270 到 610 毫秒每隔 10 毫秒测得的 PCM 音高偏差相关系数。提供两种分配的完整二重唱及尾音。尚未听评。

### Staggered /i/ · 48 kHz

[Test](../../../../../../examples/sdk/offline-singing/check_staggered_vibrato.py) · A `--phrase-v8` · B adds `--vibrato-phase -70` to the lower voice

```powershell
$env:PYTHONPATH="sdk/python/src"
py -3 examples/sdk/offline-singing/check_staggered_vibrato.py staggered-vibrato
py -3 examples/sdk/offline-singing/check_staggered_vibrato.py staggered-vibrato --verify
```

| Lead /i/ frames | Lower /i/ frames | Lower profile | A correlation | B correlation |
|---|---|---|---:|---:|
| 196800–229200 | 197400–228600 | extended | 0.699 | −0.396 |
| 429600–462000 | 429000–463200 | extended | 0.990 | 0.470 |
| 196800–229200 | 197400–228600 | compact | 0.687 | −0.412 |
| 429600–462000 | 429000–463200 | compact | 0.992 | 0.456 |

JA · 下声の /i/ を1回目は12.5 ms遅らせ、2回目は12.5 ms早めた。各声部の発音時刻を基準に揺れを計算し、共通区間が530 ms以上のとき、冒頭270 msと末尾60 msを除いて比較する。下声の位相は2回とも同じ。全体は `duet-ab.wav`、語尾は `ending-ab.wav`。配役交換版には `-swap` が付く。聴感は未評価。

EN · The lower /i/ starts 12.5 ms late, then 12.5 ms early. Each oscillator retains its own clock. For overlaps of at least 530 ms, skip the first 270 ms and last 60 ms of the intersection. Both endings use one lower phase. Matched duet and ending files above include swapped versions. Listening pending.

ES · La /i/ inferior entra 12,5 ms tarde y luego 12,5 ms antes. Cada oscilador conserva su reloj. Si coinciden al menos 530 ms, se excluyen los primeros 270 ms y los últimos 60 ms del tramo común. Ambos finales usan la misma fase inferior. Audios con niveles igualados y ambos repartos. Sin evaluación auditiva.

ZH · 低声部的 /i/ 第一次晚 12.5 毫秒，第二次早 12.5 毫秒。两声部各自保留原有振荡时钟。重叠至少 530 毫秒时，排除共同区间开头 270 毫秒和末尾 60 毫秒。两次低声部使用同一相位。提供两种歌手分配的音量匹配音频。尚未听评。

### Phrase offsets · フレーズ別の位相 · Fase por frase · 分乐句相位

[Test](../../../../../../examples/sdk/offline-singing/check_phrase_phase.py) · A `--vibrato-phase -70` · B `--phrase-vibrato-phase lite.lyric.phrase 135 --phrase-vibrato-phase repeat -95`

```powershell
$env:PYTHONPATH="sdk/python/src"
py -3 examples/sdk/offline-singing/check_phrase_phase.py phrase-phase
py -3 examples/sdk/offline-singing/check_phrase_phase.py phrase-phase --verify
```

| Lower profile | Phrase ID | A correlation | B correlation |
|---|---|---:|---:|
| extended | lite.lyric.phrase | −0.396 | −0.028 |
| extended | repeat | 0.4705 | 0.052 |
| compact | lite.lyric.phrase | −0.412 | −0.011 |
| compact | repeat | 0.456 | 0.035 |

JA · 歌詞の `phraseId` ごとに下声の位相を選択し、音符編集後も固定する。未指定は0度。自動ビブラート専用で、声部全体の位相や長音を連結する設定とは併用できない。音量を揃えた `duet-ab.wav` と `ending-ab.wav` は一律設定、フレーズ別の順。`-swap` は配役交換版。相関は音程の動きの指標で、聴感は未評価。

EN · Pin the lower phase by lyric `phraseId` across note edits. Unlisted phrases use 0°. Automatic vibrato only. Voice-wide phase and joined vibrato are incompatible. Matched duet and ending files compare a single offset with phrase offsets, also with swapped singers. Pitch correlation does not measure listening preference.

ES · La fase inferior se fija por `phraseId` al editar notas. Las frases sin ajuste usan 0°. Solo para vibrato automático, incompatible con la fase de voz completa y el vibrato enlazado. Los audios igualados comparan la fase única con fases por frase en ambos repartos. La correlación de tono no mide la preferencia auditiva.

ZH · 按歌词的 `phraseId` 固定低声部相位，编辑音符后保持不变。未指定的乐句采用 0°。仅用于自动颤音，不能与整声部相位或连音颤音同时使用。音量匹配的音频依次播放统一相位和分乐句相位，另有互换歌手版本。音高相关性不能代表听感偏好。

### Trio · 三声 · Trío · 三声部

[Three-voice example](../../../../../../examples/sdk/offline-singing/trio_vibrato.py) · A independent duet choices · B joint choice

```powershell
$env:PYTHONPATH="sdk/python/src"
py -3 examples/sdk/offline-singing/trio_vibrato.py trio-vibrato
py -3 examples/sdk/offline-singing/trio_vibrato.py trio-vibrato --verify
```

| Phrase | Compact singer | Lead/lower A → B | Lead/middle A → B | Lower/middle A → B |
|---|---|---:|---:|---:|
| 1 | lead | −0.028 → 0.499 | −0.086 → −0.484 | 0.993 → 0.514 |
| 2 | lead | 0.052 → 0.544 | 0.011 → 0.475 | 0.960 → −0.447 |
| 1 | lower | −0.011 → 0.485 | −0.092 → −0.479 | 0.992 → 0.533 |
| 2 | lower | 0.035 → 0.531 | 0.018 → 0.468 | 0.961 → −0.470 |

JA · 日仏混在の三声で、主旋律の波形を固定した。Aは下声と中声を主旋律に対して別々に調整し、Bはフレーズごとに5,184通りの位相を比較する。表は長音のPCMで測った音程偏差の相関。Bでは下声と中声の同期が弱まり、主旋律との相関の絶対値は増えた。音量を揃えた全体は `trio-ab.wav`、語尾は `ending-ab.wav`。上声と下声の配役交換版には `-swap` が付く。中声の編集では他の二声を再利用した。聴感は未評価。

EN · The Japanese/French trio keeps the lead PCM fixed. A adjusts each harmony against the lead separately. B compares 5,184 phase combinations per phrase. The table shows pitch deviation correlations measured in sustained PCM. B reduced harmony-to-harmony synchrony and increased absolute correlations with the lead. Matched full and ending clips above include a lead/lower swap. Editing the middle reused both other voices. Listening pending.

ES · El trío japonés/francés conserva el PCM de la melodía. A ajusta cada armonía por separado respecto a la melodía. B compara 5.184 combinaciones de fase por frase. La tabla muestra correlaciones del desvío de tono en el PCM sostenido. B redujo la sincronía entre las armonías y aumentó la correlación absoluta con la melodía. Hay audios igualados con ambos repartos. Al editar la voz media se reutilizaron las demás. Sin evaluación auditiva.

ZH · 日法三声部保持主旋律波形不变。A 将两个和声分别与主旋律比较，B 每个乐句比较 5,184 种相位组合。表中为持续音 PCM 音高偏差的相关系数。B 减弱了两个和声之间的同步，但与主旋律的相关性绝对值上升。提供音量匹配的全曲和尾音片段，以及互换高低声部歌手的版本。编辑中声部时复用另外两个声部。尚未听评。

## ja

日仏混在の18音を変奏付きで繰り返し、各声部に36音を配置した。上の表は2回目の「tu es」と「musique」で測った声帯音源の最大隣接音程差。/z/ はノートより600フレーム先行する。両声部のPCMは21600フレームから始まり、本体444000フレームに余韻480フレームが続く。

`wind.ostf` の音量を揃えた比較は `duet-ab.wav` と配役交換版 `duet-swap-ab.wav`。A、0.5秒の無音、Bの順。compact はスコアに記した代替発音を使う。選択なしでは18件の未対応音素を診断する。`edit.ostf` は上声の2回目の「es」を2半音上げる。上声を331680フレームから再合成し、下声を再利用した結果は全体合成と一致した。試聴、他言語、外部製品、リアルタイム処理は未検証。

## en

Each voice repeats an 18-note Japanese/French phrase with variations. The table measures adjacent source pitch steps in the second “tu es” and “musique”. /z/ leads its note by 600 frames. Both stems start at frame 21600 with 444000 body frames and a 480-frame tail.

The two level-matched files above play A, 0.5 s silence and B with opposite casting. Without the authored alternatives, compact reports 18 unsupported events. Raising the second lead “es” by two semitones and resuming at frame 331680 with the lower voice reused matched a fresh render. Listening, other languages, external products and realtime processing remain untested.

## es

Cada voz repite con variaciones una frase de 18 notas en japonés y francés. La tabla mide los saltos de tono de la fuente en la segunda aparición de «tu es» y «musique». La /z/ se adelanta 600 muestras. Las dos voces comienzan en la muestra 21600 y duran 444000 muestras más 480 de cola.

Los archivos con ambos repartos reproducen A, 0,5 s de silencio y B con niveles igualados. Sin alternativas escritas, compact señala 18 eventos no admitidos. Al subir dos semitonos el segundo «es» de la voz principal, reanudar desde 331680 y reutilizar la voz inferior se obtuvo el mismo resultado que al sintetizar todo. Sin evaluación auditiva ni pruebas con otros idiomas, productos externos o en tiempo real.

## zh

每个声部将 18 个音符的日法混合乐句变奏重复一次。表格列出第二次唱到“tu es”和“musique”时声源音高的最大相邻变化。/z/ 比音符提前 600 帧。两声部均从第 21600 帧开始，主体 444000 帧，尾音 480 帧。

两种歌手分配的音量匹配文件均按 A、静音 0.5 秒、B 播放。未选择预写的替代发音时，compact 报告 18 个不支持的事件。将主声部第二个“es”升高两个半音，从第 331680 帧恢复合成并复用低声部，结果与完整合成一致。尚未听评，也未测试其他语言、外部产品或实时处理。
