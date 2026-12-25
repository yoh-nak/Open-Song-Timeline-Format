# offline-singing/0.2 · register_si.py

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/register-si.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/register-si.md) [![Español](../../../../../images/nav/lang-es.svg)](register-si.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/register-si.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/register-si.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Score](../../../../../../examples/sdk/offline-singing/register_si.py) · [Monitor](../../../../../../examples/sdk/offline-singing/swap_si.py) · [Verification](../../../../../../examples/sdk/offline-singing/check_register_si.py) · [Pitch](../../../../../../examples/sdk/offline-singing/check_approach.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/register_si.py" short
python -B -X utf8 "$d/check_register_si.py" short
~~~

~~~text
Windows x64 · CPython 3.12.14 · Python SDK 1.1.27 · 48000 Hz mono s16
short/{original,reverse}/direct.wav → joined.wav   RMS 2048 ±0.1
MIDI                45       57       69       81
/s/ frames         600      720      840      900
/i/ ms              50       60     87.5      100
2 routes × 2 stems × 4 notes
±0.5 ms RMS        202–432 → 663–1321
/i/ RMS ratio      0.9696–1.0014
center |Δ pitch|   0.01–0.42 cents vs MIDI, unchanged
~~~

## ja

[高音の補正](support-si.md#ja)

[声部を入れ替える例](swap-si.md#ja)と同じ2通りで、スペイン語の /si/ を短く歌わせます。各フォルダーで音量を合わせた2本を比較してください。10 ms以下の /s/ は補正を見送り、12.5 msまで徐々に強めます。摩擦音は同じ子音の中から取り出し、弱い母音では重ねる量を減らします。変化は試聴用ミックスに限ります。

表は声部ごとの値です。母音中央の自己相関で測った音程で、出だしの音程は未評価です。100800フレームから再合成したコーラスと全体合成が両方で一致しました。高音の弱さは残っています。共通コードを使う参照実装での測定で、聴感、各言語の明瞭度、他社製品、実機DAW、リアルタイム動作は未評価です。

## en

[High notes](support-si.md#en)

Use both [voice assignments](swap-si.md#en) with brief Spanish /si/. Compare the matched files within each folder. Skip /s/ up to 10 ms and fade in correction up to 12.5 ms. Only the monitor borrows friction from within that consonant, adding less for weak vowels.

The table measures individual stems. Autocorrelation estimates pitch at the vowel center only. Both backing resumes at frame 100800 matched full renders. High notes remain weak. The reference processes share code. Listening, language intelligibility, third-party products, DAWs and real-time operation remain untested.

## es

[Agudos](support-si.md#es)

Pruebe ambas [asignaciones](swap-si.md#es) con /si/ breve en español. Compare los archivos igualados de cada carpeta. Se omite la corrección hasta 10 ms de /s/ y aumenta gradualmente hasta 12,5 ms. Solo la mezcla de escucha reutiliza fricción de la misma consonante, con menor aporte en vocales débiles.

La tabla mide cada voz por separado. La autocorrelación estima el tono solo en el centro de la vocal. Ambas reanudaciones en el cuadro 100800 coincidieron con la síntesis completa. Los agudos siguen débiles. Los procesos comparten código. Sin evaluar escucha, inteligibilidad por idioma, terceros, DAW ni tiempo real.

## zh

[高音补偿](support-si.md#zh)

使用两种[声部分配](swap-si.md#zh)合成短西班牙语 /si/。在各目录内比较音量匹配的文件。/s/ 不超过10毫秒时跳过处理，随后逐渐增强至12.5毫秒。仅在监听混音中取同一辅音内的摩擦音，元音较弱时减少叠加量。

表中数据按单声部测量。自相关仅估计元音中点的音高。两次从第100800帧恢复的和声均与完整合成一致。高音仍偏弱。两个参考进程共享部分代码。尚未评估听感、各语言清晰度、第三方产品、真实 DAW 和实时运行。
