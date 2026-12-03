# MusicXML notation and playback fixture

[English guide](../../../docs/guides/en/score.md#exchange-notation-control) · [日本語ガイド](../../../docs/guides/ja/score.md#exchange-notation-control) · [Guía en español](../../../docs/guides/es/score.md#exchange-notation-control) · [简体中文指南](../../../docs/guides/zh/score.md#exchange-notation-control)

[Two endings](two-endings.musicxml) is a three-measure MusicXML 4.0 score for flute and cello. [Expected results](expected.json) records the distinctions that an importer will need to preserve. Read it alongside the source score.

```mermaid
flowchart LR
    T["Dotted quarter = 90"] --> M["Notation mark: quarter, one dot, 90"]
    T --> Q["Calculated: 90 × 3/2 = 135"]
    S["MusicXML sound tempo = 135"] --> B["Core playback: 135 quarter-note BPM"]
    H["Flute wedge: first beat only"] --> N["Notation span: flute, staff 1, voice 1"]
    N --> A["Playback intensity pending a mapping"]
    R["Written measures: common bar, 1st ending, 2nd ending"] --> V["Core Visits: 1 → 2 → 1 → 3"]
```

| MusicXML input | OSTF mapping to verify |
| --- | --- |
| `metronome` and `sound tempo` | Preserve the displayed beat in `notation.marks[].tempo`. Use the explicit sound tempo in `timeline.tempoChanges[].bpm`. Quarter-note conversion is recorded separately. |
| Flute `wedge` start and stop | Preserve `notation.spans[]` with voice and staff anchors. The cello remains outside the scope. Leave the playback intensity unresolved until a mapping supplies endpoints and a target. |
| `repeat` and numbered `ending` | Preserve written barlines in `notation.navigation[]`, including the open second bracket. Use `performancePlans[].visits[]` for the unfolded order, keeping each Visit's source position. |

The checker also runs two in-memory variants. All three preserve the printed dotted quarter = 90, which converts to 135 quarter-note BPM. The proposed mapping uses a positive explicit `sound tempo` when present and the printed tempo conversion otherwise.

| MusicXML playback instruction | Selected quarter-note BPM | First measure at 2/4 |
| --- | ---: | ---: |
| `sound tempo="135"` | 135 | 8/9 s |
| `sound tempo="108"` | 108 | 10/9 s |
| No `sound` element | 135 | 8/9 s |

Run after installing the repository's Python SDK.

```sh
python examples/sdk/musicxml-playback/check.py
```

The check reads this fixture's XML and compares it with the authored expectations. It also reads representative note gates from a small Core plan constructed from the expected Visits. The check is limited to this score. General import, export, and playback rendering remain future work. [W3C MusicXML 4.0 reference](https://www.w3.org/2021/06/musicxml40/musicxml-reference/)
