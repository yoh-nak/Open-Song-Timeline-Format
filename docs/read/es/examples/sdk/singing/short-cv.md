# CV · 25 ms · 24 kHz

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/singing/short-cv.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/singing/short-cv.md) [![Español](../../../../../images/nav/lang-es.svg)](short-cv.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/singing/short-cv.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/singing/short-cv.md)

[Español](#es)


[25–70 ms](short-tail.md) · [English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Python](../../../../../../examples/sdk/singing/check_short_cv.py) · [IPA](timed-ipa.md) · [CLI](../../../../../../examples/sdk/singing/preview.py)

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -X utf8 examples/sdk/singing/check_short_cv.py build/short-cv24
python -X utf8 examples/sdk/singing/preview.py build/short-cv-take --score build/short-cv24/moon.ostf --tracks lead --independent-attacks --frames 0 24000
```

```text
moon.ostf   つ     き     と     ほ     し     の     し     た
frame        0   3000   6000   9000  12000  15000  18000  21000

probe /ta/ · MIDI 48
frame       0   30  48                     192 200             600
            |stop|burst ───────────────────────| a ─────────────|
fade old    |──────────────────────────────|
fade new    |───────|

RMS [0,120)        warm               bright
/p/             533 → 1864          479 → 1793
/t/             500 → 1532          463 → 1422
/k/             696 → 2172          647 → 1991
/s/             931 → 2587          931 → 2587
/m/             486 → 1956          254 → 1109
```

Windows x64 · CPython 3.12.14 · mono PCM16 · 17 onsets · 2 timbres

## en

Compare warm-before.wav with warm.wav or the bright pair. Each excerpt lasts one second at RMS 3000. The CLI writes the same interval without normalization. The table uses separate 25 ms probes before level matching.

The former 8 ms attack covered almost all of a short consonant. The preview now scales it between 2 and 8 ms, using closure release for stops and affricates, 30% of the onset for fricatives and 40% for sonorants. This leaves the gate, oscillator phase and vowel samples unchanged. The timed /s/ probe kept its 206 frames. Checked six lengths for /t/, partial renders and an edit. No listening, intelligibility, DAW or real-time test.

## ja

「月と星の下」は warm-before.wav と warm.wav、または bright の組で比較できます。各1秒で実効値を3000に揃えました。CLI例は同一区間を音量補正なしで出力します。表は別途合成した25ミリ秒の試験音で、音量補正前の最初の5ミリ秒の実効値です。

以前の8ミリ秒のフェードは、短い子音のほぼ全体を覆っていました。破裂音と破擦音では閉鎖が解ける頃、摩擦音では子音長の30%、共鳴音では40%を目安に、2〜8ミリ秒で立ち上げます。音符長と位相を保ち、母音部分のサンプルは変えません。時刻指定した /s/ は206フレームのままです。/t/ の長さ6種類、途中合成、発音編集を確認しました。聴感、明瞭度、実DAW、リアルタイムは未検証です。

## es

Compare warm-before.wav con warm.wav o el par bright. Los extractos duran un segundo con valor eficaz 3000. La CLI escribe el mismo tramo sin normalizar. La tabla usa pruebas independientes de 25 ms antes de igualar niveles.

El fundido de 8 ms cubría casi toda la consonante breve. Ahora dura entre 2 y 8 ms, según la apertura de oclusivas y africadas, el 30 % del ataque de fricativas o el 40 % de sonantes. Se conservan duración, fase y muestras de la vocal. La /s/ temporizada mantuvo sus 206 muestras. Se probaron seis duraciones de /t/, tramos parciales y una edición. Sin escucha ni pruebas de inteligibilidad, DAW o tiempo real.

## zh

比较 warm-before.wav 和 warm.wav 或 bright 组。各片段时长一秒，均方根为 3000。命令行示例输出同一区间的未归一化音频。表格采用另外合成的 25 毫秒测试音，测量音量匹配前的前 5 毫秒。

原有 8 毫秒淡入几乎覆盖整个短辅音。现在淡入为 2–8 毫秒，塞音和塞擦音依据闭塞释放时间，擦音取辅音时长的 30%，响音取 40%。音符时长、相位及元音采样保持一致。定时 /s/ 仍为 206 帧。已验证 /t/ 的六种时长、区间合成和发音编辑。未试听或验证可懂度、实际 DAW 和实时运行。

Machine-assisted translations · 機械翻訳補助 · Traducciones asistidas · 机器辅助翻译
