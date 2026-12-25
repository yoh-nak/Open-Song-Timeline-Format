# offline-singing/0.2 · connected_mix.py

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/connected-mix.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/connected-mix.md) [![Español](../../../../../images/nav/lang-es.svg)](connected-mix.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/connected-mix.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/connected-mix.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Input](../../../../../../examples/sdk/offline-singing/check_connected_si.py) · [Mix](../../../../../../examples/sdk/offline-singing/connected_mix.py) · [Test](../../../../../../examples/sdk/offline-singing/check_connected_mix.py) · [Receipts](../../../../../../examples/sdk/offline-singing/reuse.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/check_connected_si.py" phrase
python -B -X utf8 "$d/connected_mix.py" phrase
python -B -X utf8 "$d/check_connected_mix.py" phrase
~~~

~~~text
Windows x64 · CPython 3.12.14 · Python SDK 1.1.27
phrase/balance/{lead}-{lower}/   compact × extended (2 × 2)
mix.wav + placement.json         48 kHz s16 mono
start frame 28800                body 162000 + tail 480 = 162480 frames
before.wav / after.wav           RMS 2048 ± 0.1
                      −80 ms      −60 ms           /s/      +20 ms
analysis               |───────────────────────────│─────────|
attenuation                        ╲_____ ≤1.5 dB _╱
mean peak RMS drop, 1 ms hop     before     after     smaller by >0.001 dB
 5 ms                              7.883     7.563         16/20
10 ms                              4.557     4.172         20/20
15 ms                              4.068     3.635         20/20
~~~

## ja

[遅れて入る下声](staggered-si.md#ja)

[連続フレーズ](connected-s.md#ja)の主旋律と下声を4通りに組み合わせます。同じスコア、同じPCM配置のローカル合成記録を照合し、声部は変更しません。/s/ 直前60 msの母音で、2声が強め合う部分だけをミックス時に緩やかに下げます。配置は未正規化の mix.wav 用で、試聴用の2ファイルは全体の実効値を揃えています。

5箇所×4配役で、隣り合う窓の最大低下量を1 ms刻みで調べ、平均しました。部分合成と全合成から同じミックスを得ました。異なるスコア、声部の逆転、開始位置・長さの不一致、変更されたWAVを拒否。配置JSONは参照例専用です。聴感、言語別の明瞭度、実機DAW、リアルタイム動作は未検証です。

## en

[Staggered voices](staggered-si.md#en)

Combine the [connected phrase](connected-s.md#en) in four casts. Check trusted local receipts for matching score and PCM placement. Leave both stems intact. Over the last 60 ms of a vowel before /s/, gently attenuate only positive reinforcement in the sum. Placement describes the unnormalized mix.wav. Both listening files use matched whole-file RMS.

The table averages the largest adjacent-window drop per transition with a 1 ms hop across five entries and four casts. Full and resumed mixes matched. Different scores, swapped roles, mismatched starts or lengths and a modified WAV failed. Placement JSON is example-only. Listening, language intelligibility, actual DAWs and real time remain untested.

## es

[Entradas escalonadas](staggered-si.md#es)

Combine la [frase enlazada](connected-s.md#es) en cuatro repartos. Se verifican los registros locales de confianza, el mismo archivo de origen y la posición PCM. Las pistas se conservan. En los últimos 60 ms de vocal antes de /s/ se atenúa suavemente solo el refuerzo positivo en la suma. La posición corresponde a mix.wav sin normalizar. Los dos archivos de escucha tienen el mismo RMS global.

La tabla promedia la caída máxima entre ventanas adyacentes con paso de 1 ms en cinco entradas y cuatro repartos. Las mezclas completa y reanudada coincidieron. Se rechazaron orígenes distintos, roles invertidos, diferencias de inicio o duración y un WAV modificado. El JSON de posición solo sirve para el ejemplo. Sin evaluar escucha, inteligibilidad por idioma, DAW real ni tiempo real.

## zh

[错开进入的声部](staggered-si.md#zh)

对[连续乐句](connected-s.md#zh)采用四种声部分配。核对可信本地记录、相同源文件和PCM位置，保留两个原声部。仅在 /s/ 前60毫秒元音内平滑衰减两声部相互增强的混音部分。位置数据对应未归一化的 mix.wav。两份试听文件按整段RMS匹配。

表中对五个位置和四种分配以1毫秒步长测量相邻窗口最大降幅并取平均。完整合成与局部合成的混音一致。拒绝不同源文件、声部对调、起点或长度不符以及修改过的WAV。位置JSON仅用于本示例。尚未验证听感、各语言清晰度、真实DAW和实时运行。
