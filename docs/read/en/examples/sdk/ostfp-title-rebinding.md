<a id="ostfp曲名編集の参照更新例"></a>
# Update references after a title edit in OSTFP

[![English](../../../../images/nav/lang-en.svg)](ostfp-title-rebinding.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/examples/sdk/ostfp-title-rebinding.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/examples/sdk/ostfp-title-rebinding.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/examples/sdk/ostfp-title-rebinding.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../examples/sdk/ostfp-title-rebinding.md)



Manifest lists it in the order of Portable DSP 1.0, Expression 1.0, and Production 0.7 and assumes that the first two packages refer to Production together. The score reference for each document is compatible with the SHA-256 in the previous editing score.

1. The former package. `previewOstfpScoreTitleEdit` or `preview_ostfp_score_title_edit` To check the objects of change and confirm the objects. If the confirmation subject is empty, after each reference is updated, SHA-256 will enter resultingSha256 (in Python resulting_sha256). References that point to the same object report SHA-256 after the same update. Check the number of output byts of uncompressed ZIP32 and the top-limit flags. For example, if the input is compressed and only uncompressed output exceeds the archive top limit set, the preview reports output length and excess, and the storage returns resource limit error.
2. Identify the old package and new song names. `replaceOstfpScoreTitle` or `replace_ostfp_score_title` I give it.
3. The power of each document. `/score/sha256` The new scores are express and DSP. `/productionSha256` It refers to the production after updating. Manifest's document digest responds to each post-updated byte line. Local asset byte lines are retained.

For example, if the Expression contains an existing report, it cannot go to the limited output that changes the song name because it is listed in the preview confirmation object. This example shows the expected results. Implementation is not implemented.

<a id="独立coreで既存の副題を置換する例"></a>
## Replacing an independent core of existing subtitles.

Core 5.4.0 is a separate file. `"subtitle": "春"` The `"subtitle": "初春"` If you want to change, first check the value and ID before the change in previewCoreSubtitleEdit or preview_core_subtitle_edit. The original identity and the new subtitle. `replaceCoreSubtitle` or `replace_core_subtitle` I give it. The expected output difference is only tokens in a string, and the emptiness and other metadata are retained. If there is no subtitle in the original, there will be no response error. This example is not implemented.

In OSTFP, the original identificator of the package is obtained from the same input and the identificator and new subtitles. `replaceOstfpScoreSubtitle` or `replace_ostfp_score_subtitle` I give it. In the same package documents within the corresponding range, the same digest update as step 3 is applied. Before saved previewOstfpScoreSubtitleEdit or after the subtitles change in preview_ostfp_score_subtitle_edit, you can check the impacted references, confirmed objects, and if applicable ZIP32 output capacity. This example is not implemented.

The Independent Core Song. `{"title":"季節"}` If you are going to give an additional API a empty line, the output is expected. `{"title":"季節","subtitle":""}` to be. When you call the deletion API with this output ID, the output expectation will be the same as the original Song. This is an example of the expected results and the implementation is not implemented.

The preview that adds the subtitles of a empty string reports null before it is added (None in Python) and after it is added as empty string. Removal Preview reports the opposite relationship. If you want to save the add-ons or deletions in OSTFP, use the original ID of the package to check the after-out package document and the reference update of the Manifest.

Before adding the subtitles of the empty string in OSTFP, use previewOstfpScoreSubtitleAddition or preview_ostfp_score_subtitle_addition. Before deleting, use previewOstfpScoreSubtitleRemoval or preview_ostfp_score_subtitle_removal. Both report the confirmed object that needs to be stored, and if the confirmed object is not, report the output length of uncompressed ZIP32 and the absence of excess limit. This example is not implemented.
