# OSTF ↔ SVP / VSQX / VPR / USTX / VSQ / UST

[![English](../../../../images/nav/lang-en.svg)](../../../en/examples/sdk/vocal-cli.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/examples/sdk/vocal-cli.md) [![Español](../../../../images/nav/lang-es.svg)](vocal-cli.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/examples/sdk/vocal-cli.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../examples/sdk/vocal-cli.md)


[English](#guide) · [日本語](#guide.ja) · [Español](#guide.es) · [简体中文](#guide.zh)

[CLI](../../sdk/API_REFERENCE.md#convert-vocal) · [Tests](../../../../../examples/sdk/check_vocal_cli.py) · [Fixture](../../../../../examples/sdk/singing/voices.ostf) · [LibreSVIP 2.9.3 / MIT](https://pypi.org/project/libresvip/2.9.3/) · [Pinned dependencies](../../../../../examples/sdk/singing/requirements-exchange-win312.txt)

```text
voices.ostf  3 × 8 notes · 960 PPQ · 96 BPM · 4/4
   ↓   convert-vocal  →  review  →  approve
voices.svp   3 × 8 notes · 480 PPQ
   ↓   convert-vocal  →  review  →  approve
voices.ustx  3 × 8 notes · 480 PPQ
   ↓   convert-vocal  →  review  →  approve
back.ostf    3 × 8 notes · 480 PPQ
```

### PowerShell · develop · Windows x64 · CPython 3.12

```powershell
python -m pip install -e sdk/python
python -m pip install --require-hashes -r examples/sdk/singing/requirements-exchange-win312.txt
$source = "examples/sdk/singing/voices.ostf"
$target = "voices.svp"
$review = ostf-convert convert-vocal $source $target --preview | ConvertFrom-Json
$review | Format-List
```

**Review before saving · 保存前に確認 · Revisar antes de guardar · 保存前确认**

```powershell
ostf-convert convert-vocal $source $target --approve $review.approval
```

| Step | `$source` | `$target` |
|---|---|---|
| 1 | `examples/sdk/singing/voices.ostf` | `voices.svp` |
| 2 | `voices.svp` | `voices.ustx` |
| 3 | `voices.ustx` | `back.ostf` |

<a id="guide"></a>
## English

Use trusted local projects and codecs in a dedicated virtual environment. Install the develop checkout once. Repeat preview and approval for each row above with the indicated filenames. To move directly between editors, start at step 2 with your own SVP. Keep originals. The SDK never overwrites a destination.

The preview reopens the result in a temporary directory. Check track and note counts, generated names and `notPreserved`. Approval binds source bytes, formats, losses and checked musical content. IDs and ZIP timestamps may vary, so `outputSha256` describes each actual candidate. Tracks must be monophonic with one lyric per note, constant tempo and 4/4 on a 480 PPQ grid. VSQ and UST use Shift_JIS. UST requires a single voice. VSQX uses language ID 0. Empty names become Voice 1, Voice 2 and so on. Tuning, phonemes, singers, audio and trailing silence are outside the preview. The codec may skip data on input. Playback in editors has not been verified.

<a id="guide.ja"></a>
## 日本語

専用の仮想環境で開発版SDKと追加の変換ライブラリをインストールし、信頼できるローカルファイルだけを使います。表の順に入力と出力の名前を入れ替え、毎回プレビューと承認を行ってください。手持ちのSVPをUSTXに移す場合は手順2から始めます。原本は残し、出力先には新しい名前を指定します。

プレビューでは一時フォルダー内で変換候補を読み直します。声部数、音符数、名前を補ったトラック番号、移らない項目 `notPreserved` を確認してください。承認は入力バイト列・形式・欠落項目・照合した音符と歌詞に対して有効です。内部IDやZIPの時刻が変わる場合があり、`outputSha256` は各候補の実際のバイト列を示します。

各トラックは単音、1音に歌詞1単位、一定テンポ、4/4、480 PPQで表現できる時刻に限ります。旧VSQ・USTはShift_JIS、USTは単声です。VSQXの出力言語IDは0を使用し、空のトラック名はVoice 1などで補います。調声・発音記号・歌手・音声・末尾の無音は保持しません。変換ライブラリが読込時に無視する情報もあります。編集ソフトでの再生は未検証です。

<a id="guide.es"></a>
## Español

Use proyectos y códecs locales de confianza en un entorno virtual dedicado. Instale la versión de desarrollo una vez. Repita la vista previa y la aprobación por cada fila. Para pasar de SVP a USTX, empiece en el paso 2. Conserve los originales y elija destinos nuevos.

Revise las pistas, las notas, los nombres generados y `notPreserved`. La aprobación vincula la entrada, los formatos, las pérdidas y los datos musicales releídos en una carpeta temporal. Los identificadores y las fechas ZIP pueden cambiar. `outputSha256` identifica cada archivo concreto. Una sílaba por nota, pistas monofónicas, tempo fijo, 4/4 y 480 PPQ. VSQ y UST requieren Shift_JIS, UST solo una voz. VSQX usa el idioma 0. Los nombres vacíos se sustituyen por Voice 1, etc. No se conservan afinación, fonemas, cantante, audio ni silencio final. El códec puede omitir datos al leer. Sin pruebas de reproducción en editores.

<a id="guide.zh"></a>
## 简体中文

请在专用虚拟环境中安装开发版 SDK 和可信的转换库，仅使用可信的本地文件。按表格逐行替换输入和输出文件名，每次重新预览和批准。已有 SVP 转 USTX 时可从第 2 步开始。保留原件并使用新的输出文件名。

预览在临时目录重新读取候选。请核对轨数、音符数、补全名称的轨道编号和 `notPreserved`。批准绑定输入字节、格式、损失和核对过的音乐内容。内部标识和 ZIP 时间可能不同，`outputSha256` 标识每次实际生成的文件。每轨单音，每音一个歌词单元，固定速度、4/4 拍、480 PPQ。VSQ 和 UST 要求 Shift_JIS，UST 仅单轨。VSQX 输出语言编号为 0，空轨名补为 Voice 1 等。不保留调声、音素、歌手、音频或尾部静音。转换库在读取时可能忽略数据。尚未验证编辑器播放。
