# Host → IPA · offline-singing/0.2 · ipa-formants/1

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/voice-binding.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/voice-binding.md) [![Español](../../../../../images/nav/lang-es.svg)](voice-binding.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/voice-binding.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/voice-binding.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Host](singing-host.md) · [CLI](../../../../../../examples/sdk/offline-singing/render_voices.mjs) · [Binding](../../../../../../examples/sdk/offline-singing/bind_voice.mjs) · [Engine](../../../../../../examples/sdk/offline-singing/ipa_font.py) · [Assignments](../../../../../../examples/sdk/offline-singing/voice-assignments.json) · [Alto](../../../../../../examples/sdk/offline-singing/alto.ipa.json) · [Light](../../../../../../examples/sdk/offline-singing/light.ipa.json) · [C#](native-stems.md) · [Test](../../../../../../examples/sdk/offline-singing/check_voice_binding.mjs)

~~~powershell
$d = "examples/sdk/offline-singing"
$python = (Get-Command python).Source
node "$d/render_voices.mjs" $python "$d/mixed.ostf" "$d/voice-assignments.json" stems
& "$env:WINDIR/Microsoft.NET/Framework64/v4.0.30319/csc.exe" /nologo /out:SingingStem.exe "$d/SingingStem.cs"
node "$d/check_voice_binding.mjs" $python "$PWD/SingingStem.exe" checks
~~~

~~~js
import {singingHost} from "./singing_host.mjs";
import {ipaFontRoutes,bindVoice} from "./bind_voice.mjs";
const host = singingHost(python,ipaFontRoutes(python,assignments,configDirectory));
const plan = await host.inspect(scoreBytes);
if (!plan.ready) throw Error(JSON.stringify(plan.voices.map(v=>v.job.unsupported)));
const result = await host.render(scoreBytes,plan);
// For another trusted engine supporting voiceSelection
const route = bindVoice(selection,(job,signal,chosen)=>engine.exchange(job,signal,chosen));
~~~

~~~text
HOST_JSON[] = {voiceId, fontFile, selection}
selection = {singerId, singerVersion, fontId, fontVersion, fontSha256}
voiceId          first          changed       first IPA frame     note
voice.lead       demo.alto      reused             21000         24000
voice.lower      demo.light     demo.alto          24000         24000
48 kHz mono s16le [21000,252480) · Windows x64 · CPython 3.12.14 · Node 24.19.0 · .NET Framework
~~~

## ja

[IPA → OSTFP → C#](voice-archive.md#ja)

DAWの配役画面やプラグインから、スコアとは別にホスト設定を渡す。voiceId はスコアの声部、singerId は歌い手、fontId は声の素材を識別する。ファイルは信頼できる設定の場所を基準に解決する。IDと版は英数字と . _ - の1〜80文字。fontSha256 は登録時に確認したファイル全体の小文字16進SHA-256。スコアからパスや実行コマンドを受け取らない。

例の声フォントは64 KiB以下のUTF-8 JSON。format と4つのID・版、vowelsHz を持つ。母音ごとに昇順の共鳴周波数を整数Hzで3個（150〜5500）。a i u e o は必須、ɯ ɑ y ɛ は任意。s はエンジン側で合成する。別の音源を使う場合は bindVoice でホスト側の関数を登録し、第3引数の指定を音源の選択に使う。能力応答の voiceSelection は指定と完全一致させる。選択が変わるたびに能力を再確認する。

CLI は新規ディレクトリに声部別のPCMと stems.json を出力。標準出力のJSONにも voiceSelection を含む。失敗時は終了値1と標準エラーのJSONを確認。素材不足・版違い・未対応IPAを自動代替しない。未対応音素は声部とイベント別に返す。手入力の日本語・英語・スペイン語・中国語・フランス語の「す ah sí 雨 est」で下声だけを変更し、C#で全サンプルを照合。公開規格の変更はない。汎用音源バンクの読み込み、実機DAW、リアルタイム、発音の自然さは未検証。

## en

[IPA → OSTFP → C#](voice-archive.md#en)

Provide trusted host assignments separately from the score. voiceId selects a part, singerId a performer and fontId an asset. Resolve files relative to the host configuration. IDs and versions use 1–80 ASCII letters, digits or . _ -. Pin the complete file at registration with lowercase hex SHA-256. Never take paths or commands from the score.

The example font is UTF-8 JSON up to 64 KiB with format, four ID/version fields and vowelsHz. Supply three increasing integer resonances per vowel, 150–5500 Hz. Required a i u e o, optional ɯ ɑ y ɛ. The engine supplies s. For another engine register a trusted callback with bindVoice. Select using its third argument and echo the exact voiceSelection in capabilities. Inspect again after changes.

Use a new directory. CLI stdout and stems.json report each voiceSelection alongside the PCM files. Exit 1 gives JSON on stderr. Missing or mismatched assets and unsupported IPA stop synthesis. Inspect unsupported events by voice. Tested the five manual language tags ja/en/es/zh/fr on one phrase, replacing only the lower singer and checking all samples via C#. Example only. Other bank formats, DAWs, real time and pronunciation quality untested.

## es

[IPA → OSTFP → C#](voice-archive.md#es)

El host asigna por separado voiceId (parte), singerId (cantante) y fontId (material). Resuelva archivos desde la configuración de confianza. Use 1–80 letras ASCII, dígitos o . _ - para identificadores y versiones. Fije el SHA-256 hexadecimal en minúsculas del archivo completo al registrarlo. No tome rutas ni comandos de la canción.

El ejemplo usa JSON UTF-8 de hasta 64 KiB con format, cuatro campos de identidad y versión y vowelsHz. Tres resonancias enteras ascendentes por vocal, 150–5500 Hz. Se requieren a i u e o, se admiten ɯ ɑ y ɛ y el motor aporta s. Con otro motor registre una función mediante bindVoice, seleccione con su tercer argumento y devuelva voiceSelection exacto en las capacidades. Repita la inspección al cambiar la voz.

Use una carpeta nueva. La salida JSON y stems.json incluyen voiceSelection. Código 1 y JSON en stderr si falta material, hay discrepancias o IPA incompatible. Se indican eventos por voz. Se probaron ja/en/es/zh/fr manuales en una frase, cambiando solo la voz grave y cotejando las muestras en C#. Sin validar otros bancos, DAW, tiempo real ni calidad de pronunciación.

## zh

[IPA → OSTFP → C#](voice-archive.md#zh)

由宿主单独指定声部 voiceId、歌手 singerId 和音色素材 fontId。相对路径以可信宿主配置为基准。标识和版本使用 1–80 个 ASCII 字母、数字或 . _ -。注册时固定整个文件的小写十六进制 SHA-256。不要从歌曲读取命令或路径。

示例音色文件为不超过 64 KiB 的 UTF-8 JSON，包含 format、四个标识及版本字段和 vowelsHz。每个元音提供三个递增的整数共振频率，范围 150–5500 Hz。必需 a i u e o，可选 ɯ ɑ y ɛ，s 由引擎生成。其他引擎可通过 bindVoice 注册可信回调，按第三个参数选择音色，并在能力响应中原样返回 voiceSelection。切换后重新检查。

使用新目录。标准输出 JSON 和 stems.json 包含 voiceSelection。缺少素材、版本不符或 IPA 不支持时退出码为 1，标准错误输出 JSON，按声部报告未支持事件。手工标注 ja/en/es/zh/fr 的单个乐句已测试低声部切换及 C# 逐样本核对。未验证其他音库格式、实际 DAW、实时性能或发音质量。
