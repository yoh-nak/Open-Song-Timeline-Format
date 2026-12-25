# 48 kHz · ɯ → mi · i → no

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/sea-links.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/sea-links.md) [![Español](../../../../../images/nav/lang-es.svg)](sea-links.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/sea-links.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/sea-links.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [WAV test](../../../../../../examples/sdk/offline-singing/check_sea_links.py) · [Pitch](../../../../../../examples/sdk/offline-singing/check_cast_nasal_curve.py) · [Tempo](../../../../../../examples/sdk/offline-singing/check_nasal_tempo.py) · [CLI](../../../../../../examples/sdk/offline-singing/clap/render_voice.py) · [Worker](../../../../../../examples/sdk/offline-singing/cast_worker.py) · [CLAP build](clap/README.md) · [24 kHz](../singing/nasal-links.md)

Machine-assisted translations · 機械翻訳支援あり · Traducción asistida · 机器辅助翻译

~~~powershell
$env:PYTHONPATH = "sdk/python/src"
python -B -X utf8 examples/sdk/offline-singing/check_sea_links.py build/sea-links-105
python -B -X utf8 examples/sdk/offline-singing/check_cast_nasal_curve.py
python -B -X utf8 examples/sdk/offline-singing/check_cast_nasal_curve.py build/singing-clap-207
# Optional, with the CLAP probe built first
python -B -X utf8 examples/sdk/offline-singing/check_sea_links.py build/sea-links-probe build/singing-clap-demo
python -I -B -X utf8 examples/sdk/offline-singing/clap/render_voice.py --score build/sea-links-105/sea.ostf --voice voice.lead --singer extended --nasal-links --output build/sea-links-105/take.ostfpcm
~~~

| 青い海の上 · 96 BPM · Δ RMS (dB) | /m/ 2.500 s basic | linked | /n/ 3.125 s basic | linked |
|---|---:|---:|---:|---:|
| extended | −5.783 | −4.922 | −2.029 | −2.127 |
| compact-wide | −7.154 | −6.274 | −3.168 | −3.308 |
| alto.formants.json | −5.324 | −4.476 | −1.062 | −1.142 |

## en

For pre-note IPA /m/ and /n/, use `clap/render_voice.py --nasal-curve` or `cast_worker.py --nasal-curve --pin-profile`. This includes links. Echo the advertised renderProfile with each request. The default pickup uses pickup-default.nasals-curve/1. The 48 kHz reference engine connects authored pitch across the consonant, unlike the 24 kHz preview’s final 24 ms. In two mixed.ostf tests the CLI matched the worker at [102000,111000). The final 16 ms window centered 400 frames before the vowel measured +92.66 cents (extended /m/, target +100) and −100.01 (compact-wide /n/, target −100). Switching only the lead to the pinned alto.formants.json bank left lower PCM identical. At 400 frames before and 500 after vowel onset, /m/ measured +91.71 and +100.03 cents, /n/ −99.00 and −99.89. A wrong bank digest was rejected. With the native build directory argument, the CLAP reference host compared both parts in [103200,109920) to the longer window at 44.1/48/96 kHz. All six comparisons matched. No listening or commercial DAW test.

Start either render_voice.py or cast_worker.py with --nasal-links to select the reference engine's m/n support, closure, blend, balance and pitch slide. The persistent worker applies this option to all local reference routes. It changes engine capabilities and request IDs. Regenerate approved renders for the new settings before hybrid reuse. Without the flag the previous inventory still diagnoses both events. The score uses explicit timed IPA, not automatic reading. The 24 kHz example uses a separate per-boundary control.

Compare basic and linked WAVs within each singer. Basic enables just m/n. Both use the same eight pitches and kana as the preview and the same explicit 108-tick consonants within this test. Each 48 kHz file has 240480 samples including tail and RMS 3000. The table compares the central 10 ms with the mean RMS 20–40 ms to either side. The dip decreased for m and increased slightly for n. Period estimates at −35, +15 and +100 ms were within 5 cents of the respective notes. These points do not establish the quality of the entire glide.

Windows x64 CPython 3.12.14. Two 9600-frame seeks reused the full signal. Raising the sixth note one semitone produced a partial render equal to a fresh render. Switching singer and bank matched fresh packets. The extended packet passed independent C++17 CLAP playback at 44.1/48/96 kHz. No listening, commercial DAW or live test.

## ja

ノートに先行するIPAの /m/・/n/ には `clap/render_voice.py --nasal-curve` または `cast_worker.py --nasal-curve --pin-profile` を使います。鼻音接続も有効になります。各要求に起動時の renderProfile をそのまま添えてください。通常の先行発音設定では pickup-default.nasals-curve/1 です。48 kHzでは子音を通してピッチをつなぎます。24 kHz試聴版の補正は末尾最大24 msです。mixed.ostf 派生2例で [102000,111000) のCLIとワーカーのPCMが一致しました。母音開始400フレーム前を中心とする16 msの推定値は extended /m/ が＋92.66セント（目標＋100）、compact-wide /n/ が−100.01セント（目標−100）でした。主声部だけをハッシュで指定した alto.formants.json に替えても下声部のPCMは変わりませんでした。母音開始の400フレーム前と500フレーム後で /m/ は＋91.71、＋100.03セント、/n/ は−99.00、−99.89セントでした。音源ハッシュの不一致は拒否しました。ビルド先を引数に指定し、CLAP参照ホストで2声部の [103200,109920) と長い区間の同じ位置を比較しました。44.1・48・96 kHzの計6例で出力が一致しました。試聴と市販DAWは未検証です。

render_voice.py または cast_worker.py の起動時に --nasal-links を指定すると、参照エンジンの /m/ と /n/、閉鎖と開放、音量調整、音程移行を有効にします。継続ワーカーでは全ローカル経路に適用します。合成要求の識別子が変わるため、保存音声と併用するときは同じ設定で確認済み音声を作り直します。省略時は従来どおり両音素を未対応と診断します。発音時刻付きIPAを使い、自動読みは行いません。24 kHz版とは設定の単位も処理も異なります。

歌手ごとに basic と linked を比較します。basic は鼻音の発音だけを有効にした版です。前回の8音と同じ音高・読みで、今回は両版とも子音を108ティックに固定しました。WAVは余韻込み240,480フレーム、実効値3000です。境界前後5ミリ秒と両側20〜40ミリ秒の平均実効値を比較すると、/m/ の落ち込みは減り、/n/ はわずかに増えました。境界の35ミリ秒前と15・100ミリ秒後の音程推定値は各ノートの±5セント以内でした。音程移行全体の自然さを示す値ではありません。

Windows x64で2区間を再利用し、6音目を半音上げた部分再合成と歌手・音源変更後の出力が新規合成と一致しました。extended は独立したCLAPホストで44.1・48・96 kHzを確認しました。聴感・市販DAW・実時間動作は未検証です。

## es

Para /m/ y /n/ antes de la nota, use `clap/render_voice.py --nasal-curve` o `cast_worker.py --nasal-curve --pin-profile`. Incluye los enlaces. Devuelva renderProfile en cada solicitud (pickup-default.nasals-curve/1 por defecto). A 48 kHz se enlaza el tono durante la consonante y a 24 kHz en los últimos 24 ms como máximo. En dos casos de mixed.ostf coincidió el PCM de CLI y proceso en [102000,111000). En 16 ms centrados 400 muestras antes de la vocal se midieron +92,66 cents (extended /m/, objetivo +100) y −100,01 (compact-wide /n/, objetivo −100). Al cambiar solo la voz principal al banco alto.formants.json verificado, el PCM inferior quedó idéntico. A 400 muestras antes y 500 después de la vocal, /m/ dio +91,71 y +100,03 cents y /n/ −99,00 y −99,89. Se rechazó un hash incorrecto. Con el directorio de compilación, el anfitrión CLAP comparó ambas voces en [103200,109920) con el tramo largo a 44,1/48/96 kHz. Coincidieron los seis casos. Sin escucha ni DAW comercial.

Use --nasal-links al iniciar el proceso o la CLI para activar las nasales m/n, el cierre, la apertura y el cambio de tono en las rutas locales de referencia. Cambian los identificadores de solicitud. Vuelva a generar el audio aprobado para uso híbrido. Sin la opción se mantiene el diagnóstico anterior. Se requiere AFI temporizado. Compare los WAV basic y linked del mismo cantante a RMS 3000. La caída central de 10 ms disminuyó en m y aumentó ligeramente en n. En Windows x64 coincidieron los dos tramos y la edición parcial con la síntesis completa. CLAP probado con extended a 44,1/48/96 kHz. Sin evaluación auditiva ni DAW comercial.

## zh

音符前的IPA /m/ 和 /n/ 可用 `clap/render_voice.py --nasal-curve` 或 `cast_worker.py --nasal-curve --pin-profile`，已包含鼻音连接。每次请求原样返回启动时的 renderProfile，默认起音配置为 pickup-default.nasals-curve/1。48 kHz沿辅音衔接音高，24 kHz预览只调整最后最多24 ms。两例 mixed.ostf 派生测试中，CLI与常驻进程在 [102000,111000) 的PCM一致。元音开始前400帧处的16 ms窗口测得 extended /m/ ＋92.66音分（目标＋100），compact-wide /n/ −100.01音分（目标−100）。仅将主声部切换到经哈希核对的 alto.formants.json，低声部PCM保持一致。元音开始前400帧与后500帧，/m/ 为＋91.71、＋100.03音分，/n/ 为−99.00、−99.89音分。错误的音源哈希被拒绝。传入构建目录后，CLAP参考宿主在44.1/48/96 kHz比较两个声部的 [103200,109920) 与长区间相同位置，六例一致。尚未听评或测试商业DAW。

启动命令行工具或工作进程时添加 --nasal-links，可为本地参考引擎启用 m/n、闭合、开放和音高过渡。请求标识会变化，混合回放前请重新生成并确认音频。省略时保留原有诊断。需要带时间的 IPA。比较同一歌手 RMS 3000 的 basic 与 linked 音频。中心10毫秒的音量下降在 m 处减小，在 n 处略有增加。Windows x64 两个区间和局部编辑结果与完整合成一致。extended 经 CLAP 验证 44.1/48/96 kHz，未验证听感或商业 DAW。
