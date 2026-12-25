# +100 → 0 cents · 25 ms · /o/ → /a/ or /sa/

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/gap-bends.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/gap-bends.md) [![Español](../../../../../images/nav/lang-es.svg)](gap-bends.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/gap-bends.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/gap-bends.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Test](../../../../../../examples/sdk/offline-singing/check_gap_bends.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [IPA](gap-contexts.md) · [25 ms](../phoneme-window/short-rest.md)

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -X utf8 examples/sdk/offline-singing/check_gap_bends.py build/settled-final/gap_bends
```

Windows x64 · CPython 3.12.14 · offline-singing/0.2 · extended · mono s16le · 48 kHz

| /o/ · MIDI 55 | 0 cents | 10 ms RMS · dB | first Δ · frames |
|---|---:|---:|---:|
| → /a/ | 150 ms | −10.595 → −8.828 | −856 |
| → /sa/ | 150 ms | −10.738 → −8.974 | −855 |
| → /a/ | 90.10 ms | −10.459 → −9.339 | −941 |
| → /a/ | 50 ms | −11.991 → −11.991 | — |

## en

With --gap-vowel-balance and --settled-release, a linear bend that has returned to zero can now use short-gap release shaping. The effect grows from 60 to 120 ms of stable pitch before the phoneme ends. The table compares adding --settled-release, relative to the same vowel 60–20 ms before its end. Negative frame offsets count back from that end. The three changed cases preserved the 1200 silent samples and following note. Active, offset and step curves, a bend on the next direct vowel and the flat control were unchanged in this fixture. A one-tick same-voice note overlap was rejected before engine contact.

The breath-tail engine ID now contains breathtail2. Regenerate older caches. A shared variable had disabled the phrase swell on some vowels lasting about 333–450 ms. Restoring it moved one 5 ms window in the linked tempo test from −5.969 to −6.058 dB. Listening, DAWs and real-time performance remain untested.

## ja

--gap-vowel-balance と --settled-release を併用すると、直線補間の音程カーブが0セントに戻った後、短い休符向けの減衰処理が働きます。音素の終了まで音程が安定していた時間が60〜120 msの間で効果を徐々に強めます。表は --settled-release の追加前後を比較しています。基準は同じ母音の末尾60〜20 ms前で、負のフレーム数は終了位置から最初の波形差までの距離です。

変化した3例でも、無音の1200サンプルと次の音は維持されました。語尾まで動くカーブ、0以外の音程差が残る場合、段階補間、次の母音のカーブ、カーブなしの対照例では波形が変わりませんでした。同じ声部でノートが1 tick重なる場合はエンジン接続前に拒否しました。

語尾の息を使うエンジンIDには breathtail2 が入ります。旧キャッシュは再生成してください。変数の使い回しで約333〜450 msの一部の母音から消えていた強弱を復元しました。リンク先の変速試験では、5 msの1区間が−5.969 dBから−6.058 dBに変わりました。試聴、実DAW、リアルタイム動作は未検証です。

## es

Con --gap-vowel-balance y --settled-release, la atenuación ante una pausa corta aumenta gradualmente tras 60–120 ms a cero cents después de una curva lineal. La tabla compara la adición de --settled-release con referencia al tramo de 60 a 20 ms antes del final. Las posiciones negativas se miden desde el final. Los tres casos modificados conservaron 1200 muestras en silencio y la nota siguiente. No cambiaron las curvas activas, desplazadas, escalonadas, de la vocal siguiente ni el control sin curva. Se rechazó un solapamiento de un tick en la misma voz antes de conectar.

El ID incluye breathtail2. Regenere la caché anterior. Se recuperó la dinámica perdida en algunas vocales de unos 333–450 ms por reutilizar una variable. En la prueba de tempo un intervalo de 5 ms pasó de −5,969 a −6,058 dB. Sin escucha, DAW ni tiempo real.

## zh

同时启用 --gap-vowel-balance 和 --settled-release 时，线性音高曲线回到零音分并稳定 60 至 120 ms 后，逐渐应用短休止衰减处理。表中比较添加 --settled-release 前后的结果，以同一元音结束前 60 至 20 ms 为基准，负帧数从结束点倒数。三个变化的例子都保留了 1200 个静音采样及下一音。持续变化、未回零、阶梯曲线、下一元音的曲线及无曲线对照均未改变。同声部重叠一个 tick 的音符在连接前被拒绝。

引擎 ID 包含 breathtail2，请重新生成旧缓存。修正变量复用后，部分约 333 至 450 ms 的元音恢复了原有力度变化。变速测试中一个 5 ms 区间从 −5.969 dB 变为 −6.058 dB。未验证听感、实际 DAW 或实时运行。
