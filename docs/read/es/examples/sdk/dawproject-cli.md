# Core ↔ DAWproject 1.0 · Python CLI preview

[![English](../../../../images/nav/lang-en.svg)](../../../en/examples/sdk/dawproject-cli.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/examples/sdk/dawproject-cli.md) [![Español](../../../../images/nav/lang-es.svg)](dawproject-cli.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/examples/sdk/dawproject-cli.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../examples/sdk/dawproject-cli.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh)
[CLI](../../sdk/API_REFERENCE.md#dawproject) · [Tests](../../../../../sdk/python/tests/test_dawproject_cli.py) · [Installed CLI](../../../../../examples/sdk/check_dawproject_cli.py) · [Fixture](../../../../../examples/sdk/singing/voices.ostf) · [XSD](note-exchange.md)

```text
voices.ostf    3 tracks · 24 notes · 960 PPQ · 96 BPM · 4/4
       ↓ export-dawproject    24 × velocity → 100
notes.dawproject    project.xml + metadata.xml
       ↓ import-dawproject    24 × pitch, start, end, velocity
restored.ostf  3 tracks · 24 notes · 480 PPQ · 3840 ticks
```

### PowerShell · develop

```powershell
python -m pip install -e sdk/python
$source = "examples/sdk/singing/voices.ostf"
$out = ostf-convert export-dawproject $source --preview | ConvertFrom-Json
$out | Format-List
```

**Review → 確認 → Revisar → 确认**

```powershell
ostf-convert export-dawproject $source notes.dawproject --approve $out.approval
$back = ostf-convert import-dawproject notes.dawproject --preview | ConvertFrom-Json
$back | Format-List
```

**Review → 確認 → Revisar → 确认**

```powershell
ostf-convert import-dawproject notes.dawproject restored.ostf --approve $back.approval
```

<a id="en"></a>
## English

Install the develop checkout in a virtual environment. Review `notPreserved`, `defaultedVelocityCount` and the counts before each save. Preview reopens the candidate without writing it. Approval binds the input, output and report. If any changes, preview again. Keep originals and choose new output paths.

Exchange the title, track names, pitch, gates and MIDI velocity. Use 1–8 named melodic tracks, 1–2048 notes each, constant tempo and 4/4, up to 4 MiB. Core clips are flattened. DAWproject requires one full-length beat clip per track on channel 0. Timing must fit 480 PPQ. Lyrics, routing, audio, devices and automation do not transfer. Tested on Windows x64, not in a DAW. The older script remains a reference example.

<a id="ja"></a>
## 日本語

開発ブランチのSDKを仮想環境に入れます。保存前に毎回、移らない情報 `notPreserved`、ベロシティを補った音符数 `defaultedVelocityCount`、トラック数と音符数を確認します。プレビューでは候補をメモリ上で再読込します。入力、出力候補、レポートのいずれかが変わったら、もう一度確認してください。原本は残し、出力先に新しい名前を指定します。

曲名、トラック名、音高、発音区間、MIDIベロシティを交換します。名前のある旋律トラック1〜8本、各1〜2048音、一定テンポ、4/4、4 MiB以内です。Coreのクリップはトラックごとにまとめます。DAWproject側は各トラックに全長を覆う拍単位のクリップ1個、チャンネル0に限ります。時刻は480 PPQで表せる必要があります。歌詞・経路・音声・機器・自動制御は移しません。Windows x64で試験し、DAW実機は未検証です。従来のスクリプトは引き続き参照例です。

<a id="es"></a>
## Español

Instale la versión de desarrollo en un entorno virtual. Antes de guardar, revise `notPreserved`, `defaultedVelocityCount` y los recuentos. La vista previa vuelve a leer el resultado en memoria. Repítala si cambia la entrada, el resultado o el informe. Conserve los originales y use destinos nuevos.

Se intercambian título, nombres de pistas, alturas, intervalos y velocidad MIDI. De 1 a 8 pistas melódicas con nombre, de 1 a 2048 notas por pista, tempo fijo, 4/4 y hasta 4 MiB. Se agrupan los clips Core. DAWproject requiere un clip completo por pista en pulsos, canal 0 y tiempos representables a 480 PPQ. Se omiten letra, rutas, audio, dispositivos y automatización. Probado en Windows x64, sin prueba en DAW. El script anterior sigue como ejemplo.

<a id="zh"></a>
## 简体中文

在虚拟环境中安装开发版。每次保存前请检查未保留的内容 `notPreserved`、补入默认力度的音符数 `defaultedVelocityCount`、轨道数和音符数。预览仅在内存中重新读取候选。输入、输出或报告发生变化时请重新预览。保留原件并使用新文件名。

交换标题、轨道名、音高、起止时间和 MIDI 力度。限 1–8 条命名旋律轨，每轨 1–2048 音，固定速度和 4/4 拍，最大 4 MiB。Core 片段按轨合并。DAWproject 每轨限一个全长节拍片段，通道 0，时间须能用 480 PPQ 表示。不转移歌词、路由、音频、设备及自动化。已在 Windows x64 测试，未验证实际 DAW。原脚本仍为参考示例。
