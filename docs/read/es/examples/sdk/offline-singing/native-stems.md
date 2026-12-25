# singing-stems/1 · Node.js → C# · offline-singing/0.2

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/native-stems.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/native-stems.md) [![Español](../../../../../images/nav/lang-es.svg)](native-stems.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/native-stems.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/native-stems.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Host](singing-host.md) · [Export](../../../../../../examples/sdk/offline-singing/export_stems.mjs) · [Receiver](../../../../../../examples/sdk/offline-singing/SingingStem.cs) · [Test](../../../../../../examples/sdk/offline-singing/check_native_stems.mjs) · [Score](../../../../../../examples/sdk/offline-singing/duet.ostf)

~~~powershell
$env:PYTHONPATH = "sdk/python/src"
$d = "examples/sdk/offline-singing"
$python = (Get-Command python).Source
& "$env:WINDIR/Microsoft.NET/Framework64/v4.0.30319/csc.exe" /nologo /out:SingingStem.exe "$d/SingingStem.cs"
node "$d/check_native_stems.mjs" $python "$PWD/SingingStem.exe" stems
~~~

~~~js
import {exportStems} from "./export_stems.mjs";
const plan = await host.inspect(score);
if (!plan.ready) throw Error("check plan.voices");
const manifest = exportStems(plan, await host.render(score, plan), directory);
~~~

~~~cs
var stem = new SingingStem(path, expectedSha256);
int copied = stem.Read(absoluteFrame, hostBuffer, offset, count);
~~~

~~~text
Windows x64 · Node.js 24.19.0 · CPython 3.12.14 · .NET Framework x64
song frame    21000    24000      36000                  60480 60960
lead          | /s/    | /a/       | 120 → 60 BPM          |
lower         | silence|           |                       | tail |
stems.json → stems[].file + sha256 (whole packet, lower-case hex)
.pcm1    0..7     ASCII OSTFPCM1
         8..11    i32le 48000
        12..19    i64le startFrame
        20..23    i32le frameCount
        24..55    sourceSha256 (32 bytes)
        56..87    planId (32 bytes)
        88..      mono s16le, 2 × frameCount bytes, ≤ 64 MiB
~~~

## ja

[IPA → OSTFP → C#](voice-archive.md#ja)

[シンガーと声フォントの指定](voice-binding.md#ja)

[Node → C# · singing-stem-edit/1](stem-session.md#ja)

[refresh → C#](refresh-host.md#ja)

[OSTFP → C#](project-stems.md#ja)

DAWの別トラックに各声部を取り込む実装例。新規ディレクトリを指定する。ホストは信頼できる戻り値の sourceSha256、planId、voiceId、requestId で声部を選び、対応する sha256 を保持する。外部から渡されたファイルと同梱のハッシュだけでは真正性を確認できない。engineId と diagnostics も保存する。読み込みと照合は再生処理の外で行う。古い計画、開始位置、長さ、形式、ハッシュの不一致は拒否する。

Read は曲頭基準のフレームから float[] の指定範囲を上書きし、範囲外を無音にして重なったフレーム数を返す。換算はサンプル値 ÷ 32768。下声の256フレームの遅延は補正済み。二声各166ブロックで全サンプルが一致。子音先行、テンポ変更、シーク、末尾、破損を試験。参考実装であり、実機DAW、プラグイン形式、リアルタイム性能、聴感は未検証。

## en

[IPA → OSTFP → C#](voice-archive.md#en)

[Select singer and voice font](voice-binding.md#en)

[Node → C# · singing-stem-edit/1](stem-session.md#en)

[refresh → C#](refresh-host.md#en)

[OSTFP → C#](project-stems.md#en)

Import one track per voice. Use a new directory. Select by sourceSha256, planId, voiceId and requestId in the trusted return value and retain its sha256. A digest supplied alongside an untrusted file cannot authenticate it. Keep engineId and diagnostics. Load and verify outside playback. Stale plans, shifted starts, length, format and digest mismatches fail.

Read overwrites the requested float[] slice at an absolute song frame, zeroes gaps, divides samples by 32768 and returns overlapping frames. Lower latency of 256 frames is already removed. All samples matched in 166 blocks per voice including pre-onset, tempo change, seeks and tails. Corruption tested. Example only. DAWs, plugin formats, real-time performance and listening untested.

## es

[IPA → OSTFP → C#](voice-archive.md#es)

[Elegir cantante y voz](voice-binding.md#es)

[Node → C# · singing-stem-edit/1](stem-session.md#es)

[refresh → C#](refresh-host.md#es)

[OSTFP → C#](project-stems.md#es)

Importe una pista por voz en una carpeta nueva. Elija sourceSha256, planId, voiceId y requestId en el resultado de confianza y conserve su sha256. Un hash adjunto a un archivo no fiable no autentica el archivo. Se conservan engineId y diagnostics. Cargue y verifique fuera de la reproducción. Se rechazan planes antiguos y discrepancias de inicio, longitud, formato o hash.

Read sobrescribe el segmento de float[] desde un frame absoluto, rellena huecos con silencio, divide las muestras por 32768 y devuelve los frames solapados. Ya se descontaron 256 frames de latencia de la voz grave. Coincidieron todas las muestras en 166 bloques por voz con anticipación, cambio de tempo, saltos y colas. Se probó corrupción. Ejemplo sin evaluar DAW, formatos de plugin, tiempo real ni escucha.

## zh

[IPA → OSTFP → C#](voice-archive.md#zh)

[选择歌手和音色](voice-binding.md#zh)

[Node → C# · singing-stem-edit/1](stem-session.md#zh)

[refresh → C#](refresh-host.md#zh)

[OSTFP → C#](project-stems.md#zh)

每个声部导入独立音轨，使用新目录。按可信返回值中的 sourceSha256、planId、voiceId 和 requestId 选择声部并保存其 sha256。不可信文件附带的摘要无法证明来源。保留 engineId 和 diagnostics。在播放线程之外加载和校验。拒绝过期计划以及起点、长度、格式或摘要不符的数据。

Read 按歌曲绝对帧位置覆盖 float[] 指定区间，空缺补零，采样值除以 32768，返回重叠帧数。低声部的 256 帧延迟已补偿。每声部 166 个块的所有采样均一致，覆盖辅音提前、变速、跳转和尾音。已测试损坏数据。此示例未验证实际 DAW、插件格式、实时性能或听感。
