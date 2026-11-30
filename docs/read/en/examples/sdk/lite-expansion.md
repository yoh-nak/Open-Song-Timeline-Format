<a id="lite-100-展開例"></a>
# Expand a Lite 1.0.0 song

[![English](../../../../images/nav/lang-en.svg)](lite-expansion.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/examples/sdk/lite-expansion.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/examples/sdk/lite-expansion.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/examples/sdk/lite-expansion.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../examples/sdk/lite-expansion.md)



The 6.0 develop branch uses `.ostfl` for new Lite songs. Files from the 5.4 examples (`.ostfl.json`) still open. The extension changes the filename only.

<a id="3拍子の2小節を試す"></a>
## Try a two-bar song in 3/4

Open the example or paste the JSON below. With the Python SDK installed, run these commands at the repository root. Choose new file names for the Core, the restored Lite chart and the conversion report.

[practice.ostfl](../../../../../examples/sdk/practice.ostfl)

```text
ostf-lite expand examples/sdk/practice.ostfl practice.ostf --report expand-report.json
ostf-lite collapse practice.ostf restored.ostfl
```

`expandLite(value, 16)` or `expand_lite(value, 16)` The logical value of JSON.

```json
{"format":"OSTF-Lite","version":"1.0.0","title":"練習曲","meter":"3/4","sections":[{"name":"A","bars":2,"chords":["Am",null],"notes":[{"at":[1,3],"duration":0.25,"pitch":69}]}],"lyrics":""}
```

![Two bars at 960 PPQ. The note starts a third of a beat into the first bar and lasts a quarter of a beat. Only the first bar has a chord.](../../../../images/workflows/practice-chart.svg)

The two bars last 5760 ticks at 960 PPQ. Only the first bar has an Am chord. The note begins at tick 320 and lasts 240 ticks. Its velocity is unspecified. The empty lyric string survives as one phrase. Expanding and collapsing this example with the Python CLI and JavaScript SDK reproduced the same musical values.

expandLiteBytes and expand_lite_bytes keep the original UTF-8 bytes and return the expanded Core value. A duration of 0.25000000000000001 or a duplicate JSON key is rejected.

Save a copy of the output from convertLiteToCore or convert_lite_to_core. Its byte length and SHA-256 identify those exact bytes. Both SDKs emit Japanese text as UTF-8. Number formatting can differ between serializers.

After conversion back to Lite the melody track is named Melody. The default tempo is omitted. If a note ID has changed, strict export reports its location because Lite expansion would assign the original ID.

Use convertCoreToLite or convert_core_to_lite for a standalone Core file. The tempo 120.10 can be written as 120.1. If 120.10000000000000001 would round to 120.1 in the SDK, conversion stops.

After changing just the note ID, LiteCollapseError reports different-value at /tracks/0/clips/0/notes/0/id.

For a score-only OSTFP, the Manifest title must match the score, with no companions, assets, bindings, metadata or extensions. Supply the projectId to convertOstfpToLite or convert_ostfp_to_lite only if it identifies a dispensable wrapper. The source fingerprint covers the entire archive.

5.4 Official Examples `03-musical-expression.ostfp` Give it to the same API and specify the URI of I/O, refusing the report. `losses` The next item is included. The empty `pointer` It refers to the entire expression document.`04-portable-dsp.ostfp` and then `production.json`、`dsp.json`Additional documents. `example.json` I return in this order. Both converter ZIP SHA-256 and byte manager can be obtained from the report.

```json
{ "code": "unsupported-companion", "documentPath": "expression.json", "pointer": "", "severity": "not-representable", "description": "Strict Lite collapse: source-member." }
```

Converter of both languages can identify the same three types of losses as the official example of a fixed version. The following command is the end code 1, which returns the JSON report to the standard output, including play instructions, Expression documents, and project ID locations.

```text
ostf-convert collapse-package-lite reference/ostf-5.4.0/examples/03-musical-expression.ostfp song.ostfl
```

In the minimum package packed with Score units, if the creator can use the project ID and check for the drop-off rapper, then at the end. `--wrapper-project-id ID` to designate it. When a rigorous conversion is made, it will write Lite in the new file and return the end code 0 and I/O identification information.

Provide source and output URIs to request a report, for example urn:example:lite-source and urn:example:core-output. A completed report includes the SHA-256 and byte length of each returned artifact.

If both the note ID and the clip ID change, issues records a different-value finding and its original location for each change.

A strict conversion requested with artifact URIs reports a changed note ID as identity-change with status rejected. It identifies the original file by SHA-256 and has no output entry.

If the Manifest title differs from the score title and the note ID differs from its expansion, the report locates /title in manifest.json and the note ID in the score member.

When the first note extends past the end of the section, strict export reports timing-not-representable at /tracks/0/clips/0/notes/0/duration.

With just a subtitle added to Song, authorize subtitle in projectCoreToLite or project_core_to_lite. The completed report sets policy to allow-loss and lists /song/subtitle. The returned original retains the subtitle.

Omitting Song.languages leaves the lyric document language intact. The loss list covers the former and the Lite output keeps lyricLanguage.

The shared conversion cases exercise exact numeric input, Unicode, byte limits and refusal reports. Each SDK passed the four targeted test groups covering these fixtures and the score-only project projection.

[lite-cases.json](../../../../../sdk/fixtures/lite-cases.json) · [lite-collapse-cases.json](../../../../../sdk/fixtures/lite-collapse-cases.json)

The four chords Am, F, C and G fit in Lite. The rehearsal score also has a subtitle and a song-level list of languages. Suppose the musician authorizes dropping only the subtitle. The SDK stops at /song/languages and identifies the original Core file by its URI, length and SHA-256. The report has policy allow-loss, status rejected and no output artifact. Keep using the original until the musician decides which information may be omitted.

[Core](../../../../../examples/sdk/lite-projection/rehearsal.ostf) · [JavaScript](../../../../../examples/sdk/lite-projection/inspect.mjs) · [Python](../../../../../examples/sdk/lite-projection/inspect.py)

The band needs the four chords stored in the project. Open the example and authorize omission of the song subtitle and language list. The SDK returns the Lite chart and records both omissions inside the score member. The source fingerprint identifies the whole project. If a recording or production document is present, keep the project and review the refusal report.

[rehearsal.ostfp](../../../../../examples/sdk/lite-projection/rehearsal.ostfp) · [JavaScript](../../../../../examples/sdk/lite-projection/project.mjs) · [Python](../../../../../examples/sdk/lite-projection/project.py)

In a JavaScript editor the musician can open another song while a Lite conversion is running. Its report keeps the input and output URIs supplied when that export started, including when the host exposes them through getters. Match the completed chart to the source fingerprint in that report.
