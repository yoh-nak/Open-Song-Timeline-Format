# offline-singing/0.2 · parallel_vowels.py --cycle-si

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/cycle-si.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/cycle-si.md) [![Español](../../../../../images/nav/lang-es.svg)](cycle-si.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/cycle-si.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/cycle-si.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/parallel_vowels.py) · [Host test](../../../../../../examples/sdk/offline-singing/check_cycle_si.py) · [Level test](../../../../../../examples/sdk/offline-singing/check_cycle_levels.py) · [Pitch test](../../../../../../examples/sdk/offline-singing/check_cycle_pitch.py) · [Input](../../../../../../examples/sdk/offline-singing/mixed.ostf)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/check_cycle_si.py" cycle-si
python -B -X utf8 "$d/check_cycle_levels.py" cycle-si
python -B -X utf8 "$d/check_cycle_pitch.py" cycle-si
~~~

~~~text
Windows x64 · CPython 3.12.14 · Python SDK 1.1.27
python parallel_vowels.py --singer compact|extended --cycle-si
UTF-8 JSON stdin → capabilities / render → stdout JSON
formants-{compact,extended}-parallel-cycle-si/1   cycleSI=true
48 kHz mono s16le   latency 0   lookahead 7392   tail 480 frames
              MIDI   /s/ ms   resume    /i/ seek
compact        46      75      60000      108000
extended       48     125      72000      120000
cycle-si/{compact,extended}/{eased,cycle}.wav   RMS 2048 ± 0.1
0 ms ─── /s/ ─── 300 ms /i/ ──── 420 ms ───────── 800 ms
Held-out gates (96)    mean peak RMS rise in dB, first 128 ms
window              4 ms     5 ms     8 ms     1 period
--ease-si           8.384    6.965    3.100    2.589
--cycle-si          8.063    6.251    2.447    1.956
~~~

## ja

[開始位相と音量](phase-si.md#ja)

[従来の処理](ease-si.md#ja)から、約152 Hzより低い音で /i/ の先頭の補正を音高に応じて変えます。ノートと母音開始時のセント値から1周期を求めます。既定は変更しません。MIDI 41〜52×2シンガー×子音長と位置の8組で192条件を測定。表は調整に使わなかった96条件で、隣り合う窓の最大上昇幅を平均した値です。4 ms幅で最大約1 dB悪化した条件もあります。

外部プロセスで音程編集と母音からの再開は全合成と一致。エンジン単体でノートを2半音上げ、母音開始から−200セントを指定すると、子音中の状態が異なるため母音のPCMは変わりました。同じチェックポイントからは一致しました。言語別の聴感、実機DAW、リアルタイム動作は未検証です。

## en

[Onset phase](phase-si.md#en)

Below about 152 Hz, adapt the [previous mode](ease-si.md#en) to the first /i/ period estimated from MIDI and cents at onset. Defaults are unchanged. The 192 engine probes cover MIDI 41–52 × two singers × eight duration/offset pairs. The table averages the largest adjacent-window rise per gate for 96 held-out cases. Some 4 ms results worsened by up to about 1 dB.

External pitch edits and vowel seeks matched full renders. In isolated tests, raising MIDI two semitones and applying −200 cents from vowel onset produced different vowel PCM after different consonant states. Identical checkpoints yielded identical vowel PCM. Listening by language, actual DAWs and real time remain untested.

## es

[Fase inicial](phase-si.md#es)

Por debajo de unos 152 Hz se adapta el [modo anterior](ease-si.md#es) al primer período de /i/ según MIDI y los cents iniciales. Sin cambios predeterminados. Se probaron 192 casos con MIDI 41–52 × dos voces × ocho pares de duración y posición. La tabla promedia el mayor aumento entre ventanas adyacentes en 96 casos reservados. Algunos resultados de 4 ms empeoraron hasta aproximadamente 1 dB.

Las ediciones de tono y el inicio desde la vocal en procesos externos coincidieron con la síntesis completa. En pruebas aisladas, subir dos semitonos y aplicar −200 cents al iniciar la vocal dio PCM distinto con diferentes estados de la consonante. Con el mismo punto de control coincidió. Sin evaluar escucha por idioma, DAW real ni tiempo real.

## zh

[起音相位](phase-si.md#zh)

约152 Hz以下，根据MIDI和起音音分计算 /i/ 的首周期，调整[原模式](ease-si.md#zh)。默认行为不变。MIDI 41至52 × 两位歌手 × 八组时长和位置，共192种引擎测试。表中为未参与调整的96种条件下相邻窗口最大增幅的平均值。部分4毫秒结果最多恶化约1 dB。

外部进程音高编辑和从元音恢复均与完整合成一致。单独测试中，音符提高两个半音并从元音开始降低200音分时，因辅音阶段的状态不同，元音PCM不同。使用相同检查点则一致。尚未验证各语言听感、真实DAW和实时运行。
