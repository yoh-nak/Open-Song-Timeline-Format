<a id="入力検査と変換の境界ostf-60-開発草案"></a>
# Inspection and conversion limits in the 6.0 draft

[![English](../../../../images/nav/lang-en.svg)](INSPECTION_AND_CONVERSION.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/spec/6.0/INSPECTION_AND_CONVERSION.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/spec/6.0/INSPECTION_AND_CONVERSION.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/spec/6.0/INSPECTION_AND_CONVERSION.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../spec/6.0/INSPECTION_AND_CONVERSION.md)


<a id="d6-110--60採用"></a>
## D6-110 · 6.0 adoption

In the implementation that receives single Score and OSTFP at a common SDK entrance, keep the original bit and select the processed version based on the input declaration. Core 5.4.0 and 6.0.0, Manifest 1.4.0 and 2.0.0 do not require the original app or extensions to choose. The scope, limit and diagnosis for individual versions shall also apply when the version is specified and opened.[Comprehensive API.](../../sdk/API_REFERENCE.md)

5.4 of `docs/SDK_CONTRACT.md` 2–4 and 8–9 `docs/IMPLEMENTATION_PROFILES.md` § 3, § 7, § 9 distinguishes the original and analytical values, capacity and basis, conversion and loss. In M1, it allows you to identify what stage the result has been received from the same SDK client to Validator/Converter/DAW, from the only client to the same SDK.

| Processing | Meaning of the result. |
|---|---|
| The input test. | Returns the original and read scope. It shows the range according to the subject of the test, such as the core's song information, the physical structure of ZIP. Differentiate input limit, structural defects, and non-response forms by diagnosis. |
| Validator | Complete structure, reference and meaning testing. The package verification deals with physical ZIP, Manifest and real members' response, digest, and documentary references. If the necessary steps are not examined, the appropriate judgment shall be retained. |
| The original preservation. | Return the original full line. Hash and length correspond to the original bit line. |
| Converter | Input and output form and version, conversion direction, expressed items and similar, untransparent maintenance and loss. Really converted output gives new job identification. |

5.4 Structure, mandatory meaning and transition rules shall be ⁇ ined. Scheme changes by this rule, 6.0 format identificator, and the addition of native loss reports is zero at the moment. The future conversions will define the target direction rules individually and reuse if the default report for 5.4 Interchange or Lite can be applied.

The standards. `examples/02-expanded-song.ostf` For example, Core 5.4.0, the song name, PPQ, and`original` Save it in another file. The M1 source implemented this pathway and the OSTFP’s top local header testing in both languages. The limitations of the test are listed in the SDK API. This paragraph is the first example of M1. The current exam results.[The development progress.](../../docs/PROGRESS.md)to record it.

[SDK API](../../sdk/API_REFERENCE.md) · [Compatibility and Transition.](COMPATIBILITY_AND_MIGRATION.md)

<a id="54-audio-modelの検査範囲"></a>
## 5.4 Audio Model testing range

Fixed 5.4.0 COMPLETE_MANUAL §9 AUDIO-RENDER-01 requires all dependency pins. Additional Source Pins that match the known and digest are also accepted. §9.1 For the AUDIO-PLAY-01 delta, the range and channel sample line 1 to 1 correspondence is tested as indicated in the trial. For example, the layout matching that divides one original area into multiple output regions is ⁇  as unresponse. The original job storage and transfer treatment is as usual, and no scheme changes.

<a id="performance-visit全区間への拡張案"></a>
### Expansion of Performance Visit to all areas

The subject of the test is specified in a limited Visit and its half-open interval, and divided by a Tick where the start, end and storage options of the region change. Each part of the area matchs the target range and the choice of original and output. For example, if the output region is selected from Tick 240, the same conformity assessment does not apply to both sides of the range [0, 480]. If the change point is not determined, the test will be kept and the testable range will be returned. 5.4 AUDIO-PLAY-01 and stored format are standard. Both SDK's 6.0 testing also includes the shift points of Step Mutation Automation in the participating region. The number of areas and the number of boundary comparisons are limited by the calling side. The area testing error includes the Visit relative half-open interval, the starting point score tick, Render and Edit Plan ID. The output of the unresolved plan can be kept in the unselected Comp. The area where the output is selected on Visit does not meet the reproduction conditions. There is no change in hereditary data or scheme.

Select SaveComp and differentiate the StepMut of the normal region. In accordance with AUDIO-PLAY-01, if there is a mutter train in the participating region of the valid Render storage, it will report participant-mute-automation within the valid zone. For example, the diagnostic zone where the output is disabled with Tick 1 and remute with Tick 2 is [1, 2) . Unselected areas will continue the testing. It also ⁇ ins hereditary rules that refuse automation to the controlled region.
