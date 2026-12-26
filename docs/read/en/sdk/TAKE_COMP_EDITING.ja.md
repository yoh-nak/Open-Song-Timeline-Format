<a id="反復ごとのテイク選択コンピング"></a>
# Take selection and comping by repeat

[![English](../../../images/nav/lang-en.svg)](TAKE_COMP_EDITING.ja.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/sdk/TAKE_COMP_EDITING.ja.md) [![Español](../../../images/nav/lang-es.svg)](../../es/sdk/TAKE_COMP_EDITING.ja.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/sdk/TAKE_COMP_EDITING.ja.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../sdk/TAKE_COMP_EDITING.ja.md)


OSTFP stores recordings in Audio Take Groups. Each Comp groups selected intervals and their Audio Regions. The Python, TypeScript and JavaScript SDKs can assign a saved Comp to one Visit in playback order.

| Operations | Specifying SDK | Reloading operation |
|---|---|---|
| Use a different Comp only for this repeat | `stage_ostfp_audio_visit_comp_selection` Comp ID in | Use that Comp on the selected Visit |
| This iteration only soundless | Python to the same API `None`, JavaScript `null` | Make the target group silence in the specified visit |
| Unspecified | `clear_ostfp_audio_visit_comp_selection` | Back to the default selection saved in the group |

TypeScript and JavaScript `stageOstfpAudioVisitCompSelection` and `clearOstfpAudioVisitCompSelection` Use:You will need the OSTFP identifier, Audio Take Group ID, Performance Plan ID, and Visit ID.Hold different iteration specifications, group defaults, Core scores, original audio material.Repetition of the same specification or unspecified Visit will return the original OSTFP.

```mermaid
flowchart LR
  A["Audio Take Groupと既定のComp"] --> B["対象のVisit"]
  B --> C["別のComp、無音、または指定の解除"]
  C --> D["変更後のVisitで使う素材を照合"]
  D --> E["ホストが候補を確認して保存・Undoを管理"]
  D --> F["不足素材を診断"]
  F --> G["正しい素材を結合し再検査"]
  G --> D
```

If you want to switch the Comp and return to the default time zone by canceling, check the combination of the materials necessary for the playback interval of the new time zone selected by the target.In short `SDK.UNRESOLVED_RESOURCE` return.If you can disable the original PCM WAV `bind_ostfp_production_wave` checks saved media information before binding and verifies the result against the new OSTFP identity.

Stability covers finite Visit selection under documented Production, Expression and Portable DSP conditions. Recording, building new Comps, editing boundaries, creating crossfades and external real-time DAW playback are separate tasks.

After building the TypeScript version, you can select and release Python and JavaScript for the same OSTFP, recover materials, save and reload, and compare Undo and 48 kHz reference PCM.

```sh
python -B tools/check_production_wave_binding.py node sdk/typescript/dist/index.js sdk/python/src
```

[Open API](API_REFERENCE.md#stage-or-clear-an-audio-take-group-selection-for-one-visit) · [Mature by Function](../../../../sdk/features/maturity.md#scope-audio-visit-comp-selection) · [Reproduction Test](../../../../tools/check_production_wave_binding.py)
