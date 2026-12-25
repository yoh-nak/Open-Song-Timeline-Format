# offline-cast/1 · hybrid

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/hybrid.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/hybrid.md) [![Español](../../../../../images/nav/lang-es.svg)](hybrid.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/hybrid.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/hybrid.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Stems](stems.md) · [Timing](latency.md) · [Host](../../../../../../examples/sdk/phoneme-window/cast_fallback.py) · [Receiver](../../../../../../examples/sdk/phoneme-window/read_cast.mjs) · [Test](../../../../../../examples/sdk/phoneme-window/check_cast_hybrid.py)

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

Windows x64 · CPython 3.12.14 · Node.js 24.19.0 · built `sdk/typescript/dist/index.js`

```powershell
$env:PYTHONPATH = "sdk/python/src;examples/sdk/offline-singing"
python -B -X utf8 examples/sdk/phoneme-window/check_cast_hybrid.py build/cast-combine
```

`deliver(path, source, saved, registry, include_stems=True, **settings) -> str`  
`bounce(source, saved, registry, start, end, *, project, approved, voice_id=None, hybrid=False, **settings) -> dict`

```text
48 kHz s16le · [12000,252480)
voice.lead    stored ──┐    live ──┐
voice.lower     live ──┤  stored ──┤
                       ↓           ↓
                floor((lead + lower) / 2)
```

```json
{"mode":"hybrid","voiceModes":{"voice.lead":"stored","voice.lower":"live"},"missingBanks":["voice.lead"],"unregistered":[],"startFrame":104000,"frameCount":12000}
```

## en

Use hybrid=True for a mix when only some singers are available. The response above omits the binary mix. Each new stem carries requestId and capabilities. Keep the approved archive hash separately. The host checks the entire archive, reconstructs requests with saved capabilities for missing voices and queries available engines. All IDs and clocks must match before synthesis. Stale data, older stems without identities or a solo request with hybrid=True raise ValueError. With no routes the host plays the stored mix. With all routes it renders offline. The default keeps whole-mix fallback. Both directions matched 240,480 frames and the missing file case matched 12,000. A +20 live sample test produced +10 after mixing. Two reference voices only. No listening, commercial DAW or realtime test.

## ja

一部の音源だけが使える場合はミックスに hybrid=True を指定します。上の応答例ではバイナリの mix を省略しています。新しく保存する声部には requestId と capabilities が付きます。確認済みアーカイブのハッシュは別に管理します。ホストは保存音声全体を検証し、不足した声部には保存済みの能力情報を使い、使える音源には問い合わせて合成要求を再構築します。全IDと時間軸が一致してから合成します。古い要求、識別情報のない旧声部、単独再生との併用は ValueError になります。全音源が不足すれば保存ミックスを再生し、全音源が揃えばオフライン再合成します。既定では従来のミックス単位の切り替えを維持します。主旋律とコーラスを入れ替えた両条件で240,480フレーム、音源ファイル消失時は12,000フレームが一致しました。再合成の1サンプルを試験用に20増やすとミックスは10増えました。試験音源2声部のみ。聴感、市販DAW、リアルタイム動作は未検証です。

## es

Use hybrid=True para mezclar cuando solo están disponibles algunos cantantes. El ejemplo omite los bytes de mix. Cada nueva pista incluye requestId y capabilities. Guarde el hash aprobado por separado. El anfitrión verifica el archivo, reconstruye las peticiones con las capacidades guardadas de las voces ausentes y consulta los motores disponibles. Comprueba los identificadores y el reloj antes de sintetizar. Datos obsoletos, pistas sin identidad y la combinación con voz individual producen ValueError. Sin rutas se reproduce la mezcla y con todas se sintetiza sin conexión. Por defecto se conserva el cambio de mezcla completa. Coincidieron 240 480 cuadros en ambos sentidos y 12 000 al faltar un archivo. Una muestra aumentada en 20 produjo un aumento de 10 en la mezcla. Solo dos voces de prueba. Sin escucha, DAW comercial ni tiempo real.

## zh

部分音源可用时，对混音指定 hybrid=True。示例省略 mix 的二进制数据。新保存的声部带有 requestId 和 capabilities。请单独保存已确认的存档哈希。宿主验证整个存档，用保存的能力信息重建缺失声部的请求，并查询可用引擎。所有标识与时间轴一致后才合成。过期请求、缺少标识的旧分轨或同时请求单独声部会触发 ValueError。全部缺失时播放保存的混音，全部可用时离线合成。默认保留整段混音切换。两种组合均匹配 240,480 帧，文件缺失时匹配 12,000 帧。测试中重新合成的单个样本增加 20，混音增加 10。仅测试两个参考声部，未验证听感、商业 DAW 或实时运行。
