# す ah sí 雨 est · offline-singing/0.2 · --open-mid-balance

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/open-mid-balance.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/open-mid-balance.md) [![Español](../../../../../images/nav/lang-es.svg)](open-mid-balance.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/open-mid-balance.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/open-mid-balance.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Score](../../../../../../examples/sdk/offline-singing/mixed.ostf) · [IPA map](../../../../../../examples/sdk/offline-singing/compact.json) · [Switch test](../../../../../../examples/sdk/offline-singing/check_mixed_open_mid.py) · [Pitch test](../../../../../../examples/sdk/offline-singing/check_mixed_open_pitch.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python -B -X utf8 examples/sdk/offline-singing/check_mixed_open_mid.py mixed-test
python -B -X utf8 examples/sdk/offline-singing/check_mixed_open_pitch.py mixed-test
~~~

~~~text
Windows x64 · CPython 3.12.14 · 48 kHz · 120 → 60 BPM
                    ja    en    es    zh    fr
extended           s ɯ    ɑ    s i    y     ɛ
compact-wide       s ɯ    ɑ    s i    y     ɛ
compact + map      s u    a    s i    i     e

lead PCM [21000,252480) · 480 frames of release
est      [204000,252000) · MIDI 81 · +400 cents [216050,228050)
20 ms RMS range, dB · 5 ms hop · window starts 200–600 ms into /ɛ/
extended       16.68 → 10.13
compact-wide    6.40 →  4.46
mixed-test/comparison/compare.html
~~~

## ja

参照CLIの `--mid-vowel-balance` に `--open-mid-balance` を加え、音色ごとの /ɛ/ の共鳴を使います。新しいエンジンIDで再合成してください。[段階的な音程変化](mid-vowel-step.md#ja) の設定も使い、元のスコアの主旋律末尾を変えた2声の例で検証しました。

Compactでは明示した4件の近似が必要です。指定しない場合は未対応音素を報告し、合成しません。切り替え後もノート、歌詞との対応、音素時刻、下声を維持し、途中合成12区間が通し合成と一致しました。上記HTMLで直接 /ɛ/ を歌える2音色の補正前後を比較できます。指定IPAだけの試験で、言語全般の発音、聴感、実DAW、リアルタイムは未評価です。

## en

Add `--open-mid-balance` to `--mid-vowel-balance` in the reference CLI to use each singer’s /ɛ/ resonances. Render again with the new engine ID. The two-voice fixture changes the last lead note of the linked score and uses [step compensation](mid-vowel-step.md#en).

Compact needs four explicit approximations here. Without them strict rendering reports unsupported phones and stops. Switching preserved notes, lyric links, phone times and the lower stem. Twelve excerpts matched full renders. The HTML compares matched pairs for both native /ɛ/ profiles. Only the supplied IPA was tested. General language coverage, listening quality, DAW and real-time performance remain unverified.

## es

Añada `--open-mid-balance` a `--mid-vowel-balance` en la CLI de referencia para usar las resonancias de /ɛ/ de cada voz. Vuelva a sintetizar con el nuevo ID. El ejemplo a dos voces modifica la última nota principal y usa [compensación de saltos](mid-vowel-step.md#es).

Compact requiere cuatro aproximaciones explícitas. Sin ellas el modo estricto informa de los fonemas no admitidos y se detiene. Se conservaron las notas, los enlaces de letra, los tiempos fonéticos y la voz inferior. Doce fragmentos coincidieron con la síntesis completa. El HTML compara ambos perfiles con /ɛ/ nativa. Solo se probó el IPA indicado. Sin evaluación lingüística general, auditiva, en DAW ni en tiempo real.

## zh

在参考 CLI 的 `--mid-vowel-balance` 上添加 `--open-mid-balance`，利用每个音色自身的 /ɛ/ 共鸣。请用新引擎 ID 重新合成。双声部示例修改了原谱主旋律的最后一个音符，并使用[阶梯音高补偿](mid-vowel-step.md#zh)。

Compact 需要明确指定四处近似发音。未指定时严格模式报告不支持的音素并停止。切换后音符、歌词关联、音素时刻及低声部保持一致。12 个片段与完整合成一致。HTML 提供两种直接支持 /ɛ/ 的音色的等响度对比。仅验证指定 IPA，未评估完整语言支持、听感、实际 DAW 或实时运行。
