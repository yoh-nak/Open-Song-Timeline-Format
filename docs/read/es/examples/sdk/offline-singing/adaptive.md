# offline-singing/0.2 · parallel_vowels.py --adaptive

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/adaptive.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/adaptive.md) [![Español](../../../../../images/nav/lang-es.svg)](adaptive.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/adaptive.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/adaptive.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Process](../../../../../../examples/sdk/offline-singing/parallel_vowels.py) · [Test](../../../../../../examples/sdk/offline-singing/check_adaptive_vowels.py) · [DSP](../../../../../../examples/sdk/offline-singing/continuous.py) · [Playback](stored-ticks.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/check_adaptive_vowels.py" adaptive-test
python -B -X utf8 "$d/negotiate.py" --strict --ipa-map adaptive-test/map.json --mix adaptive-test/mixed-lengths.ostf adaptive-out python "$d/parallel_vowels.py" --singer compact --adaptive
~~~

~~~text
Windows x64 · CPython 3.12.14 · 48 kHz mono s16le · lookahead 2304 · tail 480
formants-{compact,extended}-parallel-adaptive/1
requested overlap = clamp(min(floor(leftFrames / 2), rightFrames), 1440, 2304)
MIDI 59 · ai ia ei ie ou uo ae io × 2 singers · mean level reversal (dB)
left → right (ms)    --brief → --adaptive
 60 → 160            0.2865 → 0.0007
160 →  60            0.0000 → 0.0000
160 →  30            0.1925 → 0.0063
 72 → 120            0.0019 → 0.0004
120 →  36            0.0039 → 0.0000
 84 → 160            0.0000 → 0.0000
 96 → 160            0.0000 → 0.0000
adaptive-test/{brief,adaptive,rapid}.wav · 43740 frames · RMS 2048 ± 0.1
lower (ms)     250 | 60 | 60 | 250 | 250
BPM             60 |   250   |    60
~~~

## ja

[先行子音 /s/](parallel-sibilant.md#ja)

[固定の混合時間](rapid.md#ja)に対し、--adaptive は隣接する母音の長さから30〜48ミリ秒の混合時間を選びます。既存の短音処理でさらに短くなる場合があります。表は12ミリ秒窓で測った、全体の増減と逆向きの実効値変化です。試聴用スコアでは3方式とも下声の編集後に24000フレーム目から再開し、全体合成と一致しました。先行 /s/ と音素境界の発振位相も一致しました。

continuous.py のハッシュが変わります。旧版のハッシュを固定したOSTFPは確認済み音声を再生できます。厳密な再合成には一致する旧版を使うか、元スコアから別の新版パッケージを作成してください。旧版の固定値は書き換えません。聴感、言語別の明瞭度、実機DAW、リアルタイムは未評価です。

## en

[Pickup /s/](parallel-sibilant.md#en)

Unlike the [fixed span](rapid.md#en), --adaptive uses both adjacent durations to request 30–48 ms. Existing short-gate logic can shorten it further. The table measures RMS motion against the net direction in 12 ms windows. All three modes resumed the lower edit at frame 24000 and matched full PCM. Pickup /s/ and checkpoint phases matched across modes.

The continuous.py digest changes. Verified playback remains available for older pinned OSTFPs. Strict regeneration requires the matching old file or a separate new package from the source score. Preserve old pins. Listening, language intelligibility, DAWs and real-time use remain untested.

## es

[Anticipación de /s/](parallel-sibilant.md#es)

Frente al [intervalo fijo](rapid.md#es), --adaptive solicita 30–48 ms según las dos duraciones. Las reglas de vocales breves pueden acortarlo. La tabla mide cambios RMS opuestos a la dirección neta en ventanas de 12 ms. Los tres modos retomaron la edición inferior en el fotograma 24000 e igualaron el PCM completo. Coincidieron la /s/ inicial y las fases en los límites.

Cambia el hash de continuous.py. Se conserva la reproducción verificada de OSTFP anteriores. Para regenerar use la versión anterior coincidente o cree otro paquete desde la fuente. Conserve los hashes originales. Sin evaluar escucha, inteligibilidad por idioma, DAW ni tiempo real.

## zh

[先行辅音 /s/](parallel-sibilant.md#zh)

与[固定时长](rapid.md#zh)相比，--adaptive 根据相邻两个元音的长度选择30至48毫秒，短音规则可能进一步缩短。表中用12毫秒窗口统计与整体方向相反的 RMS 变化。三种模式编辑下声部后均从第24000帧恢复，与完整合成 PCM 一致。先行 /s/ 和音素边界振荡器相位也一致。

continuous.py 的哈希发生变化。旧 OSTFP 仍能播放验证过的音频。严格重新合成需要匹配的旧文件，或从原始文件新建独立项目包。保留原哈希。尚未评估听感、各语言清晰度、实际 DAW 和实时运行。
