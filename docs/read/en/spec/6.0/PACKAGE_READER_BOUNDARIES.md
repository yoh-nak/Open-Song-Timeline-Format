<a id="パッケージ読み取りと互換性の境界60開発草案"></a>
# Package reading and compatibility limits

[![English](../../../../images/nav/lang-en.svg)](PACKAGE_READER_BOUNDARIES.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/spec/6.0/PACKAGE_READER_BOUNDARIES.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/spec/6.0/PACKAGE_READER_BOUNDARIES.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/spec/6.0/PACKAGE_READER_BOUNDARIES.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../spec/6.0/PACKAGE_READER_BOUNDARIES.md)


<a id="d6-111--60採用"></a>
## D6-111 · 6.0 adoption

Apply the following Unicode Pass Comparison Procedure to Manifest 2.0.0. As the original 5.4 does not specify the Unicode data version, this limit is not added to fixed 5.4. If a fixed version of the download implementation has been diagnosed with input beyond the response range, it is treated as a limit to its implementation. 5.4 permitted ZIP64 can also be used in 6.0. The storage method and resource limit that responds to the test are listed in the implementation declaration. The following are the observations during consideration and the parts that SDK deals with:

5.4 `docs/PACKAGE_AND_MIGRATION.md` § 1-3 requires the integration of physical ZIP, Manifest, real members and asset bonds. He was inherited. `docs/COMPLETE_MANUAL.md` In "OSTF Project Package 1.1" §2-6 there are differences between the handling of directory items, the unity of the path by NFC CaseFold, the permission of ZIP64, the complete original and after re-save. These meanings are also transferred to the development of 6.0.

<a id="実装で明確になった点"></a>
### It became clear in implementation.

- **The Pass comparison procedure.** §2 of the inheritance document requires NFC and CaseFold, but does not show details of normalization and comparison or version of Unicode data. for example `assets/Straße.wav` and `assets/STRASSE.wav` It only collides with a small letterty, another name, in Unicode's full case folder. In 6.0, we will consider a proposal to standardize the data version of Unicode, the production order of the comparative key, and the conflict assessment with the directory items. This SDK uses the following comparison fixed to Unicode 15.0.0:
- **Package compatibility and SDK compatibility.** 5.4 accepts ZIP64. The current SDK supports single-disk ZIP32 and limited ZIP64, signature/not signature data displays. ZIP64 extended data areas and additional fields other than ZIP64 are follow-up. For example, if you store the same asset of a fixed size in a ZIP64 additional field, the asset’s SHA-256 will not change and the archive identification will change. In 6.0 we consider the proposal to independently declare the physical response range and the verification range of storage content.
- **Asset Solution and Music Meaning Testing.** `(documentPath, resourceKind, resourceId)` The asset acquisition by full consistency is independent of all references and confirmation of reproductive possibilities in the song. For example the same. `resourceId` You can refer to another asset in another document. The results are subject to the scope and unresolved objects. The proposal to add a support field to the existing Manifest is not adopted at the moment.
- **Compatibility of Score Projects.** Current implementation projections return the core 5.4.0 byte lines bound to Manifest 1.4.0, list the missing members and keep the former archives separate. Reduction of sound sources, Production, and available bonds are treated as output scope loss. The meaning transition from the old version requires different rules for each version and conversion direction.

The original name change, the schema version change, and the destruction of compatibility transitions will not be introduced this time. The above examples are described for the verification of the rules and the implementation observations are not obtained. The scope and limitations. [SDK API](../../sdk/API_REFERENCE.md) to see.

<a id="データディスクリプタとzip64の照合"></a>
### Data dischrypt and zip64

APPNOTE, in accordance with §4.3.9, §4.3.14–16, §4.5.3, requires the storage data ends from the size of the central directory, and determines the length of the discriptor from the interval with the following local head or central directory. As CRC is 0x08074b50 without signature, the first four bytes are not considered to be signature. In ZIP64, integration with traditional fields, the field order of 0x0001 and 64-bit size are confirmed. There is no need to change the SHA-256 of Manifest due to the differences in members' storage methods, and the identity of the ZIP original is calculated from each original byte line.[PKWARE APPNOTE](https://pkware.cachefly.net/webdocs/casestudies/APPNOTE.TXT)

This implementation expands the reading range of 5.4. 6.0 does not accompany new format identifiers, scheme changes, or modifying existing files. Examples and expectations of authors are recorded in the SDK Developer Manual and the execution results are not obtained.

<a id="manifest-140の構造と補助文書"></a>
### Manifest 1.4.0 Structure and Assistant Documents

Fixed 5.4.0 schema/ostf-package-manifest-1.4.schema.json routes and each description of $defs, and docs/PACKAGE_AND_MIGRATION.md §1–2. Closed routes and scripts reject out-of-deklaracy keys and allow objects with any members to metadata and extensions. For example, the vendorNote right below the root becomes a structural error and extensions.vendorNote content remains in the original.

Generation Exchange 1.0/1.1, Efficient Exchange 1.0, Implementation Profile 1.0, and Lite 1.0, match the Manifest family/version with the entity’s protocol/protocolVersion, profile/profileVersion, or format/version. For example, if the Manifest declares OSTF-Lite 1.0.0 and a member declares "OSTF" in the format, even if SHA-256 is consistent, the document identification will be incompatible. Assistant documents that the identificator consists shall also be ⁇  as untransparent documents and shall not declare meaning interpretation or ability to implement.

6.0 is also a policy to describe closed structures, extended objects, document identification and processing capabilities individually. New scheme identificators and transitional modifications will not be introduced this time. The implementation range is a combination of Manifest 1.4.0 and Core 5.4.0, and the written confirmation case is not executed.

<a id="unicodeパス比較の手順"></a>
### Unicode Pass Comparison

In the 5.4 Heritage Manual §2 and the Manifest 1.4.0 scheme #/$defs/path requires unity by NFC's POSIX relative pass and case-forward. Fix the version and processing order of comparative data and implement as follows:

1. ZIP's ASCII name, or multi-flagsbit 11 is expressed in the strict UTF-8 names. The local header name coincides with the central directory and byte lines.
2. Limit the range to the assigned scale value of Unicode 15.0.0, requiring that the original name is NFC. Regularize and accept the name, or not correct the Manifest path, and resolve it in full consistency.
3. The NFC (full-default case-fold) is the NFD (path). Using CaseFolding's C/F, the Turkic separate rules do not apply. Except before comparing the end of the directory item / the same keys or files with parents.
4. The comparative key is dedicated to the conflict testing in the archive and does not apply to the name, members’ byte lines, SHA-256 that are kept.

This proposal collides assets/Straße.wav and assets/STRASSE.wav. The NFC name in Japanese can be retained. New symbol locations and other letter codes can be stored, but are not subject to the current SDK testing. The SDK generates a corresponding table of both languages from the Unicode 15.0.0 data in CPython and uses the same version and later running environment for NFC/NFD. In Python 3.11's Unicode 14 environment, SDK supplements the addition of the Unicode 15 connective class. In the Windows x64 isolated distribution audit, ZIP entries not ASCII were verified.

[Unicode 15.0.0 CaseFolding](https://raw.githubusercontent.com/unicode-org/unicodetools/main/unicodetools/data/ucd/15.0.0/CaseFolding.txt) · [Unicode regulation.](https://www.unicode.org/reports/tr15/)

<a id="宣言された依存とローカル束縛"></a>
### Declared dependence and local bonds.

5.4 Fixed version is based on docs/PACKAGE_AND_MIGRATION.md §3–5 and docs/REPRODUCIBILITY.md §5. Even if the declared resource is valid, and if there is no explicit Manifest bond, SDK cannot solve local asset. The results include the passport, type and ID of the declaration original document. For example, if only one core asset and expression asset with the same ID are bound, it is not estimated that the other one has the same local byte. OnMissing and the list of asset out of the archive, which is declared but not binding on the document side, are different information.

Reproducibility 1.0.0’s resources[].dependencies are tested as a non-circuit chart within the same resource log. If A is dependent on B and B is dependent on A, the SHA-256 of both assets will fail. Even if the dependency chart is reasonable, it is not to be determined that all reference jobs or the implementation conditions for reproduction and reproduction have been completed.

Production 0.7 asset.purpose includes renderedAudio, while Manifest 1.4 asset.purpose does not have the same value. If the declaration of use applies to "OSTF Project Package 1.1" § 5, renderedAudio and Manifest other of Production cannot automatically be treated for the same purpose. Not to convert the existing uses and to write up, the clear image of the storage role and the musical use when different will be the future candidate.

In 6.0, the dependency package for each use is described in declared dependency, the asset in the package dependency, and the executive environment dependency. This time, we did not change the native identificator and scheme transition rules and increased the test results of SDK. The confirmation is made by the author and the observation is not obtained.

<a id="参照箇所に基づく依存報告"></a>
### Dependency report based on reference points.

Inherit 5.4.0 docs/MUSICAL_EXPRESSION.md §§3–4 and its reporting rules, and docs/PORTABLE_DSP.md §§2 and 9.3 with its sample playback and fallback render rules. Expression vocabulary, calibration and report evidence belong to its own asset inventory. DSP external FIR coefficients refer to the DSP inventory. Audio for sample playback, FIR impulse responses and fallback renders refers to the Production audioSource inventory. A declared Production pin that differs from the actual resource still fails validation.

SDK shows the objects in the JSON Pointer in the pas, type, ID and document, distinguishing non-declarated, sort unconformity, no binding, no Production, no Production pin, no binding. For example, even if the same ID FIR asset is present in the DSP and Production book, kernel.resourceId solves only the DSP side. Reported evidence and assets of unselected graphs may also appear in the reference results. When creating an obligatory asset collection of operations, the objects are limited from operations and selection status, such as reproduction, interpretation and observation.

Form IDs, schemes, and transition rules are not changed. The expectations for comparison were described, but the observation by implementation was not achieved. Factor content, sound sample format, processing graph meaning testing and complete dependent closure are subsequent work.

<a id="dsp素材の宣言同士の照合"></a>
### The DSP asset declaration.

Fixed 5.4.0 docs/PORTABLE_DSP.md §9.3 §11.2 and Production 0.7.0 audioSource definitions. The external FIR declaration head is matched with the factor x 8 bytes. For sample player and audio IR, the sample rate of the graph, the number of channels used, and the half-open frame area of the source are matched with the asset declaration of Production. Items shared IR requires the same number of channels for asset and the parallel IR requires the same number of channels for asset and nodes.

For example, a reference that declares the 16 byte factor as three is an unconformity of length even if the asset digest and Manifest bonds match. The length and non-conformity of audio metadata shall be ⁇  by each reference without the condition of binding. Use DSP graph ID to limit the direct reference to the clearly specified graph. The accessibility of the equipment and graphs selected by Production, the loop range, factor values, audio decoding, and the progressive dependent closure will be the future processing range.

The proposal and implementation of SDK will specificate the existing rules of 5.4. Form ID, schema and transition processing have not been changed, confirmation examples of execution observations have not been obtained.

<a id="レンダー選択出力の祖先全ノードの評価"></a>
### Render selection, output ancestors, all nodes assessment

Fixed 5.4.0 docs/PORTABLE_DSP.md §2–4 uses Production’s rendererSelection as a device processing method to evaluate all nodes of the chosen graph each frame. For example, even a sample player that is far from the output path, as long as it belongs to the chart, the asset may be required to be assessed. If you limit the asset to the output nodes' ancestral collections and remove it, it changes this existing meaning.

The SDK verifies the graph ID, role, production pin and connection end points for the Production device selected statically portable. Returns the ancestral nodes of the connection to output and the full asset declaration reference in the selection chart separately. In the static state of enabled:false, processing asset is not required. Bypass:true in enabled:true leaves a declared asset reference as the status continues to progress. Connection checks deal with end points and output numbers and replications to the input port, and do not verify causal order taking into account signal-type, mandatory input or delay.

§11.2 the gate-loop requires a half-open interval of the positive length contained in the source window. For example, in the window [100,200] the loop [150,200) is within the range and [150,201) is outside the range. One-shot has no loop limits. SDK complies this with the declaration value and does not decode audio.

The form identificator and schema transition rules have not changed. Dynamic active bypass switching, channel routing and side chain dependency, performance achievability and causal schedules are followed. The examples are created by the author, and the observation is not achieved.

<a id="型付き端点と瞬時依存"></a>
### Dependent point and momentum.

Fixed 5.4.0 docs/PORTABLE_DSP.md §3–4 and Portable DSP 1.0.0 Graph Connection based on each nod definition. The audio 1/2 channel and scalar control are combined as a different signal. There is only one entrance required, with a maximum of one entrance. It connects only one graph width sound to the output. For example, if you connect the control oscillator of one channel to the audio in of one channel, the signal type does not match.

In instant dependence, the entire nodes are tested, except the edge that enters the valid positive full-number frame delay nodes. Circles that do not reach from output are also included in the test. For example, the gain → gain self-return is instantaneous-cycle, while the gain → delay → gain passes this cycle test if there is an effective delay. In the output ancestors calculations, the delay input is retained, and the asset reference is retained over the entire chart of selection.

SDK reports the test results. It does not generate a set of frame execution or equal rank nodes, and does not process DSP. Production's slot width, side chain and processing parameters are fully verified. The original, format identificator, scheme and transition rules of 5.4 will not be changed this time. Verified examples of observation were not obtained.

<a id="productionスロットとサイドチェーン"></a>
### Production Slots and Side Chain

Fixed 5.4.0 docs/PORTABLE_DSP.md §2–3, inherited Production Device Chain and Side Chain Rules, and Production 0.7.0 Scheme channel/SidechainConnection. Identify the partition of the selected portable device in full consistency with deviceIds and match the graph output width of effect/utility with the slot. The side chain solves the same device’s sidechain input in full consistency with targetPortId and uses another nonmaster channel as a sound source. Do not make multiple entries silently connected to the same port.

List the necessary ports without an effective connection. For example, if the key signal of a valid stereo is connected to the obligatory port of the object, it will report breadth unconformity and obligatory port deficiency at the same time. Unconnected ports are not included in the list of failures according to the zero input rule 5.4. The disabled connection does not meet the required port. Mute, tapPoint, followMute, automation, upstream processing and routing as a whole are distinguished from this static connection report.

As a suggestion for 6.0, the graph individually represents the reasonability of the units and the static allocation within Production, and the availability of the actual input signals. No new native identifiers, scheme changes, or transfer of existing files are introduced. Verified examples of observation were not obtained.

<a id="productionの宣言グラフ"></a>
### Declaration of Production

Inherit the Production channel, output, send and sidechain rules from 5.4.0 docs/COMPLETE_MANUAL.md and channel, send and SidechainConnection from Production 0.7.0. Outputs and sends create channel-to-channel dependencies. A sidechain points from the source channel to the channel owning the target effect. The master is a logical endpoint and sends target a bus. Sidechains express dependencies without summing their signals into the normal output.

Combining output, send and side chain declarations to test the cycle. Enabled: false is also included in declaration dependency. For example, if you add a side chain of effect on the track → bus output, the side chain is disabled and the declaration graph has a circle. If there is a reference gap and the cycle is not found, the result is indeterminate. If there is a solution to the cycle, it will be detected.

This draft and SDK retain the existing root declaration and distinguish from the collection of processing and assets that are actually effective and the alternate render in keeping. Form ID and schema transition rules do not change. The port availability of the native device, the touch signal, the path during play, and the playback closure is backward. Confirmation is not performed.

<a id="保存時選択とaudio-regionの直接再生前提"></a>
### Save time choices and the conditions for direct play in the Audio Region

Fixed 5.4.0 inheritance Take/Comp Rules “Materialized output, saved flags and atomicity” §6 and Production 0.7.0 apply audioRegion, audioTakeGroup51 and audioComp51. Playing conditions during storage are targeted to the ordinary non-mute Region and the realised output of the Comp specified by ActiveCompId. Take candidate and non-selective Comp output are saved and not included in the asset requirements during saved. The null choice represents the group's noise. If the Declaration and the Mute contradict, the SDK will not change it in silence. If you want to save the option. `activeCompId: null` and the output area of management. `mute: true` It is confirmed by the same update. If the channel and property relationships are integrated, and only the mute is not integrated, the diagnosis location is in the region. `mute` to indicate. Other options specified in Visit will continue to apply during the evaluation of that Visit.

For example, when a candidate that is not automatically played Region C indicates the asset X and the output Region R of the option Comp indicates the asset Y, the direct asset test at the time of storage is targeted to the asset Y of R. Check the region's own channel, the use of audioSource, the range of declaration frame, and Manifest bonds. For the asset of the Portable DSP in the selection, combine the existing device separate reports.

The 6.0 proposal shows the time selection and Visit/Live choice, the availability of assets, and the actual playback separately. Native plugin status, channels and regions automation, alternate render history checking, asset decoding are followed. There is no change in the identificator, schema and transition rules, confirmation cases are not executed.

<a id="装置状態と保持レンダーの関連付け"></a>
### Connecting the device and maintenance render.

Fixed 5.4.0 docs/PORTABLE_DSP.md §2·§13 and docs/COMPLETE_MANUAL.md's inheritance Production device state rules apply. The stateAssetId in Production 0.7.0 refers to the pluginState. Record the declared state of the valid native device during the selection as a presumption of time storage. The native status in the portable selection is saved and does not add to the asset in the graph. It does not automatically obtain URIs or interpret or apply the status.

The holding render declaration coincides between the device, sound asset, region and portable DSP graph, and coverage source channel and secure semi-open Tick area. The Regions referring to the record will also display the ID that belongs to the normal Regions or Select Comp output when stored. For example, when the alternative Region is mutated, the alternative sound is completely binding and the alternative record is not only stored to join the play-off.

The 6.0 draft addresses the relationship between the state of the device and the alternative record, apart from the basis for choice, performance and sound quality. The declared coverage and the realised Region's complete response, the covered original signals, Visit/Live selection and the implementation of the plugins will be postponed. There are no changes to the identificator, scheme and transition rules, confirmation cases are not executed.

<a id="有限visitの音声comp選択とソースtick区間"></a>
### Limit Visit Voice Comp Choice and SourceTick Area

Use the inheritance Take/Comp §9.1 contained in fixed 5.4.0 docs/COMPLETE_MANUAL.md and the performanceVisit in Core 5.4.0, and the production 0.7.0 takeVisitSelection51. If you have a choice for the exact group of LimitedPlan/Visit, prefer SaveComp, and the clear null will be no sound. They seek the crossings between each source area individually and do not fill the non-serial areas. The candidate Region does not add to the replay candidate, and only uses the realised output of the SelectionComp.

For example, if Visit chooses [0,100] and [200,300] and the Region is usually [80,220], the target will be [80,100] and [200,220]. The mute during the storage is not edited and this result is written on a selection for reading and reading. Even if the core note is silent in Visit, it does not exclude Production Audio Region. Calculations from the scale and tempo of the sample feed at the cutting point are the range of future execution functions and are not determined when the extract between the Tick zone.

The 6.0 proposal distinguishes limited Visit from free live choices. The SDK does not launch the live cycle random weighted and does not change the existing formats, schemes, or transition rules. The following examples are written by the author and not observed.

<a id="自由ライブ起動の選択入力"></a>
### Free Start Options.

Fixed 5.4.0 inheritance Take/Comp §9.2 and takeLiveSelection51 and takeLiveCandidate51 in Production 0.7.0. Fixed is saveComp, and the manual selects the Comp or no-sound that the host explains. The start-up number of the cycle is given by the host, and the random and weighted are given by the host. Weighted is selected in the binary64 accumulation of the declaration order, except for weight 0 candidates. SDK does not have a broken number generator, storage of start-up numbers, or start processing.

For example, if the candidate A and B are weighing 0 and 2, select B for the draw value within the range. If there is no start number or extract value, or if the manual Comp is not found, then back to the save time option with reason. Illicit lists of candidates and conservation flag contradictions are diagnosed and not self-repared. The limited Visit option is ⁇ ined in the traditional separate API.

This 6.0 draft distinguishes the selection policy and the status of the host and the selection input. To re-represent historical choices, the actual decision is revealed to the limited plan. Form ID, schema or original has not been changed and confirmation case has not been executed.

<a id="結合切断境界とregionの元の位相"></a>
### Cut the border and the original position of the region.

Based on the Performance Plan re-entry manual of fixed 5.4.0 §24.1–2 and Take/Comp §9.1. Connect the source areas within Visit in declaration order and show the original Tick and relative Tick within Visit for each. The beginning of the sub-zone shall be determined as consistent only when it is strictly equal to the source end of the sub-zone. Do not link the boundaries with another Visit by relative coordinates and do not add Ticks flying by jumping to the source to the Visit time.

Cuted Regions also use the Tick difference from the original Region start. The ideal frame position for fit mode is sourceStartFrame + sourceFrameCount × offsetTicks / durationTicks. For example, if you enter the 1920 Tick and 11025 Frame Region from the 960 Tick position, the original source start frame is 0 and the ideal position is 5512.5. SDK returns the accurate molecule and the common divider of both ends in a ten-degree line and does not round the frame. The original offset within the region can also be used for feed assessment, but the wave form applied to the feed does not return.

Native mode requires the original tempo from the beginning of the Region and then the frame position. This implementation is limited to the stage of returning the original frame window and the Tick offset within the Region. tempo accumulation, feed factor assessment, original window exhaust position, all plan time, automation is backward. There is no change in the identificator, scheme and transition rules, and the observation of the execution of the confirmation case has not been obtained.

<a id="nativeモードのソーステンポ積分"></a>
### Native Mode Source Tempo

Fixed 5.4.0 Take/Comp §9.1 and the Heritage Production “Performance Plan re-entry” §24.2 listed in the integrated manual. The latter also remains the description of the candidate and approval waiting for the old version, so SDK’s reasonable number implementation will be specificated in the 6.0 draft. Core PPQ, original source distinction fixed BPM, Production declaration sample ratio to accumulate the area after the original region starts. Flying source Ticks also contribute to the position and do not add to the watch within Visit.

In both SDKs, the read binary64 BPM is treated as a precise score and returns the molecule and divider in a 10-degree line of letters. For example, if PPQ 960, 120 BPM, 48000 Hz, and starting frame 0 are, the position of the 960 Tick from the former Region starts is 24000 frame. If the declaration window has 24,000 frame, the slice that starts from this place will be exhausted-at-entry. If the end limit is only a point of exhaust, it will become reaches-window-end and does not mean that the last sample within the half-open interval is deleted.

If the region starts at undefined pace, 120 BPM will not be supplemented. Invalid pace tables and sample rates lack, about 4096 bits after the accuracy maximum report in a separate state. The number of processing between the intersection and the pace range consumes the call-out maximum. The ability to reinterpret the letter of the BPM as a decimal value of any accuracy, does not include audio decoding, rounding, cut short, DSP and feed application. The existing format, scheme and transition rules have not been changed and confirmation cases have not been executed.

<a id="productionオートメーションのソースtick評価"></a>
### Production Automation Source Tick Review

In the fixed 5.4.0 integration manual, we see Heritage Production Automation and "Performance Plan re-entry" §24.3, Take/Comp Management Region Rules, Production 0.7.0 Automation and AutomationTarget. Article 24 remains the note of the former candidate. The 6.0 draft specifies that instead of keeping the value per Visit, all trains will be assessed by the sourceTick of the reference.

Take the point that corresponds to the time, and use the step/linear specified between the points, and keep after the last point. Before the first point, use the original static value that the type is determined. For example, channelgainDb can use static values, but opac Device parameters do not estimate the 0 or first point and return unresolved. The area outside of the Region is out of the subject and does not replace the Mute of the Management Region with a line.

It is a reading process that verifies the ID of the rail, the object, point order and value range, and does not include the synthesis of the playback, the generation of previous events, the load or control of the plugins. Form IDs, schemes, and transition rules are ⁇ ined and confirmation cases are not executed.

<a id="指定ソースtickの静的再生前提"></a>
### The static reproduction of the specified source Tick.

Fixed 5.4.0 inheritance Production automation and Take/Comp storage time choices, combine the device status of docs/PORTABLE_DSP.md §2. In any sourceTick, see the region's half-open interval and saveComp choices, and see the region and channel's mute, the device's enabled/bypass from the original automation. Candidate and non-selective Comp output does not require asset in this view of the time of storage. Even if the normal region is statically muted, if the automatization is disabled with that Tick, it will directly check the asset.

The channel's mute and the region's asset requirements are different. For example, even if the channel is mute, the side chain of followMute:false may use the signal. A valid portable device retains an asset reference during the bipas, and does not exclude the device activated by that Tick only when stored with the unable flag. The state asset declared on the selected native device is also re-evaluated.

This SDK report is limited to the presupposal for the time choice of storage in a single Tick. Real processing, root solo, side chain signals, source extinction, Visit/Live selection synthesis is subsequent. Storage values, IDs, schemes and transition rules are not changed. Confirmation is not performed.

<a id="指定tickの出力センドキー信号"></a>
### Select the output, send key signal.

Fixed 5.4.0 Integrated Manual in Heritage Production's Output and Sand Side Chain Rules and the candidate description in §22.3 are seen. The 6.0 draft divides the local conditions of the specified sourceTick into a declaration chart. Usually output and effective sends follow the mute of the source channel, and sendenabled uses the Tick automation. The side chain checks the device’s active state, connected, followMute and does not use it to reach audio output. If the object is portable, it requires the solution of the slot and port and does not connect the native port as predicted.

For example, the output and sending of the channel in the mute is blocked. The key signal of the same channel is followMute false and other local conditions are established to remain the passing candidate. The channels that reach the master usually only demand output and send, and the declaration does not determine the list if there is an unsolved path or cycle. This passing condition does not confirm the real signals or reproductive possibilities of source choice, solo-tap.

Not changing the format IDs, schemes, storage values and transition rules. The confirmation is not made by the author. Next, describe the boundaries of Solo/SoloSafe and the source choice that does not include the runtime conditions.

<a id="solosolosafeのソース選択"></a>
### Choose the source for Solo/SoloSafe

Hereditary Production §22.1–3 portable 0.2 candidates recorded in the fixed 5.4.0 integration manual will be specificated to the static review of the 6.0 draft. The master's solo does not start the choice. If there is no other solo, select all track and audioTrack. If there are other solo, you can choose from the source’s own solo, the source’s soloSafe, or the effective normal output and send passing through the solo bus. The bus's soloSafe and side chain alone do not add upstream sources. The chart that decides the choice does not apply the mute, and the master path after the choice and key sign candidates reflect the rules of the local mute.

For example, if you automatically disable the only sand to reach from track A to solo bus B, A will be removed without any other choice. The signal is actually present, the Core Track note is active, or the status of the host and the plugin is assessed separately. Even if followMute is false, the side chain without the chosen upstream source will not be candidate. If the declaration graph is uncertain, the Solo result is not confirmed.

The existing ID, scheme, storage values and transition rules are not changed. Verification and operation verification is not carried out.

<a id="visit相対tickとproduction状態の合成"></a>
### Visit relative Tick and production state synthesis

Fixed 5.4.0's inheritance Take/Comp §9.1 and the Integrated Manual's Production Reintroduction §24.1–3. Identify the original source Tick from the half-open interval in Visit and re-evaluate Production automation and local routes with that Tick. Visit specified comp will be a reading-specific overwritten to the management output mute during storage. The candidate Region is not selected, and the normal Region mutes follow the original automation. The original region starts with one Tick point.

For example, with the sources [0,100) and [200,300] Visit, the Visit relative Tick 100 will be the source Tick 200. It does not take over the final state between the front zone and uses the source Tick 200 automation. When you select a different Comp in Visit specified, it is subject to the comp output that was mutated at the time of storage and does not require the Comp that was selected at the time of storage at the same time.

This list combines the classification of time storage and the effective mute and does not change the storage value. Indicate the fixed processing limit, asset declaration, location and pathway individually. The real signal, the core input is realized, the device runs later. Form IDs, schemes, and transition rules are ⁇ ined and confirmation cases are not executed.

<a id="有限visitのcore-track入力とproduction素材"></a>
### Limited Visit Core Track and Production Asset

Fixed 5.4.0 Core 5.4.0 performancePlan, VisitPart, Track.enabled, the integrated manual in the limited Visit and Production source types rules. Clear Part is prior to the default implementation of the Plan, and if Track.enabled is false, Score will not meet the input requirements. It distinguishes fixed, open, silent, and unspecified and does not predict the existence of Clip, Notes, and MIDI events that can be expressed even if fixed.

Production’s track channel is connected with a fully consistent trackId and Core Track does not report any compatible channel. For example, even if Core Track is disabled, it does not estimate that the independent Audio Region and asset of the same Production channel are disabled. The channel's Solo selection and master routes are returned as a policy of implementation on the core side and another item.

It is a reading-specific list and the storage values, identifiers, schemes or transition rules do not change. The validity of Clip/Note, real events on LimitedVisit, the external realisation and pronunciation of the open will be postponed. Confirmation is not performed.

<a id="固定visitのnoteゲートとmidi参照"></a>
### Fixed Visit Note Gate and MIDI

Fixed 5.4.0 Core 5.4.0 Track, Clip, Notes, MidiEvent and Integrated Manual Heritage Fixed Visit's pronunciation and cutting rules. SDK searches the sequential source area within the same Visit, including the specified Tick, and selects the pronunciation that adds a local location to the clip start within the area. The gate is to the end of the original end or the end of the series. The scope of Clip Choice is described.

For example, in Visit, which chooses [0,100], [100,200] and [300,400], the 90's pronunciation ends 350's Notes will be cut to 200 without re-pronouncing in 100, and 300 will not be re-pronounced. The MIDI reference for the specified Tick reports the absence of the valid gate of the Track. Conditional possibilities are not selected and the initial status of the external controller or the Tick event order is not generated. Form IDs, schemes and storage values have not changed. Confirmation is not performed.

<a id="core-midi-takecompの固定visit選択"></a>
### Core MIDI Take/Comp Fixed Visit Choice

Fixed 5.4.0 `schema/ostf-5.4.0.schema.json` The `midiTakeGroup51`、`midiComp51`、`takeVisitSelection51` and`docs/COMPLETE_MANUAL.md` The succession of Take/Comp §6 and §9.1 apply. In Fixed Track, you prefer a different choice of Plan/Visit that actually crosses the group. When missing, the option is used when saved, and the explicit null is the group's noise. For example, if Visit chooses B for Comp A when saved, it will view the realised Clip of B. Remove the candidate clip and keep the flag. The musical identity of output and comp maps requires separate verification. Forms, schemes and transition rules are not changed.

<a id="core-midi-compマップの区間と参照"></a>
### View the Core MIDI Comp map.

5.4.0 `schema/ostf-5.4.0.schema.json` The `midiCompRegion51` And inheritance of the Integrated Manual Take/Comp §5. In the fixed Track viewing, the positive half-open interval in the storage order checks whether the whole group is divided without a gap or weight. The source zone is included in the Take candidate clip, and the silence zone does not include a reference to Take or Clip. For example, in a group of [0,200] you can record [0,20] and [100,200] as noise for the candidate range [20,100). SDK implementation is operational unchecked. The form of storage and transfer rules do not change.

Hereditary Take/Comp §6 §7 and 5.4.0 schemes `takeNoteLink51` Based on,`noteLinks` The two ends are resolved by the output of the candidate of the same group and the target comp. Multiple and multiple one, and diagnoses the same group. The door of [80,100] is only connected to [100,200] and the door of [80,101) is crossed. It is valid and the probability of no-zero output note is targeted to the storage gate and determines before applying the Cut of Visit. The MIDI event, the no-sound limits of the vocal, and the overall consistency of the Comp’s production results will continue to be considered. The forms of storage and transition rules are ⁇ ined. Implementation is operational unchecked.

In the next project, the MIDI diagnosis of fixed Visit is saved and connected to the MIDI Bus and the channel, and it is separately recorded the initial state of the routes and external equipment.

<a id="固定visitでのclip-choice適用範囲"></a>
### Fixed Visit Clip Choice Application Range

Hered Core § 67, § 77 and 5.4.0 schemes. `clipChoices`、`clipChoiceGroup`、`clipCandidate` based on it. Clips belonging to a single group of current will be included in the selected candidate and will be viewed if valid during storage. Clear null excludes all members. Exclusive membership with Take Group is also checked.

Hered Core §77 states that one of the two groups referring to the same Clip chooses the Clip and the other does not set the synthesis of the case zero. The SDK reports the fixed Track related to the Clip and noncurrent groups that are shared by multiple groups as unresponsible. Maintain storage values, schemes and transition rules. Confirmation is not performed.

<a id="外部midi初期状態の照会方針案"></a>
### External MIDI Initial Status Policy

Fixed 5.4.0 `docs/COMPLETE_MANUAL.md` The rules on fixed Visit and the manual describe `examples/17-fixed-note-source-cut.ostf` Based on the interpretation. If the controller has not been returned in a sequential connection and the CC, Program and Band status that was needed before the cutting is not solved, it is clearly diagnosed. For example, the missed gap. `ctrl-omitted-gap` Not returned, it was recorded at the next entrance. `program-on-source-entry` Choose only once. The diagnosis of SDK returns apart from the events stored in the Tick and does not include any processing to complete the device settings or state. In the implementation of both SDKs, the CC, Program Change and Pitch Bend without reference on the active Clip notes that were prior to the start of the current series are listed as a basis for indicating the possibility of unresolved. In a series of connections, the entrance of the area is not updated. The canals are kept at zero. The need for the state of path dependency, the above writing at the entrance, and the real state of the opportunity are not determined. The judgment is limited to the SDK’s reading results and no changes to the scheme and transition rules. Implementation is operational unchecked.

<a id="外部midi診断の論理経路"></a>
### The logical pathway of external MIDI diagnosis

5.4.0 `schema/ostf-5.4.0.schema.json` The `midi`、`midiBus`、`trackMidi` And the inheritance of the Integrated Manual Core §82-84, §96 apply. The warning track bus reference ID and document resolution status. Keep the channel specified for the event and if the event designation is missed in a single channel Track, the track side will be valid. If the appointment is different, the solution will be retained. MultiChannel MPE does not predict a channel from missing. The form of storage and transition rules have not changed, the implementation has not been verified.

In the entrance event list, he inherited Core §86, §92 and 5.4.0 schemes. `controlChangeEvent`、`programChangeEvent`、`pitchBendEvent` Following the current line-up entrance note No reference on the target event, by Bus and Channel Groups `order` Check the key. The missing key is 1, and the missing of CC 0 and the explanation value 1 in Program Change collide with the same group. Reporting conflicts and unresolved routes individually. Unique-key represents the unity within the viewing objects. The wire order, including all events, and the determination of which equipment status was established at the entrance will be subject to the future. There are no changes in the form and transition rules, and implementation is not verified.

<a id="入口に明示されたmidi値"></a>
### MIDI values indicated on the entrance.

in the 5.4.0 schema `controlChangeEvent.value`、`programChangeEvent.program`、`pitchBendEvent.value14` Use the preservation value. For resolved Bus channels, share the event without reference notes in the entrance by each parameter and report the value written with the maximum order key. If the maximum key is multiple, the value will not be solved. For example, if only CC 7 is recorded, it does not supplement the initial value of CC 11. In the different parameters list, it reports the program Change storage number. The actual state of the equipment is subject to the future. The conservation form and transition rules are kept. Implementation is operational unchecked.

<a id="入口のbank-selectとprogram-change"></a>
### Bank Select and Program Change

Based on the Core §86, §92, the same entrance Tick, solved Bus, and channel each link the latest CC 0 and 32 with a minor order key than Program Change. If both of the top and bottom are clear. `explicit`If there is a lack. `missing-bank` to do it. If Program Change and banking are in the same order, if the latest same bank item is repeated in the same order, or if several Program Change are in the same order. `ambiguous-order` to do it. For example, CC 0 in order 1, CC 32 in order 2, and Program Change in order 3 are compatible. The CC after order 3 does not apply to that Program Change. Other Tick's bank value, ports, and equipment operations are not estimated. The form and transition rules are ⁇ ined, the implementation is operational unchecked.

<a id="core-midi-takecompのclip重複"></a>
### Core MIDI Take/Comp

Fixed 5.4.0 inheritance Take/Comp §3 §4 §6 apply. The candidate clips within the same Take on a fixed track, the output clips within the same Comp, and the Take Group within the same Track, each diagnoses the duplication of half-open intervals. The same track clip that does not belong to the group cannot cross the group range. For example [0,100] and [100,200] are only acceptable because they correspond. [0,100) and [99,200) are multiplied if the same Take, but other Take can be held as a candidate. The arrangement is only applicable to the check-in areas and the storage order, scheme and transition rules are ⁇ ined. Implementation is operational unchecked.

<a id="core-midi-take-groupのsectionアンカーと親take"></a>
### Core MIDI Take Group's Section Anker and Parents Take

Fixed 5.4.0 `midiTakeGroup51.sectionId`、`midiTake51.parentTakeId` and inheritance Take/Comp §3 §4. The assigned Section must be resolved in a document and the half-open interval of SourceTick must cross the group. For example, the group [80,120) crosses with Section [0,100), but it only corresponds with [120,200]. Parents Take solve in the same group and diagnoses their references to their parents and cycles through multiple Take. Changes are limited to the results of the check and the form of storage and the transition rules are ⁇ ined. Implementation is operational unchecked.

<a id="保存済みcore-midi-visit上書きの参照整合性"></a>
### Saveed Core MIDI Visit Reference Integrity

5.4.0 `takeVisitSelection51` It applies to Take/Comp § 9.1. For each list stored in a fixed Track group, check the duplication of the limited Plan/Visit group, the solution of the reference and Comp within the group, and the intersection between the actual source area during the viewing. For example, the Visit that chooses [0,100) and [200,300] does not cross the group [100,200] between them. Clear null is an effective no-sound indication. Other Visit records are also checked, but only the specified groups apply to the viewing results. The forms of storage and transition rules are ⁇ ined. Implementation is operational unchecked.

<a id="保存済みproduction-audio-visit上書きの参照整合性"></a>
### Production Audio Visit.

Fixed 5.4.0 `schema/ostf-production-session-0.7.schema.json` The `audioTakeGroup51`、`takeVisitSelection51` It applies to Take/Comp § 9.1. In Core MIDI and Production Audio, limit Plan/Visit, group unity, and the crossover test between real source areas are shared. Audio Comp ID is solved in the group. The other Visit lists include the subject of the test, and the sound slides reflect only the specified groups. For example, if the Visit that refer to a group [100,200] only chooses [0,100) and [200,300), it will be a crossover error. The form and transition rules are ⁇ ined, the implementation is operational not verified.

<a id="production-audio-take-groupのsectionアンカーと親take"></a>
### Production Audio Take Group's Section anchor and parent Take

Fixed 5.4.0 Production 0.7 `audioTakeGroup51.sectionId`、`audioTake51.parentTakeId` It applies to the successor Take/Comp §3 §4. Section anchor consensual solution and half-open interval crossings, parental references within the same group and cycle tests are shared with Core MIDI. For example, the Audio Take Group in [100,200] and the Section in [200,220] are not crossed. Not changing the audio assets or original and ⁇ ining the form and transition rules. Implementation is operational unchecked.

<a id="production-audio-comp編集マップの区間と参照"></a>
### Production Audio Comp Edit Map

Fixed 5.4.0 Production 0.7 `audioComp51`、`audioCompRegion51` and inheritance Take/Comp §5 and §6 follow. At the Audio Visit session, it is checked that a stored editing map, including non-selective Comp, divides the group in order without interruption, and that the source range is matched with the designated Take's candidate Region. The silence zone does not provide candidate references, and if the entire area is no sound, the output and transition will be empty. For example, the choice for [120,180) candidates [120,181) is out of scope. The form of storage and transition rules are ⁇ ined, the implementation is operational not verified.

<a id="production-audio-compトランジション窓"></a>
### Production Audio Comp Transition Window

Fixed 5.4.0 Production 0.7 `takeTransition51` and inherit Take/Comp §8. The transition window must strictly pack the connectivity points that switch to different candidates and fit into the range between the adjacent selection zones and the two candidates' saved source Tick range. The same candidate will be selected in the same period. Repeat the windows, untouched windows,`regions` in the `equalPower`and`customRendered` to diagnose it. For example, if you put Tick 150 at the start end of the window [150, 160], it will be an error. The original, schemes and transition rules are ⁇ ined. Implementation is operational unchecked.

<a id="production-audio-compの線形出力フェード"></a>
### Production Audio Comp Linear Output Feed

Fixed 5.4.0 Production 0.7 Regionfeed definition and inheritance Take/Comp §8 follow.`regions` In the output, the replications of the realised Region match one-on-one with the declared linear window and verify that the previous Region’s Feed Out and the subsequent Region’s Feed In match with the window manager. For example, in the window [140,160] the two sides are 20 Tick.`rendered` Not to apply the same test and not to reapply the stored feed. The form of storage and transition rules are ⁇ ined, the implementation is operational not verified.

<a id="production-audio-comp構成regionのフレーム範囲とフェード総長"></a>
### Production Audio Comp Composes the Frame Range of the Region and the Feed General

Fixed 5.4.0 Production 0.7 Region/audioSource is defined and inherited according to Take/Comp §8. All of the candidates and all of the candidates (`rendered` In addition to) the Save Tick range is within the group and the Feed total is within the Region and the positive Asset frame range is declared. `frameCount` Check what is inside. For example, for 48000 frame [47000,48000] is valid and [47000,48001) is outside the range. This is a declaration metadata check and does not involve any changes in audio decoding or storage values. Form and transition rules are kept. Implementation is operational unchecked.

<a id="production-audio-compクロップ位相の照会"></a>
### Production Audio Comp.

Hereditary Take/Comp §8 without transition `regions` The output will be matched if one candidate chooses.`fit` Compare the starting frame and rate in total proportion.`native` Compares the starting position by the accumulation of the source tempo and the end position by taking into account the asset extinction. For example, respond to [20,60] of the candidate who assigns 1000 frame to [0,100] `fit` The output starts by 200 and the length is 400. The difference is returned as a result of the diagnosis and does not consider all acceptable round unvalid.`rendered` The wave shape and the equivalent of output with multiple candidates are not determined. The conservation form and transition rules are ⁇ ined. Implementation is operational unchecked.

<a id="クロップのゲインと端数フレームの開示"></a>
### Clop's genes and end-number frame disclosure

Fixed 5.4.0 Production 0.7 Region `gainDb` Based on the Take/Comp §8, a single candidate can be identified in a crop compares the preserved genes with the position judgment. The ideal frame limit returns the molecules and divisions in a letter line if calculable. For instance, a 100 frame. [The 'fit' candidates assigned to 0.3 [1.2] will meet the 100/3 to 200/3 frame. The round method and render results adopted by the conservation side are outside of this view. The distribution of both languages in Windows delivered the same fixed and candidate version package to the CLI and confirmed the diagnosis location, ideal range, gene and feed consistency for the storage zone [33,67) . Diagnostic examples](../../examples/sdk/validator-diagnostics.ja.md#音声compの端数フレームを確認する)

<a id="クロップのregionローカルフェード包絡"></a>
### The Crop’s Region Local Feed Package

Fixed 5.4.0 Production 0.7 Regionfeed Rules and Heritage Take/Comp §8 follow. With the output to respond to a single candidate without transition, the original linear stretching lamp is fully included or completely excluded by SourceTick. Comparing the length of the lamp to be kept with the stored feed, and if only a few are included, it is ⁇  that it is unexpressionable in the feed that standards the region end. For example, if the [0,100] candidate’s feudine is 20 Tick, [0,40] can keep the lamp and [10,40] starts in the midway of the lamp. Gen and position are kept as a different item. The form of storage and transition rules have not changed, the implementation has not been verified.

<a id="production-audio-takeの区間所有"></a>
### Production Audio Take.

Fixed 5.4.0 Production 0.7 `audioTake51`、`audioTakeGroup51` It applies to the successor Take/Comp §3 §4. Diagnoses the repeated half-open intervals of the candidate within the same Take Region, the Audio Take Group within the same Channel, the unrelated Region within the same Channel and the group within the same Channel. The non-owned region is subject to the control of its ownership, even in mutant state. Candidates [100,130) and [130,160) are accepted as neighbors, and each other's Take candidate may be repeated. The storage order, schemes, and transition rules are ⁇ ined. Implementation is operational unchecked.

<a id="take-groupのlive選択と履歴"></a>
### Take Group's Live Choice and History

Fixed 5.4.0 Core Production 0.7 `takeLiveSelection51`、`takeLiveCandidate51`、`takeSelectionHistory51` and inheritance Take/Comp according to §9.2 and §12. The live policy candidate will refer to the current Comp of the same group without repeat. Weighted each weight is negative, and at least one is correct. History sequence increases rigorously with non-negative values in the secure number range and can keep a deleted Comp ID. Sharing the test on Core and Audio’s Limited Visit and Audio’s Live Visit. The choice of Limited Visit is based on the comp and visit written above. The form of storage and transition rules are ⁇ ined, the implementation is operational not verified.

<a id="take-groupの識別子所有者保存時選択"></a>
### Take Group’s ID, owner and time choice.

Fixed 5.4.0 inheritance Take/Comp according to §4 and §5. Take Group ID is unified within Core MIDI and Production Audio systems.`activeCompId` It refers to the same group's comp or explicit null. In the core visitor. `open` and `silent` The group belonging to the Track will also check the ID, owner and time selection. Production ⁇ ins the existing storage-time selection diagnosis and does not have any own channels or species. `track`and`audioTrack` Diagnosed other groups. For example, when the output is empty, the bus cannot be owned by the owner. Form and transition rules are kept. Implementation is operational unchecked.

<a id="core-take-group識別子のvalidator照会"></a>
### Core Take Group ID Validator

Fixed 5.4.0 inheritance Take/Comp §4 and §5 responds and provides Core's Take Group ID, Property Track, Group Comp ID, and Saving Time Comp references as a separate reference. The diagnosis returns the JSON Pointer in the input document. For example, if the comp is not solved when the second group is saved. `/takeGroups/1/activeCompId` to show. The same test is shared on the limited Visit list. Structural defects and exceeding the work limit are SDK errors, and the diagnosis empty line is limited to the results of this test range. The form and transition rules are kept. Implementation is operational unchecked.

<a id="production-audio保存時選択のパッケージvalidator"></a>
### Production Audio Saving Package Validator

Fixed 5.4.0 Production 0.7 and inherited Take/Comp §4–6 make it possible to obtain the diagnosis of storage time choices from both SDK package Validator. Property channels, storage time comp, candidate and output region reference existing diagnoses include the Manifest member pas and JSON Pointer of entrance documents. For example, the unresolved storage time of the first group. `/audioTakeGroups/0/activeCompId` to show. The absence of the production document clarifies and distinguishes structural errors from SDK errors and meaning diagnosis. The conservation form and transition rules are kept. Implementation is operational unchecked.

<a id="production-audioの保存済みvisit上書き診断"></a>
### Production Audio's Saved Visit On Writing Diagnosis

Fixed 5.4.0 `takeVisitSelection51` and inherited on the basis of Take/Comp §9.1. Both SDK packages Validator diagnoses the duplication of the stored list group, limited Plan/Visit unresolved, source selection fraud, non-cross with the group, and comp unresolved. For example, if Visit has set the range and Section list at the same time. `invalid-visit-source` Show the reference position on the Production side. Repeat the review and the area reference. If you exceed the work limit, the SDK error will be returned. The form and transition rules are ⁇ ined, the implementation is operational not verified.

<a id="live選択ポリシーと履歴のvalidator診断"></a>
### Live selection policy and history Validator diagnosis

Fixed 5.4.0 `takeLiveSelection51`、`takeLiveCandidate51`、`takeSelectionHistory51` In accordance with the succession Take/Comp §9.2.§12, Core Validator and Production Package Validator returns the current candidate, weight, and history order issues with input position. For example, if the second candidate has re-selected the same Comp. `liveSelection/candidates/1/compId` Repeat the report. The deleted comp ID in the history can be kept. Sharing the playlist and testing, Validator does not run real live choices. The form and transition rules are ⁇ ined, the implementation is operational not verified.

<a id="sectionアンカーと親takeのvalidator診断"></a>
### Section anchor and parent take Validator diagnosis

Under inherited 5.4.0 Take/Comp §§3–4, Core and Production validators report unresolved or ambiguous Section anchors, invalid or non-intersecting intervals, duplicate Take IDs and missing or cyclic parent Takes. Cycles are traversed in stored order. The JSON Pointer identifies the reference that closes the cycle. For A→B→A, starting at A, that reference belongs to B: `parentTakeId` to show. Production also returns the Manifest member pas. Reproduction and testing are shared, and form and transition rules are ⁇ ined. Implementation is operational unchecked.

<a id="take-groupと候補素材の区間validator診断"></a>
### Take Group and Candidate Asset Area Validator Diagnosis

Based on fixed 5.4.0 in heritage Take/Comp §3 and §4, the group area fraud, the same owner group repeat, the candidate repeat within the same Take, the lack of candidate reference and the group range outside, the group and the unherited asset repeat. Apply the same area testing in Core and Production. For example, the same Take [0,100) and [99,200) are duplicated, but [0,100) and [100,200) are admissible as neighbors. The candidate's problem is a reference item, and the replication of the unherited asset shows the asset's own JSON Pointer. Storage order, form and transition rules are ⁇ ined. Implementation is operational unchecked.

<a id="comp編集マップのvalidator診断"></a>
### Comp Editing Map Validator Diagnosis

Fixed 5.4.0 `midiCompRegion51`Production of 0.7 `audioCompRegion51` and inherit Take/Comp §5. The Validator of Core and Production reports the gap, duplication, and out of the range generated by the division of the storage order. In the source zone, limit the candidate to the specified Take and check whether the asset is in the area. The silence area is also diagnosed. For instance, the gap between [0,80) and [90,200] is between the latter zone. `/startTick` to show. The conservation form and transition rules are ⁇ ined. Implementation is operational unchecked.

<a id="comp実体化済み出力のvalidator診断"></a>
### Comp Factualized Output Validator Diagnosis

Fixed 5.4.0 inheritance Take/Comp according to §4 and §6. Both SDK's Core and Production Validator report Comp output deficiency, full audio Comp output or related information, output Region Clip's affiliation and range, control objects reuse, and storage flag contradictions. The MIDI output clip of the same comp is also checked. For example, a comp's empty output list with a source range is displayed in the JSON Pointer on that list. Reproduction of output permitted by audio transition shall be excluded from the subject of this interval duplication testing. The conservation form and transition rules are ⁇ ined. Implementation is operational unchecked.

<a id="core-midi-compのnoteリンクと無音のvalidator診断"></a>
### Core MIDI Comp's Note Link and No-Sound Validator Diagnosis

Fixed 5.4.0 `takeNoteLink51` and inheritance Take/Comp §6 and §7 follow. In Core Validator, the reference to both ends of the link to the candidate and output Notes collection, repeat the same group, report output Notes ID that collides with the candidate side with the input position. I accept one-to-one and multiple. Output Gate [80,101) is effective against no-sound [100,200] and has no pronunciation probability, returning the diagnosis to the Note position within the Output Clip. The end 100 is accepted as a neighbor. Form and transition rules are kept. Implementation is operational unchecked.

<a id="audio-compトランジションと出力フェードのvalidator診断"></a>
### Audio Comp transition and output feed validator diagnosis

Fixed 5.4.0 Production 0.7 `takeTransition51` And in accordance with Take/Comp §8, Audio Visit and Package Validator share windows, connectivity points, candidate range, output mode, replicated output and feed testing. Report the first failure in each Comp with the document pass and the target window or output reference JSON Pointer. If the audit is not ongoing due to fake editing maps or asset descriptions, it shows the location of the Comp. For example, if the window manager 20 has a storage feed 19 on the declaration window. `transition-fade-mismatch` I return it. Form and transition rules are kept. Implementation is operational unchecked.

<a id="audio-comp構成regionのメタデータ診断"></a>
### Audio Comp Composition Metadata Diagnosis in the Region

Fixed 5.4.0 Production 0.7 Region/audioSource and inherited Take/Comp §8 to test the candidate and output feed, total lead, reference asset, frame start position and length. The Validator package shows the problem first detected in the relevant field of the Region. If the asset declares your own frame number is false. `/assets/{index}/frameCount` Repeat the same report and repeat the same report. For example, the 60th Tick for the 20th Out of the 41st. `fadeOutTicks` Returning the general diagnosis. Testing uses metadata storage. The form and transition rules are ⁇ ined, the implementation is operational unchecked.

<a id="audio-compクロップ照合のvalidator診断"></a>
### Audio Comp Clop Validator Diagnosis

Fixed 5.4.0 inheritance Take/Comp §8 based limited crop fusion from both SDK packages Validator. One candidate responds to transition-free Region output, pointing, preserving genes, preserving feeds differences, and part feeds expressed unexpressible output connects to the JSON Pointer of the Region. The diagnosis includes the original result. For example, if the gene is varied from -3 dB to -2 dB, the output is `gainDb` to show. The point difference by the end-number frame does not determine the storage value to be disabled and returns the comparison result. Unresolved states are not ⁇  as differences and maintain the form and transition rules. Implementation is operational unchecked.

<a id="coreの保存済みvisit上書きvalidator診断"></a>
### Core Saved Visit Up Validator Diagnosis

Fixed 5.4.0 `takeVisitSelection51` and inherit Take/Comp §9.1 In the core single Validator, you will check the duplication of the above group, limited Plan and Visit references, the real source area and group crossings, and the reference to local Comp. Use the same reference/zone solution in Production Validator and playlist. If the plan cannot be resolved. `performancePlanId`If you cannot resolve Visit within the existing Plan `visitId` to show. The form and transition rules are kept. Implementation is operational unchecked.

<a id="core-clip-choiceのvalidator診断"></a>
### Core Clip Choice Validator Diagnosis

Fixed 5.4.0 `clipChoices`、`clipChoiceGroup`、`clipCandidate` And inheritance Core § 67, § 77, inheritance Take/Comp § 4. With an independent Core Validator, you will duplicate IDs, check the current candidates and lack of Clip references, unclear Clip IDs, and take Group’s ownership competitions. It is acceptable if different candidates within the same group share the clip. If different groups have referred to the same Clip, it shows the input position as the combination is uncertain. Stale unverified reference is kept. The forms of storage and transition rules are ⁇ ined. Implementation is operational unchecked.

<a id="clip-choice依存参照のvalidator診断"></a>
### Clip Choice Dependency Reference Validator Diagnosis

Fixed 5.4.0 `dependencies`、`ref`、`clipChoices` It is based on Code § 67. Both SDK dependency scope, description form,`type` and `id` Repeat the group. Current object dependency reports reference and multiple solutions to the group candidates for Section, Track, Clip, Note, MIDI Bus Event, Track Direction, Plan Visit, and Clip Choice. Unresolved type is distinguished from unresolved. Stale unverified keeps the description and does not require reference to exist. Diagnosis does not include the processing of returning the JSON Pointer input and estimating the brightness of dependency and changing the status. Implementation is operational unchecked.

<a id="clip-choiceのハーモニー歌詞依存参照"></a>
### Clip Choice's Harmony Lyrics

Fixed 5.4.0 `ref`、`harmony`、`timeline`、`lyrics` Based on the definition. With current dependency references, the code and scale, change of line and lyrics document, phrase, unit, alignment voice are resolved with a specified type of storage ID. for example `type:"lyricUnit"` and `lyrics.units` Refer to the ID and the same name lyrics phrase is not referred. Difference between missing, multi-solving, and unresponded types continues. The form of storage and transition rules are ⁇ ined, the implementation is operational unchecked.

<a id="clip-choiceの素材音源識別情報への依存参照"></a>
### Clip Choice’s asset, audio source and identification information dependence.

Fixed 5.4.0 Core `ref` The lists and storage points were combined, adding asset, Sound Slot, Drum Kit, contributors, credit, genre, mood, separate titles, Role Definition, Frase Library, generation, history, and Ensemble Interaction. In the independent Core Validator, all fixed schemes are dependent on current. `ref.type` It is used by a specified storage ID. for example `credit` and `song.credits`、`contributor` It is the route. `contributors` to see it. We do not make any estimates of the acquisition or brightness of the URI. Form and transition rules are kept. Implementation is operational unchecked.

<a id="固定visitでのclip-choice依存診断"></a>
### Fixed Visit Clip Choice Dependency Diagnosis

Core Validator and Fixed Visit 5.4.0 `dependencies`and`ref` Share the test. Clip Choice is the highest. `clipChoices` To belong to the whole, if there is a contradiction to its dependence, the candidate will report a fixed Track with a clip as unresponder. for example `current` When referring to an asset that does not exist dependency, return the location of the dependency reference and the gates or events of the Track related are not determined. Unrelated fixed track and independent Production Audio screens are ⁇ ined. The form of storage and transfer rules do not change. Implementation is operational unchecked.

<a id="独立coreの曲名限定編集m2"></a>
## Independent Core Song Name Limited Editing (M2)

Fixed 5.4.0 `schema/ostf-5.4.0.schema.json` The Independent Core. `/song/title` Just change it. If the original SHA-256 and the byte leader match the expectations at calling, it returns the byte line replaced only the corresponding JSON string tokens in the input. for example `extensions` The values, titles, other titles, and different fields of the same letter shall be kept as originally. If the same song name is specified, the original byte line will be returned. Without recording the original data, the form identifier and the transition rules are ⁇ ined. The implementation of both SDKs is operational unchecked.

<a id="独立core曲名編集のプレビュー"></a>
### Independent Korean song editing

In both SDKs, the same byte generation processing is used as the song name editing, returning the original and result SHA-256 and byte length, the post-changed string, and the modified JSON Pointer. If the song name is the same, both identifiers are equal and the list of changes will be empty. The preview does not change the original, and when applied, the original ID is re-connected. For example, if the original emptiness has only changed after the preview, the editing requirement `SDK.STALE_ARTIFACT` to be. The Schema Transition Rules are ⁇ ined. Implementation is operational unchecked.

<a id="ostfp曲名編集の影響プレビュー"></a>
### OSTFP Song Name Editing Impact Preview

Fixed 5.4.0 `docs/PACKAGE_AND_MIGRATION.md` Based on §1 and §2. The Manifest's Score Digest, the Native Document's Score Reference, the Manifest's Document Digest and the Fixed Reference to Production are listed with the Document Pass and JSON Pointer. The preview returns the package ID and the after-edit ID of the Score. Documents, including history, untransparent documents, and any Manifest metadata shall be placed on the subject of confirmation and shall not be replaced. Form and transition rules are kept. Implementation is operational unchecked.

<a id="最小ostfpの曲名限定出力"></a>
### Minimum OSTFP limitation.

Fixed 5.4.0 `docs/PACKAGE_AND_MIGRATION.md` Based on § 1. Three-member OSTFPs without related documents, asset, asset bonding and untransparent Manifest metadata are targeted and match the original package SHA-256 with the job manager. The Score. `/song/title` and the Manifest. `/score/sha256` Update the value tokens and keep the other document byts and the original score pass. The Independent Manifesto is ⁇ ined. The output is from the beginning. `mimetype`、`manifest.json`Score order uncompressed ZIP32 and record the CRC-32 and size of each member in both local header and central directory. The original title is returned to the same name. Form and transition rules are kept. Implementation is operational unchecked.

<a id="ローカル素材付きostfpの曲名限定出力"></a>
### Local asset with OSTFP song name limited output

Fixed 5.4.0 `docs/PACKAGE_AND_MIGRATION.md` I follow § 1 and § 3. No related documents and external assets, and no untransparent metadata in the Manifest, attach the original ID to the OSTFP and update the Score and Manifest Score Digest. The output is uncompressed with ZIP32, and the first. `mimetype`、`manifest.json`Following the score, local asset is stored in the Manifest list order with the same path and byte line. The asset is not available to the original information that should be solved by the external linking. The minimum limit of OSTFP dedicated API is ⁇ ined. The form and transition rules are ⁇ ined, the implementation is operational unchecked.

<a id="productionのみを持つostfpの曲名再結合"></a>
### The OSTFP song name with only Production is re-connected

Fixed 5.4.0 `docs/PACKAGE_AND_MIGRATION.md` In accordance with § 2, if the only relevant document is Production 0.7, it has updated the score of SHA-256 in Production. `/score/sha256` and the Manifest. `/score/sha256` Reflects and updated after Production SHA-256 Manifest `/documents/0/sha256` to reflect. Each document replaces only the target tokens and ⁇ ins local asset and bonding. Audio Model Render Information is Independent. `scoreSha256` Since there are fixed references and host extensions cannot confirm their meaning, these with Production are subject to the preview confirmation and refuse the change output. The form and transition rules are ⁇ ined, the implementation is operational unchecked.

The next project will explore the lineage of Score Production with Express and Portable DSP fixed, and the range that can be safely re-connected by change of turn name.

<a id="曲名編集時のネイティブ文書参照"></a>
### See the original document during the editing.

Fixed 5.4.0 `docs/PACKAGE_AND_MIGRATION.md` In accordance with §2 and the Scheme of Expression 1.0 and Portable DSP 1.0, in the explicit song name editing, the new SHA-256 of Score corresponds to each document. `/score/sha256` to reflect. Production’s new SHA-256 is the existing that Express and DSP keeps. `/productionSha256` Reflects and update the Manifest's each document digest for the last time. For example, even if the DSP is declared before Production in Manifest, a fixed reference for DSP indicates the Production byte line after update.

This implementation range applies to existing 5.4 packages and does not include scheme changes or version shifts. Inputs that may have other dependence, such as extensions, history, generated reports, alternative render or Audio Model, must be confirmed at the time of change. The implementation of both SDKs has not been verified. Preview and output share the same document update processing. The preview shows SHA-256 after the update of the member that each reference indicates, and if confirmation is required, the update after value is missed. If there are changes without confirmation, the preview will report the excess of the amount of output byts and the size, number of members and volume of displays in the same calculation method as storage processing.

<a id="coreの副題を置換する限定編集"></a>
### Restricted editing to replace the core subtitle.

5.4.0 schema/ostf-5.4.0.schema.json’s #/$defs/song/properties/subtitle defines the subtitles of the original word as any string of letters. If you want to replace the existing string, match the original SHA-256 with the byte length and update only the corresponding JSON string tokens. If the value is the same, the original will be returned. For example, if the subtitles are "Spring", they can be replaced by "First Spring". Preview requires SHA-256 after update from the same byte line of replacement processing. In the same case, the original ID is returned and the change point is empty. If you replace the existing subtitles with OSTFP, you can update the scores, co-packed documents and Manifest digest under the same limit as the song name editing, based on fixed 5.4.0 docs/PACKAGE_AND_MIGRATION.md §2. OSTFP’s subtitles preview also lists references and confirmation objects that are affected by the same procedure as the song name preview. Unconfirmed changes report the output capacity of the after-updated digest and uncompressed ZIP32. In the same case, the list of references and confirmations will be empty and the output capacity of ZIP32 will not be ⁇ . In Independent Core, the original is matched and if there is no subtitles, the members of the subtitles are inserted immediately after the value of the song name. If the subtitle exists, one of the cams next to that member will be removed by explicit deletion. The empty line also keeps as an effective subtitle. These operations maintain the definition of any string in 5.4.0. In Independent Core, it calculates the output identifier in the added and deletion preview and represents the absence of properties in null. The same processing is used to add and delete OSTFP's storage and update the reference to the same package document and Manifest from the post-modified Score. The addition and deletion preview of OSTFP also reports the subtitles and score identifiers, influenced references, confirmed objects, and if no confirmed objects are updated after the SHA-256 and ZIP32 output capacity. The subtitle and the absence of items in the empty line are distinguished. The existing schemes and versions are not changed. The implementation of both SDKs has not been verified.

<a id="liteからcoreへの展開"></a>
### A little to a core.

Following fixed 5.4.0 docs/OSTF_LITE.md §§3–8 and schema/ostf-lite-1.0.schema.json, the logical value of Lite 1.0.0 is deployed into the new Core 5.4.0 document. PPQ is 960. For example, if two bars in 3/4 are 5760 Tick and one-third quarter note is converted to 320 Tick. The null bar does not generate any code event. The original version, the standard and the generated ID are retained. The output event limit for SDK is the limit of implemented resources and no formate limit is added. Byte entries retain the original and refuse entries that JSON's duplicate key and time value are rounded and match 0.25 quarter note points. For example, the number 0.2500000000001 is not corrected to 0.25 during reading. BPM does not require this point. If you have explicitly requested the core byte output, I/O Apply each upper limit and ask for SHA-256 and byte long from the actual original byte line and output byte line. 5.4.0 docs/OSTF_LITE.md §§1·10 does not require JSON list consistency or common digest between the Syrian Riders. Follow the fixed 5.4.0 docs/OSTF_LITE.md §9 and request the shortest code pattern and standard timetable from the logical values of independent Core. After re-implementation, comparing the entire document except the properties order of the JSON object and refusing if information is lost due to differences such as ID, dismissal or sequence. Independent Core byte reversion returns the identity of the real byte line of input and output. Equivalent decimal tables (120.10 and 120.1 etc.) are accepted and the entries that change the decimal value by rounding to the floating minor points are refused. In structural refusal, the SDK collects up to 64 structural disconnections that can be independently determined and returns the cause and original JSON Pointer. If additional disconnections are detected, set the truncated. If you cannot create a re-planning candidate, you can't list all losses because you will refuse early. If the members needed to re-implement are not in the original, indicate the parent object. For example, if the note ID is changed, report /tracks/0/clips/0/notes/0/id. This diagnosis is different from the conversion report that lists total loss of 5.4.0 §10 and is limited to if the Manifest's song name corresponds to Score, on the basis of fixed 5.4.0 docs/OSTF_LITE.md §9 and does not have any document packaging, asset, binding metadata and extension. 5.4.0 does not have a default value for the required projectId, so SDK clearly matchs the ID that the calling side is determined to be used only for the rapper. OSTFP returns the original ID as a converter. The implementation of both SDKs has not been verified.

<a id="lite変換の実装レポート"></a>
### The implementation report of a small conversion.

Following fixed 5.4.0 docs/OSTF_LITE.md §10 and schema/ostf-lite-1.0.schema.json's ConversionReport, if rigorous deployment and reverse conversion succeeds, record the specified URI and real byte line SHA-256 byte length. The original JSON is application/json and the original OSTFP is application/vnd.ostf-project+zip. completed indicates the time when the output byte line was generated. I don’t have access to URI. The refusal report is not implemented.

According to fixed 5.4.0 docs/OSTF_LITE.md §10, strict reverse conversion structural refusal identifies the original result and detects the discrepancy in the default loss code. For example, the Manifest document is unsupported-companion and the changed note ID is identity-change. No input items are included in the refusal report, and the scope that can be checked is written in details. Analysis errors and failures in the resource limit are returned with traditional SDK errors.

In the strict reverse conversion to Lite, it gathers independent structural denials of the same archive Manifest and Score opened in the OSTFP test. The document pass and JSON Pointer of each item indicate the original. If the produced Lite candidate cannot pass the structural test, not use the candidate position as the original position and indicate the score route. Even if you cannot analyze the score, the reason for refusal of the Manifest already received remains.

The time signature, the length of the section, the starting position of the code, the gate of the note, etc. will be ⁇  at the core original location. For example, a note beyond Section refers to /tracks/0/clips/0/notes/0/duration and responds to timing-not-representable. 5.4.0 docs/OSTF_LITE.md §9 strict conversion conditions are ⁇ ined. Loss-acceptable conversion requires the clarification of the conversion policy and the list of losses in accordance with § 10 and is not implemented at this stage.

<a id="liteの限定的な損失許容変換"></a>
### Limited loss permissible conversion of Lite

As a initial SDK policy based on fixed 5.4.0 docs/OSTF_LITE.md §10, the calling party can only ignore the existing /song/subtitle and /song/description lines of independent core designated by the calling party. For example, if you specify only subtitles, if there is an explanation in the same Core, the strict consensus will fail because of the remaining explanation. Each item actually missed is recorded as information-loss, and the rest of the core is re-planned and compared completely. The original and project results identify each real work line. There is no change in the scheme.

Fixed 5.4.0 Core Song scheme languages are added to the clear indication of loss permission. It is intended for a series of non-lucky letters, and the air series is also permitted. Repeats ignoring large letters are denied. Loss are recorded as the whole item in /song/languages and the language of the lyrics document is retained. Since the genres and moods have a stable ID, the range of responsibility is extended after setting reference and ID loss treatment.

Both SDK's Lite byte deployment uses the same decimal return test as the reverse conversion. In addition to the time of 0.2500000000001, the BMM of 120100000000000001 is not rounded and accepted. This is the limitation of SDK’s numeric expression, and it does not add any changes to the 5.4.0 Lite scheme itself. Python output writes Unicode in UTF-8, and the single subgate keeps it as a JSON scape. The common output digest is not regulated.

In SDK’s common confirmation data, the number phrases are kept as a JSON string before conversion. The output limit is the same length as the real byte line generated by each SDK, and 1 byte is small. 5.4.0 does not require a specific JSON linearization, so it does not require output byte string consistency between languages. Verification data is not performed.

Lite’s local CLI calls for a fixed 5.4.0 conversion implementation. The report completed responds to the generation of byte columns, and the fail storage results are ⁇  by the CLI end result. The I/O URI is used to identify locals.

The fixed 5.4.0 Lite implementation profile deals with displays and reverse conversion responses separately. Common confirmation data deals with independent Core’s standard Lite output and the success and refusal reports that match real results. Examples of more than 64 rejection reasons are for the confirmation of the diagnostic maximum and do not show a complete list of losses. The data is not executed.

Minimum OSTFP deployment identifier, Manifest and Score document refusal, and explicit metadata dismissal add to the common confirmation data. If there is no such thing, it will be rejected. Verification data is not performed.

<a id="efficient-exchangeの在庫要求"></a>
### Efficient exchange requirements.

Follow the fixed 5.4.0 docs/EFFICIENT_EXCHANGE.md §§2·5 and schema/ostf-efficient-exchange-1.0.schema.json to check inventoryRequest entries. The missing of inventorySha256 indicates the demand for the latest freezed stock and requires the accurate stock stored at the time specified. The declared limits are a requirement to the party and do not indicate availability or authority. SDK keeps its original job and will deal with the requirements until the present stage.

Following the fixed 5.4.0 docs/EFFICIENT_EXCHANGE.md §§3–4, decoding the BoundInventory Base64 and matching the real byte line length SHA-256 and readable JSON value. Combined the Manifest Declaration and stock lists of file names and descriptions, as well as the length of the asset and the media type. The same file name conflict determination applies the existing rules of Unicode 15. The results of the current stage are the closing on the declaration and the possibility of actual members, the Manifest job line, and native dependence relationships will be examined in the future.

In accordance with fixed 5.4.0 docs/EFFICIENT_EXCHANGE.md §4, the members provided by a local real line of work shall be complied with the declaration of the workman SHA-256 . The Manifest then compares the JSON value. The Manifest Binding document pass, asset ID and key replications are also checked. Resource IDs and types and digests in the document will be treated in the following stages.

The local stock check in Efficient Exchange read the resource declaration of documents that can match the IDs in accordance with the existing OSTFP check rules. Each Manifest Binding distinguishes the non-compliance of documents, the false declaration, the type, ID and metadata disconnect, and the consistency of declarations. The consistency records the possibility of access to the asset byte line. All native dependency relationships are not implemented.

Following the fixed 5.4.0 docs/EFFICIENT_EXCHANGE.md §§2–5, keep the complete envelope of stock response and decoded stock original separately. Message IDs and respondents are treated for relative purposes, and the stock digest calculations only use the decoded original.

Following the fixed 5.4.0 docs/EFFICIENT_EXCHANGE.md §6, the blobRequest tests the half-open interval and the upper limit, actually recognizing the zero length only as the front of the empty blob. BlobChunk compares the corresponding requirements and the range/blob identificator and corresponds if there is an answer ID. Test the decoding length and SHA-256 and, if a single chank covers the whole, compare the total SHA-256 as well. The multi-chancks are not implemented.

In accordance with the fixed 5.4.0 docs/EFFICIENT_EXCHANGE.md §6, the local configuration of both SDKs does not depend on receipt order, and duplicate parts are tested for consistency and full range. Check the full range and then ensure output and match the entire SHA-256 . You can specify the maximum number of chancks and the total number of bytes. Here, the calls are addressed and the permanentization is not implemented.

Local range response in Efficient Exchange §6 corresponds to the full blob identifier supplied by the calling party and records the range byte, SHA-256 and response ID. Apply the upper limits to chank and response. No external access or transfer is allowed by the digest included in the request.

Following the fixed 5.4.0 docs/EFFICIENT_EXCHANGE.md §7, check the stock ID, selectivity ID, document pass, JSON Pointer, purpose, and any EntityRef of FragmentRequest. The empty Pointer represents the route. The examination of the requirements and the resolution of the value from the actual documents fixed on the stock are treated in a different stage.

Fixed 5.4.0 Efficient Exchange §7 Local Fragment Generation combines the stock ID and document byte and obtains the value of the specified JSON Pointer. If it cannot be obtained, record the reason for missing and do not cut the value in the way in accordance with the UDF-8 output maximum. If the list of dependence relations is requested, in this stage incomplete will be returned.

Fixed 5.4.0 Efficient Exchange §7, match the actual payload of Fragment response, stock and member digest, values or disadvantages. The dependency stated by the sender shall be treated as an unverified statement. In local generation, the owner does not specify the coer Track and Section to verify the consistency of the collection, location, and ID within a fixed document.

When receiving Fragment, you can compare the byte ID of the supplied fixed document and then compare the selected JSON value with the response value. When the documents are not provided, they will not be verified. If you select an individual resource declaration from the /resources series in Core and you can verify the response in the stock check, list the direct asset dependency. Continuous closing keeps incomplete because of unimplemented.

Fixed 5.4.0 Efficient Exchange §8 only copy and literal of the BlobRecipe. The copy coincides with the specified full input and its half-open interval, while the literal coincides with Base64, length, and SHA-256. The output is returned only if the total length of each segment and the final SHA-256 coincide. Recovery does not mean acceptance or acceptance of the proposal.

Fixed 5.4.0 Efficient Exchange §§3·8–9 keep the de-number byte lines of the proposed envelope and the boundproposal separate. Identifiers of the supplied stock, the kind of musical-snapshot, the score version and the project consistency are checked and if there is a result in the stock, the recipe output is matched. The coverage and scope of the document and asset changes will be examined by a separate project.

Fixed 5.4.0 Efficient Exchange §9 requires the declaration of changes to documents and assets to be in accordance with the standards and results. Add and remove the required routes range, authorization and protection of Pointer's text, standards and results SHA-256 and unchanged members' identification and descriptions. The scope of writing in the actual document and the linking changes to the Manifest will be examined in the following work.

Fixed 5.4.0 Efficient Exchange, in accordance with §9, the original document supplied replacement compares the JSON value with the protected value outside the permission range. Changes in the structure of the series require the permission of the entire series. When limited to individual elements, the identity of the change element is verified in the range that the one-willed stability ID coincides in the same position. The difference in Manifest bonding is in line with the corresponding document and asset change declaration. The meaning, authority, and application of the actual bonding are treated in a different stage.

The proposed pre-examination in Efficient Exchange §10 corresponds to the standard and results supplied and the actual members and reports the exact identifier that is missing. If all exists, match the original Manifest and apply the original binding test of the existing OSTFP readings and the scale test of the documents. The local-checks-passed is the result within the SDK and the host’s ready status and authorization assessments are made differently.

Fixed 5.4.0 Efficient Exchange §§8-10, the pre-examination results can restore members who are lacking in the stock from the recipe. Use the local completed copy source and do not reuse the recovery results within the same proposal as the following copy source. After restoration, the original input map is not changed and the result SHA-256 and existing native testing are applied.

In accordance with Fixed 5.4.0 Efficient Exchange §10, the host keeps transactions on a certified call source and service unit. The return of the same transaction, key and proposal ID returns the same status and refuses competing reuse. The local pre-examination is not ready until the host receives it. This interval is expressed as awaiting-host within the SDK and does not add to the communication status. If you reach the retention maximum, refuse to add and do not secretly destroy the terminated ID.

Fixed 5.4.0 Efficient Exchange §10, the statusRequest and discard are matched with trade ID and SHA-256 proposal. The processing of the request to download itself does not change the status. ProposalStatus extracts a preserved communication status and a single state number, and the internal awaiting-host does not convert. In the refusal state, the diagnosis code is specified for which the host responds to the reason.

Fixed 5.4.0 Efficient Exchange §10, ProposalStatus receives the transaction ID, SHA-256 proposal, state number, and diagnosis. The same status number of the same payload is treated as the same status, even if re-sended with another Embellop ID. Different states of the same number or new migrations from the terminated state are refused.

Fixed 5.4.0 Efficient Exchange §10 supports the retention requirements as an SDK internal storage format to deal with transaction checkpoints with version and host designated name space. Repeated transaction ID and key, unlawful identifier and status refuse at the time of recovery, and keep the end status. Recovered accepted transactions require re-examination and during that time do not retard the communication status. The choice of the storage atomicity and the latest record is the responsibility of the host.

In accordance with Fixed 5.4.0 Efficient Exchange §11, the reference host compares the fixed standards with the current musical-snapshot member ID, description and bonding. The difference in the packaging byte of Manifest and Mimetype, and the order of the declaration lists are excluded from comparison. After the host's authorization and dependence relationship confirmation, all results and receipt records in memory are updated in the same processing. The mediation of unknown consequences after permanentization and disability has not been implemented.

In accordance with Fixed 5.4.0 Efficient Exchange §11, commitResult responds to the original trading ID, proposal and key, and requires a fixed result digest if applied. If the result is not applied or unknown, the result is not diagnosed and the result is unknown. Communication receipt records do not mean reapplication of the proposal.

To support the recovery of Fixed 5.4.0 Efficient Exchange §11, local host checkpoints include current stock IDs, storage transactions and receipt records in the same storage data. In the recovery, the applied transactions and receipt records are matched and the last applied record and the current stock supplied. If there is no record of the specified key, the result will be returned as unknown. The prevention of the nuclearity of the storage and the return to the old checkpoints will be treated in the following stages.

Local joint checkpoints are stored atomially in a single SQLite record and replaced only if the previous storage version is consistent. If the storage response is unknown, re-read the current value and find it a new version and only when the proposed byte line and SHA-256 length match. Otherwise, it returns unknown and does not automatically return. The prevention of storage and external editing is the responsibility of the host.

<a id="ホストに渡す外部素材の状態"></a>
## External asset status to the host.

Fixed Manifest 1.4.0 `assets` and `externalAssets` This is considered as another declaration. Current local asset bonds are solved to the asset within ZIP. The host list returns any SHA-256 for external assets and URIs for combination as a declaration and does not receive URIs. External assets that are not obtained at the time of downloading. `onMissing: warn` Reported unresolved.`onMissing: fail` We refuse the packaging check. Unlimited resources in the document are reported as a different state, accompanied by the document pass and type. This is the draft of the border of the reader, and the structure and transition rules of the Manifest do not change.

The development SDK accepts host-authorized bytes by asset ID when reading a Manifest 2.0.0 edition. A match to the declared SHA-256 resolves the missing asset. Verified bytes stay outside ZIP members and internal bindings. Rendering with the asset requires its own validation. The manifest schema and fixed-edition reading contract remain in effect. [Adoption guide](../../docs/SDK_ADOPTION.md#open-a-project-with-authorized-external-bytes)


<a id="候補ostfpの保存済みaudio-compを選択する"></a>
## Choose the Save Audio Comp of the OSTFP candidate

The compatible SDK combines the original ZIP’s SHA-256 with the byte length and selects the existing Comp within the specified Audio Take Group. Null (None in Python) is an option. Update the activeCompId and the mute of each Comp Output Region in one storage. Record candidates, clear Visit designations, Scores, and assets are kept. The entrance of the same option returns the original ZIP. When you update, you update the Manifest Hash in Production and check the save options by re-download. Audio Model will check the binding and hash and keep the original description if there is no mutation change in any of the entrance and output regions that are subject to the stored Render. Changed Regions referring to save Render, Audio Model Extension, Host Extension, accompanying documents, and requiring reviews Manifest metadata requires a different written pathway. If the Render Participation Region changes, SDK returns the relevant input or output reference in Production with JSON Pointer.

In the Pre-Save Test, the same input ZIP and the same reference solution is written for the selectivity to return the entire reference position of the Save Render to refer to the Region where the mute changes. ZIP ID, Production Membership Pass, Existing Comp ID, and other documents and extensions are also returning the review flag. Tests do not replace packages or Render assets.

<a id="影響を受ける保存renderの明示的な退役"></a>
### Explained withdrawal of the Render to be affected

In the comp switch of the candidate OSTFP, you can identify and withdraw all the Render IDs found in the preservation pre-test and new history IDs. The output of each Render must be mutated after switching and must be removed from the default, explicit Visit, live selection, and mutation automation objects. Comp-controlled output is limited to the time when all output of the same Comp is disabled together and the output is not automated. Except the relevant Comp and Output Region from the current document, then select later so that the old output is unable to play. If the ID is deficient, repeated, or excessive, we refuse to save it.

The original ZIP candidate. `history/<履歴ID>.ostfp` Keep in full job and register as the existing project history of Manifest. Remove the specified Render record from the current Audio Model. In the same operation, select Comp, output Region mute and Manufacturing Manifest hash up to date, re-download and check. Asset, asset bonds, Edit Plan, and other Render are kept. Use the existing schemes. Return to the old edition and re-render are a different project.

Pre-Save Audio Take Group testing is automated to directly target the Take candidate or Comp output governed by the Region. `managed-region-automation` I return it. For example, if the first line indicates the controlled region, the production `/automation/0/target/audioRegionId` to show. It is possible to read and maintain the input ZIP, and the pre-examination and recording of the Comp choice will be refused until the diagnosis is terminated. The automation that is targeted by the channels shall be outside of this rule.

The fixed OSTFP 1.4.0/Core 5.4.0 Comp option can also be checked and saved with the same version of the input Reader. Update the selection and related mutes and re-calculate the Manifest hash in Production. The score byte, sound asset, and explanation Visit designations are ⁇ ined. If you have an Audio Model, check the editing back in a fixed version of Validator and refuse to save if diagnosed. If a mutation changes in the input and output of the Save Render, the existing reference diagnosis will be returned. Render retirement requires a different path.
