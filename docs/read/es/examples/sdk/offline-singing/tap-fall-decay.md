# Sirena · offline-singing/0.2 · --tap-fall-decay

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/tap-fall-decay.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/tap-fall-decay.md) [![Español](../../../../../images/nav/lang-es.svg)](tap-fall-decay.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/tap-fall-decay.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/tap-fall-decay.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Onset](tap-fall.md) · [Test](../../../../../../examples/sdk/offline-singing/check_tap_fall_decay.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python -B -X utf8 examples/sdk/offline-singing/check_upper_rest_e.py original
python -B -X utf8 examples/sdk/offline-singing/check_fast_si.py original sirena
python -B -X utf8 examples/sdk/offline-singing/check_short_si.py sirena short-si
python -B -X utf8 examples/sdk/offline-singing/check_wide_tap_slide.py short-si fall
python -B -X utf8 examples/sdk/offline-singing/check_tap_fall_decay.py fall slow
~~~

~~~text
48 kHz   /ɾ/ | vowel at frame 312697      72 → 104 BPM
             | 0–20 ms | 20–40 ms | ... | 50–90 ms reference
Lead, dB relative to reference    --tap-fall     + --tap-fall-decay
/i/                             +0.580 −0.589      +0.240 −0.007
/u/                             +0.381 −0.345      +0.280 +0.045
~~~

## ja

参照CLIの `--tap-fall` に `--tap-fall-decay` を追加します。下降後の母音が急速に弱まった場合、補正を早く戻して音量の谷を抑えます。抑制は最大2.4 dB、最初の64 ms以内です。エンジンIDが変わるため再合成してください。先読みと状態形式は同じです。

Windows x64、CPython 3.12.14。日西混在のスコアでスペイン語部分を5母音に置き換えた発音試験です。主旋律の /i/ と /u/ 以外の8音はPCMが一致しました。/i/ の12区間と下声の部分編集も通し合成と一致しました。`slow/i/focus/compare.html` で音量を揃えて比較できます。自然さ、実DAW、リアルタイムは未評価です。

## en

Add `--tap-fall-decay` to `--tap-fall` in the reference CLI to release attenuation sooner on rapidly fading vowels after descending taps. Limit attenuation to 2.4 dB within 64 ms. Render anew for the changed engine ID. Lookahead and checkpoint format stay unchanged.

Windows x64, CPython 3.12.14. Five phonetic substitutions in the Spanish part of a Japanese/Spanish duet. Eight of ten stems stayed identical, except lead /i/ and /u/. Twelve /i/ excerpts and a partial lower edit matched full renders. Compare level-matched audio in `slow/i/focus/compare.html`. Listening, DAW and real-time use remain untested.

## es

Añada `--tap-fall-decay` a `--tap-fall` en la CLI de referencia para retirar antes la atenuación cuando la vocal decae rápidamente tras un descenso. Máximo de 2,4 dB en los primeros 64 ms. Vuelva a sintetizar por el cambio de identificador del motor. Se mantienen la anticipación y el formato de estado.

Windows x64, CPython 3.12.14. Cinco sustituciones fonéticas en la parte española de un dúo japonés y español. Ocho pistas idénticas, salvo /i/ y /u/ de la voz principal. Doce fragmentos de /i/ y una edición parcial de la voz grave coincidieron con la síntesis completa. Compare los pares nivelados en `slow/i/focus/compare.html`. Sin evaluación auditiva, DAW ni tiempo real.

## zh

在参考命令行中为 `--tap-fall` 添加 `--tap-fall-decay`。下行后元音快速减弱时提前恢复增益，在前64毫秒内最多衰减2.4 dB。引擎标识改变，需重新合成。前瞻和检查点格式保持不变。

Windows x64、CPython 3.12.14。在日语和西班牙语二声部的西语部分替换五个元音进行发音测试。除主旋律 /i/ 和 /u/ 外，其余八条音轨的PCM一致。/i/ 的12个片段和低声部局部编辑与完整合成一致。可在 `slow/i/focus/compare.html` 比较音量匹配的样本。听感、DAW和实时运行尚未验证。
