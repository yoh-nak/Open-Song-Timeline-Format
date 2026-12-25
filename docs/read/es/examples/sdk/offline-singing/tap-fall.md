# Sirena · offline-singing/0.2 · --tap-fall

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/tap-fall.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/tap-fall.md) [![Español](../../../../../images/nav/lang-es.svg)](tap-fall.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/tap-fall.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/tap-fall.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Pitch](wide-tap-slide.md) · [Test](../../../../../../examples/sdk/offline-singing/check_tap_fall.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python -B -X utf8 examples/sdk/offline-singing/check_upper_rest_e.py original
python -B -X utf8 examples/sdk/offline-singing/check_fast_si.py original sirena
python -B -X utf8 examples/sdk/offline-singing/check_short_si.py sirena short-si
python -B -X utf8 examples/sdk/offline-singing/check_wide_tap_slide.py short-si fall
python -B -X utf8 examples/sdk/offline-singing/check_tap_fall.py fall balance
~~~

~~~text
48 kHz      /ɾ/ | /e/  +20 ms       +50      +64       +90 ms
frame    282353 | onset |             |       body       |
                |<--- gain envelope --------->|
RMS (0–20 ms) minus RMS (50–90 ms)     off      on
lead                                 +0.540   +0.243 dB
lower                                +0.521   +0.234 dB
~~~

## ja

参照CLIで `--wide-tap-slide` に `--tap-fall` を追加します。下降が900セントを超える連続した IPA /ɾ/ の後で、90 msを超える母音の冒頭が持続部より0.2 dB以上強いとき、最初の64 msだけ最大1.2 dB抑えます。先読みは120 ms増えます。状態形式に `+tap-fall/1` が付くため以前のキャッシュは再利用できません。

Windows x64、CPython 3.12.14。日西混在の二声で /e/ の外側と64 ms以降は元のPCMと一致。12区間と下声の部分編集で通し合成と一致しました。`balance/focus/compare.html` で音量を揃えて比較できます。聴感、実DAW、リアルタイムは未評価です。

## en

Add `--tap-fall` to `--wide-tap-slide` in the reference CLI. After a connected IPA /ɾ/ descent over 900 cents, trim at most 1.2 dB in the first 64 ms of vowels longer than 90 ms when onset exceeds body by over 0.2 dB. Allow 120 ms more lookahead. Rebuild caches for `+tap-fall/1`.

Windows x64, CPython 3.12.14, Japanese/Spanish duet. PCM outside the first 64 ms of /e/ stayed identical. Twelve excerpts and a partial lower edit matched full renders. Compare level-matched pairs in `balance/focus/compare.html`. Listening, DAW and real-time use remain untested.

## es

Añada `--tap-fall` a `--wide-tap-slide` en la CLI de referencia. Tras un descenso ligado de más de 900 cents en /ɾ/ IPA, se atenúan hasta 1,2 dB los primeros 64 ms de vocales de más de 90 ms si el inicio supera al cuerpo en más de 0,2 dB. Se necesitan 120 ms más de anticipación. Regenere la caché para `+tap-fall/1`.

Windows x64, CPython 3.12.14, dúo en japonés y español. El PCM fuera de los primeros 64 ms de /e/ quedó idéntico. Doce fragmentos y una edición parcial de la voz grave coincidieron con la síntesis completa. Compare los pares nivelados en `balance/focus/compare.html`. Sin evaluación auditiva, DAW ni tiempo real.

## zh

在参考命令行中为 `--wide-tap-slide` 添加 `--tap-fall`。连续 IPA /ɾ/ 下行超过900音分后，若元音长于90毫秒且起音比持续段高出0.2 dB以上，仅在前64毫秒内最多衰减1.2 dB。前瞻增加120毫秒。请为 `+tap-fall/1` 重建缓存。

Windows x64、CPython 3.12.14、日语和西班牙语二声部测试中，/e/ 前64毫秒以外的PCM保持一致。12个片段和低声部局部编辑与完整合成一致。在 `balance/focus/compare.html` 比较等响度样本。尚未验证听感、DAW或实时运行。
