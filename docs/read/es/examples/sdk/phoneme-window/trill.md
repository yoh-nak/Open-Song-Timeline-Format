# coro / corro · --trill-r

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/trill.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/trill.md) [![Español](../../../../../images/nav/lang-es.svg)](trill.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/trill.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/trill.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Test](../../../../../../examples/sdk/phoneme-window/check_trill.py) · [--trill-contrast](short-r.md) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Host](../../../../../../examples/sdk/offline-singing/negotiate.py) · [Delivery](delivery.md) · [ɾ](../offline-singing/tap-r.md)

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

Windows x64 · CPython 3.12.14 · offline-singing/0.2 · mono 48 kHz s16le

```powershell
$env:PYTHONPATH = "sdk/python/src;examples/sdk/offline-singing"
python -B -X utf8 examples/sdk/phoneme-window/check_trill.py build/trill-demo
```

```text
--glottal --tap-r --trill-r
supportedIPA += r
trillMinimumFrames = 2304
voice.lead     72000                 78000
coro  k o ɾ o  |                  ▾    | o
corro k o r o  |  ▾     ▾     ▾     ▾  | o
```

| Singer | IPA / X-SAMPA | RMS dips in 125 ms | Following vowel Hz |
|---|---|---:|---:|
| compact | ɾ / 4 | 1 | 349.230 |
| compact | r / r | 4 | 349.230 |
| extended | ɾ / 4 | 1 | 349.229 |
| extended | r / r | 4 | 349.229 |

## en

Use a new folder. Each RMS-matched AB file plays coro then corro. The opt-in trill fits at least two tongue contacts into the authored gate at roughly 29 per second. The reference host raises ValueError below 48 ms. This limit belongs to this engine. Count separate runs below 46% of peak 6 ms RMS at 1 ms steps. Both stems and the mix matched across notations. Four exact restarts. Short gate, language exclusion, missing model, singer version mismatch and absent engine support blocked output. No listening, external voicebank, commercial DAW or realtime test.

## ja

新しい出力先を使います。実効値を合わせた比較WAVは coro、corro の順です。巻き舌を有効にすると、指定区間に毎秒約29回を目安に最低2回の舌の接触を収めます。48ミリ秒未満は参照ホストが ValueError を返します。この下限は本エンジン固有です。6ミリ秒の実効値を1ミリ秒ずつ測り、最大値の46%を下回る区間を数えました。両表記で2声部とミックスが一致し、途中再開4件も一致しました。短い区間、言語別の非対応、モデル不足、歌手の版違い、エンジン非対応では出力を拒否しました。試聴、外部音源、市販DAW、リアルタイムは未検証です。

## es

Use una carpeta nueva. Los WAV con RMS igualado reproducen coro y luego corro. La vibrante múltiple opcional ajusta al menos dos contactos a unas 29 pulsaciones por segundo. El anfitrión devuelve ValueError por debajo de 48 ms, límite de este motor. Se cuentan intervalos bajo el 46 % del RMS máximo en ventanas de 6 ms cada milisegundo. Ambas voces y la mezcla coincidieron entre notaciones. Cuatro reanudaciones exactas. Se rechazaron duración corta, exclusión por idioma, modelo ausente, versión de voz incorrecta y motor incompatible. Sin escucha, bancos externos, DAW comercial ni tiempo real.

## zh

请使用新目录。比较 WAV 已匹配 RMS，先播 coro 再播 corro。启用颤音后按每秒约 29 次安排至少两次舌尖接触。此引擎要求至少 48 毫秒，否则示例宿主返回 ValueError。按 1 毫秒步长测量 6 毫秒 RMS，统计低于峰值 46% 的独立区间。两种记法的两个声部与混音均一致，四次恢复完全一致。时长不足、语言不支持、缺少模型、歌手版本不符及引擎不支持均拒绝输出。未做听评、外部音库、商业 DAW 或实时测试。
