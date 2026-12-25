# offline-singing/0.2 · parallel_vowels.py --rapid

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/rapid.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/rapid.md) [![Español](../../../../../images/nav/lang-es.svg)](rapid.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/rapid.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/rapid.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Process](../../../../../../examples/sdk/offline-singing/parallel_vowels.py) · [Test](../../../../../../examples/sdk/offline-singing/check_rapid_vowels.py) · [Fixture](../../../../../../examples/sdk/offline-singing/check_brief_vowels.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/check_rapid_vowels.py" rapid-test
python -B -X utf8 "$d/negotiate.py" --strict --ipa-map rapid-test/map.json --mix rapid-test/short.ostf compact-test python "$d/parallel_vowels.py" --singer compact --rapid
~~~

~~~text
Windows x64 · CPython 3.12.14 · 48000 Hz mono s16le · lookahead 2304 · tail 480
formants-{compact,extended}-parallel-rapid/1 · vowelLookaheadFrames 1440
60 ms × ai ia ei ie ou uo ae io × 2 singers × 6 pitches
Mean level reversal (dB) · --brief → --rapid
MIDI     fixed 12 ms          whole cycles near 12 ms
48      1.9629 → 2.0545        0.0246 → 0.0000
55      0.3594 → 0.2017        0.0689 → 0.0000
59      0.2865 → 0.0007        0.2767 → 0.0004
64      0.2808 → 0.0093        0.2756 → 0.0063
69      1.0314 → 0.0149        0.9794 → 0.0029
76      0.3984 → 0.0000        0.4000 → 0.0000
rapid-test/{brief,rapid}.wav · 100 → 125 BPM · 16770 frames · RMS 2048 ± 0.1
~~~

## ja

[長短が混ざるフレーズ](adaptive.md#ja)

速いフレーズ向けに [--brief](brief.md#ja) の代わりに --rapid を選べます。全母音の混合に使う先読みを30ミリ秒にします。長音にも適用されるため、既定値は変えていません。ホストの先読みは48ミリ秒を維持します。音源IDごとに再開状態と置換表を区別してください。

表は内部合成の実効値が全体の増減と逆方向に動いた量です。固定窓と、同じ中心位置で設定音高の整数周期に近づけた窓で測定しました。MIDI 48の固定窓では増えました。別の外部プロセス試験で、両方式の先行 /s/ のPCMと音素境界の発振位相が一致し、下声の編集後は7200フレーム目から再開して全体合成と一致しました。聴感、発音の明瞭度、実機DAW、リアルタイムは未評価です。

## en

[Unequal durations](adaptive.md#en)

Select --rapid instead of [--brief](brief.md#en) for a fast phrase. Its 30 ms vowel overlap also affects long gates. Defaults stay unchanged and host lookahead remains 48 ms. Separate states and IPA maps by engine ID.

The table measures RMS movement against the net direction in DSP probes. Fixed windows and windows approximating whole cycles at the written pitch share centers. MIDI 48 worsened with fixed windows. In a separate subprocess test, pickup /s/ PCM and oscillator phases at phone boundaries matched across modes. Both resumed the lower edit at frame 7200 and matched full PCM. Listening, intelligibility, DAWs and real-time use remain untested.

## es

[Duraciones desiguales](adaptive.md#es)

Elija --rapid en lugar de [--brief](brief.md#es) para frases rápidas. El solapamiento de 30 ms afecta también a vocales largas. Se mantienen el modo predeterminado y la anticipación de 48 ms del anfitrión. Separe estados y mapas IPA por identificador de motor.

La tabla mide cambios RMS opuestos a la dirección neta. Las ventanas fijas y las de ciclos enteros aproximados comparten centros. MIDI 48 empeoró con ventanas fijas. En otra prueba por proceso externo coincidieron el PCM de /s/ inicial y la fase en límites fonéticos. Ambos modos retomaron la edición inferior en el fotograma 7200 e igualaron el PCM completo. Sin evaluar escucha, inteligibilidad, DAW ni tiempo real.

## zh

[长短音混合](adaptive.md#zh)

快速乐句可用 --rapid 替代 [--brief](brief.md#zh)。30毫秒的元音混合也影响长音。默认模式不变，宿主前瞻仍为48毫秒。按引擎标识分开管理恢复状态和 IPA 映射。

表中测量与整体变化相反的 RMS 波动。固定窗口和按标注音高取近似整数周期的窗口使用相同中心。MIDI 48 的固定窗口结果变差。另用外部进程测试，两种模式的先行 /s/ PCM 和音素边界振荡器相位一致。下声部编辑后均从第7200帧恢复，与完整合成 PCM 一致。尚未评估听感、发音清晰度、实际 DAW 和实时运行。
