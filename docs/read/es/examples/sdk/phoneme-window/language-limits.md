# offline-singer/1 · language_policies

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/language-limits.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/language-limits.md) [![Español](../../../../../images/nav/lang-es.svg)](language-limits.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/language-limits.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/language-limits.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Singer](bound-singer.md) · [Host](../../../../../../examples/sdk/phoneme-window/xsampa_host.py) · [Routing](../../../../../../examples/sdk/offline-singing/negotiate.py) · [Test](../../../../../../examples/sdk/phoneme-window/check_language_limits.py) · [ipa-choice/5](language-cache.md) · [offline-selection/1](language-offers.md)

Machine-assisted translations · 機械翻訳補助 · Traducción asistida · 机器辅助翻译

`xsampa_host.render(..., singer_bindings=..., language_policies=None) → (reports, audit)`
`negotiate.run(..., singer_bindings=..., language_policies=None) → reports`

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -B examples/sdk/phoneme-window/check_language_limits.py
```

```python
from pathlib import Path
from tempfile import TemporaryDirectory
from check_language_limits import HOST, example, render, negotiate

config = example()
config["language_policies"]["voice.lead"]["ipaByLanguage"]["es"] = ["i"]
with TemporaryDirectory() as tmp:
    try:
        render((HOST/"mixed.ostf").read_bytes(), Path(tmp)/"out", **config)
    except negotiate.SingerLanguageError as error:
        assert [i["eventId"] for i in error.issues] == ["s.lead.2"]
    else:
        raise AssertionError("expected an unsupported Spanish consonant")
```

Windows x64 · CPython 3.12.14 · 48 kHz · mono s16le

| voice.lead | language | requested | ipaByLanguage | result |
|---|---|---|---|---|
| す | ja | s | s, ɯ | OK |
| sí | es | s | i | unsupported-language-phoneme |

## en

A DAW can pass one entry per voice with the exact reviewed `singerBinding` and a nonempty `ipaByLanguage` dictionary of distinct IPA tokens per exact language tag. Omit the option for legacy behavior. The host checks the final requested token after explicit substitutions, before rendering or cache reuse. It never guesses a locale. Invalid configuration raises SingerBindingError. SingerLanguageError.issues lists all rejected events and frame ranges. The X-SAMPA host also preserves original tokens in error.notation. Six negative cases, four substitutions blocked then explicitly allowed in preflight, 12 accepted events and byte-identical stems and mix. Built-in profiles only. No listening, real DAW, language quality or realtime validation.

## ja

DAW側で各声部に確認済みの `singerBinding` と、言語タグごとに重複のないIPA記号を列挙した空でない `ipaByLanguage` を渡します。省略時は従来通りです。言語タグは完全一致で照合し、明示的な置換後の音素を合成・キャッシュ再利用前に検査します。設定不備は SingerBindingError、未対応・言語不明のイベントとフレーム範囲は SingerLanguageError.issues で返します。X-SAMPAの元記号は例外の notation に残ります。拒否6例、置換4件の拒否と許可を事前検査で確認し、12イベントを許可した場合は両声部とミックスのWAVが従来と一致しました。内蔵プロファイルのみで、試聴、実DAW、各言語の発音品質、実時間処理は未検証です。

## es

Por voz, el host entrega el `singerBinding` verificado y un diccionario no vacío `ipaByLanguage` de símbolos IPA sin duplicados por etiqueta exacta. Omitir la opción conserva el comportamiento anterior. Se comprueba el símbolo final tras las sustituciones explícitas antes de sintetizar o reutilizar audio. SingerBindingError indica una configuración inválida. SingerLanguageError.issues enumera eventos rechazados e intervalos de muestras. El host conserva los símbolos X-SAMPA en notation. Se probaron seis rechazos, cuatro sustituciones bloqueadas y luego admitidas en la comprobación previa y 12 eventos válidos con ambas voces y mezcla idénticas. Solo perfiles internos, sin escucha, DAW real, evaluación lingüística ni tiempo real.

## zh

宿主为每个声部提供已核对的 `singerBinding` 和非空的 `ipaByLanguage` 字典。各语言标签精确匹配，IPA符号不得重复。省略选项时沿用原有行为。在合成或复用缓存之前检查显式替换后的音素。配置错误返回 SingerBindingError，SingerLanguageError.issues 列出拒绝的事件和帧范围。X-SAMPA原符号保存在异常的 notation 中。验证了6个拒绝用例、4个替换音素预检先拒绝再允许，以及12个事件通过后两声部和混音的WAV逐字节一致。仅测内置配置，未验证听感、实际DAW、语言发音质量或实时处理。
