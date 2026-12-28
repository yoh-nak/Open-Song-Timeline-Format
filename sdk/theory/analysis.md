# Theory 0.25.0-rc.1

[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [C++17](#native) · [JavaScript](#js) · [Python](README.md#api)

Machine-assisted guide · 機械支援 · Traducción asistida · 机器辅助编写

<a id="en"></a>

[Audio triad evidence](audio.md#en)

[Scale review and reference selection](choice.md#en)

[Scale rules and comparison pitches](selection.md#en)

[Chord resolution and voicing preferences](preferences.md#en)

[Native pitch masks](register.md#native)

Stream large edits with visit_regions. Use Timeline::inspect for track badges and note colours. When two scales apply to a note, the selection is ambiguous. The two scales still receive independent fits. [C++17](#track)

[Plan scales across a song](planning.md#en)
## Review a chord and choose a scale

Use the C++ index when changing one part of an arrangement. All sounding parts determine three chord suggestions, including incomplete voicings. The selected part supplies its own fit. A held note contributes only its overlap with each region. Use JavaScript to compare scales against a melody and the next chord. Results stay separate from saved events.

<a id="ja"></a>

[音声からの三和音推定](audio.md#ja)

[スケールの確認と比較候補の選択](choice.md#ja)

[スケールの判定条件と比較試聴の音選び](selection.md#ja)

[コードの解釈と配置の採点](preferences.md#ja)

[構成音とテンションの集計](register.md#native)

長い編集範囲は visit_regions で順番に処理します。Timeline::inspect ではトラックの適合率と各音の色分けに使う情報を取得できます。同じ音に複数のスケールが適用される場合は候補を確定せず、各スケールの適合率を別々に集計します。 [C++17](#track)

[曲全体のスケール選択と空き区間への提案](planning.md#ja)
## 編集したパートとコード、スケールの関係を調べる

C++ の Index は、全パートで鳴っている音から構成音の省略も許してコードを3つ提案します。選択パートだけの適合率も確認できます。長く伸ばした音は各区間に重なった分だけ数えます。転調やセクションの境界で表示を分けても、コード全体の適合率を保持します。

JavaScript では、次のコードへの進行と旋律を考慮して24種類からスケールを提案します。たとえば G7 が Cm に解決する場合は G Phrygian dominant が最上位になります。キー未指定時の推定はセクション内で行い、スコアには書き込みません。競合する指定は自動選択せず、個別の適合率を確認できます。

この版で追加した C++ と JavaScript は直接呼び出す独立モジュールです。既存の Python と JSON Lines の候補数・判定方法は変わりません。ジャンル別の順位補正、曲全体への自動割り当て、編集の確定や取り消し、実際の DAW との統合は検証範囲外です。

<a id="es"></a>

[Estimación de tríadas en audio](audio.md#es)

[Revisión y selección de escalas de referencia](choice.md#es)

[Reglas de escalas y alturas de comparación](selection.md#es)

[Interpretación de acordes y puntuación de voces](preferences.md#es)

[Máscaras de notas](register.md#native)

Recorre ediciones extensas con visit_regions. Timeline::inspect permite colorear notas y mostrar el ajuste por pista. Si coinciden dos escalas, la selección es ambigua y cada una conserva su medida de ajuste. [C++17](#track)

[Planificar escalas para una canción](planning.md#es)
## Revisar un acorde y elegir una escala

El índice C++ propone tres acordes a partir del conjunto, incluso con voces incompletas. Mide por separado el ajuste de la pista elegida. Cada nota sostenida cuenta solo durante su solapamiento con el intervalo. JavaScript compara las escalas con la melodía y la resolución siguiente. Las sugerencias no modifican los eventos guardados.

<a id="zh"></a>

[音频三和弦估计](audio.md#zh)

[音阶复核与参照选择](choice.md#zh)

[音阶规则与对比试听选音](selection.md#zh)

[和弦解析与声部评分](preferences.md#zh)

[音级掩码](register.md#native)

用 visit_regions 逐段处理大范围编辑。Timeline::inspect 可用于音符着色和显示分轨匹配率。一个音符命中多个音阶时标为歧义，各音阶仍分别统计。 [C++17](#track)

[整曲音阶选择与空白区间提案](planning.md#zh)
## 检查和弦并选择音阶

C++ 索引根据所有声部给出三个候选和弦，允许缺音，另行计算所选音轨的符合率。延音只按各区间内的重叠时长计入。JavaScript 根据旋律和下一个和弦比较音阶。建议不会修改已保存的事件。

![Source tick windows · ソース tick の区間 · Ventanas en ticks · 源时间区间](windows.svg)

<a id="native"></a>
## C++17 · ostf::theory

Include [timeline.hpp](timeline.hpp) or the smaller [review.hpp](review.hpp). No GUI framework or binary dependency. Run [check.cpp](check.cpp) with assertions enabled. In a Visual Studio x64 developer shell use `cl /std:c++17 /utf-8 /EHsc /W4 /WX check.cpp` then `./check.exe`.

```cpp
#include "timeline.hpp"
#include <iostream>
int main() {
    using namespace ostf::theory;
    Index ensemble({{{0,480},60,0},{{0,480},64,1},{{0,480},67,1}});
    const Review r = ensemble.review({0,480},1);
    std::cout << r.best.at(0).label << " " << r.fit(bit(4)); // C 50
}
```

- `Index(vector<Note>).review(Span, int track=-1) → Review` uses half-open source ticks [start,end), MIDI 0–127 and nonnegative track indices. Supply eligible pitched gates only. Resolve disabled clips, fixed triggers and playback choices before indexing. Bass is the lowest MIDI number. No notes yields no matches. Ten shapes per root compete by covered weight fraction minus 0.13 per missing pitch, plus 0.08 times root fraction and 0.04 for root bass. Stable ties retain chromatic root and shape order. Scores may exceed one. `Review::fit(Mask) → int` gives percent on the selected track or −1 for absent evidence. Call it for current and incoming chord masks too.
- `regions(end, bar, affected, saved, incoming, crop) → vector<Span>` partitions changed ranges using fixed bar ticks in gaps, saved and imported chord edges and optional edit boundaries. Split meter changes at the host. `chord(root, intervals, bass=-1) → Chord` uses pitch classes 0–11 and semitone offsets. Preserve compound intervals (14 for a ninth). `role(pitch, Chord, Mask) → Role` distinguishes structural tones, extensions and potential sustained dissonances. `interval(pitch,root) → const char*` returns a relative degree.
- [functions.hpp](functions.hpp) exposes `functions(vector<Segment>) → Functions`. Supply ordered disjoint spans and distinct event IDs for each key change. Major/minor functions and phrases include applied dominants, tritone substitutions, plagal and deceptive motion and turnarounds. Gaps and new key events break links. Unknown harmony retains empty labels.
- `Timeline(end, chart, modes, sections, keys, songMask).analyze(track, gates, reference) → Analysis` splits a saved arrangement at authored boundaries. IDs are unique within lanes. Normalize explicit track scales to Scale entries targeting that track. Empty targets apply globally. Track, clip, note, section and chord targets use union semantics. Concurrent applicable scales yield ambiguous observations with separate region fits. An optional reference ID filters the active scale. The song mask supplies the fallback without a reference. Inspect local cells, chord-wide fits, clip groups, note roles and functions aligned to segments. Overlapping chords have no unique active chord.
- Invalid spans, IDs and pitches throw invalid_argument. Unsafe accumulated weights throw overflow_error. Excess review boundaries can throw length_error. Use a control thread. The library allocates and makes no audio callback timing guarantee.

<a id="js"></a>
## JavaScript · ES modules

Run [check.mjs](check.mjs) with `node check.mjs`. From this directory use `node --input-type=module` for this example.

```js
import {parseSymbol} from "./chart.mjs";
import {recommend, scaleNotes} from "./scales.mjs";
const current = parseSymbol("G7");
const first = recommend(current, {next:parseSymbol("Cm")})[0];
console.log(first.id, scaleNotes(first.mode, first.tonic, current).map(n=>n.name));
```

- [chart.mjs](chart.mjs) provides `parseSymbol(string) → chord` and `analyzeChart(score) → row[]`. Use a previously validated Core 6.0.0 object with non-overlapping chords. Explicit root and intervals take priority. Label input supports conventional triads, seventh chords, extensions, alterations, suspensions, omissions and slash notation. Slash bass does not change the harmonic root. Unsupported tokens, incomplete structures, Clip Choices, overlaps and excessive input raise errors. Maximum 4096 chords and two million melody intersections.
- Each row includes the source ID, ticks, melody classes, note count, candidates, adjacent motion and local hypotheses. The onset key controls the chord. Internal key changes are reported. Melody tracks, vocal lanes and eligible pitched melody notes contribute once per pitch class. No implicit key write, style preset or automatic scale assignment.
- [scales.mjs](scales.mjs) exports `scaleIds`, `scaleNotes(id,tonic,chord) → note[]`, `voiceLeading(chord,next) → move[]`, `recommend(chord,{next,key,melody,estimate,bluesTonic}) → candidate[]` and `chartContext(chords,onsets,sections,openingKey) → {estimates,bluesTonic}`. A chord carries a spelled root {step,alter} and integer semitone intervals. Use alteration −2…2. Supply only an adjacent next chord. Melody values are pitch classes. Missing and extra are absent essential and color offsets from the chord root. keyOutside and melOutside are absolute classes. Scores are relative ranks. Use mode for the underlying scale of a song_mode or blues_tonic candidate. Local estimates use at most four chords on each side within the active section. Three distinct roots are required. Only moderate estimates affect scores.
- Migration is additive. Existing Python and ostf.theory/1 requests retain their original vocabulary and ranking. The C++ and ES modules have separate entry points. Windows x64 checks cover MSVC 19.44, Node 24.19.0 and Python 3.12.16. No end-to-end DAW, live LLM, automatic assignment or platform-wide compatibility claim.

<a id="track"></a>
## C++17 · Track inspection · トラック別の適合率 · Ajuste por pista · 分轨匹配率

- [visit_regions(end, bar, affected, saved, incoming, crop, visitor) → bool](review.hpp) validates all spans before calling the visitor. Return true from the visitor to continue. A false result means cancellation. Explicit edges are sorted in memory. Bar ticks are produced on demand, including over long rests. Use a fixed bar length in source ticks. Split meter changes in the host. No change to saved music.
- Migration from 0.5.0-rc.2. The vector helper regions now enforces the 65,536 unique edge limit even for explicit events alone. Switch to visit_regions for larger inputs. Invalid spans throw invalid_argument. The bounded helper throws length_error on excess edges. Visitor exceptions propagate.
- [Timeline::layout(), sequence(), labels()](timeline.hpp) return const references to cells, segments and harmonic functions valid for the timeline lifetime. Use these to draw a chart before any track is selected.
- Timeline::inspect(track, gates, TrackOptions={}) → TrackReport returns analysis, bindings aligned to cells and an independent song fit. Each binding gives the half-open range of cell indices for its contiguous chord, the background selection and possible note or clip scopes. Timeline::resolve(binding, sourceNoteId, clipId) → Selection uses a binding from that timeline and report. Inspect id, ambiguous and song. A targeted note replaces the song fallback. Two matching timed scales conflict. No unique scale means an empty id.
- Use reference to isolate one scale ID or song_only to select the fallback. Unknown IDs and incompatible options throw invalid_argument. observations=false skips per-note rows. song_fit=false skips the independent fallback total. group_unclipped_by_chord groups gates without a clip by chord ID. Keep clip and chord ID namespaces disjoint in this mode. source_notes maps unique gate IDs to source note IDs for repeated events. inactive_notes and inactive_clips add target IDs for display without adding musical weight.
- Fit uses exact tick totals up to max_tick. Overflow raises overflow_error. WeightedFit::note(mask,pitch,duration) → WeightedFit and WeightedFit::percent() → int support wider display sums in double precision. Zero mask or nonpositive duration contributes nothing. Silence returns −1. Rounding follows nearbyint. Invalid floating totals throw invalid_argument. Rebuild C++ consumers after changing headers. No schema or transport change.
- [check.cpp](check.cpp) exercises 1,000 deterministic comparisons with a dense grid, cancellation, 100,000 intervals, scoped references and repeated notes. The [interval diagram](windows.svg) applies because all ranges still use half-open source ticks.

```cpp
#include "timeline.hpp"
#include <iostream>
int main() {
    using namespace ostf::theory;
    Timeline line(480, {}, {{{{0,480},"lead"},bit(0),{{Scope::track,"solo"}}}}, {}, {});
    auto report=line.inspect("solo",{{{0,360},"a","clip",60},{{360,480},"b","clip",61}});
    std::cout << report.analysis.cells.at(0).local.scale.percent() << "%\n"; // 75%
    visit_regions(480,240,{{0,480}},{},{},false,[](Span s) {
        std::cout << s.start << " " << s.end << "\n";
        return true;
    });
}
```
