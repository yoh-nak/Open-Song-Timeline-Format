# offline-selection/1 · offline-singer/1

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/language-offers.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/language-offers.md) [![Español](../../../../../images/nav/lang-es.svg)](language-offers.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/language-offers.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/language-offers.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Test](../../../../../../examples/sdk/phoneme-window/check_language_offers.py) · [Host](../../../../../../examples/sdk/phoneme-window/xsampa_host.py) · [Limits](language-limits.md) · [ipa-choice/3](held-language.md) · [Selection](../offline-singing/selection.md)

Machine-assisted translations · 機械翻訳補助 · Traducción asistida · 机器辅助翻译

`xsampa_host.render(..., language_policies=None, apply_ipa=None) → (reports, audit)`

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -B examples/sdk/phoneme-window/check_language_offers.py build/language-offers-demo
```

```python
from pathlib import Path
from tempfile import TemporaryDirectory
from check_language_offers import fixture, negotiate, render, select

source, config = fixture()
with TemporaryDirectory() as tmp:
    out = Path(tmp)/"dry"
    try:
        render(source, out, inspect_only=True, **config)
    except negotiate.SingerLanguageError as exc:
        groups = exc.voices[0]["phonemeIssues"]
    else:
        raise AssertionError("expected a blocked voice")
    # Explicit test decisions. A host asks the user to choose each sequence.
    rows = [dict(voiceId="voice.lead", unitId=g["unitId"],
                 selectionId=g["selectionId"], symbols=seq)
            for g, seq in zip(groups, [["s", "a"], ["e"]], strict=True)]
    plans, audit = render(source, out, inspect_only=True, apply_ipa=select(rows), **config)
    assert plans[0]["appliedAlternatives"] == rows and not out.exists()
```

Windows x64 · CPython 3.12.14 · 48 kHz · mono s16le · voice.lead

| unitId | IPA | offered | excluded | changed event · frames |
|---|---|---|---|---|
| unit.sa · ja | s ɯ | s a | s o | a.lead · [24000, 60000) |
| u.4 · fr | ɛ | e | a | a.lead.4 · [204000, 252000) |

## en

The symbols are synthetic routing tests, not pronunciation advice. Read SingerLanguageError.voices for complete, timing-compatible IPA sequences present in the score and allowed by both inventories. An empty language-filtered list has no selectionId. Submit explicit choices as UTF-8 JSON bytes via apply_ipa. Refresh earlier IDs through the same notation host. A changed offer or different original score bytes invalidates confirmation before audio or cache access. On conflict, recovery.notationSourceSha256 identifies the original, sourceSha256 the projected score. One unaffected selection remained reusable. Two accepted changes preserved lyrics, timing, notes, pitch and the lower WAV. No listening, DAW or realtime test.

## ja

表の記号は経路確認用で、発音の推奨例ではありません。SingerLanguageError.voices から、スコアにあり、時刻を保てて、エンジンと言語の両方が許可する音素列を取得します。言語制限で候補が空なら selectionId は付きません。明示的に選択した内容をUTF-8のJSONバイト列で apply_ipa に渡します。以前のIDは同じ表記変換ホストで再取得してください。候補や元スコアのバイト列が変わると合成・キャッシュ参照前に一括適用を拒否します。競合時の recovery.notationSourceSha256 は原本、sourceSha256 は変換後を示します。変更のない選択1件を再利用でき、2件を適用しても歌詞、時刻、ノート、ピッチ、下声のWAVは維持されました。試聴・実DAW・実時間処理は未検証です。

## es

Los símbolos prueban el enrutamiento y no recomiendan una pronunciación. SingerLanguageError.voices muestra secuencias completas de la obra compatibles con los tiempos, el motor y el idioma. Si el filtro elimina todas, no hay selectionId. Envíe decisiones explícitas como bytes JSON UTF-8 en apply_ipa. Renueve los identificadores anteriores en el mismo host. Un cambio de oferta o de los bytes originales cancela el lote antes del audio o la caché. En recovery, notationSourceSha256 identifica el original y sourceSha256 la proyección. Se pudo reutilizar una decisión intacta. Dos cambios conservaron letra, tiempos, notas, tono y WAV inferior. Sin escucha, DAW ni tiempo real.

## zh

表中符号仅用于测试路由，不是发音建议。SingerLanguageError.voices 提供原曲中符合时序、引擎和语言限制的完整音素序列。语言过滤后无候选则没有 selectionId。通过 apply_ipa 传入明确选择的 UTF-8 JSON 字节。旧标识请在同一转换宿主重新获取。候选或原始字节变化时，在合成或读取缓存前拒绝整批操作。冲突时 recovery 中的 notationSourceSha256 标识原始输入，sourceSha256 标识转换结果。一个未变选择可复用。应用两项选择后，歌词、时刻、音符、音高和低声部 WAV 均保持不变。未验证听感、实际 DAW 或实时处理。
