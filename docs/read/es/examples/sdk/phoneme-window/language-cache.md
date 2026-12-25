# ipa-choice/5 · offline-singer/1 · missingLanguageIPA

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/language-cache.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/language-cache.md) [![Español](../../../../../images/nav/lang-es.svg)](language-cache.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/language-cache.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/language-cache.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Test](../../../../../../examples/sdk/phoneme-window/check_language_cache.py) · [Host](../../../../../../examples/sdk/offline-singing/negotiate.py) · [Limits](language-limits.md) · [Choices](voice-policies.md) · [Score](../../../../../../examples/sdk/offline-singing/mixed.ostf)

Machine-assisted translations · 機械翻訳補助 · Traducción asistida · 机器辅助翻译

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -B examples/sdk/phoneme-window/check_language_cache.py build/language-cache-demo
```

```python
from pathlib import Path
from tempfile import TemporaryDirectory
from check_language_cache import setup, render

source, options = setup("compact-wide", ["e"])
with TemporaryDirectory() as folder:
    plans, audit = render(source, Path(folder)/"dry", inspect_only=True, **options)
    assert audit["selections"][0]["candidateRank"] == 2
    assert plans[0]["ipaCandidates"][0]["candidates"][0]["missingLanguageIPA"] == ["ɛ"]
```

Windows x64 · CPython 3.12.14 · mono s16le · 48000 Hz · [21000, 252480)

| singer | fr · ipaByLanguage | rank | IPA | voice.lead | voice.lower |
|---|---|---:|---|---|---|
| extended | ɛ, e | 1 | ɛ | full | full |
| compact-wide | e | 2 | e | full | reused |
| compact-wide | ɛ, e | 1 | ɛ | partial | reused |
| compact-wide | ɛ | 1 | ɛ | reused | reused |
| compact-wide | i | — | — | blocked | blocked |

`e-matched.wav` · `open-e-matched.wav` · [202560, 252480) · 1.04 s · RMS 2200

## en

With language_policies, use the first complete authorized sequence supported by both the engine and the exact language tag. missingIPA reports engine gaps and missingLanguageIPA reports language restrictions. Without the option the second field is absent. An explicit map may still resolve an unsupported primary token when no complete choice fits. Final checks run before reuse. Both the singer switch and the French vowel edit matched full renders for both stems and mix. Changing only the unused alternative refreshed the saved report without replacing audio. In Japanese the consonant and vowel both used rank 2. Built-in profiles only. No listening, pronunciation quality, DAW or realtime test.

## ja

language_policies を渡すと、指定された候補のうち、エンジンと言語タグの両方で全音素が使える最初の列を選びます。missingIPA はエンジンで使えない音素、missingLanguageIPA は言語別の制限を示します。後者は従来の呼び出しには追加されません。候補が通らない場合も第1候補に対する明示的な置換規則は有効で、再利用前に最終結果を検査します。シンガー変更時とフランス語の母音編集時に、両声部とミックスが全体合成と一致しました。未使用の候補だけを制限すると、音声を再利用し保存済みの診断を更新します。日本語では子音と母音をまとめて第2候補から選びました。内蔵プロファイルのみで、試聴、発音品質、実DAW、リアルタイム処理は未検証です。

## es

Con language_policies se elige la primera secuencia completa autorizada que admiten el motor y la etiqueta exacta. missingIPA indica carencias del motor y missingLanguageIPA solo aparece con restricciones de idioma. Si ninguna secuencia sirve, sigue disponible el mapa explícito para la primera opción. Se verifica el resultado antes de reutilizar audio. Al cambiar de cantante y al editar la vocal francesa, ambas voces y la mezcla coincidieron con la síntesis completa. Restringir solo la alternativa sin usar actualizó el informe conservando el audio. En japonés ambos sonidos usaron la segunda opción. Solo perfiles internos, sin escucha, evaluación lingüística, DAW ni tiempo real.

## zh

传入 language_policies 时，按指定顺序选择引擎和精确语言标签都支持的首个完整音素序列。missingIPA 表示引擎缺少的音素，missingLanguageIPA 仅在启用语言限制时出现。没有合适候选时仍可对首选应用显式映射，复用前会检查最终结果。切换歌手和编辑法语元音后，两声部与混音均与完整合成一致。仅限制未用候选时复用音频并更新报告。日语辅音和元音均来自第二候选。仅测内置配置，未验证听感、发音质量、实际DAW或实时处理。
