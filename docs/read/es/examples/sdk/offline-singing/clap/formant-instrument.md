# FormantInstrument · C++17

[![English](../../../../../../images/nav/lang-en.svg)](../../../../../en/examples/sdk/offline-singing/clap/formant-instrument.md) [![日本語](../../../../../../images/nav/lang-ja.svg)](../../../../../ja/examples/sdk/offline-singing/clap/formant-instrument.md) [![Español](../../../../../../images/nav/lang-es.svg)](formant-instrument.md) [![简体中文](../../../../../../images/nav/lang-zh.svg)](../../../../../zh/examples/sdk/offline-singing/clap/formant-instrument.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../../examples/sdk/offline-singing/clap/formant-instrument.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh)

Machine-assisted translations · 機械翻訳支援あり · Traducción asistida · 机器辅助翻译

[FormantInstrument](../../../../../../../examples/sdk/offline-singing/clap/formant_instrument.hpp) · [VocalPlayer](../../../../../../../examples/sdk/offline-singing/clap/vocal_player.hpp) · [MIDI test](../../../../../../../examples/sdk/offline-singing/clap/check_formant_instrument.cpp) · [Spectrum test](../../../../../../../examples/sdk/offline-singing/clap/check_formant_spectrum.py)

```cpp
#include "formant_instrument.hpp"
using namespace ostf_example;

// Control thread. Keep the bank alive while any player borrows its tables.
FormantBank bank{"demo","1","vowels","1",{
    {"a",{770,1230,2650}}, {"i",{300,2250,3050}}, {"u",{330,860,2300}},
    {"e",{490,1960,2800}}, {"o",{500,940,2490}}
},.94,1.23};
auto instrument = FormantInstrument::prepare(bank);
VocalPlayer player;

// Once before playback, then process the attack, subsequent blocks and release.
bool example(float* out) {
    if (!player.reset(48000)) return false;
    VocalEvent e{};
    using Result = FormantInstrument::Result;
    if (instrument->midi(e,17,0x90,69,100,"a") != Result::ok) return false;
    if (!player.process(out,257,&e,1)) return false;
    if (!player.process(out+257,4800,nullptr,0)) return false;
    if (instrument->midi(e,0,0x80,69,0) != Result::ok) return false;
    return player.process(out+5057,2400,&e,1); // 7457 floats total
}
```

```text
prepare(const FormantBank&) → std::unique_ptr<FormantInstrument>
bank() const noexcept → const FormantBank&
midi(VocalEvent& out, unsigned offset, unsigned status, unsigned a, unsigned b,
     std::string_view ipa={}, float bendRange=2) const noexcept → Result
Result = ok / invalidMidi / unsupportedPhone / keyOutsideBank
VocalPlayer::process(float* out, unsigned frames, const VocalEvent*, size_t count) → bool

host bank → 48 kHz s16 tables → MIDI on ───── loop ───── off → release
                                 pitch bend · CC11 · CC64     mono float
```

| Parameter | Range |
|---|---|
| singer, singerVersion, bank, bankVersion | [A-Za-z0-9][A-Za-z0-9._-]{0,95} |
| IPA | a i u e o + optional ɯ ɑ y ɛ |
| F1, F2, F3 (Hz) | 180–1100, 550–3300, 1600–4500 · Δ ≥ 100 |
| scale, slope | 0.8–1.2, 0.8–1.5 |
| key, bendRange | 36–96, 0–24 semitones |
| host Hz / tested block frames | 44100, 48000, 96000 / 1, 257, 512 |

### [VocalPhrase](../../../../../../../examples/sdk/offline-singing/clap/vocal_phrase.hpp) · a → ɴ → da · ɴ

```cpp
#include "vocal_phrase.hpp"
// 48 kHz, control thread. Keep instrument alive through playback.
bool prepareNasal(VocalPhrase& phrase) {
    VocalEvent n{};
    if (instrument->midi(n,0,0x90,71,100,"\xc9\xb4") != FormantInstrument::Result::ok)
        return false;
    n.noteId=2;
    VocalSyllable note{n,0,9600,24000};
    return phrase.prepare(48000,&note,1);
}
```

```text
host ms   0        200       460  500       700    800    900
          [ a      [ ɴ       [ d  [ a       )      [ ɴ    )
```

### [FormantSyllable](../../../../../../../examples/sdk/offline-singing/clap/formant_syllable.hpp) · [VocalPhrase](../../../../../../../examples/sdk/offline-singing/clap/vocal_phrase.hpp)

```cpp
#include "formant_syllable.hpp"
#include "vocal_phrase.hpp"
// Control thread. Keep syllable alive until playback and seeking finish.
auto ma = FormantSyllable::prepare(*instrument, 69, "m", "a", 2880, 17);
auto ni = FormantSyllable::prepare(*instrument, 69, "n", "i", 2880, 17);
auto da = FormantSyllable::prepare(*instrument, 69, "d", "a", 2880, 17);
auto syllable = FormantSyllable::prepare(*instrument, 69, "s", "a", 2880, 17);
VocalSyllable note{{0,1,VocalAction::on,69,.8f,syllable->sample(),0,1},
                   syllable->vowelFrame(),4800,24000};
VocalPhrase phrase;
bool ready = phrase.prepare(48000,&note,1);
auto firstHostFrame = phrase.frame();
// Audio thread at firstHostFrame, once ready:
// phrase.render(out, frames);
```

```text
FormantSyllable::prepare(const FormantInstrument& bank, unsigned key,
  std::string_view consonant, std::string_view vowel, unsigned frames,
  uint32_t seed) → std::unique_ptr<FormantSyllable>
vowelFrame() const noexcept → unsigned
sample() const noexcept → VocalSample

IPA      s h ɕ ç ɸ    p t k    t͡s t͡ɕ    m n l ɾ b d ɡ
48 kHz   [voiced or unvoiced onset        ) [vowel → sustain loop → release]
source   0                                 2880
host     planned attack                    4800                  24000 off
```

### FormantSyllable::linkNasal · ん → ka

```cpp
// Worker. Pass ka prepared for "k", "a". Pin ka and instrument until reset.
bool prepareLink(VocalPhrase& phrase, const FormantSyllable& ka) {
    VocalEvent n{};
    if (instrument->midi(n,0,0x90,69,100,"\xc9\xb4") != FormantInstrument::Result::ok)
        return false;
    n.noteId=1;
    VocalSyllable notes[]={{n,0,0,24000},
        {{0,1,VocalAction::on,69,1,ka.sample(),0,2},ka.vowelFrame(),24000,36000}};
    return ka.linkNasal(*instrument,"\xe3\x82\x93",notes[0],notes[1],48000)
        && phrase.prepare(48000,notes,2);
}
```

```text
bool linkNasal(const FormantInstrument& bank, std::string_view reading,
               VocalSyllable& left, const VocalSyllable& next, unsigned hz,
               const VocalBendPoint* bends=nullptr, std::size_t count=0) const noexcept
48 kHz · 1920 pickup frames · no bend
ms   0                380              460     500
     [ neutral ɴ      [ ɴ → velar      [ k     [ a
```

### prepareNasalTies · ɴ → ɴ → ka

```cpp
// Worker. Keep the bank and prepared ka alive through render and seek.
bool prepareTies(VocalPhrase& lane, const FormantSyllable& ka) {
    VocalEvent a{},b{};
    using R=FormantInstrument::Result;
    if (instrument->midi(a,0,0x90,69,100,"\xc9\xb4")!=R::ok ||
        instrument->midi(b,0,0x90,72,100,"\xc9\xb4")!=R::ok) return false;
    a.noteId=1;
    b.noteId=2;
    VocalSyllable notes[]={{a,0,0,12000},{b,0,12000,24000},
        {{0,1,VocalAction::on,69,1,ka.sample(),0,3},ka.vowelFrame(),24000,36000}};
    NasalRun run{0,2,"\xe3\x82\x93",&ka,true}; // useKeyTables
    return prepareNasalTies(lane,48000,*instrument,{notes,3},&run,1);
}
```

```text
bool prepareNasalTies(VocalPhrase& phrase, unsigned hz, const FormantInstrument& bank,
                      const VocalPart& part, const NasalRun* runs, std::size_t count)
bool VocalPhrase::prepareWithPitchOffsets(unsigned hz, const VocalSyllable* notes,
    std::size_t count, const VocalBendPoint* bends, std::size_t changes,
    const VocalBendPoint* shifts, std::size_t shiftCount)
VocalBendPoint = absolute host frame, held semitones · last point wins
≤ 1024 notes · ≤ 2048 merged pitch points · ≤ 60 s
ms      0              250             380         460     500
        [ ɴ MIDI 69    → 72            → velar     [ k     [ a
table     69             72                          69
```

### [prepareLyric](../../../../../../../examples/sdk/offline-singing/clap/formant_lyric.hpp) · か → k a

```cpp
#include "formant_lyric.hpp"
// Worker. Keep instrument and the returned PreparedLyric through render and seek.
// Start rendering at lane.frame(), after pitch correction and rounding.
PreparedLyric prepareKana(VocalPhrase& lane) {
    FormantLyric input{"display","\xe3\x81\x8b","ja"}; // pronunciation = か
    auto lyric=prepareLyric(*instrument,input,1,69,100,std::nullopt,17,12000);
    if (lyric.issue!=LyricIssue::none) return lyric;
    lyric.on.noteId=1;
    VocalSyllable note{lyric.on,lyric.vowelFrame,4800,16800};
    if (!lane.prepare(48000,&note,1)) throw std::invalid_argument("pickup");
    return lyric;
}
```

```text
PreparedLyric prepareLyric(const FormantInstrument& bank, FormantLyric input,
    unsigned channel, unsigned key, unsigned velocity, std::optional<unsigned> onsetFrames,
    std::uint32_t seed, unsigned gateFrames=0)
FormantLyric = text, pronunciation?, language, alphabet, symbols[]
PreparedLyric = input, source, onset, nucleus, issue, on, cv, vowelFrame
LyricIssue = none / unsupportedAlphabet / unsupportedLanguage / unsupportedReading /
             invalidSequence / unsupportedOnset / unsupportedNucleus / missingBankPhone /
             invalidTiming / invalidNote
channel 1–16 · key 36–96 · velocity 1–127
48 kHz source   3360 frames → host pickup 3359 frames (MIDI 69)
48 kHz host     1441                 4800                       16800
                [ k (3359 frames)    [ a                        ) release
```

### [FormantPhrase](../../../../../../../examples/sdk/offline-singing/clap/formant_phrase.hpp) · かん → k a ɴ

```cpp
#include "formant_phrase.hpp"
// Worker. The lane retains the bank and generated PCM after return.
PhraseDiagnostic prepareHost(FormantPhrase& lane) {
    std::shared_ptr<const FormantInstrument> voice=FormantInstrument::prepare(bank);
    std::vector<FormantNote> notes={{10,69,100,4800,16800},{11,69,100,16800,28800}};
    return lane.prepareKana(voice,48000,1,notes,"\xe3\x81\x8b\xe3\x82\x93");
}

// Worker. Two notes share one reading, then one explicit IPA syllable.
PhraseDiagnostic prepareAligned(FormantPhrase& lane) {
    std::shared_ptr<const FormantInstrument> voice=FormantInstrument::prepare(bank);
    std::vector<FormantUnit> units={{"B",{"ma",{},"es","ipa",{"m","a"}}},
                                    {"A",{"display","\xe3\x81\x8b","ja"}}};
    std::vector<FormantNote> notes={{10,69,100,4800,16800,"A",1920,11},
                                    {11,72,100,16800,28800,"A"},
                                    {12,69,100,28800,40800,"B"}};
    return lane.prepare(voice,48000,1,notes,units);
}
```

```text
FormantNote = id, key, velocity, target, off, unitId?, onsetFrames?, seed
FormantUnit = id, FormantLyric
PhraseDiagnostic FormantPhrase::prepare(shared_ptr<const FormantInstrument> bank,
    unsigned hz, unsigned channel, const vector<FormantNote>& notes,
    const vector<FormantUnit>& units, const vector<VocalBendPoint>& bends={})
PhraseDiagnostic FormantPhrase::prepareKana(..., const vector<FormantNote>& notes,
    string_view kana, const vector<VocalBendPoint>& bends={})
PhraseDiagnostic = issue, noteId (-1 if unavailable), unitId, lyricIssue, phone
issue = none / invalidPart / invalidUnit / invalidNote / binding / lyric / pickup / articulation / plan
uint64_t frame() const noexcept
bool seek(uint64_t frame) noexcept
bool render(float* dst, unsigned frames) noexcept
host frame      4800          16800           28800          40800
unit             A ─────────────────────────── B ─────────────)
note             10             11             12
phones       k → a              a          m → a
```

### [FormantEnsemble](../../../../../../../examples/sdk/offline-singing/clap/formant_ensemble.hpp) · 2 × mono

```cpp
#include "formant_ensemble.hpp"
// Worker. The host supplies two prepared banks and one absolute frame clock.
EnsembleDiagnostic prepareDuo(FormantEnsemble& duo,
        std::shared_ptr<const FormantInstrument> high,
        std::shared_ptr<const FormantInstrument> low) {
    FormantStem lead{"lead",high,1,{{1,69,100,4800,16800},{2,71,100,16800,28800}},
                     std::string("\xe3\x81\x8b\xe3\x82\x93")}; // かん
    FormantStem chorus{"chorus",low,1,{{1,57,90,16800,28800,"A",1920,3}},
                       std::vector<FormantUnit>{{"A",{"ma",{},"es","ipa",{"m","a"}}}}};
    return duo.prepare(48000,{lead,chorus});
}

// Audio thread, 2 planes of 257 floats. Check prepareDuo(...).ok() first.
bool playDuo(FormantEnsemble& duo,float* output) {
    return duo.stems()==2 && duo.render(output,514,257,257);
}
```

```text
FormantStem = id, bank, channel, notes, lyrics (vector<FormantUnit> or string), bends
EnsembleDiagnostic FormantEnsemble::prepare(unsigned hz, const vector<FormantStem>& stems)
EnsembleDiagnostic = issue, stemId, detail (PhraseDiagnostic)
issue = none / invalidCount / invalidId / duplicateId / phrase / span
size_t stems() const noexcept
string_view stemId(size_t i) const noexcept
const FormantBank* bank(size_t i) const noexcept
uint64_t startFrame() const noexcept
uint64_t frame() const noexcept
bool seek(uint64_t target)
bool render(float* dst, size_t capacity, size_t stride, unsigned frames) noexcept
bool renderRange(uint64_t first, float* dst, size_t capacity, size_t stride, unsigned frames) const

48 kHz        first      4800             16800             28800
lead          [ k       [ a              [ ɴ               ) release
chorus        ······················[ m  [ a               ) release
output[i * stride + j] = stem i at frame first + j, 0 ≤ j < frames
```

### [FormantHandoff](../../../../../../../examples/sdk/offline-singing/clap/formant_handoff.hpp) · 2 × mono

```cpp
#include "formant_handoff.hpp"
// Minimal sequential harness. In a plug-in split worker and callback as marked.
bool switchChorus() {
    using Engine=std::shared_ptr<const FormantInstrument>;
    Engine high=FormantInstrument::prepare(bank);
    auto alt=bank;
    alt.singer="alternate";
    alt.scale=1.09;
    Engine low=FormantInstrument::prepare(alt);
    FormantEnsemble initial,next;
    if (!prepareDuo(initial,high,high).ok() || !prepareDuo(next,high,low).ok()) return false;
    FormantHandoff stream(std::move(initial));
    if (stream.publish(std::move(next),1,20000)!=FormantHandoff::Queue::accepted) return false;
    float planes[514];
    // Audio thread, consecutive host blocks. Route planes to the two outputs.
    while (stream.frame()<20240) {
        const auto first=stream.frame();
        if (first<=20120 && 20120<first+257) {
            const FormantHandoff::Expression cc{unsigned(20120-first),1,64/127.f};
            if (!stream.renderWithExpression(planes,514,257,257,&cc,1)) return false;
        } else if (!stream.render(planes,514,257,257)) return false;
    }
    // Worker, after callback acknowledgement. Stop both threads before destruction.
    return stream.collect()==FormantHandoff::Phase::applied;
}
```

```text
Expression { unsigned offset, plane; float gain; }
bool renderWithExpression(float* dst, size_t capacity, size_t stride, unsigned frames,
                          const Expression* events, size_t size) noexcept
48 kHz      20000       20120       20240   20264
singer      |← 5 ms crossfade ─────→|
plane 1                 |← 3 ms to 64/127 ─→|
FormantHandoff(FormantEnsemble&& initial)     throws invalid_argument if empty
Queue publish(FormantEnsemble&& next, uint64_t version, uint64_t first)
Queue = accepted / busy / stale / layout / unreachable
bool cancel() noexcept
Phase collect() noexcept
Phase status() const noexcept
Phase = idle / queued / cancelling / fading / applied / cancelled / late
uint64_t frame() const noexcept
bool render(float* dst, size_t capacity, size_t stride, unsigned frames) noexcept
unsigned FormantEnsemble::sampleRate() const noexcept

48 kHz     frame 20000          20239  20240
lead       ───── identical samples ─────────────
chorus     A    [ A → B · 240 frames ] B ──────
```

### [FormantTransport](../../../../../../../examples/sdk/offline-singing/clap/formant_transport.hpp) · seek / loop

```cpp
#include "formant_transport.hpp"
// A sequential harness for two threads. Both ensembles use prepareDuo above.
bool loopDuo() {
    using T=FormantTransport;
    std::shared_ptr<const FormantInstrument> high=FormantInstrument::prepare(bank);
    auto alt=bank;
    alt.singer="low";
    alt.scale=1.09;
    std::shared_ptr<const FormantInstrument> low=FormantInstrument::prepare(alt);
    FormantEnsemble first,next;
    if (!prepareDuo(first,high,high).ok() || !prepareDuo(next,high,low).ok()) return false;
    T stream(std::move(first)); // run 1
    if (stream.publishWithLevels(std::move(next),2,23900,T::Loop{16000,24000},{1,0})!=T::Queue::accepted)
        return false;
    // Callback. Use the host's requested run and frame. Silence on failure.
    float planes[514]{};
    const T::Expression open{80,1,1.f}; // 144 frames at 48 kHz, across wrap
    if (!stream.renderAtWithExpression(2,23900,planes,514,257,257,&open,1)) return false;
    if (stream.frame()!=16157) return false;
    // Worker: change the second singer on the next visit to 23900.
    if (stream.collect()!=T::Result::applied) return false;
    FormantEnsemble replacement;
    if (!prepareDuo(replacement,high,high).ok()) return false;
    if (stream.publishSwitch(std::move(replacement),3,23900)!=T::Queue::accepted) return false;
    // Callback: keep run 2 up to the exact switch, splitting the last block.
    while (stream.frame()<23900) {
        const auto n=std::min(257u,unsigned(23900-stream.frame()));
        if (!stream.renderAt(2,stream.frame(),planes,514,257,n)) return false;
    }
    const T::Expression soften{90,1,.5f};
    if (!stream.renderAtWithExpression(3,23900,planes,514,257,257,&soften,1)) return false;
    if (stream.frame()!=16157) return false;
    // Worker. Reclaim the previous bank after the consumer has switched.
    return stream.collect()==T::Result::applied;
}
```

```text
FormantTransport(FormantEnsemble&& initial)    throws invalid_argument if empty
Queue publish(FormantEnsemble&& next, uint64_t id, uint64_t first,
              optional<Loop> loop=nullopt)
Queue publishSwitch(FormantEnsemble&& next, uint64_t id, uint64_t first)
Queue publishWithLevels(FormantEnsemble&& next, uint64_t id, uint64_t first,
                        optional<Loop> loop, const vector<float>& initial)
Queue = accepted / busy / stale / layout / invalidLoop / unreachable / invalidLevels
bool renderAtWithExpression(uint64_t id, uint64_t first, float* dst, size_t capacity,
                            size_t stride, unsigned frames, const Expression* events,
                            size_t size) noexcept
bool cancel(uint64_t id) noexcept
Result collect() noexcept       idle / pending / applied / missed
uint64_t frame() const noexcept
bool renderAt(uint64_t id, uint64_t first, float* dst, size_t capacity,
              size_t stride, unsigned frames) noexcept

48 kHz · 257 frames per stem
host    [23900,24000)  ↷  [16000,16157)    next = 16157
output  [0,100)           [100,257)
plane 1 [0,80) mute       [80,224) 0 → 1     [224,257) unity
```

### [BankStem](../../../../../../../examples/sdk/offline-singing/clap/formant_ensemble.hpp) + FormantStem

[prepare_bank_note](../../../../../../../examples/sdk/offline-singing/clap/recorded_alias.py) → [BankNote](../../../../../../../examples/sdk/offline-singing/clap/bank_note.hpp) → [check_bank_note.cpp](../../../../../../../examples/sdk/offline-singing/clap/check_bank_note.cpp) · [test driver](../../../../../../../examples/sdk/offline-singing/clap/check_bank_note.py)

```text
resolveLyric(FormantLyric input) → PreparedLyric
BankNote::key() const noexcept → int (MIDI)
FormantEnsemble::prepareVoices(unsigned hz, const vector<SingingStem>& stems) → EnsembleDiagnostic
singerId(size_t i), singerVersion(size_t i) → string_view
48 kHz    12000             24000             36000
unit u1   | MIDI 60         | MIDI 62         | release
sample    s → a ──────────────────────────────→
offset    | 0               | +2              | +2
velocity  | 100             | 100 → 32        | 32
                            [24000,24144)

1..16 stems · BankStem ≤1024 gates, ≤4096 entries, ≤2048 bends
BankGate = ID, MIDI key, velocity, target frame, exclusive off frame, unit, continuation=false
```

```cpp
#include "formant_ensemble.hpp"
namespace ostf_example {
EnsembleDiagnostic prepareBankLead(FormantEnsemble& pair,
        std::shared_ptr<const BankNote> sa, const FormantStem& harmony) {
    BankStem lead{"lead","local","1",1,
        {{1,60,100,12000,24000,{"u1",{"display",{},"ja","ipa",{"s","a"}}}}},
        {{"local","1","ja",{"s","a"},sa}}};
    auto held=lead.notes.front();
    held.id=2;
    held.key=62;
    held.velocity=32;
    held.target=24000;
    held.off=36000;
    held.continuation=true;
    lead.notes.push_back(held);
    return pair.prepareVoices(48000,{lead,harmony});
}
}
```

### [FormantEnsemble::setGainCurve](../../../../../../../examples/sdk/offline-singing/clap/formant_ensemble.hpp)

```text
EnsembleDiagnostic setGainCurve(std::string_view id, const std::vector<StemGainPoint>& points)
StemGainPoint { std::uint64_t frame, float gain }
48 kHz       12000      18000      24000      30000
lead         1.00   ↘   0.00   ─   0.00   ↗   1.00
chorus       0.25   ↗   0.50   ↗   0.75   ─   0.75
```

```cpp
#include "formant_ensemble.hpp"
namespace ostf_example {
EnsembleDiagnostic automateDuo(FormantEnsemble& candidate) {
    auto result=candidate.setGainCurve("lead",{{12000,1},{18000,0},{24000,0},{30000,1}});
    if (!result.ok()) return result;
    return candidate.setGainCurve("chorus",{{12000,.25f},{24000,.75f}});
}
}
```

[checkCurves](../../../../../../../examples/sdk/offline-singing/clap/check_bank_note.cpp) · [checkMixed](../../../../../../../examples/sdk/offline-singing/clap/check_recorded_host.cpp)

### CLAP 1.2.7 · OSTF Live Formants 0.94.0

[CLAP C](../../../../../../../examples/sdk/offline-singing/clap/live_formants.h) · [Instrument](../../../../../../../examples/sdk/offline-singing/clap/live_formants.cpp) · [Windows host](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp)

```text
host → org.ostf.example.live-formants/1 → select → activate
MIDI 1.0 (16 channels) → FormantInstrument → VocalPlayer → mono float32
37       560       1057       2023        3301      3588      4629      5013
a on     i on      CC11       bend        pedal     i off     pedal up  a off
```

```powershell
$src="examples/sdk/offline-singing/clap"
$inc="artifacts/clap-sdk-1.2.7/include"
$out="build/live-formants"
New-Item -ItemType Directory -Force $out | Out-Null
clang++ -std=c++17 -O2 -static -shared -I $inc "$src/live_formants.cpp" -o "$out/live.clap"
clang++ -std=c++17 -O2 -static -I $inc "$src/check_live_formants.cpp" -o "$out/live.exe"
& "$out/live.exe" "$out/live.clap"
python -B -X utf8 "$src/check_live_breaths.py" "$out/live.exe" "$out/live.clap"
```

```text
get_extension(OSTF_LIVE_FORMANTS_V1) → const ostf_live_formants_t*
bool select(const clap_plugin_t*, const ostf_live_bank_t*)   main, inactive
uint32_t outside_keys(const clap_plugin_t*)                  audio, last block
MIDI 36..96 · pitch bend ±2 · CC 11/64/120/123 · ≤4096 events/block
```

`org.ostf.example.live-lyrics/1` · [ostf_live_lyrics_t](../../../../../../../examples/sdk/offline-singing/clap/live_formants.h) · [sing](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp)

```text
uint32_t prepare(plugin, channel, rows, count, failed)    main, inactive
uint32_t pickup(plugin, channel, index)                  main, inactive
bool progress(plugin, channel, out)                      audio, after process

48 kHz / no bend
key 60    frame 37   s ─── 960 ─── a (997)
key 62    frame 3700 k ─── 1600 ── a (5300)
key 64    frame 6370 i
```

```c
const ostf_live_lyrics_t *lines = plugin->get_extension(plugin, OSTF_LIVE_LYRICS_V1);
const ostf_live_unit_t row = {62, "display", "か", "ja", NULL, NULL, -1, 23, 4800};
uint32_t failed;
if (lines && lines->prepare(plugin, 1, &row, 1, &failed) == OSTF_LIVE_OK) {
    uint32_t source_frames = lines->pickup(plugin, 1, 0); /* 1600 */
    (void)source_frames;
}
```

[live-recordings/1](../../../../../../../examples/sdk/offline-singing/clap/live_formants.h) · [prepare_bank_note](../../../../../../../examples/sdk/offline-singing/clap/recorded_alias.py) · [host](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) · [fixtures](../../../../../../../examples/sdk/offline-singing/clap/check_bank_note.py)

```text
get_extension(OSTF_LIVE_RECORDINGS_V1) → const ostf_live_recordings_t*
uint32_t prepare(plugin, channel, identity, units, recordings, count, failed)
host  prepare_bank_note → packet, key, vowel, end, pre, overlap
main  channel 1  [unit 0 ↔ packet 0] [unit 1 ↔ packet 1] ...
      channel 2  FormantInstrument
audio MIDI note-on → recorded + synthetic → mono float32
```

```powershell
clang++ -std=c++17 -O2 -static "$src/check_bank_note.cpp" -o "$out/check.exe"
python -B -X utf8 "$src/check_bank_note.py" "$out/check.exe" --clap "$out/live.exe" "$out/live.clap"
```

[live-programs/1](../../../../../../../examples/sdk/offline-singing/clap/live_formants.h) · [CLAP host](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp)

```text
get_extension(OSTF_LIVE_PROGRAMS_V1) → const ostf_live_programs_t*
uint32_t prepare(plugin, channel, units, count, synth, identity, recordings, failed)
uint32_t pickup(plugin, channel, index)
bool status(plugin, channel, program, rejected)
MIDI ch 1    37           1900          3700           6370
             note 60      C0 01         note 62        C0 00 → note 64
program      0 ──────────────────────── 1 ──────────── 0
sound        sa                         ka             i
```

```c
const ostf_live_programs_t *alt = plugin->get_extension(plugin, OSTF_LIVE_PROGRAMS_V1);
uint32_t failed;
if (alt && alt->prepare(plugin, 1, units, count, &other_bank, NULL, NULL, &failed)
           == OSTF_LIVE_OK) {
    uint32_t pickup48 = alt->pickup(plugin, 1, 0);
    (void)pickup48;
}
```

[live-seek/1](../../../../../../../examples/sdk/offline-singing/clap/live_formants.h) · [checkSeek](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp)

```text
get_extension(OSTF_LIVE_SEEK_V1) → const ostf_live_seek_t*
bool position(plugin, const ostf_live_position_t *pos)
bool capture(plugin, uint32_t slot, uint64_t revision, int64_t frame, ostf_live_checkpoint_t *out)
bool restore(plugin, const ostf_live_checkpoint_t *token, uint64_t revision, int64_t frame)

frame  17       400       701       1670      2011     2048        6144
       note     pedal     note-off  bend      CC11     |← 4096 PCM →|
                                                 capture / restore
```

```c
const ostf_live_seek_t *seek = plugin->get_extension(plugin, OSTF_LIVE_SEEK_V1);
ostf_live_position_t pos = {0};
pos.next[0] = 1;    /* second lyric on channel 1 */
pos.program[0] = 1; /* prepared alternate */
ostf_live_checkpoint_t token;
if (seek && seek->position(plugin, &pos)) {
    /* Process up to the chosen boundary before saving the next frame. */
    if (seek->capture(plugin, 0, revision, frame, &token)) {
        /* Later, in this activation, before replaying matching MIDI. */
        bool restored = seek->restore(plugin, &token, revision, frame);
        (void)restored;
    }
}
```

Windows x64 · LLVM-MinGW C++17 · 2 held channels · 256 frames · 2000 process calls/rate · steady_clock · µs

| Hz | median | p99 | max | > 256 / Hz |
| ---: | ---: | ---: | ---: | ---: |
| 44100 | 19.8 | 175.0 | 8587.8 | 3 |
| 48000 | 16.2 | 47.8 | 254.6 | 0 |
| 96000 | 16.7 | 82.6 | 908.0 | 0 |

### [LiveTimeline](../../../../../../../examples/sdk/offline-singing/clap/live_timeline.hpp) · [checkSeek](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp)

```text
LiveTimeline(const clap_plugin_t* activePlugin)
bool prime(unsigned rate, uint64_t revision, const vector<Midi>& midi,
           const vector<int64_t>& anchors)
Result render(const clap_event_transport_t* clock, uint64_t revision,
              float* mono, unsigned frames, unsigned preroll=2048) noexcept
Midi { int64_t frame; uint8_t status, a, b; }
Result = ok / stopped / noClock / invalidLoop / stale / tooFar / pluginError

clock     3819 → 3861 | 3748 → 3861 | 3748 → ...
output       [0,42)   |   [42,155)  | [155,...
seek      restore 3748 + 71 discarded frames
```

```c++
#include "live_timeline.hpp"
using ostf_example::LiveTimeline;
// After configuring lyrics and starting processing. Keep this host object.
LiveTimeline timeline(plugin);
const std::vector<LiveTimeline::Midi> notes{
    {17,0x90,60,112}, {701,0x80,60,0}, {3748,0x90,62,99}, {5091,0x80,62,0}
};
if (!timeline.prime(48000,71,notes,{0,2048,3748,5091})) return false;
// For each host transport segment, with a valid mono output buffer:
auto result=timeline.render(clock,71,mono,frames);
```

### [LiveTempo](../../../../../../../examples/sdk/offline-singing/clap/live_tempo.hpp) · [checkSeek](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp)

```text
Result prepare(unsigned rate, uint32_t ppq, const vector<Change>& changes)
Result frame(uint64_t tick, int64_t& out) const noexcept
Result prime(LiveTimeline& host, uint64_t revision, const vector<Event>& midi,
             const vector<uint64_t>& checkpoints) const
Change { uint64_t at; uint32_t numerator, denominator=1; }   BPM
Event { uint64_t tick; uint8_t status, a, b; uint32_t advance48=0; }
Result = ok / stale / invalidMap / overflow / order / limit / unavailable

48 kHz · 480 PPQ             tick 240            tick 480
120 BPM                       12000               24000
120 → 80 BPM at tick 240      12000               30000
960-frame pickup              11040 → 12000       +6000 frames after edit
```

```c++
#include "live_tempo.hpp"
using ostf_example::LiveTempo;
LiveTempo tempo;
if (tempo.prepare(48000,480,{{0,120},{240,80}})!=LiveTempo::Result::ok) return false;
// timeline already owns a processing instance with program 1 prepared.
const std::vector<LiveTempo::Event> events={
    {240,0xc0,1,0,960},{240,0x90,60,112,960},
    {480,0x90,62,99},{600,0x80,62,0}
};
if (tempo.prime(timeline,72,events,{0,240,480})!=LiveTempo::Result::ok) return false;
// Supply revision 72 and the updated seconds clock to timeline.render.
```

### [LiveTimeline::apply](../../../../../../../examples/sdk/offline-singing/clap/live_timeline.hpp) · [LiveTempo::stage](../../../../../../../examples/sdk/offline-singing/clap/live_tempo.hpp)

```cpp
// Worker, using events above. Revision 71 is still playing at 120 BPM.
ostf_example::LiveTimeline::Edit edit; // host storage, lifetime through return to worker
if (tempo.stage(edit,71,72,240,events)!=LiveTempo::Result::ok) return false;
// Host transfers exclusive ownership by pointer. Split at frame 12000 at 48 kHz.
// Audio thread after rendering [0,12000), before dispatching events at 12000.
const auto result=timeline.apply(edit);
const auto version=timeline.planRevision(); // 72 on success, otherwise still 71
// Render the remainder with version and its clock. Return edit to worker.
```

### [LiveTempoQueue](../../../../../../../examples/sdk/offline-singing/clap/live_tempo.hpp) · [257-frame example](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp)

```cpp
// Host member for one activation. Destroy on the worker after both sides stop.
ostf_example::LiveTempoQueue queue;
// Capture when requesting the edit, before worker preparation.
const auto pass=timeline.transportPass();
// Worker. Keep timeline alive, check busy and retain the original pass on retry.
const auto posted=queue.postFor(pass,tempo,71,72,240,events);
// For an otherwise invisible same-frame restart call timeline.discontinuity()
// on the audio thread before polling.
// One audio consumer at each playing segment start, in absolute sample frames.
int64_t split=0;
const auto action=queue.poll(timeline,first,split);
if (action==ostf_example::LiveTempoQueue::Poll::future && split<end) end=split;
// Render [first,end) with timeline.planRevision(). Poll again at end.
// Worker later, unless cancel() succeeded. Retry on a later worker pass if false.
ostf_example::LiveTimeline::Switch result;
if (queue.collect(result)) { /* inspect result before posting the next edit */ }
```

### [org.ostf.example.live-breaths/1](../../../../../../../examples/sdk/offline-singing/clap/live_formants.h) · [SDK breath input](../../../../../../../examples/sdk/offline-singing/clap/check_live_breaths.py)

```cpp
// Main thread, inactive. Check both bindings before enabling the track.
auto* air=static_cast<const ostf_live_breaths_t*>(
    p->get_extension(p,OSTF_LIVE_BREATHS_V1));
if (!air || !air->bind(p,1,20,inward.data(),uint32_t(inward.size())) ||
            !air->bind(p,1,21,outward.data(),uint32_t(outward.size()))) return false;
// Active host, LiveTimeline::Midi, absolute frames on channel 1.
const std::vector<ostf_example::LiveTimeline::Midi> airEvents={
    {37,0xb0,20,96}, {1000,0xb0,20,0}, {3000,0xb0,21,80}
};
```

### [org.ostf.example.live-program-breaths/1](../../../../../../../examples/sdk/offline-singing/clap/live_formants.h) · [program test](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp)

```cpp
// Main thread, inactive. Prepare the base and alternate lines first.
// The host verifies the singer, bank and versions for each packet.
auto* bankAir=static_cast<const ostf_live_program_breaths_t*>(
    p->get_extension(p,OSTF_LIVE_PROGRAM_BREATHS_V1));
if (!bankAir || !bankAir->bind(p,1,0,inward.data(),uint32_t(inward.size()),
                               outward.data(),uint32_t(outward.size())) ||
                !bankAir->bind(p,1,1,other.data(),uint32_t(other.size()),nullptr,0))
    return false; // do not activate a partially configured track
const std::vector<ostf_example::LiveTimeline::Midi> score={
    {37,0xb0,20,127}, {900,0xc0,1,0}, {900,0xb0,20,90}, {3000,0xb0,21,100}
};
// Audio thread immediately after the process call containing frame 3000.
// missing(p,1) returns 8 for program 1 exhale. Read before the next block.
```

### [LiveTempo::breathFrames](../../../../../../../examples/sdk/offline-singing/clap/live_tempo.hpp) · [check_live_formants.cpp](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp)

```cpp
// Worker. A CC20 inhale on channel 1, ticks [12,60), 480 PPQ.
// The selected packet already contains 3840 source frames at 48 kHz.
ostf_example::LiveTempo map;
using Code=ostf_example::LiveTempo::Result;
if (map.prepare(48000,480,{{0,120},{36,80}})!=Code::ok) return false;
uint32_t required=0;
if (map.breathFrames(12,60,required)!=Code::ok || required>3840) return false;
const std::vector<ostf_example::LiveTempo::Event> breaths={
    {12,0xb0,20,127,0,60,0} // resolve from the active program in 0.8.0
};
// Prime before playback. For live edits use the same events with stage or postFor.
if (map.prime(timeline,73,breaths,{0,36})!=Code::ok) return false;
```

| Hz | CC20 / CC21 | 120 → 80 BPM | CC = 0 | End |
|---:|---:|---:|---:|---:|
| 44100 | 551 | 1654 | 3176 | 3308 |
| 48000 | 600 | 1800 | 3456 | 3600 |
| 96000 | 1200 | 3600 | 6912 | 7200 |

### [org.ostf.example.live-breath-info/1](../../../../../../../examples/sdk/offline-singing/clap/live_formants.h) · [LiveTimeline](../../../../../../../examples/sdk/offline-singing/clap/live_timeline.hpp)

```cpp
// Audio thread between calls. LiveTimeline reads this once after activation.
// A host can also inspect the table directly, without copying any audio.
auto* query=static_cast<const ostf_live_breath_query_t*>(
    p->get_extension(p,OSTF_LIVE_BREATH_INFO_V1));
ostf_live_breath_info_t info{};
if (!query || !query->read(p,&info)) return false;
const auto frames=info.frames48[0][1][0]; // channel 1, program 1, inhale
if (!frames || frames==UINT32_MAX) return false;
```

### [org.ostf.example.live-voice-match/1](../../../../../../../examples/sdk/offline-singing/clap/live_formants.h) · [Independent host](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp)

```cpp
// Main thread while inactive. Prepare both programs before pinning them.
const auto* voices=static_cast<const ostf_live_voice_match_t*>(
    p->get_extension(p,OSTF_LIVE_VOICE_MATCH_V1));
if (!voices) return false; // this host requires checked bindings
const ostf_live_identity_t base{"lead","1","vowels","1"};
const ostf_live_identity_t alternate{"local","1","cv","1"};
if (voices->pin(p,1,0,OSTF_VOICE_SYNTH,&base)!=0) return false;
if (voices->pin(p,1,1,OSTF_VOICE_RECORDED,&alternate)!=0) return false;
if (!p->activate(p,48000,1,256)) {
    const auto baseIssue=voices->check(p,1,0,OSTF_VOICE_SYNTH,&base);
    const auto altIssue=voices->check(p,1,1,OSTF_VOICE_RECORDED,&alternate);
    // Report both masks. Zero for both indicates another activation failure.
    return false;
}
// After deactivation, voices->unpin(p,1,1) explicitly drops only that requirement.
```

| check / pin | Value |
|---|---:|
| Match | 0 |
| OSTF_VOICE_SINGER | 1 |
| OSTF_VOICE_SINGER_VERSION | 2 |
| OSTF_VOICE_BANK | 4 |
| OSTF_VOICE_BANK_VERSION | 8 |
| OSTF_VOICE_KIND | 16 |
| OSTF_VOICE_ABSENT | 32 |
| OSTF_VOICE_ARGUMENT | 64 |
| OSTF_VOICE_ACTIVE | 128 |
| OSTF_VOICE_INTERNAL | 256 |

### [clap.state · live-voice-requirements/1](../../../../../../../examples/sdk/offline-singing/clap/live_formants.h) · [reload test](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp)

```cpp
// Main thread. On save, pin every required slot first.
const auto* state=static_cast<const clap_plugin_state_t*>(
    p->get_extension(p,CLAP_EXT_STATE));
if (!state || !state->save(p,outputStream)) return false;

// On reopen, initialize a new instance and load before activation.
const auto* loader=static_cast<const clap_plugin_state_t*>(
    fresh->get_extension(fresh,CLAP_EXT_STATE));
const auto* requirements=static_cast<const ostf_live_voice_requirements_t*>(
    fresh->get_extension(fresh,OSTF_LIVE_VOICE_REQUIREMENTS_V1));
if (!loader || !requirements || !loader->load(fresh,inputStream)) return false;
for (unsigned ch=1;ch<=16;++ch) for (unsigned slot=0;slot<2;++slot) {
    ostf_live_identity_t id{};
    const auto kind=requirements->read(fresh,ch,slot,&id);
    if (kind==UINT32_MAX) return false;
    if (!kind) continue;
    // Copy these strings into the host's asset resolver. Do not dereference as paths.
}
// Prepare the base bank and lyric lines, alternate programs, then breaths.
// Restore host MIDI (including program changes) and rebuild seek points.
```

### [LiveRecall::restore](../../../../../../../examples/sdk/offline-singing/clap/live_recall.hpp) · [host example](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) · [fixtures](../../../../../../../examples/sdk/offline-singing/clap/check_bank_note.py)

```cpp
#include "live_recall.hpp"
using ostf_example::LiveRecall;
using ostf_example::LiveTempo;
// Main thread. Fresh inactive instance, after loading the saved pins above.
// The host owns all referenced strings and packets through restore.
LiveRecall::Parts parts{};
parts[0][0].lyrics=synthetic;
parts[0][1].lyrics=units;
parts[0][1].recordings=samples;
parts[0][1].inhale={packet.data(),uint32_t(packet.size())};
std::vector<LiveTempo::Event> prepared;
const LiveRecall::Result result=LiveRecall::restore(fresh,&config,parts,score,prepared);
if (result.issue!=LiveRecall::Issue::ok) return false; // caller discards fresh
// Activate and start processing. Prime LiveTempo with prepared on the
// offline audio thread before switching playback to the new instance.
```

| LiveRecall::Issue | Result.detail |
|---|---|
| extension, bank, requirement, source, program, lyric, limit | 0 |
| preparation | ostf_live_issue / ostf_recording_issue |
| identity | ostf_live_voice_result |
| breath | 20 / 21 (missing CC packet), 0 (bind failed) |
| midi | MIDI status |

### [LiveTempo::Order::perChannel](../../../../../../../examples/sdk/offline-singing/clap/live_tempo.hpp) · [duet recall](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp)

```cpp
// Host worker after LiveRecall::restore. Use the same mode for future edits.
using ostf_example::LiveTempo;
LiveTempo tempo(LiveTempo::Order::perChannel);
if (tempo.prepare(48000,480,{{0,120},{96,80}})!=LiveTempo::Result::ok) return false;
// Offline, after activation and start_processing. The host provides the
// restored events grouped by MIDI channel, including the selected pickups.
if (tempo.prime(timeline,1,prepared,{0,96})!=LiveTempo::Result::ok) return false;
```

| 48 kHz · tick 240 · 120 → 80 BPM at tick 96 | advance48 | MIDI frame | Vowel target |
|---|---:|---:|---:|
| Channel 1 | 0 | 15600 | 15600 |
| Channel 2 | 960 | 14640 | 15600 |

### [org.ostf.example.live-articulation/1](../../../../../../../examples/sdk/offline-singing/clap/live_formants.h) · [held-note test](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp)

```cpp
// Main thread while inactive. Three prepared units on channel 1, all key 60.
const auto* phones=static_cast<const ostf_live_articulation_t*>(
    p->get_extension(p,OSTF_LIVE_ARTICULATION_V1));
if (!phones || !phones->enable(p,1,true)) return false;
const std::vector<ostf_example::LiveTimeline::Midi> events={
    {37,0x90,60,83}, {700,0xe0,0,80}, {985,0xb0,11,71},
    {1000,0xb0,22,60}, {2140,0xb0,22,60}, {3000,0x80,60,0}
};
// Audio thread immediately after each process call.
uint32_t accepted=0,rejected=0;
if (!phones->status(p,1,&accepted,&rejected)) return false;
```

### org.ostf.example.live-glide/1

~~~cpp
// Main thread before activation. 1056 frames at 48 kHz = 22 ms.
auto* g = static_cast<const ostf_live_glide_t*>(
    p->get_extension(p, OSTF_LIVE_GLIDE_V1));
bool enabled = g && g->set(p, 1, 1056);
// Audio thread after process, with the same cached extension.
double midi{};
uint32_t left{};
bool held = enabled && g->pitch(p, 1, &midi, &left);
~~~

Channels 1–16. set accepts 0–4800 source frames, rounded to the nearest host frame. Invalid requests or active edits return false without changing settings. pitch returns false when inactive, for invalid pointers or channels, or without a held key. It reports the next nominal MIDI value including bend and remaining host frames, not measured F0. Restore before priming checkpoints. Without live-phrasing/1 there is no inferred gate length or release tolerance. Existing extension tables are unchanged.

### org.ostf.example.live-phrasing/1

~~~cpp
// After live-glide/1 setup above, before activation and checkpoint priming.
auto* phrasing = static_cast<const ostf_live_phrasing_t*>(
    p->get_extension(p, OSTF_LIVE_PHRASING_V1));
bool acrossGap = enabled && phrasing && phrasing->set(p, 1, 144, 7200, 576, 4);
~~~

set(plugin, channel, gap, short_gate, short_gap, divisor) returns false without changes while active, outside channels 1–16, for gaps above 4800 or divisors above 64. Times use 48 kHz frames. The incoming row's gate_frames selects short_gap when positive and at most short_gate. For unknown gates including plain MIDI use gap and the full glide duration. Divide known gates by divisor before rounding to the nearest host frame (minimum one), capped by the configured glide. A zero divisor skips this cap. Gap limits round down to host frames, inclusive. Zero disables the corresponding window. Restore explicitly on project load. No change to existing extension tables.

### org.ostf.example.live-entry/1

~~~cpp
// Main thread after preparing channel 1, program 0. Apply to the second row.
auto* entry = static_cast<const ostf_live_entry_t*>(
    p->get_extension(p, OSTF_LIVE_ENTRY_V1));
bool applied = entry && entry->set(p, 1, 0, 1, -200, 960) == OSTF_LIVE_OK;
~~~

set(plugin, channel, program, row, cents, frames48) returns OSTF_LIVE_ACTIVE while active, OSTF_LIVE_ARGUMENT outside channels 1–16, programs 0/1, ±1200 cents or 1–48000 frames at 48 kHz. Use (0,0) to clear. A single zero is invalid. OSTF_LIVE_MISSING indicates a missing zero-based row. OSTF_LIVE_TIMING rejects one-shots, pickups, explicit overlap and durations beyond the supplied gate. Failure preserves the old setting. The duration rounds to nearest host frame, minimum one. Starts on note-on only. CC22 continues the current curve across plain vowels and rejects consuming a row with its own entry. No delayed onset or automatic interpretation of singing techniques.

The host owns the settings outside clap.state. Replacing lyrics clears them. For [LiveRecall](../../../../../../../examples/sdk/offline-singing/clap/live_recall.hpp), leave Slot::entries empty for legacy sessions or supply one {cents, frames48} per lyric row, e.g. parts[0][0].entries = {{}, {-200, 960}} for two rows. A count mismatch returns Issue::source, missing extension returns Issue::extension, rejected settings return Issue::preparation with row and detail. Discard failed candidates. No OSTF schema or existing C table changes.

### org.ostf.example.live-entry/2

~~~cpp
// Inactive host. Row zero has a prepared consonant followed by a vowel.
auto* atVowel = static_cast<const ostf_live_entry_t*>(
    p->get_extension(p, OSTF_LIVE_ENTRY_V2));
bool appliedAtVowel = atVowel && atVowel->set(p, 1, 0, 0, -200, 960) == OSTF_LIVE_OK;
~~~

Use the same arguments and result codes as /1. Version 2 permits a pickup or explicit overlap ending by the vowel marker. The recorded vowel can follow pre. The synthetic marker is vowelFrame. The curve begins on the first source position reaching the marker, including after resampling or bend. Pitch readback includes bend while waiting and remaining excludes the pickup. A short gate can end playback before the curve completes. The host still schedules note-on and bend. No new CLAP state bytes. Restore via LiveRecall::Entry{-200, 960, true}. A missing /2 returns Issue::extension with the row. False or omitted uses /1.

### [LivePhrase::prepare](../../../../../../../examples/sdk/offline-singing/clap/live_phrase.hpp) · [independent host](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp)

~~~cpp
#include "live_phrase.hpp"
#include "live_recall.hpp"
using namespace ostf_example;
bool makePhrase(LiveRecall::Parts& parts, std::vector<LiveTempo::Event>& score) {
    LiveTempo map;
    if (map.prepare(48000, 480, {{0,120},{48,80}}) != LiveTempo::Result::ok) return false;
    LivePhrase line;
    const LivePhrase::Note note{20,100,100,{
        {10,20,40,{60,"sa",nullptr,"ja","s","a",-1,17,0}},
        {40,60,80,{60,"si",nullptr,"ja","s","i",-1,23,0}},
        {80,80,100,{60,"u",nullptr,"ja",nullptr,"u",-1,0,0}}}};
    if (line.prepare(map,1,{note}).issue != LivePhrase::Issue::ok) return false;
    parts[0][0].lyrics = line.rows;
    score = line.events;
    return true;
}
~~~

Pass the fresh parts and score to LiveRecall::restore with the corresponding singer pinned, then prime LiveTempo at the playback rate with the same PPQ and tempo map. Keep strings alive through preparation. One note-on, two CC22 continuations and one note-off are emitted. Tick 40 to 60 spans 8 ticks at 120 BPM and 12 at 80 BPM, so the second consonant occupies 1300 source frames at 48 kHz. At constant 120 BPM it needs 1000.

LivePhrase::prepare(clock, channel, notes) returns Result {issue, note, unit} with zero-based indices. Worker only. Use channel 1–16, velocity 1–127, keys 36–96, one key per note, up to 1024 units. Each Unit holds start, vowel, end and a borrowed ostf_live_unit_t. Give explicit IPA, null onset for vowel-only rows, pickup −1 and gate_frames 0 to derive lengths. Existing supplied lengths must agree. Unsupported tokens are checked during plugin preparation. Issue channel, note, unit, clock, timing or limit leaves previous output intact. No overlapping notes, internal gaps, negative ticks or pickups crossing the previous note. Adjacent notes replace the preceding key without key-up. Separate voices use separate channels and LiveTempo::Order::perChannel.

LiveTempo::sourceFrame(tick, out) rounds absolute positions at 48 kHz to nearest, ties to even. Timed synthesis events dispatch at the authored attack, with advance48 zero. LiveRecall verifies bound pickup and gate. Recorded slots use the original vowel-target path only. LiveTempo::stage and prime return stale if mapped source durations change. Rebuild the line and prepare a new candidate before switching. Existing untimed rows retain the old path. No CLAP binary or OSTF schema change. The source clock does not compensate expressive resampling or guarantee acoustic boundaries.

### [live_score.py](../../../../../../../examples/sdk/offline-singing/clap/live_score.py) · [LiveScore](../../../../../../../examples/sdk/offline-singing/clap/live_score.hpp) · [test](../../../../../../../examples/sdk/offline-singing/clap/check_live_score.py)

~~~powershell
# From repository root with the independent host and plugin built
py -3 examples/sdk/offline-singing/clap/check_live_score.py live.exe live.clap
~~~

Off the audio thread, call project(raw, voice_id, clip_id, default_velocity=100) with original bytes. The example uses read_core_lyric_window and read_core_phoneme_window with a 4 MiB limit and 200000 checks per query. The result dictionary retains voice, clip, performance, note, alignment, unit and event IDs. Inspect excluded for unhandled performance fields before playback. This projection covers pitch keys, velocity, step tempo and one or two explicit IPA tokens per unit. It does not interpret an entire arrangement, expression or effects. Unsupported or ambiguous bindings raise ValueError or SdkError. Keep the original bytes.

encode(plan) returns private LSP3 for gestures or accents, LSP2 bytes for pitched notes or LSP1 bytes for unpitched plans for LiveScore(std::istream&). Keep the plan for ID lookup and the C++ object alive through LiveRecall::restore. Supply ppq and tempo to LiveTempo, then notes to LivePhrase::prepare. Plugin preparation diagnostics use the flattened zero-based row. This test handoff assumes a trusted local worker and does not define a new interchange format. The --score test host uses a fixed synthetic bank, one channel and short fixtures with positive note starts. Production hosts provide their own singer selection.

### org.ostf.example.live-pitch/1 · [C table](../../../../../../../examples/sdk/offline-singing/clap/live_formants.h) · [score reader](../../../../../../../examples/sdk/offline-singing/clap/live_score.hpp)

~~~cpp
// After LiveRecall::restore on a fresh inactive candidate.
// source is LiveScore, p is the plugin. Channel 1, program 0, 48 kHz.
const auto issue = source.bindPitch(p, 1, 0, 48000);
if (issue != OSTF_LIVE_OK) throw std::invalid_argument("pitch binding failed");
~~~

The worker resolves targetNoteId, adds the clip origin to each point tick, and splits linear segments at tempo boundaries. One cents curve per note, step or linear, strictly increasing ticks in the closed note interval and up to 4096 points including splits per projected voice. Values outside ±2400 cents, duplicate targets, unbound curves and unsupported interpolation are rejected. Before the first point and after the last, the nearest endpoint holds within the gate. The following measured control values use duet.ostf. They are the requested transposition, not an acoustic F0 estimate.

| Note fraction | 1/4 | 1/2 (120 → 60 BPM) | 3/4 |
|---|---:|---:|---:|
| voice.lead · linear · cents | 25 | 50 | 75 |
| voice.lower · step · cents | 0 | 100 | 100 |

For direct integration, ostf_live_pitch_t::set(plugin, channel, program, row, rate, begin, end, linear, points, count) copies an array of ostf_live_point_t {frame, cents} to the attack row. Offsets are host frames from note-on including pickup. Use channels 1–16, programs 0/1, zero-based rows and 44100/48000/96000 Hz. Points may include end. Playback uses [begin,end). Pass nullptr and zero count to clear. Errors ACTIVE, ARGUMENT, MISSING, TIMING or INTERNAL leave that row intact. Collapsed frame positions fail. Activation rejects a different rate. Discard a failed multi-row candidate. The example plugin does not serialize curves in clap.state. Rebind after lyric, tempo, sample-rate or score changes.

Pitch adds to bend and glide. A CC22 continuation retains the attack curve, so do not bind another curve to that continuation. The next attack replaces the curve. The curve clock runs through each consonant, but its transposition waits for the vowel marker. Independent bend and sample tuning can still change onset duration. A curve is silent before its note gate. Run check_live_score.py with the rebuilt host and plugin. LSP1 packets remain readable and older readers must reject LSP2.

## ja

読み込み済みの歌手2人を交互に選ぶには、元の母音位置を LiveTempo::stageSelection に渡します。選んだ音源ごとに子音の先行時間を再計算し、発音中の音符の CC22 は元の歌手でつなぎます。使用済みの音源を3人目に差し替える場合は別の再生計画が必要です。

次の音符から歌手を替えるには、LiveResources::prepareAlternate で指定チャンネルのプログラム1を照合し、最初の MIDI プログラム変更位置で LiveTimeline::handoffAlternate を呼びます。発音中の音符は CC22 で音素をつないでも元の声を保ちます。両音源の出所はホスト側で確認します。

VowelSpectrum::mode() で direct・cached・tracking を取得できます。テンポのみの編集では、CLAP 例の LiveResources を共有して、歌手・音源の版、フォルマント、録音、ブレス、再生方式を切替前に照合できます。参照データはメモリ内に限定し、音源の出所はホスト側で確認します。

短いバッファでは、CLAP ホスト例の prepareHandoffs で各再開位置の音声を事前計算し、handoffPrepared で切り替えられます。移行が重なるときは VocalRevisionFade::chain で最初のフェードも反映します。両インスタンスの事前準備が必要です。

テンポ変更で合成する子音の長さも変わる場合は、別のインスタンスで再準備し、CLAP 例の LiveTimeline::handoff で切り替えます。VocalRevisionFade は旧音声を約5ミリ秒分保持し、切替区間へのシークでも同じ音を再現します。準備中は2つのインスタンスが必要です。

音を伸ばす途中でテンポが変わったときは、retimeHeldTargets で後続の母音位置を出力フレーム単位で調整できます。子音が鳴り始めたら直後の母音位置も固定します。CLAP ホスト例の LiveTempo::stageHeld は CC22 で発音をつなぐ MIDI 1音が対象です。合成時刻を明示した行は再準備します。

再生中に表情の強さを変えるには、チャンネルごとに VocalAction::gestureDepth を送ります。調整する音程とアクセントだけに scaleCurve と scaleAccent を指定します。CLAP 例では CC23 で約15ミリ秒かけて変化します。再ビルドが必要です。

音程カーブやアクセントは Slot::expression に行ごとに保存します。全声部で同じ出力レートを使い、変更時はフレーム位置を再計算します。CC22 の継続行にこれらの指定は使えません。

録音母音にビブラートをかける場合は VowelSpectrum::Mode::tracking を選べます。CLAP 例では live-spectrum/3 を使います。各行のモードと位相合わせをホストの LiveRecall::Slot::delivery に保存し、有効化前に復元します。省略時は通常の録音再生です。C++ 側の再ビルドが必要です。処理期限の保証はありません。

録音母音の音程がしばらく一定なら、VowelSpectrum::Mode::cached で周期波形を再利用できます。音程変更直後は直接計算します。従来の直接計算も選べます。日本語録音11件の2声試験では処理時間が短縮しましたが、96 kHz・113フレームでは処理期限超過がありました。

発声中の音程操作には VowelSpectrum を選べます。ホストが録音と母音開始位置を渡し、再生前に倍音を解析します。再生中は子音の長さを保ち、母音の共鳴を元の周波数に近づけながらベンドや音高カーブを適用します。実際の歌声の自然さは未評価です。

録音母音をつなぐ際は、両方の音で位相合わせを有効にできます。対象は先頭から周期的な母音が続く素材です。次の母音の読み出しを1周期未満進め、音符時刻を保ちます。子音やブレスを含む素材では無効のままにしてください。

録音素材の先行子音と長さを保ったまま母音を別の音高で使うには、再生前に transposeRecordedVowel を呼びます。ホストが歌手と素材の版を照合し、測定済みの基準音高を渡します。持続する単音の母音に限定し、発音途中の移調には使いません。

同じ音符のビブラート、しゃくり、フォールを重ねられます。各奏法の制御点をすべて残し、点の間を線形補間してセント単位で加算します。同じ種類の区間が重なる場合は拒否します。アクセントは独立して音量に掛かります。

音符ごとにしゃくり、ビブラート、フォールの区間を指定できます。開始・終了は先行子音を含む発音開始からのホストフレームです。手入力ピッチとの競合は接続例で拒否します。アクセントは1音符1区間で、別系統の息には掛かりません。テンポ変更後は再準備してください。

合成と再生は [Singing DSP](../../../../sdk/singing-dsp/README.md#ja) に移管しました。CLAP例は音符の途中で子音に切り替わるときも、母音までピッチカーブの適用を待ちます。

live_score.py は OSTF 6.0.0 のスコアから1声部・1クリップを選び、音符IDと歌詞単位IDで時刻付きIPAを結びます。音符IDが省略された場合は同じ声部の対応先が1つのときだけ使います。表示歌詞と読みは別に保持します。音符ごとにセント単位のピッチカーブを1本指定できます。step は次の点まで値を保ち、linear はティックに沿って補間します。テンポ変更位置で補間区間を分けます。設定はホストが再生前に復元します。

LivePhrase は1声部の音符を、音符内で連続するIPAの発音単位に分けて受け取ります。各単位は子音開始・母音開始・終了を絶対ティックで指定します。母音だけなら開始位置を同じにします。最初の子音は拍の前または拍上に置けます。2つ目以降は押鍵を保ったまま切り替えます。テンポ編集で長さが変わったら発音素材を作り直してください。録音の伸縮やスコアのID解決は行いません。

音の出だしにしゃくりを付ける場合、ホストは歌手のプログラムと歌詞の行ごとに開始音高の差と長さを指定できます。−200セント、960フレームなら全音下から20 msで指定音に戻ります。その音符では自動滑音を止め、ベンドは加算します。live-entry/1 は先行子音を含む行を拒否します。live-entry/2 を選ぶと子音を保ち、母音からしゃくりを開始します。録音の pre は拍に合わせる位置、vowel は音高変化の開始位置です。設定はホストが保存し、歌詞を読み込んだ後で復元します。

押鍵中に同じチャンネルで別のキーを重ねると、直前の音高から半音単位の滑らかな曲線で移動します。途中で次の音に移っても現在位置を引き継ぎ、ベンドは別に加算します。ペダルだけの保持や離鍵後は対象外です。CLAP例では歌手のプログラム変更と先行子音のある発音を除き、CC22で母音を変えても移動を続けます。初期値は無効。設定はホストが復元します。

離鍵後も滑音を使う場合は、ホストが声部ごとに許容時間を設定します。下の設定例では通常3 ms、次の音符が150 ms以下なら12 msまでつなぎます。滑音は最長22 msで、音符長が分かる場合はその4分の1までです。離鍵時の音高だけを記憶し、空白に音を足しません。既定では離鍵後はつながりません。

音符を伸ばしたまま発音を変えるには、同じ音高の歌詞単位を順に準備します。CC22はこの例の任意設定で、初期状態では無効です。有効化したチャンネルでは値に押鍵中のMIDIキー（36〜96）を指定します。音高、ベンド、強弱、元の歌手を保ち、次の発音へ移ります。音色変更は次のノートオンから反映します。キー違い、歌詞不足、消音後、キーを離してペダルだけで保持中の要求は拒否し、歌詞を進めません。status は直前の処理ブロックの件数です。設定は clap.state に含まれません。LiveRecall はCC22を含む声部で自動的に有効にし、母音の目標位置から先行量を引きます。直接MIDIを送る場合は発音の開始位置で送ります。

主旋律とコーラスを別のMIDIチャンネルに割り当て、声部ごとのイベント列を連結する場合は perChannel を指定します。表は計算例です。両声部の母音を同じ位置に合わせるため、チャンネル2の子音を960フレーム先に送ります。先行量を反映した後、同じチャンネル内の時刻逆転は order、チャンネルを持たないMIDIは unavailable です。声部間は実際の送信時刻順に統合し、同時刻は入力順を維持します。テンポ編集でも同じモードを選びます。既定の timeline は全体の送信順を検証します。出力はモノのミックスです。

LiveRecall::restore は clap.state 読込済みの新規インスタンスに、ホストが保持する歌詞列、音源、ブレスを再登録します。Parts はチャンネル番号−1、音色0/1の順で指定します。使用する全音色の pin が必要です。基本合成バンクは共通、代替合成声は alternateSynth で指定します。録音は歌詞1行につき1素材です。ノートオンは母音の目標ティックで advance48 を0とし、選択中の音色から子音の先行量を取得します。音色変更は子音より前に置きます。歌詞はチャンネル内で共通の順に進み、音高や件数の違いを拒否します。対応はノート、音色変更、ベンド、CC11/20/21/22/64、値0のCC120/123です。失敗時は channel、program、row（0始まり、該当なしは UINT32_MAX）を確認し、候補を破棄します。出力イベントは成功時のみ更新します。最後に LiveTempo::prime で時刻順と長さを検証してください。

clap.state で保存するのは pin した条件だけです。歌手を復元するには、使用する音色ごとに事前に pin を呼びます。保存はメインスレッド、読込と read は無効化中のメインスレッドで行います。読込成功時に全条件を置き換え、失敗時は従来の条件を保持します。read は未指定なら0、エラーなら UINT32_MAX、指定済みなら音源の種類を返します。文字列は変更や破棄の前にコピーしてください。歌詞、声フォント、録音、ブレス、音色変更、再生位置はホストが別途復元します。再準備で指定と一致しない場合は有効化できません。ファイルの内容はホスト側で検証してください。

live-voice-match/1 は外部ホストが選んだ歌手と声フォントを、再生前に照合する任意拡張です。プラグインの無効化中にメインスレッドで呼びます。チャンネル1〜16、音色0/1ごとに、合成声か録音か、歌手・音源の識別子と各版を照合します。空文字は不可で、UTF-8のバイト列を比較します。check は照合のみ、pin は一致時に条件をコピーします。1〜16のビットは同時に返ることがあります。32以上は個別のエラーです。失敗時は以前の条件が残るため、必ず戻り値を確認してください。条件は無効化後も残り、差し替えや削除で一致しなくなると次の activate が失敗します。一致する音源に戻すか、再度 pin するか、unpin でその条件を解除します。未指定の音色は制限しません。素材の内容と出所はホスト側で検証します。

有効化ごとに LiveTimeline を作成します。終了ティックを指定し packetFrames を0にすると、プログラム変更を同じフレーム内でも入力順に反映し、選択された素材の長さを照合します。表の添字はチャンネル番号−1、音色0/1、吸気0/呼気1です。0は未登録、UINT32_MAX は音色なしです。prime 時と変更を適用する直前に missingProgram、missingBreath、packetTooShort、明示値の不一致 lengthMismatch を判定します。予約の成功後も collect で結果を確認してください。照会に対応しない旧版では長さの明示が必要です。照会失敗やレート違いは noInventory です。歌手の同一性はホストが確認します。

表はブレス開始、テンポ変更、フェード開始、無音開始の順に示したホストのフレーム位置です。LiveTempo::Event の末尾に終了ティック breathEnd（その位置を含まない）と登録素材の48 kHzフレーム数 packetFrames を指定します。両方0なら従来のMIDIです。対象は正のCC20/21、advance48 は0です。breathFrames は両端を丸めた後に必要な素材長を切り上げます。約3ミリ秒のフェード以下は breathTooShort、素材不足は packetTooShort です。同一チャンネルの区間内で後から指定したCC20/21、CC120/123、音色変更は breathConflict です。終了位置で次の息を開始できます。10秒まで、停止を含む全体で4096イベントまでです。テンポ変更で終了を再計算し、素材の再生速度は維持します。すでに送信した停止が変わる編集は changedPast です。

歌手別に息を使う場合は、無効化中に歌詞と音源を準備した後、ホストが歌手・音源と版を照合してから live-program-breaths/1 の bind を呼びます。1回で1音色の吸気と呼気を更新し、失敗時は両方を保持します。最初の成功でそのチャンネルの共通登録が消えます。未登録（nullptr と0）なら他の歌手の素材は鳴らず、直後の missing が不足をビットで返します。音色0の吸気・呼気は1・2、音色1は4・8です。同一フレームは入力順で処理し、音色変更で息だけを約3ミリ秒で止めます。基本の歌詞列の再準備で両方、音色1の再準備で1のみ、合成バンクの再選択で対象の基本合成声の登録を解除します。clear で両方を消して共通方式に戻します。

**live-breaths/1**

ブレス用に、停止して無効化したプラグインへチャンネル別（1〜16）に原点0の OSTFPCM1（48 kHz、モノPCM16、2〜480000フレーム）を登録します。登録時にコピーし、失敗時はその枠を保持します。解除は nullptr と0です。登録したCC20で吸気、CC21で呼気を開始します。1〜127は音量、0は歌声を残して息だけを約3ミリ秒で止めます。各チャンネルの息は同時に1音で、後の指示が優先されます。音色切替後も登録は残ります。ホストで歌手との対応と長さを決め、息を含む音声に重ねないでください。自動生成やテンポに合わせた伸縮は行いません。

シークやループを使う場合は、変更を依頼した時点の transportPass() を保持して postFor に渡します。停止、時計エラー、再準備、位置の飛び、ループの折り返し後は、次の poll で旧予約を拒否し、collect で transportChanged を返します。再試行時も元の番号を使います。同じ位置での再開を時計から判別できない場合、音声側で poll より先に discontinuity() を呼びます。番号は同一インスタンス内でのみ有効です。従来の post は番号を照合しません。

LiveTempoQueue は一度の有効化につき1個使います。ワーカー1本で post、cancel、collect を呼び、再生側1本で poll を呼びます。未回収の結果も1枠を占有し、次の post は busy になります。future なら指定フレームでブロックを分割して再確認します。遅れた変更は notAligned で元の演奏を続けます。cancel が失敗したら結果を確認し、未処理なら再試行します。シークやループで同じ位置へ戻る前に予約を処理または取り消してください。再生側は待機せず、両側の終了後にワーカーで破棄します。

再生中に段階的にテンポを変える場合、ワーカーで stage を実行し、ホストの同期済みキューで Edit のポインターを音声側に渡します。変更前後で同じフレームになる境界でブロックを分割し、apply を実行します。版やレートの不一致は stale、位置ずれは notAligned、境界より前のMIDIの時刻・順序・内容の差は changedPast となり旧版を維持します。成功時は境界から新版を使い、先の保存点を破棄します。8枠が埋まると最後の枠を境界に使います。Edit の再利用・解放はワーカーへ返してから行います。

LiveTempo はホスト側で、先頭0から昇順に並ぶ最大256区間の一定テンポ（1〜1000 BPM、分数指定）を扱います。区間を有理数で合算し、最後に偶数丸めでフレームを求めます。64ビットの中間値が収まらないと overflow になります。advance48 は選択した声の先行量を48 kHz単位で指定し、レート変換して拍の位置から引きます。ベンドによる長さの変化はホストで補正してください。既定では適用後に時刻が逆転すると order です。先頭0より前の子音には保存枠を1つ追加します。連続的なテンポ変化は未対応です。

LiveTimeline は独立ホスト側の例です。1回の有効化につき専用の音源1台を使い、処理サイズは最小1、最大256以上にします。テンポ反映済みの絶対フレーム順MIDI（最大4096件）と保存位置（開始点から60秒以内、開始点を含め最大8点）を渡し、実時間再生前に音声スレッドで prime を実行します。ループ開始も保存すると再計算を減らせます。CLAP秒位置を使い、ブロック途中の時計変更はホストで分割します。apply が使えない変更時は版を進め再準備してください。停止・時計欠落・範囲不正・版不一致・再計算上限超過時はブロック全体を無音にします。上限は出力ブロック全体で既定2048フレーム。保存点を追加するか再準備してください。

live-seek/1 は音声スレッドで process の合間に呼びます。音符の頭で position を使うと全16チャンネルの発音と制御値をリセットし、次の歌詞位置（0始まり、末尾も可）と登録済み歌手番号を設定します。発音途中では capture で次のサンプルの状態を保存し、restore で戻します。ホストがフレームと入力の版を管理し、同じMIDIを再送します。8枠はインスタンス内限定で、reset 後も有効、上書き・非アクティブ化で失効します。保存データの永続化はできません。位置や版が不正なら false を返し現状を維持します。未保存地点には手前の保存位置から再生を進めてください。

live-programs/1 はチャンネルごとに2声を事前登録します。非アクティブ時に通常の歌詞列（0）、次に切替先（1）を指定します。1には合成バンクか録音一式のどちらかを渡します。音数・音高・言語指定・解決済みIPAの一致が必要です。子音の先行量は声ごとに pickup で確認してください。再生中にMIDIプログラムチェンジ0または1を送ると、その後のノートオンから同じ歌詞位置で声が変わります。同時刻は受信順です。発音途中の声は維持します。status は選択番号と直近ブロックの拒否数を返します。未登録番号では変更しません。reset・有効化で0に戻り、通常列の再登録で1を解除します。

live-recordings/1 はホストが確認・調律した48 kHzの OSTFPCM1 を歌詞と同じ順で1音ずつ登録します。非アクティブ時に歌手・音源のIDと版、言語、IPA、音高を照合し、録音をコピーします。pickup=-1 は録音の pre を採用し、明示値は一致が必要です。仮名の言語省略は ja、明示IPAには言語が必要です。未登録・不一致・破損時は行と理由を返し旧設定を維持します。照合情報の真正性はホストが確認します。合成声の変更は録音声に影響しません。録音を解除するときは live-lyrics/1 に0件を渡します。表の処理時間は合成母音だけの測定です。

live-lyrics/1 は非アクティブ時にチャンネル1〜16ごとの歌詞列を登録します。全体で1024単位まで。IPA、読み、表示仮名の順に優先します。指定音高のノートオンで子音を開始し、1単位進みます。自動長は pickup=-1 と予定長 gate_frames（48 kHz）を指定します。母音を拍に合わせるには返された長さだけホスト側で先行させます。ベンドとレート変換は別途考慮してください。失敗時は行番号（0始まり、行外は UINT32_MAX）を返し旧設定を維持。progress で次の位置と直近ブロックの音高不一致・列終了回数を取得できます。どちらも読み飛ばしません。reset と有効化で先頭に戻り、0件登録で従来の母音に戻ります。歌手変更時は列を再構築します。

独立したCLAP音源例です。標準MIDI入力の初期音は全チャンネル /a/ です。独自拡張を使うホストは停止・非アクティブ時に、歌手とバンクのID・版、5〜9行のフォルマント、音色係数、16チャンネル分のIPA核をまとめて指定します。入力は呼出中だけ借用し、不正な指定は false で従来の声を維持します。各チャンネル単音。範囲外の発音は数えて除外し、未対応の制御は無視します。イベント数超過や時刻異常では無音化し発音状態をリセットします。ホストが再読込時に再指定してください。上表は独立テストホストで2音を保持した単回測定です。実DAWでの性能保証はありません。

歌手変更時は制御側で publishSwitch を使います。再生中のループと手動の強弱を引き継ぎます。切り替える周回の first でブロックを分割し、その位置から新IDを渡します。再生位置が違うと missed です。約5 msのクロスフェードはループをまたいで進み、完了まで pending で次の予約は busy です。途中で新しいシークIDを要求すると残りのフェードを打ち切ります。旧音声を collect で回収してシークを予約し、準備完了まではホスト側で無音にします。

FormantTransport では、シーク先の声部別倍率を publishWithLevels に出力順で指定します。各値は0〜1で移動直後の先頭サンプルから有効です。空配列または publish では全声部が1に戻ります。数や値が不正なら invalidLevels を返し候補を保持します。renderAtWithExpression は下記の音量指示と同じ形式です。事前カーブは曲の位置に従い、手動操作はループしても出力時間に沿って進みます。renderAt でも変化は続きます。無効な指示は予約を消費しません。

連続再生中は声部IDに対応する出力番号を固定します。音声スレッドで renderWithExpression にブロック内の指示を渡します。offset と plane は0始まり。最大2048件を時刻順に並べ、同時刻の同じ声部は1件にまとめます。入力配列は出力と重ねません。gain は0〜1の線形倍率です。初期値は1で、歌手切替と事前カーブの適用後に掛けます。指定フレームから約3 msで現在値から目標へ移り、通常の render でも継続します。無効な指示は false を返し、出力・再生位置・切替予約を維持します。新しい再生ではホストが値を再送します。

準備後、再生側へ渡す前に声部IDごとに音量カーブを設定します。録音・合成・保存済み音声の出力に掛ける倍率です。絶対ホストフレームを昇順で最大2048点、倍率は0〜1。点間は直線補間し、両端の外側は端の値を維持します。無音でも再生は進みます。空配列または再準備成功で解除します。未知の声部は invalidId、時刻の重複・逆転や不正な値・点数は invalidGainCurve。失敗した声部の設定は変わりません。複数声部は全件成功した候補だけを渡してください。

制御側で、確認済みの単独音と合成コーラスを同じ絶対フレームに配置します。歌手・版はホストの登録情報です。明示IPAは言語必須、仮名の言語省略は ja。歌手・版・言語・IPA・変換済み音高で照合し、欠落・重複は missingSample / ambiguousSample と声部・音符・単位IDを返し、前の設定を維持します。通常は音符ごとに発音します。BankGate::continuation=true の場合は直前と同じ単位ID・歌詞情報で休符なしの音符に限り、先頭の録音を伸ばします。音符IDは個別に指定します。強さは各音符の開始から約3 msでベロシティ÷127へ直線的に変化し、1〜127以外は invalidNote です。先頭からの音程差とホストのベンドを合成し、語尾まで維持して次の子音開始で解除します。音程差と合成後の値はいずれも±24半音以内、時刻は合計2048点まで。結合不整合は binding、音程差の制限は articulation、合成曲線の制限は plan。再生速度によって音色も変化します。成功後は素材を共有保持し、再生側は render のみ。歌手情報の参照は再準備成功または破棄まで有効で、範囲外は空です。

[録音素材から生成した声部と合成声部の同期](vocal-player.md) · [RecordedEnsemble](../../../../../../../examples/sdk/offline-singing/clap/recorded_ensemble.hpp)

シークやループには FormantTransport を使います。初回IDは1です。制御スレッド1本で同じ周波数・声部ID順の音声を準備し、移動や編集ごとに増加するID（2～UINT64_MAX−3）と絶対開始フレームを渡します。予約は1件です。不要な予約は cancel、使用済みの音声は collect で回収します。音声スレッド1本で任意のシーク位置でブロックを分割し、renderAt にホストのIDと位置を渡します。新しいIDを要求すると以前のIDには戻れません。未準備や位置不一致時は false のため、ホストで無音を出します。開始位置を逃した場合は missed を回収し、新IDで再予約します。ループは開始を含み終端を除く最長60秒で、折り返しはブロック内でも自動です。境界で混合しないため波形が不連続ならクリックの可能性があります。破棄前に両スレッドを停止します。

FormantHandoff は連続再生1回につき1個使います。ホストがプロジェクトと音源を照合し、制御スレッド1本から昇順の正の版番号と切替先頭の絶対フレームを渡します。周波数・声部数・ID順は固定です。accepted だけが所有権を移し、取消や遅延でも版番号は消費します。音声スレッド1本で frame と render を使います。対象ブロック冒頭で予約を確認し、約5 msで滑らかに混合します。遅れた予約は late となり旧音を維持します。cancel は混合決定前のみ成功します。制御側で collect が applied・cancelled・late を返すと未使用の音源を解放し、次の予約が可能です。シークや破棄の前に両スレッドを停止し、位置変更時は再準備します。

FormantEnsemble は1～16声部を入力順に独立したモノラルPCMで返します。声部IDは空でない一意の文字列で、音符IDとMIDIチャンネルは声部間で再利用できます。ホストがテンポ変更を絶対フレームに変換します。最初の先行子音から最終ノートオフまで最長60秒です。startFrame() は最初の発音位置、frame() は次の出力位置です。renderRange は指定位置から指定フレーム数だけを返し、再生位置を変えません。余韻分も必要に応じて長さに含めます。容量と声部間隔は float の個数です。prepare や seek の失敗時は全声部を維持します。失敗した声部は stemId と detail で確認します。render 以外の準備・区間出力・シーク・破棄は制御スレッドで行い、同じインスタンスを並行操作しません。

FormantPhrase は1声部用です。prepareKana は仮名1字を1音符に割り当てます。空白は飛ばしません。prepare は全音符で unitId を省略すると歌詞と同数の音符に順番に割り当てます。ID指定時は全歌詞を使い、同じIDの連続音符では子音を最初だけ発音します。撥音の継続は同じ強さに限ります。音符IDは非負で重複不可。target と off はホストの絶対フレーム、onsetFrames は48 kHz基準です。先行子音が時刻0より前になる場合は pickup で拒否します。失敗時は旧音源と再生位置を維持します。準備・シーク・破棄は制御スレッドで行い、再生中の同一インスタンスを並行更新しません。成功後は frame() から render でモノラルPCMを受け取ります。

制御スレッドで1音節ずつ渡します。ホストが選んだ ipa の1～2トークン、発音歌詞、表示歌詞の順に優先し、指定済みの値が不正でも下位の入力に戻りません。自動変換は言語指定なし・ja・ja-JP の合成済み仮名1字（118字）です。漢字の読み推定は含みません。onsetFrames は48 kHz換算で子音480～14400、母音単独と撥音は0です。std::nullopt なら同じ単位の gateFrames の約1/3を音素別の上限で制限します。子音で480未満は失敗します。ɯ を持たない5母音の例では22字が missingBankPhone になり、発声イベントを生成しません。元の入力は input に残ります。再生とシークが終わるまで音源と戻り値を保持します。

「ん」を音高別の波形でつなぐには NasalRun の第5引数 useKeyTables を true にします。音高が変わると位相を引き継いで約3 msで切り替え、後続子音に向けた変化も継続します。音符間の音程差はベンドの±24半音に含めません。ベンド自体は再生速度を変えるため、フォルマントも動きます。既定の false は従来の移調方式です。ヘッダー利用側は再ビルドしてください。

撥音「ん」はホストが IPA ɴ（U+0274）で指定します。母音表に追加せず、歌手の倍率と減衰指数を使って合成します。連続・単独とも sourceVowel は 0 です。FormantSyllable の後続母音には指定できません。録音素材は選択しません。

読みが「ん」「ン」で音素指定がない場合だけ、後続の音節から linkNasal を呼びます。同じ声部で音符が接する場合、p・b・m の前は両唇音、k・ɡ の前は軟口蓋音に近づけます。先行子音開始までの末尾1/3（最長80 ms）で変化します。明示した ɴ、休符、別チャンネルは変更しません。制御スレッドで毎回新しいイベントと prepare と同じベンド列を渡します。入力不整合や開始位置を計算できない場合は false です。

同じ「ん」を2音以上に伸ばす場合は、ホストで歌詞単位を確認して prepareNasalTies に範囲を昇順で渡します。first は0始まり、count は音符数です。following は直後の子音付き音節で、省略すると鼻音は固定です。既定では先頭の波形を移調するためフォルマントも動きます。元のベンドで先行子音の位置を決め、移調はその位置で解除します。休符をまたぐ指定、声や強さの違い、範囲の重複、合成後の音程差が±24半音を超える場合は false を返し、再生中の設定を維持します。VocalEvent の拡張に伴い参照例を再ビルドしてください。

m・n・l・ɾ・b・d・ɡ（U+0261）では子音から声帯の振動を保ち、vowelFrame() で母音に移り切ります。これら7音のうち、乱数の初期値が変えるのは b・d・ɡ の破裂雑音だけです。

子音と母音は別々のIPA記号で渡します。破擦音は結合記号を含む1トークンです。制御スレッドで子音長を48 kHz基準の480～14,400フレーム、雑音の初期値を整数で指定します。不明な音素、範囲外の長さや音高は std::invalid_argument になります。音節がPCMを所有します。VocalPhrase には母音開始と発音終了の絶対出力フレームを渡し、先行子音を含む frame() から再生します。時刻0より前に発音が必要な場合は準備に失敗します。

ホストで選んだ歌手の母音をMIDIで鳴らす参照例です。ファイルの読み取りと本人性・版の照合はホストが担当します。formant-bank/1 の周波数を行ごとに渡し、共鳴周波数の倍率と倍音の減衰指数を指定します。不正な設定や重複は prepare が std::invalid_argument で拒否します。

準備と破棄は音声スレッド外で行います。発音時にIPA母音1つまたは ɴ を指定し、ブロック内のフレーム位置順にイベントを渡します。失敗時は出力イベントを変更しません。声を切り替えた後も、古い波形を使う発音と余韻が終わるまで古い音源を保持します。プレーヤーの reset 後なら参照は残りません。1チャンネル1声です。

Windows x64 の C++17/20 で母音、ベンド、ペダル、音量、2チャンネルの歌手切替を確認しました。演奏にはPython不要です。下のPython試験は倍音振幅と有声子音の波形（破裂音は破裂前まで）を比較します。自由文の読み上げ、実DAWの締切と聴感は未検証です。

## en

To switch repeatedly between two loaded singers, use LiveTempo::stageSelection with the original vowel ticks. This recalculates pickups for the selected voice. The current singer keeps all CC22 phones of a held note. Replacing a previously used bank with a third one requires a separate plan.

To change singers on the next note, verify program 1 on just the requested channel with LiveResources::prepareAlternate. Select it with LiveTimeline::handoffAlternate at its first MIDI program change. The held note keeps the original voice through CC22. The host authenticates both banks.

VowelSpectrum::mode() reports direct, cached or tracking. For tempo-only edits the CLAP example can share a LiveResources reference to compare singer and bank versions, formants, recorded samples, breaths and playback mode before switching. Keep the reference private in memory. Source verification remains with the host.

For short buffers, the CLAP host can precompute outgoing audio at each checkpoint with prepareHandoffs and use handoffPrepared at the cut. VocalRevisionFade::chain keeps a previous fade audible when two edits overlap. The host must prepare both instances before use.

For a tempo change that alters synthesized consonant duration, prepare another instance and switch with LiveTimeline::handoff in the CLAP example. VocalRevisionFade retains about 5 ms of outgoing audio for repeatable seeks. Two instances are needed during preparation.

When tempo changes during a held note, retimeHeldTargets adjusts the remaining vowel targets in output frames. A pickup already playing retains its vowel arrival. The CLAP host example uses LiveTempo::stageHeld for one raw MIDI note with CC22 changes. Rebuild explicitly timed synthesis rows separately.

Use VocalAction::gestureDepth to adjust marked pitch gestures and accents per channel during playback. Keep scaleCurve and scaleAccent false for fixed data. The CLAP example maps CC23 to a 15 ms transition. Rebuild clients.

To restore a pitch curve or accent, save Slot::expression per row at a shared host rate. Recalculate frames before a rate change. CC22 continuations reject these settings.

For recorded vowels with vibrato, select VowelSpectrum::Mode::tracking. The CLAP example uses live-spectrum/3. Keep the mode and phase choice per row in LiveRecall::Slot::delivery and restore them before activation. The default remains ordinary sample playback. Rebuild C++ clients. Processing deadlines are not guaranteed.

Use VowelSpectrum::Mode::cached to reuse cycles while pitch holds. Pitch changes start with direct summation. Direct mode remains available. Two voices using 11 Japanese recordings processed faster with caching, with deadline misses at 96 kHz in 113-frame calls.

Select VowelSpectrum for pitch changes during playback. Analyze a recording and its vowel marker before activation. Bend and pitch curves drive the vowel oscillator while the consonant retains its duration and resonances are sampled at their original frequencies. Singing naturalness has not been evaluated.

Opt in both recordings for phase matching when joining steady vowels. Playback may skip less than one cycle of the incoming vowel without moving the note. Leave it off for consonants, breath or a nonperiodic attack.

To reuse a steady recorded vowel at a different pitch, call transposeRecordedVowel before playback. The prefix and duration are preserved. The host verifies the singer and bank version and supplies measured tuning. Only monophonic material is supported. This operation cannot change pitch during playback.

Layer vibrato, scoop and fall on the same note. Keep all breakpoints, interpolate each lane linearly and sum in cents. Overlap within one kind is rejected. Accent scales gain separately.

Use time windows for scoop, vibrato and fall. Count host frames from the trigger including pickup. The host example rejects conflicts with authored pitch. One accent per note leaves separate breath playback unaffected. Rebuild after tempo edits.

The example uses [Singing DSP](../../../../sdk/singing-dsp/README.md#en). Even within a note, curve transposition waits for the vowel.

live_score.py binds timed IPA by note and lyric unit IDs in one OSTF 6.0.0 voice and clip. Missing note IDs require a unique same-voice link. Text and reading remain separate. Each note accepts one curve in cents. Step holds the previous value. Linear interpolation follows ticks, splitting at tempo changes. The host restores curves before playback.

LivePhrase accepts contiguous IPA units within each monophonic note. Give absolute ticks for attack, vowel and exclusive end. For vowels alone use equal attack and vowel ticks. The first consonant may precede or start on the beat. Later units continue the held key. Rebuild prepared units after tempo edits that change durations. No recording stretch or score ID resolution.

Set a starting pitch offset and duration per program and lyric row. At −200 cents for 960 frames the note rises a whole tone in 20 ms. This replaces automatic glide and adds to bend. live-entry/1 excludes incoming pickups. Select live-entry/2 to preserve the onset and start the curve at the vowel. Recorded pre aligns the beat and vowel starts the curve. The host saves the settings and restores them after lyric preparation.

Overlap a different key on a held channel to slide in semitones from the current pitch. Interruptions start at the current point and bend adds separately. Released and pedal-only notes cannot initiate a slide. The CLAP example skips program changes and incoming pickups. CC22 vowel changes retain the slide. Off by default, restored by the host.

To connect across key-up, set a window per channel. The example allows 3 ms, or 12 ms for incoming notes up to 150 ms. Slides last at most 22 ms and at most a quarter of the known gate. Only pitch is remembered across the gap, with no added sound. Released notes are excluded by default.

Prepare consecutive units at the same pitch for changes within a held note. CC22 is optional and off by default in this example. Send the held key (36–96) as the value on an enabled channel. Continue with the original singer, pitch bend and level. Program changes affect the next note-on. A wrong key, exhausted row, ended voice or pedal-only hold is rejected without advancing lyrics. status gives last-block counts. The setting is outside clap.state. LiveRecall enables channels containing CC22 and uses vowel targets with pickup compensation. Direct MIDI triggers at the start of the phone.

Assign melody and harmony to separate MIDI channels. Use perChannel to concatenate their event lists. The table is a calculated example. Channel 2 starts 960 frames earlier to align the vowel targets. After pickup compensation, reversed order within a channel returns order and system messages return unavailable. Merge channels by dispatch frame and preserve input order at ties. Use the same mode for tempo edits. The default timeline checks global order. Output is a mono mix.

LiveRecall::restore prepares a fresh inactive instance after clap.state load. Supply host-owned lyric rows, banks and breaths indexed by channel minus one and program 0/1. Pin all used slots. Use one shared base synth bank, alternateSynth for a second synth, or one recording per lyric row. Note-on ticks target vowels with advance48 zero. The host adapter looks up the selected pickup. Schedule program changes before pickups. Each channel shares one lyric cursor and must match keys and counts exactly. Supports notes, program change, bend, CC11/20/21/22/64 and zero CC120/123. On failure inspect channel, program and zero-based row (UINT32_MAX if absent), then discard the partially prepared candidate. Only success publishes output events. Use LiveTempo::prime to validate mapped order and duration.

clap.state saves explicit pins only. Pin every required slot before saving. Save on the main thread. Load and read while inactive on the main thread. Successful load replaces all requirements, failure keeps the previous table. read returns zero for an unpinned slot, UINT32_MAX on error or the required source kind. Copy strings before mutation or destruction. The host separately restores lyrics, banks, recordings, breath assets, MIDI program changes and position. Activation rejects unresolved requirements. Hosts verify asset contents.

Optional live-voice-match/1 checks a host selection on the main thread while inactive. Match synth or recorded kind plus nonempty singer ID, bank ID and their versions as exact UTF-8 bytes per channel 1–16 and program 0/1. check only compares. pin copies matching requirements. Bits 1–16 may combine. Values 32 and above are individual errors. Always inspect results because failed pins retain previous requirements. Pins survive deactivation. A replacement or removal that no longer matches blocks the next activation until restored, successfully repinned or explicitly unpinned. Unpinned slots remain unrestricted. Hosts verify asset contents and provenance separately.

Construct LiveTimeline once per activation. With an end tick and packetFrames zero, resolve lengths in input order, including program changes on the same frame. Index by channel minus one, program 0/1 and inhale 0 or exhale 1. Zero means unbound and UINT32_MAX means unavailable program. Prime and apply check missingProgram, missingBreath, packetTooShort and lengthMismatch for a conflicting explicit value. Check collect even after a successful post. Older plug-ins without the query require explicit lengths. Failed queries or wrong rates return noInventory. The host still verifies singer identity.

Columns give host frames for onset, tempo step, fade and first silent frame. Append exclusive tick breathEnd and the bound 48 kHz packetFrames to LiveTempo::Event. Both zero preserve raw MIDI. Use positive CC20/21 with advance48 zero. breathFrames rounds endpoints before rounding the source length upward. Durations no longer than the roughly 3 ms fade return breathTooShort, insufficient PCM packetTooShort. Later CC20/21, CC120/123 or program changes inside the same channel interval return breathConflict. Adjacent gates are allowed. Limit 10 s and 4096 events including generated stops. Tempo edits retime the end at unchanged playback speed. Moving an already dispatched stop returns changedPast.

For separate breaths prepare the lines first while inactive. The host checks singer and bank versions. Each live-program-breaths/1 bind replaces both directions for one program or neither on failure. First success discards shared bindings on this channel. Missing packets (nullptr and zero) never borrow another singer. Read missing immediately after process. Bits 1 and 2 flag program 0 inhale and exhale, 4 and 8 program 1. Same-frame events follow input order. Changing program fades only air over about 3 ms. Replacing the base line invalidates both pairs, replacing the alternate invalidates only its pair and selecting a synth bank invalidates affected base synth pairs. Clear both with clear to return to shared mode.

**live-breaths/1**

Bind zero-origin OSTFPCM1 (48 kHz mono PCM16, 2–480000 frames) per channel 1–16 while deactivated. Each bind copies one packet, preserves that slot on failure and accepts nullptr plus zero to clear. Only bound CC20 (inhale) and CC21 (exhale) start breaths. Values 1–127 set linear level. Zero fades only air over about 3 ms. One shared breath per channel, last trigger wins across program changes. Bindings persist. Hosts choose duration and singer, and must avoid doubling baked breaths. No automatic generation or tempo stretching.

For seeks and loops capture transportPass() at request time and pass it to postFor, including retries. Stop, clock errors, re-prime, jumps and wraps invalidate earlier jobs. The next poll rejects them and collect returns transportChanged. Call discontinuity() on the audio thread before polling for a restart invisible in the frame clock. Pass IDs are local to one timeline. Legacy post does not check them.

Use one LiveTempoQueue per activation. One worker calls post, cancel and collect. One audio thread polls without waiting. An unread result keeps the slot busy. For future, split and poll again at the indicated frame. Late edits return notAligned and keep the old performance. If cancellation fails, collect or retry while pending. Resolve pending requests before revisiting positions on seek or loop. Destroy on the worker after both sides stop.

For a scheduled tempo step, stage on a worker and transfer the Edit pointer exclusively via a synchronized host queue. Split at a shared frame in both maps and apply between blocks. Wrong revision or rate (stale), wrong position (notAligned), or different MIDI times, bytes or order strictly before the split (changedPast) leave playback unchanged. On success use the new revision from the split, discard later anchors and replace the last slot if full. Return Edit to the worker before reuse or destruction.

LiveTempo accepts up to 256 strictly ordered step segments starting at zero, with rational BPM from 1 to 1000. Sum exact fractions and round ties to even once. Unrepresentable 64-bit intermediates return overflow. Supply the selected pickup as advance48 in 48 kHz frames. Rescale and subtract it from the rounded target. The host compensates for pitch bends. By default, reversed event order returns order. A pickup before origin zero consumes another checkpoint. No continuous ramps.

LiveTimeline runs in an independent host. Dedicate one processing instance per activation with minimum block 1 and maximum at least 256. Prime offline on the audio thread with tempo-mapped absolute MIDI frames in stable order (4096 events max) and up to eight checkpoints including the origin within 60 seconds. Include loop starts to reduce replay. Use CLAP seconds and split at clock changes inside a block. Re-prime with a new revision for edits outside apply. Stop, missing clock, invalid loop, stale state or excessive replay mutes the whole block. Default discarded work is at most 2048 frames per output block. Add anchors or re-prime on tooFar.

Call live-seek/1 on the audio thread between process calls. At a note boundary position resets all voices and controllers and sets all 16 zero-based next cursors (end allowed) and prepared programs. For held audio capture saves state before the next sample. Restore and resend the matching MIDI. The host labels frames and revisions. Eight instance-local slots survive reset but expire on overwrite or deactivation. Never serialize tokens. Invalid positions or mismatched labels return false without changing state. Replay from an earlier checkpoint for uncaptured frames.

Prepare two voices per channel while inactive. Register the base line (0), then program 1 with either a synth bank or identity and recordings. Match length, keys, language fields and resolved IPA. Query pickup separately per program. MIDI Program Change 0 or 1 selects subsequent attacks at the shared lyric cursor. Equal offsets use input order. Held notes keep their voice. status returns selection and last-block rejection count. Unavailable numbers keep the selection. Reset and activation select 0. Replacing the base line clears 1.

For live-recordings/1, supply one host-verified, tuned 48 kHz OSTFPCM1 packet per ordered unit. While inactive the instrument checks singer and bank IDs and versions, language, IPA and key and copies the audio. pickup=-1 adopts pre, otherwise match it exactly. Kana defaults to ja. Explicit IPA needs a language. Missing, mismatched or invalid entries report row and reason and retain the prior line. The host authenticates metadata. Synthetic bank edits leave recorded channels intact. Clear with zero rows via live-lyrics/1. Timings below cover held synthetic vowels only.

Register channel 1–16 lines while inactive, up to 1024 units total. Explicit IPA overrides reading and display kana. A positive matching note-on starts the onset and advances one row. Automatic pickup requires -1 and planned gate_frames at 48 kHz. Schedule early for vowel alignment, accounting for rate and bends. Failure preserves the line and reports a zero-based failed row or UINT32_MAX. progress reports the cursor and last-block mismatch and exhaustion counts. Neither advances. Reset and activation rewind. Zero rows restores the channel default. Bank changes rebuild lines.

Standalone CLAP example. Standard MIDI defaults to /a/ on every channel. While inactive, the optional example extension accepts singer and bank IDs and versions, 5–9 formant rows, timbre controls and 16 IPA nuclei. Inputs are borrowed for the call. Invalid selections return false and retain the voice. One note per channel. Out-of-range attacks are counted and dropped. Unsupported controls are ignored. Excess events or invalid timestamps silence and reset the player. Reapply on reload. The table measures one independent host run holding two notes. No DAW timing guarantee.

For a singer edit, publishSwitch inherits the loop and live levels. Split at first on the intended pass and start the new ID there. A different cursor gives missed. The 5 ms fade spans wraps, keeping the ticket pending and further submissions busy. Requesting a newer seek ID ends the remaining fade early. Collect the applied switch, publish the seek and mute on the host until ready.

For FormantTransport, publishWithLevels sets 0..1 per plane in output order from the first sample of a new run. Empty or plain publish restores unity. Wrong count or value returns invalidLevels without taking ownership. renderAtWithExpression uses the event rules below. Prepared curves follow song position. Controller ramps follow output time across wraps and plain renderAt calls. Invalid batches do not claim a pending run.

Map each stem ID to a fixed output plane for one continuous run. Pass up to 2048 events to renderWithExpression on the audio thread, sorted by zero-based block offset, one per zero-based plane per offset. Keep input separate from output. Linear gain 0..1 starts at unity and scales the mix after prepared curves and singer crossfade. Each event ramps from the current level over 3 ms starting at its frame. Plain render carries the level forward. Invalid events return false without touching output, cursor or queue. Resend levels on a new run.

After preparation and before publication, set one curve per stem ID. Multiply recorded, synthetic or verified playback by linear gain 0..1 at up to 2048 strictly increasing absolute host frames. Interpolate linearly, hold both endpoints outside the span and advance even when muted. Empty input or successful re-preparation clears automation. Unknown ID returns invalidId. Duplicate or reversed frames, invalid gains or excessive points return invalidGainCurve. Failure preserves that stem. Publish a multi-stem candidate only after every edit succeeds.

On the worker, align registered samples and a synthesized harmony in absolute frames. The host vouches for singer and version. Explicit IPA requires language, kana defaults to ja. Match singer, version, language, IPA and tuned key exactly. missingSample / ambiguousSample identify stem, note and unit and preserve the previous plan. By default each note attacks. BankGate::continuation=true holds the first recording across contiguous notes with distinct note IDs, identical unit ID and lyric fields. At each change ramp linearly to velocity/127 over 3 ms. Outside 1..127 gives invalidNote. Add the interval from the first key to host bends through release and reset that interval at the next pickup. Mismatch gives binding, intervals outside ±24 semitones give articulation. Combined pitch beyond ±24 or over 2048 distinct frames gives plan. Playback speed affects timbre. The plan retains samples. Only render on the callback. Borrowed singer views expire on successful replacement or destruction and are empty out of range.

[Sync a rendered recording with a synthesized stem](vocal-player.md) · [RecordedEnsemble](../../../../../../../examples/sdk/offline-singing/clap/recorded_ensemble.hpp)

Use FormantTransport for seeks and loops. Start at ID 1. One worker publishes the same rate and ordered stem IDs with increasing IDs (2 through UINT64_MAX−3) and absolute start frames. One request fits. Cancel obsolete tickets or collect completed ones. One audio thread splits blocks at arbitrary seeks and passes the requested ID and host position to renderAt. Requesting a newer ID fences older runs. On false, silence the output. Collect missed and resubmit a new ID if the start was missed. Half-open loops up to 60 s wrap inside blocks. Exact cuts can click at discontinuous boundaries. Stop both threads before destruction.

Use one FormantHandoff per continuous run. The host verifies project and singer bindings. One worker publishes increasing positive revisions and absolute switch frames with fixed rate, stem count and ID order. Only accepted moves ownership and spends a revision even if cancelled or late. One audio thread calls frame and render. Each block checks the queue at entry and mixes over about 5 ms. Late edits retain the old audio. Cancellation wins only before the mix decision. Worker collect reclaims storage on applied, cancelled or late and enables the next request. Stop both threads before destruction or a seek and rebuild after repositioning.

FormantEnsemble returns 1–16 mono planes in input order. Use unique nonempty stem IDs. MIDI channels and note IDs may repeat across stems. The host converts tempo changes to absolute frames. Allow at most 60 s from earliest pickup to last note-off. startFrame() is the earliest attack and frame() is the next output position. renderRange returns exactly the requested frames without moving playback. Include release time when needed. Capacity and stride count floats. Failed prepare or seek preserves all lanes. Inspect stemId and detail on phrase failure. Run preparation, range export, seek and destruction on a worker, never concurrently with render on the same instance.

Use one FormantPhrase per lane. prepareKana maps one supported kana per note without skipping spaces. For prepare, omit all unit IDs for equal-count positional mapping or bind every unit by ID. Contiguous notes sharing an ID repeat only the nucleus. Tied nasals require equal velocity. Note IDs must be unique and nonnegative. target and off are absolute host frames, onsetFrames uses 48 kHz. Negative pickup time returns pickup. Failure retains the old bank and position. Prepare, seek and destroy on a worker. Never update the same lane during render. After success render mono PCM from frame().

Use one syllable per worker call. A host-selected ipa variant (1–2 tokens) overrides pronunciation, which overrides text. Invalid explicit data stops resolution. Automatic conversion accepts one precomposed kana (118 forms) with absent language, ja or ja-JP. No kanji inference. At 48 kHz supply 480–14400 onsetFrames for consonants or zero for isolated vowels and nasals. With std::nullopt the pickup uses about one third of gateFrames at 48 kHz, capped by phone. Consonants below 480 fail. The five-vowel bank lacks ɯ so 22 forms report missingBankPhone. Failure retains input and produces no playable event. Keep the bank and result through playback and seek.

Set the fifth NasalRun field useKeyTables to true for pitch-specific loops. A key change carries oscillator phase through a 3 ms crossfade and continues the nasal transition. Key intervals do not consume the ±24 semitone bend range. Bends still move formants by changing playback speed. The default false keeps transposition. Rebuild header consumers.

Use IPA ɴ (U+0274) for a moraic nasal. Its tone uses bank scale and slope without an extra vowel row. Set sourceVowel to 0 for connected and isolated notes. FormantSyllable rejects it as a following vowel. No recording selection.

Call linkNasal on the following syllable for readings ん or ン without phonetic overrides. Adjacent notes in one lane approach labial before p b m or velar before k ɡ over the last third before the pickup, capped at 80 ms. Explicit ɴ, rests and other channels stay neutral. Use a fresh event and the same bends as prepare on the worker. Inconsistent inputs or an impossible pickup return false.

For a single lyric unit spanning two or more notes pass ordered NasalRun entries to prepareNasalTies. Use zero-based first and a note count. Supply the next CV as following or omit it for a fixed nasal. By default, transposing the first loop also shifts formants. Host bends determine the pickup where transposition ends. A rest within a run, a bank or gain change, overlapping runs or combined offsets beyond ±24 semitones return false and preserve the old plan. Rebuild the example for the extended VocalEvent.

For m n l ɾ b d ɡ (U+0261), voicing continues into the fully open vowel at vowelFrame(). Among these seven, the seed affects only the burst of b d ɡ.

Pass separate IPA tokens. Each affricate includes the tie bar in one token. On the control thread supply 480–14,400 source frames at 48 kHz and an integer noise seed. Unknown phones, invalid lengths or keys throw std::invalid_argument. The syllable owns its PCM. Give VocalPhrase absolute output frames for vowel and note-off. Render from frame() including the pickup. Preparation fails if the attack would precede frame zero.

Play host-selected IPA vowels from MIDI. The host reads and authenticates bank resources and versions. Supply formant-bank/1 frequency rows, resonance scale and harmonic rolloff exponent. Invalid or duplicate entries throw std::invalid_argument during prepare.

Prepare and destroy banks outside the audio thread. Supply one vowel or ɴ per positive note-on and sort events by frame offset within the block. Failure leaves the event unchanged. Retain old banks through all active voices and tails or player reset. Use one voice per channel.

Windows x64 C++17/20 tests cover vowels, bend, pedal, expression and two-channel singer changes. Playback needs no Python. The separate Python test checks harmonics and voiced onsets (stops up to burst onset). Free-text conversion, DAW deadlines and listening quality remain unverified.

## es

Para alternar entre dos voces cargadas, use LiveTempo::stageSelection con las posiciones originales de las vocales. Se recalculan las anticipaciones. CC22 conserva la voz de la nota sostenida. Sustituir una voz ya utilizada por una tercera exige otro plan.

Para cambiar de cantante en la próxima nota, compruebe el programa 1 del canal con LiveResources::prepareAlternate. Use LiveTimeline::handoffAlternate en su primer cambio MIDI. La nota sostenida conserva su voz con CC22. El anfitrión verifica ambos bancos.

VowelSpectrum::mode() indica direct, cached o tracking. Al editar solo el tempo, el ejemplo CLAP permite compartir LiveResources para comparar versiones de voz y banco, formantes, muestras, respiraciones y modo. Mantenga la referencia privada en memoria. El anfitrión verifica el origen.

Para bloques cortos, prepare las continuaciones de cada punto con prepareHandoffs y use handoffPrepared en el ejemplo CLAP. VocalRevisionFade::chain conserva la transición anterior cuando dos cambios se solapan. Prepare ambas instancias antes del uso.

Si el cambio de tempo altera la duración de una consonante sintetizada, prepare otra instancia y use LiveTimeline::handoff en el ejemplo CLAP. VocalRevisionFade conserva unos 5 ms del audio anterior para reproducir la transición al saltar. La preparación requiere dos instancias.

Si cambia el tempo de una nota sostenida, retimeHeldTargets reajusta las vocales restantes en muestras de salida. Una consonante ya iniciada conserva la llegada de su vocal. LiveTempo::stageHeld admite una nota MIDI con CC22 en el ejemplo CLAP. Prepare de nuevo las filas de síntesis con tiempos explícitos.

VocalAction::gestureDepth ajusta por canal los gestos de altura y acentos seleccionados durante la reproducción. Deje scaleCurve y scaleAccent desactivados para datos fijos. El ejemplo CLAP aplica CC23 en unos 15 ms. Recompile el cliente.

Guarde curvas de altura y acentos por fila en Slot::expression. Use la misma frecuencia de muestreo en todas las voces y recalcule las posiciones si cambia. No se admite en continuaciones CC22.

Para vocales grabadas con vibrato se puede usar VowelSpectrum::Mode::tracking y live-spectrum/3 en el ejemplo CLAP. Guarde el modo y la alineación de fase por fila en LiveRecall::Slot::delivery y restáurelos antes de activar. Por defecto se reproduce la muestra normal. Recompile el cliente C++. No se garantizan plazos.

VowelSpectrum::Mode::cached reutiliza ciclos al mantener la altura. Al cambiarla se vuelve al cálculo directo, que sigue disponible. En dos voces con 11 grabaciones japonesas bajó el tiempo de proceso. Hubo retrasos a 96 kHz con bloques de 113.

Use VowelSpectrum para cambios de tono durante la reproducción. Analice la grabación con la marca de inicio de vocal antes de activar. Las curvas y la rueda de tono controlan la vocal conservando la duración de la consonante y buscando mantener las resonancias. No se ha evaluado la naturalidad.

Active el ajuste de fase en ambas grabaciones al enlazar vocales periódicas. Se puede omitir menos de un ciclo al inicio de la segunda sin desplazar la nota. Desactívelo para consonantes, respiraciones o ataques no periódicos.

Para reutilizar una vocal estable a otra altura, llame a transposeRecordedVowel antes de reproducir. Se conservan el inicio y la duración. El anfitrión verifica cantante y versión del banco y aporta la afinación medida. Solo admite material monofónico y no cambia la altura durante la reproducción.

Combine vibrato, entrada ascendente y caída en una nota. Se conservan los puntos de cada técnica y se suman los valores en cents tras interpolarlos linealmente. Se rechazan intervalos superpuestos del mismo tipo. El acento regula la ganancia por separado.

Asigne intervalos de entrada ascendente, vibrato y caída en cuadros desde el ataque, incluida la consonante anticipada. El ejemplo rechaza conflictos con el tono escrito. Un acento por nota no altera la respiración separada. Vuelva a preparar al cambiar el tempo.

El ejemplo usa [Singing DSP](../../../../sdk/singing-dsp/README.md#es). La curva espera a la vocal incluso dentro de una nota.

live_score.py enlaza IPA con tiempos por identificador de nota y unidad en una voz y un clip OSTF 6.0.0. Si falta la nota se exige un enlace único de la misma voz. Se conservan texto y lectura por separado. Se admite una curva en cents por nota. Step mantiene el valor y linear interpola en ticks con divisiones en cambios de tempo. El anfitrión restaura las curvas antes de reproducir.

LivePhrase recibe unidades IPA contiguas dentro de cada nota monofónica. Indique en ticks absolutos el inicio, la vocal y el fin exclusivo. Para una vocal sola iguale los dos inicios. La primera consonante puede anticiparse al pulso o coincidir con él. Las demás unidades mantienen la tecla pulsada. Vuelva a preparar el material si el tempo cambia las duraciones. No estira grabaciones ni resuelve identificadores.

El anfitrión define el desvío inicial por programa y fila de letra. Con −200 cents y 960 cuadros la nota sube un tono en 20 ms. Sustituye el portamento automático y se suma a la inflexión. live-entry/1 excluye anticipos. live-entry/2 conserva la consonante e inicia la curva en la vocal. En grabaciones, pre alinea el pulso y vowel inicia la curva. El anfitrión guarda los ajustes y los restaura tras preparar la letra.

Al superponer otra tecla en el mismo canal, el tono se desliza en semitonos desde su valor actual, incluso al interrumpir la curva. La inflexión se suma aparte. Se excluyen teclas liberadas o sostenidas solo por pedal. El ejemplo CLAP omite cambios de programa y anticipos entrantes. CC22 conserva la curva entre vocales. Desactivado por defecto, el anfitrión restaura el ajuste.

El anfitrión puede permitir una pausa por canal. El ejemplo admite 3 ms o 12 ms si la nota entrante dura hasta 150 ms. El deslizamiento dura como máximo 22 ms y un cuarto de la duración conocida. Solo se recuerda la altura al soltar la tecla, sin añadir audio. Por defecto no se enlazan notas tras soltar la tecla.

Prepare unidades consecutivas de la misma altura. CC22 es opcional y se inicia desactivado. En el canal habilitado envíe la tecla pulsada (36–96) como valor. Se mantienen cantante, bend y nivel. El cambio de programa rige desde el siguiente inicio de nota. Una tecla distinta, letra agotada, voz terminada o sostenida solo por pedal no avanza la letra. status informa del último bloque. clap.state no guarda esta opción. LiveRecall activa canales con CC22 y compensa el anticipo desde el objetivo vocálico. Con MIDI directo envíe al inicio del sonido.

Asigne melodía y armonía a canales MIDI distintos y use perChannel para concatenar sus eventos. La tabla es un ejemplo calculado. El canal 2 empieza 960 cuadros antes para alinear las vocales. Tras compensar el ataque, una inversión dentro del canal devuelve order y los mensajes de sistema devuelven unavailable. Se combinan los canales por cuadro de envío, conservando el orden de entrada en empates. Use el mismo modo al editar el tempo. El modo predeterminado timeline verifica el orden global. La salida es una mezcla mono.

LiveRecall::restore prepara una instancia nueva e inactiva tras cargar clap.state. El anfitrión aporta letras, bancos y respiraciones por canal menos uno y programa 0/1. Fije los programas usados con pin. Use banco base común, alternateSynth para otra voz o una grabación por unidad. Los ticks de inicio indican la vocal con advance48 cero. Se consulta el anticipo de cada voz. Cambie el programa antes del ataque. El cursor de letra se comparte por canal. Deben coincidir notas y cantidades. Se admiten notas, programa, bend, CC11/20/21/22/64 y CC120/123 a cero. Si falla, consulte channel, program y row desde cero (UINT32_MAX si no procede) y descarte la instancia. Solo el éxito cambia la salida. Compruebe orden y duración con LiveTempo::prime.

clap.state guarda solo requisitos fijados con pin. Fije cada programa necesario antes de guardar. Guarde en el hilo principal. Cargue y consulte con read en el mismo hilo con el instrumento desactivado. Una carga correcta reemplaza todos los requisitos y un fallo conserva los anteriores. read devuelve cero sin requisito, UINT32_MAX por error o el tipo de fuente. Copie las cadenas antes de modificar o destruir la instancia. El anfitrión verifica y restaura letras, bancos, grabaciones, respiraciones, programas MIDI y posición. Si faltan requisitos se rechaza la activación.

live-voice-match/1 es opcional. Con el instrumento desactivado, el hilo principal comprueba por canal 1–16 y programa 0/1 el tipo sintético o grabado, cantante, banco y versiones en bytes UTF-8 no vacíos. check solo compara. pin copia requisitos coincidentes. Los bits 1–16 se combinan. Desde 32 son errores individuales. Revise el resultado porque un fallo conserva el requisito anterior. Tras desactivar, los requisitos persisten. Si cambia o falta la voz, la próxima activación falla hasta restaurarla, repetir pin con éxito o quitar el requisito con unpin. Los programas sin requisito quedan libres. El anfitrión verifica contenido y procedencia.

Cree LiveTimeline por activación. Con tick final y packetFrames cero se comprueban las longitudes en orden de entrada, incluso al cambiar de programa en el mismo cuadro. Índices por canal menos uno, programa 0/1 e inspiración 0 o espiración 1. Cero significa sin paquete y UINT32_MAX sin programa. prime y apply detectan missingProgram, missingBreath, packetTooShort y lengthMismatch si difiere el valor explícito. Consulte collect tras enviar. Los complementos sin consulta requieren longitudes explícitas. Una consulta fallida o frecuencia incorrecta devuelve noInventory. El anfitrión verifica la identidad del cantante.

La tabla indica cuadros de inicio, cambio de tempo, fundido y primer silencio. Añada a LiveTempo::Event el tick final exclusivo breathEnd y packetFrames del paquete a 48 kHz. Ambos a cero conservan el MIDI original. Use CC20/21 positivo sin adelanto. breathFrames redondea los extremos y luego hacia arriba la longitud de origen. Si no supera el fundido de unos 3 ms devuelve breathTooShort y si falta PCM, packetTooShort. Otros CC20/21, CC120/123 o cambios de programa posteriores dentro del intervalo del mismo canal devuelven breathConflict. Se permiten intervalos contiguos. Máximo 10 s y 4096 eventos incluidas las paradas. El tempo modifica el final sin variar la velocidad de reproducción. Mover una parada ya enviada devuelve changedPast.

Para separar respiraciones prepare las líneas con el instrumento desactivado y verifique cantante, banco y versiones. Cada bind de live-program-breaths/1 actualiza ambos sentidos de un programa o conserva ambos si falla. El primero elimina las asignaciones comunes del canal. Sin paquete (nullptr y cero) no se usa otro cantante. Consulte missing justo después de process. Los bits 1 y 2 indican inspiración y espiración del programa 0, 4 y 8 del 1. En el mismo cuadro se respeta el orden de entrada. El cambio apaga solo el aire en unos 3 ms. Cambiar la línea base invalida ambos pares, la alternativa solo su par y el banco sintético los pares base sintetizados afectados. clear borra ambos y vuelve al modo común.

**live-breaths/1**

Con el complemento desactivado asigne OSTFPCM1 de origen cero (48 kHz mono PCM16, 2–480000 cuadros) por canal 1–16. Cada llamada copia un paquete, conserva la asignación si falla y acepta nullptr y cero para quitarla. Solo los controles asignados CC20 (inspiración) y CC21 (espiración) inician aire. Valores 1–127 fijan el nivel lineal. Cero apaga solo el aire en unos 3 ms. Un sonido de aire por canal, prevalece el último. Las asignaciones persisten al cambiar programa. El anfitrión elige cantante y duración y evita duplicar respiraciones grabadas. Sin generación automática ni ajuste de duración al tempo.

Para saltos y bucles capture transportPass() al solicitar el cambio y páselo a postFor incluso al reintentar. Tras parada, error de reloj, nueva preparación, salto o vuelta, el siguiente poll rechaza solicitudes anteriores y collect devuelve transportChanged. Si el reinicio no cambia el cuadro, llame a discontinuity() en el hilo de audio antes de poll. El identificador solo vale en la misma línea temporal. El método post anterior no lo verifica.

Use una LiveTempoQueue por activación. Un hilo auxiliar llama a post, cancel y collect. Un hilo de audio llama a poll sin esperar. Un resultado pendiente mantiene la plaza ocupada (busy). Con future divida y consulte de nuevo en ese cuadro. Una edición tardía devuelve notAligned y conserva la interpretación anterior. Si falla cancel, recoja el resultado o vuelva a intentarlo mientras siga pendiente. Resuelva solicitudes antes de volver a una posición por salto o bucle. Destruya la cola en el hilo auxiliar tras detener ambos hilos.

Prepare el cambio de tempo con stage en un hilo auxiliar. Pase el puntero Edit por una cola sincronizada con acceso exclusivo. Divida en un cuadro común y ejecute apply entre bloques. Una revisión o frecuencia distinta (stale), otra posición (notAligned) o diferencias MIDI de tiempo, datos u orden anteriores al corte (changedPast) mantienen la reproducción anterior. Al aceptar use la nueva revisión desde el corte y descarte capturas posteriores. Si se llena la tabla se sustituye la última captura. Devuelva Edit al hilo auxiliar para reutilizarlo o liberarlo.

LiveTempo admite hasta 256 tramos constantes ordenados desde cero, con BPM racionales de 1 a 1000. Suma fracciones y redondea una vez al par. Si el cálculo excede 64 bits devuelve overflow. advance48 se expresa en cuadros a 48 kHz, se convierte y se resta del destino redondeado. El anfitrión compensa el bend. Por defecto una inversión temporal devuelve order. Un ataque anterior al origen cero consume otra captura. Sin rampas continuas.

LiveTimeline se ejecuta en el anfitrión. Dedique una instancia por activación, mínimo 1 y máximo al menos 256 cuadros. Prepare fuera de tiempo real en el hilo de audio hasta 4096 eventos MIDI en cuadros absolutos ya ajustados al tempo y ocho posiciones en 60 segundos incluido el inicio. Incluya comienzos de bucle. Use segundos CLAP y divida el bloque al cambiar el reloj. Para cambios fuera de apply repita prime con otra revisión. Parada, reloj ausente, bucle inválido, revisión obsoleta o exceso de cálculo silencian todo el bloque. El límite predeterminado es 2048 cuadros descartados por bloque. Añada posiciones o repita prime si recibe tooFar.

Use live-seek/1 en el hilo de audio entre llamadas a process. Al inicio de nota position reinicia voces y controles y fija los 16 índices desde cero (incluido el final) y programas preparados. Para audio sostenido capture guarda el estado antes de la muestra siguiente. Use restore y reenvíe el MIDI correspondiente. El anfitrión etiqueta cuadros y revisiones. Ocho ranuras por instancia sobreviven a reset y caducan al sobrescribir o desactivar. No guarde los identificadores en disco. Posiciones o etiquetas incorrectas devuelven false sin modificar el estado. Para cuadros no guardados reproduzca desde una captura anterior.

Prepare dos voces por canal en reposo. Registre la línea base (0) y luego el programa 1 con banco sintético o identidad y grabaciones. Deben coincidir longitud, notas, idioma e IPA resuelto. Consulte pickup por programa. El cambio MIDI 0 o 1 afecta los ataques siguientes y conserva el cursor. A igual instante rige el orden de entrada. Las notas sostenidas conservan la voz. status indica selección y rechazos del bloque. Un número no disponible conserva la selección. Reiniciar o activar selecciona 0. Reemplazar la línea base elimina 1.

Para live-recordings/1, entregue un paquete OSTFPCM1 afinado y verificado a 48 kHz por unidad en orden. Con el instrumento inactivo se comprueban ID y versión del cantante y banco, idioma, IPA y tono y se copia el audio. pickup=-1 usa pre, otro valor debe coincidir. Kana usa ja por defecto, IPA explícito requiere idioma. Ausencias, diferencias o errores devuelven fila y motivo sin alterar la línea. El anfitrión autentica los datos. Cambiar el banco sintético conserva la grabación. Borre con cero filas en live-lyrics/1. Tiempos solo para vocales sintéticas sostenidas.

Registre las líneas por canal 1–16 con el instrumento desactivado, hasta 1024 unidades en total. IPA tiene prioridad sobre lectura y kana visible. Cada ataque positivo coincidente inicia la consonante y avanza una fila. Use -1 y gate_frames a 48 kHz para duración automática. Adelante el ataque según frecuencia y bend para alinear la vocal. Un error conserva la línea e indica la fila desde cero o UINT32_MAX. progress informa posición, discrepancias y agotamiento del bloque sin avanzar por esos fallos. Reiniciar o activar vuelve al inicio. Cero filas restaura la vocal. Cambiar el banco reconstruye las líneas.

Ejemplo CLAP independiente. MIDI usa /a/ por defecto. Con el instrumento desactivado, la extensión opcional acepta ID y versiones de cantante y banco, 5–9 filas de formantes, timbre y 16 núcleos IPA. Los datos se prestan durante la llamada. Una selección inválida devuelve false y conserva la voz. Una nota por canal. Se cuentan y omiten ataques fuera de rango y se ignoran controles no admitidos. Exceso de eventos o tiempos inválidos silencian y reinician el motor. Reaplique al recargar. La tabla mide una ejecución con dos notas en un anfitrión de prueba. Sin garantía de plazos en DAW.

Para cambiar de cantante, publishSwitch conserva el bucle y los niveles en vivo. Divida el bloque en first en la vuelta elegida e inicie el ID nuevo allí. Otra posición da missed. El fundido de 5 ms cruza el bucle y mantiene pending y busy para nuevas solicitudes. Un ID de salto mayor acorta el fundido. Use collect, publique el salto y silencie la salida hasta que esté listo.

En FormantTransport, publishWithLevels aplica 0..1 por plano en orden desde la primera muestra. Una lista vacía o publish restablece la unidad. Una cantidad o valor incorrecto devuelve invalidLevels sin tomar posesión. renderAtWithExpression usa las reglas siguientes. Las curvas siguen la canción, las rampas siguen el tiempo de salida incluso en bucles y llamadas a renderAt. Los eventos no válidos conservan la solicitud pendiente.

Asigne cada ID a un plano fijo durante la reproducción. En audio, pase a renderWithExpression hasta 2048 eventos ordenados por posición en el bloque, uno por plano y posición. Ambos índices empiezan en cero. Separe entrada y salida. La ganancia lineal 0..1 comienza en 1 y se aplica tras las curvas y la transición de cantante. La rampa de 3 ms parte del nivel actual en el cuadro indicado. render conserva el nivel. Los eventos no válidos devuelven false sin cambiar salida, posición ni cola. Reenvíe los niveles al reiniciar.

Tras preparar y antes de publicar, ajuste una curva por ID de pista. Multiplique grabaciones, síntesis o audio verificado por ganancias de 0 a 1 en hasta 2048 cuadros absolutos estrictamente crecientes. Interpole linealmente, mantenga los extremos y avance incluso en silencio. Una lista vacía o una nueva preparación correcta borra la curva. ID desconocido devuelve invalidId. Tiempos repetidos o invertidos, valores o cantidad no válidos devuelven invalidGainCurve. Se conserva la pista fallida. Publique solo si todos los cambios tienen éxito.

En el hilo auxiliar, alinee muestras y armonía sintética en cuadros absolutos. El anfitrión garantiza cantante y versión. IPA explícito requiere idioma, kana usa ja por defecto. Se cotejan cantante, versión, idioma, IPA y tono afinado. missingSample / ambiguousSample indican pista, nota y unidad sin cambiar el plan. Cada nota inicia un ataque salvo con BankGate::continuation=true. Se conserva la primera grabación en notas contiguas con ID de nota distintos, misma unidad, letra y pronunciación. Cada cambio ajusta la ganancia a velocidad/127 en 3 ms lineales. Fuera de 1..127 se devuelve invalidNote. El intervalo desde la primera nota se suma al bend hasta el siguiente ataque, incluida la cola. Errores: binding por enlace, articulation por intervalo fuera de ±24 semitonos, plan por suma fuera de ±24 o más de 2048 posiciones. La velocidad de reproducción cambia el timbre. El plan retiene las muestras. Solo render en audio. Las vistas del cantante caducan al reemplazar o destruir el plan y quedan vacías fuera de rango.

[Sincronizar grabación procesada y voz sintetizada](vocal-player.md) · [RecordedEnsemble](../../../../../../../examples/sdk/offline-singing/clap/recorded_ensemble.hpp)

Use FormantTransport para saltos y bucles. Empiece en ID 1. Un hilo de control publica la misma frecuencia y orden de voces con ID crecientes (2 a UINT64_MAX−3) y posiciones absolutas. Cabe una solicitud. Cancele las obsoletas o recoja las finalizadas. Un hilo de audio divide el bloque en cada salto y pasa a renderAt el ID solicitado y la posición del host. Un ID nuevo bloquea los anteriores. Si devuelve false, silencie la salida. Tras missed use collect y otro ID. Los bucles de hasta 60 s excluyen el final y pueden volver dentro del bloque. El corte exacto puede causar clics. Detenga ambos hilos antes de destruir.

Use un FormantHandoff por reproducción continua. El host comprueba proyecto y voces. Un hilo de control publica revisiones positivas crecientes y cuadros absolutos con frecuencia, número y orden de voces fijos. Solo accepted transfiere propiedad y consume la revisión incluso si se cancela o llega tarde. Un hilo de audio usa frame y render. Al inicio de cada bloque comprueba la cola y realiza la mezcla en unos 5 ms. late conserva el audio anterior. Cancele antes de decidir la mezcla. En control, collect libera los recursos y habilita otra solicitud al devolver applied, cancelled o late. Detenga ambos hilos antes de destruir o cambiar de posición y vuelva a preparar tras el salto.

FormantEnsemble entrega 1–16 planos mono en orden de entrada. Use ID de voz únicos y no vacíos. Los canales e ID de nota pueden repetirse entre voces. El host convierte cambios de tempo en cuadros absolutos. Máximo 60 s desde el primer ataque hasta el último fin de nota. startFrame() indica el primer ataque y frame() la próxima posición. renderRange devuelve la cantidad solicitada sin mover la reproducción. Incluya la cola si procede. Capacidad y separación se miden en valores float. Si fallan prepare o seek se conservan todas las voces. Consulte stemId y detail. Prepare, exporte intervalos, busque y destruya fuera del hilo de audio, sin concurrencia con render.

Use un FormantPhrase por voz. prepareKana asigna un kana por nota sin omitir espacios. En prepare omita todos los unitId si las cantidades coinciden o asigne todas las unidades por ID. Notas contiguas con el mismo ID repiten solo el núcleo. Las nasales ligadas requieren igual velocidad. Los ID de nota son únicos y no negativos. target y off son cuadros absolutos del host, onsetFrames usa 48 kHz. Un inicio negativo devuelve pickup. Los fallos conservan banco y posición. Prepare, busque y destruya fuera del hilo de audio y sin concurrencia con render. Tras el éxito lea PCM mono desde frame().

Prepare una sílaba por llamada fuera del hilo de audio. La variante ipa elegida (1–2 símbolos) tiene prioridad sobre pronunciation y luego text. Los errores detienen la conversión. Se admite un kana precompuesto (118 formas) sin idioma o con ja o ja-JP. No se infieren lecturas de kanji. A 48 kHz use 480–14400 onsetFrames para consonantes o cero para vocales y nasales aisladas. Con std::nullopt se usa un tercio aproximado de gateFrames a 48 kHz con límite por fonema. Se rechazan consonantes por debajo de 480. Sin ɯ hay 22 casos missingBankPhone en el banco de cinco vocales. Un error conserva input y no genera evento reproducible. Conserve el banco y el resultado durante la reproducción y los saltos.

Active useKeyTables en el quinto campo de NasalRun para usar bucles por nota. El cambio conserva la fase y la transición nasal con un fundido de 3 ms. El intervalo no consume el margen de ±24 semitonos del bend. El bend aún desplaza los formantes al cambiar la velocidad. El valor predeterminado false conserva el transporte. Recompile los consumidores.

Use IPA ɴ (U+0274) para la nasal moraica. Usa la escala y la pendiente del banco sin añadir una fila vocálica. Use sourceVowel igual a 0 en notas ligadas o aisladas. FormantSyllable la rechaza como vocal posterior. Sin selección de grabaciones.

Llame a linkNasal en la sílaba siguiente para ん o ン sin fonética explícita. En notas contiguas de una voz, la nasal se vuelve labial ante p b m o velar ante k ɡ durante el último tercio antes del ataque, hasta 80 ms. La ɴ explícita, los silencios y otros canales no la alteran. En el hilo de preparación use un evento nuevo y las mismas curvas que en prepare. Devuelve false si los datos son incoherentes o el ataque es imposible.

Para una sola unidad de letra de dos o más notas, pase a prepareNasalTies rangos ordenados con first desde cero y count en notas. Indique la sílaba siguiente en following u omítala para una nasal fija. Por defecto, al transportar el primer bucle también se desplazan los formantes. La curva original fija el inicio del ataque donde termina el transporte. Un silencio interno, cambios de banco o ganancia, rangos solapados o desplazamientos combinados superiores a ±24 semitonos devuelven false y conservan el plan anterior. Recompile el ejemplo por la ampliación de VocalEvent.

Para m n l ɾ b d ɡ (U+0261), la vibración continúa hasta la vocal plena en vowelFrame(). De estas siete, la semilla solo afecta al ruido de explosión de b d ɡ.

Use símbolos IPA separados. Cada africada incluye la ligadura en un solo símbolo. En el hilo de control indique 480–14.400 cuadros a 48 kHz y una semilla entera. Los fonemas desconocidos o valores fuera de rango lanzan std::invalid_argument. La sílaba conserva el PCM. Pase a VocalPhrase posiciones absolutas de salida para la vocal y el final. Empiece en frame() con la consonante anticipada. No se admiten ataques anteriores a cero.

Toque vocales IPA por MIDI. El host lee y verifica recursos y versiones. Pase las frecuencias de formant-bank/1, la escala de resonancias y el exponente de caída armónica. prepare lanza std::invalid_argument ante entradas inválidas o repetidas.

Prepare y destruya los bancos fuera del hilo de audio. Indique una vocal o ɴ por ataque y ordene eventos por posición en el bloque. Un fallo conserva el evento. Mantenga cada banco hasta que terminen las voces y colas o se reinicie el reproductor. Una voz por canal.

Windows x64 C++17/20 cubre vocales, afinación, pedal, expresión y cambio de cantante en dos canales. La reproducción no requiere Python. La prueba Python compara armónicos y ataques sonoros (oclusivas hasta la explosión). Sin verificar lectura de texto libre, plazos en DAW ni escucha.

## zh

使用 LiveTempo::stageSelection 和原始元音位置，可在两位已加载的歌手之间反复选择。按所选音源重新计算辅音提前量，CC22 沿用当前长音的原歌手。用第三位歌手替换已播放的音源需要另行准备播放计划。

要从下一个音符开始更换歌手，请用 LiveResources::prepareAlternate 核对指定通道的程序 1，在首次切换到该程序时调用 LiveTimeline::handoffAlternate。保持中的音符通过 CC22 连接音素时沿用原来的声音。两套音源均由宿主验证来源。

VowelSpectrum::mode() 返回 direct、cached 或 tracking。仅修改速度时，CLAP 示例可共享 LiveResources，在切换前核对歌手和音库版本、共振峰、录音、呼吸及回放模式。参考数据仅在内存中保留，宿主验证来源。

使用短缓冲区时，CLAP 宿主示例可用 prepareHandoffs 预先计算各检查点的延续音，再用 handoffPrepared 切换。两次过渡重叠时，VocalRevisionFade::chain 会保留前一次淡变的效果。须提前准备两个实例。

变速影响合成辅音的长度时，请在另一实例中重新准备，再用 CLAP 示例的 LiveTimeline::handoff 切换。VocalRevisionFade 保留约 5 毫秒的旧音频，跳转到过渡段时可重现相同的声音。准备期间需要两个实例。

长音中变速时，retimeHeldTargets 按输出帧调整后续元音位置。辅音已开始则固定紧随其后的元音时刻。CLAP 宿主示例 LiveTempo::stageHeld 处理一条由 CC22 连接发音的 MIDI 音符。显式定时的合成行须重新准备。

播放时可通过 VocalAction::gestureDepth 逐通道调节指定音高与重音的强度。固定数据保持 scaleCurve 和 scaleAccent 关闭。CLAP 示例用 CC23 在约 15 毫秒内过渡。需重新编译。

逐行用 Slot::expression 保存音高曲线与重音。各声部共用输出采样率，变更时重新计算帧位置。CC22 延续行不接受这些设置。

带颤音的录音元音可选 VowelSpectrum::Mode::tracking，CLAP 示例使用 live-spectrum/3。宿主用 LiveRecall::Slot::delivery 逐行保存模式和相位对齐选项，在激活前恢复。默认普通采样回放。需重新编译 C++ 客户端，不保证实时期限。

音高稳定时可选 VowelSpectrum::Mode::cached 复用周期波形。变调后先直接计算，仍可选用原直接模式。11 个日语录音的双声部试验中处理时间缩短，但 96 kHz、113 帧时出现超时。

发声中变调可选用 VowelSpectrum。激活前按录音和元音起点分析谐波。播放时弯音和音高曲线控制元音振荡器，保持辅音时长并尽量保留原共鸣频率。尚未评估歌声自然度。

连接稳定的录音元音时，可为前后两音启用相位对齐。后一元音的读取起点可前移不到一个周期，音符时间保持不变。含辅音、呼吸或非周期起音时请保持关闭。

播放前调用 transposeRecordedVowel 可移调平稳的单声部录音元音，保留前导辅音和总时长。宿主核对歌手及音库版本并传入实测音高。此操作不支持在播放中变调。

同一音符可叠加颤音、上滑和下滑。保留各技法的控制点，分别线性插值后按音分相加。同类区间重叠时拒绝处理。重音单独控制增益。

可按音符指定上滑、颤音和下滑区间。从含先行辅音的触发点起算宿主帧。示例拒绝与手动音高冲突的指令。每个音符限一个重音区间，独立呼吸声不受影响。修改速度后需重新准备。

示例使用 [Singing DSP](../../../../sdk/singing-dsp/README.md#zh)。音符内切换辅音时也等到元音才应用音高曲线。

live_score.py 在 OSTF 6.0.0 的单个声部和片段内按音符和歌词单元标识关联定时 IPA。省略音符标识时要求同声部内唯一对应。显示歌词和读音分别保留。每个音符支持一条音分曲线。step 保持前值，linear 按 tick 线性插值并在变速点分段。宿主在播放前恢复曲线。

LivePhrase 接收单声部音符内连续的 IPA 发音单元。用绝对 tick 指定起音、元音和结束位置（不含）。纯元音的两个起点相同。首辅音可提前或从拍点开始，后续单元保持按键。速度编辑改变时长后须重新准备素材。不拉伸录音，也不解析文件中的标识符。

宿主可按音色程序和歌词行设置起音偏移与时长。−200 音分、960 帧表示从低一个全音处在 20 ms 内回到目标音高。该设置取代自动滑音，弯音另行叠加。live-entry/1 不支持带提前量的行。live-entry/2 保留辅音并从元音开始改变音高。录音的 pre 用于对齐节拍，vowel 用于启动曲线。宿主保存设置并在准备歌词后恢复。

在同一通道按住一个键再按另一个键时，从当前音高按半音平滑过渡。中途转音从当前位置继续，弯音单独叠加。松键或仅靠踏板延音时不触发。CLAP 示例跳过音色程序切换和带提前量的新发音。CC22 切换元音时保留滑音。默认关闭，由宿主恢复设置。

宿主可按通道设置松键后允许的间隔。示例允许 3 ms，下一音符不超过 150 ms 时允许 12 ms。滑音最长 22 ms，且不超过已知音符时长的四分之一。只记住松键时的音高，间隔内不添加声音。默认松键后不连接。

为持续音准备连续的同音高歌词单元。示例默认禁用 CC22。启用后，控制值为按住的 MIDI 键（36–96）。保留原歌手、弯音和力度，音色切换从下一次按键起生效。键不符、歌词耗尽、发声结束或仅踏板保持时拒绝且不推进歌词。status 返回上一处理块的次数。clap.state 不保存此选项。LiveRecall 自动启用含 CC22 的通道，按元音目标补偿提前量。直接发送 MIDI 时应在发音起点触发。

主旋律与和声使用不同的 MIDI 通道。用 perChannel 拼接各声部事件。表中为计算示例，通道 2 提前 960 帧发出辅音，使元音目标对齐。补偿提前量后，同一通道内逆序返回 order，系统消息返回 unavailable。各通道按实际发送帧合并，同帧保持输入顺序。修改速度时也应使用相同模式。默认 timeline 检查全局顺序。输出为单声道混音。

加载 clap.state 后，用 LiveRecall::restore 在新的停用实例上按通道号减一和音色 0/1 重新注册宿主保存的歌词、音源及气息。先固定所有使用的音色。基础合成库共享，备选合成音色用 alternateSynth，录音每行歌词一个素材。音符起点为元音目标刻度，advance48 填零，由适配器查询当前音色提前量。音色切换应早于辅音。每通道共用歌词游标，音高和数量必须一致。支持音符、音色切换、弯音、CC11/20/21/22/64 和零值 CC120/123。失败时查看 channel、program 和从零开始的 row（无对应行时为 UINT32_MAX），丢弃候选实例。仅成功时更新输出。最后用 LiveTempo::prime 检查时间顺序和长度。

clap.state 仅保存用 pin 固定的条件。保存前请固定每个需要的音色。在主线程保存，停用后在主线程加载并调用 read。加载成功时替换全部条件，失败保留原表。read 返回零表示未固定，UINT32_MAX 表示错误，否则为音源类型。修改或销毁前复制字符串。歌词、音源库、录音、气息、MIDI 音色切换和播放位置由宿主另行恢复。条件未满足时拒绝激活。素材内容由宿主核验。

live-voice-match/1 是可选扩展。插件停用时由主线程按通道 1–16 和音色 0/1 核对合成或录音类型、歌手和音源标识及双方版本。按非空 UTF-8 字节精确比较。check 只核对，pin 匹配后复制条件。位值 1–16 可组合，32 及以上为独立错误。失败保留原条件，务必检查返回值。停用后条件仍有效。更换或移除导致不匹配时，下次激活会失败，直到恢复、重新成功 pin 或用 unpin 解除。未指定的音色不受限制。素材内容和来源由宿主验证。

每次激活后创建 LiveTimeline。指定结束刻度且 packetFrames 为零时，按输入顺序核对素材长度，包括同帧音色切换。索引依次为通道号减一、音色 0/1、吸气 0 或呼气 1。零表示未绑定，UINT32_MAX 表示音色不可用。prime 和 apply 会检查 missingProgram、missingBreath、packetTooShort 和显式长度不符 lengthMismatch。提交成功后仍须调用 collect 检查结果。旧插件无查询接口时须明确提供长度。查询失败或采样率不符返回 noInventory。歌手身份仍由宿主核对。

表中依次为起音、变速、淡出和开始静音的宿主帧。在 LiveTempo::Event 末尾填写不含终点的结束刻度 breathEnd 和绑定素材的 48 kHz 帧数 packetFrames。两者为零保留原 MIDI 行为。使用正值 CC20/21，advance48 为零。breathFrames 先舍入两端再向上取整所需素材帧数。时长不超过约 3 毫秒淡出时返回 breathTooShort，素材不足返回 packetTooShort。同一通道区间内后续 CC20/21、CC120/123 或音色切换返回 breathConflict。允许首尾相接。最长 10 秒，含停止在内最多 4096 个事件。变速只调整结束时刻，保持素材播放速度。移动已发送的停止事件返回 changedPast。

分歌手使用气息时，先停用插件并准备歌词和音源，由宿主核对歌手、音源及版本。live-program-breaths/1 的 bind 一次更新一个音色的吸呼气，失败时保留两者。首次成功会清除本通道共享绑定。缺包（nullptr 和零）不会借用其他音色。每次 process 后立即读取 missing，位值 1、2 表示音色 0 的吸气和呼气，4、8 表示音色 1。同帧按输入顺序处理，切换音色只将气息淡出约 3 毫秒。重新准备基础歌词清除两组，重设备选音色仅清除备选组，重选合成库清除受影响的基础合成组。clear 清空两组并恢复共享模式。

**live-breaths/1**

插件停用时按通道 1–16 绑定零起点 OSTFPCM1（48 kHz 单声道 PCM16，2–480000 帧）。每次复制一个包，失败保留原槽位，nullptr 加零解除绑定。仅绑定后的 CC20（吸气）和 CC21（呼气）触发。1–127 为线性音量，0 仅在约 3 毫秒内淡出气息。每通道共享一路气息，后来的触发优先。切换音色后绑定仍保留。宿主选择歌手和长度，避免重复叠加录制的呼吸。不自动生成或随速度伸缩。

跳转或循环时，在请求修改时保存 transportPass() 并传给 postFor，重试也使用原编号。停止、时钟错误、重新准备、位置跳变或循环折返后，下次 poll 会拒绝旧请求，collect 返回 transportChanged。若同帧重启无法通过时钟检测，音频线程须在 poll 前调用 discontinuity()。编号仅在同一时间线内有效。旧版 post 不检查编号。

每次激活使用一个 LiveTempoQueue。单个工作线程调用 post、cancel、collect，音频线程调用 poll 且不等待。未读取的结果也会使槽位保持 busy。收到 future 时按指定帧分块并再次查询。迟到的修改返回 notAligned，维持原演奏。取消失败时读取结果或在仍待处理时重试。跳转或循环回到原位置前应处理或取消预约。两端停止后由工作线程销毁队列。

分段变速时在工作线程调用 stage，通过宿主同步队列独占移交 Edit 指针。在两张速度表对应同一帧的位置分块，块间调用 apply。版本或采样率不符 (stale)、位置不符 (notAligned)、边界前 MIDI 时间、内容或顺序不同 (changedPast) 时保留旧版。成功时从边界启用新版并丢弃之后的保存点，槽满时覆盖最后一个。将 Edit 交回工作线程后再复用或释放。

LiveTempo 支持从零开始严格递增的最多 256 段恒定速度，1 至 1000 BPM 用分数表示。精确累加后仅一次舍入，恰好居中取偶数。中间值超出 64 位返回 overflow。advance48 为所选声音在 48 kHz 下的提前帧数，转换采样率后从目标帧扣除。弯音影响由宿主补偿。默认模式下事件逆序返回 order。零之前起音多占一个保存槽位。不支持连续变速。

LiveTimeline 是独立宿主示例。每次激活独占一个实例，最小块 1，最大块至少 256。实时播放前在音频线程调用 prime，传入按速度换算且有序的 MIDI 绝对帧（最多 4096 事件），60 秒内含起点最多 8 个保存点。建议包含循环起点。使用 CLAP 秒位置，块内时钟变化由宿主分块。无法使用 apply 时更新版本并重新准备。停止、缺少时钟、循环无效、版本过期或预滚超限时整块静音。每个输出块默认最多丢弃 2048 帧。tooFar 时增加保存点或重新准备。

音频线程在 process 调用之间使用 live-seek/1。音符起点调用 position 会重置全部声音和控制器，并设置 16 个通道从零开始的下一歌词位置（可到末尾）及已准备的程序。持续音用 capture 保存下一采样前的状态，restore 后重发相同 MIDI。宿主管理帧及输入版本。每实例 8 个槽位，reset 后有效，覆盖或停用后失效。不可持久化。无效位置或标签不匹配时返回 false 并保持原状态。未保存的位置需从先前保存点推进。

停用时按通道先注册基本序列（0），再为程序 1 提供合成音库或身份及录音。长度、音高、语言字段和解析后的 IPA 必须一致。分别查询 pickup。MIDI 程序切换 0 或 1 从下次起音生效，共享歌词位置。同一时刻按输入顺序处理，持续音保持原声。status 返回选择及当前块拒绝次数。无效编号不改变选择。重置和激活恢复 0，重新注册基本序列清除 1。

live-recordings/1 按歌词顺序逐音传入宿主验证并调音的 48 kHz OSTFPCM1。停用时匹配歌手与音库 ID、版本、语言、IPA 和音高并复制音频。pickup=-1 使用 pre，显式值必须一致。假名默认 ja，显式 IPA 需要语言。缺失、不符或无效时返回行号和原因并保留原序列。宿主负责验证元数据。更换合成音库不影响录音通道。用 live-lyrics/1 零行清除。耗时仅测量持续合成元音。

停用时按通道 1–16 注册歌词序列，共最多 1024 单元。IPA 优先于读音和显示假名。正力度且音高匹配的起音触发辅音并前进一行。自动长度使用 -1 与 48 kHz 的 gate_frames。需按采样率和弯音提前触发以对齐元音。失败保留旧序列，返回从零开始的行号或 UINT32_MAX。progress 报告位置和当前块音高不符、序列耗尽次数，两种情况均不前进。重置或激活回到开头，零行恢复默认元音。换音库会重建序列。

独立 CLAP 示例。标准 MIDI 默认各通道发 /a/。停用时可通过可选示例扩展传入歌手与音库 ID 和版本、5 至 9 行共振峰、音色参数及 16 个 IPA 音节核。仅调用期间借用输入。无效选择返回 false 并保留原声。每通道单音。越界起音计数并忽略，不支持的控制忽略。事件超限或时间错误时静音并重置。重新加载后需重新指定。上表为独立测试宿主保持双音的一次测量。不保证实际 DAW 时限。

更换歌手时 publishSwitch 继承循环和实时力度。在选定轮次的 first 处分块并启用新 ID，位置不符返回 missed。约 5 ms 的交叉淡化跨越循环，期间为 pending，新提交返回 busy。请求更高的定位 ID 将提前结束淡化。调用 collect 回收旧资源，再提交定位，准备完成前宿主应静音。

FormantTransport 的 publishWithLevels 按输出顺序指定各声部倍率 0..1，从新播放的首个采样生效。空数组或 publish 恢复为 1。数量或值错误时返回 invalidLevels 并保留候选。renderAtWithExpression 使用下述事件规则。预设曲线跟随歌曲位置，控制器过渡按输出时间跨越循环和普通 renderAt 调用。无效事件不消耗待处理请求。

连续播放时将各声部 ID 固定映射到输出平面。音频线程调用 renderWithExpression，最多 2048 个事件，按块内偏移排序。偏移和平面从零开始，同一平面同一时刻仅一个事件。输入输出不得重叠。线性增益 0..1，初值 1，在预设曲线与歌手交叉淡化后相乘。从指定帧起约 3 ms 内由当前值过渡到目标，普通 render 延续此值。无效事件返回 false，输出、位置和队列不变。重新播放时需重新发送。

准备后、交付音频线程前按声部 ID 设置曲线。录音、合成及已验证音频输出乘以 0 至 1 的增益。最多 2048 个严格递增的宿主绝对帧，点间线性插值，两端外保持端值，静音仍推进。空数组或重新准备成功会清除曲线。未知声部返回 invalidId，时间重复或倒序、增益或数量无效返回 invalidGainCurve。失败时该声部保持原状。全部修改成功后再交付。

在工作线程按绝对帧对齐已注册单音与合成和声。宿主保证歌手及版本信息。显式 IPA 必须带语言，假名默认 ja。精确匹配歌手、版本、语言、IPA 和已调音高。missingSample / ambiguousSample 返回声部、音符和单元 ID 并保留旧方案。默认每音重新发音。BankGate::continuation=true 仅在音符连续、音符 ID 不同且单元 ID 和歌词信息相同时延续首音。力度变化时在约 3 ms 内线性过渡至力度/127，超出 1..127 返回 invalidNote。首音音程差与宿主弯音相加，保持至尾音，在下次起音时清除音程差。连接错误为 binding，音程差超出 ±24 半音为 articulation，合成值超出 ±24 或超过 2048 个时间点为 plan。变速影响音色。方案持有样本，音频线程只调用 render。歌手视图在成功替换或销毁后失效，越界返回空。

[同步录音渲染声部和合成声部](vocal-player.md) · [RecordedEnsemble](../../../../../../../examples/sdk/offline-singing/clap/recorded_ensemble.hpp)

定位和循环使用 FormantTransport。初始 ID 为 1。单一控制线程保持采样率与声部 ID 顺序，按递增 ID（2 至 UINT64_MAX−3）和绝对起始帧提交。仅允许一个待处理请求。用 cancel 取消过期请求，collect 回收已完成的请求。单一音频线程在跳转处拆分块，把宿主请求的 ID 和位置传给 renderAt。请求新 ID 后不能退回旧 ID。返回 false 时宿主应输出静音。错过起点时回收 missed 并以新 ID 提交。循环最长 60 秒，含起点不含终点，块内自动折返。精确切换在波形不连续时可能产生咔嗒声。销毁前停止两个线程。

每次连续播放使用一个 FormantHandoff。宿主核对项目和音源。单一控制线程按递增正版本号和绝对切换帧提交，采样率、声部数和 ID 顺序固定。仅 accepted 转移所有权，即使取消或迟到也消耗版本号。单一音频线程调用 frame 和 render，每块开始检查队列，约 5 ms 内交叉淡化。迟到则保留原音。仅在决定混合前可取消。控制线程调用 collect，返回 applied、cancelled 或 late 时释放闲置资源并允许再次提交。销毁或定位前停止两个线程，跳转后重新准备。

FormantEnsemble 按输入顺序输出 1–16 个单声道平面。声部 ID 非空且唯一，音符 ID 和 MIDI 通道可跨声部重复。宿主把速度变化转换为绝对帧。最早起音到最后音符结束最长 60 秒。startFrame() 为最早起音，frame() 为下一输出位置。renderRange 按指定帧数导出，不改变播放位置。需要尾音时请计入长度。容量和步幅均以 float 个数计。prepare 或 seek 失败保留所有声部，错误信息见 stemId 和 detail。准备、区间导出、定位及销毁均在控制线程执行，不与同一实例的 render 并发。

每个声部使用一个 FormantPhrase。prepareKana 每个音符分配一个假名，不跳过空格。prepare 可在数量相同时全部省略 unitId 按顺序匹配，或用 ID 绑定全部歌词。同一 ID 的连续音符仅重复韵核。延续拨音要求相同力度。音符 ID 非负且唯一。target 和 off 为宿主绝对帧，onsetFrames 按 48 kHz 计。起音早于零时返回 pickup。失败保留旧音源和位置。准备、定位和销毁在控制线程进行，不与同一实例的 render 并发。成功后从 frame() 开始读取单声道 PCM。

在准备线程逐音节调用。宿主选定的 ipa（1–2 个标记）优先于 pronunciation，再次为 text。显式输入错误时停止。仅自动转换语言为空、ja 或 ja-JP 的单个预组假名（118 种），不推断汉字读音。按 48 kHz 计，辅音 onsetFrames 为 480–14400，单独元音和拨音为 0。std::nullopt 使用同单位 gateFrames 的约三分之一，并按音素限制上限。辅音不足 480 帧则失败。五元音音源缺少 ɯ，22 种读音返回 missingBankPhone。失败时保留 input，不生成可播放事件。播放和定位期间须保留音源和返回值。

将 NasalRun 的第五个字段 useKeyTables 设为 true，按音高选择循环波形。换音时延续相位，通过约 3 ms 的交叉淡化衔接，并继续鼻音过渡。音符间隔不占用 ±24 半音的弯音范围。弯音本身仍改变播放速度和共振峰。默认 false 保留移调方式。请重新编译使用这些头文件的程序。

宿主用 IPA ɴ（U+0274）指定拨音。使用音源的频率倍率与衰减指数，不增加元音行。连音和独立发音均设 sourceVowel 为 0。FormantSyllable 不接受它作后续元音。不选择录音。

读音为 ん 或 ン 且无显式音素时，在后续音节上调用 linkNasal。同一声部音符相接时，p b m 前趋向双唇音，k ɡ 前趋向软腭音。变化占先行辅音开始前时段的最后三分之一，最长 80 ms。显式 ɴ、休止或不同通道均保持原音。在准备线程使用新事件和与 prepare 相同的弯音序列。输入不一致或无法安排起音时返回 false。

同一歌词单元延续两个或更多音符时，将有序区间传给 prepareNasalTies。first 从零开始，count 为音符数。following 指定后续音节，省略则保持原鼻音。默认移调首个循环时共振峰也会移动。根据原弯音曲线确定先行辅音起点并在该处结束移调。区间内有休止、音源或增益变化、区间重叠或合计偏移超出 ±24 半音时返回 false，保留原计划。VocalEvent 已扩展，请重新编译示例。

m n l ɾ b d ɡ（U+0261）的声带振动延续至元音，在 vowelFrame() 完全转入元音。这七种音中，随机种子仅影响 b d ɡ 的爆破噪声。

辅音和元音分别传递 IPA 标记，塞擦音连同连接符作为一个标记。控制线程指定 48 kHz 下的 480–14,400 帧辅音时长和整数噪声种子。未知音素、时长或音高越界会抛出 std::invalid_argument。音节对象持有 PCM。向 VocalPhrase 提供元音起点和结束的绝对输出帧，从包含前置辅音的 frame() 开始播放。若发音需要早于第零帧，准备失败。

使用 MIDI 演奏宿主选择的 IPA 元音。宿主读取并核验音源及版本，传入 formant-bank/1 的频率表、共振峰倍率和谐波衰减指数。无效或重复数据会使 prepare 抛出 std::invalid_argument。

在音频线程外准备和销毁音源。按块内帧位置排序事件，每次正力度发音指定一个元音或 ɴ。失败时事件保持不变。旧音源须保留至发声和尾音结束或播放器 reset。每通道一个声部。

Windows x64 C++17/20 已验证元音、弯音、踏板、表情和双通道歌手切换。播放无需 Python。单独的 Python 测试比较谐波和浊辅音波形（塞音仅比较爆破前）。自由文本读音、DAW 时限和听感未验证。

## Tests

0.17.0 · Windows x64, independent C++17/20 host and CPython check_live_score.py. At the middle of the note, a new consonant spans the 120 to 60 BPM change. Measured curve offsets at quarter points were 25, 0, 75 cents at all three rates. C++17 check_vocal_player.cpp verified a 960-frame source prefix, a step from +1200 to +600 cents during it, and resumed playback at +600 cents. SDK engine headers are shared with the [independent consumer](../../../../../../../sdk/singing-dsp/example/main.cpp). The CLAP host remains a separate example. No DAW or listening test.

0.16.0 · Windows x64 CPython and C++17/20 independent host, C11 header, 44.1/48/96 kHz. check_live_score.py verified quarter-point values within 0.01 cent, pitch-dependent PCM, unchanged prefix, two exact seeks, CC22 and LSP1. Rejected duplicate targets, invalid ranges, rate mismatch and collapsed points. C++17 check_vocal_player.cpp measured less than 0.001 source frame error on a linear PCM ramp after fade with bend. Separate two-channel C++20 load tests missed one deadline per rate in 2000 calls. No DAW or listening test.

LiveScore · Windows x64 CPython and independent C++17/20 host, 44.1/48/96 kHz. check_live_score.py reads duet.ostf separately for each voice, preserves the original bytes and checks an in-memory two-unit variation. MIDI 69 and 57, pickup 3000 and 0 source frames. Nonzero 2048-frame seeks matched at note start. Conflicting links, missing note IDs with multiple candidates, unknown vowels, mismatched timing, non-IPA, short and trailing packets rejected. Prior load tests missed deadlines. No DAW or listening test.

LivePhrase · CLAP example 0.15.0, Windows x64 independent C++17/20 check_live_formants.cpp. Five synthetic IPA units, three notes, 120 to 80 BPM, 44.1/48/96 kHz. 113-frame timeline blocks matched separately scheduled MIDI in 257-frame blocks for 14057 / 15300 / 30600 samples. Three 2048-frame seeks matched per rate. Bad timing, wrong key and stale durations rejected. Separate load runs exceeded deadlines at 96 kHz. No DAW or listening test.

0.15.0 · Windows x64 independent C++17/20 host, 44.1/48/96 kHz. check_live_formants.cpp compares 113-frame processed blocks against 257-frame dry blocks. Synthetic onset unchanged for 882 / 960 / 1920 frames. C++17 check_bank_note.py --clap local Japanese first recording unchanged for 4365 / 4751 / 9502 frames, with changed output later. Two 2048-frame seeks matched continuous playback per rate. C++17 check_vocal_player.cpp covers +12 semitones of bend, explicit overlap and marker bounds. No DAW or listening test.

0.14.0 · Windows x64 C++17/20 independent host, 44.1/48/96 kHz. check_live_formants.cpp verifies opposing 200 cent offsets over 20 ms, CC22, bend, mid-curve seek and clearing. C++17 check_vocal_player.cpp measured source position error below 0.001 frames after crossfade on linear PCM. check_bank_note.py --clap compares the restored −150 cent harmony with direct scheduling after a tempo change. C++17 local 11+2 case, 194522 / 211725 / 423450 samples identical, three seeks per rate. Separate load tests exceeded deadlines. No DAW or listening test.

0.13.0 · Windows x64 independent C++17/20 host, 44.1/48/96 kHz. check_live_formants.cpp covers gate_frames 0/1920/7200/7201, last allowed gap frame and next frame, bank rebuild, CC120/123, velocity-zero note-off and PCM equality after seeking into each gap. check_vocal_player.cpp (C++17) covers silence after the release tail, interrupted glide, pedal and reset. Separate 96 kHz load tests missed deadlines. No DAW or listening test.

0.12.0 · Windows x64 C++17/20 check_live_formants.cpp. 20 ms glide at 44.1/48/96 kHz, halfway pitch, interruption with bend, pedal exclusion, channel isolation, CC22 vowel continuation and 960-frame pickup exclusion. PCM identical at 113/257 frames and two seeks. Separate steady playback missed deadlines. No listening or DAW test.

CLAP example 0.11.0 · Windows x64 independent C++17/20 host, 44.1/48/96 kHz. Three vowels on one held key. Matched same-key legato reference, 113/257-frame splits, bend, CC11, two seeks, program retention, pedal-only rejection and disabled CC22. C++17 local Japanese bank, one note-on and ten CC22 changes at MIDI 65 after recall. Full PCM and three seeks matched explicitly scheduled same-key joins. C++17 check_vocal_player.cpp verified retained attack generation and rejection of a wrong note ID. Separate steady playback overran deadlines. No DAW, listening or cross-engine equivalence test.

LiveTempo::Order::perChannel · Windows x64 independent CLAP host. Concatenated lead and harmony events after reload vs independently frame-sorted reference. Separate lyric cursors, programs, pickups, CC11 and bends. A live edit at tick 96 changed the scheduled step from 75 to 80 BPM during an inhale. Full mono PCM and three 2048-frame seeks matched at 44.1/48/96 kHz. C++17 Japanese 11 + 2 units, 194522/211725/423450 samples. C++17/20 test 2 + 2 units, 44582/48525/97050 samples. Rejected reversed events within a channel, system messages and unordered tracks in default mode. Deadline overrun in separate held-note test. No device or listening test.

LiveRecall · Independent Windows x64 CLAP host. In-memory pins and host-supplied score and assets. Original in 257-frame blocks vs fresh instance in 113-frame blocks. Exact PCM including CC20 across 120 to 80 BPM, alternating recordings and synthesis, bends and CC11. Three 2048-frame seeks per run (inhale, first recorded and first synthetic vowel). C++17 local Japanese 11 units at 44.1/48/96 kHz matched 194522/211725/423450 samples. C++20 two-unit fixtures matched 44582/48525/97050. Rejected wrong key, missing lyrics, absent program, missing exhale, unsupported CC, missing slot and recording version mismatch. Separate steady playback exceeded a deadline. No device, DAW project or listening test.

CLAP example 0.10.0 · Windows x64 independent C++17/20 host. State uses OSTFVP01, 32 channel-major slots (program 0 then 1), one kind byte each. Nonzero slots carry singer ID, singer version, bank ID and bank version as nonempty UTF-8 without NUL, each prefixed by its little-endian uint16 byte count (maximum 4096). Final little-endian CRC-32/ISO-HDLC covers all preceding bytes. No trailing bytes. The checksum detects accidental damage. Resource authentication stays with the host.

The host saved to memory, read back into a fresh instance and supplied matching external dependencies. Compared 8192 mono samples per program at 44.1/48/96 kHz. Tested short reads and writes, failed streams, corruption, missing resources and wrong bank version. No DAW project file or device test.

CLAP example 0.9.0 · Windows x64 independent C++17/20 host. Verified field masks, caller string mutation, failed pin retention, refusal and recovery after a bank version change, missing recorded alternate and explicit unpin. Pinned playback at 44.1/48/96 kHz with generated recording fixtures and local Japanese recordings (C++17, 11 units). No real DAW or listening test. No change to the SDK core ABI.

CLAP example 0.8.0 · Independent Windows x64 C++17/20 host, 44.1/48/96 kHz. Same-frame program and inhale, missing exhale and program, mismatched length, stale bindings after re-preparation, shared mode and a 120 to 40 BPM change rejected with the old PCM intact. C++17 also tested explicit length and noInventory at 48 kHz against 0.7.0. To repeat, append the older plug-in path as the third argument to [check_live_breaths.py](../../../../../../../examples/sdk/offline-singing/clap/check_live_breaths.py). No real DAW or listening test.

Timed breaths · Independent Windows x64 C++17/20 host with CLAP example 0.7.0, 44.1/48/96 kHz. Inhale and exhale, live step change at tick 36, seek and loop PCM matched directly scheduled CC. Rejected short packets, overlapping triggers, gate limits and changes to already dispatched releases. Packet length is supplied by the host. No automatic stretching or device test.

CLAP 0.7.0 · Windows x64 C++17/20 independent host, 44.1/48/96 kHz. Program-specific SDK packets, missing directions, failed pair updates, same-frame order, held voice, seek, rebind and legacy mode. [Recording host](../../../../../../../examples/sdk/offline-singing/clap/check_bank_note.py) also checks a missing base breath, alternate inhale and first recorded attack. Breath textures are test inputs, not recordings of those singers. No listening test or DAW guarantee.

CLAP 0.6.0 · Windows x64 C++17/20 independent host, 44.1/48/96 kHz. Two 80 ms packets from _breath.texture, CC level and isolation, stop during a held note, seek at frame 777 and 113-frame loop. At 48 kHz both waveforms match source samples after the 144-frame fade. No DAW, external singer or listening test for breath quality.

LiveTempoQueue::postFor · Windows x64 independent CLAP host C++17/20, 44.1/48/96 kHz, synthetic and recorded voices. Rejected pre-seek and delayed jobs, stop, explicit same-frame restart and stale edits across 113, 339 and 350 frames of a 113-frame loop. Original loop PCM matched direct scheduling. A fresh edit succeeded after rewind. Tests simulate delayed submission deterministically. The two-thread stress test runs at a fixed position.

LiveTempoQueue · Independent Windows x64 CLAP host C++17/20 at 44.1/48/96 kHz. Each two-thread stress run at a fixed boundary accounted for 1000 rejected or cancelled edits and one successful switch. Separately, 257-frame blocks with a prepared request matched the edited PCM on time and the original PCM after a missed split. Synthetic and recorded fixtures. No device test or race detector. Separate steady 256-frame synthetic runs exceeded deadlines at 44.1, 48 and 96 kHz. Queue latency unmeasured.

LiveTimeline::apply · Windows x64 independent CLAP host, C++17/20, 44.1/48/96 kHz. At tick 240, switch from 120 to 80 BPM during playback. Full PCM through 1024 frames after the second attack matched direct scheduling for synthetic and recorded voices. Checked rejection of early, past-changing and repeated edits, restore before and at split, and invalidation of later anchors. Direct apply is serialized. See LiveTempoQueue for threaded tests.

LiveTempo · Windows x64 C++17/20 independent host, CLAP 0.5.0, 44.1/48/96 kHz. Step edit 120 to 80 BPM at tick 240, 480 PPQ. Synthetic and recorded seek and loop PCM matched directly scheduled MIDI. Negative pickup, stale revision, order and overflow rejection. Five ticks per rate matched Python _clock at PPQ 960 with 120/75/145.5 BPM. No audio device test.

LiveTimeline · Windows x64 C++17/20 independent host, CLAP 0.5.0 unchanged, 44.1/48/96 kHz. Six seeks and 1/7/113-frame loops matched the direct MIDI stream for synthetic voices and prepared packets, including C++17 local Japanese recordings. Tested 37-frame splits, stop, missing clock, stale token/revision, invalid loop and bounded replay. No DAW or device deadline claim.

CLAP 0.5.0 · Windows x64 independent host C++17/20 at 44.1/48/96 kHz, synthetic and calibrated packets, C++17 Japanese bank 11/11. checkSeek replayed 4096 samples exactly in 113/257-frame blocks with pedal, pitch bend, CC11 and program 1. Stale, overwritten and invalid requests rejected. Separate C++17 recording-to-synthetic switch benchmark at 256 frames had 0/0/1 overruns per 1000 calls by rate. The table above covers held vowels only. No device or DAW deadline claim.

CLAP 0.4.0 · Windows x64 independent host, C++17/20 synthetic programs and calibration packets, C++17 local Japanese 11/11, 44.1/48/96 kHz. Held voice unchanged until next attack, return to first voice, same-frame ordering, rejected program, stale alternate cleared, 113/257-frame parity. Separate C++17 measurement of 1000 recording-to-synthetic switch blocks with harmony at 256 frames per rate, excluding reset and preparation. p99 53.7/48.5/57.5 µs, zero overruns. The held-vowel table above includes overruns. No device test.

CLAP 0.3.0 · Windows x64 independent host, C++17/20 calibration and C++17 local Japanese recordings 11/11 at MIDI 65. At 44.1/48/96 kHz, 113/257 vs 8192-frame output, retained packets after host release, mixed synthetic harmony, independent singer change and ten invalid edits. At 48 kHz compare source samples after attack/overlap through frame 10999 or packet end. No private audio bundled.

CLAP 0.2.0 · check_live_formants.cpp · C++17/20 Windows x64, 44.1/48/96 kHz, two channels. Kana/reading vs IPA and 113/257 vs 9216 frames matched. Timing table covers held vowels only. Earlier incomplete C++17 run had 5 overruns at 44.1 kHz. Final C++17 run had 2 at 96 kHz. C++20 run had none. No deadline guarantee.

[checkLoopSwitch](../../../../../../../examples/sdk/offline-singing/clap/check_bank_note.cpp) · 44.1/48/96 kHz, 113-frame loop, switch 42 frames before wrap. Live ramp and separate gain curves, 37-frame blocks vs one pass, mismatched cursor and interrupted fade.

[checkCurves](../../../../../../../examples/sdk/offline-singing/clap/check_bank_note.cpp) · [shared controller](../../../../../../../examples/sdk/offline-singing/clap/stem_expression.hpp) · 44.1/48/96 kHz, 1/7/113-frame loops, 37-frame blocks vs one pass, initial mute, new run reset, stale ID and invalid snapshots.

[checkLiveExpression](../../../../../../../examples/sdk/offline-singing/clap/check_bank_note.cpp) · Windows x64, 44.1/48/96 kHz. Two planes, synthetic to registered voice, simultaneous and overlapping ramps, 113-frame vs single block PCM, mute, eight invalid batches. No hardware callback deadline measured.

Windows x64 · 44.1/48/96 kHz · checkCurves compares two automated planes to independently scaled dry PCM, 257-frame blocks, 512-frame range, 1291-frame loop playback and seven rejected edits. checkMixed verifies multiplication with stored playback gain.

Windows x64 · check_bank_note.py · C++17/20 calibration, C++17 local Japanese bank (11 notes) · 44.1/48/96 kHz · 257-frame blocks and 512-frame range vs separate stems, kana vs explicit IPA, FormantHandoff, invalid selections. Held /sa/ (0, +2, −1 semitones) with bends vs one continuous sample, seek, pickup with/without rest and eight invalid edits. Velocity 100→32→127 vs independent envelope (peak absolute error below 4e-7 before release), mid-ramp seek, rapid retarget, CC11 and stale ID/key. Existing transport diagram applies to both sources on the same frame clock. No DAW or listening test.

```powershell
$src = "examples/sdk/offline-singing/clap"
clang++ -std=c++17 -O2 -static -Wall -Wextra -Werror "$src/check_formant_instrument.cpp" -o formant.exe
.\formant.exe
python -I -B -X utf8 "$src/check_formant_spectrum.py" .\formant.exe
```

| Windows x64 · clang++ | Result |
|---|---|
| C++17/20 · checkTransport · 44.1/48/96 kHz | 2 stems vs continuous PCM, backward seek, stale ID, 1/7/113/257-frame loops, 12 cancellation races per rate |
| C++17/20 · checkSwitch · 44.1/48/96 kHz | 221/240/480 frames · 2 stems, pickup edit, late, cancel, reclaim · 12 cancellation races per rate |
| C++17/20 · checkHostEnsemble · 44.1/48/96 kHz | 2 stems = solo PCM, 1/257/512, host 120 → 60 BPM, range and rollback · 16 identical lanes × 257 frames |
| C++17/20 · checkHostPhrase · 44.1/48/96 kHz | 6 notes, 4 units, PCM = manual IPA, 1/257/512, bank rollback and seek |
| C++17/20 · checkLyrics · CPython _phones / _onset_frames | 118 kana × 3 gate lengths · 354 matches · 22 missing ɯ in second bank |
| C++17 / C++20 · (9 vowels + ɴ) × 61 keys | 610 tables · 3 rates · 3 block sizes |
| C++17/20 · CPython · (9 + 5 vowels + 6 nasal tables) × 61 keys | 1220 tables · 34,480 harmonics |
| 2 banks × 7 voiced onsets → a · before burst for stops | 5,306 samples · max s16 error 1 |
| max absolute normalized amplitude error | 0.000004290 (upper bound) |


| C++17 / C++20 · MIDI 69 · 153 CV pairs | Max vowel placement error (host frames) | Max absolute PCM error (±5 ms) |
|---|---:|---:|
| 44100 Hz | 0.481392 | 2.980e-8 |
| 48000 Hz | 0.494723 | 2.976e-8 |
| 96000 Hz | 0.111276 | 2.976e-8 |

### checkKeyTables · MIDI 69 → 81 · 880 Hz · 0.30–0.50 s

| Peak absolute harmonic amplitude difference vs sustained MIDI 81 · harmonics 1–10 · two banks | useKeyTables=false | useKeyTables=true |
|---|---:|---:|
| 44100 Hz | 0.222459 | 0.000004153 |
| 48000 Hz | 0.222458 | 0.000056131 |
| 96000 Hz | 0.222457 | 0.000003565 |

### 0.18.0 · Delivery

The worker accepts clip-relative techniques with id, targetNoteId, start, duration, kind and optional intensity. Preserve the score separately. Only scoop, vibrato, fall and accent are projected. Unsupported fields, unbound targets, overlapping pitch windows of the same kind, a pitch gesture with authored pitch on the same note, or a second active accent fail preparation. Zero intensity disables a valid gesture. LSP3 adds a count and records (uint32 kind 0/1/2/3 in the order above, uint64 absolute start and end ticks, binary64 intensity) after each LSP2 curve. Legacy readers must reject LSP3. Rebind after restore or tempo/rate edits. See [SDK timing and limits](../../../../sdk/singing-dsp/README.md#api).

On an inactive candidate, query org.ostf.example.live-accent/1 and call ostf_live_accent_t::set(plugin,channel,program,row,rate,begin,end,intensity). Channels 1–16, programs 0/1, zero-based attack row. Clear with the last four values zero. Returns OSTF_LIVE_OK, OSTF_LIVE_ACTIVE, OSTF_LIVE_MISSING (row) or OSTF_LIVE_ARGUMENT (invalid parameters or unsupported packet). Failure preserves the prior accent. Discard a partially bound candidate on any binding error. This setting is host-owned and must be reapplied after replacing lyrics.

check_live_score.py checks C++17/20 at 44.1/48/96 kHz, a tempo step and two units. Pitch readback in cents at the selected instants was +26.2931 for vibrato, −23.8351 to −23.8194 for scoop and −35.679 for fall. PCM changed and seek replay matched. With authored pitch and an accent the PCM changed only within the window. No acoustic pitch estimation or listening evaluation.

LSP3 now permits simultaneous distinct pitch kinds. The packet layout and plugin ABI are unchanged. Rebuild the score reader, as older readers reject this combination. check_live_score.py compared the layered pitch readback with three separate renders across a tempo step and vowel change at three rates. The largest printed difference was about 0.00006 cents.

### Recorded vowel · C++ worker

[transposeRecordedVowel](../../../../sdk/singing-dsp/README.md#api) → [check_bank_note.cpp](../../../../../../../examples/sdk/offline-singing/clap/check_bank_note.cpp) → [live-recordings/1](../../../../../../../examples/sdk/offline-singing/clap/live_formants.h). Build the C++ bank test and CLAP receiver first. Use the local example folder as the working directory and point the commands at your binaries.

```powershell
python -B -X utf8 check_bank_note.py ./check.exe --spectral --clap ./live.exe ./live.clap
```

With --spectral, the Python worker verifies and decodes the alias, then submits the original packet, fractional tuning and vowel marker to the C++ worker. Keep the singer, bank, key, IPA and marker bindings when returning the packet. Without this option the existing Python overlap-add route is unchanged. The spectral test uses full-rate autocorrelation in three 60 ms windows because decimation can misidentify a subharmonic in all three. Windows x64, 11 local Japanese units at MIDI 65, maximum absolute median error below 0.05 cent. This measures pitch on those samples only. Private recordings are not included.

### 0.19.0 · Recorded vowel phase

Query org.ostf.example.live-phase/1 after loading recordings. Call ostf_live_phase_t::set(plugin, channel, program, row, enabled) for each eligible row on the inactive main thread. Channels 1–16, programs 0/1 and zero-based rows. OSTF_LIVE_OK stores the flag. OSTF_LIVE_ACTIVE, OSTF_LIVE_ARGUMENT, OSTF_LIVE_MISSING and OSTF_LIVE_TIMING leave it unchanged. Enabling requires a recording with no consonant, pre-roll, overlap or vowel offset, and a loop starting at frame 1600 or later. The host verifies periodicity, stores the choice and reapplies it after row replacement. Absent extension or default off keeps existing playback.

Run check_live_formants.exe live.clap --phase. Independent Windows C++17/20 host, inverted 440 Hz calibration packets, second attack at 50 ms. RMS in the interval 1–2 ms after the join, same values for new attack and CC22. The 113 and 257 frame renders matched exactly. This test covers cancellation on calibration signals only.

| Hz | Off | Both enabled |
|---:|---:|---:|
|44100|0.044582|0.264968|
|48000|0.044415|0.265247|
|96000|0.044689|0.265691|

[SDK behavior and limits](../../../../sdk/singing-dsp/README.md#api)

### 0.20.0 · Live recorded spectrum

[SDK contract](../../../../sdk/singing-dsp/README.md#api) · [Header](../../../../../../../examples/sdk/offline-singing/clap/live_formants.h) · [Independent receiver](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp)

Query org.ostf.example.live-spectrum/1 after installing recorded rows. On the inactive main thread, call ostf_live_spectrum_t::set(plugin, channel, program, row, enabled). Channels 1–16, programs 0/1, zero-based row. Enabling analyzes the recorded vowel. Disabling restores sample playback. Reapply after row replacement or restore. Absence means unsupported. Results are OSTF_LIVE_OK, OSTF_LIVE_ACTIVE, OSTF_LIVE_ARGUMENT (including synthetic row), OSTF_LIVE_MISSING, OSTF_RECORDING_PACKET (analysis refused) or OSTF_LIVE_INTERNAL. Failure preserves the previous choice.

Run check_live_formants.exe live.clap --spectrum. Windows x64 independent C++17/20 receiver. A 220 Hz calibration waveform with a strong 880 Hz component moves to 440 Hz at 200 ms, followed by MIDI bend. For the 250–350 ms window at 48 kHz the 880 Hz amplitude changed from 0.08545 in ordinary playback to 0.26560 with analysis. The 1760 Hz component dropped from 0.25632 to below 0.00001. At 44.1/48/96 kHz the prefix matched unmodified playback and 113/257 frame outputs matched. check_bank_note.py --spectral --clap also invokes --recordings-spectrum to compare a 512-frame checkpoint replay against 113+399 frames after a bend change. C++17 verified 11 local Japanese units. These tests do not establish perceptual quality.

Two calibration voices with bend events per 256-frame call, 2000 calls per rate. After trimming the upper harmonic tail, C++17 median times were 62.5/60.9/63.9 microseconds with 0/0/0 deadline misses at 44.1/48/96 kHz. A concurrent C++20 run missed 0/0/2 deadlines. Calibration spectra are sparse. These are observations on one host.

### 0.21.0 · Cycle interpolation

[SDK settings](../../../../sdk/singing-dsp/README.md#api) · [CLAP contract](../../../../../../../examples/sdk/offline-singing/clap/live_formants.h) · [Comparison](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp)

Query org.ostf.example.live-spectrum/2 for cached playback. The ostf_live_spectrum_t::set signature, inactive-only lifetime, row addressing and diagnostics are identical to /1. The last successful call selects the mode. /1 uses direct summation. Disabling either returns to ordinary playback. If /2 is absent the host may explicitly select /1. Rebind on restore. The SDK's cached mode changes PCM slightly. Never reuse an audio digest across modes.

The --recordings-spectrum check invoked by check_bank_note.py --spectral --clap plays the same rows on two channels with distinct bends every 256 frames. The event positions remain fixed in the 113-frame replay. Windows x64 LLVM-MinGW 23.1.6 C++17, 11 local Japanese units at MIDI 65, one second each. Callback wall times in microseconds exclude event construction and setup. Partial final blocks are excluded from timings and included in PCM comparisons.

| Hz | Direct median, 256 | Cached median, 256 | Cached p99, 256 | Cached misses, 256 | Cached misses, 113 |
|---:|---:|---:|---:|---:|---:|
|44100|340.5|84.5|512.9|0/1894|0/4292|
|48000|354.4|78.6|417.3|0/2062|0/4672|
|96000|351.3|69.8|421.9|0/4125|6/9345|

The cached renders matched exactly across block sizes. Against direct playback, relative RMS error was below 0.000015 and absolute peak error below 0.000016 in this run. These measurements do not guarantee deadline compliance, perceptual equivalence or speedup on other material. The source recordings are private. The calibration test --spectrum exercises a pitch step and a continuous ramp without those files.

### 0.22.0 · Pitch tracking and recall

[SDK](../../../../sdk/singing-dsp/README.md#api) · [Extensions](../../../../../../../examples/sdk/offline-singing/clap/live_formants.h) · [Restore](../../../../../../../examples/sdk/offline-singing/clap/live_recall.hpp) · [Host test](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp)

Query `org.ostf.example.live-spectrum/3` and use the /1 set signature on an inactive instance after recording preparation. Enable tracking for linear pitch gestures, disable to resume ordinary samples. /1 and /2 retain their behavior. Keep separate render identities for all modes. No change to clap.state. The host must persist settings with its score and rebind the recordings. For example, before calling LiveRecall::restore on a fresh candidate:

```cpp
auto& slot = parts[0][1]; // channel 1, alternate program
slot.delivery.assign(slot.lyrics.size(), {LiveRecall::Spectrum::tracking, false});
```

Empty delivery keeps previous behavior. Otherwise provide one Delivery per recorded row with Spectrum (sample, direct, cached or tracking) and bool alignVowel (phase/1, eligible vowels only). Malformed choices or shape return Issue::source. Missing requested extensions return Issue::extension. A rejected row returns Issue::preparation with its diagnostic. Discard failed candidates. Slot::expression may be empty or parallel to lyrics. For example, restore a descending 180-cent gesture and a single accent on the first attack:

```cpp
slot.expression.resize(slot.lyrics.size());
slot.expression[0] = {48000, 0, 9600, true, {{0,180},{9600,0}}, 2400, 8000, .75};
```

Expression fields are rate (44100, 48000 or 96000 Hz), begin, end, linear (false for stepped), points (frame and cents), accentBegin, accentEnd and intensity. Gates are half-open output frames from attack including any pickup. The last pitch knot may sit on end. Omit unused fields with zeros and an empty points vector. Duplicate or unordered frames, offsets outside ±2400 cents, accents shorter than 30 ms or intensity outside [0,1] fail preparation. Mixed rates fail with source, over 4096 points per row with limit, CC22 continuation with expression with lyric. The host must activate at the chosen rate and resend MIDI bends. The tracking recall test compares pitch alone, pitch with accent, and fresh restoration with three seeks.

Run `check_bank_note.py CHECK --tracking --clap HOST PLUGIN` for calibration, optionally adding a private directory, kana and key after CHECK. Windows x64 C++17 with 11 Japanese units, 11 seconds and two parts, vibrato plus MIDI bends. Tracking matched itself at 113 and 256 frames including resumed playback. Relative RMS differences from direct at 44.1/48/96 kHz were 0.000205/0.000204/0.000192 rounded. At 96 kHz, 256 frames, median 387 to 100 µs. Tracking exceeded block duration 0/0/1 times at 256 and 0/1/6 at 113. Separate alternating recorded and synthetic recall with inhale, tempo change and three seeks matched 257 vs 113 at all rates. No DAW or listening test.

### 0.23.0 · Expression depth

[Extension](../../../../../../../examples/sdk/offline-singing/clap/live_formants.h) · [Host recall](../../../../../../../examples/sdk/offline-singing/clap/live_recall.hpp) · [Comparison](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp)

After preparing the pitch curve and accent, query `org.ostf.example.live-depth/1` and call `ostf_live_depth_t::set(plugin, channel, program, row, scale_curve, scale_accent)` on an inactive instance. The result is OSTF_LIVE_OK, ACTIVE, ARGUMENT (channel/program), or MISSING (row or requested expression absent). Clearing a lane clears its flag. On recall set the corresponding LiveRecall::Expression::scaleCurve and scaleAccent flags and replay the host MIDI sequence. No new clap.state fields. Without this extension leave the controls unavailable.

The example reserves CC23 per channel for depth, 0 to 127 mapped linearly to 0 to 1 over floor(rate × 0.015) frames. It starts at 1 and affects only marked rows. Example automation can send 0 before attack and 82 during the vowel. Other hosts may use native automation and the SDK event directly. The --tracking test checks unmarked PCM identity, separate pitch and accent effects and CC23 playback after fresh restoration at three seek points. Windows x64 independent host, C++17 Japanese bank and C++20 calibration at 44.1/48/96 kHz. No production DAW, deadline or listening guarantee.

### Held note duration changes

[Worker](../../../../../../../examples/sdk/offline-singing/clap/live_tempo.hpp) · [SDK timing](../../../../sdk/singing-dsp/README.md#api) · [Playback comparison](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp)

Use `LiveTempo::stageHeld(edit, base, next, tick, midi, first, off, endTick)` on a worker with the original clock. first and off index one raw note-on and its explicit note-off in midi. Supply the replacement release as a tick on that clock. For a constant 120 BPM changing to 60 at tick 640 during a vowel, a release at 2048 moves to 3456. CC22 targets use advance48 converted to output frames. Other tracks, controllers and subsequent notes stay at their original times. Check program and voice bindings before staging. The host remains responsible for the music timeline, rebuilding coordinated controls and retaining the new target positions for later revisions.

Apply only Result::ok at the exact cut using LiveTimeline::apply. Order errors include target collisions and overlap with a later attack. Timed synthesis requires new preparation. Existing stale-map checks remain in force. The test compares 113-frame playback to an independently mapped tempo change, then seeks 111 frames after the cut.

### Switching explicitly timed synthesis after a tempo edit

[Independent host](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) · [Timeline](../../../../../../../examples/sdk/offline-singing/clap/live_timeline.hpp) · [Transition](../../../../sdk/singing-dsp/README.md#api)

Build the revised LivePhrase against the new tempo map. Restore its rows on a separate plug-in and prime a fresh timeline with a checkpoint at the exact cut frame. The caller verifies score and voice identities, prepares the new instance in isolation and transfers exclusive ownership. Capture the current transportPass before preparation. At the boundary between audio segments use:

```cpp
auto result = current->handoff(*prepared, base, version, run, cut);
if (result == ostf_example::LiveTimeline::Handoff::ok) current = prepared;
```

Keep both pointers alive during the call and reclaim the retired instance off the audio thread. Only the pre-cut MIDI prefix is compared. Later events come from the new plan. The old voice continues for about 5 ms without dispatching further events. This requires up to two extra 256-frame process calls at the switch. The incoming timeline stores the outgoing samples for seeks. Seeking before the cut plays the revised plan. Applying another edit at or before the cut clears the previous transition.

The Handoff result distinguishes stale plans or rates, transportChanged, notAligned, missingAnchor, changedPast and restoreFailed. These failures leave the current instance in use. On processFailed mute and re-prime both, as the old renderer has already advanced. No host deadline guarantee. The independent test changes a five-unit phrase at tick 48 (consonant), 64 (vowel) and 144 (rest), then checks a seek 17 frames into the transition and a second edit at tick 10.

### Prepared handoff for short blocks

[Host API](../../../../../../../examples/sdk/offline-singing/clap/live_timeline.hpp) · [Independent test](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) · [SDK mix](../../../../sdk/singing-dsp/README.md#api)

On each fresh instance, after prime and before realtime playback, call `bool LiveTimeline::prepareHandoffs(int64_t cut)` on the designated offline processing thread with exclusive access. Include all intended outgoing cuts in the checkpoint list. This operation allocates storage for up to eight continuations, renders each without later events, and restores the incoming instance at the selected checkpoint. A missing checkpoint, running timeline, plugin failure or invalid PCM fails preparation. Discard failed preparations. Each continuation stores up to 480 mono float samples. A new prime or applied plan edit invalidates the preparation.

At the exact cut, use `LiveTimeline::Handoff handoffPrepared(LiveTimeline& next, uint64_t base, uint64_t version, uint64_t run, int64_t cut) noexcept` instead of handoff. Ownership, revision, prefix and pass checks still apply. This method performs no plugin calls. It checks at most 4096 prior MIDI events and mixes up to 480 stored frames. Missing outgoing audio or an incoming instance that was not cued at cut gives unprepared. Keep playing the original instance after rejection. No live synthesis fallback is implicit. Retire the old timeline after success. A new incoming timeline must have its own prepared continuations for later changes.

In the independent host, the prepared switch and first block are timed together at tick 48. Preparation, device scheduling and other tracks are excluded. Compare the complete waveform to ordinary handoff, including seeking into the fade. A second switch one third of the way through is checked against two successive smoothstep mixes.

Windows x64 LLVM-MinGW 23.1.6, 44.1/48/96 kHz, 32/64/128 frames, 32 repeats per setting. In one run per build, C++17 and C++20 each met 288/288 block durations for the prepared switch plus first block. Maxima were 32.5 and 25.7 microseconds respectively. This excludes offline work. A separate C++20 spectral loops and bends test missed 1/2000 at 96 kHz and 256 frames during concurrent checks. No production DAW or listening test.

### 0.24.0 · Keeping the same voice across tempo edits

[Resource interface](../../../../../../../examples/sdk/offline-singing/clap/live_formants.h) · [Reference and diagnostics](../../../../../../../examples/sdk/offline-singing/clap/live_resources.hpp) · [Timeline](../../../../../../../examples/sdk/offline-singing/clap/live_timeline.hpp) · [Tests](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp)

For an edit that may change timing but must preserve the selected material, start with a trusted, activated voice. Verify its source and version pins first. Use exclusive offline access to both plug-ins. Capture once before playback and retain the same reference for each candidate. The independent test also covers a null reference, insufficient budget and rejection of a switch to an unguarded timeline.

```cpp
using namespace ostf_example;
LiveResources::Reference ref;
const auto result = LiveResources::capture(ref, currentPlugin, 64u << 20);
if (result.issue != LiveResources::Issue::ok) return false;
LiveTimeline current(currentPlugin, ref);
const auto difference = ref->check(replacementPlugin);
if (difference.issue != LiveResources::Issue::ok) return false;
LiveTimeline candidate(replacementPlugin, ref);
// Prime both off the device callback. Keep one timeline per activation.
```

`LiveResources::capture(Reference& out, const clap_plugin_t*, size_t budget)` and `check(const clap_plugin_t*) const` return Result with issue, one-based channel, program 0/1, zero-based row (UINT32_MAX for a program) and resource field. unavailable means no compatible extension, invalid means the visitor failed or returned invalid data, limit covers allocation and budget, and mismatch reports the first differing field. The budget covers field descriptors plus payload, excluding vector capacity and allocator overhead. Capture failure leaves out unchanged. The example budget is 64 MiB. A full copy of private audio is retained until the final reference is released. Do not persist, log or distribute the reference. Reclaim it outside playback.

The constructor taking a reference verifies it at every prime. handoff and handoffPrepared require the same reference object, returning resourcesChanged for different references or mixed guarded and legacy timelines. The one-argument constructor retains the previous behavior. For a deliberate singer change, verify the new material and start a new reference. Recreate the timeline after deactivation. Existing clap.state continues to hold pins only.

`org.ostf.example.live-resources/1` visits ordered fields within one build and architecture. Compare each field together with its address and byte count. The stream includes the actual singer, bank, editions, source kind, ordered formants, default channel IPA, breath bindings, resolved phones, key, seed, recorded PCM and playback markers, phase and spectral mode. It excludes synthesized pickup durations, gates, automation, score text and transport. Check timing, score identity and expression independently. This is an equality check on prepared inputs. The host remains responsible for authenticating external files and model dependencies.

The default test changes scale under unchanged identifiers, then changes the singer version. The --tracking bank test flips one bit in recorded audio and one in an inhale independently and selects a different spectral mode. It checks survival of the reference after destroying the first instance. The transition timing diagram is unchanged.

### Selecting another singer without replacing a held note

[Resource comparison](../../../../../../../examples/sdk/offline-singing/clap/live_resources.hpp) · [Host switch](../../../../../../../examples/sdk/offline-singing/clap/live_timeline.hpp) · [Synthetic and recorded tests](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp)

Use the host example with live-resources/1 and two separately prepared instances. Keep the same base voice and same score timing and expression on both. Authenticate the new source and prepare the requested singer in program 1. Capture a distinct reference for each instance. On the worker, call:

```cpp
using namespace ostf_example;
LiveResources::Alternate change;
auto result = LiveResources::prepareAlternate(change, before, after, channel,
                                              OSTF_VOICE_SYNTH, requested);
if (result.issue != LiveResources::Issue::ok) return false;
```

Here before and after are LiveResources::Reference, channel is 1–16, requested is an ostf_live_identity_t with all four identifiers, and a recorded bank uses OSTF_VOICE_RECORDED. Supply the actual captured references to the corresponding LiveTimeline constructors. All other channel/program resources must be byte-identical. The target slot must have the requested kind and identifiers and the same ordered key, seed, language and resolved phone fields as program 0. Previously absent program 1 is allowed. Replacing material under the same program 1 identity is rejected. A failure returns invalid or mismatch without replacing a previous choice. Discard a failed request. Retain successful choices off the callback until the switch returns.

Prime the candidate with a checkpoint at cut. Schedule the first program 1 change on that channel at cut before any same-frame attack. Place it at or before the pickup, not after a new note has started. Call candidate.prepareHandoffs(cut) offline. The original instance needs no checkpoint at cut. Split the callback at cut and use:

```cpp
auto status = current.handoffAlternate(candidate, base, version, run, cut, change);
if (status != LiveTimeline::Handoff::ok) return false;
```

The method checks the two references, run, plan versions, cursor and rendered MIDI prefix. An earlier program 1 selection, a missing or duplicate selection, or a preceding same-frame attack returns selection. An unrelated choice returns resourcesChanged. Keep the current timeline after rejection. On success use the candidate, reclaim the old instance later, and retain the candidate reference for tempo edits. A previous transition is preserved. No extra fade is started on the coincident attack. The host still owns score and expression validation.

The comparison uses the same PCM as delaying selection until the next note. CC22 continuations stay with the original singer. Reuse of a previously selected program and changes to the base bank are outside this path. The ordinary voice transition diagram still applies to tempo edits.

### Returning to a previously selected singer

[CLAP extension](../../../../../../../examples/sdk/offline-singing/clap/live_formants.h) · [Timeline](../../../../../../../examples/sdk/offline-singing/clap/live_timeline.hpp) · [Worker](../../../../../../../examples/sdk/offline-singing/clap/live_tempo.hpp) · [Comparison](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp)

After a guarded LiveTimeline is primed and before publication, copy its immutable LiveTimeline::Routes with routing(). The optional org.ostf.example.live-routing/1 interface describes active channels 1–16, programs 0 and 1, actual source kind and identity, availability of inhale and exhale, and per-row key, 48 kHz pickup, gate and continuation eligibility. The extension borrows strings only for this activation. The host copies them offline. Missing support or an unguarded timeline yields an empty routing handle. Existing playback and clap.state remain unchanged.

On the worker use the full authored score, with zero advance48. Include one program change for the requested channel at the edit tick. Place it before any new attack or breath there and no later than the selected consonant pickup. Both program lines must already be prepared. For example, switch to the synthesized program at tick 600:

```cpp
using namespace ostf_example;
LiveTimeline::Edit edit;
auto result = clock.stageSelection(edit, base, base+1, 600, score, routes,
                                   1, 0, OSTF_VOICE_SYNTH, expected);
if (result != LiveTempo::Result::ok) return false;
```

Here clock is the prepared LiveTempo, expected is the ostf_live_identity_t and routes is the copied handle. At the block boundary use timeline.apply(edit). The host hands over the edit by pointer and reclaims it and the handle off the audio thread. Repeat with the next revision and the same handle until the next prime. An edit bound to another preparation is stale even at identical rates and revision numbers.

The worker returns identity for different singer or bank identifiers, versions or kind, selection for a missing, duplicate or misplaced change, noInventory or missingProgram for unavailable routes, missingBreath for an unbound air packet, lyric for a row/key or CC22 ownership mismatch and stale for incompatible explicit timing. Regular staging diagnostics apply, including order for pickups scheduled too late. Rejected edits leave playback untouched. Authored controls stay at their original ticks. Recorded rows require vowel targets, not previously scheduled attack times.

The synthetic example changes from B to A during a multi-unit note, then back to B during the next note. The recording example checks the waveform against a separately restored complete score after a tempo change, including seeks to both switching points and the beginning. These are switches among two loaded voices. No waveform crossfade is added at a program change.

### LiveHistory · CLAP example 0.26.0

日本語 — 3人目を使う場合は歌手ごとに独立したインスタンスを用意し、歌詞とテンポを含むフレーズごとに LiveTimeline を準備します。最初のチェックポイントを子音の先行分も含めて配置します。前の声の余韻と次の声は加算されます。最大16区間で、各区間は最長60秒です。発音中の切り替えは下記の select を使います。

English — Keep an exclusive instance and a guarded LiveTimeline per phrase, each with its own singer, lyrics and tempo map. Place the first checkpoint including the pickup. Releases may overlap subsequent attacks. This supports up to 16 phrases of up to 60 seconds each. For held notes see select below.

Español — Prepare una instancia exclusiva y un LiveTimeline verificado por frase con su cantante, letra y tempo. Sitúe el primer punto incluyendo la anticipación. Se suman la cola y el ataque siguiente. Hasta 16 frases de 60 segundos cada una. Para notas sostenidas consulte select.

简体中文 — 每个乐句使用独立实例和经校验的 LiveTimeline，分别准备歌手、歌词和速度。放置首个检查点时计入辅音提前量。上一句的尾音与下一句的起音叠加。最多 16 句，每句最长 60 秒。持续音内切换请见下文 select。

```cpp
// Worker, after LiveResources::capture and LiveTempo::prime for each plan
ostf_example::LiveHistory history(81);
if (!history.append(a, a.planRevision(), 0, lengthA) ||
    !history.append(b, b.planRevision(), secondStart, lengthB) ||
    !history.append(c, c.planRevision(), thirdStart, lengthC)) return false;
// On audio, after publishing by pointer
auto result = history.render(transport, 81, mono, frames, preroll);
```

[LiveHistory](../../../../../../../examples/sdk/offline-singing/clap/live_history.hpp) borrows the plans. Use one sample rate and separate processing instances. Keep all plans and plug-ins alive and exclusive until retirement off audio. Publish the finished history once. Rebuild on edits. Include a checkpoint at each frequent seek or loop start in every overlapping phrase.

`bool append(LiveTimeline&, uint64_t version, int64_t start, unsigned length)` takes absolute start and local length in frames. Append in nondecreasing start order. A failed check returns false. Supply nonempty MIDI with all releases, allow for the full tail and leave 256 silent frames after it. The offline check inspects the final 256 samples and last event only. Silence there cannot rule out later material in a delayed source.

`LiveTimeline::Result render(const clap_event_transport_t*, uint64_t version, float* dst, unsigned frames, unsigned preroll=2048) noexcept` uses CLAP seconds and the history revision. Output is an unnormalized mono sum. Allow headroom. Split at transport updates. The discard allowance is shared across clips and wraps per callback. A stale binding, missing clock, stop, invalid loop, insufficient preroll (tooFar) or processing failure mutes the whole valid output buffer. No callback deadline guarantee.

[Independent host test](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) compares 113-frame blocks against three separately rendered synthetic voices, including a tempo change, CC22, overlap, backward seeks and a loop across two boundaries. No recording or production DAW was used for this test.

### LiveHistory::select · CLAP example 0.27.0

日本語 — 同じ長さ・開始位置の録音声と合成声を個別に準備すれば、母音の途中でも切り替えられます。最初の選択が成功すると加算から切り替え再生に移り、先頭の声で始まります。全音源を並行して処理するため、使用する声の数に応じて負荷が増えます。

English — Prepare parallel recorded and synthetic takes with equal start and length to switch during a vowel. The first successful selection changes the entire history from summation to switching, starting with clip zero. CPU cost includes every take, even when muted.

Español — Prepare las voces grabadas y sintéticas con el mismo inicio y longitud para cambiar durante la vocal. La primera selección válida sustituye la suma por cambios a partir de la voz cero. Se procesan todas las voces, incluso las silenciadas.

简体中文 — 录音声与合成声使用相同起点与长度，即可在元音中途切换。第一次选择成功后，整个播放计划从叠加改为从第 0 个声部开始切换。静音声部也会持续处理，负载随声部数增加。

```cpp
// Worker. Place both first checkpoints at frame zero, with room for pickups.
ostf_example::LiveHistory history(4);
if (!history.append(recorded, recorded.planRevision(), 0, length) ||
    !history.append(synth, synth.planRevision(), 0, length) ||
    !history.select(firstFrame, 1) || !history.select(returnFrame, 0)) return false;
```

`bool select(int64_t at, unsigned target) noexcept` accepts an absolute frame and zero-based append index before publication. Prepare each timeline independently with verified assets, the same intended score and tempo, and the appropriate pickup per voice. The host is responsible for matching notes and lyrics. Apply a 5 ms smoothstep transition at each requested frame. Attacks and expression continue on the original local clock. Include seek anchors in every take and allow preroll for all of them. The existing render call and error behavior apply.

Up to 256 switches. Reject stale plans, different spans, absent or repeated targets, unordered or overlapping fades and fades outside the span. No appends after a successful selection. Abort publication if any request fails. Without a successful selection, clips still sum. Existing additive histories need no changes. This is a host example with no new CLAP extension or SDK ABI.

### LivePhrase::addGlide · 0.28.0

For an English diphthong on a five-vowel bank, planVowelGlide proposes two IPA targets without changing the original lyric. Only use the proposal after accepting the approximation.

五母音の音源で英語の二重母音を歌うときは planVowelGlide が2つの IPA 音を提案します。元の歌詞や読みは保持し、近似を許可したときだけ使います。

Para un diptongo inglés en un banco de cinco vocales, planVowelGlide propone dos sonidos IPA. Conserva la letra y la lectura. Aplique la aproximación solo si se acepta.

用五元音音库唱英语双元音时，planVowelGlide 提议两个 IPA 音。保留原歌词和读音，仅在接受近似发音后使用。

```cpp
ostf::singing::FormantLyric source{"eye","eye","en-US","arpabet",{"AY"}};
ostf_example::LivePhrase::Note note{0,120,100,{}};
auto status = ostf_example::LivePhrase::addGlide(note, clock, 60, source, acceptApproximation);
```

[LivePhrase::Glide addGlide(Note&, const LiveTempo&, unsigned key, const FormantLyric&, bool acceptApproximation)](../../../../../../../examples/sdk/offline-singing/clap/live_phrase.hpp) prepares one bare vowel per note on the worker. Keep source strings alive and unchanged through plug-in preparation. The source stays in the host. Only derived rows use the target language ja. Rebuild from the original after tempo edits. With 480 PPQ and 120 → 80 BPM at tick 48, the example places the second vowel at tick 85. CC22 continues the original note. Rendered output matches five manually timed pairs on the synthetic bank.

proposed leaves the note unchanged. applied creates two units using the closest tick to the calculated split (earlier on ties). unavailable covers existing units, invalid key or bounds, embedded NUL and unsupported input. timing covers clock failure, short vowel or an unusable boundary. Inspect planVowelGlide for the source diagnostic. Check prepare and restore separately. No implicit fallback, recorded alias lookup or new CLAP ABI.

### RecordedGlide · CLAP example 0.29.0

日本語 — 英語の二重母音を日本語の録音2件に割り当てます。「sigh」の S AY は「さ」と「い」を同じ音高でつなぎます。ホストが近似を許可した場合だけ適用します。元の歌詞と読みを残し、音源の版や音素が違う場合と、同じ条件の素材が複数ある場合を区別します。

English — Assign an explicit English diphthong to two Japanese recordings on a single note. For “sigh”, S AY uses /sa/ and /i/ at the selected key. Require host consent for the approximation, retain the original lyric and reading and distinguish missing and duplicate recordings.

Español — Asigne un diptongo inglés explícito a dos grabaciones japonesas en una sola nota. Para «sigh», S AY utiliza /sa/ e /i/ a la altura elegida. La aproximación requiere permiso. Se conserva la letra y la lectura y se distingue entre muestras ausentes y duplicadas.

简体中文 — 把明确指定的英语双元音分配到同一音符上的两段日语录音。“sigh”的 S AY 使用目标音高的 /sa/ 和 /i/。需要宿主同意近似发音，保留原歌词和读音，区分缺失和重复的录音。

```cpp
ostf::singing::FormantLyric word{"sigh","reading","en-US","arpabet",{"S","AY"}};
ostf_example::RecordedGlide route;
auto result = route.prepare(clock, 1, 65, 105, 480, 1200, word, singer, samples, accept);
if (result.issue != ostf_example::RecordedGlide::Issue::applied) return false;
ostf_example::LiveRecall::Parts parts{};
parts[0][0] = route.slot;
// Restore the matching recorded pin on a fresh instance before calling restore.
auto status = ostf_example::LiveRecall::restore(plugin, &config, parts, route.score, prepared);
```

[RecordedGlide::Result prepare](../../../../../../../examples/sdk/offline-singing/clap/recorded_glide.hpp) takes a prepared LiveTempo, channel 1–16, MIDI key 36–96, velocity 1–127, start and exclusive end ticks, source FormantLyric, requested ostf_live_identity_t, up to 4096 host-verified ostf_live_recording_t entries and a consent flag. Worker only. Keep the original lyric, identity strings and packets alive and unchanged through restore. The host retains original notation and source IDs. Rebuild after tempo edits. No change to the plug-in ABI.

Version 0.29.0 supported five planVowelGlide pairs with optional s or k. For the expanded inventory see 0.33.0 below. Match ja, exact singer, bank, both versions, key and IPA. The second recording must have no onset. Issue::proposed leaves the output unchanged. Only applied publishes both recordings and the three MIDI events. All failures leave the preceding result intact. Check issue and zero-based unit for argument, onset, nucleus, timing, missing, ambiguous or packet. The packet check covers basic bounds only. Restore validates the actual samples and supplies the two pickup offsets. Check LiveTempo::prime and include an anchor early enough for the first pickup.

At 480 PPQ, 120 BPM changing to 80 BPM at tick 840, the vowel targets are ticks 480 and 1000. The second uses CC22 on the held key. [Independent host](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) compares the output with directly scheduled sample offsets and seeks to both targets. No automatic word lookup or claim of phonetic equivalence.

The private Japanese example used 2159 and 239 frames of pickup at 48 kHz. Convert absolute targets and advances separately, rounding each to nearest with ties to even. At 44.1 kHz the second target is frame 49612 before subtracting the pickup. The packet markers specify scheduling, not perceived vowel onset.

### RecordedPhrase · CLAP example 0.30.0

日本語 — 日本語の読みと英語の音素を同じ録音音源でつなぎます。近似を許可する英語の音符だけに許可フラグを付けます。連続する音符では次の子音に引き継ぎ、休符の前で音を止めます。変換元の歌詞と読み、各録音に対応する音符と音素の位置を確認できます。

English — Sing Japanese readings and explicit English phones with one recorded bank. Consent is per English note. Contiguous notes hand off at the next pickup. A rest releases the voice. Each recording maps back to its source note and derived unit.

Español — Combine lecturas japonesas y fonemas ingleses explícitos con el mismo banco. Autorice la aproximación por nota inglesa. Las notas contiguas se enlazan desde la anticipación siguiente. Antes del silencio se libera la voz. Cada grabación conserva su referencia a la nota y unidad.

简体中文 — 用同一个录音音库连接日语读音和显式英语音素。逐音符允许英语近似发音。连续音符按下一音符的提前量衔接，休止前释放声音。每段录音均可追溯到原音符与发音单元。

```cpp
using Phrase = ostf_example::RecordedPhrase;
Phrase line;
auto status = line.prepare(clock, 1, {
    {180, 480, 65, 90, {"歌","か","ja-JP","",{}}},
    {480,1200, 65,105, {"sigh","reading","en-US","arpabet",{"S","AY"}},true},
    {1500,1800,65, 98, {"い",{},"ja","",{}}}
}, singer, samples);
if (status.issue != Phrase::Issue::applied) return false;
ostf_example::LiveRecall::Parts parts{};
parts[0][0] = line.slot();
// Use a fresh matching pinned instance. Pass line.score() to LiveRecall::restore.
```

[RecordedPhrase::Result prepare](../../../../../../../examples/sdk/offline-singing/clap/recorded_glide.hpp) takes LiveTempo, a one-based channel, a vector of Note, a required singer identity and a vector of recordings. Each note has start and exclusive end ticks, MIDI key, velocity, FormantLyric and optional allowApproximation (default false). Japanese ja and ja-JP use resolveLyric with explicit IPA or a supported single kana. English uses RecordedGlide. Supply the exact ja recording at each key. Same limits as RecordedGlide, up to 1024 derived rows on one monophonic channel. Timing is checked in host frames with [LiveTempo::attackFrame](../../../../../../../examples/sdk/offline-singing/clap/live_tempo.hpp), including the two independent nearest-even roundings. The first attack may precede zero. Include a checkpoint at or before it.

Build on a worker. On applied, notes() owns the source copy, bindings() maps each output row to zero-based note and unit with an approximation flag, slot() borrows bank metadata and PCM, and score() uses vowel ticks. Keep the move-only phrase and bank alive through restore. Rebuild for any singer, tempo or score change. No existing interface needs migration. Other statuses preserve the previous plan. Inspect issue, note, unit and reading. A pickup reaching the preceding vowel or crossing a preceding rest's release returns timing. Consent missing returns proposed. No automatic substitution.

[Host test](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) compares 127-frame playback with directly placed MIDI, checks the silent interval after release and seeks to ticks 480, 1000, 1350 and 1500. Run check_bank_note.py with --tracking and --clap for the calibration aliases. No automatic English dictionary or real DAW coverage.

### RecordedPitchBank · CLAP example 0.31.0

日本語 — ホストが録音素材と目標音高を指定します。子音部分は保持し、必要な母音だけを移調します。歌手を切り替えるときは、録音声の先行時間と合成声の子音の長さを分けて準備します。音符の途中で切り替えを指定しても、その音符の残りの母音は元の歌手が歌います。

English — The host specifies each recording and target key. Keep the consonant prefix and transpose the vowel if needed. Prepare synthetic consonant durations separately from recorded pickups. A program change during a note keeps its remaining vowels with the original singer.

Español — El anfitrión elige cada grabación y altura. Se conserva la consonante y se transpone la vocal cuando hace falta. La anticipación de la grabación y la duración de la consonante sintética se preparan por separado. Las vocales de la nota en curso siguen con la voz inicial.

简体中文 — 宿主指定每段录音和目标音高。保留辅音部分，按需移调元音。录音提前量与合成辅音时长分别准备。音符中途指定换声时，剩余元音仍由原歌手演唱。

```cpp
ostf_example::RecordedPitchBank pitched;
auto result = pitched.prepare(input, {{kaIndex,63},{saIndex,67},{iIndex,67},{iIndex,64}}, 8u<<20);
if (result.issue != ostf_example::RecordedPitchBank::Issue::ok) return false;
ostf_example::RecordedPhrase line;
if (line.prepare(clock, 1, notes, singer, pitched.samples()).issue !=
    ostf_example::RecordedPhrase::Issue::applied) return false;
ostf_example::LiveRecall::Parts parts{};
parts[0][0] = line.slot();
parts[0][1].lyrics = line.synthesisRows();
parts[0][1].alternateSynth = &otherBank;
```

[RecordedPitchBank::Result prepare](../../../../../../../examples/sdk/offline-singing/clap/recorded_pitch_bank.hpp) takes verified 48 kHz recording entries, 1–1024 requests (zero-based source index and target MIDI key) and a byte budget for retained PCM packets including headers. Temporary processing and metadata are separate. Worker only. Input recordings must already be tuned to their declared integer keys. Source and target must be 36–96 and at most an octave apart. Keep the original recordings in the host. The move-only bank owns the derived samples and strings. Keep it and the phrase alive and unchanged through restore.

Check issue and zero-based index. limit covers count or budget, source rejects absent indices, identity rejects incomplete metadata or mixed singer and bank versions, interval rejects out-of-range keys, duplicate rejects repeated targets for the same language and phones, packet rejects invalid source audio or loop markers and tuning rejects an unusable transposed vowel. Failures leave the prior bank intact. The helper never picks a neighboring source.

[RecordedPhrase::synthesisRows()](../../../../../../../examples/sdk/offline-singing/clap/recorded_glide.hpp) provides aligned synthetic lyric rows with automatic pickups and gate lengths calculated at 48 kHz per unit. Rebuild on tempo changes. Existing recording-only callers keep slot(). Pin both programs before restore. Insert MIDI program changes before the desired attack. This example uses an explicit return to the recorded singer after a rest. The host selects a program for subsequent attacks. For a mid-vowel crossfade see LiveHistory::select.

[Host test](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) uses three keys, a tempo change and four seeks. It checks prefix identity, estimates the local vowel period near each requested pitch, and compares switched playback against the unchanged recorded program before and after the synthetic section. The estimate does not measure perceived quality or establish support for arbitrary recordings.

Local integer-lag estimates on four transposed Japanese units at MIDI 63, 67, 67 and 64 differed from target by at most 6.38 cents (48 kHz, 2880 sample windows starting 960 frames into the vowel). Calibration aliases at 58, 62, 62 and 59 differed by at most 4.80 cents.

### RecordedCast · CLAP example 0.32.0

日本語 — 1本の歌唱フレーズで音符ごとに録音音源を指定します。各音源には担当する音符の素材だけが必要です。連続する音符で歌手が交代するときは、次の子音が始まる位置で前の歌手にノートオフを送ります。二重母音の途中で歌手は変わりません。

English — Assign each note of one monophonic phrase to a recorded voice. Supply only the units sung by each voice. When adjacent notes change singers, release the preceding channel at the incoming pickup. Both units of a diphthong stay with the same singer.

Español — Asigne una voz grabada a cada nota de una frase monofónica. Cada voz necesita solo sus propias muestras. Entre notas consecutivas de cantantes distintos, envíe el fin de la nota anterior al comenzar la anticipación siguiente. El diptongo conserva la misma voz.

简体中文 — 为单声部乐句中的每个音符指定录音音库。各音库只需提供分配给自己的素材。相邻音符换人时，在下一个辅音的起点释放前一声道。双元音始终由同一歌手演唱。

```cpp
ostf_example::RecordedCast cast;
auto result = cast.prepare(clock, {{1,firstId,&firstBank},{3,secondId,&secondBank}}, {
    {1,{180,480,63,90,{"歌","か","ja-JP","",{}}}},
    {3,{480,1200,67,105,{"sigh","reading","en-US","arpabet",{"S","AY"}},true}},
    {1,{1200,1800,64,98,{"い",{},"ja","",{}}}}
});
if (result.issue != ostf_example::RecordedCast::Issue::applied) return false;
// Pin each used channel to its own recorded singer in program zero.
auto status = ostf_example::LiveRecall::restore(plugin, &config, cast.parts(), cast.score(), prepared);
```

[RecordedPhrase::Result RecordedCast::prepare](../../../../../../../examples/sdk/offline-singing/clap/recorded_cast.hpp) takes LiveTempo, a vector of Singer (unique one-based channel 1–16, exact identity and a pointer to verified recordings), and a vector of Note (assigned channel and RecordedPhrase::Note). Prepare on a worker. Keep the move-only cast, bank metadata and packet buffers alive through restore. On applied, source(index) returns the original note, bindings() maps each global note and unit to a channel and local row, parts() supplies program-zero slots and score() supplies the ordered MIDI input to restore. Source indices, units and rows are zero-based. Pass the prepared events into LiveTempo::prime. Rebuild on reassignment or tempo changes.

Up to 1024 derived rows. Preserve the previous plan on any refusal. Inspect issue, note, unit and reading as for RecordedPhrase. Unknown or duplicate channels return argument. Pickups reaching the previous vowel or crossing the release before a rest return timing. A joined handoff places note-off before note-on at the same frame. Keep the authored release before a rest. Consecutive notes on the same channel use the existing legato path. Reserve the channels for this phrase. Do not add independent program or pedal changes. No new CLAP binary interface.

[Independent host test](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) uses two partial banks on channels 1 and 3, three pitches and four notes. The second bank uses shortened pickups. The private case partitions a single Japanese recording collection. The calibration case uses tone aliases. Neither constitutes a listening test with two real singers.

The two handoffs used 1079 and 239 source frames of advance for Japanese recordings and 960 and 1920 for calibration aliases. At 44.1, 48 and 96 kHz, 97-frame playback and five seeks matched direct MIDI placement, including the rest.

### Recorded English CV · 0.33.0

planJapaneseCV proposes Japanese IPA for one explicit English vowel with an optional onset. Inspect onsetChanged and retain the original lyric before accepting a substitution.

planJapaneseCV は英語の母音とその前の子音を日本語音源用の IPA に近似します。onsetChanged で子音の変化を確認し、元の歌詞と発音を保持してから適用します。

planJapaneseCV propone IPA japonés para una vocal inglesa explícita con consonante inicial opcional. Revise onsetChanged y conserve la letra y la pronunciación originales.

planJapaneseCV 将显式英语元音和可选的起始辅音近似为日语音库的 IPA。应用前检查 onsetChanged，保留原歌词与发音。

[RecordedGlide::prepare](../../../../../../../examples/sdk/offline-singing/clap/recorded_glide.hpp) and RecordedPhrase now accept simple vowels and the onset proposals from planJapaneseCV. Inspect the proposal before setting allowApproximation on each affected note. Keep the original source outside the render rows. Existing S AY and K AY remain two rows. A simple vowel yields one row and no CC22. The example still requires an exact ja recording of each proposed target. No implicit dictionary, new CLAP ABI or score rewrite.

```cpp
ostf::singing::FormantLyric source{"display","reading","en","arpabet",{"TH","AA"}};
auto proposal = ostf::singing::planJapaneseCV(source, 18000);
ostf_example::RecordedPhrase line;
auto status = line.prepare(clock, 1, {{240,600,65,95,source,accept}}, singer, samples);
```

See the [host test](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) for the explicit sequence TH AA, ʃ i, N AA, m ɑ compared with さ, し, な, ま. It checks recording selection, consent, playback and two seek positions. The original phones stay in notes(). The rendered target is in slot().lyrics. No real DAW or listening test.

### RecordedPhrase groups · 0.34.0

For clusters and final consonants, planJapaneseSyllable lets the host specify each added support vowel and trace every rendered group back to its source phones.

planJapaneseSyllable は連続子音と語末子音に補う母音をホストが指定できる機能です。補助母音を明示し、元の音素の位置を保持します。

Para grupos consonánticos y consonantes finales, planJapaneseSyllable permite especificar cada vocal de apoyo y conservar la posición de los fonemas originales.

处理连续辅音和词尾辅音时，planJapaneseSyllable 允许宿主指定每个辅助元音，并保留原始音素位置。

```cpp
using Phrase = ostf_example::RecordedPhrase;
Phrase::Note note{600,1500,65,96,{"unit","reading","en","arpabet",{"S","K","AY","N"}},
                  true,{{300,1,"AA"},{600,2},{1200,1,"AA"}}};
Phrase line;
auto status = line.prepare(clock,1,{note},singer,samples);
```

[RecordedPhrase::Note::groups](../../../../../../../examples/sdk/offline-singing/clap/recorded_glide.hpp) is optional and applies to English only. Each Group supplies an absolute vowel tick, source token count and optional support vowel. The main group starts at the score note target. Initial groups may precede that target. Every group ends at the next target or the note end. Allow for the first recording pickup when choosing the initial checkpoint. Reject collisions with an earlier vowel or release. Rebuild after tempo edits. An empty vector retains prior behavior. No CLAP binary changes.

The example uses 480 PPQ, 120 BPM changing to 80 BPM at tick 840. Targets 300, 600, 1027 and 1200 select さ, か, い and な. This adds two audible vowels. The source is preserved in notes(). Each binding records firstPhone, count and support. Both rows of the glide refer to the same input pair. Only one note-on is sent, followed by CC22 for each subsequent row. At a joined [channel switch](../../../../../../../examples/sdk/offline-singing/clap/recorded_cast.hpp), release the previous singer at the first pickup including any preceding support. Invalid partitions return nucleus, onset or timing with the group index. Use planJapaneseSyllable for the precise source diagnostic. The [test host](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) compares against four manually placed events and a final release.

### RecordedPhrase automaticSupport · 0.35.0

timeJapaneseSyllable proposes timing for one explicit English syllable without phone times. Choose the added support vowel and check each recording pickup.

timeJapaneseSyllable は音素時刻のない英語1音節を対象に、主母音の開始位置を保って発音時刻を提案します。補助母音はホストが選び、録音ごとの先行時間を反映できます。

timeJapaneseSyllable propone tiempos para una sílaba inglesa explícita sin marcas temporales. El anfitrión elige la vocal de apoyo y aporta las anticipaciones de las grabaciones.

timeJapaneseSyllable 为没有音素时刻的单个英语音节提议时间，保留主元音起点。宿主选择辅助元音并提供录音提前量。

```cpp
using Phrase = ostf_example::RecordedPhrase;
Phrase::Note note{600,1500,65,96,{"unit","reading","en","arpabet",{"S","K","AY","N"}}};
note.allowApproximation = true;
note.automaticSupport = "AA";
Phrase line;
auto result = line.prepare(clock,1,{note},singer,samples);
```

[RecordedPhrase](../../../../../../../examples/sdk/offline-singing/clap/recorded_glide.hpp) uses the automatic path only for English with empty groups and nonempty automaticSupport. Explicit groups always win. Keep the source note unchanged. Use bindings() and score() to inspect proposed rows and target ticks after successful preparation. The caller still selects the support and permits the approximation. Missing permission returns proposed. Check timing for collisions, short notes or pickups requiring a support target before tick zero. Other bank and phoneme diagnostics follow the explicit path.

[LiveTempo::sourceTick](../../../../../../../examples/sdk/offline-singing/clap/live_tempo.hpp) finds the nearest tick to an absolute source frame within zero to end, preferring the earlier tick at a tie. Rebuild the phrase for tempo or singer edits. In the [host test](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp), at 480 PPQ with 120 BPM changing to 80 at tick 840, the main target stays at tick 600. The offglide starts at 1213 and the coda target is 1480. At constant 120 BPM the coda target becomes 1469. The initial support depends on the next recording's pickup. No word lookup, language detection or CLAP ABI change.

### RecordedWords · 0.36.0

resolveWordPronunciation selects syllables from a versioned host lexicon. Explicit phones take precedence, then the pronunciation lyric, then display text.

resolveWordPronunciation はホストが指定した版の辞書から音節を取り出します。手入力の音素を優先し、音素がないときは読み、読みもないときは表示歌詞を使います。

resolveWordPronunciation selecciona sílabas del diccionario versionado del anfitrión. Se priorizan los fonemas explícitos, después la lectura y finalmente el texto visible.

resolveWordPronunciation 从宿主提供的指定版本词典中选择音节。优先使用手工音素，其次是读音，最后才是显示歌词。

```cpp
using Words = ostf_example::RecordedWords;
ostf::singing::LexiconEntry entry{{"host","1","a"},"en","mama","arpabet",{{"M","AA"},{"M","AH"}}};
Words::Word word{{"display","mama","en"},{"host","1"},{{240,1200,65,95,2}},true};
Words words;
auto result = words.prepare(clock,1,{word},{entry},singer,samples);
if (result.issue != Words::Issue::ok) return false;
ostf_example::LiveRecall::Parts parts{};
parts[0][0] = words.slot();
// Restore a matching recorded pin, then pass words.score() to LiveRecall::restore.
```

[RecordedWords::Result prepare](../../../../../../../examples/sdk/offline-singing/clap/recorded_words.hpp) takes LiveTempo, a one-based channel, words, candidate entries, a singer identity and recordings. Each Word holds the source lyric, dictionary key, gates, allowApproximation and optional automaticSupport. A Gate contains start and exclusive end ticks, key, velocity and syllable count (default one). Assign every syllable once. Inside a gate the example divides elapsed time equally and rounds to ticks. It sends one attack and uses CC22 for subsequent units. Separate gates retain their own attacks. At 480 PPQ, 120 BPM changing to 80 at tick 840, the second syllable in the example starts at tick 810.

Worker only. Keep words and bank alive through restore. Rebuild when a dependency changes. On success readings() retains dictionary choices and owned syllables. Use positions()[bindings()[row].note] to find the zero-based word, gate and syllable. On failure preserve the previous plan. Check issue for limit (1024 words or syllables), lookup, assignment, timing or phrase. Inspect position and the nested lookup or phrase diagnostic and unit. Existing RecordedPhrase input remains available for manual times. No new CLAP ABI. The [host test](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) uses two small host-provided entries, four syllables and three MIDI attacks. General dictionary coverage remains untested.

### RecordedWords · 0.37.0

reviseWordPronunciation keeps manual syllables separate from a versioned dictionary reading. Re-resolve the original before editing. A changed base rejects the entire edit.

reviseWordPronunciation は、辞書から得た元の発音と音節ごとの手修正を分けて保持します。編集時に元の歌詞を再検索し、辞書の版や発音が変わっていたら修正全体を拒否します。

reviseWordPronunciation separa las sílabas editadas de la lectura del diccionario. Vuelva a resolver la palabra antes de editar. Si cambia la base, se rechaza toda la edición.

reviseWordPronunciation 将手动修改的音节与词典原读音分开保存。编辑前请重新查询原词，若基础数据已变更则拒绝整次修改。

```cpp
// After the successful 0.36.0 example, still on the preparation worker
word.base = words.readings()[0];
word.edits = {{1,"ipa",{"n","ɑ"}}};
word.gates[0].boundaries = {930};
auto changed = words.prepare(clock,1,{word},{entry},singer,samples);
if (changed.issue != Words::Issue::ok) return false;
parts[0][0] = words.slot();
```

[RecordedWords](../../../../../../../examples/sdk/offline-singing/clap/recorded_words.hpp) keeps readings() unchanged by edits. revisions() exposes effective and manual per word. Edits require a saved base. Issue::revision reports the nested revision error and position.word and position.syllable before gate assignment. Keep the previous plan on failure. Clear both base and edits to follow the current dictionary. Empty boundaries retain equal elapsed times. Otherwise give exactly count minus one increasing absolute ticks strictly inside each gate. Wrong counts return assignment and invalid times return timing. CC22 retains the attack and the recording pickup is scheduled before the target. Recompile the example. The CLAP ABI is unchanged.

| Target | First | Second | End |
| --- | --- | --- | --- |
| Automatic | 240 | 810 | 1200 |
| Edited | 240 | 930 | 1200 |

[Host test](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) compares the edit against direct MIDI across the tempo change at 840 and seeks to 995. 第2音節の目標を810から930へ移し、995から再生します。 La segunda sílaba pasa del pulso 810 al 930 y se reanuda en 995. 第二音节目标从 810 移到 930，在 995 处恢复播放。

### RecordedWords · 0.38.0

splitEnglishWord groups flat English ARPAbet into syllables before lookup. It preserves lexical stress as metadata. The example does not change volume automatically.

splitEnglishWord は英語辞書の ARPAbet 音素列を検索前に音節へ分けます。強勢は音節ごとに記録し、接続例では自動で音量を変えません。

splitEnglishWord separa una secuencia inglesa ARPAbet en sílabas antes de la consulta. Conserva el acento léxico como metadato. El ejemplo no ajusta el volumen automáticamente.

splitEnglishWord 在查询之前将英语 ARPAbet 音素序列拆分为音节。保留每个音节的重音信息，示例不会自动调整音量。

```cpp
auto flat = ostf::singing::splitEnglishWord({"host","1","a"},"en","mama",{"M","AA1","M","AH0"});
if (flat.issue != ostf::singing::EnglishWord::Issue::ok) return false;
ostf_example::RecordedWords words;
ostf_example::RecordedWords::Word word{{"display","mama","en"},{"host","1"},{{240,1200,65,95,2}},true};
if (words.prepare(clock,1,{word},{flat.entry},singer,samples).issue !=
    ostf_example::RecordedWords::Issue::ok) return false;
```

[RecordedWords](../../../../../../../examples/sdk/offline-singing/clap/recorded_words.hpp) exposes readings()[0].stress. Use flat.spans for source indices. Unknown dictionary tokens stop before preparation. Check the phrase diagnostic for unsupported bank mappings. The [test](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) compares normalized syllables with pre-split input and verifies direct MIDI playback, a prepared seek and rejection after changing only the stress. Rebuild on the worker. No CLAP ABI changes.

### RecordedWords · 0.39.0

VocalStress shapes the level of each vowel during held singing. Enable applyStress for dictionary stress in the example. The default keeps previous levels.

VocalStress は、音符を保ったまま母音ごとに強弱を付けます。接続例で辞書の強勢を使う場合は applyStress を有効にします。既定では従来の音量を保ちます。

VocalStress ajusta el nivel de cada vocal durante una nota sostenida. Active applyStress para usar el acento del diccionario en el ejemplo. El nivel anterior se conserva por defecto.

VocalStress 在持续音符内逐个调整元音强弱。示例中启用 applyStress 可应用词典重音，默认保留原音量。

```cpp
// Continue the 0.38.0 example on the preparation worker
word.applyStress = true;
if (words.prepare(clock,1,{word},{flat.entry},singer,samples).issue !=
    ostf_example::RecordedWords::Issue::ok) return false;
parts[0][0] = words.slot();
// Restore on an inactive instance with the new score and slot together
```

[RecordedWords](../../../../../../../examples/sdk/offline-singing/clap/recorded_words.hpp) marks the first non-support packet per syllable, excluding subsequent glide packets. The offset equals packet pre and the duration uses that packet's tempo-mapped target interval. Issue::timing rejects windows below 30 ms. Stress follows the resolved base, including when phones are edited. Rebuild on timing, bank or dictionary changes.

[LiveRecall::Slot](../../../../../../../examples/sdk/offline-singing/clap/live_recall.hpp) accepts an empty stress list or one Stress per lyric. [OSTF_LIVE_STRESS_V1](../../../../../../../examples/sdk/offline-singing/clap/live_formants.h) adds an optional inactive setter set(plugin, channel, program, row, kind, begin48, duration48) returning uint32_t. Channel 1–16, program 0–1, zero-based row. Kind 0 clears with zero times, 1 unstressed, 2 primary, 3 secondary. Times are 48 kHz frames from packet attack and window length. MISSING for unknown row, ACTIVE after activation, ARGUMENT for invalid values, non-sustained packets or conflicting manual accent. Older hosts omit this extension. Hosts must keep the settings for recall. An old plug-in missing the requested extension fails preparation. Existing accent and pitch extensions are unchanged. Avoid crossing an unfinished manual accent with a stressed continuation. [Host test](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) checks CC22, seeks and block sizes.

### RecordedWords · 0.40.0

alignKatakanaWord checks an authored katakana reading against English dictionary syllables. A mismatch leaves the original reading intact and produces no playable prefix.

alignKatakanaWord は手入力のカタカナ読みを英語辞書の音節と照合します。一部だけが一致した場合は元の読みを保ち、途中までの再生データを返しません。

alignKatakanaWord coteja una lectura en katakana con sílabas del diccionario inglés. Si hay discrepancias conserva el original y no entrega un fragmento reproducible.

alignKatakanaWord 将手写片假名读音与英语词典音节对齐。若仅部分匹配，保留原始读音且不输出可播放的片段。

```cpp
using Words = ostf_example::RecordedWords;
auto flat = ostf::singing::splitEnglishWord({"host","1","a"},"en","mama",{"M","AA1","M","AH0"});
Words::Word word{{"mama","ママ","en"},{"host","1"},{{240,1200,65,95,2}}};
word.alignKatakana = true;
Words words;
auto result = words.prepare(clock,1,{word},{flat.entry},singer,samples);
if (result.issue != Words::Issue::ok) return false;
parts[0][0] = words.slot();
```

[RecordedWords](../../../../../../../examples/sdk/offline-singing/clap/recorded_words.hpp) uses the exact display key only when alignKatakana is enabled. This opts into Japanese rendering with the written vowels. Count rendered units in each gate, including support vowels. Supply boundaries for authored timing. An attached long mark adds no separate event. alignments()[i] stores the optional dictionary and links. readings()[i] is the Japanese base for subsequent manual edits. To identify a source phone, map positions()[bindings()[row].note].syllable to the corresponding link. Issue::alignment reports alignment, byteOffset, position.word and the dictionary syllable during matching. For lookup failures inspect lookup. Previous plans survive failures. Recompile the example. No new CLAP ABI. [Host test](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) covers ママ, a rejected マナ, a missing version and a prepared seek.

### RecordedWords · 0.41.0

timeKatakanaWord allocates elapsed time within a gate using long marks, stress, offglides and support consonants. Explicit host boundaries still take priority.

timeKatakanaWord は長音・強勢・二重母音の後半・補助子音に応じて、音符の長さを実時間で配分します。ホストが明示した時刻を優先します。

timeKatakanaWord distribuye el tiempo de la nota según el alargamiento, el acento, el final del diptongo y las consonantes. Prevalecen los límites explícitos del anfitrión.

timeKatakanaWord 根据长音、重音、双元音后半部及辅助辅音分配音符内的实际时间。宿主指定的边界优先。

```cpp
// With the 0.40.0 dictionary, word and clock
word.source.pronunciation = "マーマ";
word.gates[0].weightKatakana = true;
auto timed = words.prepare(clock,1,{word},{flat.entry},singer,samples);
if (timed.issue != Words::Issue::ok) return false;
parts[0][0] = words.slot();
```

[RecordedWords::Gate](../../../../../../../examples/sdk/offline-singing/clap/recorded_words.hpp) defaults to equal elapsed time. With weightKatakana and empty boundaries, enable alignKatakana and supply one to 64 aligned units per gate. Missing alignment returns assignment. An interval larger than UINT32_MAX source frames or collapsed targets return timing. Rebuild on tempo changes. Manual boundaries override weighting. applyStress affects gain independently. Recompile the example. No new CLAP ABI.

| 480 PPQ · 120 → 80 BPM at 840 | First tick | Second tick | End |
| --- | --- | --- | --- |
| Equal | 240 | 810 | 1200 |
| マーマ · 270 / 100 | 240 | 995 | 1200 |
| Explicit | 240 | 930 | 1200 |

[Host test](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) compares CC22 at tick 995 with 113-frame blocks and a prepared seek to 1050. 長音と強勢で最初の母音が伸び、テンポ変更後に次の音節へ移ります。 La primera vocal se alarga hasta después del cambio de tempo. 第一个元音延长至变速点之后。

### RecordedWords · 0.42.0

readKanaWord reads Japanese kana directly. timeKanaWord assigns durations without a dictionary. Check the selected bank for each required recording.

readKanaWord は日本語のカナを直接読み、timeKanaWord は辞書を使わずに発音時間を配分します。指定した音源に各発音の録音があるかは別に確認します。

readKanaWord lee kana japonés y timeKanaWord distribuye el tiempo sin diccionario. Compruebe cada grabación en el banco seleccionado.

readKanaWord 直接读取日语假名，timeKanaWord 无需词典即可分配时长。请另行检查指定音库中的录音。

```cpp
using Words = ostf_example::RecordedWords;
Words::Word word{{"愛称","まーな","ja-JP"},{},{{240,1200,65,95,2}}};
word.literalKana = true;
word.gates[0].weightKatakana = true;
Words words;
if (words.prepare(clock,1,{word},{},singer,samples).issue != Words::Issue::ok) return false;
parts[0][0] = words.slot();
```

[RecordedWords](../../../../../../../examples/sdk/offline-singing/clap/recorded_words.hpp) requires an empty dictionary key and alignKatakana disabled in literalKana mode. Use kanaWords()[i] for original spans and readings()[i] for the generated base. Count packets, with no separate packet for a long mark. Manual gate boundaries take precedence. Issue::kana reports kana and byteOffset. Issue::phrase reports missing bank rows. Keep the previous plan on failure. Existing callers remain on the original path. Recompile the example. No new CLAP ABI.

[Host test](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) uses an empty dictionary. With a tempo change at 840 the target for な is 947. まーなでは「ま」を「な」の2倍に配分します。 En まーな, ま dura el doble que な. 在まーな中，ま的时长为な的两倍。

### RecordedWords · 0.43.0

Enable closures to let っ or ッ silence the preceding vowel before the next pickup. The player retains the note and its pitch controls.

促音の処理を有効にすると、「っ」「ッ」で直前の母音を絞り、次の子音が始まるまで無音にします。音符とピッチ制御は維持します。

Active los cierres para silenciar la vocal anterior a っ o ッ hasta el ataque siguiente. Se conservan la nota y los controles de tono.

启用促音处理后，っ或ッ会使前一元音渐弱至静音，直到下一辅音开始。保留音符和音高控制。

```cpp
using Words = ostf_example::RecordedWords;
Words::Word word{{"まっか",{},"ja"},{},{{240,1200,65,95,2}}};
word.literalKana = word.allowClosures = true;
word.gates[0].weightKatakana = true;
Words words;
if (words.prepare(clock,1,{word},{},singer,samples).issue != Words::Issue::ok) return false;
parts[0][0] = words.slot();
```

[RecordedWords](../../../../../../../examples/sdk/offline-singing/clap/recorded_words.hpp) counts two sounding units. Rebuild after clock or bank changes. Manual boundaries set the next target. The preceding unit includes the closure. Issue::timing rejects collapsed ticks or at most 192 source frames from closure to the next pickup or release. [LiveRecall](../../../../../../../examples/sdk/offline-singing/clap/live_recall.hpp) negotiates [OSTF_LIVE_CLOSURE_V1](../../../../../../../examples/sdk/offline-singing/clap/live_formants.h) when CC24 occurs. Inactive enable(plugin, channel, true) opts a channel into CC24 with held MIDI key as value. Query status(plugin, channel, &accepted, &rejected) after each block. Missing extension fails recall. Wrong key or duplicate closure consumes no row. Hosts must retain and restore this optional control. Existing extension layouts are unchanged.

[Host test](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) changes tempo at 840. CC24 at 700 closes the vowel. CC22 precedes target 894 by the recording pickup. Seek points at 760 and 1050 check silence and resumed audio. No isolated S or SH hold in this example.

### RecordedWords · 0.44.0

VocalFricative holds a host-marked interval of the next recorded onset. Enable it for a closure before a matching consonant. The ordinary closure stays silent.

VocalFricative は、次の子音の録音からホストが指定した区間を促音の間だけ繰り返します。指定がない閉鎖区間は従来どおり無音です。

VocalFricative sostiene un intervalo del ataque siguiente marcado por el anfitrión. Se activa en el cierre antes de la consonante. Sin indicación se conserva el silencio.

VocalFricative 在促音期间循环宿主标记的下一辅音录音片段。未指定时闭锁段仍为静音。

```cpp
using Words = ostf_example::RecordedWords;
Words::Word word{{"まっし",{},"ja"},{},{{240,1200,65,95,2}}};
word.literalKana = word.allowClosures = word.gates[0].weightKatakana = true;
Words words;
if (words.prepare(clock,1,{word},{},singer,samples).issue != Words::Issue::ok) return false;
if (!words.bindFricative(1, first, end)) return false;
parts[0][0] = words.slot();
```

[RecordedWords::bindFricative](../../../../../../../examples/sdk/offline-singing/clap/recorded_words.hpp) on the worker takes the zero-based following row, first frame and exclusive end of the host-verified interval. Rebind after each successful prepare. False for row zero, unknown row, gap, wrong onset or invalid interval. Use the selected recording's 48 kHz packet, not the raw file clock.

[LiveRecall::Slot::fricatives](../../../../../../../examples/sdk/offline-singing/clap/live_recall.hpp) is empty or parallel to lyrics. [OSTF_LIVE_FRICATIVE_V1](../../../../../../../examples/sdk/offline-singing/clap/live_formants.h) adds inactive set(plugin, channel, program, row, begin48, end48) returning uint32_t. Channel 1–16, program 0–1, row at least one. Both times zero clear. ACTIVE, ARGUMENT, MISSING, ONSET and TIMING report refusal. Only recorded s and ɕ are accepted. CC24 on the held program starts the interval without consuming the following row. Restore rejects an unmatched window, an intervening release or an owner change. No automatic phonetic detection. Hosts retain window settings. Existing extension layouts remain unchanged.

[Host test](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) uses the middle half of the pickup to exercise transport on まっし within a note and まっ / さ across adjacent notes. A gap rejects binding. These test windows have no listening or isolation certification.


### Fricative ownership · 0.45.0

A held note retains the singer that began it, including CC24 and the CC22 continuation. When the next syllable starts a separate note, keep the same singer through the pickup if the preceding closure borrows its recording. Select the alternate before the first note to move the whole pair.

音符の途中で歌手を変更しても、促音とその直後の CC22 は元の歌手でつながります。次の音符の録音から摩擦音を借りる場合、その間に歌手をまたぐ変更は拒否します。両方を替えるには最初の音符の前に選択します。

La nota sostenida conserva la voz inicial durante CC24 y CC22. Si el cierre usa la grabación de la nota siguiente, ambas deben usar la misma voz. Para cambiar las dos, seleccione la otra voz antes de la primera nota.

持续音符的 CC24 和 CC22 保留起始歌手。若闭锁段借用下一音符的录音，则两者必须使用同一歌手。如需一起切换，请在首个音符前选择。

[OSTF_LIVE_CLOSURE_ROUTES_V1](../../../../../../../examples/sdk/offline-singing/clap/live_formants.h) is an optional read-only companion to the original routing extension. On an exclusively held active instance, bool row(plugin, channel, program, index, enabled, begin48, end48) copies the channel switch and following row's half-open recording interval. Channels 1–16, programs 0–1, rows zero-based. Both times zero indicate no binding. Returns false for null outputs, bad indices or inactive instance. Existing extension layouts are unchanged.

```cpp
// Worker, using an immutable snapshot from a guarded, primed timeline
auto routes = plan.routing();
ostf_example::LiveTimeline::Edit edit;
auto result = clock.stageSelection(edit, base, base+1, tick, score, routes,
                                   1, 1, OSTF_VOICE_RECORDED, alternateId);
// Queue only a successful edit. Apply it at its boundary on the audio thread.
```

[LiveTimeline](../../../../../../../examples/sdk/offline-singing/clap/live_timeline.hpp) copies the snapshot at prime. [LiveTempo::stageSelection](../../../../../../../examples/sdk/offline-singing/clap/live_tempo.hpp) returns unavailable on CC24 without closure support and lyric for mismatched held key, duplicate closure, missing closure or a change of owner between a bound closure and attack. [LiveRecall](../../../../../../../examples/sdk/offline-singing/clap/live_recall.hpp) applies the same ownership constraint during restoration. Supply authored targets before pickup adjustment. A failed edit leaves the existing plan playable. Raw MIDI does not supply this lookahead.

[LiveResources](../../../../../../../examples/sdk/offline-singing/clap/live_resources.hpp) compares both frame bounds as additional OSTF_RESOURCE_RECORDING data for each configured interval. Rebuild and capture a fresh trusted reference after changing a window. Never reuse a previous snapshot to validate a changed binding.

[Host test](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) uses two test identities with one source bank. Only the alternate pickup samples are attenuated by half in memory. A program change at tick 740 tests ownership during the held sound. A change at 24 tests selecting the entire pair. Moving the alternate window by one frame invalidates the previous reference. This checks routing only. Independent singers, listening and DAW playback remain unverified.

### LiveTempo · 0.46.0

After a tempo or singer change, check the gap from vowel closure to the next pickup or release. Leave more than 4 ms. At 48 kHz, 192 frames fail and 193 pass.

テンポや歌手を変更したら、促音で母音を閉じてから次の子音の先行開始または離鍵までに4 msを超える余裕があるか確認します。48 kHzでは192フレームは不足し、193フレームで通ります。

Tras cambiar el tempo o la voz, deje más de 4 ms entre el cierre de la vocal y el comienzo de la consonante anticipada o el fin de la nota. A 48 kHz se rechazan 192 cuadros y se aceptan 193.

更改速度或歌手后，从元音闭合到下一个辅音提前起音或松键须超过 4 ms。48 kHz 下拒绝 192 帧，接受 193 帧。

[LiveTempo](../../../../../../../examples/sdk/offline-singing/clap/live_tempo.hpp) checks negotiated CC24 events on the 48 kHz and output clocks during prime and stage. [RecordedWords](../../../../../../../examples/sdk/offline-singing/clap/recorded_words.hpp), [LiveRecall](../../../../../../../examples/sdk/offline-singing/clap/live_recall.hpp) and stageSelection mark Event::closure. Keep the flag on prepared rows. Raw MIDI defaults to false. An unmatched closure returns lyric. On closureTooShort keep the prior plan and rebuild the phrase. stageHeld moves future closures with the note in host frames while retaining pickup lengths. Rebuild this C++ example. CLAP extension layouts are unchanged.

[Host example](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) compares tempo changes at tick 840 with direct MIDI and fresh playback for まっし and まっ / さ. One source, two test configurations. No listening or external DAW claim.

### OSTF_LIVE_POLYPHONY_V1 · 0.47.0

For chords on one MIDI channel use VocalPolyphony. Up to 16 held notes share the pool. A closure affects one key, bend and expression affect the channel. By default, reject an extra attack if all lanes are held.

同じMIDIチャンネルで和音を歌わせるにはVocalPolyphonyを使います。全チャンネル合計で最大16音を保持します。促音は鍵ごと、ピッチベンドと音量はチャンネルごとに反映し、既定では全音が保持中なら追加の発音を拒否します。

Use VocalPolyphony para acordes en un canal MIDI. Hay 16 voces en total. El cierre afecta a una tecla, la afinación y la expresión al canal. Por defecto se rechaza el nuevo ataque si se sostienen las 16 voces.

用 VocalPolyphony 在同一 MIDI 通道演唱和弦。所有通道共享 16 个音位。闭合只作用于指定琴键，弯音与表情作用于整个通道。默认在 16 音全部保持时拒绝新起音。

[Optional host interface](../../../../../../../examples/sdk/offline-singing/clap/live_formants.h) for live MIDI. Configure before activation on every load. Existing extensions and single-line default are unchanged. This mode is host configuration, outside the saved bank requirements. Keep mode consistent across checkpoints and host instances.

```cpp
auto* mode=static_cast<const ostf_live_polyphony_t*>(
    plugin->get_extension(plugin,OSTF_LIVE_POLYPHONY_V1));
if (!mode || !mode->enable(plugin,true)) return false;
```

After processing call mode->rejected(plugin,&count) for this block's refused attacks (uint32_t). A refused attack consumes no lyric. MIDI 1 repeats of the same key retrigger. CC22/24 target the held key, with one sequential lyric cursor per channel. For independently edited lyrics keep separate channels. Version 0.47.0 planned one line per channel. For overlapping keys see OSTF_LIVE_KEY_MODE_V1 below. [Windows host test](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) compares two keys with their separate renders and seeks into the closure. No deadline or DAW certification.

### OSTF_LIVE_KEY_MODE_V1 · 0.48.0

Enable polyphony before restoring. With one ordered list of lyric rows per channel, each held key remembers its original singer through program changes. Keep the mode with the host score. Rebuild the prepared events and checkpoints when changing it.

復元前に和音モードを有効にします。歌詞の行はチャンネルごとに発音順に並べます。歌手を切り替えても、押している各鍵の発音は元の歌手で続きます。モードはホストでスコアと一緒に保存し、変更時に再生イベントとシーク用の状態を作り直します。

Active la polifonía antes de restaurar. Cada canal usa una lista de letras en orden de emisión. Cada tecla conserva su voz original tras el cambio de programa. Guarde el modo con la partitura y vuelva a preparar los eventos y puntos de salto cuando cambie.

恢复前请启用复音模式。按发音顺序为每个通道提供一个歌词列表。切换歌手时，按住的各键继续使用原歌手。宿主随歌曲保存模式，变更时重新准备事件和跳转点。

```cpp
auto* mode=static_cast<const ostf_live_polyphony_t*>(
    plugin->get_extension(plugin,OSTF_LIVE_POLYPHONY_V1));
auto* query=static_cast<const ostf_live_key_mode_t*>(
    plugin->get_extension(plugin,OSTF_LIVE_KEY_MODE_V1));
if (!mode || !query || !mode->enable(plugin,true) || !query->polyphonic(plugin)) return false;
using Recall=ostf_example::LiveRecall;
if (Recall::restore(plugin,&bank,parts,score,prepared).issue!=Recall::Issue::ok) return false;
```

[Mode query](../../../../../../../examples/sdk/offline-singing/clap/live_formants.h) returns bool on the worker. Older hosts default to single-line playback. [Restore](../../../../../../../examples/sdk/offline-singing/clap/live_recall.hpp) marks every prepared Event::polyphonic. [Tempo](../../../../../../../examples/sdk/offline-singing/clap/live_tempo.hpp) rejects mixed modes and checks CC24 against the next pickup or release on that key. [Timeline](../../../../../../../examples/sdk/offline-singing/clap/live_timeline.hpp) rejects a different mode on edit. Recapture resources after changing mode. Existing single-line resource bytes are unchanged. Preserve both program tables in the same row order. The host still owns persistence.

A missing key, repeated closure or more than 16 held or pedal-sustained keys fails lyric preparation. stageHeld refuses to reorder lyrics across another key (order). For independent lyric sequences use distinct MIDI channels. MIDI 1 repeats on a key retrigger. Use the SDK noteId API for unison.

|[Host test](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) · tick|60|67|program|
|---|---|---|---|
|12|a||0|
|35–55|held|i|1|
|100–101|CC24|CC24|1|
|112|seek|seek|1|
|140–170|CC22, pickup 480 frames at 48 kHz, program 0|CC22, pickup 990 frames at 48 kHz, program 1|0|

The host compares a live program change with fresh restoration. Extending key 60 from tick 208 to 256 moves its second target from 144 to 160. The second key retains its target at 170. Only synthetic voices are used in the chord test.

The polyphonic edit clock uses the least common multiple of 48000 and the host rate. Round absolute targets to host frames only after stretching. [Worker test](../../../../../../../examples/sdk/offline-singing/clap/check_live_keys.cpp) exercises pedal-held capacity, all notes off and all sound off.

### RecordedCast::prepareEnsemble · 0.49.0

Assign overlapping parts to distinct MIDI channels. Each singer reads an independent ordered sequence of notes and lyrics. Each channel may rest or articulate a second vowel while the other sustains. The host keeps the bank identities and recording bytes alive.

複数の声部を重ねる場合は、声部ごとに異なるMIDIチャンネルを指定します。歌手ごとに音符と歌詞が順に進むため、一方の声を伸ばしたまま、他方を休ませたり二重母音を歌わせたりできます。音源の識別情報と録音データはホストで保持します。

Asigne cada parte simultánea a un canal MIDI distinto. Cada cantante sigue su propia secuencia de notas y letras. Una voz puede descansar o cambiar de vocal mientras la otra sostiene la nota. El anfitrión conserva las identidades y las grabaciones.

为同时演唱的声部分配不同的 MIDI 通道。各歌手独立推进音符和歌词。一声部延音时，另一声部可以休止或切换到双元音的第二个元音。宿主须保留音库标识及录音数据。

[RecordedPhrase::Result RecordedCast::prepareEnsemble(const LiveTempo& clock, const std::vector<Singer>& singers, const std::vector<Note>& input)](../../../../../../../examples/sdk/offline-singing/clap/recorded_cast.hpp) runs on the worker. The existing prepare method still hands a single phrase between singers. Use one monophonic line per channel, 1–16 unique channels and at most 1024 lyric rows overall. Input may be grouped by singer. Keep notes chronological within each part. The first overlapping note within a part fails with timing. Missing or unapproved pronunciations retain the existing RecordedPhrase diagnostics. On failure keep the previous cast. Diagnostic note, source(index) and bindings().note use the original zero-based input order. Row numbers are local to a channel.

```cpp
using Cast = ostf_example::RecordedCast;
Cast cast;
auto result = cast.prepareEnsemble(clock, {{1,firstId,&firstBank},{3,secondId,&secondBank}}, {
    {3,{480,1200,67,105,{"sigh","reading","en-US","arpabet",{"S","AY"}},true}},
    {1,{180,1000,63,90,{"歌","か","ja-JP","",{}}}},
    {1,{1000,1800,64,98,{"い",{},"ja","",{}}}},
    {1,{2100,2400,63,100,{"か",{},"ja","",{}}}}
});
if (result.issue != Cast::Issue::applied) return false;
// Prepare and pin each used recording slot, then call LiveRecall::restore
// with cast.parts() and cast.score(). Keep cast alive until restore returns.
```

|Tick|Channel 1|Channel 3|
|---|---|---|
|180|か|rest|
|480|sustain|S AY, first unit|
|840|120 → 80 BPM|120 → 80 BPM|
|1000|い|second unit|
|1200|sustain|release|
|1800|release|rest|
|2100–2400|か|rest|

Rebuild after a tempo, rate or bank change. The worker merges attacks at vowel time minus recording pickup, with stable channel order on ties. When adjacent notes change key on one channel, release the old key at the new pickup. In 0.49.0 the release carried a fixed advance. Rebuild those events with 0.50.0 to enable linked changes. No format or stable ABI change.

[Host test](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) uses two subsets of one Japanese bank or calibration aliases. English approximation requires explicit consent. The example does not establish voice quality or compatibility with two independent commercial singers.

Windows x64, LLVM-MinGW 23.1.6. Frames with both reference parts nonzero / 2声部とも非ゼロのフレーム数 / cuadros con ambas partes distintas de cero / 两声部均非零的帧数

|Hz|C++17 Japanese recording subsets|C++20 calibration aliases|
|---|---:|---:|
|44100|42466|46474|
|48000|46180|50578|
|96000|92388|101162|

### RecordedCast · 0.50.0

When a different key or singer takes over, release the preceding key at the new pickup. The host can change a preloaded singer during playback. Preserve the two linked events together.

鍵や歌手が交代する連続音符では、前の音を新しい歌手の子音開始に合わせて離鍵します。再生中に準備済みの歌手を切り替えられます。ホストは対になった離鍵と発音を隣り合わせで保存します。

Al cambiar de tecla o cantante entre notas contiguas, suelte la tecla anterior al inicio de la consonante de la nueva voz. Puede cambiar de voz precargada durante la reproducción. Guarde juntos los dos eventos vinculados.

连续音符切换琴键或歌手时，在新歌手的辅音起点松开前一个键。播放时可以切换已加载的歌手。宿主应将关联的松键和起音事件相邻保存。

[RecordedCast](../../../../../../../examples/sdk/offline-singing/clap/recorded_cast.hpp) sets LiveTempo::Event::pickupChannel (1–16) and pickupKey (36–96) for cross-channel handoffs in prepare and touching key changes within a part in prepareEnsemble. Both zero preserves ordinary independent releases. No schema or CLAP ABI changes. Rebuild the C++ host. Earlier fixed advances are never guessed to be links.

```cpp
using Clock = ostf_example::LiveTempo;
Clock::Event off{1000,0x80,63,0};
off.pickupChannel=1;
off.pickupKey=64;
Clock::Event on{1000,0x90,64,98};
// Append off, then on. Insert any program change before both events.
```

[LiveRecall::restore](../../../../../../../examples/sdk/offline-singing/clap/live_recall.hpp) and [LiveTempo::stageSelection](../../../../../../../examples/sdk/offline-singing/clap/live_tempo.hpp) resolve both advances after selecting the destination row. Supply authored note targets with zero advance on attacks. The release must match a held key. Its immediate successor must be a positive untimed note-on for the specified channel, key and tick. A missing or mismatched partner returns lyric. A stale prepared advance also fails prime. The outgoing vowel must precede the new pickup on the 48 kHz and host clocks. stageHeld cannot move a linked release alone. Keep the old plan on failure.

Use LiveTempo::Order::perChannel to merge independent tracks when pickups change order. Preserve event order within each channel. [Worker tests](../../../../../../../examples/sdk/offline-singing/clap/check_live_keys.cpp) cover linked channels, zero pickup and rounding boundaries. [Host test](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) switches channel 1 at tick 700 while channel 3 sustains, crosses the tempo step at 840, then changes key at tick 1000. The comparison uses a second pickup setting of the same recording.

Windows x64 · LLVM-MinGW 23.1.6 · 44.1 / 48 / 96 kHz

|Source / 素材 / Fuente / 素材|Before / 変更前 / Antes / 变更前 (48 kHz)|After / 変更後 / Después / 变更后 (48 kHz)|Shift / 離鍵の移動 / Desplazamiento / 松键偏移|
|---|---:|---:|---:|
|C++17 Japanese recording|239|119|+2.5 ms|
|C++20 calibration tone|1920|960|+20 ms|

Source-frame differences before host rounding / 出力側で丸める前の素材時刻の差 / Diferencia antes del redondeo de salida / 输出取整前的源时间差

### OSTF_LIVE_BREATH_CARRY_V1 · 0.51.0

A singer can finish an inhale or exhale while the host selects the next singer. The next breath uses the newly selected packet. Keep one breath at a time per channel. Enable this only where the host owns the breath timing.

歌手を切り替えるとき、前の歌手の吸気や呼気を指定位置まで続けられます。次のブレスから新しい歌手の素材を使います。ブレスは各チャンネルで同時に1つまでです。ホストがブレスの時刻を管理する場合に有効にします。

Al cambiar de cantante, la inhalación o exhalación en curso puede terminar en el instante previsto. La siguiente respiración usa la nueva voz. Se admite una respiración a la vez por canal. Active esta opción cuando el anfitrión controle los tiempos.

切换歌手时，可让原歌手的吸气或呼气持续至指定终点。下一次呼吸使用新歌手的素材。每个通道同时只允许一次呼吸。请在宿主管理呼吸时刻时启用。

[Host event](../../../../../../../examples/sdk/offline-singing/clap/live_tempo.hpp) and [inactive binding](../../../../../../../examples/sdk/offline-singing/clap/live_formants.h)

```cpp
using Clock = ostf_example::LiveTempo;
Clock::Event inhale{12,0xb0,20,120,0,60};
inhale.finishBreath=true;
Clock::Event select{24,0xc0,1,0};
// Include both events in the authored score before restore.
// For manual setup without LiveRecall, use the complete channel mask.
auto* mode=static_cast<const ostf_live_breath_carry_t*>(
    plugin->get_extension(plugin,OSTF_LIVE_BREATH_CARRY_V1));
if (!mode || !mode->set(plugin,1) || mode->read(plugin)!=1) return false;
```

bool set(const clap_plugin_t*, uint16_t mask) replaces the mask while inactive. Bit zero is channel 1. False during activation. uint16_t read(const clap_plugin_t*) returns the stable mask on the worker. [LiveRecall::restore](../../../../../../../examples/sdk/offline-singing/clap/live_recall.hpp) derives the mask from the authored events. Store those events with the host score. Rebuild the C++ host and recapture resource references when changing the mask. Existing CLAP layouts and OSTF schemas are unchanged.

The default is off. A positive CC20 or CC21 with an exclusive breathEnd may set finishBreath. Other uses fail with invalidBreath or Recall::Issue::breath. Missing support fails with extension or noInventory. A second breath in the same gate, a stop or a program change in an unmarked gate remains a breathConflict. Marked channels also preserve raw MIDI breaths across program changes, so send an explicit stop for an earlier ending. The old packet remains pinned until deactivation. Neither a silent switch nor a missing future packet duplicates the breath. A missing requested packet fails checked selection with missingBreath.

|[Host comparison](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) · tick|Channel 1|Channel 2|
|---|---|---|
|12|CC20 or CC21, program 0| |
|15| |CC21|
|24|Select program 1| |
|36|120 → 80 BPM|120 → 80 BPM|
|42|Seek during breath|Concurrent exhale|
|54| |First silent frame|
|60|First silent frame| |
|66–100|New inhale, seek at 72| |
|112 / 118|New singer note|Second part note|

[Offline fixture](../../../../../../../examples/sdk/offline-singing/clap/check_live_breaths.py) creates 3840-frame packets using the Python SDK. The comparison moves the program change to tick 60 and checks exact samples against live selection and restored playback. This measures timing and routing only.

Compatibility check on Windows x64. The 0.50.0 C++17 host passed its existing --breaths tests against the 0.51.0 plugin at 44.1, 48 and 96 kHz without enabling carry.

### LiveTempo::Event::capBreathAtPickup · 0.52.0

Use planBreathGate to finish a breath at the next consonant. It keeps an earlier authored ending and reserves the 3 ms fade. Pass host frames after tempo and singer selection.

次の子音までに息を終えるには planBreathGate を使います。指定した終了位置が早ければそのまま保ち、3 msのフェードを含めます。テンポと歌手を反映した出力フレームを渡します。

Use planBreathGate para terminar la respiración al empezar la consonante. Conserva un final anterior y reserva 3 ms para el fundido. Indique cuadros de salida tras elegir tempo y voz.

使用 planBreathGate 让呼吸在下一个辅音起点结束。保留更早的指定终点并预留 3 ms 淡出。请传入已应用速度和歌手设置的输出帧位置。

```cpp
using Clock = ostf_example::LiveTempo;
Clock::Event inhale{144,0xb0,20,110,0,184};
inhale.capBreathAtPickup=true;
inhale.finishBreath=true; // Also allow a program change during the gate.
```

[LiveTempo](../../../../../../../examples/sdk/offline-singing/clap/live_tempo.hpp) uses the next positive note-on or CC22 in dispatch order on this channel. Without a following attack the original end remains. The flag is off by default. For a program change use finishBreath and [restore](../../../../../../../examples/sdk/offline-singing/clap/live_recall.hpp) before activation. The limit is applied after selection and tempo mapping, before checking the required packet length. Saved ticks and borrowed PCM are unchanged. No new CLAP extension or OSTF field. Recompile the C++ example.

A missing timed CC20/21 gate fails with invalidBreath or Recall::Issue::breath. An attack too close to the start returns breathTooShort. [Worker test](../../../../../../../examples/sdk/offline-singing/clap/check_live_keys.cpp) covers CC22 and independent channels. [Host test](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) compares a live switch at tick 152 with manual MIDI and restored playback. In the overlap control, the original tick 184 ends the breath.

Measured host frames / 出力フレーム実測値 / Cuadros de salida medidos / 实测输出帧

|Hz|Japanese recording · fade → attack|Calibration · fade → attack|Original end|
|---|---|---|---|
|44100|9805 → 9937|9818 → 9950|10474|
|48000|10672 → 10816|10686 → 10830|11400|
|96000|21344 → 21632|21372 → 21660|22800|

### LiveTempo::stageHeld · 0.53.0

Resize a sounding MIDI note while keeping its next consonant and breath release together. Prepare the edit on a worker using the complete mapped score. Apply at the cut only if staging succeeds. Rebuild timed synthesis rows separately.

発声中のMIDIノートを伸縮すると、次の子音に合わせてブレスの終了も移動します。ワーカーに割り当て済みの全イベントを渡し、準備に成功した場合だけ編集位置で適用します。合成時刻を固定した行は別途再構築してください。

Al cambiar la duración de una nota MIDI activa, el final de la respiración sigue a la consonante siguiente. Prepare todos los eventos asignados fuera del hilo de audio y aplique el cambio en el punto de corte solo si se preparó correctamente. Reconstruya por separado las filas con tiempos de síntesis fijos.

调整正在发声的 MIDI 音符时，呼吸终点跟随下一个辅音。在工作线程中传入已完成映射的全部事件，仅在准备成功时于编辑点应用。固定合成时刻的行需另行重建。

```cpp
// Worker, ready includes both channels. Note-on index 0, note-off index 5.
auto result = stepped.stageHeld(edit, rev, rev+1, 64, ready, 0, 5, 190);
// At tick 64 on the playback thread, after successful staging and handoff
// auto accepted = plan->apply(edit);
```

[Test score](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) · 480 PPQ · 120 → 80 BPM at tick 36 · CC20/21 at 60 · program change at 68 · 600 frames of pickup at 48 kHz

|End / 終端 / Fin / 结束 (tick)|CC22 vowel / 母音 / Vocal / 元音 (tick)|Breath end / ブレス終了 / Fin del aire / 呼吸终点 (48 kHz frame)|
|---|---|---|
|106|78|4350|
|148|92|5400|
|190|106|6450|

With capBreathAtPickup enabled, [stageHeld](../../../../../../../examples/sdk/offline-singing/clap/live_tempo.hpp) recomputes the earlier of the authored end and the revised pickup, including a 3 ms fade. No additional flag or ABI change. A crossing can return breathConflict. A short packet returns packetTooShort at staging for declared lengths or at apply for inventory. A changed fade already dispatched returns changedPast at apply. Keep the previous plan on rejection. [Run the minimal host](../../../../../../../examples/sdk/offline-singing/clap/check_live_breaths.py) with the host executable and plug-in paths.

### LivePhrase::resizeHeld · 0.54.0

[Worker helper](../../../../../../../examples/sdk/offline-singing/clap/live_phrase.hpp) for one timed monophonic IPA line. To shorten a held syllable, pass a private copy of the complete score. The new note end is exclusive. Keep the old line playing until [restore](../../../../../../../examples/sdk/offline-singing/clap/live_recall.hpp), expression binding, activation and both [handoff](../../../../../../../examples/sdk/offline-singing/clap/live_timeline.hpp) checkpoints succeed.

時刻指定済みの単声IPA列で、発声中の音符を伸縮します。ワーカーに全音符のコピーを渡します。新しい終端は区間に含みません。復元、表情の再設定、起動、両側の切替準備が済むまで元の再生を維持します。

Para cambiar una nota activa de una línea IPA monofónica con tiempos, pase una copia de todas las notas al hilo de preparación. El final es exclusivo. Mantenga la reproducción anterior hasta restaurar la voz, volver a vincular la expresión, activar y preparar ambos puntos de cambio.

针对带时刻的单声部 IPA 序列，在工作线程中传入全部音符的副本，调整正在发声的音符。新终点不包含在区间内。恢复声部、重新绑定表情、激活并准备两个切换点后再替换旧播放。

```cpp
auto candidate = notes;
ostf_example::LivePhrase fresh;
auto check = fresh.resizeHeld(clock, 1, candidate, 0, 30, 84);
if (check.issue == ostf_example::LivePhrase::Issue::ok)
    parts[0][0].lyrics = fresh.rows; // restore with fresh.events on an inactive instance
```

[Minimal host](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) · 480 PPQ · 120 → 80 BPM at 48 · cut at 30

|Ticks / ティック / Pulsos / 刻度|Start / 開始 / Inicio / 起点|Vowel / 母音 / Vocal / 元音|End / 終了 / Fin / 终点|
|---|---|---|---|
|sa|10|20|40 → 31|
|si|40 → 31|60 → 54|80 → 69|
|u|80 → 69|80 → 69|100 → 84|

Result contains issue and zero-based note and unit indices. On success the copy and prepared rows/events change together. Keep borrowed strings alive. A dispatched consonant keeps its vowel. Future vowels scale in elapsed time and snap to the nearest tick, ties earlier. The second onset stays 1300 frames at 48 kHz. Failure leaves both outputs unchanged. An onset off the grid or conflicting explicit gate returns timing. Adjacent note overlap returns note. This helper never moves external pitch, accent or breath lanes. Validate those separately before playback. Recompile the example. No new plug-in extension or file field.

### LiveScore::resizeHeld · 0.55.0

Use [LiveScore](../../../../../../../examples/sdk/offline-singing/clap/live_score.hpp) for timed IPA notes with step or linear cents, or with scoop, vibrato and fall. An accent may accompany either mode. Prepare a private score on a worker. Bind the result to a fresh inactive instance at the same sample rate.

時刻指定済みのIPA音符と、段階・直線ピッチまたはしゃくり・ビブラート・フォールを一緒に伸縮します。どちらにもアクセントを併用できます。ワーカー上でスコアのコピーを編集し、同じサンプルレートで未起動の別インスタンスに設定してください。

Cambie la duración de una nota IPA y de su curva de tono escalonada o lineal, o de sus gestos de entrada, vibrato y caída. Ambos modos admiten acento. Edite una copia fuera del hilo de audio y vincúlela a una instancia nueva e inactiva a la misma frecuencia.

调整定时 IPA 音符及阶梯或线性音高曲线，也可调整上滑、颤音和下滑。两种模式均可叠加强音。在工作线程编辑副本，以相同采样率绑定到新的未激活实例。

```cpp
ostf_example::LiveScore candidate(stream);
ostf_example::LivePhrase line;
auto result = candidate.resizeHeld(line, hz, 1, 0, 192, 848);
// On success restore line.rows and line.events first, then call
// candidate.bindPitch(plugin, 1, 0, hz) before activation.
```

[Host fixture](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) · 480 PPQ · 120 → 80 BPM at tick 240

|Ticks / ティック / Pulsos / 刻度|Before / 変更前 / Antes / 修改前|After / 変更後 / Después / 修改后|
|---|---|---|
|Accent|208–288|224–368|
|Vibrato|288–528|368–848|
|Fall|448–528|688–848|

The same LivePhrase::Result reports the failing zero-based note. The edit returns timing on collapsed points or unusable windows and limit if an extra linear point exceeds the 4096-point budget. Neither score nor prepared line changes on rejection. The elapsed-time anchor is the cut or the later vowel of a dispatched pickup. A crossing linear ramp gains a point at its old host-frame value. Use the playback handoff for active gestures whose envelope depends on duration. Retain the original score for other rates and rebuild from it. Breath events remain separate. No LSP or CLAP layout change.

### LiveScore::resizeHeld · 0.56.0

[LiveScore](../../../../../../../examples/sdk/offline-singing/clap/live_score.hpp) now uses joinPitchGestures during active pitch gestures. Keep the private edited score at its original rate. Bind it on an inactive instrument and use prepareHandoffs and handoffPrepared on the two [timelines](../../../../../../../examples/sdk/offline-singing/clap/live_timeline.hpp).

発声中のフォールやビブラートは joinPitchGestures でつなぎます。編集用コピーは同じサンプルレートで使い、未起動の別インスタンスに設定します。両方の再生計画で切替位置を準備してから切り替えます。

Durante una caída o un vibrato se usa joinPitchGestures. Mantenga la frecuencia de la copia editada, vincúlela a otra instancia inactiva y prepare el cambio en ambas líneas de tiempo.

正在下滑或颤音时使用 joinPitchGestures。编辑副本需保持原采样率，绑定到另一未激活实例，并在两条时间线上准备切换点。

[Minimal host](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) · note ends at 528 → extend at 512 to 608 → shorten at 552 to 580. A stale generated curve or changed rate returns timing. Rebuild from the source after changing the clock. The splice is transient. No LSP field or CLAP extension was added. The test checks a concurrent accent outside its release edge. The pitch join does not correct accent gain.

### OSTF_LIVE_ACCENT_EDITS_V1 · 0.57.0

[LiveScore::resizeHeld](../../../../../../../examples/sdk/offline-singing/clap/live_score.hpp) keeps the accent gain through cuts within a release. [The optional extension](../../../../../../../examples/sdk/offline-singing/clap/live_formants.h) copies up to eight ordered cut and previous_end pairs on the inactive instrument. Use trigger-relative output frames including the pickup. Recompile C++ hosts and plug-in. The existing accent setter still applies to unedited rows.

アクセントの減衰中に編集した場合、編集時点までの音量を保持します。未起動の音源に、先行子音を含む発声開始からの出力フレームで、編集位置と変更前の終端を時系列順に最大8件渡します。C++ホストとプラグインは再ビルドしてください。通常のアクセント指定も使えます。

La edición durante el decaimiento del acento conserva la ganancia hasta el corte. Envíe al instrumento inactivo hasta ocho pares ordenados de corte y final anterior en cuadros desde el disparo, incluida la consonante. Recompile anfitrión y complemento. Sigue disponible el ajuste de acento original.

强音衰减期间的编辑保留到编辑点为止的增益。向未激活的音源传入最多八组按时间排序的编辑点和原终点，单位为从触发点开始的输出帧，包含提前的辅音。请重新编译宿主与插件。原有强音设置仍然可用。

[Minimal host](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) · 480 PPQ · 80 BPM after tick 240 · accent 480–528 · extend at 526 to 608 · shorten at 527 to 529. The two edits are 1.5625 ms apart before frame rounding. The independent vibrato and fall test also cuts at 526. Keep the sounding instance on error. Missing history support returns OSTF_LIVE_MISSING when required. Malformed history returns OSTF_LIVE_ARGUMENT and an active instance returns OSTF_LIVE_ACTIVE. LSP and saved OSTF remain unchanged.

### OSTF_LIVE_REPLACEMENT_V1 · 0.58.0

For live MIDI, enable polyphony first, then opt in to replacing the first lane on a full pool. Read count and last displaced channel/key immediately after each process block. In 0.58.0 saved scores still have a 16-key limit.

ライブMIDIでは多声音を有効にした後、満員時の先頭声部の入れ替えを選べます。各処理ブロック直後に件数と最後に外れたチャンネル・キーを取得します。0.58.0の保存スコアの事前検証は同時16音までです。

Para MIDI en directo, active la polifonía y después la sustitución de la primera voz. Consulte el número de sustituciones y el último canal y tecla desplazados tras cada bloque. En 0.58.0 la validación de partituras guardadas sigue limitada a 16 notas simultáneas.

实时 MIDI 先启用复音，再选择满载时替换第一个声部。每个处理块结束后读取替换次数及最后被替换的通道和琴键。0.58.0 的已保存歌曲仍按最多 16 个同时按键校验。

```cpp
// Inactive instrument, both optional extensions queried with get_extension
bool enabled = mode && replacement && mode->enable(keys,true) &&
               replacement->enable(keys,true);
// On the audio thread after process
uint32_t count=0, channel=0, key=0;
bool reported = enabled && replacement->read(keys,&count,&channel,&key);
```

[Extension](../../../../../../../examples/sdk/offline-singing/clap/live_formants.h) · [minimal host](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp). Enable fails while active or without polyphony. Disabling polyphony clears the option. read fails for missing destinations or inactive/disabled mode. Zero count clears both identifiers. The policy is part of resource comparisons. Reapply after project load. No stable CLAP extension ABI is claimed.

### OSTF_LIVE_REPLACEMENT_MODE_V1 · 0.59.0

[LiveRecall::restore](../../../../../../../examples/sdk/offline-singing/clap/live_recall.hpp) and [LiveTempo::stageSelection](../../../../../../../examples/sdk/offline-singing/clap/live_tempo.hpp) query the optional replacement mode. A prepared score can now request another attack when all 16 lanes are held. Enable polyphony and replacement on the inactive instance before restoring. Without this query the worker still refuses the extra attack.

保存スコアでも16音保持中の入れ替えに対応します。復元前に未起動の音源で多声と入れ替えを有効にします。対応状況を問い合わせられない音源では、事前検証で追加の発声を拒否します。

En una partitura guardada puede sustituir una voz cuando las 16 están ocupadas. Active la polifonía y la sustitución antes de restaurar el instrumento inactivo. Sin la consulta de modo se rechaza el ataque adicional.

已保存歌曲也可在 16 个声部均占用时替换声部。请在恢复前为未激活的音源启用复音和替换。无法查询该模式时，预检仍拒绝额外起音。

```cpp
// Read before activation. Obtain mode and replacement as in 0.58.0.
bool selected = mode && replacement && mode->enable(keys,true) &&
                replacement->enable(keys,true) &&
                ostf_example::LiveTimeline::replacing(keys);
// After successful restore, prime with ready, not the original rows.
auto result = ostf_example::LiveRecall::restore(keys,&config,parts,saved,ready);
```

[Host fixture](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) · 480 PPQ · 120 → 80 BPM at tick 20

|Tick|Channel / チャンネル / Canal / 通道|Action / 動作 / Acción / 操作|
|---|---|---|
|0|1|50…65 on|
|16|1|50 off|
|17|2|70 on → lane 0|
|24|2|71 on → replaces 70|
|25|2|70 off → no effect|
|32|2|CC22 → 71|

The worker marks each event with replace and records the displaced key as 128 × zero-based channel + MIDI key + 1, or zero. These fields are transient. After pickup mapping and sorting, changed ownership returns lyric. Rebuild the prepared events and resource snapshot after changing mode. A mode mismatch fails prime or apply. Strict mode stays the default. A key displaced before its release cannot be retriggered until its off or a channel reset. A closure or fricative awaiting completion blocks displacement. [Worker tests](../../../../../../../examples/sdk/offline-singing/clap/check_live_keys.cpp) cover pedal and stale releases. Recompile the example. No OSTF field or change to the existing replacement extension layout.

### LiveTempo::Event::displacedProgram · 0.60.0

When a replacement matters to the arrangement, pin the expected channel, key and program at the original attack. A later program change affects new notes. It does not transfer ownership of CC22 or a pedal-held voice.

入れ替える声を限定するには、発声開始時のチャンネル、キー、歌手スロットを指定します。その後の歌手変更は新しい音に適用します。CC22による発音の続きやペダルで保持した声は、元の歌手が担当します。

Para fijar la voz que se sustituye, indique el canal, la tecla y el programa del ataque original. Un cambio de programa posterior afecta a las notas nuevas. La continuación CC22 y las notas sostenidas por el pedal conservan su voz.

如需指定被替换的声部，请提供原起音时的通道、琴键和歌手槽位。之后的程序切换只影响新音符。CC22 续音及踏板保持音仍由原歌手负责。

```cpp
// Before restore or stageSelection, require channel 1, key 64, program 1.
ostf_example::LiveTempo::Event next{1500,0x91,75,80};
next.displaced = 128 * (1 - 1) + 64 + 1;
next.displacedProgram = 1;
```

[Worker](../../../../../../../examples/sdk/offline-singing/clap/live_tempo.hpp) · [restore](../../../../../../../examples/sdk/offline-singing/clap/live_recall.hpp) · [host](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) · [pedal test](../../../../../../../examples/sdk/offline-singing/clap/check_live_keys.cpp)

|Tick|Program / スロット / Programa / 槽位|Action / 動作 / Acción / 操作|
|---|---|---|
|0|0|16 synthetic notes on channel 2|
|180 → 480|1|Recorded attack replaces channel 2 key 50|
|700 → 1000|0|CC22 continues the recording from slot 1|
|1500|0|Channel 2 takes the recorded lane from slot 1|

Leave both fields zero for automatic assignment. Nonzero displaced now constrains the slot too. Rebuild old prepared events from the authored score before reuse. A mismatch returns lyric during restore, selection or tempo mapping. Program numbers only identify slots in the current binding. Keep checking singer and bank versions through the resource snapshot. No new file field or plug-in extension. The two recorded slots use one source with different pickup lengths. Independent recorded singers remain untested.

### [RecordedOnset::prepare](../../../../../../../examples/sdk/offline-singing/clap/recorded_onset.hpp) · 0.61.0

For a missing Japanese CV recording, explicitly request a generated consonant and the selected singer's recorded vowel. An exact recording takes priority. Keep the display lyric and reading unchanged.

日本語の子音付き録音がない場合に限り、指定歌手の録音母音と合成子音の組み合わせを選択できます。一致する録音を優先し、表示歌詞と読みは変更しません。

Si falta una sílaba japonesa, puede solicitar la vocal grabada del cantante con una consonante sintética. Se prefiere la grabación exacta y se conservan la letra y su lectura.

缺少日语辅音与元音组合的录音时，可选择合成辅音搭配指定歌手的录制元音。优先采用匹配的录音，保留显示歌词和读音。

```cpp
ostf_example::RecordedOnset candidate;
ostf_live_unit_t row{key,"木","き","ja","k","i",2400,19,0};
auto result = candidate.prepare(front,id,samples,row,accept);
// Use candidate.samples()[0] with live-recordings/1 only on exact or applied.
```

Worker only. Pass an authenticated inventory of up to 4096 rows. Require the same singer and bank versions, language, key and IPA nucleus. For synthesis the source onset must be null and the requested pickup explicit. The result reports a source index when known and optional RecordedCV detail. Only exact or applied publishes a copied packet. Keep the candidate alive through plug-in preparation. proposed, invalid, missing, ambiguous, packet and synthesis leave the old result intact. Save the original source and the accepted decision separately. No extension or file layout change.

[Host test](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) · 480 PPQ · 120 → 80 BPM at tick 840 · vowel at 860 with a 50 ms pickup crossing the step. A single recorded vowel and synthetic calibration samples are separate test inputs.

### [RecordedOnsetLine::prepare](../../../../../../../examples/sdk/offline-singing/clap/recorded_onset.hpp) · 0.62.0

EN · In a single recorded part, keep exact CVs and plain vowels (null onset). Only a missing CV with its own approval may use a generated onset. Supply each vowel tick, one key per held note, an exclusive end and a total packet byte limit. Use a worker before activation. Keep the line alive through preparation and recall.

JA · 録音声部で一致する子音＋母音と単独母音（子音は null）を優先します。録音が欠けた発音に限り、個別の許可を受けて子音を合成します。母音ごとのティック、保持中の共通キー、音符の終了位置（含まない）、全パケットの合計バイト上限を指定します。有効化前にワーカーで処理し、準備と復元が済むまで line を保持します。

ES · En una parte grabada se prefieren las sílabas exactas y las vocales solas (ataque nulo). Cada consonante generada requiere autorización individual. Indique el pulso de cada vocal, una tecla por nota sostenida, el final exclusivo y el límite total de bytes de paquetes. Prepare en un hilo auxiliar antes de activar y conserve line hasta terminar la restauración.

ZH · 单个录音声部优先采用完全匹配的音节和独立元音（声母为 null）。只有缺少录音且逐项获准时才合成辅音。指定每个元音的 tick、持续音符共用的键、结束位置（不含）和所有音频包的总字节上限。激活前在工作线程准备，保留 line 至恢复完成。

```cpp
ostf_example::RecordedOnsetLine line;
auto result = line.prepare(clock, 1, *front, id, samples,
    {{1400,105,{{480,sa},{860,target,true},{1150,vowel}}},
     {1650,100,{{1400,target,true}}},{2400,91,{{2100,sa}}}}, 32u << 20);
if (result.issue == ostf_example::RecordedOnsetLine::Issue::ok)
    parts[0][0] = line.slot(); // prepare + pin, then LiveRecall::restore with line.score()
```

[Host test / 接続試験 / Prueba / 测试](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) · PPQ 480 · 120 → 80 BPM @ 840

| tick | 480 | 860 | 1150 | 1400 | 1650 | 2100 | 2400 |
|---|---|---|---|---|---|---|---|
| IPA | sa | ki | i | ki | — | sa | — |
| MIDI | on | CC22 | CC22 | off + on | off | on | off |
| pickup | bank | 50 ms | bank | 50 ms | — | bank | — |

EN · Pass unshifted events to recall once. The linked release follows the next pickup. Check bindings() for exact/applied and inventory index. Failures retain the prior line. argument, limit (1024 units or bytes over budget), timing and source report zero-based positions. Inspect source.issue for proposed. No ABI change.

JA · 先行時間を引く前のイベントを復元に一度だけ渡します。連続音符では前音の終了が次の子音開始に揃います。bindings() で録音の番号と exact/applied を確認できます。失敗時は前の結果を維持し、argument、limit（1024発音超または容量超過）、timing、source と0始まりの位置を返します。提案は source.issue の proposed で確認します。ABI変更なし。

ES · Restaure una vez los eventos sin adelantar. El cierre enlazado sigue al ataque siguiente. bindings() indica exact/applied e índice de origen. argument, limit (más de 1024 unidades o exceso de bytes), timing y source conservan la línea anterior e indican posiciones desde cero. Consulte proposed en source.issue. ABI sin cambios.

ZH · 将尚未提前的事件交给恢复流程一次。相邻音符在下一次起音时释放前音。bindings() 提供 exact/applied 和源索引。argument、limit（超过 1024 个发音或字节预算）、timing 和 source 保留原结果并返回从零开始的位置。通过 source.issue 查看 proposed。ABI 不变。

### RecordedNasal::prepare · [C++ host](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) · [Python](../../../../../../../examples/sdk/offline-singing/clap/recorded_alias.py) · [test](../../../../../../../examples/sdk/offline-singing/clap/check_bank_note.py)

EN · Pass allow_nasal=True to prepare_bank_note only for a verified sustained ɴ after the boundary. All legacy calls still reject ん. Use the tuned packet from vowel to end for body, no attack for a connected nasal. Send the returned packet with pre and overlap zero and CC22 on the held key. A separate voiced prefix needs its own verified tuning and boundaries. Retuning a CV vowel does not tune its attack.

JA · 境界以降が持続できる ɴ と確認した音源だけ prepare_bank_note に allow_nasal=True を渡します。従来の呼び出しは引き続き「ん」を拒否します。調律済み音声の vowel から end までを body とし、連続する「ん」は冒頭を付けず、出力の pre と overlap を0にして保持中のキーに CC22 を送ります。別の有声子音を使う場合、母音の調律は子音に及ばないため、子音自体の調律と区間を確認してください。

ES · Active allow_nasal=True en prepare_bank_note solo tras verificar una ɴ sostenida desde el límite. Las llamadas anteriores siguen rechazando ん. Use el tramo afinado de vowel a end como body sin ataque para enlazar, con pre y overlap a cero y CC22 en la tecla sostenida. Un prefijo separado requiere verificar límites y afinación propia. Afinar la vocal no afina el ataque.

ZH · 仅确认边界后的 ɴ 可持续时，才向 prepare_bank_note 传入 allow_nasal=True。旧调用仍拒绝「ん」。连唱时用已调音的 vowel 至 end 作为 body，不添加起音，pre 和 overlap 均为零，在保持的键上发送 CC22。单独的有声辅音需核实自身音高和边界，元音调音不会调整起音。

```text
live.exe live.clap --spectrum
python check_bank_note.py --nasal ./live.exe ./live.clap PRIVATE_CP932_DIRECTORY
```

| 44.1 / 48 / 96 kHz | Input / 入力 / Entrada / 输入 | PCM |
|---|---|---|
| --spectrum | 220 Hz · 26 ms attack · 5 ms blend | 113 = 257 |
| --nasal | ま → ん · MIDI 65 · CC22 @ 250 ms | 113 = 257 |

### [RecordedNasalLink::prepare](../../../../../../../examples/sdk/offline-singing/clap/recorded_nasal_link.hpp) · [Host](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) · [Fixture](../../../../../../../examples/sdk/offline-singing/clap/check_bank_note.py)

```cpp
ostf_example::RecordedNasalLink link;
auto r = link.prepare(id, cv, body, "m", begin48, end48, 1248);
if (r.issue == ostf_example::RecordedNasalLink::Issue::ok) {
    const auto& n = link.sound;
    ostf_live_recording_t packet{id,"ja",nullptr,"ɴ",n.key,n.vowel,n.end,
        0,0,n.packet.data(),uint32_t(n.packet.size())};
    // Keep link alive while preparing the recorded program.
}
```

EN · Before activation, provide verified Japanese CV and ɴ recordings from the selected singer and version. Retain the requested /m/ or /n/ and original lyrics separately. Playback uses the ɴ nucleus. Use an approved voiced interval before the vowel. A successful link owns the packet. On identity, phone, marker or preparation failure retain the previous sound. Inspect r.tuning for pitch and join diagnostics. Existing playback ABI is unchanged.

JA · 有効化前に、指定歌手と音源版に一致する日本語の子音＋母音と「ん」の録音を渡します。指定した /m/・/n/ と元の歌詞は別途保存し、再生には ɴ を使います。母音に入る前の確認済み有声区間を指定します。成功時は link が出力を所有します。identity、phone、marker、preparation では前の音声を維持します。音高と接続の診断は r.tuning で参照できます。再生ABIは変更していません。

ES · Antes de activar, proporcione CV y ɴ japonesas verificadas del cantante y versión elegidos. Conserve /m/ o /n/ y la letra por separado. La reproducción usa ɴ. Seleccione un tramo sonoro aprobado anterior a la vocal. link conserva el paquete. Los errores identity, phone, marker y preparation mantienen el sonido anterior. Consulte r.tuning para altura y unión. ABI sin cambios.

ZH · 激活前提供已核实的同一歌手和音库版本的日语 CV 与 ɴ 录音。原歌词与指定的 /m/ 或 /n/ 另存，播放使用 ɴ。选择元音前已核实的有声区间。成功后由 link 持有音频包。identity、phone、marker、preparation 出错保留原结果。通过 r.tuning 查看音高和拼接诊断。播放 ABI 不变。

| MIDI 65 · PPQ 480 | Source / 元区間 / Fuente / 源区间 | MIDI measured / 実測 / Medido / 实测 |
|---|---|---|
| --nasal-m | ま [960,2880) | 62.8637 |
| --nasal-n | な [2160,4080) | 62.5244 |

```text
tick    0       240     248        252       560      656
        on      CC22    120→80     bend      reset    off
python check_bank_note.py --nasal-m ./live.exe ./live.clap PRIVATE_CP932_DIRECTORY
python check_bank_note.py --nasal-n ./live.exe ./live.clap PRIVATE_CP932_DIRECTORY
```

EN · The frame ranges above belong to one private test bank only. Resampling shifts formants. No listening or commercial DAW test.

JA · 上記区間は非同梱の試験音源1種類に固有です。再サンプリングでフォルマントも動きます。聴感・市販DAW未検証です。

ES · Los intervalos son exclusivos de un banco privado de prueba. El remuestreo mueve los formantes. Sin escucha ni DAW comercial.

ZH · 上述区间仅适用于未随附的一个测试音库。重采样也会改变共振峰。未测听感及商业 DAW。

### [OSTF_LIVE_STOP_V1](../../../../../../../examples/sdk/offline-singing/clap/live_formants.h) · 0.63.0 · [LiveRecall](../../../../../../../examples/sdk/offline-singing/clap/live_recall.hpp)

```cpp
// After live-recordings/1 preparation, before activation
auto* stop = static_cast<const ostf_live_stop_t*>(p->get_extension(p,OSTF_LIVE_STOP_V1));
if (stop) {
    auto status = stop->set(p,1,0,0,"b",begin48,end48,3120);
    if (status == OSTF_LIVE_OK) {
        slot.stops.resize(slot.lyrics.size());
        slot.stops[0] = {"b",begin48,end48,3120};
    }
}
```

EN · A separate MIDI note triggers one voiced stop from a verified recorded CV. Specify channel 1–16, program 0/1, zero-based row, exact IPA, approved [begin,end) burst before the preutterance marker and total frames at 48 kHz. Keep the original recording and lyrics. Save stops parallel to rows and restore once on a fresh instance. No pickup, CC22 entry, loop or vowel expression. Allow time to finish. Early note-off can truncate the burst and bend changes playback speed. Reprepare the CV to undo. Missing extension means unsupported.

JA · 確認済みの録音から有声破裂音だけを独立したMIDI音符で再生します。チャンネル1～16、プログラム0/1、0始まりの行、正確なIPA、先行マーカーまでの確認済み破裂区間（終端を含まない）、全長を指定します。単位は48 kHzのフレームです。元の録音と歌詞を保ち、行ごとに stops を保存して新しいインスタンスで一度復元します。先行・CC22による開始・ループ・母音用表情は使いません。早いノートオフで破裂部分が切れ、ベンドで再生速度が変わります。元に戻すには録音を再準備します。拡張がない場合は未対応です。

ES · Una nota MIDI independiente reproduce una oclusiva sonora de una CV verificada. Indique canal 1–16, programa 0/1, fila desde cero, IPA exacto, explosión aprobada [inicio,fin) hasta la marca de anticipación y duración total en tramas de 48 kHz. Guarde grabación, letra y stops por fila. Restaure una vez en una instancia nueva. Sin anticipación, inicio CC22, bucle ni expresión de vocal. Un cierre temprano corta la explosión y la flexión cambia la velocidad. Prepare de nuevo la CV para revertir. Sin extensión no hay soporte.

ZH · 使用独立 MIDI 音符播放已核实 CV 录音中的浊塞音。指定通道 1–16、程序 0/1、从零开始的行、精确 IPA、提前标记前已核实的爆破区间（不含结束帧）和总帧数，单位为 48 kHz 帧。保留录音、歌词和逐行 stops，在新实例恢复一次。无提前量、CC22 起音、循环或元音表情。提前关音会截断爆破，弯音改变速度。重新准备原 CV 即可撤销。没有该扩展则不支持。

| [Test / 試験 / Prueba / 测试](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) | 0…3023 | 3024…3119 | ≥3120 |
|---|---|---|---|
| b · d · ɡ | closure / 閉鎖 / cierre / 闭塞 | 96 frames | silence / 無音 / silencio / 静音 |

`python check_bank_note.py --stops ./live.exe ./live.clap PRIVATE_CP932_DIRECTORY` · [Fixture](../../../../../../../examples/sdk/offline-singing/clap/check_bank_note.py) · MIDI 65 · PPQ 480 · 120 → 80 BPM @ 250

| OSTF_LIVE_* | Conditions / 条件 / Condiciones / 条件 |
|---|---|
| ACTIVE, ARGUMENT | active instance, invalid selection, duplicate binding or conflicting settings |
| MISSING, ONSET | absent row, silent burst or IPA mismatch |
| TIMING | total outside 480…14400 or burst outside 48…min(480,total/3) or beyond pickup |
| INTERNAL | preparation exception |

### [OSTF_LIVE_SYNTH_STOP_V1](../../../../../../../examples/sdk/offline-singing/clap/live_formants.h) · 0.64.0 · [LiveRecall](../../../../../../../examples/sdk/offline-singing/clap/live_recall.hpp) · [Host test](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp)

```cpp
// Before LiveRecall::restore, for one selected synthetic slot
slot.lyrics = {{65,"だ",nullptr,"ja","d","a",-1,72,3120}};
slot.stops = {{"d",0,0,3120,true}};
```

EN · Select only when the host explicitly requests a generated release. Use an inactive synthetic program and a valid CV row. Automatic pickup (-1) requires enough gate frames to prepare the CV. The final stop has zero pickup. The vowel selects a filter and does not sound. Rebuilds follow the selected bank. Preserve the seed, row, choice and frames when saving. Missing extension means unsupported. Existing recorded bindings default to generated=false.

JA · ホストが破裂音の合成を明示的に選んだ場合に限り、有効化前に合成プログラムの子音＋母音の行へ設定します。先行時間を自動計算する -1 では、元の発音を準備できる長さの gate_frames を指定します。設定後の先行時間は0です。母音はフィルターの選択にだけ使います。歌手変更時は新しい音源で再生成します。シード・発音行・選択・長さはホストに保存します。拡張がなければ未対応です。既存の録音指定は generated=false のままです。

ES · Active solo por elección explícita en un programa sintético inactivo con una fila CV válida. La anticipación automática (-1) requiere gate_frames suficientes para preparar la CV. La oclusiva final no tiene anticipación. La vocal solo selecciona el filtro. Se regenera al cambiar el banco. Guarde semilla, fila, elección y duración. Sin extensión no hay soporte. Las grabaciones existentes conservan generated=false.

ZH · 仅当宿主明确选择合成爆破音时，在激活前为合成程序的有效 CV 行设置。自动提前量 (-1) 需要足够的 gate_frames 来准备 CV。最终塞音提前量为零。元音仅用于选择滤波器。切换音库后重新生成。宿主保存种子、发音行、选择和长度。没有扩展则不支持。现有录音仍默认 generated=false。

`uint32_t set(plugin, channel, program, row, onset, frames48)` · `live.exe live.clap --generated-stops`

| OSTF_LIVE_* | Limits / 条件 / Límites / 限制 |
|---|---|
| OK | b, d, ɡ · 480…14400 frames · 48 kHz |
| ACTIVE, ARGUMENT | inactive only · channel 1…16 · program 0/1 · synthetic row without conflicting expression or previous stop |
| MISSING, ONSET, NUCLEUS | row index from 0 · exact onset · bank vowel |
| TIMING, INTERNAL | invalid duration or release · preparation exception |

| tick · 480 PPQ | 0 | 230 | 240 | 250 | 470 | 480 |
|---|---|---|---|---|---|---|
| MIDI | b | program 1 | d | 120 → 80 BPM | program 0 | ɡ |

### [OSTF_LIVE_UNVOICED_V1](../../../../../../../examples/sdk/offline-singing/clap/live_formants.h) · 0.65.0 · [LiveRecall](../../../../../../../examples/sdk/offline-singing/clap/live_recall.hpp) · [Host test](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp)

```cpp
// Before restore, in a synthetic slot
slot.lyrics = {{65,"か",nullptr,"ja","k","a",-1,72,3120}};
slot.stops = {{"k",0,0,3120,true,true}};
// For a recorded slot with an approved 672-frame onset
recorded.stops = {{"k",0,672,3120,false,true}};
```

EN · Choose an isolated consonant on its own note. The host supplies a verified CV and its boundaries or a synthetic program with the same IPA. In LiveRecall::Stop the last two flags select synthesis and unvoiced articulation independently. Both default to false. Keep the row, onset, window, duration and choice for recall. A missing extension or wrong program is an error. The example uses 65 ms at neutral bend. Early note-off or pitch bend changes playback duration.

JA · 独立した音符で子音だけを鳴らします。ホストが確認済みの録音と境界を渡すか、同じIPAの合成プログラムを選びます。LiveRecall::Stop の末尾2項目は順に合成指定と無声指定で、既定値は両方 false です。発音行・子音・区間・長さ・選択を保存してください。拡張がない場合とプログラム不一致はエラーです。例はベンドなしの65 msです。早いノートオフやベンドは再生時間に影響します。

ES · Reproduzca la consonante aislada en una nota propia. Proporcione una CV verificada con sus límites o el programa sintético con el mismo IPA. Las dos últimas opciones de LiveRecall::Stop eligen síntesis y articulación sorda, ambas false por defecto. Guarde fila, ataque, intervalo, duración y elección. Se rechazan extensión ausente y programa incorrecto. El ejemplo dura 65 ms sin flexión. Un cierre temprano o una flexión cambian la duración.

ZH · 在独立音符上单独播放辅音。宿主提供已核实的 CV 录音和边界，或选择相同 IPA 的合成程序。LiveRecall::Stop 最后两项分别指定合成和清辅音，均默认为 false。保存发音行、辅音、区间、长度和选择。缺少扩展或程序不匹配会报错。示例无弯音时为 65 ms。提前关音或弯音会改变播放时长。

`uint32_t set(plugin, channel, program, row, onset, generated, begin48, end48, frames48)`

| OSTF_LIVE_* | Limits / 条件 / Límites / 条件 |
|---|---|
| OK | p t k s ɕ h ç ɸ t͡s t͡ɕ · 480…14400 frames · 48 kHz |
| ACTIVE, ARGUMENT | inactive · ch 1…16 · program 0/1 · matching mode · no duplicate, spectrum, fricative or vowel expression · generated markers = 0 |
| MISSING, ONSET, NUCLEUS | missing row or silent recording · exact onset · bank vowel |
| TIMING, INTERNAL | invalid duration · recording window outside 144…14400 source frames or beyond pickup · exception |

```text
live.exe live.clap --generated-unvoiced
python check_bank_note.py --unvoiced ./live.exe ./live.clap PRIVATE_CP932_DIRECTORY
```

[Fixture / 試験用音源の読込 / Prueba / 测试](../../../../../../../examples/sdk/offline-singing/clap/check_bank_note.py) · MIDI 65 · PPQ 480 · 120 → 80 BPM @ 250

| tick | 0 | 240 | 480 |
|---|---|---|---|
| IPA | s | k | h |
| 48 kHz · source frames | [0,2159) | [0,672) | [0,815) |
| synthetic program | 0 | 1 | 0 |

### [IsolatedLine::prepare](../../../../../../../examples/sdk/offline-singing/clap/isolated_line.hpp) · 0.66.0 · [Host test](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp)

```cpp
using Line = ostf_example::IsolatedLine;
Line line;
std::vector<Line::Row> rows{
    {{"path","path","en-US","arpabet",{"P","AE","TH"}},2,65,"a",3120,72}
};
auto r = line.prepare(rows,true,{});
if (r.issue == Line::Issue::proposal) {
    // Show r.plan.sourceIpa and r.plan.target. Stop here until approved.
}
```

```cpp
// After the host confirms this specific pair for this row
rows[0].approved = {"θ","s"};
if (line.prepare(rows,true,{}).issue == Line::Issue::ok)
    parts[0][0] = line.slot();
```

EN · Worker only. Each row selects one zero-based token for an independent MIDI note. Keep line alive through LiveRecall::restore. rows() owns the source and approvals. bindings() gives the IPA mapping. The Japanese context vowel selects a filter or recording and stays silent. Pass false and one verified Japanese packet per row with begin48 and end48 for recording. Keep the bank alive and validate singer and version on recall. Save the original rows and media references separately. Failure retains the previous line. No ABI change.

JA · 準備スレッドで1行につき0始まりの音素番号を一つ指定し、独立したMIDI音符で鳴らします。LiveRecall::restore が終わるまで line を保持します。rows() は元の歌詞、読み、音素列と承認内容を保持し、bindings() でIPAの対応を確認できます。日本語母音は音源選択用で発音しません。録音時は false と各行の確認済みパケットを渡し、begin48 と end48 を指定します。復元時まで音源を保持し、歌手と版を照合してください。元の行と音源参照は別途保存します。失敗時には前の結果が残ります。ABI変更なし。

ES · Hilo auxiliar. Cada fila selecciona desde cero un fonema por nota MIDI independiente. Mantenga line hasta terminar LiveRecall::restore. rows() conserva el original y las aprobaciones. bindings() indica la correspondencia IPA. La vocal japonesa elige filtro o grabación y no suena. Para grabar use false con un paquete verificado por fila y límites begin48 y end48. Conserve el banco y compruebe cantante y versión al restaurar. Guarde filas originales y referencias aparte. Un fallo conserva el resultado anterior. ABI sin cambios.

ZH · 在准备线程每行用从零开始的索引选择一个音素，使用独立 MIDI 音符。保留 line 至 LiveRecall::restore 完成。rows() 保存原歌词、读音、音素列和批准记录，bindings() 提供 IPA 对应。日语元音只用于选择滤波器或录音，不发声。录音模式传入 false、逐行核实的音频包以及 begin48 和 end48。保留音库至恢复时，核对歌手和版本。另存原始行和音源引用。失败保留旧结果。ABI 不变。

| Result.issue | Condition / 条件 / Condición / 条件 |
|---|---|
| argument | 1…1024 rows · key 36…96 · valid context · packet count |
| mapping | plan.issue · language, alphabet, sequence, unknown, unsupported |
| nasal | M N NG → separate nasal preparation |
| proposal, stale | missing approval · sourceIpa or target changed |
| packet, timing | recording mismatch · invalid window or frames48 |

| [PCM test](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) | 0 | 240 | 480 |
|---|---|---|---|
| arpabet · ipa · arpabet | TH | k | HH |
| ja | s | k | h |
| arpabet · ipa · arpabet | B | d | G |
| ja | b | d | ɡ |

### [IsolatedLine::prepareRecorded](../../../../../../../examples/sdk/offline-singing/clap/isolated_line.hpp) · 0.67.0 · [Host test](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp)

```cpp
using Line = ostf_example::IsolatedLine;
Line line;
std::vector<Line::Row> rows{
    {{"sum","sum","en","arpabet",{"S","AH","M"}},2,65,"ɴ",9000,1,begin48,end48,{},1248},
    {{"sing","sing","en-US","arpabet",{"S","IH","NG"}},2,65,"ɴ",9000,2}
};
auto r = line.prepareRecorded(id, rows, {body,body}, {&ma,nullptr}, 1u<<20);
// Only after explicit acceptance for this row
if (r.issue == Line::Issue::proposal && r.row == 1 && approved) {
    rows[1].approved = {"ŋ","ɴ"};
    r = line.prepareRecorded(id, rows, {body,body}, {&ma,nullptr}, 1u<<20);
}
if (r.issue == Line::Issue::ok) parts[0][0] = line.slot();
```

EN · On a worker, select one Japanese recording per row. Nasals use a sustained ɴ body at the requested key. M and N require matching voiced CV prefixes from the same singer and bank versions. Set begin48, end48 and prefix48 from verified source boundaries and desired prefix duration. NG requires explicit approval and no prefix. Use nullptr on other rows. Save the original tokens, approvals and source bindings. Keep line and host recordings alive through recall. Nasal duration follows MIDI note-off. Prior results survive failure. No ABI change.

JA · 準備スレッドで各行に日本語録音を指定します。鼻音の持続部には指定キーの「ん」を使います。M と N は同じ歌手・音源版の対応する有声子音が必要です。begin48 と end48 に確認済みの素材区間を、prefix48 に調律後の長さを指定します。NG は明示承認が必要で、子音を重ねません。M・N 以外の先頭素材は nullptr です。元の音素列・承認内容・素材の対応を保存し、復元まで line とホストの録音を保持します。鼻音はMIDIノートオフまで持続します。失敗時は前の結果が残ります。ABI変更なし。

ES · En un hilo auxiliar, asigne una grabación japonesa por fila. Para nasales use ɴ sostenida en la tecla elegida. M y N requieren un prefijo sonoro de la misma voz y versión del banco. Indique el intervalo verificado con begin48 y end48 y la duración afinada con prefix48. NG necesita aprobación explícita y no usa prefijo. Use nullptr salvo en M y N. Guarde fonemas, aprobaciones y referencias. Conserve line y grabaciones hasta restaurar. Las nasales duran hasta el cierre MIDI. Los errores conservan la salida previa. ABI sin cambios.

ZH · 在准备线程为每行指定日语录音。鼻音使用目标音高的 ɴ 持续段。M 和 N 需要歌手和音库版本一致的对应有声辅音。begin48 和 end48 指定核实的录音区间，prefix48 指定调音后的长度。NG 需要明确批准，不添加起音。除 M 和 N 外传入 nullptr。保存原音素、批准记录和素材对应，保留 line 和宿主录音至恢复完成。鼻音持续至 MIDI 关音。失败保留旧结果。ABI 不变。

| Issue | Limits / 条件 / Límites / 条件 |
|---|---|
| identity, packet | singer and bank IDs + versions · ja · ɴ · same body key |
| nasal, join | absent M/N prefix · inspect detail.issue and detail.tuning |
| timing | nasal frames48 480…192000 · prefix48 ≤ frames48 · 48 kHz |
| limit | total newly owned nasal packet bytes > budget |

[Private test / 非同梱音源の試験 / Prueba privada / 私有音库测试](../../../../../../../examples/sdk/offline-singing/clap/check_bank_note.py) · `python check_bank_note.py --english-nasals ./live.exe ./live.clap PRIVATE_CP932_DIRECTORY`

| tick · PPQ 480 | 0 | 240 | 480 | 488 | 720 |
|---|---|---|---|---|---|
| source | M | k | n | 120 → 80 BPM | NG |
| ja | m + ɴ | k | n + ɴ | | ɴ |

### [IsolatedLine::prepareSynthetic](../../../../../../../examples/sdk/offline-singing/clap/isolated_line.hpp) · [OSTF_LIVE_NASAL_V1](../../../../../../../examples/sdk/offline-singing/clap/live_formants.h) · 0.68.0

```cpp
using Line = ostf_example::IsolatedLine;
Line line;
std::vector<Line::Row> rows{
    {{"sing","sing","en-US","arpabet",{"S","IH","NG"}},2,65,"ɴ",9000,4}
};
if (line.prepareSynthetic(rows).issue == Line::Issue::ok)
    parts[0][0] = line.slot();
```

EN · Use [LiveRecall](../../../../../../../examples/sdk/offline-singing/clap/live_recall.hpp) before activation. Keep line alive until preparation finishes. Save the source rows and binding choice. The ɴ row is a carrier. The parallel nasals entry explicitly selects m, n or ŋ from the synthetic singer. Empty entries retain normal playback. NG no longer needs a substitute on this route. Clear the recorded approximation only when deliberately switching to this mode. A stale approval, recording window or prefix is rejected. Recorded playback and old prepare calls retain their behavior.

JA · 有効化前に LiveRecall で復元し、準備が済むまで line を保持します。元の行と接続方法を保存してください。ɴ の行に対して、同じ位置の nasals で合成歌手の m・n・ŋ を指定します。空欄なら従来の発音です。合成経路では NG を ŋ として直接指定できます。録音用の近似承認は合成に切り替える際に明示的に外します。古い承認・録音区間・先頭素材の指定は拒否します。録音経路と既存の prepare は従来どおりです。

ES · Restaure con LiveRecall antes de activar. Mantenga line hasta terminar y guarde las filas originales y el modo. En una fila ɴ, nasals selecciona m, n o ŋ del cantante sintético. Una entrada vacía conserva la reproducción habitual. NG se representa directamente como ŋ. Retire la aprobación de aproximación solo al cambiar de modo. Se rechazan aprobaciones obsoletas, intervalos grabados y prefijos. La ruta grabada y prepare no cambian.

ZH · 激活前用 LiveRecall 恢复，保留 line 至准备完成，保存原始行和选择的模式。在 ɴ 行上，通过对应的 nasals 项选择合成歌手的 m、n 或 ŋ。空项保留原播放方式。此路径可直接使用 ŋ 表示 NG。切换时明确移除录音近似批准。旧批准、录音区间和起音设置会被拒绝。录音路径和原有 prepare 不变。

`uint32_t set(plugin, channel, program, row, phone)` · [Host test](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) · `live.exe live.clap --synthetic-nasals`

| OSTF_LIVE_* | Limits / 条件 / Límites / 条件 |
|---|---|
| OK | m · n · ŋ · zero pickup · MIDI note-off |
| ACTIVE, ARGUMENT | inactive synthetic slot · ch 1…16 · program 0/1 · explicit ɴ · no duplicate |
| MISSING, ONSET, INTERNAL | absent row · unsupported phone · preparation exception |

| tick · PPQ 480 | 0 | 240 | 470 | 480 | 488 | 500…600 | 710 | 720 |
|---|---|---|---|---|---|---|---|---|
| MIDI | m | k | program 1 | n | 120 → 80 BPM | bend | program 0 | ŋ |

### [OSTF_LIVE_VOICED_V1](../../../../../../../examples/sdk/offline-singing/clap/live_formants.h) · 0.69.0

EN · Use [IsolatedLine::prepareSynthetic](../../../../../../../examples/sdk/offline-singing/clap/isolated_line.hpp) with empty context for these nine phones. Restore Slot::voiced with the line. Direct hosts bind once before activation to an explicit ɴ carrier without pickup. Reject missing extensions. The carrier must never sound as a fallback.

JA · 下記9音は空の context で prepareSynthetic に渡し、行とともに Slot::voiced を復元します。直接接続する場合、起動前に先行音なしの明示的な ɴ 行に一度だけ割り当てます。拡張がなければ停止し、代わりに ɴ を鳴らさないでください。

ES · Use context vacío para estos nueve sonidos y restaure Slot::voiced con la línea. Enlace una vez antes de activar a una fila ɴ explícita sin anticipación. Si falta la extensión, detenga el proceso sin reproducir ɴ.

ZH · 下列九音使用空 context，随行恢复 Slot::voiced。激活前为无提前量的显式 ɴ 行绑定一次。若缺少扩展请停止，不要播放占位音 ɴ。

```cpp
// Inactive · channel 1 · program 0 · row 0
auto* api=static_cast<const ostf_live_voiced_t*>(p->get_extension(p,OSTF_LIVE_VOICED_V1));
if (!api || api->set(p,1,0,0,"v")!=OSTF_LIVE_OK) return false;
```

| PPQ 480 | 0 | 240 | 470 | 480 | 488 | 500…600 | 710 | 720 |
|---|---|---|---|---|---|---|---|---|
| [--isolated-voiced](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) | ð / ɹ / j | k | program 1 | dʒ / v / z | 120 → 80 BPM | bend | program 0 | l / w / ʒ |

`OSTF_LIVE_*` · ACTIVE (activated), ARGUMENT (slot, carrier, duplicate), MISSING (row), ONSET (IPA), INTERNAL (other preparation failure). [SDK](../../../../sdk/singing-dsp/README.md)

### [SyntheticWords::prepare](../../../../../../../examples/sdk/offline-singing/clap/synthetic_words.hpp) · 0.70.0

EN · Prepare an English line on the worker. Assign one gate per dictionary syllable or manual IPA/ARPAbet syllable. The host supplies the dictionary and explicitly accepts each vowel projection and changed consonant by token index, spelling and target. Keep the object alive through [LiveRecall::restore](../../../../../../../examples/sdk/offline-singing/clap/live_recall.hpp). Rebuild after a tempo edit. Existing recorded lines and CLAP ABI are unchanged.

JA · ワーカーで英語の歌唱を準備します。辞書または手入力の IPA・ARPAbet の1音節に1音符を割り当てます。ホストから辞書を渡し、母音の変換と近似する子音ごとに音素の位置、原表記、変換先を確認します。restore が完了するまで所有元を保持し、テンポ編集後は再準備してください。従来の録音経路と CLAP ABI は変更ありません。

ES · Prepare la línea en un hilo de trabajo. Asigne una nota por sílaba del diccionario o por sílaba manual en IPA o ARPAbet. El anfitrión aporta el diccionario y aprueba cada conversión de vocal y cada consonante aproximada por índice, símbolo y destino. Conserve el objeto hasta completar restore. Repita la preparación al cambiar el tempo. Se conservan las grabaciones y la ABI de CLAP.

ZH · 在工作线程准备英语歌唱。每个词典音节或手动 IPA、ARPAbet 音节分配一个音符。宿主提供词典，并按索引、原符号和目标确认每个元音转换及近似辅音。保留对象至 restore 完成，改变速度后重新准备。录音路径与 CLAP ABI 不变。

```cpp
// SyntheticWords::Result prepare(const LiveTempo&, unsigned channel,
//     const std::vector<Word>&, const std::vector<ostf::singing::LexiconEntry>&)
using namespace ostf_example;
SyntheticWords line;
SyntheticWords::Word word{{"声","voice","en","arpabet",{"V","OY","S"}},{},
    {{0,360,65,108,10,{60,300},{{1,"OY","o i"}}}}};
auto result=line.prepare(clock,1,{word},{});
if (result.issue!=SyntheticWords::Issue::ok) return false;
LiveRecall::Parts parts{};
parts[0][0]=line.slot();
// Fresh instance, before activation. A saved session already has its pin.
const auto& rows=line.slot().lyrics;
if (!api->select(p,&config) || lyrics->prepare(p,1,rows.data(),uint32_t(rows.size()),nullptr) ||
    match->pin(p,1,0,OSTF_VOICE_SYNTH,&lead)) return false;
std::vector<LiveTempo::Event> ready;
if (LiveRecall::restore(p,&config,parts,line.events(),ready).issue!=LiveRecall::Issue::ok)
    return false;
```

| [--synthetic-words](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) · PPQ 480 | ticks | IPA | input |
|---|---|---|---|
| 声 → voice | 0 · 60 · 220 · 300 → 360 | v o i s | reading + dictionary |
| rain | 360 · 420 · 547 · 600 → 660 | ɹ e i n | display + dictionary |
| rest / 休符 / silencio / 休止 | 660 → 780 | — | 120 → 80 BPM @ 480 |
| this | 780 · 818 · 982 → 1020 | ð i z | IPA + automatic timing |

EN · cuts are absolute inner ticks. With no cuts, reserve up to 60 ms per consonant and at least half for the vowel before rounding. CC22 changes sustained phones. Finite consonants use a separate attack with /a/ as synthesis context only. Stress is retained as metadata. Test coverage concerns scheduling, not intelligibility.

JA · cuts は音符内部の絶対 tick です。省略時は丸め前に子音を各60 ms以下、母音を半分以上とします。持続音は CC22 で切り替えます。有限長の子音は別に発音し、/a/ は合成時の参照だけに使います。強勢は情報として保持します。発音の明瞭度は未検証です。

ES · cuts indica ticks interiores absolutos. Sin cortes, se reservan hasta 60 ms por consonante y al menos la mitad para la vocal antes del redondeo. CC22 cambia sonidos sostenidos. Las consonantes finitas usan un ataque propio con /a/ solo como contexto. Se conserva el acento como dato. No se evaluó la inteligibilidad.

ZH · cuts 是音符内部的绝对 tick。省略时，取整前每个辅音至多 60 ms，元音至少占一半。持续音用 CC22 切换。定长辅音独立起音，/a/ 仅作为合成参考。重音作为元数据保留。未验证可懂度。

| Issue | Contract |
|---|---|
| limit / assignment | channel 1…16, ≤1024 units, MIDI 36…96, velocity 1…127, ordered non-overlapping gates |
| lookup / phone | see lookup, word, syllable, index · exactly one nucleus per syllable |
| timing | positive spans · finite consonants 480…14400 frames at 48 kHz |
| proposal / stale | inspect target · missing approval / mismatched or duplicate approval |

Render only after successful restore. The bank must provide each requested vowel, including ɯ for UH/UW. A failed prepare preserves the previous line.

### [SyntheticWords](../../../../../../../examples/sdk/offline-singing/clap/synthetic_words.hpp) · [OSTF_LIVE_STRESS_JOIN_V1](../../../../../../../examples/sdk/offline-singing/clap/live_formants.h) · 0.71.0

```cpp
// Before prepare. Set each gate independently as needed.
word.applyStress=true;
word.notes.at(0).stress=ostf::singing::LexicalStress::secondary;
```

EN · Dictionary stress is opt-in. A host gate override wins even on manual IPA. Use unspecified to suppress the mark and reset() for dictionary precedence. Stress is scoped to the vowel and requires at least 1440 frames at 48 kHz. Issue::stress rejects shorter or invalid marks. For a diphthong send the first vowel via STRESS_V1 and the second via STRESS_JOIN_V1 and CC22. Both use the same kind, zero begin and total vowel duration. Missing extensions stop recall.

JA · 辞書の強勢は既定で無効です。手入力の IPA を含め、音符ごとのホスト指定を優先します。unspecified は強勢を抑え、reset() で辞書優先に戻します。強勢は母音だけに適用し、48 kHz で1440フレーム未満または不正な指定は Issue::stress で拒否します。二重母音では前半に STRESS_V1、後半に STRESS_JOIN_V1 と CC22 を使い、同じ強勢、開始0、母音全長を指定します。拡張がなければ復元を停止します。

ES · Active el acento del diccionario con applyStress. La nota tiene prioridad incluso en IPA manual. Use unspecified para suprimirlo y reset() para volver al diccionario. Issue::stress rechaza marcas inválidas o vocales de menos de 1440 cuadros a 48 kHz. En diptongos use STRESS_V1 y luego STRESS_JOIN_V1 con CC22, mismo tipo, inicio cero y duración total. Si falta la extensión se detiene la restauración.

ZH · 词典重音默认关闭。音符级设置优先，也可用于手动 IPA。unspecified 取消重音，reset() 恢复词典优先。仅元音应用重音，48 kHz 下不足1440帧或标记无效时返回 Issue::stress。双元音前段用 STRESS_V1，后段用 STRESS_JOIN_V1 和 CC22，两者类型一致、起点为零、时长为整个元音。扩展缺失时停止恢复。

| [--synthetic-words](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) | tick · PPQ 480 | frames · 48 kHz | kind |
|---|---|---|---|
| voice | 60 → 220 → 300 | 8000 + 4000 | primary |
| rain | 420 → 547 → 600 | 8025 + 3975 | secondary |
| this | 818 → 982 | 12300 | unstressed |

Inactive synthetic program only. Adjacent same-key vowels, no pickup. Reprepare to remove the join. ACTIVE / MISSING / ARGUMENT / TIMING report active state, missing row, invalid binding or duration mismatch.

### [SyntheticWords::Gate::pitch](../../../../../../../examples/sdk/offline-singing/clap/synthetic_words.hpp) · 0.72.0

```cpp
// After preparing LiveTempo at PPQ 480 with {0,120}, {480,80}.
using namespace ostf_example;
SyntheticWords::Word sing{{"sing",{},"en","ipa",{"s","ɪ","ŋ"}},{},
    {{780,1020,65,108,12,{},{{1,"ɪ","i"}}}}};
auto& curve=sing.notes[0].pitch;
curve.linear=true;
curve.points={{780,-100},{900,80},{1020,10}};
SyntheticWords line;
if (line.prepare(clock,1,{sing},{}).issue!=SyntheticWords::Issue::ok) return false;
// Restore line.slot() with line.events() as above.
```

EN · Supply absolute ticks and cents or linear gesture spans via [LiveScore::Curve](../../../../../../../examples/sdk/offline-singing/clap/live_score.hpp). One curve covers the syllable. CC22 continues its clock. A fixed-length consonant keeps its original PCM and consumes time. The next sustained attack resumes at the corresponding pitch. Rebuild on tempo or rate changes. Empty pitch keeps previous behavior. Issue::pitch rejects mixed inputs, accents, invalid points or unsupported gestures.

JA · 絶対 tick とセントの点列、または直線補間の歌唱表現区間を指定します。音節全体で1本のカーブを使い、CC22 でも時間が続きます。有限長の子音は元の PCM のまま時間を進め、次の持続音で対応する音程から再開します。テンポやサンプルレートを変更したら再準備してください。空指定は従来どおりです。混在、アクセント、不正な点、未対応の表現は Issue::pitch で拒否します。

ES · Indique puntos en ticks absolutos y cents o tramos de gestos con interpolación lineal. CC22 mantiene el reloj de la sílaba. Una consonante de duración fija conserva su PCM y consume tiempo. El siguiente ataque sostenido retoma la altura correspondiente. Vuelva a preparar al cambiar tempo o frecuencia. Sin curva se conserva el comportamiento anterior. Issue::pitch rechaza mezclas, acentos, puntos inválidos y gestos no admitidos.

ZH · 提供绝对 tick 和音分点列，或线性插值的演唱技法区间。CC22 延续音节时钟。定长辅音保持原 PCM 并占用时间，下一个持续音从对应音高继续。改变速度或采样率后重新准备。空曲线保留原行为。混用、重音参数、无效点或不支持的技法返回 Issue::pitch。

| [--synthetic-words](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) · sing | /s/ | /ɪ/ | /ŋ/ | end |
|---|---|---|---|---|
| tick | 780 | 818 | 982 | 1020 |
| 48 kHz · relative frame | 0 | 2850 | 15150 | 18000 |
| event | fixed | −43 cents | CC22 | note off |

[SDK · slicePitchCurve](../../../../sdk/singing-dsp/README.md) · [LiveTempo::sampleRate() const noexcept → unsigned](../../../../../../../examples/sdk/offline-singing/clap/live_tempo.hpp)

### [SyntheticWords::Gate::accent](../../../../../../../examples/sdk/offline-singing/clap/synthetic_words.hpp) · [OSTF_LIVE_NOTE_ACCENT_V1](../../../../../../../examples/sdk/offline-singing/clap/live_formants.h) · 0.73.0

```cpp
// Before prepare, on the sing gate above. Existing pitch remains in place.
sing.notes[0].stress=ostf::singing::LexicalStress::unstressed;
sing.notes[0].accent=ostf_example::SyntheticWords::Accent{780,1020,.9,false};
```

EN · This optional note accent multiplies the stress and pitch render. Use absolute ticks, intensity 0…1 and optional gesture depth scaling. Issue::accent rejects invalid windows, including less than 30 ms or outside the note. Keep Gate::pitch for pitch only. Synthetic rows only. Rebuild after clock changes.

JA · 音符のアクセントを任意で追加し、強勢とピッチを反映した音に掛けます。絶対 tick、強さ0～1、表現の深さへの追従を指定します。30 ms 未満や音符外の区間などは Issue::accent で拒否します。Gate::pitch はピッチ専用です。合成音源のみ対応し、クロック変更後は再準備します。

ES · El acento opcional multiplica la señal con acento léxico y tono. Use ticks absolutos, intensidad de 0 a 1 y escala expresiva opcional. Issue::accent rechaza ventanas inválidas, menores de 30 ms o fuera de la nota. Reserve Gate::pitch para el tono. Solo síntesis. Prepare de nuevo tras cambiar el reloj.

ZH · 可选音符力度包络乘在已应用词重音和音高的信号上。使用绝对 tick、0 到 1 的强度和可选表现深度缩放。区间不足 30 ms、超出音符等错误返回 Issue::accent。Gate::pitch 仅用于音高。仅限合成音源，时钟变化后重新准备。

| [--synthetic-words](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) · 48 kHz | /s/ | /ɪ/ | /ŋ/ |
|---|---|---|---|
| tick | 780 | 818 | 982 |
| elapsed | 0 | 2850 | CC22 |
| envelope | 0…18000 | 0…18000 | continue |

Inactive program · call set after preparing stops and stress. Each attack uses the note-relative begin/end and elapsed host frames. For CC22 pass zeros after row. Reprepare to clear. ACTIVE / MISSING / ARGUMENT / TIMING indicate activation, absent row, invalid binding or invalid timing. [LiveRecall](../../../../../../../examples/sdk/offline-singing/clap/live_recall.hpp) requires this extension only for layered rows.

### [SyntheticWords::Gate::levels](../../../../../../../examples/sdk/offline-singing/clap/synthetic_words.hpp) · [OSTF_LIVE_NOTE_LEVEL_V1](../../../../../../../examples/sdk/offline-singing/clap/live_formants.h) · 0.74.0

```cpp
// Before prepare on the sing gate above, absolute ticks and linear gain.
sing.notes[0].levels={{780,.1},{945,.9},{1020,0}};
```

EN · Optional per-note gain multiplies velocity, pitch-shaped PCM, stress and accent. Author the first and last points at the gate boundaries. Issue::level rejects invalid bounds, gains or points mapped to the same host frame. Rebuild after tempo or rate changes. Empty levels preserve previous behavior.

JA · 任意の音符別音量は、ベロシティ、ピッチ、強勢、アクセントを反映した波形に掛けます。最初と最後の点を音符の開始と終了に置きます。範囲外の値や同一ホストフレームに重なる点は Issue::level で拒否します。テンポやサンプルレートの変更後は再準備してください。空指定なら従来どおりです。

ES · La ganancia opcional multiplica la señal con velocidad, tono, acento léxico y de ataque. Coloque los extremos en los límites de la nota. Issue::level rechaza límites o valores inválidos y puntos en el mismo cuadro. Prepare de nuevo al cambiar tempo o frecuencia. Una lista vacía conserva el funcionamiento anterior.

ZH · 可选音符音量乘在已应用力度、音高、词重音和起音重音的波形上。首尾点必须位于音符边界。越界或映射至同一宿主帧时返回 Issue::level。速度或采样率变化后重新准备。空列表保留原行为。

| [--synthetic-words](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) · sing | /s/ | /ɪ/ | peak | /ŋ/ | release |
|---|---|---|---|---|---|
| tick | 780 | 818 | 945 | 982 | 1020 |
| 48 kHz frame | 0 | 2850 | 12375 | 15150 | 18000 |
| [LiveRecall](../../../../../../../examples/sdk/offline-singing/clap/live_recall.hpp) | set | resume | 0.9 | CC22 | 0 |

Inactive synthetic example. Set points on the first attack. Use resume with the earlier source row in the same program and elapsed frames for later attacks. Never bind on CC22. ACTIVE / ARGUMENT / MISSING / TIMING / INTERNAL report active state, invalid binding, absent row, invalid curve or preparation failure. [SDK contract](../../../../sdk/singing-dsp/README.md)

### [SyntheticWords::armMidi](../../../../../../../examples/sdk/offline-singing/clap/synthetic_words.hpp) · [OSTF_LIVE_MIDI_RUN_V1](../../../../../../../examples/sdk/offline-singing/clap/live_formants.h) · 0.75.0

```cpp
// uint32_t SyntheticWords::armMidi(const clap_plugin_t* plugin,unsigned program=0) const
// After successful restore on a fresh inactive candidate.
const auto* midi=static_cast<const ostf_live_midi_run_t*>(
    p->get_extension(p,OSTF_LIVE_MIDI_RUN_V1));
if (!midi || midi->wheel(p,1,2,true) || line.armMidi(p)) return false;
// Activate at the prepared rate. For sing send only note 65 on/off.
```

EN · One gate per prepared syllable, one held key per channel by default. Keep the prepared key and row order. Supply note-on velocity. The plug-in schedules internal transitions and retains the attack program. Do not send the expanded events again. Releasing early skips remaining rows. Rebuild after tempo or rate changes. Without arming, explicit articulation is unchanged.

JA · 準備した音節ごとに1音符、既定では各チャンネルで同時に1鍵を扱います。指定した鍵と行順を維持し、ノートオンで強さを送ります。内部で音素を切り替え、発音開始時のプログラムを保持します。展開済みイベントは重ねて送らず、早く離鍵した場合は未発音の行を飛ばします。変速やサンプルレート変更後は再準備してください。未設定なら従来の明示指定を使います。

ES · Una nota por sílaba preparada y una tecla activa por canal de forma predeterminada. Respete las teclas y el orden, con velocidad en el ataque. El instrumento cambia los fonemas y mantiene el programa inicial. No duplique los eventos expandidos. Al soltar antes se omiten las filas pendientes. Repita la preparación tras cambiar tempo o frecuencia. Sin activar esta opción se conserva la articulación explícita.

ZH · 每个已准备音节对应一个音符，默认每通道同时保持一个键。按预设键号和行顺序发送起音力度。插件内部切换音素并保留起音时的音色程序。不要重复发送展开事件。提前松键跳过剩余行。速度或采样率变化后重新准备。未启用时沿用显式切换。

| [--synthetic-words](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) · PPQ 480 | voice | rain | sing |
|---|---|---|---|
| MIDI on → off | 0 → 360 | 360 → 660 | 780 → 1020 |
| internal ticks | 60 · 220 · 300 | 420 · 547 · 600 | 818 · 982 |

Host events win ties. Use a fresh candidate after any configuration failure. ACTIVE / ARGUMENT / MISSING / TIMING report active instance, invalid binding or polyphony, missing extension or row, or invalid interval. [SDK · wheel and clock](../../../../sdk/singing-dsp/README.md). Wheel policy is per channel and must be reapplied on a fresh instance.

### [SyntheticWords::preparePolyMidi](../../../../../../../examples/sdk/offline-singing/clap/synthetic_words.hpp) · 0.76.0

```cpp
// Result preparePolyMidi(const LiveTempo& clock,unsigned channel,
//     const std::vector<Word>& words,const std::vector<ostf::singing::LexiconEntry>& lexicon)
// const std::vector<LiveTimeline::Midi>& midiGates() const noexcept
using namespace ostf_example;
SyntheticWords line;
if (!polyMode->enable(p,true)) return false;
if (line.preparePolyMidi(clock,1,words,entries).issue!=SyntheticWords::Issue::ok) return false;
parts[0][0]=line.slot();
// Use an inactive instance with the selected singer pinned.
if (LiveRecall::restore(p,&config,parts,line.events(),ready).issue!=LiveRecall::Issue::ok ||
    line.armMidi(p)!=OSTF_LIVE_OK) return false;
// After activation and start_processing, construct LiveTimeline host(p).
// host.prime(clock.sampleRate(),1,line.midiGates(),{0});
```

EN · Supply gates in attack order. Use events() only for row binding and midiGates() for playback. Distinct keys can overlap. Same-key overlap or reversed starts return assignment. More than 16 overlapping gates return limit. Each accepted attack reserves all its lyric rows immediately. An early release skips only that key’s remaining changes. Default prepare still takes non-overlapping gates.

JA · 発音順に音符を渡します。events() は歌詞行の対応付けだけに使い、再生には midiGates() を使います。異なる鍵を重ねられます。同じ鍵の重複や開始順の逆転は assignment、同時17音以上は limit です。発音開始時に音節全体の行を確保し、早期離鍵ではその鍵の残りの切り替えだけを取り消します。従来の prepare には重ならない音符を渡します。

ES · Entregue las notas por orden de ataque. Use events() solo para enlazar filas y midiGates() para reproducir. Se admiten teclas distintas superpuestas. La misma tecla solapada o inicios desordenados devuelven assignment. Más de 16 notas simultáneas devuelven limit. El ataque reserva todas sus filas. Soltar una tecla cancela solo sus cambios pendientes. prepare sigue sin admitir solapamientos.

ZH · 按起音顺序提供音符。events() 仅用于绑定歌词行，播放用 midiGates()。不同键可重叠。同键重叠或起音逆序返回 assignment，超过16个同时音符返回 limit。起音时预留整个音节的行，提前松键只取消该键尚未执行的切换。原 prepare 仍要求音符不重叠。

| [--synthetic-words](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) · PPQ 480 | gate | channel | reserved rows |
|---|---|---|---|
| voice | 0 → 360 | 1 · MIDI 65 | 0…3 |
| rain | 100 → 560 | 1 · MIDI 67 | 4…7 |

[CLAP example](../../../../../../../examples/sdk/offline-singing/clap/live_formants.h) · 16 shared live lanes. The separate live overload test sends 17 simultaneous attacks, checks rejection or opt-in first-slot replacement and counts 16 subsequent transitions. [SDK](../../../../sdk/singing-dsp/README.md)

### [SyntheticWords::Gate::program](../../../../../../../examples/sdk/offline-singing/clap/synthetic_words.hpp) · 0.77.0

EN · With preparePolyMidi, select a prepared singer for each new note. Omit program to keep the current channel selection. Program changes persist. A held key retains its initial singer through subsequent phones. At equal frames, releases precede program/attack pairs in input order. Bind the same lyric rows to both singers, check LiveRecall::restore and arm both programs on an inactive candidate before playback. Discard the candidate if either arm fails.

JA · preparePolyMidi では音符ごとに準備済みの歌手を選べます。省略時は直前の選択を引き継ぎます。押さえている鍵は後続音素も元の歌手で発音します。同一フレームでは離鍵を先に処理し、指定と発音を入力順に並べます。両方の歌手に同じ歌詞行を割り当て、停止中の新しい候補で LiveRecall::restore と両方の armMidi の成功を確認します。失敗した候補は破棄してください。

ES · preparePolyMidi permite elegir un cantante preparado por nota. La selección persiste hasta el siguiente cambio. Las teclas sostenidas conservan la voz inicial. En un mismo fotograma, las liberaciones preceden a los pares de selección y ataque en orden de entrada. Asigne las mismas filas a ambas voces y compruebe LiveRecall::restore y ambos armMidi en una instancia inactiva. Descarte la instancia si falla.

ZH · preparePolyMidi 可逐音符选择已准备的歌手。省略时沿用当前选择，已按下的键在后续音素中保持原歌手。同帧先松键，再按输入顺序处理每组切换和起音。为两位歌手绑定相同歌词行，在未激活的新实例上检查 LiveRecall::restore 和两次 armMidi，失败时丢弃实例。

```cpp
chord[1].notes[0].program = 1;  // 0 = base, 1 = alternate
auto result = cast.preparePolyMidi(map, 1, chord, entries);
// Issue::program for >1 or explicit selection with prepare().
// LiveRecall::Issue::program if the requested slot is missing.
// After restore with cast.events(), armMidi(p,0) and armMidi(p,1),
// send cast.midiGates() to LiveTimeline::prime.
```

| [--synthetic-words](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) · tick | channel 1 | MIDI 65 | MIDI 67 |
|---|---|---|---|
| 0 | 0 | voice · 0 | — |
| 100 | 1 | voice · 0 | rain · 1 |
| 125 · external program change | 0 | voice · 0 | rain · 1 |
| 360 | 0 | — | rain · 1 |

### [OSTF_LIVE_KEYBOARD_V1](../../../../../../../examples/sdk/offline-singing/clap/live_formants.h) · 0.78.0

```cpp
const auto* keys = static_cast<const ostf_live_keyboard_t*>(
    p->get_extension(p, OSTF_LIVE_KEYBOARD_V1));
if (!keys || keys->range(p, 1, 65, 67) != OSTF_LIVE_OK) return false;
if (!p->activate(p, hz, 1, 8192)) return false;
```

EN · Use after preparing lyrics, both requested programs and any armMidi groups. On channel 1 the next MIDI attack selects the pitch of the entire group. Keep the original row keys for binding. Outside keys consume no lyrics. The inactive range is inclusive (36…96), (0,0) restores exact-key matching. Invalid arguments return OSTF_LIVE_ARGUMENT, active changes OSTF_LIVE_ACTIVE. Activation builds the samples and fails for an empty selected channel, recorded rows, synthesis failure or more than 1024 row/key pairs across all enabled channels and programs. Reapply the range on a fresh instance. Test hosts do not establish callback deadlines.

JA · 歌詞行、使用する歌手、必要な armMidi を準備してから設定します。上例ではチャンネル1の次の打鍵が音素群全体の音程を決めます。行の割り当てには元の音程を使います。鍵域外では歌詞を進めません。無効化中に36～96内の両端を指定し、(0,0) で音程の厳密照合に戻します。引数不正は OSTF_LIVE_ARGUMENT、有効化中は OSTF_LIVE_ACTIVE。指定チャンネルが空、録音素材を含む、合成失敗、全指定チャンネル・歌手の行数と鍵数の積の合計が1024を超える場合は有効化に失敗します。新しいインスタンスには再設定してください。処理期限は未検証です。

ES · Tras preparar letras, programas y armMidi, cada ataque elige la altura de todo el grupo. Las teclas externas no consumen letras. Use un intervalo inclusivo dentro de 36…96 o (0,0) para exigir las alturas originales. Argumentos inválidos devuelven OSTF_LIVE_ARGUMENT y cambios en activo OSTF_LIVE_ACTIVE. La activación falla si falta la línea, hay grabaciones, falla la síntesis o se superan 1024 pares de fila y tecla entre canales y programas habilitados. Repita el ajuste en cada instancia. Plazos de audio sin verificar.

ZH · 准备歌词、歌手和 armMidi 后设置。按键决定整组音素的音高，范围外不推进歌词。停用时指定36…96内的闭区间，(0,0) 恢复原音高匹配。参数无效返回 OSTF_LIVE_ARGUMENT，激活时修改返回 OSTF_LIVE_ACTIVE。指定通道为空、包含录音、合成失败或所有启用通道与歌手共超过1024个行键组合时激活失败。新实例需重新设置。未验证音频处理时限。

| [--synthetic-words](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) | prepared key | MIDI in | reference PCM key |
|---|---|---|---|
| voice | 60 | 64 → 65 | 65 |
| rain | 61 | 67 | 67 |
| か | 60 | 36 / 96 | 36 / 96 |

### [OSTF_LIVE_KEY_MAP_V1](../../../../../../../examples/sdk/offline-singing/clap/live_formants.h) · 0.79.0

```cpp
const auto* keyMap = static_cast<const ostf_live_key_map_t*>(
    p->get_extension(p, OSTF_LIVE_KEY_MAP_V1));
if (!keyMap || keyMap->enable(p, 1, true) != OSTF_LIVE_OK) return false;
if (!p->activate(p, hz, 1, 1024)) return false;
```

EN · To replay syllables in any order, prepare one row or armed MIDI group per key per program. Use the original pitch for both synthesized and recorded rows. Configure each fresh instance while inactive. A duplicate key or an empty enabled channel fails activation. An unassigned in-range key increments mismatched and leaves the lyric cursor unchanged. Manual CC22/24 is refused in this mode. Disable with enable(p,1,false) to resume sequential operation. The separate keyboard range mode cannot be combined with this option.

JA · 歌手ごとに各鍵へ1行または armMidi で準備した音素群を割り当てると、任意の順で音節を繰り返せます。合成音源も録音素材も準備した音程を使います。新しいインスタンスごとに無効化中に設定します。鍵の重複や指定チャンネルが空の場合は有効化に失敗します。音域内の未登録鍵は mismatched に計上し、歌詞の位置は進めません。手動の CC22・24 は受け付けません。enable(p,1,false) で順送りに戻せます。鍵域を指定する方式との併用はできません。

ES · Prepare por programa una fila o grupo MIDI por tecla para repetir sílabas en cualquier orden. Use la altura preparada para síntesis o grabaciones. Configure cada instancia inactiva. Una tecla duplicada o canal habilitado vacío impide la activación. Una tecla sin asignar dentro del rango incrementa mismatched sin avanzar la letra. Se rechazan CC22/24 manuales. Desactive con enable(p,1,false) para volver a la secuencia. Incompatible con el modo de intervalo.

ZH · 每个歌手的每个键可绑定一行或已准备的 MIDI 音素组，按任意顺序重复。合成和录音均按准备好的音高播放。在每个新实例停用时设置。重复键或空通道导致激活失败。音域内未分配的键增加 mismatched 计数，歌词位置不变。拒绝手动 CC22/24。用 enable(p,1,false) 恢复顺序播放。不能与键域模式同时使用。

| [Tests](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) | keys | reference |
|---|---|---|
| --phase · OSTFPCM1 | 57 → 69 → 57 | 220 Hz → 440 Hz → 220 Hz |
| --synthetic-words | (65 + 67) × 2 | voice + rain · 2 singers |

[SDK VocalKeyMap](../../../../sdk/singing-dsp/README.md) · enable on channels 1…16. Invalid channel or mode conflict → OSTF_LIVE_ARGUMENT. Active → OSTF_LIVE_ACTIVE. Original lyric order and prepared-key metadata are preserved.

### [OSTF_LIVE_KEY_CHOICES_V1](../../../../../../../examples/sdk/offline-singing/clap/live_formants.h) · 0.80.0

```cpp
const auto* map = static_cast<const ostf_live_key_map_t*>(
    p->get_extension(p, OSTF_LIVE_KEY_MAP_V1));
const auto* choices = static_cast<const ostf_live_key_choices_t*>(
    p->get_extension(p, OSTF_LIVE_KEY_CHOICES_V1));
if (!map || !choices || map->enable(p,1,true) || choices->enable(p,1,true)) return false;
```

| [MIDI · channel 1](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) | row | effect |
|---|---|---|
| B0 66 01 | 1 | next attacks |
| B0 67 00 | 128 | next attacks |
| B0 6E 01 | 1 | held + next attacks |

EN · This example reserves CC102–109 and CC110–117 only when enabled. For each family the zero-based row is 128 × (controller − family start) + value. The row supplies the key. Send selections before note-on at the same offset to affect that attack. Both singers must share group boundaries. A held change requires a sounding key and a plain single row without pending transitions, finite stop, entry, layered accent, pitch or level automation. Failure leaves the old selection intact. Read accepted and denied totals per block via articulation status. Checkpoints retain choices. Cold seek and reset select the first group for each key.

JA · この接続例を有効にしたチャンネルだけで CC102～109 は次回以降の打鍵、CC110～117 は押している鍵と次回以降の両方に適用します。行番号は0始まりで 128 ×（CC番号 − 各範囲の先頭番号）＋ 値です。鍵番号は行から取得します。同時刻の打鍵に反映するには先に指定を送ります。両歌手で音素群の区切りを揃えてください。押鍵中の変更は後続の自動発音がなく、有限長の子音、入りの補正、重ねたアクセント、ピッチ・音量曲線のない単独行に限ります。拒否時は元の選択が残ります。成功・拒否は articulation の status でブロック単位に取得します。保存地点からは選択も復元し、初期化と位置だけのシークでは各鍵の最初の音素群に戻ります。

ES · Solo al activar esta opción, CC102–109 seleccionan los próximos ataques y CC110–117 también cambian la tecla sostenida. Fila = 128 × (CC − inicio del intervalo) + valor. La fila indica la tecla. Envíe el cambio antes del ataque simultáneo. Ambos cantantes deben compartir límites de grupo. El cambio en curso requiere una tecla activa y una fila simple sin transición pendiente, consonante finita, entrada, acento superpuesto ni curvas de tono o nivel. El rechazo conserva la selección. Consulte los recuentos por bloque en articulation status. Los puntos de control guardan la selección. El reinicio y el salto en frío restauran el primer grupo por tecla.

ZH · 仅启用时使用 CC102–109 选择后续起音，CC110–117 同时修改当前按键。行号从0开始，等于128 ×（控制器编号 − 对应区间首编号）＋ 值。行决定键号。同帧时先发送选择再起音。两位歌手的组边界必须一致。按住时仅支持正在发声且无待执行切换、有限辅音、起音修正、叠加重音或音高及音量曲线的单行。拒绝后保留原选择。通过 articulation status 读取每块计数。检查点保留选择，重置或冷跳转恢复每键首组。

[SDK VocalKeyChoices](../../../../sdk/singing-dsp/README.md) · OSTF_LIVE_ARGUMENT for missing key map or invalid channel. OSTF_LIVE_ACTIVE during activation. Disabling the map clears this option. CC mapping is specific to the example. Tests use --phase and --synthetic-words.

### [OSTF_LIVE_KEY_CHOICES_V2](../../../../../../../examples/sdk/offline-singing/clap/live_formants.h) · 0.81.0

```cpp
const auto* map = static_cast<const ostf_live_key_map_t*>(
    p->get_extension(p, OSTF_LIVE_KEY_MAP_V1));
const auto* groups = static_cast<const ostf_live_key_choices_t*>(
    p->get_extension(p, OSTF_LIVE_KEY_CHOICES_V2));
if (!map || !groups || map->enable(p,1,true) || groups->enable(p,1,true)) return false;
```

EN · Use V2 in place of V1 when a held key must change syllables. CC110–117 select the new group head as in V1. The host event wins a tie with an automatic transition. The first phone inherits the sounding note. Later delays start at the change, with the original singer and attack velocity. Choosing a single row cancels pending rows. Rejected changes leave the previous group and selection intact. The head must allow held articulation, with no finite stop, entry, layered accent, pitch or level curve. V1 retains its earlier restrictions.

JA · 押鍵中に音素群を差し替える場合は V2 を選びます。V1 と同じ CC110～117 で先頭行を指定します。自動切替と同時ならホストの指定を優先します。先頭音素は発音中の音を引き継ぎ、後続の時刻は変更地点から数えます。元の歌手と打鍵時の強さを保ちます。単独行を選ぶと元の予定を取り消し、拒否時は元の選択と予定を維持します。先頭行に有限長の子音、入りの補正、重ねたアクセント、ピッチ・音量曲線がある場合は変更できません。V1 の制約は従来どおりです。

ES · Use V2 para cambiar de grupo con la tecla sostenida. CC110–117 eligen la fila inicial como en V1. A igual tiempo tiene prioridad el anfitrión. El primer fonema hereda la nota. Los retardos parten del cambio y mantienen cantante y velocidad originales. Una fila suelta cancela la secuencia pendiente. El rechazo conserva grupo y selección. La primera fila no admite consonante finita, entrada, acento superpuesto ni curvas de tono o nivel. V1 conserva sus límites.

ZH · 按住键切换音素组时选 V2。与 V1 一样用 CC110–117 指定首行。同帧时宿主事件优先。首音素延续当前音符，后续延迟从切换时刻计算，保持原歌手和起音力度。选择单行将取消后续安排。拒绝时保留原选择与安排。首行不支持有限辅音、起音修正、叠加重音或音高及音量曲线。V1 限制不变。

| [--synthetic-words](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) · frame | key 60 | source |
|---|---|---|
| 0 | a | note-on · velocity 53 |
| 32 | a | program 1 for subsequent attacks |
| 256 | o | B0 6E 02 · cancels i |
| 379 | u | +123 |
| 552 | e | +173 · velocity 53 |

[SDK VocalMidiRun](../../../../sdk/singing-dsp/README.md) · OSTF_LIVE_ARGUMENT for invalid channels or missing key map, OSTF_LIVE_ACTIVE while active. Check articulation status for accepted and denied events. Select the version again on a new instance.

### [OSTF_LIVE_KEY_CHOICES_V3](../../../../../../../examples/sdk/offline-singing/clap/live_formants.h) · 0.82.0

```cpp
const auto* map = static_cast<const ostf_live_key_map_t*>(
    p->get_extension(p, OSTF_LIVE_KEY_MAP_V1));
const auto* choices = static_cast<const ostf_live_key_choices_t*>(
    p->get_extension(p, OSTF_LIVE_KEY_CHOICES_V3));
if (!map || !choices || map->enable(p,1,true) || choices->enable(p,1,true)) return false;
```

EN · V3 adds a finite consonant as a possible first row. Prepare a synthetic or recorded stop before activation. Arm its following row as an attack after the desired number of host frames. CC110–117 restart the held lane with the original velocity. A late request after key-up is refused even under pedal. V2 still rejects a finite head. Other V2 restrictions apply. A recorded CV includes its own prefix. Use a separate vowel row for a vowel-only continuation.

JA · V3 では短い子音を先頭にできます。有効化前に合成または録音の子音を用意し、後続行はホストのフレーム数で間隔を指定して再発音に設定します。CC110～117 は元の打鍵強度で発音を開始します。離鍵後はペダル保持中も拒否します。V2 は従来どおり子音単独の先頭行を拒否します。ほかの制約は V2 と共通です。録音した子音付き母音には先頭の子音も含まれるため、母音だけを続ける場合は母音専用の行を用意します。

ES · V3 admite una consonante finita inicial grabada o sintética. Prepárela antes de activar y programe la fila siguiente como ataque con el retardo en fotogramas del anfitrión. CC110–117 reinician la voz con la velocidad original. Se rechaza el cambio después de soltar la tecla, incluso con pedal. V2 sigue rechazando este inicio. Se mantienen sus demás límites. Use una fila de vocal aislada si no desea repetir el prefijo de una grabación CV.

ZH · V3 允许以有限长度的合成或录音辅音开头。激活前准备好辅音，按宿主帧数设置延迟，后续行需重新起音。CC110–117 沿用原力度。松键后即使有踏板保持也拒绝切换。V2 仍拒绝该首行，其他限制不变。录音 CV 含原辅音前缀，若只需元音请另备元音行。

| [Tests](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) · 48 kHz | host frame | key 65 |
|---|---|---|
| note-on | 0 | CV |
| B0 6E 01 | 9600 | d / k |
| automatic attack | 12720 | a |

[SDK retriggerHeld](../../../../sdk/singing-dsp/README.md) · --generated-stops / --generated-unvoiced. Optional private CP932 bank via check_bank_note.py --stops / --unvoiced. No recordings included.

### [OSTF_LIVE_KEY_CHOICES_V4](../../../../../../../examples/sdk/offline-singing/clap/live_formants.h) · 0.83.0

```cpp
const auto* map = static_cast<const ostf_live_key_map_t*>(
    p->get_extension(p, OSTF_LIVE_KEY_MAP_V1));
const auto* choices = static_cast<const ostf_live_key_choices_t*>(
    p->get_extension(p, OSTF_LIVE_KEY_CHOICES_V4));
if (!map || !choices || map->enable(p,1,true) || choices->enable(p,1,true)) return false;
```

EN · Configure each alternative before activation using the usual entry, pitch, accent and level tables. CC110–117 on a sounding key start a new attack for a head carrying these controls. Its curves start at the change frame, including any prepared elapsed offsets. The original singer and attack velocity remain. Plain heads keep V3 behavior. Invalid controls or a released lane leave playback and selection unchanged. Check articulation status. The controls supported for each source type are unchanged.

JA · 有効化前に各候補の入り方、ピッチ、アクセント、音量を既存の設定表で準備します。押鍵中に CC110～117 でこれらを持つ先頭行に切り替えると、元の歌手と打鍵強度で発音を開始します。曲線は切替フレームを起点とし、準備済みの経過時間を反映します。設定を持たない行の動作は V3 と共通です。設定不正や離鍵で拒否されたときは再生と選択を維持します。articulation の status で確認できます。素材ごとの設定制限は変わりません。

ES · Prepare la entrada, tono, acento y nivel de cada alternativa antes de activar. CC110–117 inician un nuevo ataque para una fila con esos controles, manteniendo cantante y velocidad. Las curvas parten del cambio con los tiempos transcurridos configurados. Sin controles se conserva V3. Un rechazo por datos inválidos o tecla liberada mantiene reproducción y selección. Consulte articulation status. Se conservan los límites de cada fuente.

ZH · 激活前为候选项设置起音、音高、重音与音量。按住键时用 CC110–117 切换至带这些控制的首行，按原歌手与力度重新起音。曲线从切换帧开始并计入预设的已过时间。无控制的行沿用 V3。无效设置或松键导致拒绝时保留播放和选择。请检查 articulation status。各音源的设置限制不变。

| [--synthetic-words](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) | frame | key 60 |
|---|---|---|
| note-on | 0 | a |
| B0 6E 02 | 256 | o · −82 cents entry, pitch, accent, gain |
| continuation | 2056 | u |

[SDK retriggerExpressive](../../../../sdk/singing-dsp/README.md) · OSTF_LIVE_ARGUMENT for invalid channel or missing map. OSTF_LIVE_ACTIVE if already active. V1–V3 remain separate.

### [OSTF_LIVE_NOTE_ACCENT_V2](../../../../../../../examples/sdk/offline-singing/clap/live_formants.h) · 0.84.0

```cpp
// After the recorded rows and the stress window have been prepared.
const auto* accent = static_cast<const ostf_live_note_accent_t*>(
    p->get_extension(p, OSTF_LIVE_NOTE_ACCENT_V2));
if (!accent || !accent->set ||
    accent->set(p, 1, 0, 1, hz, 0, hz/5, .8, 71) != OSTF_LIVE_OK) return false;
```

EN · For a recorded consonant and vowel, use [LiveRecall](../../../../../../../examples/sdk/offline-singing/clap/live_recall.hpp) with Expression.layered to combine lexical stress and a note accent. The helper requires V2 for recorded rows, retains V1 for synthetic rows and returns Issue::extension if unavailable. Entry.atVowel defers the pitch approach. Pitch curve time runs from attack, but pitch changes wait for the vowel. Accent and gain use host frames from attack. Stress uses 48 kHz source frames. Elapsed accent time must be less than the end. An invalid offset returns OSTF_LIVE_TIMING. V1 rejects recorded accents with OSTF_LIVE_ARGUMENT. For held changes enable KEY_CHOICES_V4 separately.

JA · 録音した子音付き母音に語強勢と音符アクセントを重ねるには [LiveRecall](../../../../../../../examples/sdk/offline-singing/clap/live_recall.hpp) の Expression.layered を使います。録音行には V2、合成行には従来の V1 を使い、必要な拡張がなければ Issue::extension を返します。Entry.atVowel は音程の入りを母音まで遅らせます。ピッチカーブは打鍵から時間を数え、音程変更は母音から適用します。音符アクセント・音量は打鍵からのホストフレーム、語強勢は48 kHz音源フレームで指定します。アクセント経過時間が終了位置以上なら OSTF_LIVE_TIMING、V1 に録音行を渡すと OSTF_LIVE_ARGUMENT です。押鍵中の切替には別途 KEY_CHOICES_V4 を有効にします。

ES · En [LiveRecall](../../../../../../../examples/sdk/offline-singing/clap/live_recall.hpp), Expression.layered combina énfasis léxico y acento de nota. Para grabaciones requiere V2, para síntesis mantiene V1. Si falta la extensión devuelve Issue::extension. Entry.atVowel aplaza la entrada tonal hasta la vocal. La curva cuenta desde el ataque pero cambia el tono a partir de la vocal. Acento y nivel usan fotogramas del anfitrión desde el ataque. El énfasis usa fotogramas de fuente a 48 kHz. Un tiempo transcurrido igual o posterior al fin devuelve OSTF_LIVE_TIMING. V1 rechaza grabaciones con OSTF_LIVE_ARGUMENT. Active KEY_CHOICES_V4 para cambiar durante la nota.

ZH · 在 [LiveRecall](../../../../../../../examples/sdk/offline-singing/clap/live_recall.hpp) 中用 Expression.layered 叠加词重音和音符重音。录音行需要 V2，合成行沿用 V1。缺少扩展返回 Issue::extension。Entry.atVowel 将起音音高变化延至元音。音高曲线从起音计时，到元音才改变音高。音符重音和音量用起音后的宿主帧，词重音用48 kHz音源帧。已过时间达到或超过终点返回 OSTF_LIVE_TIMING。V1 拒绝录音行并返回 OSTF_LIVE_ARGUMENT。按住时切换另启用 KEY_CHOICES_V4。

| [Private CV test](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) · onset → vowel | 44.1 kHz | 48 kHz | 96 kHz |
|---|---:|---:|---:|
| d → a | 2953 | 3215 | 6430 |
| k → a | 4145 | 4512 | 9024 |

EN · Complete prefix frames before pitch changes in these two fixtures. JA · 今回の2素材で音程変化前に含まれる完全なフレーム数です。 ES · Fotogramas completos antes del cambio tonal en estas dos muestras. ZH · 两个样本在音高变化前的完整帧数。

[CP932 bank test](../../../../../../../examples/sdk/offline-singing/clap/check_bank_note.py) · --stops / --unvoiced · no recordings included.

### [OSTF_LIVE_SUSTAIN_V1](../../../../../../../examples/sdk/offline-singing/clap/live_formants.h) · 0.85.0

```cpp
// One recorded row, assigned before LiveRecall::restore.
using Recall = ostf_example::LiveRecall;
row.delivery = {{Recall::Spectrum::tracking, false, 48000}};
// Equivalent after binding the recorded row on an inactive candidate.
auto* api = static_cast<const ostf_live_sustain_t*>(
    p->get_extension(p, OSTF_LIVE_SUSTAIN_V1));
if (!api || api->set(p, 1, 0, 0, 3, 48000) != OSTF_LIVE_OK) return false;
```

EN · [Delivery::gate48](../../../../../../../examples/sdk/offline-singing/clap/live_recall.hpp) stretches the first spectral vowel pass. Pass the duration from attack in 48 kHz frames, including pickup. Schedule note-off separately. Recompute after tempo edits. A zero or short duration preserves native timing. Use modes 1 direct, 2 cached or 3 tracking. Raw playback and isolated stops are excluded. The table shows the amplitude of the 220 Hz component in the rising test tone, measured over 100 ms.

JA · [Delivery::gate48](../../../../../../../examples/sdk/offline-singing/clap/live_recall.hpp) はスペクトル再生で母音の最初の再生区間を伸ばします。先行子音を含む打鍵からの長さを48 kHz換算のフレーム数で指定し、離鍵は別に送ります。テンポ編集時は再計算します。0または短い指定では元の速さを保ちます。1は直接合成、2はキャッシュ、3はピッチ追従です。PCMの直接再生と単独子音は対象外です。表は徐々に強くなる試験音について100ミリ秒間の220 Hz成分の振幅を測定した結果です。

ES · [Delivery::gate48](../../../../../../../examples/sdk/offline-singing/clap/live_recall.hpp) prolonga la primera pasada de la vocal espectral. Indique la duración desde el ataque, incluida la consonante, en fotogramas a 48 kHz. Envíe aparte la liberación y recalcule al editar el tempo. Cero o valores cortos conservan la velocidad original. Modos 1 directo, 2 caché, 3 seguimiento. No se aplica a PCM directo ni consonantes aisladas. La tabla mide la amplitud a 220 Hz durante 100 ms en un tono creciente.

ZH · [Delivery::gate48](../../../../../../../examples/sdk/offline-singing/clap/live_recall.hpp) 延长频谱元音首次播放。按48 kHz帧数指定从起音起含辅音的总时长。松键另发，编辑速度后重新计算。0或短时长保持原速。模式1直接合成，2缓存，3跟踪。不支持原始 PCM 或独立辅音。下表为渐强测试音在100毫秒窗口内的220 Hz分量振幅。

| [--spectrum](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) · 44.1 / 48 / 96 kHz | gate48 | 220 Hz |
|---|---:|---:|
| 300–400 ms | 0 | 0.216803 |
| 300–400 ms | 48000 | 0.152205 |
| 800–900 ms | 48000 | 0.233144 |

[SDK VowelSpectrum](../../../../sdk/singing-dsp/README.md) · OSTF_LIVE_ACTIVE while active, OSTF_LIVE_ARGUMENT for invalid mode or unsupported source, OSTF_LIVE_MISSING for absent row, OSTF_RECORDING_PACKET for invalid analysis input. LiveRecall returns Issue::source for a nonzero duration without spectral rendering and Issue::extension for a missing extension.

### [LiveRecall::restoreTimed](../../../../../../../examples/sdk/offline-singing/clap/live_recall.hpp) · 0.86.0

```cpp
// Inactive candidate, pinned recorded slot with one row. See --spectrum.
using Map = ostf_example::LiveTempo;
using Recall = ostf_example::LiveRecall;
Map clock;
if (clock.prepare(48000,480,{{0,120},{480,80}}) != Map::Result::ok) return false;
parts[0][0].delivery={{Recall::Spectrum::tracking,false,0}};
const std::vector<Map::Event> score{{0,0x90,57,127},{960,0x80,57,0}};
std::vector<Map::Event> prepared;
const auto result = Recall::restoreTimed(p,&config,parts,score,clock,prepared);
if (result.issue != Recall::Issue::ok) return false;
// Activate, start processing and call clock.prime on prepared with the same clock.
```

| [--spectrum](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) · 480 PPQ · 120 → 80 BPM @ 480 | start @ 48 kHz | end @ 48 kHz | sustain48 |
|---|---:|---:|---:|
| 0 → 960 | −2400 | 60000 | 62400 |
| 0 → 480 · linked | −2400 | 21600 | 24000 |
| 480 → 960 | 21600 | 60000 | 38400 |

EN · On an inactive worker, derive the first spectral pass for selected recorded rows with zero gate48. Subtract resolved pickups at both ends on the 48 kHz clock. Explicit lengths win. Ordinary restore keeps native speed for zero. Missing ends or invalid timing give Issue::timing. Discard the failed candidate, the output vector stays intact. After stale or a voice change, rebuild from the original score. Live keys without a known duration use restore.

日本語 · 停止中の候補をワーカーで準備します。選択した録音行で gate48 がゼロなら、48 kHz換算の両端からそれぞれ先行分を引き、最初のスペクトル再生に使う長さを決めます。手動指定を優先し、長さが未定の鍵盤演奏は従来の restore で原速を保ちます。終端欠落や時刻不正は Issue::timing。出力配列は維持され、失敗した候補は破棄します。stale や歌手変更時には元スコアから再準備します。

ES · En un hilo de preparación con el candidato inactivo, gate48 cero ajusta la primera pasada espectral de cada grabación elegida. Reste los anticipos de ambos extremos a 48 kHz. Prevalece el valor explícito. Use restore a velocidad original para teclas sin duración conocida. Un final ausente o tiempo inválido da Issue::timing. Descarte el candidato fallido, se conserva el vector. Tras stale o cambio de cantante, prepare desde la partitura original.

中文 · 候选实例未激活时在工作线程准备。选中录音的 gate48 为零时，在 48 kHz 时钟上分别扣除两端的提前量，确定首次频谱播放时长。显式值优先。时长未知的键盘演奏使用原速 restore。缺少结束或时间无效返回 Issue::timing，保留输出数组，丢弃失败的候选实例。遇到 stale 或更换歌手后，从原始歌曲重新准备。

### [OSTF_LIVE_HOLD_V1](../../../../../../../examples/sdk/offline-singing/clap/live_formants.h) · 0.87.0

```cpp
// Worker, inactive recorded slot, one row, mode 3.
using Recall = ostf_example::LiveRecall;
parts[0][0].delivery={{Recall::Spectrum::tracking,false,0,11040}};
// Or call the negotiated extension directly.
const auto* api = static_cast<const ostf_live_hold_t*>(p->get_extension(p,OSTF_LIVE_HOLD_V1));
if (!api || !api->set || api->set(p,1,0,0,3,11040)!=OSTF_LIVE_OK) return false;
```

EN · [LiveRecall::Delivery](../../../../../../../examples/sdk/offline-singing/clap/live_recall.hpp) now accepts half48 for open keyboard notes. Use a spectral recording with gate48 zero. restoreTimed skips duration binding for these rows. Zero keeps the previous behavior. Supply a separate release. The parameter participates in resource identity.

日本語 · 鍵盤用の録音スペクトル行に half48 を追加しました。gate48 は0にします。restoreTimed でもこの行の長さを自動計算しません。half48 が0なら従来の動作です。離鍵は別に送り、設定値は音源の同一性判定に含めます。

ES · half48 permite sostener una grabación espectral con gate48 cero hasta soltar la tecla. restoreTimed omite el cálculo de duración en esa fila. Cero conserva el uso anterior. Envíe la liberación aparte. El valor identifica el recurso.

中文 · 录音频谱行可设置 half48 用于键盘长按，此时 gate48 为0。restoreTimed 跳过该行的时长计算。half48 为0时保留原行为。松键单独发送。参数计入资源标识。

[SDK Hold](../../../../sdk/singing-dsp/README.md) · mode 1/2/3 · half48 ≥ 480 · OSTF_LIVE_ARGUMENT for invalid mode, interval or source · OSTF_LIVE_ACTIVE while active · OSTF_LIVE_MISSING for missing row · OSTF_RECORDING_PACKET for unusable spectrum · Issue::source for conflicting lengths · Issue::extension for missing extension.

| [--spectrum](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) · 44.1 / 48 / 96 kHz · half48 = 11040 | 300–400 ms | 900–1000 ms |
|---|---:|---:|
| 220 Hz | 0.190203 | 0.226132 |

### [OSTF_LIVE_OPENING_V1](../../../../../../../examples/sdk/offline-singing/clap/live_formants.h) · 0.88.0

```cpp
// Inactive recorded row with vowel = pre = 2400.
using R = ostf_example::LiveRecall;
parts[0][0].delivery={{R::Spectrum::tracking,false,0,0,9600}};
auto result=R::restoreTimed(p,&config,parts,score,clock,prepared);
if (result.issue!=R::Issue::ok) return false;
```

EN · The optional fifth Delivery field stable48 marks a reliable vowel in the packet. Leave zero for previous behavior. Keep pre for score alignment. restoreTimed derives gate48 when gate48 and half48 are zero. Ordinary restore then keeps native speed. Both marker and arrival participate in resource identity.

日本語 · Delivery の第5項目 stable48 に録音内の安定母音位置を指定します。0なら従来どおりです。スコアとの整列には pre を使います。gate48 と half48 がともに0なら restoreTimed では長さを計算し、通常の restore では原速を保ちます。録音内の位置と到達時刻は音源の同一性判定に含めます。

ES · El quinto campo stable48 marca la vocal estable en la grabación. Cero conserva el uso anterior. pre mantiene la alineación. Con gate48 y half48 a cero, restoreTimed calcula la duración y restore conserva la velocidad original. El marcador y el tiempo de llegada identifican el recurso.

中文 · 第五项 stable48 标记录音中的稳定元音，0沿用旧行为。pre 仍用于对齐。gate48 和 half48 均为0时，restoreTimed 计算时长，restore 保持原速。录音位置和到达时刻计入资源标识。

[SDK Opening](../../../../sdk/singing-dsp/README.md) · [LiveRecall](../../../../../../../examples/sdk/offline-singing/clap/live_recall.hpp) · set(plugin, channel, program, row, mode, stable48, gate48, half48) · modes 1/2/3. OSTF_LIVE_ARGUMENT for zero marker or conflicting modes, OSTF_LIVE_ACTIVE while active, OSTF_LIVE_MISSING for absent rows, OSTF_RECORDING_PACKET for invalid bounds. Issue::extension for missing support, Issue::preparation with detail for rejected analysis. Discard failed candidates.

| [--spectrum](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) · 44.1 / 48 / 96 kHz · 100 ms · 220 Hz | stable48 | amplitude |
|---|---:|---:|
| native | 0 | 0.121696 |
| Opening | 9600 | 0.149281 |

### [OSTF_LIVE_OPENING_V2](../../../../../../../examples/sdk/offline-singing/clap/live_formants.h) · 0.89.0

```cpp
// Inactive worker, recorded row, host-supplied markers at 48 kHz.
using R = ostf_example::LiveRecall;
parts[0][0].delivery={{R::Spectrum::tracking,false,0,0,9600,14400}};
auto result=R::restoreTimed(p,&config,parts,score,clock,prepared);
if (result.issue!=R::Issue::ok) return false;
```

EN · The sixth [Delivery](../../../../../../../examples/sdk/offline-singing/clap/live_recall.hpp) field last48 pins the envelope endpoint independently of the loop. Supply both markers. Zero preserves V1. restoreTimed retains the endpoint across tempo binding. Resource identity includes last48. A host must provide the markers.

日本語 · Delivery の第6項目 last48 はループと独立した母音の終端です。開始位置と終端はホストが指定します。0ならV1の動作を保ちます。restoreTimed のテンポ換算後も終端は維持され、音源の同一性判定に含まれます。

ES · El sexto campo last48 fija el final de la vocal independientemente del bucle. El anfitrión proporciona ambos marcadores. Cero conserva V1. restoreTimed mantiene el final al aplicar el tempo. last48 identifica el recurso.

中文 · 第六项 last48 指定独立于循环的元音终点。两端均由宿主提供。0保持V1行为。restoreTimed 按速度计算时保留终点，last48 计入资源标识。

[SDK](../../../../sdk/singing-dsp/README.md) · set(plugin, channel, program, row, mode, stable48, gate48, half48, last48). V2 requires last48 > stable48. OSTF_LIVE_ARGUMENT for reversed markers, OSTF_RECORDING_PACKET for bounds outside the packet, OSTF_LIVE_ACTIVE while active, OSTF_LIVE_MISSING for an absent row. Issue::extension if V2 is unavailable. [Tests](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) · --spectrum.

| --spectrum / 220 Hz / 44.1, 48, 96 kHz | 500-600 ms | 900-1000 ms |
|---|---:|---:|
| last48 = 14400 | 0.197754 | 0.197754 |
| last48 = 25920 | | 0.289148 |

### [LiveRecall::fitPickup](../../../../../../../examples/sdk/offline-singing/clap/live_recall.hpp) · 0.90.0

```cpp
using R = ostf_example::LiveRecall;
auto candidate = parts;
auto& slot = candidate[0][0];
// 48 kHz, row 0, first = 480, budget = 960, compression allowed.
if (R::fitPickup(slot,0,480,960,true)!=R::Issue::ok) return false;
// Attach host automation here.
auto status=R::restoreTimed(p,&config,candidate,score,clock,prepared);
if (status.issue!=R::Issue::ok) return false;
```

EN · Prepare a fresh copy of a recorded slot before adding attack-relative controls, stops or fricatives. The slot owns fitted packets. Score pickup, voiced onset, stable markers, gate and suffix stress move together. Reapply from the original if the budget changes. Compression defaults to off.

日本語 · 録音スロットのコピーに対し、打鍵基準の制御、破裂音、摩擦音を設定する前に呼びます。加工後の録音はスロットが保持します。先行時間、有声化開始、安定母音の両端、離鍵、基準位置以降の強勢を一緒に移します。時間を変える際は元の録音から作り直します。子音の短縮は既定で無効です。

ES · Prepare una copia de la pista grabada antes de añadir controles relativos al ataque, oclusivas o fricativas. La copia conserva el audio adaptado y desplaza el anclaje, el inicio sonoro, los extremos estables, la liberación y el acento posterior. Vuelva al original para cambiar el margen. La compresión requiere permiso.

中文 · 在添加起音控制、塞音或擦音前处理录音槽的副本。槽持有调整后的录音，并同步移动提前量、发声起点、稳定区间、松键和对齐点后的重音。调整时从原始录音重新准备。默认不压缩。

[BankNote::fitPickup](../../../../sdk/singing-dsp/README.md) · Issue::source for inconsistent row bindings or a repeated fit, Issue::timing for insufficient budget, incompatible overlap, misplaced controls or rejected packet. Failure leaves the slot unchanged. [Tests](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) · --spectrum.

| --spectrum / 2400 to 960 / 220 Hz | 44.1 kHz | 48 kHz | 96 kHz |
|---|---:|---:|---:|
| relative RMS error / 20 ms to 1 s | 0 | 0 | 0 |
| --stops / d / saved host frames | 22 | 24 | 48 |
| --unvoiced / k / saved host frames | 154 | 168 | 336 |

### [LiveRecall::fitPhrase](../../../../../../../examples/sdk/offline-singing/clap/live_recall.hpp) · 0.91.0

```cpp
using R = ostf_example::LiveRecall;
auto candidate = parts;
std::vector<R::PickupRule> rules{{0,2040,false},{0,1200,true},{0,1200,true}};
auto result=R::fitPhrase(candidate,1,score,tempo,rules);
if (result.issue!=R::Issue::ok) return false;
// Attach expression after fitting.
return R::restoreTimed(p,&config,candidate,score,tempo,prepared).issue==R::Issue::ok;
```

EN · Worker, one recorded monophonic channel at a time. Provide first48, minimum48 and optional compression permission per row. Use the original MIDI score with explicit linked releases and the current tempo. Supports note on/off and program changes on that channel. Other channels are ignored. Keep original parts and replan on tempo, program or score changes. Failure leaves both slots unchanged.

日本語 · ワーカーで録音の単音声部をチャンネルごとに処理します。行ごとに発音開始位置、最短発声時間、短縮の許可を渡します。連結する離鍵を明示した元のMIDIと現在のテンポを使います。対象チャンネルは打鍵、離鍵、プログラム変更に対応し、他のチャンネルには触れません。テンポ、歌手、スコア変更時は原本から再計算します。失敗時は両スロットを保持します。

ES · En un hilo auxiliar prepare un canal monofónico grabado con inicio, mínimo sonoro y permiso de compresión por fila. Use el MIDI original con enlaces explícitos y el tempo actual. Se admiten notas y cambios de programa. Se ignoran otros canales. Repita desde el original si cambia el tempo, cantante o partitura. Los fallos conservan ambas ranuras.

中文 · 工作线程每次处理一个录音单音通道，每行提供发音起点、最短发声时长及压缩许可。用明确标注连音的原始 MIDI 和当前速度。支持按键、松键及音色切换，忽略其他通道。速度、歌手或歌曲变化时从原始数据重算。失败时两个槽均不变。

[SDK](../../../../sdk/singing-dsp/README.md) · 1–16 channels, ≤4096 events and ≤1024 rows per call. Issue::midi for unsupported controls, Issue::lyric for invalid note pairs, Issue::timing for impossible spans or rejected shortening (detail = budget for a fit failure). Apply fitPickup restrictions before attaching automation. Use restoreTimed and prime to validate the full plan.

| [--spectrum](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) · PPQ 480 | 120 BPM | 120 → 80 BPM @ tick 24 |
|---|---:|---:|
| linked @ 48 · frames / 48 kHz | 360 | 960 |
| off 96 → on 108 | 600 | 900 |

### [LiveRecall::fitEnsemble](../../../../../../../examples/sdk/offline-singing/clap/live_recall.hpp) · 0.92.0

```cpp
using R = ostf_example::LiveRecall;
using M = ostf_example::LiveTempo;
M tempo(M::Order::perChannel);
if (tempo.prepare(48000,480,{{0,120},{24,80}})!=M::Result::ok) return false;
auto candidate=parts;
auto events=score;
R::EnsembleRules rules{};
rules[0][0]={{0,2040,false},{0,1200,false},{0,1200,false}};
rules[0][1]={{0,2040,false},{0,1200,true},{0,1200,true}};
rules[1][0]={{0,1800,false},{0,1200,true},{0,1200,true}};
auto fit=R::fitEnsemble(candidate,events,tempo,rules);
if (fit.issue!=R::Issue::ok) return false;
// Attach controls to the prepared rows, then bind the paired events.
return R::restoreTimed(p,&config,candidate,events,tempo,prepared).issue==R::Issue::ok;
```

EN · Prepare recorded monophonic lanes together on a worker. Supply one PickupRule per lyric in each populated channel and program slot. The slot selected at note-on supplies the markers and compression permission. Each linked release moves immediately before its target note, preserving within-channel order. Both arrays change only on success. Keep the original score and parts to rebuild after edits. Bind the paired events with the same per-channel clock. Single-channel fitPhrase remains available.

日本語 · ワーカーで複数の録音単音声部をまとめて準備します。各チャンネルの使用する歌手スロットごとに、歌詞の行数と同数の PickupRule を渡します。打鍵時に選ばれた歌手の位置と短縮許可を使います。声部内の順序を保ちながら、連結離鍵を対象の打鍵の直前に移します。全声部が成功した場合だけ音源とイベント列を更新します。編集後は原本から再準備し、組み合わせたイベントを同じ声部別テンポ設定で渡します。単一声部には従来の fitPhrase も使えます。

ES · Prepare varias voces monofónicas grabadas en un hilo auxiliar. Aporte una PickupRule por fila de cada programa de cada canal. Se aplican las marcas y permisos del cantante seleccionado al pulsar. Cada liberación enlazada se sitúa justo antes de su ataque, sin alterar el orden del canal. Ambas entradas cambian solo si todo tiene éxito. Conserve los originales para futuras ediciones. Use el mismo reloj por canal para los eventos resultantes. Se mantiene fitPhrase.

中文 · 工作线程同时准备多个录音单音声部。每个通道的各歌手槽逐行提供 PickupRule，采用按键时所选歌手的标记及压缩许可。连音松键移到对应按键前，通道内顺序不变。全部成功后才更新录音和事件。保留原始输入以便编辑后重新准备，配对事件使用相同的分通道时钟。单声部仍可使用 fitPhrase。

[--spectrum](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) · up to 16 channels × 2 slots, ≤1024 score rows in total, ≤4096 events. Note on/off and program 0/1 only. Issue::timing for a global clock or insufficient room, Issue::source for inconsistent rule counts, Issue::lyric for a missing pair, Issue::program for an unavailable singer. Result.channel is one-based, program and row are zero-based. A successful fit still requires resource validation in restoreTimed.

| PPQ 480 · 120 → 80 BPM @ 24 | program @ 40 | linked @ 48 · 48 kHz | off 96 → on 108 |
|---|---:|---:|---:|
| Ch 1 | 0 → 1 | 600 | 900 |
| Ch 2 | 0 | 1200 | 900 |

### [LiveRecall::fitEnsemble](../../../../../../../examples/sdk/offline-singing/clap/live_recall.hpp) · MIDI · 0.93.0

```cpp
// Original score order, one voice, a linked release and a bend.
using R = ostf_example::LiveRecall;
using M = ostf_example::LiveTempo;
M clock(M::Order::perChannel);
if (clock.prepare(48000,480,{{0,120},{24,80}})!=M::Result::ok) return false;
std::vector<M::Event> events{{0,0x90,57,110},{44,0xe0,0,100},
                             {48,0x80,57,0},{48,0x90,57,100},{96,0x80,57,0}};
events[2].pickupChannel=1;
events[2].pickupKey=57;
R::EnsembleRules rules{};
rules[0][0]={{0,2040,false},{0,1200,true}};
auto candidate=parts;
auto fit=R::fitEnsemble(candidate,events,clock,rules);
if (fit.issue!=R::Issue::ok) return false;
return R::restoreTimed(p,&config,candidate,events,clock,prepared).issue==R::Issue::ok;
```

EN · Use fitEnsemble even for a single lane with MIDI controls. Supply original ticks in nondecreasing order on each channel. Pitch bend, CC11 expression, CC23 gesture depth and CC64 sustain stay at their own ticks. For inputs with controls the output is ordered by actual host frame, so ticks can decrease. A linked release travels with its attack as one group at the attack's input position. Ties retain group order. Do not sort the result by tick. Rebuild from the original on clock or singer changes. Pedal changes playback release, the score gate still ends at key-up.

日本語 · MIDI制御を含む場合は1声部でも fitEnsemble を使い、各チャンネル内で元の時刻順に渡します。ピッチベンド、音量表現 CC11、表情の深さ CC23、ペダル CC64 の時刻は維持します。制御を含む出力は実際の再生フレーム順なので、ティック順に並べ直さずに渡してください。連結離鍵は打鍵と一組にして打鍵の入力位置で扱い、同一フレームでは組の順序を保ちます。テンポや歌手の変更時は原本から再準備します。ペダルで音が伸びてもスコア上の長さは離鍵までです。

ES · Use fitEnsemble incluso para un solo canal con controles, con pulsos originales en orden por canal. La rueda de tono, expresión CC11, profundidad CC23 y pedal CC64 conservan su instante. La salida con controles sigue el orden de reproducción. No vuelva a ordenarla por pulsos. La liberación enlazada viaja con su ataque en la posición de entrada del ataque. Los empates mantienen el orden de los grupos. Repita desde el original tras cambios de tempo o cantante. El pedal prolonga el sonido sin cambiar la duración escrita.

中文 · 带控制事件时单声部也使用 fitEnsemble，各通道按原始时间顺序输入。弯音、表情 CC11、表情深度 CC23 和延音踏板 CC64 保留原时刻。含控制的输出按实际播放帧排序，不要再按节拍位置排序。连音松键与按键组成一组，以按键的输入位置为准，同帧保持组顺序。速度或歌手变化后从原始输入重新准备。踏板延长声音，歌曲时长仍按松键计算。

[--spectrum](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) · Issue::midi for invalid data bytes or unsupported controls. Issue::timing for decreasing input ticks, displaced controls or invalid clock mapping. No additional CLAP extension. fitPhrase remains note/program only.

### [LiveRecall::fitPhrase and fitEnsemble](../../../../../../../examples/sdk/offline-singing/clap/live_recall.hpp) · CC20 / CC21 · 0.94.0

```cpp
// At PPQ 480, 120 BPM changing to 80 at tick 24.
// Insert before the program change at tick 40 and the vowel at 48.
using M = ostf_example::LiveTempo;
M::Event air{24,0xb0,20,102,0,44};
air.finishBreath=true;
air.capBreathAtPickup=true;
events.insert(events.begin()+2,air);
candidate[0][0].inhale={packet.data(),uint32_t(packet.size())};
auto fit=ostf_example::LiveRecall::fitEnsemble(candidate,events,clock,rules);
if (fit.issue!=ostf_example::LiveRecall::Issue::ok) return false;
```

EN · Supply 48 kHz OSTFPCM1 for the singer active at breath start. Positive CC20 (inhale) or CC21 (exhale) requires breathEnd. A fixed end reserves space before the following pickup. Set capBreathAtPickup to allow an earlier end at that channel's actual consonant. Allow a breath to continue through a program change only with finishBreath. Zero velocity stops the air voice. No breath is inferred from a rest. Rebuild from original inputs before restoreTimed.

日本語 · ブレス開始時の歌手に48 kHzの OSTFPCM1 を指定します。吸気 CC20 と呼気 CC21 の値が正なら終了ティック breathEnd が必要です。通常はブレス終了まで次の子音を待たせます。capBreathAtPickup を指定すると同じ声部の子音に合わせて終了を早めます。歌手交代をまたいで続ける場合は finishBreath を指定します。値0はブレスの停止です。休符だけからブレスを生成しません。restoreTimed の前に原本から再計算します。

ES · Aporte OSTFPCM1 a 48 kHz para el cantante activo al inicio. CC20 positivo (inhalación) o CC21 positivo (exhalación) requiere breathEnd. Se reserva el final antes de la próxima consonante. capBreathAtPickup permite terminar antes al comenzar la consonante del mismo canal. finishBreath permite cruzar el cambio de cantante. Cero detiene el aire. El silencio no genera respiración. Repita desde el original antes de restoreTimed.

中文 · 为呼吸开始时的歌手提供48 kHz OSTFPCM1。正值吸气 CC20 或呼气 CC21 必须指定 breathEnd。固定终点时下一个辅音需等待。capBreathAtPickup 允许在同声部辅音开始时提前结束。finishBreath 允许跨越歌手切换。零值停止呼吸，不从休止自动生成呼吸。在 restoreTimed 前从原始数据重新计算。

[LiveTempo](../../../../../../../examples/sdk/offline-singing/clap/live_tempo.hpp) · Issue::breath with detail invalidBreath, missingBreath, lengthMismatch, breathConflict, breathTooShort or packetTooShort. Allow more than the 3 ms release ramp. The 4096 event limit includes generated stops. No new CLAP ABI.

| [--spectrum](../../../../../../../examples/sdk/offline-singing/clap/check_live_formants.cpp) / CC20 & CC21 / pickup at 48 kHz | 44.1 kHz | 48 kHz | 96 kHz |
|---|---:|---:|---:|
| fixed @ 44 | 299 | 300 | 300 |
| capped @ 40 | 600 | 600 | 600 |
