# formant-bank/1 · offline-singing/0.2

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/formant-bank.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/formant-bank.md) [![Español](../../../../../images/nav/lang-es.svg)](formant-bank.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/formant-bank.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/formant-bank.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [offline-singer/1](bound-singer.md) · [offline-cast/1](cast.md) · [Host](../../../../../../examples/sdk/offline-singing/bank_route.py) · [registered_bank_route](singer-nasal-release.md) · [Reader](../../../../../../examples/sdk/offline-singing/formant_bank.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [JSON](../../../../../../examples/sdk/offline-singing/alto.formants.json) · [Test](../../../../../../examples/sdk/phoneme-window/check_formant_bank.py) · [Node](read-issues.md) · [--s-air-overlap](s-air.md)

Machine-assisted translations · 機械翻訳補助 · Traducción asistida · 机器辅助翻译

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -B examples/sdk/phoneme-window/check_formant_bank.py build/bank-demo
```

Python · cwd `examples/sdk/phoneme-window` · PYTHONPATH → absolute `sdk/python/src`

```python
from pathlib import Path
from tempfile import TemporaryDirectory
from check_formant_bank import BANK, PIN, bank_route, cast, fixture, render

source, _ = fixture()
options = cast("extended")
cmd, identity = bank_route(BANK, PIN)
options["default"] = cmd
options["singer_bindings"]["voice.lead"] = identity
with TemporaryDirectory() as tmp:
    reports, audit = render(source, Path(tmp)/"preview", **options,
                            start_frame=12000, inspect_only=True)
    assert audit["singerBindings"]["voice.lead"]["singer"]["id"] == "alto.demo"
```

- `bank_route(path, expected_sha256) → (command, binding)` · `load_bank(path, expected) → (vowels, binding)` · ValueError
- `continuous.py --glottal --shared-boundary-resume --voicebank PATH --voicebank-sha256 SHA256` · exit 2 on resource error
- UTF-8 JSON ≤ 16384 bytes · unique keys · exact fields as in [JSON](../../../../../../examples/sdk/offline-singing/alto.formants.json) · id/version `[a-zA-Z0-9][a-zA-Z0-9._-]{0,95}`
- vowelsHz · a i u e o (+ ɯ ɑ y ɛ) · integer Hz · 180 ≤ F1 ≤ 1100 · 550 ≤ F2 ≤ 3300 · 1600 ≤ F3 ≤ 4500 · Δ ≥ 100 Hz
- voicebank.sha256 = SHA-256(file bytes) · singer.sha256 = SHA-256(UTF-8 compact key-sorted vowelsHz JSON, unescaped Unicode) · lowercase hex · model = null
- Windows x64 · CPython 3.12.14 · mono s16le · 48000 Hz · 240480 frames · /i/ [280,2220,3030] → [340,2490,3310] Hz

```text
start      /i/      first Δ       /i/ end     last Δ     end (exclusive)
12000 ─── 108000 ── 108001 ────── 156000 ──── 183509 ── 252480
lead                 60485 unequal samples (raw)
lower     ────────── reused ────────────────────────────
```

## en

Removing ɯ, ɑ, y or ɛ individually or together blocked synthesis before cache reuse.

Register the path and trusted digest locally, outside the score. The receiver checks the same bytes it parses on each launch. Missing or replaced files stop rendering. Run the test in a new directory. The snippet only checks selection. Changing /i/ with IDs and versions fixed affected the lead beyond the vowel. Restoring the table reproduced both stems and the mix. Joint pitch and timing edits matched full synthesis. Compare *-matched.wav at RMS 2200. Experimental synthetic vowels only. No SDK API, ABI or score changes, sampled bank, listening evaluation, DAW or realtime test.

## ja

ɯ・ɑ・y・ɛ を個別または一括で除いた5例で、欠落音素を報告し、保存音声の再利用前に停止しました。

ホストでファイルの場所と信頼できる照合値を登録します。スコアからは読み込みません。受け側は起動ごとに同じバイト列を照合して解析し、欠落や差し替え時は合成を中止します。上のコマンドは新しい出力先で実行してください。Python例は配役の事前確認までです。IDと版を保ち /i/ だけを変えると、主旋律の差は母音の後まで続きました。元に戻すと両声部とミックスが一致し、音程と音素時刻の同時編集でも全体合成と一致しました。比較用の *-matched.wav は RMS 2200 です。合成母音の実験例で、SDK API・ABI・スコアに変更はありません。録音声庫、聴感、DAW、実時間処理は未検証です。

## es

Al quitar ɯ, ɑ, y o ɛ por separado o en conjunto, se informó de los símbolos ausentes antes de reutilizar audio.

El anfitrión registra la ruta y la huella de confianza fuera de la partitura. En cada inicio el receptor verifica los mismos bytes que interpreta. Si faltan o cambian, detiene la síntesis. Use una carpeta nueva para la prueba. El fragmento solo comprueba la selección. Con los mismos ID y versiones, cambiar /i/ afectó a la voz principal incluso después de la vocal. Al restaurarla coincidieron ambas pistas y la mezcla. La edición conjunta de tono y tiempos coincidió con la síntesis completa. Compare *-matched.wav a RMS 2200. Solo vocales sintéticas, sin cambios de API, ABI ni partitura. Sin pruebas de bancos grabados, escucha, DAW ni tiempo real.

## zh

逐一或同时删除 ɯ、ɑ、y、ɛ 时，均在复用音频前报告缺音并停止合成。

宿主在乐谱外登记本地路径和可信摘要。接收端每次启动都校验并解析同一份字节，文件缺失或被替换时停止合成。测试请使用新目录。Python 示例仅预检选声。保持标识和版本不变，仅修改 /i/，主旋律的差异延续到该元音结束之后。恢复原表后两声部及混音完全一致。联合编辑音高和音素时间后，局部合成与完整合成一致。比较文件 *-matched.wav 的 RMS 为 2200。仅试验合成元音，未改 SDK API、ABI 或乐谱。未验证录音声库、听感、DAW 或实时处理。
