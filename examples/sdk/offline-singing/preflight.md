# Offline singing 0.2 · offline-preflight/1

[代替発音の適用 / Apply selections / Aplicar selección / 应用发音选择](selection.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](check_preflight.py) · [Host](negotiate.py) · [Grouping](../../../sdk/python/src/ostf_sdk/_singing_preflight.py) · [Voice policies](voice-choices.md) · [Index](README.md)

<a id="ja"></a>
## 日本語

複数の声部で発音できない音素を、歌詞単位でまとめて調べられます。実験用ホストで `--strict --inspect` を使うと、未解決の音素があれば全声部の診断を標準出力にJSONで返し、終了コード2で停止します。問題のない声部も一覧に含めます。合成要求は送らず、出力先も作りません。

下の例では「su」の1つの母音を3音に伸ばしたため、1つの歌詞単位に3件の問題が並びます。曲頭基準のフレームから pcm.startFrame を引くとWAV内の位置になります。alternatives は同じ言語で子音と音素数を保てるスコア内の候補です。試聴には --apply-ipa で選択を渡すか、発音設定を変更してください。厳格モードを外すと未対応部分を無音にして合成します。

<a id="en"></a>
## English

Run the experimental host with `--strict --inspect` to check all voices. Unresolved phones return a JSON report on stdout and exit status 2. The report includes ready voices. No render requests are sent and no destination is created.

One held vowel in “su” produces three timed issues under one lyric unit. Subtract pcm.startFrame from a song frame for the WAV offset. Alternatives are same-language score variants preserving consonants and token count. Use --apply-ipa or change the policy to try them. Permissive rendering silences unresolved intervals.

<a id="es"></a>
## Español

Con `--strict --inspect`, si quedan fonemas sin resolver, el anfitrión experimental devuelve un informe JSON por la salida estándar y termina con código 2. Incluye las voces listas. No envía solicitudes de síntesis ni crea el destino.

Una vocal de «su» se extiende por tres notas y genera tres incidencias en una unidad. Reste pcm.startFrame al fotograma de la canción para obtener la posición en el WAV. Las alternativas son variantes del mismo idioma presentes en el archivo que conservan consonantes y cantidad de fonemas. Hay que seleccionarlas expresamente. El modo permisivo silencia los intervalos sin resolver.

<a id="zh"></a>
## 简体中文

使用 `--strict --inspect` 时，如果仍有不支持的音素，实验宿主会将所有声部的 JSON 报告写入标准输出并以状态码 2 退出。报告包含已就绪的声部，不发送合成请求，也不创建输出目录。

“su”的一个元音跨越三个音符，因此同一个歌词单元下有三条记录。歌曲帧号减去 pcm.startFrame 即为 WAV 内的位置。候选来自原文件的同语言发音，保留辅音和音素数量，需要显式选择。非严格合成会将未解决的区段静音。

### Compact · PPQ 960 · 48 kHz

| Voice | Lyric | Note | Tick [start, end) | Frame [start, end) | Missing | Alternative for unit |
|---|---|---|---|---|---|---|
| lead | su · ja | lead.2 | 2880–3200 | 108000–124000 | ɯ | s u |
| lead | su · ja | lead.2b | 3200–3520 | 124000–140000 | ɯ | s u |
| lead | su · ja | lead.2c | 3520–3840 | 140000–156000 | ɯ | s u |
| lower | 雨 · zh | lower.3 | 3840–4800 | 156000–204000 | y | i |
| lower | est · fr | lower.4 | 4800–5760 | 204000–252000 | ɛ | e |

### PowerShell · Python 3.11+ · Node.js

```powershell
$env:PYTHONPATH = "sdk/python/src"
$d = "examples/sdk/offline-singing"
python "$d/check_preflight.py" preflight-demo
python "$d/negotiate.py" --strict --inspect --mix --hold voice.lead a.lead.2 --voice-choices voice.lead preflight-demo/voice.lead.json --voice-choices voice.lower preflight-demo/voice.lower.json preflight-demo/voices.ostf preview python "$d/continuous.py" --singer compact
```

Use a new preflight-demo directory. The test saves preflight.json itself and compares muted/mix.wav, approved/mix.wav and mapped/mix.wav. The second command intentionally exits 2. To resolve the example, supply [lead-choices.json](lead-choices.json) and [lower-choices.json](lower-choices.json) instead of the two limited policies.

### Host contract

- Strict inspection and rendering raise UnsupportedPhonemes, a ValueError with a report attribute. The CLI writes its report to stdout. Check format = offline-preflight/1 and code = unsupported-phoneme before interpreting exit 2, which argument parsing can also use. Successful inspection still returns a voice array. Invalid scores, invalid policies, unavailable engines and unrelated capability errors can stop earlier.
- sourceSha256 binds the original input. blockedVoiceCount counts affected voices. unsupportedEventCount counts projected events after policy selection and mapping. Unused candidates with missingIPA do not count.
- voices includes voiceId, trackId, clipId, ppq, capabilities, pcm, outputPcm and unsupported. Affected plans and permissive render reports include phonemeIssues grouped by unitId with text, pronunciation, language, sourceEventIds, sourceSymbols, alternatives and events. Each event supplies eventId, sourceEventId, noteId, alphabet, symbol and absolute start/end ticks and frames. For split or merged timing, sourceEventId is null. Consult the unit source IDs and timingChanges.
- Suggestions require one known language, unambiguous unnamespaced IPA variants and full inventory coverage. Changed positions must use the [supported vowel subset](sustain.md). No suggestions are made for retimed units. These synthetic examples check routing and timing only. They do not establish pronunciation quality, real-time support or commercial DAW compatibility.
