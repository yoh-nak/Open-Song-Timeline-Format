# IPA → OSTFP → C# · ipa-voice-transfer/1

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/voice-archive.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/voice-archive.md) [![Español](../../../../../images/nav/lang-es.svg)](voice-archive.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/voice-archive.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/voice-archive.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Assignments](voice-binding.md) · [Writer](../../../../../../examples/sdk/offline-singing/save_voices.py) · [Reader](../../../../../../examples/sdk/offline-singing/voice_archive.mjs) · [CLI](../../../../../../examples/sdk/offline-singing/receive_voice_archive.mjs) · [Packets](../../../../../../examples/sdk/offline-singing/export_stems.mjs) · [C#](native-stems.md) · [Checks](../../../../../../examples/sdk/offline-singing/check_voice_archive.mjs)

~~~powershell
npm --prefix sdk/typescript run build
$d = "examples/sdk/offline-singing"
$env:PYTHONPATH = "sdk/python/src"
$python = (Get-Command python).Source
$cast = "$d/voice-assignments.json"
$pin = & $python -B -X utf8 "$d/save_voices.py" "$d/mixed.ostf" $cast voices.ostfp
node "$d/receive_voice_archive.mjs" voices.ostfp $pin $cast saved stored -
node "$d/receive_voice_archive.mjs" voices.ostfp $pin $cast hybrid auto $python 88400 112800
node "$d/receive_voice_archive.mjs" voices.ostfp $pin $cast fresh fresh $python 88400 112800
& "$env:WINDIR/Microsoft.NET/Framework64/v4.0.30319/csc.exe" /nologo /out:SingingStem.exe "$d/SingingStem.cs"
node "$d/check_voice_archive.mjs" voices.ostfp $pin $cast "$PWD/SingingStem.exe" checks
node "$d/check_voice_archive.mjs" voices.ostfp $pin $cast "$PWD/SingingStem.exe" checks-local $python
~~~

~~~js
import {openVoiceArchive,localFontRoute} from "./voice_archive.mjs";
const archive = await openVoiceArchive(bytes,pin,assignments);
const playback = archive.inspect();
const saved = await archive.render();
const routes = assignments.map(a=>[a.voiceId,localFontRoute(python,a,configDirectory)]);
const fresh = await archive.render(routes,{range:[88400,112800],requireFresh:true});
~~~

~~~text
Windows x64 · Node 24.19.0 · .NET Framework x64 · SDK TypeScript/Python 1.1.27 · CPython 3.12.14
48 kHz mono s16le   21000     24000          88400       112800       252480
voice.lead          | /s/     |               [ 24400      )              |
voice.lower         | silence |               [ 24400      )              |
                       lead                  lower
stored                 stored                stored
auto (no lower font)   resynthesized         stored · missing-voice-font
fresh                  resynthesized         resynthesized
~~~

## ja

外部ホストの配役を使い、元のスコアと声部別WAVを新規OSTFPへ保存する二声の例。音源本体とパスは含めない。読み込み時は別経路で確認したパッケージのSHA-256と、声部ごとのシンガー・声フォントのID、版、フォントのSHA-256が必要。指定の取り違えは保存再生も拒否する。stored はNodeとビルド済みTypeScript SDKで動き、Pythonと声フォントは不要。

auto はエンジンの版とソース、能力応答、音声を照合し、再現できない声部だけ保存音声を使う。fresh は再合成を必須とし、不一致時は書き出さない。inspect の blocker は事前の依存確認であり、成功は render で判定する。曲頭基準の半開区間を指定可能。再合成は声部全体を比較後に切り出す。新規出力先を使い、標準出力のJSONで route と reason を確認し、[C#受信例](native-stems.md#ja)へ渡す。失敗は終了値1と標準エラーJSON。音源なし、下声の音源欠落、両声部再合成で同一区間の全サンプルが一致。公開仕様の変更はない。一般のOSTFP、実機DAW、実時間処理、聴感は未検証。

## en

Two-voice example. Save the original score and one WAV per host assignment in a new OSTFP. Fonts and paths stay local. Supply a separately trusted package SHA-256 and matching per-voice singer and font IDs, versions and font SHA-256. Mismatches block playback. stored requires Node and the built TypeScript SDK only.

auto checks engine version, source digests, capabilities and PCM, falling back per voice. fresh requires exact resynthesis before writing. inspect reports dependency blockers, render verifies reproduction. Absolute half-open ranges are sliced after full comparison. Use a new directory. Read route and reason from stdout JSON for the [C# reader](native-stems.md#en). Exit 1 reports JSON on stderr. Stored, missing lower font and fresh paths matched sample for sample. Example only. Other OSTFP layouts, DAWs, real time and listening untested.

## es

Ejemplo de dos voces con la canción original y WAV por voz en un OSTFP nuevo. Fuentes y rutas quedan locales. Se exige SHA-256 del paquete confirmado por separado y coincidencia de identificadores, versiones y SHA-256 de la fuente seleccionada. Una discrepancia impide reproducir. stored solo requiere Node y el SDK TypeScript compilado.

auto verifica versión, resúmenes del código, capacidades y PCM, con sustitución por la grabación de cada voz si falla. fresh exige resíntesis exacta. inspect indica dependencias, render verifica el resultado. Los intervalos absolutos excluyen el final y se recortan tras comparar todo. Use carpeta nueva y consulte route y reason en JSON para el [lector C#](native-stems.md#es). Error 1 y JSON en stderr. Coincidencia muestra a muestra con copia guardada, fuente grave ausente y resíntesis. Sin validar otros OSTFP, DAW, tiempo real ni escucha.

## zh

双声部示例将原曲和各声部 WAV 保存到新 OSTFP，不含音色文件或路径。接收端需要独立可信的包 SHA-256，逐声部核对歌手和音色的标识、版本及音色 SHA-256。不匹配时拒绝播放。stored 仅需 Node 和已构建的 TypeScript SDK。

auto 核对引擎版本、源码摘要、能力与 PCM，仅在失败的声部使用保存音频。fresh 要求完全一致的重新合成。inspect 检查依赖，render 验证实际结果。先比较完整声部再按绝对帧左闭右开区间截取。使用新目录，按标准输出 JSON 的 route 和 reason 连接 [C# 接收端](native-stems.md#zh)。错误返回 1 和标准错误 JSON。保存播放、低声部音色缺失及完整重合成的样本均一致。未验证其他 OSTFP 布局、实际 DAW、实时性能或听感。
