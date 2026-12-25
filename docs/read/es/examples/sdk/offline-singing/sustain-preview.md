# offline-singing/0.2 · sustain_preview.py

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/sustain-preview.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/sustain-preview.md) [![Español](../../../../../images/nav/lang-es.svg)](sustain-preview.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/sustain-preview.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/sustain-preview.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Score preview](../../../../../../examples/sdk/offline-singing/sustain_preview.py) · [PCM test](../../../../../../examples/sdk/offline-singing/check_sustain_preview.py) · [Receiver test](../../../../../../examples/sdk/offline-singing/check_sustain_receiver.py) · [Receiver](../../../../../../examples/sdk/offline-singing/receive_transfer.mjs)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/sustain_preview.py" sustain
python -B -X utf8 "$d/check_sustain_preview.py" sustain
python -B -X utf8 "$d/check_sustain_receiver.py" sustain
~~~

~~~text
Windows x64 · CPython 3.12.14 · Node 24.19.0 · TypeScript SDK 1.1.27
sustain/{A,B}/{plain,moving}.wav · 248019 frames · 48 kHz mono · RMS 2048 ± 0.1
A = extended lead + compact lower    B = compact lead + extended lower
tempo BPM       75     54.5     63.75    55
absolute frame  33600  57600    110444   189503   215685  228776  281139
                | /s/  |        |        |        | rest  |       | tail
vowel time       0   200 ms    380 ms             180 ms before end   60 ms
vibrato          0   rise      full depth         fall                0
|estimated F0 − requested pitch| cents · 52 measurements per stem
                A lead     A lower     B lead     B lower
mean            0.194      0.186       0.246      0.307
max             0.603      0.440       0.741      0.726
~~~

## ja

[母音間の音量差](duet-vowel-gain.md#ja)

[歌い出しの息](steady-entry.md#ja)を使う2声の比較です。mixed.ostf の試聴コピーにテンポ変更と休符を設定します。plain は音符間の移行付き、moving はさらに600ミリ秒以上の母音に遅れてビブラートを加えた版です。主旋律は最大17セント、下声は13セントです。元の指定を保ち、追加分はクリップ基準の pitchCurves に記録します。

音程は各声部4音の開始300〜600ミリ秒を25ミリ秒間隔で測りました。全4声部で差分合成が全体合成と一致しました。moving.ostfp は同じスコアを従来の受信用音源で別途合成したものです。受信例のアーカイブと展開後の上限は singing-transfer/2 のみ各3,000,000バイト、/1 は各2,000,000バイトです。6区間を結合し両声部の保存PCM本体と一致しました。聴感、言語別明瞭度、実機DAW、リアルタイムは未評価です。

## en

[Vowel levels](duet-vowel-gain.md#en)

Compare the [breath onset](steady-entry.md#en) duet using a copy of mixed.ostf with tempo changes and a rest. Both versions include pitch approaches. Moving adds delayed vibrato on vowels with at least 600 ms available, up to 17 cents on lead and 13 on lower. Original curves remain intact. Added pitchCurves use clip-relative ticks.

Samples cover 300–600 ms every 25 ms on four notes per stem. All four partial renders matched full PCM. The moving.ostfp receiver fixture renders the same score separately with the original transfer engine. Only singing-transfer/2 raises archive and expanded limits to 3,000,000 bytes each. Both remain 2,000,000 for /1. Six windows rejoined both stored PCM bodies exactly. Listening, language intelligibility, DAWs and real-time use remain untested.

## es

[Nivel de vocales](duet-vowel-gain.md#es)

Compare el [inicio con aire](steady-entry.md#es) en una copia de mixed.ostf con cambios de tempo y silencio. Ambas versiones incluyen transiciones. Moving añade vibrato retardado a vocales con al menos 600 ms disponibles, hasta 17 cents arriba y 13 abajo. Conserva las curvas originales y usa ticks relativos al clip en pitchCurves.

Se midieron cuatro notas por voz cada 25 ms entre 300 y 600 ms. Las cuatro síntesis parciales coincidieron con el PCM completo. moving.ostfp usa el mismo archivo fuente con el motor original de transferencia. Solo singing-transfer/2 eleva los límites de archivo y datos expandidos a 3 000 000 bytes cada uno. /1 conserva 2 000 000. Seis intervalos reconstruyeron ambas voces guardadas. Sin evaluar escucha, inteligibilidad por idioma, DAW ni tiempo real.

## zh

[元音音量](duet-vowel-gain.md#zh)

使用含变速和休止的 mixed.ostf 副本比较[气声起音](steady-entry.md#zh)。两版均有音高过渡。moving 在可用时长至少600毫秒的元音中加入延迟颤音，主声部最多17音分，下声部13音分。保留原曲线，新增 pitchCurves 使用片段相对 tick。

每声部四个音符从300至600毫秒每25毫秒测一次。四份局部合成 PCM 均与完整合成一致。moving.ostfp 由原传输引擎用同一输入另行合成。仅 singing-transfer/2 归档和解压上限各增至3,000,000字节，/1 保持各2,000,000字节。六个选区拼接后与两份保存 PCM 主体一致。尚未评估听感、各语言清晰度、实际 DAW 和实时运行。
