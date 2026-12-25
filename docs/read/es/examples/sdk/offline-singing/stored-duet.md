# C++17 · singing-playback/1

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/stored-duet.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/stored-duet.md) [![Español](../../../../../images/nav/lang-es.svg)](stored-duet.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/stored-duet.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/stored-duet.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Reader](../../../../../../examples/sdk/offline-singing/stored_duet.hpp) · [CLI](../../../../../../examples/sdk/offline-singing/stored_duet.cpp) · [PCM](../../../../../../examples/sdk/offline-singing/singing_pcm.hpp) · [Approval](../../../../../../examples/sdk/offline-singing/playback_receipt.mjs) · [Test](../../../../../../examples/sdk/offline-singing/check_stored_duet.mjs) · [Project](singing-project.md)

~~~text
Node.js  package pin + OSTFP → verify score, render, singer, IPA → receipt + separate trusted pin
C++17    trusted receipt pin → receipt → same OSTFP → WAV × 2 → PCM::read()
48 kHz   19688          22500                    132184      139306      167792     168272
lead     | /s/          | /ɯ/ …                  | rest      | /ɛ/       | tail    |
~~~

~~~powershell
# Sender and regression fixture. See singing-project.md for prerequisites.
$d = "examples/sdk/offline-singing"
npm --prefix sdk/typescript run build
$env:PYTHONPATH="sdk/python/src"
$pin = python "$d/make_transfer.py" mixed.ostfp --mixed --fractional
$approved = node "$d/playback_receipt.mjs" mixed.ostfp $pin extended compact allow-approximation approved.txt
~~~

~~~powershell
# Receiver. Source kit includes mixed.ostfp and approved.txt. Supply $approved independently.
$d = "examples/sdk/offline-singing"
clang++ -std=c++17 -O2 -municode -static -Isdk/cpp/include "$d/stored_duet.cpp" sdk/cpp/src/ostfp_stored_zip.cpp sdk/cpp/src/ostfp_member_identity.cpp sdk/cpp/src/byte_identity_win.cpp -lbcrypt -o stored.exe
.\stored.exe mixed.ostfp approved.txt $approved new-output
~~~

~~~powershell
# Cross-host checks from the full repository
node "$d/check_stored_duet.mjs" .\stored.exe mixed.ostfp $pin new-check
~~~

## ja

送り手が確認した二声の歌手と発音を、別のWindowsアプリで再生する例です。送り手は信頼できるOSTFPのSHA-256を使い、確認ファイルを作ります。上の例は下声の近似発音4件を許可します。近似を許可しない場合は `extended extended exact` を使います。受信側の `$approved` は、確認ファイルのSHA-256を信頼できる別経路で受け取って指定します。受信ファイルから自分で計算した値だけでは出所を確認できません。

図の先頭19688フレームに主旋律・下声・ミックスを配置します。受信側にはPython・Node.js・モデルが不要です。音声はOSTFPから直接読みます。歌手や発音の変更時は送り手で再確認が必要です。再合成、実DAW、実時間性能、聴感はこの試験の対象外です。

## en

The sender validates the trusted package and cast. The example permits four lower-voice substitutions. Use `extended extended exact` to require exact IPA. Supply the receipt SHA-256 independently as `$approved`. Hashing received data alone cannot establish trust. The receiver reads the selected audio directly from OSTFP at frame 19688 without Node.js, Python or a model. Reapprove changes. No regeneration, DAW, real-time or listening test here.

## es

El emisor comprueba el paquete y el reparto. El ejemplo admite cuatro sustituciones en la voz grave. Para IPA exacto usar `extended extended exact`. Obtener el SHA-256 del comprobante por un canal independiente de confianza y asignarlo a `$approved`. El receptor lee el audio de OSTFP desde la muestra 19688 sin Node.js, Python ni modelo. Los cambios requieren nueva aprobación. Sin resíntesis, DAW, pruebas en tiempo real ni evaluación auditiva.

## zh

发送端核对可信的工程文件与歌手选择。本例允许低声部四处近似发音。要求精确 IPA 时使用 `extended extended exact`。通过独立可信渠道取得确认文件的 SHA-256 并赋给 `$approved`。接收端直接从 OSTFP 读取音频，起点为第 19688 帧，无需 Node.js、Python 或模型。修改后需重新确认。本测试不含重新合成、真实 DAW、实时性能或听感评价。

## Example contract

* `playbackReceipt(bytes,pin,cast,policy) → Promise<{receipt,receiptSha256,changes}>`. Trusted sender uses the existing singing-transfer/2 checks. Only the two fixed voice IDs and extended/compact variants are supported. The receipt carries no commands or audio. It is a host-side record outside the package, not an OSTFP amendment.
* ASCII lines ending in LF, no extra fields. Version, whole-package SHA-256, score SHA-256, absolute start frame, length including 480 tail frames, IPA policy, then voice ID, singer, substitution count and WAV SHA-256 for lead then lower. Decimal integers. Lowercase hex. The trusted digest binds the full record including timing and consent. The C++ reader relies on the sender for score projection, IPA and consent validation.
* `singing_example::openStoredDuet(archiveBytes,receiptBytes,trustedReceiptSha256) → StoredDuet` validates identities and reads the two fixed asset paths using the C++ SDK on the control thread. Stored ZIP32, ordinary ASCII paths, up to 8 members, 2000000 bytes and 1024 receipt bytes. Reject errors before publishing audio. No automatic alternate singer or partial success.
* `audio.stems.at(voiceId)` and `audio.mix` own mono signed PCM16 LE at 48000 Hz. `PCM::read(absoluteFrame,floatBuffer,count)` returns overlap and fills out-of-range frames with zeros. CLI outputs voice.lead.s16le, voice.lower.s16le, mix.s16le and padded blocks.f32. Windows x64 LLVM-MinGW Clang 23.1.6. Node.js 24.19.0 reference compared three casts, 148584 frames each, and 149060 float samples per cast including padding. Fifteen receiver and two sender refusals. Example only, no stable ABI.
