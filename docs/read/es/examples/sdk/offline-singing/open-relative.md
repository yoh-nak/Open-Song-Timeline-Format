# す ah sí 雨 est · offline-singing/0.2 · --open-relative

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/open-relative.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/open-relative.md) [![Español](../../../../../images/nav/lang-es.svg)](open-relative.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/open-relative.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/open-relative.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Score](../../../../../../examples/sdk/offline-singing/mixed.ostf) · [IPA map](../../../../../../examples/sdk/offline-singing/compact.json) · [Switch test](../../../../../../examples/sdk/offline-singing/check_mixed_ah.py) · [Sweep](../../../../../../examples/sdk/offline-singing/check_open_relative.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python -B -X utf8 examples/sdk/offline-singing/check_mixed_ah.py fall-test --fall
python -B -X utf8 examples/sdk/offline-singing/check_mixed_open_mid.py mixed-test
python -B -X utf8 examples/sdk/offline-singing/check_open_relative.py mixed-test
~~~

~~~text
Windows x64 · CPython 3.12.14 · 48 kHz · 120 → 60 BPM
ah       [60000,102000) · MIDI 81 · −400 cents [72050,84050)
s        [102000,108000)
20 ms RMS range, dB · 5 ms hop · window starts 200–600 ms into ah
                     --open-vowel-balance   + --open-relative
extended        /ɑ/          8.494               8.494
compact-wide    /ɑ/          3.184               3.045
compact + map   /a/          0.842               0.693
fall-test/comparison/compare.html
~~~

## ja

[開母音の補正](open-vowel-balance.md#ja) と `--mid-vowel-curve` に `--open-relative` を加えて再合成します。開始時に減衰する /ɑ/ と /a/ で、カーブ上の指定点から音量を上げる余地を見積もり、一定の減衰を減らします。設定は既定で無効です。

5言語のスコアで、/s/ 以降の音声は前回版と一致し、途中合成12区間も通し合成と一致しました。上記HTMLは変化した2音色の主旋律と二声ミックスです。最後の2コマンドは保存した母音を切り出して、線形・段階の±200、±400セントを試します。24条件で補正なしより音量差が縮小したのは19件、同じものが5件。前回版と比べると13件縮小、9件同じ、Compact-wideの段階+400と線形−200では最大0.095 dB増えました。聴感、実DAW、リアルタイムは未評価です。

## en

Add `--open-relative` to [open vowel balance](open-vowel-balance.md#en) and `--mid-vowel-curve`, then render again. For /ɑ/ and /a/ starting with negative gain, authored pitch points determine how much initial attenuation can be removed while leaving room for boosts. Off by default.

The five-language score retained identical PCM from /s/ onward and 12 excerpts matched full renders. HTML compares leads and duets for the two changed profiles. The last two commands probe isolated vowels with linear and stepped ±200 and ±400 cents. Against uncorrected audio, 19 of 24 ranges narrowed and five matched. Against the preceding option, 13 narrowed, nine matched and two widened by up to 0.095 dB (compact-wide step +400 and linear −200). Listening, DAW and real-time use are unverified.

## es

Añada `--open-relative` al [ajuste de vocales abiertas](open-vowel-balance.md#es) y a `--mid-vowel-curve` y vuelva a sintetizar. Para /ɑ/ y /a/ con ganancia inicial negativa, los puntos de tono permiten reducir la atenuación y reservar margen para aumentos. Desactivado por defecto.

En el ejemplo de cinco idiomas el PCM desde /s/ se conservó y 12 fragmentos coincidieron con la síntesis completa. HTML con voz principal y dúos para los dos perfiles modificados. Los últimos dos comandos prueban vocales aisladas con ±200 y ±400 cents lineales y escalonados. Frente al audio sin ajuste, 19 de 24 rangos disminuyeron y cinco se mantuvieron. Frente a la opción anterior, 13 disminuyeron, nueve se mantuvieron y dos aumentaron hasta 0,095 dB (compact-wide escalonado +400 y lineal −200). Sin evaluación auditiva, en DAW ni en tiempo real.

## zh

在[开元音补偿](open-vowel-balance.md#zh)和 `--mid-vowel-curve` 基础上添加 `--open-relative` 并重新合成。对于起始增益为负的 /ɑ/ 和 /a/，根据指定音高点减少固定衰减并保留提升余量。默认关闭。

五种语言示例从 /s/ 起的 PCM 保持不变，12 个片段与完整合成一致。HTML 提供两种有变化音色的主旋律和双声部对比。最后两条命令测试单独元音在线性和阶梯 ±200、±400 音分下的表现。与未补偿相比，24 项中 19 项电平范围缩小，5 项相同。与前一选项相比，13 项缩小，9 项相同，2 项最多增加 0.095 dB（compact-wide 阶梯 +400 和线性 −200）。尚未测试听感、实际 DAW 或实时运行。
