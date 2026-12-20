# Offline singing 0.2 · ipa-choice/4

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/switch.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/switch.md) [![Español](../../../../../images/nav/lang-es.svg)](switch.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/switch.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/switch.md)

[Español](#es)


[声部別の発音設定 / Per-voice IPA / IPA por voz / 分声部发音](voice-choices.md)

[歌手別の発音候補 / Ranked IPA / Opciones IPA / 发音候选](ranked.md)

[三声の並べ替え / Three voices / Tres voces / 三声部](trio.md)

[二声の同期とミックス / Aligned mix / Mezcla sincronizada / 双声部混音](held-duet.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Score](../../../../../../examples/sdk/offline-singing/switch.ostf) · [Choices](../../../../../../examples/sdk/offline-singing/switch.json) · [Singer map](../../../../../../examples/sdk/offline-singing/compact.json) · [Host](../../../../../../examples/sdk/offline-singing/negotiate.py) · [Checks](../../../../../../examples/sdk/offline-singing/check_switch.py) · [Held vowels](sustain.md) · [Index](README.md)

<a id="ja"></a>
## 日本語

「す ah su 雨 est」の主旋律だけを別のシンガーに切り替えます。「su」の母音を3音に伸ばしても、発音は元の音素IDで1回選べます。スコアにある日本語の候補 ɯ を選択し、compact では明示した規則で u に近似します。未対応の音素は検査で確認でき、規則がなければ厳格モードは合成を止めます。下声は再利用し、元に戻すと両声部のWAVが完全一致しました。

実験用ホストの設定です。下図は曲頭基準のフレームを示します。従来の /1～/3 は展開後のIDを参照し、/4 は元のIDと音素列を照合します。音素数の変更や時刻の再指定には従来の /2 または /3 を使います。5言語のタグとIPA選択を確認し、発音の自然さやリアルタイム動作は評価していません。

<a id="en"></a>
## English

Switch only the lead in “す ah su 雨 est”. Select the authored Japanese ɯ for “su” once using the original event ID. The compact profile needs an explicit approximation to u. Inspection lists unavailable phones and strict rendering fails without a rule. The harmony was reused and both WAVs were byte-identical after switching back. The diagram shows song frames. Five language tags and IPA routing were checked. Pronunciation quality and real-time performance were not evaluated.

This experimental host policy leaves OSTF and the engine protocol unchanged. Versions /1–/3 still address expanded IDs. Use /2 or /3 for retiming. In /4 each row supplies voiceId, unitId, language, ordered original eventIds and sourceSymbols. Optional symbols selects an exact authored variant. Otherwise use the preferred or unique variant. The token count must match the original sequence. A held token and its mapped target must be [listed vowels](sustain.md). Stale IDs, ambiguous variants and timing fields fail. For each selected held part inspect ipaDecisions[].sourceEventId, source, selected, requested and action.

<a id="es"></a>
## Español

Cambie solo la voz principal. Para «su» se elige ɯ una vez con el identificador original. El perfil compacto aproxima ɯ a u con una regla explícita. Sin regla, el modo estricto rechaza la síntesis. Se reutilizó la armonía y se recuperaron ambos WAV idénticos al volver. El gráfico usa fotogramas desde el inicio. En el anfitrión experimental /4 verifica la secuencia original y conserva su longitud. /1–/3 usan los identificadores expandidos. Para modificar tiempos use /2 o /3. Se comprobaron cinco etiquetas y la selección IPA, sin evaluar naturalidad ni tiempo real.

<a id="zh"></a>
## 简体中文

仅切换主唱。用原始事件 ID 为“su”选择一次日语候选 ɯ，即可延续到三个音符。精简音库通过显式规则将其近似为 u。缺少规则时，严格模式会停止合成。和声直接复用，切回后两个 WAV 均逐字节一致。下图以歌曲起点计帧。实验宿主的 /4 核对原始 ID 和音素序列，保持音素数量。/1–/3 仍使用展开后的 ID，调整时序请用 /2 或 /3。已验证五种语言标签和 IPA 选择，未评估自然度或实时性能。

### 48 kHz · a.lead.2

```text
frame        108000       124000       140000       156000
note         | lead.2     | lead.2b    | lead.2c    |
source       | u                                    |
selected     | ɯ          | ɯ          | ɯ          |
extended     | ɯ          | ɯ          | ɯ          |
compact      | u          | u          | u          |
```

### PowerShell · Python

```powershell
$env:PYTHONPATH = "sdk/python/src"
$d = "examples/sdk/offline-singing"
python "$d/negotiate.py" --inspect --hold voice.lead a.lead.2 --ipa-choices "$d/switch.json" --ipa-map "$d/compact.json" "$d/switch.ostf" preview python "$d/continuous.py" --singer compact
python "$d/check_switch.py" switch-demo
```

Use a new directory. The inspection command checks compact on both voices. The test routes only the lead to compact. Compare extended/duet.wav, compact/duet.wav and restored/duet.wav inside switch-demo.
