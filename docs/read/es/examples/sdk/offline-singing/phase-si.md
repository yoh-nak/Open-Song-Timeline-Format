# offline-singing/0.2 · parallel_vowels.py --phase-si

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/phase-si.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/phase-si.md) [![Español](../../../../../images/nav/lang-es.svg)](phase-si.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/phase-si.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/phase-si.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/parallel_vowels.py) · [Host test](../../../../../../examples/sdk/offline-singing/check_phase_si.py) · [Level test](../../../../../../examples/sdk/offline-singing/check_phase_levels.py) · [Six attacks](../../../../../../examples/sdk/offline-singing/repeat_si_phase.py) · [Input](../../../../../../examples/sdk/offline-singing/mixed.ostf)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/check_phase_si.py" phase-si
python -B -X utf8 "$d/check_phase_levels.py" phase-si
python -B -X utf8 "$d/repeat_si_phase.py" phase-si
~~~

~~~text
Windows x64 · CPython 3.12.14 · Python SDK 1.1.27
python parallel_vowels.py --singer compact|extended --phase-si
UTF-8 JSON stdin → capabilities / render → stdout JSON
formants-{compact,extended}-parallel-phase-si/1   phaseSI=true
48 kHz mono s16le   latency 0   lookahead 7392   tail 480 frames
              MIDI   /s/ ms   resume    /i/ seek
compact        46      75      60000      108000
extended       48     125      72000      120000
phase-si/{compact,extended}/{cycle,phase}.wav   800 ms · RMS 2048 ± 0.1
phase-si/{compact,extended}/{cycle_si,phase_si}-six.wav   3 s · RMS 2048 ± 0.1
0        500       1000       1500       2000       2500       3000 ms
| /si/    | /si/     | /si/     | /si/     | /si/     | /si/     |
mean SD of onset RMS (dB)    --cycle-si    --phase-si
first 4 ms                       1.837         0.919
first nominal period             1.179         0.587
~~~

## ja

[連続フレーズの母音末尾](connected-s.md#ja)

[従来の処理](cycle-si.md#ja)に加え、低音の /i/ 冒頭4 msと最初の1周期の音量を第3〜4周期と比較して調整します。既定動作は維持します。位相変更はエンジン内部の試験専用です。ホストは保存状態を変更しません。MIDI 41〜51×2シンガーの各組で12位相の実効値をdBに変換し、標準偏差を求めて22組で平均しました。MIDI 60の24条件は従来と一致。隣接4 msの上昇幅は最大0.41 dB悪化しました。

6回版は同じ子音と6位相の母音を並べた試験音で、音量はファイル全体で合わせました。外部プロセスの音程編集と母音からの再開は全合成と一致。言語別の聴感、実機DAW、リアルタイム動作は未検証です。

## en

[Connected releases](connected-s.md#en)

Extend the [previous mode](cycle-si.md#en) by comparing the first 4 ms and first period of low /i/ with cycles three and four. Defaults stay unchanged. Only the internal test varies phase. Hosts keep checkpoint bytes opaque. For each singer and MIDI note 41–51, take the population SD of RMS in dB over 12 phases, then average across 22 groups. All 24 MIDI 60 controls were identical. The largest regression in adjacent 4 ms rise was 0.41 dB.

The six-attack fixture pairs one consonant with six vowel phases and matches RMS once per file. External pitch edits and vowel seeks matched full renders. Listening by language, actual DAWs and real time remain untested.

## es

[Finales de vocal](connected-s.md#es)

Se amplía el [modo anterior](cycle-si.md#es) comparando los primeros 4 ms y el primer período de /i/ grave con los ciclos tercero y cuarto. Sin cambios predeterminados. Solo la prueba interna varía la fase. El anfitrión conserva los estados intactos. Para cada voz y nota MIDI 41–51 se calculó la desviación típica poblacional del RMS en dB en 12 fases y se promediaron 22 grupos. Los 24 controles MIDI 60 fueron idénticos. El aumento entre ventanas de 4 ms empeoró hasta 0,41 dB.

La prueba de seis ataques combina una consonante con seis fases vocálicas y ajusta el RMS por archivo. Las ediciones de tono y el inicio desde la vocal en procesos externos coincidieron con la síntesis completa. Sin evaluar escucha por idioma, DAW real ni tiempo real.

## zh

[连续乐句的元音收尾](connected-s.md#zh)

在[原模式](cycle-si.md#zh)基础上，将低音 /i/ 的前4毫秒和首周期音量分别与第三、四周期比较并调整。默认行为不变。只有内部试验改变相位，宿主保留检查点原始数据。每位歌手在MIDI 41至51各音高上计算12个相位的RMS分贝总体标准差，再对22组取平均。MIDI 60的24个对照结果一致。相邻4毫秒窗口的增幅最多恶化0.41 dB。

六次起音示例将同一辅音与六种元音相位组合，按整个文件匹配RMS。外部进程音高编辑和元音恢复均与完整合成一致。尚未验证各语言听感、真实DAW和实时运行。
