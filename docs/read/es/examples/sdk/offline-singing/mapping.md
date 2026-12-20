# Offline singing 0.2 · Singer switching

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/mapping.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/mapping.md) [![Español](../../../../../images/nav/lang-es.svg)](mapping.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/mapping.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/mapping.md)

[Español](#es)


[声部別の発音選択 / IPA alternatives / Variantes de pronunciación / 分声部选择发音](choices.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh)

[Score](../../../../../../examples/sdk/offline-singing/mixed.ostf) · [Rules](../../../../../../examples/sdk/offline-singing/compact.json) · [Host](../../../../../../examples/sdk/offline-singing/negotiate.py) · [Projection](../../../../../../sdk/python/src/ostf_sdk/_singing_mapping.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Checks](../../../../../../examples/sdk/offline-singing/check_mapping.py)

<a id="ja"></a>
## 日本語

同じ2声を、使える音素の違う2種類の試作シンガーで聴き比べます。スコアには「す ah sí 雨 est」の発音をIPAで指定しました。下声は母音だけです。Extended はこの例の全音素に対応します。Compact は5母音と s を扱い、指定した対応表で4母音を近似します。音色の設定も異なります。

| 表示 | 言語タグ | 上声の指定IPA | Extended | Compact |
|---|---|---|---|---|
| す | ja | s ɯ | s ɯ | s u |
| ah | en | ɑ | ɑ | a |
| sí | es | s i | s i | s i |
| 雨 | zh | y | y | i |
| est | fr | ɛ | ɛ | e |

変換はこの例の選択です。たとえば y → i では唇の丸めが失われます。「雨」の声調は再現しません。言語全体の発音能力や歌唱の自然さは未評価です。

リポジトリ直下から PowerShell で実行します。最初のコマンドは事前確認のみです。次のコマンドでは未解決の音素が残れば合成前に止まります。出力には新規フォルダーを指定してください。

```powershell
$env:PYTHONPATH = "sdk/python/src"
$d = "examples/sdk/offline-singing"
python "$d/negotiate.py" --inspect --ipa-map "$d/compact.json" "$d/mixed.ostf" unused python "$d/continuous.py" --singer compact
python "$d/negotiate.py" --strict --ipa-map "$d/compact.json" "$d/mixed.ostf" mapped python "$d/continuous.py" --singer compact
python "$d/check_mapping.py" comparison
```

comparison の extended、compact、split、restored の各 duet.wav が試聴用です。split は上声が Extended、下声が Compact です。各声部の report.json の ipaDecisions で元の記号、送った記号、理由、ノートと発音時刻を確認できます。スコアの歌詞・発音表記・IPA候補は変更しません。対応表を省くと従来の動作です。

<a id="en"></a>
## English

The commands inspect the available inventory, render both voices, then exercise a singer switch and a return to the first singer. Choose fresh destinations. The generated mixes in comparison/extended, compact, split and restored use identical placement. The lower part explicitly sings only vowels. Both synthetic profiles use [30 ms lookahead](lookahead.md) and differ in timbre and inventory. This experimental host option leaves the 0.2 transport and OSTF 6.0.0 unchanged.

### Host policy

Supply --ipa-map with a local JSON file up to 65536 bytes. The root has format set to ipa-map/1 and engines keyed by exact advertised engineId. Each value is a list of language, from and to strings. Match the engine configuration, language tag and individual timed IPA token exactly. Treat each token as opaque. No case folding, inferred language, chained substitution, token splitting or timing change. Reject repeated keys, duplicate or identity rules and a selected target missing from the advertised IPA inventory.

An accepted source symbol always wins. Only plain IPA events without a namespace are eligible for substitution. The aligned unit must have exactly one distinct nonempty language across all IPA variants, and at least one of those variants must contain the source token. Unsupported events without an eligible rule retain the original token. The default engine policy diagnoses and silences them. --strict stops before rendering if anything remains unsupported after mapping. Use --strict without a map to require native coverage. --inspect sends only capability queries.

The host projects a copy of the timed events before hashing the request. Original units and the score digest remain in the request. Without --ipa-map there is no new report field. With a map, ipaDecisions records eventId, unitId, resolved noteId, language when available, alphabet, source, requested, action and absolute half-open frame bounds. Actions are native, approximation, unsupported-alphabet, unresolved-language, namespaced-symbol or no-rule. These records describe a host decision. Consult diagnostics for engine silence. Keep the original score and map alongside the results. The diagnostic list is not a replacement score.

### Verified example

On Windows, the extended profile accepted all 12 timed events. Compact used four substitutions per voice. All event windows contained nonzero samples. Both mono outputs start at frame 21000 and have 231480 frames including release at 48000 Hz. Notes, timing, curves and original lyric units matched. Switching just the upper part reused the lower one. Switching back reproduced the original mixed WAV byte for byte. Changing only the zh rule triggered partial renders beginning at frame 154560 and matched independent full WAVs. These are explicit IPA examples. No automatic reading, lexical tone, intelligibility, language-wide support, external singer or real-time test is implied.

<a id="es"></a>
## Español

Compare los archivos duet.wav de extended, compact, split y restored. Los dos perfiles sintéticos tienen timbres e inventarios distintos. El ejemplo usa cinco etiquetas de idioma con fonemas AFI explícitos. Compact aproxima cuatro vocales por voz. El informe ipaDecisions conserva el símbolo original, el solicitado y el intervalo. Con --strict se detiene el proceso si quedan fonemas sin resolver. Al volver al perfil inicial, la mezcla coincidió byte a byte. Las aproximaciones pierden matices. No se probaron lectura automática, tonos léxicos ni naturalidad.

<a id="zh"></a>
## 简体中文

比较 extended、compact、split 和 restored 目录中的 duet.wav。两个合成歌手的音色和音素范围不同。示例使用五种语言标签并明确指定国际音标。Compact 对每个声部近似替换四个元音。ipaDecisions 记录原音素、请求音素和发音时间。使用 --strict 时，若仍有不支持的音素，合成前会停止。切回原歌手后，混音文件逐字节一致。雨的 y 替换为 i 会失去圆唇特征，未模拟声调。未验证自动注音、自然度或完整语言支持。

Machine-assisted text · 機械支援による記述 · Texto asistido por máquina · 机器辅助编写
