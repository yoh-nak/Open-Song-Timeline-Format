# --s-flat-entry · -sflatentry/2 · offline-singing/0.2

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/short-flat-entry.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/short-flat-entry.md) [![Español](../../../../../images/nav/lang-es.svg)](short-flat-entry.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/short-flat-entry.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/short-flat-entry.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/phoneme-window/check_short_flat_entry.py) · [--rest-s-phase](rest-s-phase.md) · [Long /s/](s-flat-entry.md)

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

Windows x64 · CPython 3.12.14 · 48 kHz mono s16le · MIDI 60 · sShortFlatEntry

```powershell
$env:PYTHONPATH = "sdk/python/src;examples/sdk/offline-singing"
python -B -X utf8 examples/sdk/phoneme-window/check_short_flat_entry.py build/short-flat-demo
```

`--glottal --sibilant --soft-onset --s-release --s-onset-level --s-i-entry --s-i-rise --s-i-cycle-crest --s-i-bend-crest --s-i-offset-crest --s-flat-entry --brief-s`

| /si/ · 5500-frame gap · 500-frame /s/ | 0–6 ms vs 40–100 ms · before dB | after dB | 40–100 ms · cents before / after |
|---|---:|---:|---:|
| extended | −10.034 | −6.684 | −0.097 / −0.097 |
| compact-wide | −9.387 | −5.983 | −0.137 / −0.137 |

## en

Use a new directory. The same optional flag now advertises /2. Refresh capabilities and discard /1 cache matches. Horizontal pitch lanes now follow the plain short attack ramp. For /s/ lengths 96, 192, 384, 480, 574, 575, 576 and 577 frames across five vowels and two profiles, mismatches fell from 52/80 to zero. The control replays /1 behavior by omitting sShortFlatEntry. After a rest both full phrases matched the no-curve PCM and mix. Resuming at either phone reproduced PCM and states. Table levels use raw stems. Before and after WAV previews use RMS 2000. No listening, commercial host or realtime tests.

## ja

新しい出力先を使います。既存オプションのエンジン識別子が /2 に変わります。能力を再取得し、/1 のキャッシュを再利用しないでください。短い子音でも水平線とカーブ省略時に同じ立ち上がり処理を使います。/s/ が96、192、384、480、574、575、576、577フレームの5母音・2音源で、不一致は80条件中52件から0件になりました。比較用に sShortFlatEntry を外して /1 の動作を再現しました。休符後の /si/ では両音源で主声部とミックスがカーブ省略時と一致し、子音と母音のどちらから再開してもPCMと状態が一致しました。表は音量調整前の実測値です。試聴用はRMS 2000です。聴感、市販ホスト、実時間動作は未検証です。

## es

Use una carpeta nueva. La misma opción anuncia /2. Actualice las capacidades y no reutilice la caché /1. La curva plana sigue la misma rampa de ataque breve que una nota sin curva. En cinco vocales, dos voces y duraciones de /s/ de 96, 192, 384, 480, 574, 575, 576 y 577 muestras, las diferencias bajaron de 52/80 a cero. Se reprodujo /1 sin sShortFlatEntry. Tras la pausa coincidieron la voz principal y la mezcla sin curva. Al reanudar desde ambos fonemas coincidieron PCM y estados. Tabla sin normalizar, copias RMS 2000. Sin pruebas de escucha, host comercial ni tiempo real.

## zh

使用新目录。同一选项现在声明 /2。刷新能力信息，不复用 /1 缓存。水平曲线与无曲线音符使用相同的短起音处理。对五个元音、两种音源和 96、192、384、480、574、575、576、577 帧的 /s/，波形不一致从 52/80 降到零。去掉 sShortFlatEntry 还原 /1 行为。休止后主声部和混音均与无曲线版本一致。从辅音或元音恢复时 PCM 和状态一致。表中为原始电平，试听副本 RMS 2000。未验证听感、商业宿主或实时运行。
