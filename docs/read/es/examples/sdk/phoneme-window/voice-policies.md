# IPA · voiceId → ipa-choice/5

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/voice-policies.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/voice-policies.md) [![Español](../../../../../images/nav/lang-es.svg)](voice-policies.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/voice-policies.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/voice-policies.md)

[Español](#es)


[120 → 60 BPM](boundaries.md) · [English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [JSON](batch.md) · [Python](../../../../../../examples/sdk/phoneme-window/voice_policies.py) · [Test](../../../../../../examples/sdk/phoneme-window/check_voice_policies.py) · [Host](../offline-singing/voice-choices.md) · [Score](../../../../../../examples/sdk/offline-singing/mixed.ostf)

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -X utf8 examples/sdk/phoneme-window/check_voice_policies.py build/phoneme-cast-replay48
cd build/phoneme-cast-replay48
$env:PYTHONPATH = "../../sdk/python/src"
python -X utf8 ../../examples/sdk/phoneme-window/voice_policies.py base.ostf edits.json selection.json out
```

`selection.json` → `out/selected.ostf` + `out/voices.json` + `out/0.choices.json` + `out/1.choices.json`

```json
{"voice.lead":[0],"voice.lower":[1,2,3,4]}
```

Windows x64 · CPython 3.12.14 · offline-singing/0.2 · 48 kHz · mono s16le · [21000, 252480)

| voiceId | unit.sa | startFrame | extended → compact-wide | ɛ → e |
|---|---|---:|---|---|
| voice.lead | s ɯ → s a | 21000 | full | partial |
| voice.lower | ɯ → u | 24000 | reused | reused |

## en

`voice_policies(source, journal, selections)` returns reconstructed score bytes and policy bytes by voice. Use a fresh output folder. Pass each file to the trusted host with `--voice-choices VOICE FILE --strict`. Indices start at zero. Multiple edits for one unit rank explicitly allowed alternatives. Each must preserve that voice’s consonants and vowel positions. Invalid bindings raise ValueError before engine contact. A policy selects pronunciation only. Configure singer commands separately in the host.

The synthetic fixture uses five language tags. Without the lower policy, compact rejected ɯ, ɑ, y and ɛ. With explicit test replacements, both stems and the mix matched full WAV renders after each change. The final vowel began at frame 204000. With 1440 frames of lookahead the first PCM difference was at 202574. No listening, commercial voice, DAW or real-time test.

## ja

`voice_policies(source, journal, selections)` は復元したスコアと声部別の選択ファイルをバイト列で返します。新しい出力先を指定し、各ファイルをホストの `--voice-choices VOICE FILE --strict` に渡します。編集番号は0始まりです。同じ単位に複数指定すると、その順で許可した候補を探します。各声部の子音と母音の位置を維持できない指定は、エンジンへの接続前に ValueError になります。音源の起動コマンドはホストで別に設定します。

5言語のタグを含む試験用スコアで、コーラスの指定を省くと compact は ɯ、ɑ、y、ɛ に未対応でした。テスト用に明示した置換後は、音源変更時と母音変更時の両方で、各声部とミックスのWAVが全体合成と一致しました。末尾の母音開始は204000フレーム、先読みは1440フレームで、最初のPCM差分は202574フレームでした。試聴、市販音源、実DAW、リアルタイム動作は未検証です。

## es

`voice_policies(source, journal, selections)` devuelve los bytes de la partitura reconstruida y los archivos por voz. Use un directorio nuevo y pase cada archivo con `--voice-choices VOICE FILE --strict`. Los índices parten de cero. Varias ediciones por unidad ordenan las alternativas autorizadas. Deben mantener consonantes y posiciones vocálicas de cada voz. Una asociación inválida produce ValueError antes de conectar. Configure el cantante por separado en el anfitrión.

En la prueba con cinco etiquetas de idioma, compact rechazó ɯ, ɑ, y y ɛ sin la selección del coro. Con sustituciones explícitas, las dos voces y la mezcla coincidieron con los WAV completos en ambos cambios. La vocal final comenzó en 204000 y la primera diferencia en 202574, con anticipación de 1440 muestras. Sin escucha, voces comerciales, DAW ni tiempo real.

## zh

`voice_policies(source, journal, selections)` 返回重建的乐曲字节和各声部选择文件的字节。使用新目录，通过 `--voice-choices VOICE FILE --strict` 逐一传给宿主。编辑编号从零开始。同一单元的多个编号按顺序指定允许的候选，须保留各声部的辅音及元音位置。绑定无效时在连接前抛出 ValueError。歌手启动命令由宿主另行配置。

测试乐曲有五种语言标签。未指定和声替换时，compact 不支持 ɯ、ɑ、y、ɛ。明确指定测试替换后，两次修改的各声部与混音 WAV 均与全量合成一致。末尾元音从第 204000 帧开始，预读 1440 帧，首次 PCM 差异在第 202574 帧。未验证听感、商用音源、实际 DAW 或实时运行。
