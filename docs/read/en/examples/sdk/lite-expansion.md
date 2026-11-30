<a id="lite-100-展開例"></a>
# Expand a Lite 1.0.0 song

[![English](../../../../images/nav/lang-en.svg)](lite-expansion.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/examples/sdk/lite-expansion.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/examples/sdk/lite-expansion.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/examples/sdk/lite-expansion.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../examples/sdk/lite-expansion.md)



`expandLite(value, 16)` or `expand_lite(value, 16)` The logical value of JSON.

```json
{"format":"OSTF-Lite","version":"1.0.0","title":"練習曲","meter":"3/4","sections":[{"name":"A","bars":2,"chords":["Am",null],"notes":[{"at":[1,3],"duration":0.25,"pitch":69}]}],"lyrics":""}
```

Expected output is PPQ 960, total 5760 Tick, code only to the front bar. `lite.chord.1.1` It has Core 5.4.0. Notes follow from 320 Tick to 240 Tick in the clip, and velocity is ignored. The empty lyrics lines are also kept as one lyrics phrase. This example is not implemented.

The original UTF-8 file calls expandLiteBytes or expand_lite_bytes. The result original keeps the downloaded original byte row and the core has the logical value that is deployed. The entries that have replaced the duration of the note with 0.2500000000001 or the entries that have described the same JSON key twice are rejected. This example is not implemented.

To save as a core file, use convertLiteToCore or convert_lite_to_core. Save a copy of the returned output and match the byte length of the output identifier and the SHA-256 copy. The Japanese language comes out as UTF-8 in both SDKs. As differences such as index listing may occur, the identifier is obtained from the byte line that is actually outputed. This example is not implemented.

If you transfer the core logic value for this implementation to collapseToLite or collapse_to_lite, the default tempo will be missed and the result is expected to include Melody in melodyName because there is a melodic track. For example, if you have changed the Core note ID, it will be refused because you can’t get the same ID in re-implementation. This example is not implemented.

If you want to convert from a separate Core file, use convertCoreToLite or convert_core_to_lite. If the BPM is 120,10, it can be introduced as 120.1 of the same decimal value. For example, if 12010000000000000001 is rounded to 120.1 in the SDK number type, it will not return the Lite output. This example is not implemented.

In the case of refusal to change only the note ID of Core, the reason for LiteCollapseError is different-value and the pointer is /tracks/0/clips/0/notes/0/id. This example is not implemented.

If you have stored the same Core in the minimum OSTFP, make sure that the Manifest song name is matching the Score and there are no similar packaging documents, assets, binding metadata and extension. If projectId is known as a rapper dedicated, you can transfer the value to convertOstfpToLite or convert_ostfp_to_lite. Converter IDs correspond to the entire archive, not a single score. This example is not implemented.

5.4 Official Examples `03-musical-expression.ostfp` Give it to the same API and specify the URI of I/O, refusing the report. `losses` The next item is included. The empty `pointer` It refers to the entire expression document.`04-portable-dsp.ostfp` and then `production.json`、`dsp.json`Additional documents. `example.json` I return in this order. Both converter ZIP SHA-256 and byte manager can be obtained from the report.

```json
{ "code": "unsupported-companion", "documentPath": "expression.json", "pointer": "", "severity": "not-representable", "description": "Strict Lite collapse: source-member." }
```

Converter of both languages can identify the same three types of losses as the official example of a fixed version. The following command is the end code 1, which returns the JSON report to the standard output, including play instructions, Expression documents, and project ID locations.

```text
ostf-convert collapse-package-lite reference/ostf-5.4.0/examples/03-musical-expression.ostfp song.ostfl.json
```

In the minimum package packed with Score units, if the creator can use the project ID and check for the drop-off rapper, then at the end. `--wrapper-project-id ID` to designate it. When a rigorous conversion is made, it will write Lite in the new file and return the end code 0 and I/O identification information.

If you need a conversion report, for example, enter URI to urn:example:lite-source and output URI to urn:example:core-output. When successful report.source and report.output respond to the returned original byte row and the SHA-256 byte lead output. This example is not implemented.

If you change both the note ID and clip ID, then after re-implementation comparisons issues contain their different-value and their original location. Comparing in a sequence of the same length, multiple changes can be observed independently. This example is not implemented.

If the note ID disconnect is detected in a rigorous reversal that specifies the I/O ID, the error report will be status rejected and the position will be recorded as identity-change. The original file SHA-256 is included and output items are missed. This example is not implemented.

If the Manifest is different from the Score and the Score Note ID is different from the standard implementation result, the refusal report will include the /title of manifest.json and the note ID of the Score member. This example is not implemented.

If you only extend the length of the first note in the Core to the end of Section, the reverse conversion refuses to refer to /tracks/0/clips/0/notes/0/duration and the conversion report lists timing-not-representable. This example is not implemented.

If you add only subtitles to the Song of Independent Core, if the projectCoreToLite or project_core_to_lite reveals subtitles as missed, the policy for the successful report becomes allow-loss and /song/subtitle is included in loses. The original returned subtitle remains. This example is not implemented.

If the song has languages and the same core lyrics document also has language, the first one will be recorded in the loss list and the latter will remain in Lite's lyricLanguage. This example is not implemented.

Development data to verify the same input in both SDKs. [lite-cases.json](../../../../../sdk/fixtures/lite-cases.json) is there. If you sign the JSON string in the input to UTF-8, you can keep the index and round candidate's original number list. The results are expected and the implementation is not implemented.

In Python CLI, ostf-lite expand song.lite.json song.ostf --report expand-report.json and strictly reversed to ostf-lite collapse song.ostf restored.lite.json. The output name specifies a new file. This example is not implemented.

The reversal and expected results of the report. [lite-collapse-cases.json](../../../../../sdk/fixtures/lite-collapse-cases.json) I also wrote. In the case that the original Core note ID is changed, it reports the original ID and the reason for refusal and does not return output results. The data is not executed.

The four chords Am, F, C and G fit in Lite. The rehearsal score also has a subtitle and a song-level list of languages. Suppose the musician authorizes dropping only the subtitle. The SDK stops at /song/languages and identifies the original Core file by its URI, length and SHA-256. The report has policy allow-loss, status rejected and no output artifact. Keep using the original until the musician decides which information may be omitted.

[Core](../../../../../examples/sdk/lite-projection/rehearsal.ostf) · [JavaScript](../../../../../examples/sdk/lite-projection/inspect.mjs) · [Python](../../../../../examples/sdk/lite-projection/inspect.py)

The band needs the four chords stored in the project. Open the example and authorize omission of the song subtitle and language list. The SDK returns the Lite chart and records both omissions inside the score member. The source fingerprint identifies the whole project. If a recording or production document is present, keep the project and review the refusal report.

[rehearsal.ostfp](../../../../../examples/sdk/lite-projection/rehearsal.ostfp) · [JavaScript](../../../../../examples/sdk/lite-projection/project.mjs) · [Python](../../../../../examples/sdk/lite-projection/project.py)

In a JavaScript editor the musician can open another song while a Lite conversion is running. Its report keeps the input and output URIs supplied when that export started, including when the host exposes them through getters. Match the completed chart to the source fingerprint in that report.
