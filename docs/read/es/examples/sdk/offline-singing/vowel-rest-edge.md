# /me/ · /mo/ · offline-singing/0.2 · --rest-edge

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/vowel-rest-edge.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/vowel-rest-edge.md) [![Español](../../../../../images/nav/lang-es.svg)](vowel-rest-edge.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/vowel-rest-edge.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/vowel-rest-edge.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_vowel_rest_edge.py) · [High vowels](high-mid-recovery.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python -B -X utf8 examples/sdk/offline-singing/check_vowel_rest_edge.py edge
~~~

~~~text
48 kHz, signed PCM16             100 ms rest / 725 ms rest
MIDI 79    30000 ──────── 34656 ─── 34800 |      39600 / 69600
                          taper 3 ms      |      next vowel
last sample before 100 ms rest    /me/             /mo/
compact                           −149 → 0         −107 → 0
extended                           −40 → 0         −218 → 0
~~~

## ja

参照CLIで `--legato` に `--rest-edge` を追加すると、フレーズ強弱を有効にせずに休符直前の母音の残響を抑えられます。PCM本体に続く無音がある場合に、母音末尾の最大3 msを使います。音符が連続する境界とPCM本体の終端に一致する語尾は対象外です。エンジンIDが変わるため再合成してください。

Windows x64、CPython 3.12.14。2音色で日本語「め」「も」の高音100 msを合成。休符を100 msから725 msに延ばすと、600 msの先読み範囲外でも無音を維持しました。48区間が通し合成と一致。主旋律を全体合成し下声を再利用した編集でも新規合成と一致しました。`edge/e/compare.html` と `edge/o/compare.html` で音量を揃えて比較できます。聴感、実DAW、リアルタイムは未評価です。

## en

Add `--rest-edge` to `--legato` in the reference CLI to taper residual vowel energy independently of phrase dynamics. Use at most 3 ms inside the vowel before silence in the PCM body. Contiguous gates and vowels ending exactly at the body end are excluded. Render anew for the changed engine ID.

Windows x64, CPython 3.12.14. Two profiles, Japanese /me/ and /mo/, 100 ms high note. Both 100 and 725 ms gaps stayed silent, including beyond the 600 ms lookahead. All 48 excerpts matched full renders. Rerendering the lead and reusing the lower stem matched fresh WAVs. Level-matched pairs in `edge/e/compare.html` and `edge/o/compare.html`. Listening, DAW and real-time use untested.

## es

Añada `--rest-edge` a `--legato` en la CLI de referencia para suavizar la energía residual sin activar la dinámica de frase. Se usan hasta 3 ms dentro de la vocal antes de un silencio en el cuerpo PCM. Se excluyen las notas contiguas y las vocales que terminan justo al final del cuerpo. Vuelva a sintetizar con el nuevo identificador del motor.

Windows x64, CPython 3.12.14. Dos perfiles, /me/ y /mo/ en japonés, nota aguda de 100 ms. Se conservaron los silencios de 100 y 725 ms incluso fuera de los 600 ms de anticipación. Los 48 fragmentos y la edición que reutilizó la voz grave coincidieron con la síntesis completa. Pares nivelados en `edge/e/compare.html` y `edge/o/compare.html`. Sin evaluación auditiva, DAW ni tiempo real.

## zh

在参考命令行中为 `--legato` 添加 `--rest-edge`，无需启用乐句力度即可减弱休止前的元音残响。若PCM主体内元音之后有静音，使用元音最后最多3毫秒进行渐弱。排除连续音符边界以及恰好在PCM主体末端结束的元音。引擎标识改变后需重新合成。

Windows x64、CPython 3.12.14。两种音色演唱日语 /me/ 和 /mo/，高音长100毫秒。100和725毫秒的休止均保持静音，即使后一音超出600毫秒前瞻范围。48个片段和复用低声部的编辑与完整合成一致。可在 `edge/e/compare.html` 和 `edge/o/compare.html` 比较音量匹配的样本。听感、DAW和实时运行尚未验证。
