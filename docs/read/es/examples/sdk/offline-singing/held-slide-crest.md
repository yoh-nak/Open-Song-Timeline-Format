# /me/ · /mo/ · offline-singing/0.2 · --held-slide-crest

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/held-slide-crest.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/held-slide-crest.md) [![Español](../../../../../images/nav/lang-es.svg)](held-slide-crest.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/held-slide-crest.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/held-slide-crest.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_held_slide_crest.py) · [Level](held-slide-level.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python -B -X utf8 examples/sdk/offline-singing/check_held_slide_crest.py crest
~~~

~~~text
48 kHz, MIDI 66 → 79 → 66, 120 → 60 BPM
10 ms RMS peak above the louder endpoint (dB), 2 ms hop
                   rise             fall
                   off → on         off → on
compact  /me/      3.23 → 1.51      5.63 → 1.75
extended /me/      2.47 → 1.58      4.41 → 1.40
compact  /mo/      3.09 → 1.52      5.50 → 1.64
extended /mo/      2.58 → 1.60      4.69 → 1.35
~~~

## ja

参照CLIで `--held-slide-level` に `--held-slide-crest` を追加します。広い音程移行の両端のうち強いほうを基準に、1.25 dBを超える突出を最大4 dB抑えます。判定は窓の端を軽くした10 ms平均、表は独立した10 msの単純平均によるRMS測定です。エンジンIDが変わるため再合成してください。

Windows x64、CPython 3.12.14。日本語「め」「も」の2音色で発振音程が変わらず、途中再開8区間のPCMと状態が一致しました。合成リクエストの母音だけを置き換えた試験では、両音色の /a i u/ はPCMが変わりませんでした。`crest/e/compare.html` と `crest/o/compare.html` で音量を揃えて比較できます。聴感、実DAW、リアルタイムは未評価です。

## en

Add `--held-slide-crest` to `--held-slide-level` in the reference CLI. Trim peaks over 1.25 dB above the louder slide endpoint by at most 4 dB. Detection uses tapered 10 ms windows and the independent table uses rectangular RMS windows. Render anew for the changed engine ID.

Windows x64, CPython 3.12.14. Two profiles, Japanese /me/ and /mo/. Oscillator pitch stayed identical and eight resumes matched PCM and state. Renderer-only substitutions of /a i u/ preserved PCM in both profiles. Level-matched pairs in `crest/e/compare.html` and `crest/o/compare.html`. Listening, DAW and real-time use untested.

## es

Añada `--held-slide-crest` a `--held-slide-level` en la CLI de referencia. Se atenúan hasta 4 dB los picos que superan en más de 1,25 dB el extremo más fuerte. Se usan ventanas ponderadas de 10 ms para detectar y ventanas rectangulares para medir el RMS de la tabla. Vuelva a sintetizar con el nuevo identificador del motor.

Windows x64, CPython 3.12.14. Dos perfiles, /me/ y /mo/ en japonés. Frecuencia idéntica y ocho reanudaciones con PCM y estado iguales. Sustituir solo las vocales por /a i u/ en el motor conservó el PCM en ambos perfiles. Pares nivelados en `crest/e/compare.html` y `crest/o/compare.html`. Sin evaluación auditiva, DAW ni tiempo real.

## zh

在参考命令行中为 `--held-slide-level` 添加 `--held-slide-crest`。以滑音两端较强的一端为基准，对高出1.25 dB以上的峰值最多衰减4 dB。检测采用10毫秒加权窗，表中独立的RMS测量采用矩形窗。引擎标识改变后需重新合成。

Windows x64、CPython 3.12.14。两种音色演唱日语 /me/ 和 /mo/。振荡器频率保持一致，8次恢复的PCM和状态一致。在渲染器中仅替换为 /a i u/ 时，两种音色的PCM均未改变。可在 `crest/e/compare.html` 和 `crest/o/compare.html` 比较音量匹配的样本。尚未验证听感、DAW和实时运行。
