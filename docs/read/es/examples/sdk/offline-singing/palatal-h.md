# Offline singing 0.2 · ひ · OSTF 6.0.0

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/palatal-h.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/palatal-h.md) [![Español](../../../../../images/nav/lang-es.svg)](palatal-h.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/palatal-h.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/palatal-h.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Test](../../../../../../examples/sdk/offline-singing/check_palatal_h.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Song](blue-sky.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_palatal_h.py hi-demo
```

```text
hi.ostf   48 kHz    100320       103200             107520
A                     | h  60 ms   | i       90 ms     |
B                     | ç  60 ms   | i       90 ms     |
```

| Singer | A · 4–11.8 kHz | B · 4–11.8 kHz | B · i (Hz) |
|---|---:|---:|---:|
| extended | 0.44% | 17.83% | 440.01 |
| compact-wide | 0.50% | 16.24% | 261.67 |

<a id="ja"></a>
## 日本語

「あおいそらへ」の「はねをひろげて」で「ひ」にだけ ç を指定します。両声部で未対応の診断を確認し、A では fallback.json で明示的に h に置換します。B は --glottal --palatal-h でシンガーの i の響きに摩擦音を重ね、母音の直前で弱めます。「は」の h はそのままです。

hi-ab.wav は主旋律の抜粋、duet-ab.wav は二声全体です。各声部構成の全長で実効値をそろえ、A、B の順に収録しました。表は子音開始15 ms後から5 msずつ6区間の高域パワー比の平均です。子音と母音からの再開、主旋律の音程変更後の差分ミックスは全合成と一致しました。未試聴で、多言語一般やリアルタイム動作は未検証です。

<a id="en"></a>
## English

Only ひ in はねをひろげて uses explicit ç. Both voices first report an unsupported phone. A uses fallback.json to approve h. B uses --glottal --palatal-h to add friction shaped by the singer’s i and taper it into the vowel. The h in は stays unchanged.

Compare the lead excerpt hi-ab.wav or the whole duet duet-ab.wav in A/B order, RMS matched over each full arrangement. The table averages high-band power fractions over six 5 ms windows starting 15 ms into the consonant. Resumes at both boundaries and the mix after a lead pitch edit matched fresh renders. Listening, general multilingual coverage and real time remain untested.

<a id="es"></a>
## Español

Solo ひ en はねをひろげて lleva ç explícita. Ambas voces detectan el fonema incompatible. A autoriza h mediante fallback.json. B usa --glottal --palatal-h para añadir fricción según la resonancia de i de cada voz y atenuarla al llegar a la vocal. Se conserva la h de は.

hi-ab.wav contiene un fragmento de la melodía y duet-ab.wav el dúo completo, en orden A/B con RMS igualado sobre cada versión completa. La tabla promedia la fracción de potencia aguda en seis ventanas de 5 ms desde los 15 ms de la consonante. Al reanudar desde la consonante o la vocal y al editar la altura de la melodía, el audio coincidió con la síntesis completa. Faltan pruebas de escucha, cobertura multilingüe general y tiempo real.

<a id="zh"></a>
## 简体中文

在「はねをひろげて」中仅为「ひ」明确指定 ç。两个声部均报告不支持此音素。A 通过 fallback.json 明确替换为 h。B 使用 --glottal --palatal-h，按各歌手的 i 共鸣加入摩擦声，在元音前逐渐减弱。「は」仍用 h。

hi-ab.wav 是主旋律片段，duet-ab.wav 是完整二重唱。各组按完整音频匹配均方根电平，先 A 后 B。表中高频功率占比从辅音起点后 15 毫秒开始，取六个 5 毫秒窗口的平均值。从辅音或元音恢复合成、修改主旋律音高后局部混音，结果均与完整合成一致。尚未试听，也未验证通用多语言能力或实时运行。
