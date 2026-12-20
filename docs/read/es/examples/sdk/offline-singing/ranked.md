# Offline singing 0.2 · ipa-choice/5

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/ranked.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/ranked.md) [![Español](../../../../../images/nav/lang-es.svg)](ranked.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/ranked.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/ranked.md)

[Español](#es)


[全声部の事前診断 / Preflight / Diagnóstico previo / 合成前检查](preflight.md)

[声部別の発音設定 / Per-voice IPA / IPA por voz / 分声部发音](voice-choices.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Policy](../../../../../../examples/sdk/offline-singing/ranked.json) · [Example](../../../../../../examples/sdk/offline-singing/check_ranked.py) · [Base score](../../../../../../examples/sdk/offline-singing/join.ostf) · [Host](../../../../../../examples/sdk/offline-singing/negotiate.py) · [Mapping](../../../../../../sdk/python/src/ostf_sdk/_singing_mapping.py) · [Index](README.md)

<a id="ja"></a>
## 日本語

「さす」の「す」に、同じ言語の発音を優先順に登録します。実験用ホストは声部と歌詞単位ごとに、全音素をそのまま歌える最初の候補を選びます。子音、音素数、時刻は固定です。複数の候補をつなぎ合わせません。シンガーを戻すと元の発音に戻ります。

すべての候補に未対応音素がある場合は、第1候補に明示的な近似規則を適用します。解決できない音素は通常モードで診断と無音、厳格モードで合成前に停止します。下の試験では、元のスコアに日本語の候補を足した ranked.ostf を生成し、両シンガーに同じ入力を渡します。音高と波形を検証し、発音の自然さ、多言語全般の精度、実時間動作は評価していません。

<a id="en"></a>
## English

For each voice and lyric unit, the experimental host picks the first complete same-language sequence supported by the singer. The candidates keep consonants, token count and timing. The host never combines fragments from different candidates. Switching back restores the original choice.

If no sequence is fully supported, the first one goes through explicit approximation rules. Unresolved phones are diagnosed and silenced, or block strict rendering. The example adds a Japanese variant to the base score and sends the same generated ranked.ostf to both profiles. Pitch and PCM were checked. Naturalness, broad language accuracy and real-time operation were not evaluated.

<a id="es"></a>
## Español

Para cada voz y unidad de letra, el anfitrión experimental elige la primera secuencia completa del mismo idioma admitida por el cantante. Se conservan consonantes, cantidad de fonemas y tiempos. No se mezclan partes de distintas opciones. Al volver al cantante anterior se recupera su elección.

Si ninguna opción es compatible por completo, se aplican las reglas explícitas de aproximación a la primera. Los fonemas sin resolver se indican y silencian, o impiden la síntesis estricta. El ejemplo añade una variante japonesa y utiliza el mismo archivo ranked.ostf para ambos perfiles. Se verificaron altura y PCM. No se evaluaron naturalidad, precisión multilingüe general ni tiempo real.

<a id="zh"></a>
## 简体中文

实验宿主按声部和歌词单元，依次选择歌手能完整支持的第一个同语言发音候选。辅音、音素数量和时刻不变，不拼接不同候选的片段。切回原歌手时恢复原选择。

若没有完整支持的候选，则对第一项应用显式近似规则。仍不支持的音素会被报告并静音，严格模式下停止合成。示例添加一个日语候选，两个歌手使用相同的 ranked.ostf。已核对音高和 PCM，未评估自然度、通用多语言准确度和实时性能。

### 48 kHz · unit.su · ja

```text
song frame          72000             78000                         108000
source              [ s               )[ u                           )
extended · rank 1   [ s               )[ ɯ                  349.23 Hz )
compact  · rank 2   [ s               )[ u                  349.23 Hz )
```

### PowerShell · Python 3.11+ · Node.js

```powershell
$env:PYTHONPATH = "sdk/python/src"
$d = "examples/sdk/offline-singing"
python "$d/check_ranked.py" ranked-demo
python "$d/negotiate.py" --inspect --strict --hold-end-pitch --ipa-choices "$d/ranked.json" ranked-demo/ranked.ostf preview python "$d/continuous.py" --singer compact --soft-s --soft-onset
```

Use a new directory. Compare extended/0.wav and compact/0.wav for the singer change. Compare extended/0.wav and edit/0.wav to isolate the vowel change on the same singer. The test routes the lower voice to Node and reuses it. The inspection runs compact on both voices. Use the generated ranked.ostf because the original join.ostf lacks the additional variant.

### Policy and diagnostics

- Use [ranked.json](../../../../../../examples/sdk/offline-singing/ranked.json) with --ipa-choices. Each row requires voiceId, unitId, language, eventIds, sourceSymbols and a nonempty ordered candidates array. Reference the original events, even with [--hold](sustain.md). One source vowel selects the same token across its generated note events.
- Each candidate must match exactly one IPA variant without a namespace for the chosen language in the score. Repeated candidates, stale source sequences and ambiguous matches fail before engine contact. Only substitutions within a, i, u, e, o, ɯ, ɑ, y, ɛ are accepted. Other tokens must remain unchanged. A ranked row also rejects approximation rules that violate these positions.
- In ipaDecisions, source is the original event token, firstChoice the first candidate token, selected the chosen token, requested the engine input. candidateRank is one-based for selection = ranked. A null rank and selection = fallback-primary identify the first candidate sent to [ipa-map/1](../../../../../../examples/sdk/offline-singing/compact.json) or unsupported diagnostics. No language is inferred.
- Policies /1–/4 retain their meanings. To migrate a /4 explicit choice, put its symbols array inside candidates and remove symbols. Use /2 or /3 for [retiming](timing.md). No OSTF or engine protocol change.
