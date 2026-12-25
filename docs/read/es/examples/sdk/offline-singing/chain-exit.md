# sí 雨 y · offline-singing/0.2 · --short-rest + --rest-edge

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/chain-exit.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/chain-exit.md) [![Español](../../../../../images/nav/lang-es.svg)](chain-exit.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/chain-exit.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/chain-exit.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Host](../../../../../../examples/sdk/offline-singing/check_chain_exit.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Range requests](../../../../../../examples/sdk/offline-singing/checkpoint_excerpt.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python -B -X utf8 examples/sdk/offline-singing/check_chain_exit.py exit-test
~~~

~~~text
Windows x64 · CPython 3.12.14 · 48 kHz · s16le
             E−480          E−144          E              E+480
               | 336 frames   | 144 frames | 480 silent    |
             BPM      E (exclusive)    sample[E−1]    sample[E]
extended     100      117840            21 → 0            0
              90      118000             7 → 0            0
compact      100      117840           −84 → 0            0
              90      118000            29 → 0            0
exit-test/compare.html
exit-test/{extended,compact}/{revised,edit}-exit/
~~~

## ja

[短い母音の連続](quick-recovery.md#ja) で、主旋律がコーラスより先に終わる例です。既存の `--short-rest` に `--rest-edge` を加え、後続音符がなくてもPCM本体に休符がある場合に母音の最後の3 msを減衰させます。エンジンIDが変わるので再合成します。既定動作と先読み量は変わりません。

Eは主旋律の発音終了フレームです。外部プロセスで各条件の3区間をつなぎ、全曲合成とのバイト一致を確認しました。別に語尾と休符を含む9000フレームも保存します。テンポ編集後の2声部とミックスも新規合成と一致しました。比較試聴、言語別の明瞭度、実DAWとリアルタイムは未評価です。

## en

In the [short vowel chain](quick-recovery.md#en) the lead ends before the chorus. Combine existing `--short-rest` and `--rest-edge` to taper the last 3 ms when the PCM body includes silence after the last vowel. Render again under the new engine ID. Defaults and lookahead stay unchanged.

E is the exclusive lead gate end. Three adjacent external process excerpts per case joined byte-for-byte to the full render. A separate 9000-frame clip spans the exit. Both edited stems and mix matched fresh renders. Matched listening, intelligibility, DAW and real-time use remain untested.

## es

En la [cadena de vocales](quick-recovery.md#es) la voz principal termina antes del coro. Combine las opciones existentes `--short-rest` y `--rest-edge` para atenuar los últimos 3 ms si el PCM incluye silencio tras la última vocal. Vuelva a sintetizar con el nuevo ID. Se mantienen los valores predeterminados y la anticipación.

E es el fin exclusivo de la vocal. En cada caso los tres fragmentos del proceso externo unidos coincidieron byte por byte con la síntesis completa. Se guardan también 9000 cuadros del final. Ambas voces editadas y la mezcla coincidieron con la síntesis nueva. Faltan pruebas de escucha nivelada, inteligibilidad, DAW y tiempo real.

## zh

在[连续短元音](quick-recovery.md#zh)中，主唱先于和声结束。组合已有的 `--short-rest` 和 `--rest-edge`，当PCM主体在末尾元音后包含静音时，衰减最后3 ms。引擎ID变化后需重新合成。默认行为和前瞻长度不变。

E为主唱元音结束位置，不含该帧。每种条件下外部进程的三个相邻片段拼接后均与完整合成逐字节一致。另存含结尾和静音的9000帧片段。变速后的两个声部和混音与重新合成一致。尚未评估等响度试听、语言清晰度、实际DAW和实时运行。
