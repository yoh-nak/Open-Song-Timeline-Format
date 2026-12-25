# offline-singing/0.2 · latencyFrames / tailFrames

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/latency.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/latency.md) [![Español](../../../../../images/nav/lang-es.svg)](latency.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/latency.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/latency.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Hybrid](hybrid.md) · [--quiet-closure](closure.md) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/phoneme-window/check_cast_latency.py)

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

Windows x64 · CPython 3.12.14 · Node.js 24.19.0 · built `sdk/typescript/dist/index.js`

```powershell
$env:PYTHONPATH = "sdk/python/src;examples/sdk/offline-singing"
python -B -X utf8 examples/sdk/phoneme-window/check_cast_latency.py build/cast-latency
```

`continuous.py --latency-frames 317 --tail-frames 240`  
`--latency-frames` 0…96000 (0) · `--tail-frames` 240…1440 (480) · integer frames · 48 kHz mono s16le

```text
                           prefix     body        tail      absolute end
cast.ostfp   voice.lead          0   240000         480            252480
             voice.lower       317   240000         240            252240
pickup.ostfp voice.lead        997   240000         960            252960
             voice.lower       317   240000         240            252240

start 12000 ── /s/ 21000 ── note 24000 ── /s/ 102000 ── note 108000 ── end 252000
```

## en

Use these reference engine options to check an offline host. The silent prefix simulates transport latency. The tail renders filter decay. Out-of-range arguments stop the CLI. Defaults keep the previous engine identity. Strip the prefix once before placement. Both 240,000-frame bodies matched the zero-delay reference. Both hybrid combinations matched the 240,480-frame mix. After the shorter tail ends the solo pads with silence and the mix keeps half the lead level. The two /s/ pickups stayed aligned. The partial lead edit and reused chorus matched the fresh WAVs. This measures two configurations of one engine. No device latency, third-party host, listening or realtime test.

## ja

オフラインホストの検証用に、試験エンジンの先頭に無音を加えて伝送遅延を模擬し、末尾にはフィルターの余韻を出力します。範囲外の値は起動時に拒否します。既定値では従来のエンジン識別子を維持します。配置前に先頭の遅延分を一度だけ除きます。両声部の本体各240,000フレームは遅延なしの音声と一致し、再合成と保存音声を入れ替えた両条件でもミックス全240,480フレームが一致しました。短い余韻の後は単独声部を無音で補い、ミックスでは主旋律の振幅を引き続き半分に保ちます。先行する /s/ 2か所の位置を維持し、主旋律の部分編集とコーラスの再利用でも全体合成のWAVと一致しました。同一試験エンジンの設定を変えた検証です。機器の遅延、他社ホスト、聴感、リアルタイム動作は未検証です。

## es

El prefijo de silencio simula el retardo de transporte y la cola reproduce la caída del filtro. La interfaz rechaza valores fuera de rango. Los valores predeterminados mantienen la identidad anterior. Se retira el prefijo una sola vez. Los 240 000 cuadros de cada voz coincidieron con la referencia sin retardo. Ambas combinaciones híbridas reprodujeron los 240 480 cuadros de la mezcla. Tras la cola corta se completa la pista con silencio y se mantiene la mitad de la amplitud principal. Las dos /s/ anticipadas conservaron su posición. La edición parcial y el coro reutilizado coincidieron con los WAV nuevos. Se probó un motor con distintas configuraciones. Sin pruebas de latencia física, anfitrión externo, escucha ni tiempo real.

## zh

前置静音模拟传输延迟，尾部输出滤波器衰减。命令行拒绝超出范围的值。默认值保持原引擎标识。放置前只移除一次前置静音。两个声部各 240,000 帧与无延迟参考一致，两种混合组合均匹配全部 240,480 帧。较短的尾音结束后，单轨补零，混音仍保持主唱振幅的一半。两处提前的 /s/ 位置保持不变。局部编辑主唱并复用和声后，WAV 与完整合成一致。仅测试同一引擎的不同配置，未验证设备延迟、第三方宿主、听感或实时运行。
