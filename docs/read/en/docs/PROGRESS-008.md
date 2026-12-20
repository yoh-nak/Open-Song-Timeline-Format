<a id="開発引き継ぎ記録"></a>
# Development and verification log

[![English](../../../images/nav/lang-en.svg)](PROGRESS-008.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-008.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-008.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-008.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../PROGRESS.md)


[Score layout 0.1.0-rc.1 preview](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/score-layout-v0.1.0-rc.1) · Windows 10.0.22621 · Python 3.12.14 · [3 + 5](../../../releases/receipts/score-layout-v0.1.0-rc.1.json)

[SDK 1.1.27](releases/SDK-1.1.27.md) · OSTF 6.0.0 · [sdk-v1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [3c0c143b745a](../../../releases/receipts/SDK-1.1.27.json) · [CI 28/28](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50569596968)

[All entries](PROGRESS.md) · 701–800

<a id="2026-11-29--rust-sdkのexpressiongenerationreproducibility素材参照"></a>
## 2026-11-29 — View Rust SDK’s Expression, Generation and Reproducibility asset

The 6.0 candidate expressions 1.1.0 and the fixed 5.4 expressions 1.0.0, Generation 1.1.0, Reproducibility 1.0.0 asset declarations. Reproducibility tests the missing ID, duplicate edge, and cycle. The 6.0 candidate’s Generation Reproducibility will follow the existing evidence policy. It is based on a fixed 5.4 response scheme. `spec/6.0/DRAFT_SCHEMA_BUNDLE.md` Role and Binding Rules. Windows Rust 1.85.1 has passed nine units and one common fiction test (7 cases). 5.4 Expression's real package test, dependent asset itself, the whole document's meaning verification remains.


<a id="2026-11-29--rust-sdkの参照元文書の素材宣言検証"></a>
## 2026-11-29 — Rust SDK Reference Asset Statement Verification of the original document

We have added the resource declaration in this article for Score, Production Session, and Portable DSP, and an input that combines Manifest’s asset information. Windows Rust 1.85.1 obtained asset from two types of candidate attachments and rejected SHA-256 disconformity, no declaration, and duplicate ID in the shared score test. Nine of the exam and six of the exams were passed. The following is the declaration of Expression, Generation and Reproducibility and dependency verification.

<a id="2026-11-29--rust-sdkの埋め込み素材バインディング"></a>
## 2026-11-29 — Rust SDK asset binding

Added an input to extract embedded asset from the document pass, type and resource ID in the Manifest. You can check the document and asset declarations and duplicates of the subject, and refer to the asset after all members’ bits. With Windows Rust 1.85.1, we obtained assets from the candidate OSTFP’s Production Session and Portable DSP, and verified the treatment of different and unexisting IDs. Nine units and five shared examinations passed. The following is reference to the declaration of the original document.

<a id="2026-11-29--rust-sdkのmanifest-jsonデコーダー"></a>
## 2026-11-29 — Rust SDK Manifest JSON Decoder

I added a JSON decoder built-in Rust to read the local member statement. Test the UTF-8, JSON grammar, depth maximum, and duplicate keys after escape solution and obtain the declared length as a safe non-negative number. Windows Rust 1.85.1 has passed nine units and all candidate OSTFP membership. The candidate license uses the built-in JSON and SHA-256 . Here is linking and asset.

<a id="2026-11-29--rust-sdkの内蔵sha-256"></a>
## 2026-11-29 — Rust SDK SHA-256

Added SHA-256 byte line based on FIPS 180-4 and replaced external hash processing with the candidate OSTFP's Manifest lighting test. Windows’s Rust 1.85.1 matched the known values of free-input, short-input and multi-block padding, passing seven single and candidate Manifest tests. The following is the Manifest JSON decoder and asset reference solution to refuse the duplicate key.

<a id="2026-11-29--rust-sdkのmanifest素材識別検証"></a>
## 2026-11-29 — Rust SDK’s Manifest Asset Identification Verification

From the Manifest declaration analyzed by hosts, the corresponding version, local members' excess and duplication, length, verified SHA-256 and added API that returned the original bits of Score. In Windows's Rust 1.85.1, the candidate OSTFP's real Manifest was used to verify the failure of all members in the test Node Adapter, asset hash uncompatibility, length deficiency, and asset declaration deficiency. Strict JSON decoder and SHA-256 implementation co-packed, reference solution remains.

<a id="2026-11-29--rust-sdkの単一ディスクzip64"></a>
## 2026-11-29 — Rust SDK single disk ZIP64

ZIP64 ends, locators, central and local 64-bit additional fields, signature and signature-free discriptors are added. Windows Rust 1.85.1 has passed six single and four shared fiction. ZIP64 asset acquired, locator disconnection, and compressed size top 32-bit disconnection rejection confirmed. The following is the Manifest and Asset SHA-256 combination.

<a id="2026-11-29--rust-sdkのdeflateコールバックと固定54原本"></a>
## 2026-11-29 — Rust SDK’s Deflate callback and fixed 5.4 original

The ZIP32 compressed members were added to the host API to deploy in the upper-confirmed output slide. With Windows's Rust 1.85.1 and Test Node zlib, I read the candidate asset with a fixed 5.4 compressed OSTFP original 6 and signed discriptors and verified the original and member CRC. Decoder failure and CRC disagreement were rejected. Six single, three shared fiction passes. The Rust co-packed Deflate implementation, ZIP64, and Manifest text verification remains.

<a id="2026-11-29--rust-sdkのzip32データディスクリプター"></a>
## 2026-11-29 — Rust SDK ZIP32 Data Discrypt

The signed and non-signed discriptors of the non-compressed members shall be determined by the length of the following physical local header or central directory. Windows’s Rust 1.85.1 has passed six single and two shared fiction tests. Signature without signature formats with the same CRC value as signing, CRC size matching, and size disconformity refusal. Next is the upper limit of the Deflate members.

<a id="2026-11-29--rust-sdkの非圧縮zip32検査"></a>
## 2026-11-29 — Uncompressed ZIP32 testing of Rust SDK

It retained the original and matched the central directory in a physical order, so that members within the deployment limit could be referred after CRC verification. Windows’s Rust 1.85.1 passed five regular tests and one candidate OSTFP file test. In the real file test, the CRC disconnected, end-cutting, number and size top limits were refused. The following is Deflate Data Discript and Manifest Declaration Verification.

<a id="2026-11-29--rust-sdkのostfp先頭ヘッダー検査"></a>
## 2026-11-29 — Rust SDK’s OSTFP front head test

Rust's original preservation added an API to identify the local header of Manifest following the first non-compressed mimetype. The official Rust 1.85.1 compiler and the standard library have been hacked and deployed into the work folder and conducted the 4 tests of Rust on Windows MSVC. The original job, cutting, non-response flag and upper limit diagnosis were confirmed. Next is the ZIP Central Directorate and Member CRC testing.

<a id="2026-11-29--juce接続試験のcmake再現"></a>
## 2026-11-29 — JUCE Connection Examination CMake Repeat

Add any JUCE targets to the external CMake host. Windows MSVC 2022 and Ninja linked JUCE 9.0.5 and SDK in the same building and confirmed 5.4 distribution cases, 6.0 candidates, Studio old versions, and version failure carcass recovery. The integration of the Studio console to the download screen remains unchecked.

<a id="2026-11-29--juce-fileinputstreamとc-sdkの接続試験"></a>
## 2026-11-29 — JUCE FileInputStream and C++ SDK Connection Test

Join JUCE input to the SDK's absolute offset download and add a reference example to return to the original carcell position at both normal end and error time. The same JUCE 9.0.5 and MSVC 2022 C++20 tested 5.4 distribution cases, 6.0 candidates, Studio's old version demonstrations, and four versions of non-conformity. It was implemented in MSVC because JUCE refused MinGW. The integration in the UI of the Studio console remains.

<a id="2026-11-29--studioの入力ストリームとsdkの接続"></a>
## 2026-11-29 — Connecting the Studio input stream and SDK.

The Studio. `MainComponent::loadSong` and `songReader_` Confirmed and added an absolute offset upgrade API to the SDK. Windows External CMake Host confirmed that 5.4 candidate and Studio's old version was downloaded, short download refused, and no callback over the upper limit. The work brunch on the Studio side has an uncommitted editing of the target UI files and the console is not changed in this project. The following is to connect the reference dedicated display according to the work of the Studio side.

<a id="2026-11-29--c-sdkのホスト向け参照専用読込入口"></a>
## 2026-11-29 — C++ SDK hosts reference dedicated download entrance

The combination of ZIP, Unicode and JSON, a clear download limit, and the distribution of versions. `inspectOstfpReadOnly` I gathered it. The independent case and external CMake hosts switched to the same API, a overview of 5.4 and 6.0 candidates in Windows, the distribution of the Studio's old version to the existing reader, and confirmed the rejection of the scoring version. Next, call this entrance in the Studio app and check the display of the existing UI and the distribution of the version.

<a id="2026-11-29--外部cmakeホストからのc-sdkリンク"></a>
## 2026-11-29 — C++ SDK link from external CMake host

and SDK. `add_subdirectory` Go in, the host. `ostf::package` Added a separate test project linking only. In Windows C++17, we checked the 5.4 distribution and 6.0 candidates' song names and classified the Studio's old demo as an existing reader pathway. The integration in the UI of the Studio console remains.

<a id="2026-11-29--c-sdkのcmakeビルド入口"></a>
## 2026-11-29 — C++ SDK CMake building entrance

`ostf::zip` For any Windows. `ostf::package` Added as a CMake target. The existing CMake, Ninja, LLVM-MinGW, Zlib and JSONCons have configured and built the minimum hosts, and the 5.4 and 6.0 candidates, Studio’s old version demonstrations have been confirmed. Next, integrate from Studio's CMake and verify the download in real app.

<a id="2026-11-29--cのostfp参照専用ホスト例"></a>
## 2026-11-29 — C++ OSTFP reference dedicated hosts

The public API of SDK only read the original with a maximum limit and added examples that return the reference dedicated summary or instructions for existing host downloads in JSON according to the version. Windows C++17 confirmed 5.4 official distribution cases, 6.0 candidates, the output of the studio old version demo and the rejection of the version disconnection. Next, link this limit to the selection and display of the file in the Studio console and verify it with the real application.

<a id="2026-11-29--cとtypescriptのサンプルフレーム分数の照合"></a>
## 2026-11-29 — C++ and TypeScript sample frame score.

TypeScript SDK multi-long performance generated four types of PPQ, four types of sample rates and seven types of interval expectations. Windows C++17 has a total of 112 points. Small BMMs include multi-zone scores, pace limits, and empty zones. Input and Studio real playback beyond the 64-bit performance range of C++ are out of this consistency confirmation.

<a id="2026-11-29--c-sdkのサンプルフレーム分数"></a>
## 2026-11-29 — C++ SDK sample frame score

We reuse the common processing between tempo zones and added sample frame conversion API that treats the double accuracy of BMM as a score. Windows C++17 confirmed the diagnosis of full-number frame, 44.1 kHz 1 tick end number, small-number BPM, 64-bit operating maximum, and passed the existing OSTFP return test. TypeScript multi-long range and the integration in Studio playback remains.

<a id="2026-11-29--c-sdkのテンポ区間による経過秒"></a>
## 2026-11-29 — The C++ SDK’s pace is a second.

The Score tick range was accumulated by each BPM change point and added an API that returns the second for display. If Windows C++17 does not have a multi-zone, change limit, empty zone, or starting position with any active pace, the change position repeat has been verified. 5.4 distribution cases, 6.0 candidates, and the old version of the Studio demo returns test also passed. Strict calculation of sample location and integration in the Studio console remain.

<a id="2026-11-29--c-sdkのセクションと調の参照専用概要"></a>
## 2026-11-29 — C++ SDK Section and Conversion Reference Special Summary

Section range and`song.key` The initial and `timeline.keyChanges` The change was added to the C++ summary. Windows C++17 confirmed the length of sections, the baby's scripture, the preservation of its own mode name, the change to unconformity, and the refusal to change the tick 0. 5.4 distribution cases, 6.0 candidates, and the old version of the Studio demo returns test also passed. Next is time conversion to count the tempo range and verify the actual Studio display.

<a id="2026-11-29--c-sdkのテンポと拍子の参照専用概要"></a>
## 2026-11-29 — C++ SDK’s time and time signature.

The reference dedicated score review has added the rate change, time signature change, any add-on score group, the length of the song and the declaration value for the bar starting point. Windows C++17 confirmed a rejection of small number of BPMs and multiple changes, 7/8 add-on groups, bar starting points, and the total disconnection of the push group. 5.4 distribution cases, 6.0 candidates, and the old version of the Studio demo returns test also passed. The following is the display of sections and key signature, time conversion and integration verification in the Studio console.

<a id="2026-11-29--c-sdkの音符表示とsound-slot参照"></a>
## 2026-11-29 — View C++ SDK notes and see Sound Slot

The reference dedicated score review has added the note’s relative, absolute tick, length, pitch or sound slot, arbitrary velocity, and validity. Windows C++17 confirmed the negative relative tick becomes effective in absolute position, ⁇ ined velocity dismissal, and not declared Sound Slot rejection. 5.4 distribution cases, 6.0 candidates, and the old version of the Studio returns exam also passed. The following is time line display, including tempo and time signature, and verification in the Studio console.

<a id="2026-11-29--c-sdkのクリップ表示用概要"></a>
## 2026-11-29 — C++ SDK clip display.

The score summary added clip ID, any name, starttick, length, enabled, and number of notes. Windows C++17 has joined two clips of the 5.4 official distributed Musical Expression examples and confirmed a zero-long refusal. The 6.0 candidates and the Studio's old version demonstration exams were also passed. The following is reference dedicated view use and note this article/reference verification.

<a id="2026-11-29--c-sdkの参照専用score概要"></a>
## 2026-11-29 — C++ SDK Reference Special Score Summary

5.4 and 6.0 candidates have added an API to obtain song names, PPQ, track ID, name and clip numbers. In Windows C++17, we tested six fixed 5.4 distribution cases and 6.0 candidates, and track also confirmed a vacant formal sample. The subject fields of the summary will be checked, but the clip will continue to verify the meaning of this text and the entire song. The following is to verify the use in the reference special view of the Studio side.

<a id="2026-11-29--c-sdkの単体score版識別と参照専用読込の拒否試験"></a>
## 2026-11-29 — C++ SDK's Single Score Version Identification and Reference Special Loading Refusal Test

We added a common version identification API with single OSTF and embedded Score. The candidate Manifest and Score's SHA-256 matched, and this article only generated an OSTFP that declares 5.4. Windows C++17 identified both statements individually and confirmed that the reference-specific API refused disconformity. 5.4 distribution cases and 6.0 candidates, the existing study demonstration exam also passed. The following is the verification of the Score structure required for reference dedicated display.

<a id="2026-11-29--studio向け参照専用scoreの受け渡し"></a>
## 2026-11-29 — To give a special score for the studio.

The C++ SDK added a reference-specific API to determine the combination of 5.4 and 6.0 candidates and to test all announcement members’ Score header to return the original Score byte. Windows C++17 has verified 5.4 distributionOSTFPs 6 and 6.0 candidates, old Studio demo version identification, mixed version classification. The following is the reference dedicated display in the Studio console and the whole Score meaning verification that is the prerequisite.

<a id="2026-11-29--studio読込経路に向けたc版識別"></a>
## 2026-11-29 — Identify C++ version to the Studio Reading Path

The Studio. `src/ui/OstfpPreview.cpp` Confirmed the Manifest version limitations and added API to the control thread to read the C++ SDK version declaration. Windows C++17 identified two studio demo real files of OSTFP 1.1.0/Core 5.1.0, OSTFP 1.2.0/Core 5.2.0 and candidate OSTFP 2.0.0/Score 6.0.0. The existing SDK exam has also passed. The following is the integration of the read-pre-division and reference dedicated display on the studio side.

<a id="2026-11-29--c-unicode-150公式正規化ケース"></a>
## 2026-11-29 — C++ Unicode 15.0 Official Standardization Case

Unicode Consortium has fixed the SHA-256 for 15.0.0 NormalizationTest.txt. 95,370 entries from the five columns of 19,074 lines passed through the OSTFP Pass in Windows C++17, confirmed acceptance and rejection by consistency with the official NFC column, and fixed folder key at the time of acceptance. 302,718 of the traditional differences were also implemented again. The following is to check the real OSTFP reading path of Studio.

<a id="2026-11-29--c-unicode-15パス照合の差分試験"></a>
## 2026-11-29 — C++ Unicode 15 Pass Difference Test

From fixed Unicode 15 full recording code points, regular decomposition, multiple linked letters and line, it generated the expectations by NFC and fixed case folder in Python 3.13.9. Windows C++17 has 302,718 keys and non-NFC rejection results. Unicode Consortium's official multi-photo matching test and studio integration have not been carried out. The following is to verify the integration and suitability of the hosted download API.

<a id="2026-11-29--c-sdkのunicode-15パス照合実装"></a>
## 2026-11-29 — C++ SDK Unicode 15 Pass Compliance

Reuse the existing SDK’s fixed string range and the entire case folder, and generate the same string range’s formal disintegration and synthetic data to add any C++ adapter. In Windows C++17, we verified the Japanese name, all case-forward collision, Hangul synthesis, accented letters and Kawi's link order. 5.4 Distribution cases and candidates OSTFP were also re-examined. Unicode is compatible with all relevant data and Studio integration remains.

<a id="2026-11-29--c-sdkのutf-8パスとunicode照合境界"></a>
## 2026-11-29 — C++ SDK’s UTP-8 Pass and Unicode Connectivity Limits

In C++’s OSTFP readings, we tested UDF-8 flag, symbolization, and relative passes, and added an API that assigns the NFC, font range and case folder of Unicode 15. Local and central names are compared with the previous job. With the existing implementation of Windows C++17 test callback and TypeScript, the Japanese asset name was kept and the refusal of collision by all case folds was confirmed. Unicode 15 is implemented for C++ and integrated verification remains in real hosts.

<a id="2026-11-29--c-sdkのreproducibility依存グラフ"></a>
## 2026-11-29 — C++ SDK Reproducibility Dependency Graph

When obtaining Reproducibility asset, the dependency chart in the document is checked without returns. Windows C++17 and TypeScript verified the same four, accepted the dependence chain, and refused to repeat and cycle the same dependence. 5.4 Official distribution exam and candidate OSTFP existing exam also passed. The following is filling the ZIP’s non-ASCII pass rules and meaning verification response range.

<a id="2026-11-29--zip64ディスクリプターのsdk間照合"></a>
## 2026-11-29 — ZIP64 displays with SDK

Signature-free ZIP64 displays and the top 32-bit compression size only generated different false cases. Windows C++17 and TypeScript’s ZIP downloads have verified the same three items, which matched normal asset acquisition and false refusal. Additional fields other than ZIP64 are outside the range of compatibility with both current SDKs. The following is the Pass Rules and Reproducibility Dependency Graph.

<a id="2026-11-29--c-sdkのzip64終端とメンバーサイズ"></a>
## 2026-11-29 — C++ SDK ZIP64 ends and members size

Added a single disk ZIP64 download API with up-limit. Combined 64-bit information of the terminals, locators, central directory and local header. Windows C++17 solved the ZIP64 asset reference and confirmed the refusal of the wrong locator location. ZIP64 discriptor dedicated testing, unknown additional fields, non-ASCII passes remain.

<a id="2026-11-29--c-sdkのzip32中央ディレクトリ順とdeflateディスクリプター"></a>
## 2026-11-29 — C++ SDK ZIP32 Central Directory Order and Deflate Discrypt

The central directory was processed in the offset order of the local header and made it compatible with the physical record without depending on the central directory's listing order. In Windows C++17, we reverse all the directory items and obtained the right asset byts from OSTFP with a signed discript on the final Deflate asset. Traditional non-compressed discriptors, 5.4 original, and candidate OSTFP were tested again. The following is the ZIP64 end information and members size processing.

<a id="2026-11-29--c-sdkのzip32データディスクリプター"></a>
## 2026-11-29 — C++ SDK ZIP32 Data Discrypt

The non-previous members have signed and no ZIP32 data discriptors, determined by the length of the following local header or central directory, adding processing matching both CRC and size. Windows C++17 has verified non-compressed signature and non-compressed size disconformity, and also tested traditional candidates and fixed distribution cases. If the individual fiction, ZIP64, or directory order that combines Deflate and discriptors differ from physical order, the following check range is available.

<a id="2026-11-29--c-sdkでdeflate付きostfp原本を読込"></a>
## 2026-11-29 — Download the original OSTFP with C++ SDK

Added the API and any zlib adapter to pass the ZIP32 membership spread to the host. With Windows C++17 and Studio co-packed zlib 1.3.2, it read six fixed 5.4 distribution cases without re-save, and joined all declaration members and 15 asset bondings to confirm the original byte. Air stream, cuts, follow-up data, and distribution length disconnections were also verified. ZIP64, data discryptor, and dependency graphs are the following range.

<a id="2026-11-29--c-sdkで54正式配布例の素材照合"></a>
## 2026-11-29 — C++ SDK 5.4 formally distributed asset.

Fixed distribution ZIP and six deployed OSTFP SHA-256 were locked. With TypeScript SDK, each OSTFP was deployed to be re-save in noncompressed ZIP32 and the bits of all members were fully consistent. Windows C++17 has successfully compiled six Manifest declarations, all local members and 15 asset binding. OSTFP originals at the time of distribution include either compressed members. The default response required for the original C++ readings and resource-dependent graph verification remains.

<a id="2026-11-29--c-sdkの付属文書リソース種別の照合"></a>
## 2026-11-29 — C++ SDK document accessory resource

Fixed 5.4 and candidate version combinations were tested in C++ reference solution and responded to candidate Music Expression and fixed 5.4 Generative Music and Reproducibility. We have verified three attached document fiction generated with Windows C++17, a lack of URI in Score and a different type of refusal, an existing candidate Production Session and a solution to Portable DSP. The following is to verify the actual fixed 5.4 distribution examples and dependency charts.

<a id="2026-11-29--c-sdkのscore素材バインディング試験"></a>
## 2026-11-29 — C++ SDK Score Asset Binding Test

With the existing ZIP32 writer of TypeScript, four test OSTFPs were produced limited to the Score Resource Declaration. Windows C++17 confirmed that the asset can be obtained from the correct declaration, that the Score itself has failed to fail to asset SHA-256 even if the hash is correct, that the asset will fail to declare the declaration, and that the duplicate ID will be refused. The existing Production Session and Portable DSP exam also passed. The following is to match the resource type and required fields of other attached documents with standards.

<a id="2026-11-29--c-sdkの文書内リソース宣言の照合"></a>
## 2026-11-29 — C++ SDK document resource declaration.

For Score, Production Session, and Portable DSP, I read the Manifest reference document and added an API that combines the declared resource ID and asset metadata. With Windows LLVM-MinGW's C++17 solved the references from the candidate OSTFP's Production Session and Portable DSP and confirmed the consistency with the byts obtained directly with the asset ID. The score route's real file test, document declaration incompatibility test, other attached documents and complete meaning verification are subject to the following:

<a id="2026-11-29--c-sdkのmanifest素材バインディング"></a>
## 2026-11-29 — C++ SDK’s Manifest Asset Binding

The C++ candidate OSTFP readings have added an API to obtain embedded assets from the Document Pass, Resource Type and Resource ID. Confirm the document and asset declaration on the Manifest and refuse repeated binding from the same reference source. Windows LLVM-MinGW’s C++17 confirmed that the candidate OSTFP’s all bonds returned the same byte as the asset ID received directly, and refused unreclamated asset and duplicate bonds. The following is the resource declaration and linking of the document.

<a id="2026-11-29--c-sdkの埋め込み素材id解決"></a>
## 2026-11-29 — C++ SDK Asset ID

In any jonsoncons adapter, you read the Manifest’s embedded asset ID and added an API to obtain asset from the ID after all local members’ byte checking. Windows LLVM-MinGW’s C++17 warning error handling verified the candidate OSTFP and confirmed the decline of all assets SHA-256, non-existing ID, and repeated ID. The following is the asset binding that is based on the document. External asset and Studio product integration are not verified.

<a id="2026-11-29--c-sdkの候補manifest-jsonデコーダー"></a>
## 2026-11-29 — C++ SDK candidate Manifest JSON decoder

Added any decoder to the Studio side using existing jonsons 1.5.0 (Boost Software License 1.0). C++ alone read the candidate OSTFP Manifest text and run a real member review, including a score asset history, in Windows. Repeated keys, including escape, replications, comments, later JSON, disabled UTF-8 and depths over rejection confirmed. All schemes are validated and reference solutions, integration with Studio products is not implemented.

<a id="2026-11-29--c-sdkのmanifestメンバー宣言の一括照合"></a>
## 2026-11-29 — C++ SDK’s Manifest Member Declaration

Added an API to send the original Manifest to the host JSON decoder. For the returned declaration, fixed 5.4 or candidate version combination, members' excess, length, SHA-256 confirms and returns the score byte. Using the declarations obtained from the candidate Manifest in Windows, we checked the normal system, the wrong version, the hash uncompatibility, the lack of asset length, the unannunciated asset, the duplicate pass, and the upper download limit. JSON decoder integration and reference solutions in C++ remain.

<a id="2026-11-29--c-sdkのostfpメンバー識別照合"></a>
## 2026-11-29 — C++ SDK OSTFP Members Identification

Tested uncompressed ZIP32 obtained the full byte of the specified path with a maximum limit, making it possible to match length and SHA-256 . Build the Windows version and confirmed compliance with the Manifest Declaration on the candidate OSTFP’s Score and Asset, missing passes, length and hash unconformities, and exceeding the top limit. The test has obtained the Manifest Declaration in Python, and C++’s Manifest analysis and reference solutions are not yet implemented.

<a id="2026-11-29--c-sdkの非圧縮zip32メンバー検査"></a>
## 2026-11-29 — C++ SDK non-compressed ZIP32 membership testing

A C++ API is added that fits the central directory and local header, CRC, members range, number of items and the upper size limit. I read the candidate OSTFP in Windows's LLVM-MinGW and confirmed the original preservation, modification of the CRC and local declaration of disconformity, cutting, and overcoming the maximum limit. It supports the continuous non-compressed ZIP32 of the ASCII pass. Manifest this article, asset of SHA-256, reference solution is the following range.

<a id="2026-11-29--c-sdkのostfp先頭検査"></a>
## 2026-11-29 — C++ SDK’s OSTFP first test

Fixed 5.4 and candidate OSTFP shared mimetype and Manifest's top local header recognizing C++ API added. TypeScript and Python use the same front-end test limit and diagnosis. The studio’s LLVM-MinGW tested the candidate ZIP, byte upper limit, mimetype name difference, descriptor flag, and cutting. The central directory and the Manifest asset’s real work are subsequent implementation objects.

<a id="2026-11-29--c-sdkのwindows原本識別"></a>
## 2026-11-29 — C++ SDK Windows Original Identification

We implemented the original C++ identification API using Windows CNG. Returns byte length and small letters SHA-256 The studio’s LLVM-MinGW made a warning error-made building, combining empty input, binary after the former buffer change, and divided input over 16 MiB. The expectations for binary and divided input were calculated in Node. Other OS identification and format readings are not implemented.

<a id="2026-11-29--c-sdkの上限付き原本保持"></a>
## 2026-11-29 — C++ SDK with the upper limit.

I added a separate copy of the original and upper-limit range copy to C++. TypeScript and Python applied the same secure total number range, exceeding size, and out of range diagnostics order. The studio’s LLVM-MinGW built C++17, warning error management, and verified the separation from input changes, range copies, end empty range, and failure diagnosis. SHA-256 in C++, OSTF/OSTFP readings and Studio implementations are not integrated.

<a id="2026-11-29--rust-sdkの原本保持プリミティブ"></a>
## 2026-11-29 — The original Rust SDK is primitive.

Rust’s development credit introduced copies, read-to-read dedicated access, up-limited range copy and shared diagnosis implemented. Apply TypeScript and Python's secure total number boundaries and check order, adding tests to verify the original independence and range boundaries. Cargo and Rustc are unavailable because the compilation and execution of Rust is not carried out. Checked the file selection for the analysis and source distribution of Cargo.toml. The distribution tool added the Rust’s building output exclusion, and the existing Japanese README was also registered as the distribution subject. Then check in the Rust run environment and add SHA-256 and format downloads.

<a id="2026-11-29--cの公開iid診断と現行最小ホスト"></a>
## 2026-11-29 — Public C++ IID diagnosis and current minimum host

The C++ discovery test was added to the scan failure, the successful treatment null, the size gain failure, copy failure, and the phase, output maintenance and reference release. Studio's existing LLVM-MinGW and JUCE 9.0.5 co-packed VST3 header rebuilt and run single test, minimum host, and test modules. The editing proposals of the test modules and the difference between the usual VST3 pass. The existing product was discovered by Velocity Shaper, and the Scale Editor Effects re-confirmed that it returned the IID resolution with a trial 1. The Rust compiler is not found in the work environment's PATH and default layout, and the Rust run is not carried out.

<a id="2026-11-29--証拠付き候補ostfpのチェックポイント追記"></a>
## 2026-11-29 — Proof of the OSTFP Check Point.

Both SDKs were added to an API that summarizes history additions and Generation Reproducibility re-publishing into one tested output. He re-edited both evidence in a candidate file with 6 roles and completely restored the original ZIP from the stored history. TypeScript also confirmed the refusal of the required ID deficiency, and both source SDK candidate matching exam ended code 0. Added an additional command with evidence re-publishing to both Converter. Both sources identified the new Generation Reproducibility ID in CLI and recovered the original ZIP from each other's output to confirm the SHA-256 consistency. Add add-on and recovery return test for distribution, and isolated npm wheel (sdk-distribution-d8ZuWL) distribution test end code 0. In another confirmation that the two evidence were re-published, the mutual recovered ZIP SHA-256 matched the input. Distribution items, candidate match logs, public scheduled layouts and Git records were re-covered.

<a id="2026-11-29--候補ostfpのチェックポイント追記"></a>
## 2026-11-29 — Checkpoint of the OSTFP candidate.

Both SDKs have added API that adds the input ZIP itself with the specified history ID and pass. TypeScript confirmed the rejection of the existing members' byts after two additional history recovery and history ID repeat. Python also confirms the original byte consistency of add-on and recovery, and the candidate correspondence test is end code 0. Added the add-on commands to both converters and reset the same input ZIP from each other's output with the source CLI and joined SHA-256 each other. The return test deals with both insulation and recovery by CLI. The isolated npm wheel distribution verification (sdk-distribution-ZtuP3D) is the end code 0. Recovered mutual output and matched the SHA-256 of input ZIP. With the insert evidence, both CLI refused without power. The directory and the results are reassembled, and the additions with the re-publishing of evidence are the following work.

<a id="2026-11-29--候補ostfpの履歴スナップショットの復元"></a>
## 2026-11-29 — Recovery of OSTFP's history snapshots

TypeScript and Python SDK have added a public API to recover candidate ZIP with history ID. The candidate matching exam ends with code 0. The ZIP hash stored in both SDKs and the external original retention, the independent interior size upper limit was confirmed. TypeScript also refused to declare the candidate ZIP as an old version. Added a history recovery command to both converters. Both sources stored in CLI confirmed the candidate ZIP and output's full byte consistency, missing ID and rejection of existing output. The sdk-distribution-56Bo2w isolated npm wheel test is completed. The ZIP recovery of both converters was the same SHA-256 as the stored ZIP. The distribution items, candidate match logs and public scheduled schemes were re-considered and confirmed with the clear head c360385 at the start and end. Next we will consider the API that safely adds the candidate snapshots.

<a id="2026-11-29--60候補識別子の開発基準を採用"></a>
## 2026-11-29 — 6.0 Adopt the development standards of the candidate identificator

In D6-101, Core 6.0.0, Manifest 2.0.0, and public layout with editions were adopted as the development standard for candidates. Fixed 5.4 and the first draft and candidate response table were placed at the beginning of the transition contract. The candidate’s distribution check record and schema were re-covered. Official release and public distribution were not implemented. The following is to determine the operating boundaries of history restoration and projections supported by the candidate.

<a id="2026-11-29--配布目録のgit作業ツリー記録"></a>
## 2026-11-29 — Distribution List of Git Work Tree Records

Git HEAD at the start and end of the distribution execution and work tree status record in the checklist. Git also deals with non-information source distribution and traditional directories. Screenshots test and re-evaluation of the previous results. Comit 6cb0bd7 is isolated distribution verification end code 0. The sdk-distribution-HAt6z5 directory recorded the same HEAD and Clean:true as the beginning and end. Npm wheel, scheme catalogue, candidate match log, and studio reception synthetic input were also re-touched.

<a id="2026-11-29--converterで候補のタイトル変更と証拠再発行"></a>
## 2026-11-29 — Converter changes the title of the candidate and re-publish the evidence.

In both languages, the Converter added a subcommand to change the title of the candidate Manifest and re-publish evidence. The same input was saved in both sources with CLI and the candidate Validator received both output without diagnosis. Confirm that the existing output is end-code 1 with both CLIs and SHA-256 does not change. The CLI return test was also added. In the rebuilt isolated npm wheel (sdk-distribution-WaBZBz), the output specified the new ID of both evidence was re-coded in the candidate Validator and matched with the output identifier of the report. If ID is missing, make sure both CLI returns end code 1 and no output file can be created. The total distribution of the exam is end code 0. npm wheel, draft, candidate and public scheduled schemes, candidate matching logs, and synthetic input for Studio receipt re-connected to the catalogue. The following will comply with the rest conditions of product compliance and the standard range of the candidate version.

<a id="2026-11-29--公開予定スキーマの配布ファイルを台帳化"></a>
## 2026-11-29 — Publish the scheduled scam file.

The transition book listed 10 candidate schemes and 5 schemes licenses derived from a fixed 5.4 and made it possible to review the excess of public scheduled lists. Add a return exam to refuse the missing and extra items in the catalogue. New generations and compilation of 15 schemes, reinsertion of existing distributors, and candidate matching tests have passed the TypeScript pathway. The generator also connects the same bookline and, if there is an excess in the directory, refuses it before creating the output directory. Create and compile the new layout and re-execute the existing return test and end code 0. The URI remains a candidate.

<a id="2026-11-29--公開配置のmanifest履歴参照を照合"></a>
## 2026-11-29 — The Manifest History of Public Provision.

The audit of public scheduled layouts added a reference to the Manifest’s history-migration and common SHA-256 ID definitions. The 15 existing schemes are offline and compiled successfully. He replaced history with the actual migration definition and refused derivative input that updated the length of the directory and the hash. 4 Reference All errors were added to the candidate suitability exam. Replaced to the actual distinction, rejected four cases of catalogue length and SHA-256 updated, the TypeScript route candidate matching test ended code 0. Recruitment and publication of official identification is not implemented.

<a id="2026-11-29--velocity-shaper製品の候補ostfp相互読込"></a>
## 2026-11-29 — Velocity Shaper Candidate for OSTFP Products

The real product proposals obtained by the minimum Windows host applied to the same candidate OSTFP on both SDKs of distributed npm and wheel. Re-download the stored results to each other and confirm the full byte consistency of Score and the maintenance of the VST3 stored state. Both SDKs rejected the old archive ID. The interoperability of third-party DAW and Studio consoles, and Scale Editor's product verification remains.

<a id="2026-11-29--velocity-shaper製品提案の候補ostfp保存"></a>
## 2026-11-29 — The Velocity Shaper product proposal candidate OSTFP saved

The actual proposal from the existing Studio Velocity Shaper found in public IID was confirmed by the isolation npm candidate OSTFP Writer. Changes in the note selected by re-read, not-to-subject notes, stored VST3 status bytes and refused re-edit using the old archive ID. It is the minimum host verification, and the execution verification of third-party DAW and Studio console remains.

<a id="2026-11-29--証拠再発行のsdk保存例"></a>
## 2026-11-29 — SDK recording evidence re-release.

In the distribution npm wheel (sdk-distribution-Y57Hdd), the same candidate OSTFP executed both codes listed in the guide. The output was re-readed with the candidate Validator, not diagnosed in both, and the score confirmed SHA-256 consistency. The sample was presented through the SDK procedure. The following is the product receipt with the Scale Editor building with public IID.

<a id="2026-11-29--証拠再発行の配布検証とstudio製品試験"></a>
## 2026-11-29 — Proof re-release distribution verification and Studio product testing

sdk-distribution-Y57Hdd is isolated npm wheel with candidate Manifest title editing and evidence re-publishing included distribution verification end code 0. The results, schemes, and candidate match logs identified again. The Preview Source of the Studio Head e9f97ca continues to accept until Manifest 1.2.0. Tested the existing Windows product modules at a minimum host individually, Velocity Shaper (SHA-256 04c80d02328bb84c44950a9e40ee3554a4b88beab8b31a49c91ccebd6818ac98) was discovered in public IID and confirmed the editing proposal and the OSTFP re-read. The Scale Editor’s Effects Build (6d3d37cf443736737b150d7c8665e347ba493f10881d389a812a4b08cdf380e8) and the Synth Build (7b8ec62d1fa4c33a37a960eec51c20bdd582129e300d09a76493974c33a3dfc6) returned the queryInterface 1 and did not reach the editing test of the product. The existing binary building committee is not confirmed. Studios’ ScaleEditor.cpp was verified and the VST3 was identified to deal with two IIDs in the Studio, and public IIDs were transferred to JUCE. The co-operative guide added the product receipt conditions. The next will be tested again in the product building that offers public contracts.

<a id="2026-11-29--候補manifestのタイトル変更と証拠再発行"></a>
## 2026-11-29 — Changes in the title of the candidate Manifest and re-publishing evidence

Both SDKs have been added to a public API that will re-writ the title of the candidate Manifest and re-publish evidence with the revealed new IDs. Save and re-read in a six-roll package and read Python output with TypeScript. The evidence JSON matched the meaning and the other documents and assets matched the original bit. SHA-256 for the entire ZIP between SDKs is different. TypeScript type test and both source SDK candidate matching test passed. SDK API reference added arguments, output and refusal conditions. After the update, it started the distribution verification by the isolated npm wheel and confirmed the building passes in TypeScript 5.9.3.

<a id="2026-11-29--6役割が共存する候補ostfpの適合"></a>
## 2026-11-29 — 6 Role Coexisting Candidate of the OSTFP Compatibility

All 6 documents, score and binding asset included ZIP. Score Production reference and two evidence objects were solved, and isolated npm wheel input ZIP kept in full byte. Changing only the Manifest title, both SDKs rejected the old evidence, and TypeScript also rejected the editing of the Score title without the re-publishment of the evidence. The corresponding exam, including the local and public scheduled layout of the candidate scheme, is end code 0. The following extends the re-editing and storage verification during the update.

<a id="2026-11-29--候補ostfpの同梱本文と役割の照合"></a>
## 2026-11-29 — The role of the OSTFP candidate.

The text of the Distributed Session, Generation and Reproducibility was replaced with the old edition and draft edition, keeping the candidate Manifest's declaration and confirming its refusal. The role of Reproducibility has also added examples of placing a reasonable Generation text in the candidate scheme. Tested both the original hash and re-calculated hash, the isolated npm wheel diagnostic code matched. The candidate schema exam and differentiation test passed. The following is to verify the dependency and storage limits of the real package that has six roles in common.

<a id="2026-11-29--候補manifestの6役割の版照合"></a>
## 2026-11-29 — 6 Responses to the Manifest.

A series of six roles and editions from the transition book was published in the adaptation draft. In the local layout and public scheduled layout of the candidate scheme, six roles coexisted, three additional roles old editions, draft editions, draft series and repeated refusal were confirmed. Sdk-distribution-gIKAJ3 is isolated npm and wheel specified candidate matching exam is end code 0. Next, we will examine the combination of the old edition and draft version on this text of the additional three roles that are not only the Manifest Declaration but also accompanied.

<a id="2026-11-29--候補単体scoreのinterchange検査"></a>
## 2026-11-29 — Interchange test for individual scores.

Connect TypeScript and Python's candidate single Reader to an existing Interchange test. Reference to the attached resource specified in Fixed 5.4 Interchange 1.0, SHA-256 and parentSource integrity match when loading. No processing to download external assets from single files is added. TypeScript type testing and differentiation testing passed. In both SDKs, three cases matched the candidate scheme were implemented. The reasonable Source was accepted, the missing Resource was SDK.UNRESOLVED_RESOURCE, and the disconnected Digest returned SDK.STALE_ARTIFACT. In the Compatibility Proposal, the declaration that the single Reader complies and the limitations of the real job that the OSTFP complies were clarified. The distribution verification of the isolated npm wheel, including the current implementation, was completed with end code 0. sdk-distribution-gIKAJ3 has re-considered the identity of candidate matching logs, npm, wheel, draft, candidate and publicly scheduled schemes, and Studio test fiction. We added the confirmation point of Interchange to Validator’s diagnosis example. The following is the standard text and uncertain version.

<a id="2026-11-29--候補参照診断の配布試験を追加"></a>
## 2026-11-29 — Add a reference diagnosis distribution test.

To the isolated npm and wheel, the Musical Model’s Clock and Notation’s Span Anker can solve the missing and missing examples with a single Score and OSTFP test case. Combined with the end code and diagnosis JSON with explicit indication and automatic judgment. Test scripts' texture testing, the current draft scheme generation and directory testing, TypeScript 5.9.3 builds passed. It has been confirmed that both npm and wheel isolation Validator have verified the objective case consistency (`artifacts/sdk-distribution-9rMPVv`and After this confirmation, the full verification ends in the default 180 seconds during the subsequent Python CLI test and the verification directory is not generated. The limit is 600 seconds and the full verification is performed again, and the results are reacted after completion.

<a id="2026-11-29--候補musical-modelnotationの参照検査"></a>
## 2026-11-29 — The Musical Model and Notation Test.

Confirmed the reference rules from fixed 5.4 and linked the existing draft reference test to the candidate single score Music Model and Notation, and the candidate OSTFP Notation. The candidate that match the scheme, the time map indicated clock and the event bar anchor of the Span in both SDKs, the non-existing reference was rejected, the established example retained the original byte. Then check the same test with the distribution Validator installed isolation.

<a id="2026-11-29--候補special-tracksの配布validator適合"></a>
## 2026-11-29 — Special Tracks Distribution Validator Compatible

In the isolated npm and wheel Validator, empty Special Tracks and non-existent Vocal referring Chores were tested in single Score and OSTFP. The JSON accepted and rejected in the explicit indication and automatic judgment, and the missing reference returned SDK.UNRESOLVED_RESOURCE. The public scheme with the distribution verification passed,`artifacts/sdk-distribution-DhpVnc/verification.json` We re-connected the distribution and schema catalogue. The following reference is to the dependence of the Musical Model/Notation form of candidacy.

<a id="2026-11-29--継承profileの照合と候補special-tracks参照検査"></a>
## 2026-11-29 — Heritage Profile Compliance and Candidate Special Tracks Reference Test

Fixed 5.4 series 19 and the range of candidate scheme Reader are arranged in the SDK response table. With the single score of the candidates and OSTFP, the existing verification process was applied to the Special Tracks reference testing. Horus, referring to the Vocal on the scheme that is reasonably or not existing, refused both SDKs with SDK.UNRESOLVED_RESOURCE. The following will confirm the same reference refusal in the distributed version of the candidate Validator. The original product is not verified.

<a id="2026-11-29--validator診断の実測例と利用手順"></a>
## 2026-11-29 — Validator diagnosis and validation methods.

The isolation npm and wheel were confirmed that the design Core and PPQ delivered the 0 candidate Core, both of which returned the same JSON as the end code 1. The experimental JSON, the flow of judgment, end code, and step-by-step treatment used for example. The following is to match the response range of the candidate Reader Scheme Validator for each Profile that is inherited from fixed 5.4.

<a id="2026-11-29--単体coreのvalidator版自動判定"></a>
## 2026-11-29 — Automatic Validator Edition of Single Core

to both CLI. `--auto-core` I added it. Core 5.4.0 and 6.0.0 candidates returned the same report when specified in normal input, the unlawful candidate PPQ refused the candidate's diagnosis, and the draft version refused the diagnosis of the identification process. The same case was verified in the source and isolation npm wheel. The following is to prepare the diagnostic sample of CLI for the user-friendly procedure.

<a id="2026-11-29--validator-cliのostfp版自動判定"></a>
## 2026-11-29 — Automatic Validator CLI OSTFP version

NPM and Python Validator. `--auto` I added it. Select fixed 1.4 and candidate 2.0 from Manifest. The error after identification returns the chosen Reader diagnosis. Both sources combined the candidate’s success report and identification in CLI. In isolated npm and wheel, the fixed and candidate success report, the unreported Manifest rejection, the candidate and the old version of the declaration and this text mixed four groups of diagnoses were confirmed.`artifacts/sdk-distribution-kSsmAb/verification.json` The NPM Wheel ID is re-connected. This time, we miss the schema. The following follows the Validator operating procedures and the diagnostic list of candidate releases.

<a id="2026-11-29--候補productionの版不一致と診断を照合"></a>
## 2026-11-29 — Candidate Production version disconnected and diagnosed.

The fixed edition and draft edition of the Production Declaration, the draft edition of the text, and the draft Core reference of the Production have been added four. On the right membership hatch, isolated npm and wheel candidate Reader all returned SDK.INVALID_MANIFEST and confirmed the structure of the local and public scheduled scheme. The candidate's version and diagnosis were added to the corresponding document. The following is to check the combination of CLI version and diagnosis that will be automatically detected in the same way.

<a id="2026-11-29--候補編集の操作別適合範囲を照合"></a>
## 2026-11-29 — Adjust the appropriate range of candidate edit.

The candidate Cor and OSTFP editing were operationally combined, and the target version, range and basis were aggregated into the SDK response table. Isolated npm, wheel, publicly scheduled 15 schemes, candidate match logs identifiers re-connected. Anonymous VST3 verification, limited Visit additional verification and Studio real product residues recorded. The following is to arrange the publication of the candidate Core, Manifest and Production version and diagnosis statements.

<a id="2026-11-29--候補note-splitterの有限performance-plan保持"></a>
## 2026-11-29 — Keep a limited performance plan for Note Splitter

Transfer the sound project with a fixed 5.4 Performance Plan to the candidate OSTFP and compared the pre-division plan, Track Direction, three Visit Comp choices, and the existing Render asset bytes. No-sound clear designations, saved choices, Visit unique choices were retained and candidate score replacing non-existing Direction was refused. In both the source and isolated environments, 13 TypeScript and 11 Python pass. The following is to match the correspondence range of the candidate Score editing and the list of releases.

<a id="2026-11-29--候補note-splitterの配布版相互再読込"></a>
## 2026-11-29 — Recommended version of the Notes Splitter.

The same candidate OSTFP was divided into isolated installed npm and wheel, and confirmed the consistency of Score byte and VST3 status with both directions of re-read. Added examples of use for both languages of the candidate Notes Splitter. A single distribution check, including the public scheduled scheme, was also passed.`artifacts/sdk-distribution-THIOzk/verification.json` The distribution, catalogue and candidate logs are re-identifiered. The performance of the Studio product is not verified. The following is to comply with the Compatibility of the Limited Performance Plan and the Division Reference in the candidate form.

<a id="2026-11-29--候補形式のnote-splitter保存"></a>
## 2026-11-29 — Save the Note Splitter format.

In both SDKs, the candidate Core and the candidate OSTFP have activated the direct Notes Division. Single and package score byte consistency, sound and local plug-in state preservation, confirmed the rejection of the old ZIP ID. The candidate single Score's Harmony Scale retains the original Note reference and adds the ID of the new partition. 13 TypeScript builds and 11 Python builds passed. The following is to re-check the division of candidate formats with the isolated SDK installed.

<a id="2026-11-29--レビュー済み拡張の配布sdk検証"></a>
## 2026-11-29 — Reviewed Extension Distribution SDK Verification

New npm and wheel built off-line and isolated installed, reviewed extension registration, candidate score byte retention, former ZIP and candidate ZIP both rejection of the revised competition included the subject test. There are 13 TypeScript and 11 Python passes. We have added examples of SDK using two ZIPs. The public planning scheme, including a single distribution verification, is also completed.`artifacts/sdk-distribution-UO5h73/verification.json` The npm wheel, candidate log and schema directory were re-covered. The original product is not verified. The following is to verify the note splitter of the candidate's score and its reference retention.

<a id="2026-11-29--所有ホストのレビュー済み拡張を候補へ引き継ぐ"></a>
## 2026-11-29 — All hosts reviewed expansion to the candidate.

Fixed 1.4 and the candidate OSTFP both identifiers matched, verified the original name space and version and then added API to both SDKs to register the reviewed data to the candidate. Candidate score held byte and confirmed the rejection of the former ZIP and candidate ZIP identities each. The next is to be re-checked by the isolated distribution. The original product is not verified.

<a id="2026-11-29--固定54ホスト拡張の移行レビューと原本抽出"></a>
## 2026-11-29 — Fixed 5.4 Host Extension Transition Review and Original Extract

5.4 OSTFP with Studio-type host extension confirmed with both SDKs the rejection of standard transition, the review extract with the target Production Pass, the original byte of the ZIP and document, and the rejection of exceeding the extraction maximum. There are 13 TypeScript and 11 Python. The host has added the procedure to verify dependence. The following will allow the transfer judgment of the owned host with a clear identification of the original document/transition subject to be passed to SDK.

<a id="2026-11-29--ホスト拡張編集の配布検証とsdk使用例"></a>
## 2026-11-29 — Host Extension Editing Distribution Verification and SDK Use Examples

The new npm wheel isolation install confirmed the refusal to register, replace, remove and update with dependent documents of the candidate Production host extension. The publicly scheduled scheme, including a single distribution verification passed,`artifacts/sdk-distribution-e9Ok6D/verification.json` Repeated the list, list and candidate logs. Added example of use for hosts of TypeScript and Python. An example is a code piece that describes the same API as the SDK subject test. The original product is not verified. The following is to arrange the conditions for the transition, including host extension from fixed 5.4, to update the reference without losing the extension.

<a id="2026-11-29--候補productionのホスト拡張を登録削除"></a>
## 2026-11-29 — Register and delete the host extension of the candidate Production

Added and deleted the candidate Production registration to both SDKs. Without host extension, the first registration to Production, repeat refusal, re-download after deletion and score byte retention were verified. The publicly scheduled scheme compliance test also added cases where the update was refused when there were Expression DSP referring to Production. The following is to verify the registration, update, deletion and dependency refusal with isolated distribution.

<a id="2026-11-29--候補productionの既存ホスト拡張を限定更新"></a>
## 2026-11-29 — Restricted updating of the existing host extension of the candidateProduction

Both SDKs were added to APIs that replaced only the data of existing extensions specified in the name space and version. Maintain the score reference and update the Manufacturing Hash in Manifest. Configuration with dependent hash, embedded evidence and saved Audio Model render requires review. The candidate, including asset, confirmed the refusal of the old ZIP ID to match the updates results and the former Score status file. Distribution and Studio products are not verified. The following is to verify the refusal with dependency documents and the new registration or deletion agreement of extension.

<a id="2026-11-29--候補productionのホスト拡張を適合試験に組み込み"></a>
## 2026-11-29 — Incorporate the host expansion of the candidate Production into the appropriate exam

The candidate version returned to a fixed 5.4 scheme structure and recorded in the hereditary book, together with the draft and candidate differential audits. The candidate's matching exam, the name space format test, the Production referring to Expression and DSP's hashing, both SDK's original readings and reverse projection refusal were added. The new npm wheel isolation distribution verification has passed.`artifacts/sdk-distribution-s0IMOn/verification.json` The npm wheel, the candidate match log and publicly scheduled 15 schemes identified again. The original product is not verified. Next we will consider the contract to update the host extension of the candidate package without changing the score reference.

<a id="2026-11-29--候補productionのホスト拡張を読み取り可能に"></a>
## 2026-11-29 — Read the host extension of the candidate Production.

The candidate scheme and both SDK Reader accepted the same production host extension structure as fixed 5.4 and made it possible to get in name space and version. The score change time, in addition to the existing limited storage, reviewed the reference updates and reverse projections of the production. The candidate's original job and the Production members consistent, undetected if the version is different, limited storage refusal confirmed in both SDKs. They created a draft and candidate scheme and confirmed the rejection and acceptance of the same extension draft and candidates in AJV. The following will be the public scheduled scheme and the isolated distribution combined verification.

<a id="2026-11-29--候補productionのホスト拡張制約を再現"></a>
## 2026-11-29 — Re-establish the host extension limit for the candidate Production

The candidate OSTFP included an untransparent Production extension of the Studio type, and the Manifest document hash also added the case updated to both SDKs. The candidate Reader rejected the non-free host extension and confirmed that a fixed 5.4 API could get the original and original pages. TypeScript builds and 13 of them passed, and 11 of them passed by Python. The following is to modify the candidate scheme and Reader simultaneously and define the scope permitted by reading, saving and transfer.

<a id="2026-11-29--候補ostfpのベロシティ編集事前検査"></a>
## 2026-11-29 — The speed of the candidate OSTFP Pre-Editing Test

TypeScript and Python Pre-Test API have added a candidate Reader designation. Production chain candidates returned the same ZIP ID, and the candidates with package metadata confirmed that they requested a review in advance and refused to save it. 13 TypeScript builds and 11 Python builds passed. Distribution and products are not verified. The following is the reading path of the candidate OSTFP’s Production Host Extension.

<a id="2026-11-29--studio-scale-editor向け候補形式の受入条件"></a>
## 2026-11-29 — Request for Studio Scale Editor

The product module’s arbitrary admission test was extended to the candidate OSTFP. Compare the single Core and OSTFP score bytes with the same public VST3 proposal, confirming the rejection of competition confirmation and the complete recovery of Undo. Connected to the isolated npm and anonymous VST3 in the product specified box in the counter case passed both the receipt routes of the old and candidate versions. The product adapter is not confirmed. The following will be the admission exam with a studio-made module and third party host with public IID.

<a id="2026-11-29--匿名vst3提案の候補ostfp受入試験"></a>
## 2026-11-29 — Anonymous VST3 Proposal Candidate OSTFP Admission Exam

Distributed CLI exam, the same Scale proposal obtained from anonymous VST3 was confirmed by both SDK candidate OSTFP reference hosts and added a pathway to verify score byte consistency, competitive refusal, and original consistency after Undo.`artifacts/sdk-distribution-P8Oao1` The isolation of npm and wheel run and confirmed the old OSTFP and candidate OSTFP. CLI, OSTF Tools, and Render transition tests also passed and re-connected the identification information of npm and wheel. During this distribution, we missed the schema test. The Studio’s Section-tools-Windows in Independent Prolive Compatible with Scale Editor (SHA-256 `7d540c80319749317988faf6591df253cfdfe99e0e673e40afbc1d841eb19680`I also confirmed that the public IID’s photo returned Tresult 1. To confirm the editing of the product, it requires a building with a public interface.

<a id="2026-11-29--候補scaleの参照ホストと一括配布検証"></a>
## 2026-11-29 — Candidate Scale Reference Host and Single Distribution Verification

The extended distribution check has been completed.`artifacts/sdk-distribution-JGbywS/verification.json` In isolated SDK CLI, OSTF Tools, draft and candidate schemes have been verified and the results and catalogues identifiers have been re-connected. After that, both SDK’s Scale reference hosts added the candidate OSTFP’s selection, stage and confirmation. The refusal to confirm competition and the restoration of ZIP original by Undo were confirmed in 13 TypeScript and 11 Python source tests. Reference host added after re-distribution verification and Studio products are not verified. The following is to add an OSTFP reference host exam to the distribution verification using anonymous VST3.

<a id="2026-11-29--隔離インストール済みsdkで候補tools編集を検証"></a>
## 2026-11-29 — Isolated installed SDK with candidate Tools Edit Verify

Building new npm and wheel off-line,`artifacts/sdk-distribution-5d7AeK` I installed the isolation. Select the installed SDK to run the OSTF Tools test directly and pass 13 TypeScript and 11 Python. Includes single-scale package travel and single-clip, single-clip, comp output of the candidate Velocity. The single-distribution test exceeded 180 seconds in the CLI project, so the setting is extended and separately re-executed. Studio ScaleEditor.cpp’s screening routes use a dedicated interface and the verification of products, including public adapters, continues.

<a id="2026-11-29--候補coreostfpのscale-editor読み取りと保存"></a>
## 2026-11-29 — Read and save the Scale Editor of Core and OSTFP

I read the host creation code of the candidate Score in both SDKs and saved the same scale proposal to the single Score and the candidate OSTFP. Recalled Score byte consistency, local status preservation, old ZIP ID refusal confirmed. 13 TypeScript builds and target tests, 11 Python tests have passed. Distribution and Studio Scale Editor are not verified. The following is to review the editing path of the candidate in the distributed SDK.

<a id="2026-11-29--候補ostfpのcomp出力ベロシティ保存"></a>
## 2026-11-29 — Candidate OSTFP Comp output velocity Save

Both SDK's Comp output storage API made it possible to deal with the candidate OSTFP. With 5.4 derived ZIP candidates, including Production, saved the velocity of the selected Comp Output Note and confirmed the re-loading value and the rejection of the Note outside the range. 13 TypeScript builds and target tests, 11 Python tests have passed. Distribution and products are not verified. The next project is the reading and storage pathway for the candidate Core and OSTFP’s Scale Editor.

<a id="2026-11-29--候補ostfpの複数clipベロシティ編集を一括保存"></a>
## 2026-11-29 — Save multiple Clip velocity editions for the candidate OSTFP

Both SDKs have a single-save API that allows you to select the candidate Reader. Save two different clips in one candidate ZIP and verify the score editing results, asset history byte retaining, old ZIP identifiers and second old editing pre-values. 13 TypeScript builds and target tests, 11 Python tests have passed. Distribution and Studio products are not verified. The next project will verify the ownership and conservation range in the candidate preservation of the Comp output.
