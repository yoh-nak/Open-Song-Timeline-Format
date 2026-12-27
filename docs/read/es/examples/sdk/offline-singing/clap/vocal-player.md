# Prepared vocal PCM · MIDI 1.0

[![English](../../../../../../images/nav/lang-en.svg)](../../../../../en/examples/sdk/offline-singing/clap/vocal-player.md) [![日本語](../../../../../../images/nav/lang-ja.svg)](../../../../../ja/examples/sdk/offline-singing/clap/vocal-player.md) [![Español](../../../../../../images/nav/lang-es.svg)](vocal-player.md) [![简体中文](../../../../../../images/nav/lang-zh.svg)](../../../../../zh/examples/sdk/offline-singing/clap/vocal-player.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../../examples/sdk/offline-singing/clap/vocal-player.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [C++17](../../../../../../../examples/sdk/offline-singing/clap/vocal_player.hpp) · [Test](../../../../../../../examples/sdk/offline-singing/clap/check_vocal_player.cpp) · [Worker](worker-input.md)

Machine-assisted translations · 機械翻訳支援あり · Traducción asistida · 机器辅助翻译

~~~powershell
$src = "examples/sdk/offline-singing"
python -I -B -X utf8 "$src/clap/render_voice.py" --score "$src/duet.ostf" --voice=voice.lead --singer=extended --output lead.ostfpcm
clang++ -std=c++17 -O2 -static -Wall -Wextra -Werror "$src/clap/check_vocal_player.cpp" -o check.exe
.\check.exe lead.ostfpcm hold.wav
~~~

~~~cpp
using namespace ostf_example;
// Prepare once. Keep the backing bytes immutable and alive until reset.
VocalPlayer player;
auto syllable = VocalSample::prepare(bytes.data(), bytes.size(), 69, true);
if (!syllable.pcm || !player.reset(48000)) return;
// One callback, sample offsets from the start of this block.
float output[512]{};
VocalEvent batch[2]{};
if (vocalMidi(batch[0], 17, 0x90, 69, 111, syllable) &&
    vocalMidi(batch[1], 445, 0xe0, 127, 127))
    player.process(output, 512, batch, 2);
~~~

~~~text
OSTFPCM1 → VocalSample::prepare → immutable PCM
MIDI     → vocalMidi           → VocalEvent[] → VocalPlayer::process → mono float
                                          offset 17        445
                                                 attack → bend
~~~

| Message | Action |
|---|---|
| 8n / 9n velocity 0 | matching note off |
| 9n | on, velocity / 127 |
| Bn 64 | sustain pedal, down at 64 or higher |
| Bn 11 | expression, 3 ms ramp |
| Bn 120 / 123, value 0 | immediate silence / release |
| En | bend ±2 semitones by default, range 0…24 |
| VocalAction::noteLevel | channel + original key + noteId ≥ 0, linear 0..1, 3 ms ramp · [BankGate](formant-instrument.md) |
| VocalAction::air | explicit prepared PCM, suppressed for includesAir |

~~~cpp
// Worker thread, duet.ostf / voice.lead / extended only
auto held = syllable.sustain(16000, 34000, 480, 240);
if (!held.pcm) return;
VocalEvent on{};
if (!vocalMidi(on, 0, 0x90, 69, 127, held)) return;
~~~

~~~text
48 kHz relative source frames
0              16138              33520     34000         39480
|--- attack ----|--- vowel --------| blend ---|--- ending ---|
                  16618 ←───────────────────┘
~~~

[vocal-sustain/1](../../../../../../../examples/sdk/offline-singing/clap/render_voice.py) · [checked_sustain](../../../../../../../examples/sdk/offline-singing/clap/check_sustain_worker.py)

~~~powershell
python -B "$src/clap/check_sustain_worker.py" .\check.exe
~~~

~~~cpp
// Worker only. Use verified metadata and keep the matching packet alive.
auto source = VocalSample::prepare(bytes.data(), bytes.size(), root, includesAir);
auto automatic = source.sustainVowel(startFrame, endFrame);
if (!automatic.pcm) return; // no usable overlap
~~~

~~~text
duet.ostf / voice.lead      48 kHz
packet origin                21000
IPA a                       [24000,60000)
extended loop               [36329,54000)
compact-wide loop           [36434,54000)
~~~

~~~text
duet.ostf + breathEvents / 48 kHz absolute frames
6000          18000  21000  24000      60000    72000     84000
|-- inhale -----|     |-- s --|-- a -----|        |-- exhale --|
origin                voiceStartFrame
elapsed = 0           elapsed = 15000
~~~

~~~cpp
// checked_attack on the control thread supplies attackOffset in source frames.
VocalEvent event{};
if (vocalMidi(event, 0, 0x90, root, 127, automatic)) {
    event.elapsed = immediate ? attackOffset : 0;
    player.process(output, 512, &event, 1);
}
~~~

~~~cpp
// One 512-frame block, one lane. The host assigns a fresh ID per attack.
VocalEvent repeated[] = {
    {0,   1, VocalAction::on,  69, 1, automatic, 0, 10},
    {257, 1, VocalAction::on,  69, 1, automatic, 0, 11},
    {257, 1, VocalAction::off, 69, 0, {},        0, 10}, // stale
    {500, 1, VocalAction::off, 69, 0, {},        0, 11}
};
player.process(output, 512, repeated, 4);
~~~

~~~cpp
// Both prepared samples must outlive playback, including the overlap.
VocalEvent change[] = {
    {0,   1, VocalAction::on,  69, 1, sa, 48000, 10},
    {400, 1, VocalAction::on,  69, 1, se, 0, 11, true},
    {401, 1, VocalAction::off, 69, 0, {}, 0, 10}
};
player.process(output, 512, change, 3);
~~~

~~~text
48 kHz / checkJoin / output frames
48037         48181                           51037
/a/ + /s/     /s/                             /e/
|-- 144 ------|-------------- 2856 ------------|
~~~

~~~cpp
// After reset(48000), before partitioning. se is the verified sample at key 69.
VocalEvent next{0,1,VocalAction::on,81,1,se,0,11,true};
std::uint64_t attack = 0;
if (!player.planAttack(attack,next,24000,48037,0.f)) return;
// Enqueue at attack. In the containing block set next.offset = attack - blockStart.
~~~

~~~text
source 48 kHz    origin 21000    /s/ 3000 frames    /e/ 24000
host   48 kHz    MIDI 57     42037  ----------------> 48037
                 MIDI 69     45037          --------> 48037
                 MIDI 81     46537              ----> 48037
~~~

~~~cpp
// 48 kHz output. Schedule the same bends on channel 1 in process().
VocalEvent seOn{0,1,VocalAction::on,72,1,se,0,11,true};
VocalBendPoint bends[]={{46537,-2},{47287,1},{48037,-1}};
std::uint64_t scheduled=0;
if (!player.planBentAttack(scheduled,seOn,24000,48037,.5f,bends,3)) return;
// 45507 (+0.5) -> 46537 (-2) -> 47287 (+1) -> 48037 (vowel, -1)
~~~

[VocalPhrase](../../../../../../../examples/sdk/offline-singing/clap/vocal_phrase.hpp) · [checkPhrase](../../../../../../../examples/sdk/offline-singing/clap/check_vocal_player.cpp)

~~~cpp
// 48 kHz. sa and se are verified, sustained VocalSamples kept alive by the host.
VocalSyllable notes[] = {
    {{0,1,VocalAction::on,69,1,sa,0,10},24000,24000,60000},
    {{0,1,VocalAction::on,72,1,se,0,11},24000,60000,108000},
    {{0,1,VocalAction::on,69,1,sa,0,12},24000,156000,180000}
};
VocalBendPoint changes[]={{0,1},{24000,0},{59250,-2},{60000,0}};
VocalPhrase phrase;
if (!phrase.prepare(48000,notes,3,changes,4) || !phrase.seek(59500)) return;
float block[257]{};
if (!phrase.render(block,257)) return; // frame() now 59757
~~~

~~~text
PPQ 960     960     1440     1920     2880        3840
BPM         120  -> 60
48 kHz      24000   36000    60000    108000      156000
             sa  --------->   se ----> tail ... /s/ a
~~~

~~~cpp
// 48 kHz duet.ostf. Verify the lower packet's 3000 leading zero frames first.
VocalSyllable high{{0,1,VocalAction::on,69,1,sa,0,7},24000,24000,60000};
VocalSyllable low{{0,1,VocalAction::on,57,1,vowel,3000,7},24000,24000,60000};
VocalPart lanes[]={{&high,1},{&low,1}};
VocalEnsemble voices;
if (!voices.prepare(48000,lanes,2) || !voices.seek(23900)) return;
float stems[512]{};
if (!voices.render(stems,512,256,256)) return;
// stems[0..255] lead, stems[256..511] lower
~~~

~~~text
48 kHz source     21000           24000               60000
voice.lead        | s ------------| a ----------------| off
voice.lower       | zero padding  | a ----------------| off
output frame                          44100 Hz   48000 Hz   96000 Hz
lead before lower (checkEnsemble)         2756       3000       6000
~~~

[Recording](../../../../../../../examples/sdk/offline-singing/clap/recorded_voice.py) · [PCM test](../../../../../../../examples/sdk/offline-singing/clap/check_recorded_voice.py)

~~~powershell
python -B "$src/clap/check_recorded_voice.py" .\check.exe
~~~

~~~python
from recorded_voice import Recording, prepare_recording
entry = Recording("test", "1", "ja", ("s", "a"), pinned_sha256, 69, 100, 2500, 21700)
packet, root, begin, end = prepare_recording(entry, {entry: trusted_path})
~~~

~~~cpp
// Use the matching packet and metadata together on the worker.
auto raw = VocalSample::prepareTuned(bytes.data(), bytes.size(), root, false);
auto held = raw.sustainVowel(begin, end);
if (!held.pcm) return; // no suitable loop
~~~

~~~text
WAV 48 kHz       100         2500                 21700
                  | pickup    | stable vowel       |
OSTFPCM1          0          2400                 21600
~~~

[prepare_alias](../../../../../../../examples/sdk/offline-singing/clap/recorded_alias.py) · [check_recorded_voice.py](../../../../../../../examples/sdk/offline-singing/clap/check_recorded_voice.py)

~~~python
# Control worker with sdk/python/src and the example directory on sys.path.
from recorded_alias import prepare_alias
files = {("test", "1", "voice.wav"): (trusted_path, wav_sha256, 69)}
entry, (packet, root, begin, end) = prepare_alias(
    table_bytes, table_sha256, "さ", ("s", "a"), "test", "1", files)
~~~

~~~text
voice.wav=さ,10,50,-450,0,0
48 kHz source      480       2880                  22080
                    | s       | a                   |
48 kHz packet       0        2400                  21600
~~~

~~~python
from recorded_alias import prepare_timed_alias
entry, (packet, root, begin, end), anchor, cross = prepare_timed_alias(
    table_bytes, table_sha256, "さ", ("s", "a"), "test", "1", files)
~~~

~~~cpp
// Use begin/end for sustainVowel. Use anchor for sourceVowel in the phrase.
auto sample = raw.sustainVowel(begin,end);
VocalSyllable nextNote{{0,1,VocalAction::on,root,1,sample,0,2,false,cross},
                       anchor,48000,96000};
~~~

~~~text
voice.wav=さ,10,50,-450,40,10
48 kHz / key = root
packet          0        480                1920        2400
output      46080      46560               48000       48480
            |-- blend --|                    beat        sustain region
~~~

~~~python
# Opt in when registering this recording. Keep the returned fractional MIDI value.
from dataclasses import replace
auto = replace(entry, root=None)
packet, root, begin, end = prepare_recording(auto, {auto: trusted_path})
~~~

~~~text
432 Hz WAV -> root ≈ 68.682 -> prepareTuned -> MIDI 69
44100 / 48000 / 96000 Hz output             440.005 Hz
~~~

[retune_vowel](../../../../../../../examples/sdk/offline-singing/clap/recorded_voice.py) · [check_retune.py](../../../../../../../examples/sdk/offline-singing/clap/check_retune.py)

~~~powershell
python -B "$src/clap/check_retune.py" .\check.exe
~~~

~~~python
# Worker: host-registered, steady MIDI 52 vowel. Render once per target key.
from recorded_voice import prepare_recording, retune_vowel
prepared = prepare_recording(entry, registry)
packet, root, begin, end = retune_vowel(prepared, 57)
# Use the returned root with prepareTuned and the same key for note-on.
~~~

~~~text
MIDI 52 → 57   /   harmonic peaks (Hz)   /   synthetic signals
source           659   1978       824   2307
rate change      880   2640      1100   3080
retune_vowel     660   1980       880   2200
~~~

[prepare_score_note](../../../../../../../examples/sdk/offline-singing/clap/recorded_voice.py) · [check_recorded_curve.py](../../../../../../../examples/sdk/offline-singing/clap/check_recorded_curve.py)

~~~powershell
python -B "$src/clap/check_recorded_curve.py" .\check.exe
~~~

~~~python
# Worker with sdk/python/src on sys.path, exact-fit registered CV and OSTF bytes
from recorded_voice import prepare_score_note
packet, key = prepare_score_note(source, "voice.lead", "lead.a", entry, registry)
~~~

~~~text
duet.ostf test variant    pickup      vowel       tempo split       end
absolute 48 kHz           21000       24000       36000             60000
linear cents                          -200          0                +200
step cents                            -200        +100               +200
~~~

~~~python
packet, key = prepare_score_note(source, "voice.lead", "lead.a", entry, registry, fit_vowel=True)
~~~

~~~cpp
// Baked one-shot, zero bend. hostElapsed counts output frames since the packet attack.
VocalEvent resume{0,1,VocalAction::on,key,1,raw};
if (!player.seekPacket(resume, hostElapsed)) return;
player.process(output, 512, &resume, 1);
~~~

~~~text
48 kHz     21000    24000        36000          end
           /s/      /a/          tempo change
120 → 240  |--------|------------|------|       42000
120 →  80  |--------|------------|--------------| 54000
120 →  40  |--------|------------|----------------------------| 72000
120 →  24  |--------|------------|-------------------------------------------| 96000
~~~

[recorded-phrase/1](../../../../../../../examples/sdk/offline-singing/clap/render_voice.py) · [prepare_score_phrase](../../../../../../../examples/sdk/offline-singing/clap/recorded_voice.py) · [Host and fixtures](../../../../../../../examples/sdk/offline-singing/clap/check_recorded_phrase.py)

~~~powershell
python -B "$src/clap/check_recorded_phrase.py" .\check.exe
python -I -B -X utf8 "$src/clap/render_voice.py" --score phrase.ostf --voice voice.lead --recordings host.json --recordings-sha256 $hostPin --output phrase.ostfpcm
~~~

~~~python
# Host only. Pin the map on creation, never accept paths or the pin from a score.
from dataclasses import asdict
from hashlib import sha256
import json
mapping = dict(format="recorded-phrase/1", sourceSha256=sha256(source).hexdigest(),
               voiceId="voice.lead", notes={note_id:dict(asdict(entry),path=str(registry[entry]))
                                            for note_id,entry in choices.items()})
raw = json.dumps(mapping).encode()
host_pin = sha256(raw).hexdigest()
~~~

~~~text
48 kHz / melisma.ostf test variant / absolute frames
21000    24000          57000      60000        96000   108000 111000        156000
| s      | a            | s        | e          | rest  | s    | o           |
                         +144 frames of crossfade
~~~

[breathEvents](../../../../../../../examples/sdk/offline-singing/clap/breath_placement.py) · [Recorded phrase check](../../../../../../../examples/sdk/offline-singing/clap/check_recorded_phrase.py)

~~~text
recorded-phrase/1    48 kHz absolute frames
 6000–18000         inhale
21000–96000         sa / se
96000–108000        inhale
108000–156000       so
156000–168000       exhale
~~~

### recorded_voice.py · vocalPerformances[].techniques

[Worker](../../../../../../../examples/sdk/offline-singing/clap/recorded_delivery.py) · [440 Hz WAV test](../../../../../../../examples/sdk/offline-singing/clap/check_recorded_delivery.py) · `python -B "$src/clap/check_recorded_delivery.py" .\check.exe`

```json
{"id":"mod","kind":"vibrato","targetNoteId":"lead.a","start":240,"duration":720,"intensity":1}
```

```text
duet.ostf (test variant)   0       240       480         960 ticks
                           |--------[---------|-----------)
                           0       125       250         750 ms
                                   120 BPM -> 60 BPM
vibrato 5.4 Hz  ±65 cents   delay 90 ms / rise 140 ms / end taper 30 ms
scoop   -140 cents -> 0     120 ms
fall    0 -> -180 cents     min(160 ms, 45%)
```

### [recorded_dynamics.py](../../../../../../../examples/sdk/offline-singing/clap/recorded_dynamics.py) · vocalPerformances[].expressionCurves

```json
[
  {"id":"base","parameter":"dynamics","interpolation":"step","points":[{"at":0,"value":0.25}]},
  {"id":"ramp","parameter":"dynamics","targetNoteId":"lead.a","interpolation":"linear","points":[{"at":240,"value":0},{"at":720,"value":1}]}
]
```

```text
duet.ostf · 48 kHz · 120 → 60 BPM
tick          0     240      480      720     721
frame         0    6000    12000    24000   24050
gain       0.25       0      0.5        1    0.25
```

### [recorded-phrase/2](../../../../../../../examples/sdk/offline-singing/clap/render_voice.py) · [deliveryDepth](../../../../../../../examples/sdk/offline-singing/clap/recorded_delivery.py)

```python
# mapping: recorded-phrase/1
mapping_v2 = dict(mapping, format="recorded-phrase/2", deliveryDepth=0.5)
table.write_bytes(json.dumps(mapping_v2).encode("utf-8"))
recordings_sha256 = sha256(table.read_bytes()).hexdigest()
```

```text
deliveryDepth     0       0.5      1 (= /1)
intensity 0.8     0       0.4      0.8
```

### [VocalPlayer::replacePacket](../../../../../../../examples/sdk/offline-singing/clap/vocal_player.hpp) · [C++17](../../../../../../../examples/sdk/offline-singing/clap/check_vocal_player.cpp)

```cpp
// Audio thread, between process calls. Tag the original on event with noteId 17.
bool accepted = player.replacePacket(3, 17, current, prepared);
```

```text
deliveryDepth 0 or 0.5  →  1
                         |<-- 15 ms -->|
current    ──────────────╲             0
prepared                 0             ╱─────────────
44100 / 48000 / 96000 Hz    662 / 720 / 1440 frames
```

### [VocalHandoff](../../../../../../../examples/sdk/offline-singing/clap/vocal_handoff.hpp) · [checkHandoff](../../../../../../../examples/sdk/offline-singing/clap/check_vocal_player.cpp)

```cpp
// One instance for channel 3, note ID 17. Start the tagged note with initial.
ostf_example::VocalHandoff transfer(3, 17, initial);
// Worker thread: packet is a std::vector<unsigned char> holding OSTFPCM1.
auto published = transfer.publish(1, packet);
// Audio thread: after note-on, between process calls, once per block.
auto decision = transfer.poll(player, 1);
```

```text
publish(uint64_t, const std::vector<unsigned char>&) → Publish
poll(VocalPlayer&, uint64_t) noexcept                → Poll
3 slots × [free → ready → held → free]
48 kHz    719 frames: held    720: fade ends    next poll: reusable
```

### [VocalPlayer::attackGeneration](../../../../../../../examples/sdk/offline-singing/clap/vocal_player.hpp) · [VocalHandoff::publishFor](../../../../../../../examples/sdk/offline-singing/clap/vocal_handoff.hpp) · [checkSeekHandoff](../../../../../../../examples/sdk/offline-singing/clap/check_vocal_player.cpp)

```cpp
// Setup once, before playback. Use the same player and initial packet across seeks.
ostf_example::VocalHandoff transport(player, 3, 17, initial);
// Audio thread after processing the tagged note-on. Poll again between blocks.
auto status = transport.poll(player, 1);
auto attack = player.attackGeneration(3, 17);
// Worker receives the captured nonzero attack and revision 1 with the job.
auto result = transport.publishFor(attack, 1, packet);
```

```text
attackGeneration(unsigned, int32_t) → uint64_t
publishFor(uint64_t attack, uint64_t revision, const std::vector<unsigned char>&) → Publish
A / 9 → fade → reset + seek → B / 1 → fade → B / 1
                               ↑
                       A / 10 discarded
```

### [VocalHandoff::pollGroup](../../../../../../../examples/sdk/offline-singing/clap/vocal_handoff.hpp) · [checkGroupHandoff](../../../../../../../examples/sdk/offline-singing/clap/check_vocal_player.cpp)

```cpp
using H = ostf_example::VocalHandoff;
H lead(player, 1, 7, leadPCM), harmony(player, 2, 7, harmonyPCM);
std::array<H*,2> voices{&lead, &harmony};
// Audio thread after tagged note-ons and between process calls.
auto state = H::pollGroup(player, voices, revision);
// Send attackGeneration(1,7) and attackGeneration(2,7) with the respective jobs.
// Each worker calls its own publishFor(attack, revision, packet).
```

```text
pollGroup(VocalPlayer&, const std::array<VocalHandoff*,N>&, uint64_t) → Poll
                     waiting       waiting       switched
lead ready              1             —             2    ├── 15 ms ──┤
harmony ready           —             2             2    ├── 15 ms ──┤
requested               1             2             2
```

### [VocalHandoff::pollGroup · required](../../../../../../../examples/sdk/offline-singing/clap/vocal_handoff.hpp) · [checkStaggered](../../../../../../../examples/sdk/offline-singing/clap/check_vocal_player.cpp)

```cpp
using H = ostf_example::VocalHandoff;
std::array<H*,4> group{&lead, &high, &mid, &low};
std::array<bool,4> required{true,true,true,false};
auto state = H::pollGroup(player, group, revision, required);
```

```text
pollGroup(VocalPlayer&, const std::array<VocalHandoff*,N>&, uint64_t,
          const std::array<bool,N>&) → Poll
ms           20   40   121   125   290   440
channel  1    +    +     +     +     +     -
channel  3    +    +     +     +     -     -
channel  9    +    +     +     +     -     -
channel 16    -    +     -     -     -     -
revision      1    1     2     2     3     4
result     wait  swap  wait  swap  swap   end
```

### [VocalSchedule](../../../../../../../examples/sdk/offline-singing/clap/vocal_schedule.hpp) · [checkSchedule](../../../../../../../examples/sdk/offline-singing/clap/check_vocal_player.cpp)

```cpp
using namespace ostf_example;
VocalPlayer player;
VocalHandoff a(player,1,7,first), b(player,1,7,second), c(player,16,8,chorus);
VocalSchedule<2> schedule;
std::array<std::vector<VocalCue>,2> plan;
plan[0]={{37,24023,&a,.5f},{28823,52823,&b,.5f}};
plan[1]={{50,23986,&c,.25f}};
if (!schedule.prepare(player,48000,plan)) return false;
// Audio thread, mono float. Repeat for each output block.
if (!schedule.render(out,frames,0)) return false;
```

```text
prepare(VocalPlayer&, unsigned hz, const std::array<std::vector<VocalCue>,N>&) → bool
seek(uint64_t frame) → bool      frame() → uint64_t
render(float* out, unsigned frames, uint64_t revision) → bool
status() → VocalHandoff::Poll
48 kHz    37             24023   28823              52823
ch 1       [ A              )     [ B                  )
ch 16       [ C            )      ↑
                        4800 frames of gate separation
```

### [recorded-phrase/3](../../../../../../../examples/sdk/offline-singing/clap/render_voice.py) · [VocalTransport](../../../../../../../examples/sdk/offline-singing/clap/vocal_schedule.hpp) · [checkTempo](../../../../../../../examples/sdk/offline-singing/clap/check_vocal_player.cpp)

```python
mapping_v3 = dict(mapping_v2, format="recorded-phrase/3", fitFricatives=True,
                  sourceSha256=sha256(edited_score_bytes).hexdigest())
table.write_bytes(json.dumps(mapping_v3).encode("utf-8"))
recordings_sha256 = sha256(table.read_bytes()).hexdigest()
```

```cpp
// Both schedules prepared on separate players at 48000 Hz.
ostf_example::VocalTransport<2> transport(before, 1);
// Between blocks when transport.frame() reaches 48000:
bool accepted = transport.replace(after, 3, 3, 48000, 54000);
bool rendered = transport.render(out, frames);
```

```text
replace(VocalSchedule<N>& next, uint64_t prepared, uint64_t wanted,
        uint64_t oldFrame, uint64_t newFrame) → bool
render(float* out, unsigned frames, uint64_t edit=0) → bool
frame() → uint64_t       transitioning() → bool
PPQ 960   tempo split at tick 1440      48 kHz
BPM         origin   /s/ frames   tick 1680   end
120 → 60      6000       3000        48000    60000
 96 → 80      7500       3750        54000    63000
```

### [vocal-tempo-anchor/1](../../../../../../../examples/sdk/offline-singing/clap/tempo_anchor.py) · [VocalTransport::queue](../../../../../../../examples/sdk/offline-singing/clap/vocal_schedule.hpp) · [test](../../../../../../../examples/sdk/offline-singing/clap/check_recorded_delivery.py)

```powershell
python -I -B "$src/clap/tempo_anchor.py" before.ostf after.ostf --tick 1680 --rate 48000 --old-sha256 $oldHash --new-sha256 $newHash
```

```cpp
// Pass validated JSON fields to the audio thread with the new plan.
bool queued = transport.queue(after, prepared, wanted, rateHz, oldFrame, newFrame);
// Normal callback including the block containing oldFrame.
bool ok = transport.render(out, frames);
```

```text
tempo_anchor(before, after, tick, rate, old_sha, new_sha) → dict
queue(VocalSchedule<N>& next, uint64_t prepared, uint64_t wanted,
      unsigned hz, uint64_t oldFrame, uint64_t newFrame) → bool
cancel(uint64_t revision) → bool
VocalTransport::seek(uint64_t target) → bool
tick 1680 · PPQ 960 · 120/60 → 96/80 BPM
rateHz          oldFrame      newFrame
44100            44100         49612
48000            48000         54000
96000            96000        108000
```

### [recorded-render/1](../../../../../../../examples/sdk/offline-singing/clap/render_voice.py) · [receive_switch](../../../../../../../examples/sdk/offline-singing/clap/receive_recordings.py) · [test](../../../../../../../examples/sdk/offline-singing/clap/check_recorded_delivery.py)

```python
from receive_recordings import RenderResult, receive_switch

# Worker command includes --recordings, --recordings-sha256 and --recording-receipt.
run = subprocess.run(command, check=True, capture_output=True)
new_results[voice_id] = RenderResult(run.stdout, output_path.read_bytes())
# Once all voices for both scores are ready:
anchor, old_pcm, new_pcm = receive_switch(
    before_bytes, after_bytes, 1680, 48000, old_maps, new_maps, old_results, new_results)
```

```text
receive_recordings(source_hash, maps, results) → dict[str, bytes]
receive_switch(before, after, tick, rate, old_maps, new_maps, old_results, new_results)
  → (anchor, old_pcm, new_pcm)
recorded-render/1   format, voiceId, sourceSha256, recordingsSha256,
                    packetSha256, rateHz, firstFrame, frames
OSTFPCM1 @ 48000 Hz     before [first,end)    after [first,end)
voice.lead               [6000,60000)          [7500,63000)
voice.lower             [21000,60000)         [26250,63000)
```

### [RecordedHost](../../../../../../../examples/sdk/offline-singing/clap/recorded_host.hpp) · [check_recorded_host.cpp](../../../../../../../examples/sdk/offline-singing/clap/check_recorded_host.cpp)

```powershell
$src = "examples/sdk/offline-singing"
clang++ -std=c++17 -O2 -static -Wall -Wextra -Werror -Isdk/cpp/include "$src/clap/check_recorded_host.cpp" sdk/cpp/src/byte_identity_win.cpp -lbcrypt -o receiver.exe
python -B "$src/clap/check_recorded_delivery.py" .\check.exe .\receiver.exe
```

```cpp
using namespace ostf_example;
using Host = RecordedHost<2>;
// Control thread. Each input contains voice ID, exact host map bytes,
// successful worker stdout, full OSTFPCM1 bytes and linear gain.
auto before = Host::prepare(rateHz, oldScoreBytes, oldInputs);
auto after = Host::prepare(rateHz, newScoreBytes, newInputs);
if (!before->matches(*after, oldSha256, newSha256)) return false;
VocalTransport<2> transport(before->schedule(), 1);
// Audio thread after publication by the host.
bool queued = transport.queue(after->schedule(), 2, 2, rateHz, oldFrame, newFrame);
```

```text
RecordedHost<N>::prepare(unsigned, const Bytes&, const std::array<RecordedInput,N>&)
    → std::unique_ptr<RecordedHost<N>>
matches(const RecordedHost&, const std::string&, const std::string&) → bool
schedule() → VocalSchedule<N>&
trusted worker → recorded-render/1 + OSTFPCM1 → ByteSequence::identify → owned PCM → VocalSchedule
```

### [RecordedEnsemble](../../../../../../../examples/sdk/offline-singing/clap/recorded_ensemble.hpp) · [FormantEnsemble](../../../../../../../examples/sdk/offline-singing/clap/formant_ensemble.hpp) · [checkMixed](../../../../../../../examples/sdk/offline-singing/clap/check_recorded_host.cpp)

```cpp
#include "recorded_ensemble.hpp"
using namespace ostf_example;
// Worker. Use the same build flags and verified inputs as RecordedHost.
EnsembleDiagnostic prepareMixed(FormantEnsemble& result, unsigned hz,
        const ostf::ByteSequence::Bytes& score, const RecordedInput& lead,
        const FormantStem& harmony) {
    return RecordedEnsemble::prepare(result,hz,score,{lead,harmony});
}
```

```text
RecordedEnsemble::Stem = variant<RecordedInput, FormantStem>
static EnsembleDiagnostic RecordedEnsemble::prepare(FormantEnsemble& result,
    unsigned hz, const ostf::ByteSequence::Bytes& score, const vector<Stem>& stems)
1–16 stems · 44100 / 48000 / 96000 Hz · gain [0,1] · span ≤ 60 s
recorded-render/1 + OSTFPCM1 → verified lead ─── plane 0
FormantStem + FormantBank    → synthesized part ─ plane 1
```

### [prepare_bank_note](../../../../../../../examples/sdk/offline-singing/clap/recorded_alias.py) → [BankNote](../../../../../../../examples/sdk/offline-singing/clap/bank_note.hpp) -> [BankStem + FormantStem](formant-instrument.md)

[Worker test](../../../../../../../examples/sdk/offline-singing/clap/check_bank_note.py) · [C++ receiver](../../../../../../../examples/sdk/offline-singing/clap/check_bank_note.cpp) · [Pitch marks](../../../../../../../examples/sdk/offline-singing/clap/recorded_voice.py)

```powershell
$src = "examples/sdk/offline-singing/clap"
clang++ -std=c++17 -O2 -static -Wall -Wextra -Werror "$src/check_bank_note.cpp" -o bank.exe
python -B -X utf8 "$src/check_bank_note.py" .\bank.exe
```

```python
from recorded_alias import prepare_bank_note

def choose(table, table_sha256, files, singer, version, unit, midi):
    aliases = {(singer, version, ("s", "a")): "さ"}
    return prepare_bank_note(table, table_sha256, singer, version, files,
                             aliases, unit, midi, encoding="cp932")
```

```text
prepare_bank_note(data, digest, singer, version, files, aliases, unit, target, *, encoding="utf-8-sig")
  → Recording, (OSTFPCM1 bytes, target, vowel, end), anchor, cross
files[(singer, version, WAV name)] = (registered path, SHA-256, MIDI root or None)
aliases[(singer, version, IPA tuple)] = kana
retune_vowel(prepared, target, *, track_cycles=False) → prepared tuple
BankNote::prepare(vector<unsigned char> packet, int target, unsigned vowel,
                  unsigned end, unsigned pre, unsigned overlap) → unique_ptr<BankNote>
BankNote::note(int32_t id, unsigned channel, unsigned velocity,
               uint64_t beat, uint64_t off) const → VocalSyllable

48 kHz     0 ─ cross ─ anchor ─ vowel ── pitch marks ── end (exclusive)
host                   beat                               off (independent)
```

| Windows x64 · CPython → C++ | Evidence |
|---|---|
| C++17/20 · mono PCM16 44.1/48 kHz · さ · MIDI 54/60 | 4 synthetic cases · ≤ 0.265 cents estimated error |
| C++17 · private CP932 oto.ini · MIDI 65 | あ い う え お か さ し た な ま · 11/11 · ≤ 1.73 cents estimated error |
| Output 44.1/48/96 kHz | 2 gates · 257-frame blocks and seek match continuous playback |

### VocalEvent::glideFrames

Set on positive loop attacks only, 0–9600 host frames. Nonzero with elapsed position, explicit overlap, phase matching or planBentAttack is rejected. Duration N uses t = i/N and 3t² − 2t³ in semitones. The target is reached at i = N. Use articulate(phone, false) to cancel for an incoming pickup. VocalPlayer::pitch(channel, midi, remaining) returns false without a held key. See [CLAP](formant-instrument.md) and [linear PCM test](../../../../../../../examples/sdk/offline-singing/clap/check_vocal_player.cpp). Windows x64 C++17, 44.1/48/96 kHz, position error below 0.001 source frames after crossfade on the test ramp.

### VocalEvent::releaseGap

For a loop attack use glideFrames > 0 and releaseGap in 0–9600 host frames. Invalid combinations reject the event. Only a matching explicit key-up outside sustain arms the window. Retain the nominal pitch at key-up and apply current bend at the next different key. Any new attack consumes the window. Reset, stop and all-notes-off clear it. No new audio is scheduled during the gap. See [channel policy](formant-instrument.md) for the CLAP example.

### VocalEvent::entryCents

For looped attacks, set entryCents to a nonzero integer from −1200 to 1200 and glideFrames to 1–96000 host frames. Leave releaseGap zero. Incompatible combinations fail validation. This explicit offset follows the same smooth curve as automatic glide, even without a previous key. Zero cents retains the old behavior. The [CLAP example](formant-instrument.md) accepts source frames and converts them before dispatch.

### VocalEvent::entrySource

Set entrySource to a packet-relative 48 kHz frame for a delayed entryCents curve. Zero retains immediate attack. Nonzero requires explicit entryCents and overlap ≤ entrySource < sample.loopStart. planBentAttack accepts a source target up to sample.origin + entrySource because the curve cannot affect that prefix. An articulation before the marker discards the pending curve. See [live-entry/2](formant-instrument.md) for the host example.

### VocalEvent::curve

Borrow a validated VocalPitchCurve through reset. Prepare its immutable point vector on the control thread. Positions are strictly increasing host frames within [begin,end] and cents must be finite within ±2400. Use the same host rate as the player. Reject curves on non-looping sounds, direct articulations and pre-roll planning. The [CLAP setter](formant-instrument.md) checks the points and copies them before activation. check_vocal_player.cpp compares a linear PCM ramp with the integrated playback speed for step and linear curves plus bend.

## ja

VowelSpectrum::mode() で direct・cached・tracking を取得できます。テンポのみの編集では、CLAP 例の LiveResources を共有して、歌手・音源の版、フォルマント、録音、ブレス、再生方式を切替前に照合できます。参照データはメモリ内に限定し、音源の出所はホスト側で確認します。

短いバッファでは、CLAP ホスト例の prepareHandoffs で各再開位置の音声を事前計算し、handoffPrepared で切り替えられます。移行が重なるときは VocalRevisionFade::chain で最初のフェードも反映します。両インスタンスの事前準備が必要です。

テンポ変更で合成する子音の長さも変わる場合は、別のインスタンスで再準備し、CLAP 例の LiveTimeline::handoff で切り替えます。VocalRevisionFade は旧音声を約5ミリ秒分保持し、切替区間へのシークでも同じ音を再現します。準備中は2つのインスタンスが必要です。

音を伸ばす途中でテンポが変わったときは、retimeHeldTargets で後続の母音位置を出力フレーム単位で調整できます。子音が鳴り始めたら直後の母音位置も固定します。CLAP ホスト例の LiveTempo::stageHeld は CC22 で発音をつなぐ MIDI 1音が対象です。合成時刻を明示した行は再準備します。

再生中に表情の強さを変えるには、チャンネルごとに VocalAction::gestureDepth を送ります。調整する音程とアクセントだけに scaleCurve と scaleAccent を指定します。CLAP 例では CC23 で約15ミリ秒かけて変化します。再ビルドが必要です。

録音母音にビブラートをかける場合は VowelSpectrum::Mode::tracking を選べます。CLAP 例では live-spectrum/3 を使います。各行のモードと位相合わせをホストの LiveRecall::Slot::delivery に保存し、有効化前に復元します。省略時は通常の録音再生です。C++ 側の再ビルドが必要です。処理期限の保証はありません。

録音母音の音程がしばらく一定なら、VowelSpectrum::Mode::cached で周期波形を再利用できます。音程変更直後は直接計算します。従来の直接計算も選べます。日本語録音11件の2声試験では処理時間が短縮しましたが、96 kHz・113フレームでは処理期限超過がありました。

発声中の音程操作には VowelSpectrum を選べます。ホストが録音と母音開始位置を渡し、再生前に倍音を解析します。再生中は子音の長さを保ち、母音の共鳴を元の周波数に近づけながらベンドや音高カーブを適用します。実際の歌声の自然さは未評価です。

録音母音をつなぐ際は、両方の音で位相合わせを有効にできます。対象は先頭から周期的な母音が続く素材です。次の母音の読み出しを1周期未満進め、音符時刻を保ちます。子音やブレスを含む素材では無効のままにしてください。

録音素材の先行子音と長さを保ったまま母音を別の音高で使うには、再生前に transposeRecordedVowel を呼びます。ホストが歌手と素材の版を照合し、測定済みの基準音高を渡します。持続する単音の母音に限定し、発音途中の移調には使いません。

同じ音符のビブラート、しゃくり、フォールを重ねられます。各奏法の制御点をすべて残し、点の間を線形補間してセント単位で加算します。同じ種類の区間が重なる場合は拒否します。アクセントは独立して音量に掛かります。

音符のピッチカーブは最初の発音に設定します。音符内で母音を切り替えても進行を保ち、ベンドと滑音を加算します。

音の出だしにしゃくりを付ける場合、ホストは歌手のプログラムと歌詞の行ごとに開始音高の差と長さを指定できます。−200セント、960フレームなら全音下から20 msで指定音に戻ります。その音符では自動滑音を止め、ベンドは加算します。live-entry/1 は先行子音を含む行を拒否します。live-entry/2 を選ぶと子音を保ち、母音からしゃくりを開始します。録音の pre は拍に合わせる位置、vowel は音高変化の開始位置です。設定はホストが保存し、歌詞を読み込んだ後で復元します。

押鍵中に同じチャンネルで別のキーを重ねると、直前の音高から半音単位の滑らかな曲線で移動します。途中で次の音に移っても現在位置を引き継ぎ、ベンドは別に加算します。ペダルだけの保持や離鍵後は対象外です。CLAP例では歌手のプログラム変更と先行子音のある発音を除き、CC22で母音を変えても移動を続けます。初期値は無効。設定はホストが復元します。

離鍵後も滑音を使う場合は、ホストが声部ごとに許容時間を設定します。下の設定例では通常3 ms、次の音符が150 ms以下なら12 msまでつなぎます。滑音は最長22 msで、音符長が分かる場合はその4分の1までです。離鍵時の音高だけを記憶し、空白に音を足しません。既定では離鍵後はつながりません。

dispatch は現在位置でイベントを適用し、articulate は押鍵中のノートとキー・IDが一致した場合に発音を継ぎます。両方とも offset は0です。接続中は新旧の素材を保持します。 [CLAP CC22](formant-instrument.md#ja)

VocalAction::airStop は指定チャンネルの息だけを約3ミリ秒で止めます。 [CLAP CC20/21](formant-instrument.md#ja)

`VocalAction::noteLevel` · 発音中の音符の強さを変えるには、最初のキーと音符IDを指定します。別の声には適用しません。値は0〜1で、0でも発音位置が進みます。CC11と乗算し、変更中の再指定は現在値から開始します。

ホストが歌手・版・IPAに対応する仮名とWAVを登録し、制御側で1音ずつ選びます。日本語の単独音限定です。母音の周期を追跡して最大±5半音を目安に変換し、48 kHz化後の子音は保持します。3窓の音高差が0.35半音を超えた場合だけ48 kHzで再測定し、なお不安定なら拒否します。対応表の不一致や範囲外は ValueError です。ホストは対象音符と結果を照合し、anchor と cross を pre と overlap に渡し、BankNote を再生終了まで保持します。不正なマーカーや持続困難な波形は std::invalid_argument です。実素材は非同梱で、誤差は変換後の母音を同じ推定器で測った値です。実DAWと聴感は未検証です。

RecordedEnsemble は声部ごとに録音素材から生成済みの音声か FormantStem を指定します。録音側は信頼済みワーカーの出力を使い、スコア・音声ID・対応表・PCMを照合します。合成側とスコアの対応はホストが確認します。録音側の bank(i) は nullptr です。開始・終了は48 kHzの絶対位置をホスト周波数に最近接偶数丸めで換算し、終了を含みません。48 kHz・ゲイン1では全サンプルを保持し、他の周波数では線形補間します。ブレスや音高を再適用しません。欠落・不一致は invalidRecording と声部IDを返し、旧設定を維持します。サイズ制限等では ostf::ByteError が発生し得ます。下記試験の音源は校正用の合成波形です。生のWAVや任意の声フォントを直接読み込む機能は含みません。

C++ホストで声部ごとに1フレーズを受け取ります。2～16声を配列順に配置し、制御スレッドでスコア・対応表・PCMを照合します。prepare は不一致で std::invalid_argument、バイト数超過や識別処理の失敗で ostf::ByteError を送出する場合があります。正常終了した信頼済みワーカーの標準出力を、項目順・空白を含めそのまま渡してください。末尾は LF または CRLF です。署名検証や一般的なJSON解析は行いません。matches で新旧スコアのハッシュと声部順を確認します。受信後のPCMはホストオブジェクトが所有するため、再生と移行が終わるまで保持してください。Windows x64で2声、257フレーム、44.1／48／96 kHzを検証しました。合成には引き続きPythonワーカーを使います。

テンポ編集で声部を取り違えないように、信頼する合成プロセスが正常終了したときの標準出力を声部ごとに保持します。--recording-receipt は録音フレーズ全体専用です。maps は声部IDをキーにした素材対応表の元バイト列、results は同じキーの RenderResult です。ホスト側で新旧の声部順を揃え、スコア、対応表、ヘッダーを含むPCM全体の SHA-256 と開始位置・長さを照合します。1件でも不一致なら全体を拒否します。検証後は返されたバイト列を直接使います。照合情報は署名ではないため、外部提供のファイルだけから出所は保証できません。440 Hzと220 Hzの別々の試験音を使用しました。

テンポだけを編集した場合、検証済みの新旧スコアと各合成時の SHA-256 をワーカーに渡します。旧スコアの絶対 tick を同じ拍位置に変換し、各テンポ区間を積算して最後に一度だけ丸めます（中間値は偶数側）。ハッシュ不一致や移行先で整数 tick にならない場合は拒否します。ホストが返された oldSha256 と newSha256 を再生計画と照合し、音声スレッドで1件予約します。render がブロック内で切り替えます。予定位置を過ぎた場合、版違い、レート違い、予約中は false です。編集し直す場合は切り替え前に cancel を呼び、より新しい版を使います。予約から移行終了まで両計画を保持してください。再生位置を移動するときは VocalTransport::seek を使います。予約や進行中の移行を取り消し、現在の計画の初期音声へ戻ります。小節の挿入などによる曲構成の変更は対象外です。

テンポ編集時は新しいスコアと素材対応表のハッシュを更新し、別のプレーヤーで全声部を事前合成・準備します。ホストが同じ tick を新旧の絶対出力フレームに変換し、旧位置でブロックを分割します。準備版と要求版が一致する新しい版だけを受け付けます。位置違い、同じプレーヤー、出力レート違い、移行中の再要求は false です。旧版への追加編集を止め、15 ms で切り替えます。両計画は移行終了まで保持し、旧素材の解放はワーカー終了後に行います。/3 は /2 に真偽値 fitFricatives を必須追加します。true で下記の無声摩擦音の中央を重ね、両端を維持します。/1、/2 と false は子音長の一致を要求します。試験信号のみで聴感未評価です。

[fitFricatives](../../../../../../../examples/sdk/offline-singing/clap/recorded_voice.py) · IPA s ʃ ɕ f θ x · 48 kHz · target/source ⅔–1.5 · min(source,target) ≥ 960 frames · overlap ≥ 96 frames · [test /s/](../../../../../../../examples/sdk/offline-singing/clap/check_recorded_delivery.py)

録音済みの歌声を休符後に別の音声で再開できます。ホストはテンポと先行子音を反映した絶対出力フレームで [開始, 終了) を指定します。2～16声部に各1件以上、合計1024件まで。声部ごとに別チャンネルを割り当て、区間ごとに専用の受け渡しを保持します。初期音声は移調もループもしません。準備時は重複や素材を超える区間を拒否します。再生中は専用プレーヤーを使い、参加判定と発音・終了を自動処理します。版0は初期音声用です。更新時は全参加声部に新しい共通版を送り、最後の判定を status で確認します。seek は初期音声に戻し、以前の余韻は復元しません。停止後にプレーヤーを reset し、ワーカー終了まで素材と受け渡しを保持してください。2声で連続、休符、途中再生を検証しました。

声部の出入りがある場合は、ホストがスコアに従って配列順に参加指定を渡します。休符や歌唱終了は false、必要な声部は合成待ちでも true です。発声中の除外は stale、語尾のフェード中の差し替えは waiting、全休止は ended です。独立したブレスは対象外です。声部間で開始位置や長さが異なっても、各声部内の新旧PCMは同じ位置と長さを保ちます。4声の試験音で44.1、48、96 kHzを確認しました。参加指定を省略すると従来どおり全員が必要です。

主旋律とコーラスを同時に差し替えるには、同じプレーヤーの別チャンネルを使い、個別の poll に代えて毎ブロック pollGroup を呼びます。全声部に同じ編集番号を割り当て、各発音番号で publishFor を呼んでください。全員の音声と再生条件がそろうまで waiting で元の再生を続けます。switched は一斉移行開始、idle は全員採用済み、ended は発音終了を含む場合です。重複チャンネル、別プレーヤー、旧版、採用済みと未採用の混在は stale です。構成変更後は全声部を新しい共通版で更新してください。指定可能な範囲は2～16声で、実測は試験音2声、44.1／48／96 kHz、1／257／512フレームです。

シークや再発音がある場合は、プレーヤーを渡すコンストラクターを使います。音声側で発音開始後に poll を呼び、発音番号と正の編集番号を合成依頼に含めます。発音番号0は対象なしです。番号は同一プレーヤー内でのみ有効で、reset 後も再利用しません。再発音時は編集番号を1から再開できます。合成側は依頼時の番号で publishFor を呼びます。旧発音の結果は stale または再生前に破棄、番号のない publish は invalid です。停止時も poll を呼んでください。旧コンストラクターは1発音専用です。初期PCMや声部が変わる場合は新しい受け渡しを用意します。44.1、48、96 kHzで移行中のシークと同一IDの再発音、停止を検証しました。

差し替え用に発音ごとに1個用意します。ホストでスコア、歌手、声部、基準音、ブレス条件を照合し、単一の合成スレッドから正の増加する版番号で publish します。ready はコピー済み、full は後で再試行、invalid は形式・位置・長さ等の不一致、stale は旧版です。音声側で最新の要求番号を poll に渡し、古い待機音声を破棄します。switched は移行開始、idle は既に採用、waiting は次回再確認、stale は要求番号の後退、ended は終了です。音声側で待機ループを回さないでください。前の音符との重なりを含め参照終了後に枠を再利用します。初期音声と本体はプレーヤーの reset と合成スレッド終了まで保持してください。48 kHzの2スレッド試験で15回の連続更新を検証しました。

再生中の差し替えには、同じスコア・声部の新旧PCMを事前に用意します。ホストで対応を検証し、両方を reset まで保持してください。音声スレッドで process の間にチャンネル、発音ID、現在と次の VocalSample を渡します。途中の指定位置でブロックを分割できます。現在のPCMポインター、開始位置、長さ、基準音、ブレス同梱条件を照合し、同じ再生位置で滑らかに切り替えます。ループ、移行中、残り時間不足などは false を返し、再生は変わりません。ホストは最新の要求を保持し、移行完了後に再試行できます。音高が異なると移行中に干渉する場合があります。連続的な再合成や実DAWの負荷は未検証です。

ホストで声部ごとの歌唱法の深さを調整する場合、録音素材の対応表を /2 にして deliveryDepth（数値0～1、必須）を指定します。/1 は従来どおり倍率1で、この追加項目は受け付けません。ビブラート、しゃくり、フォール、アクセントの強度に一度だけ掛けます。0でも入力検証を行い、明示ピッチ、強弱曲線、独立したブレスは維持します。変更時は対応表のハッシュを --recordings-sha256 に渡し、再合成してください。スコアは変更しません。再生中の連続操作は未対応です。

録音WAVの強弱を変えるには上の配列を指定します。例では dynamics をアクセント後の振幅倍率（0～1）として一度だけ適用します。単一点は一定値、複数点は両端を含む区間でクリップ相対 tick に沿って step または linear を使います。音符側が指定区間で優先し、外側はクリップ側、どちらもなければ原音を維持します。先行子音にはクリップ側だけが効き、別途合成するブレスは変わりません。同一範囲の重複、時刻衝突、他の表情パラメーターは拒否します。急な段差があるとクリックが生じ得ます。

録音WAVの母音を強調するには上例の kind を accent に変更します。時間は母音との共通部分が30 ms以上必要です。5 msの両端フェード、75 msの減衰時定数で、最大増幅率は 1 + 0.38 × intensity です。ピッチ曲線または音高の歌唱法と併用できます。以下の重複制限は同種の制御内に適用します。増幅は16ビット範囲に収め、無音や余裕不足で変化が出ない場合はエラーを返します。試験音の母音開始後5～15 msの実効値比は強度0.5で1.167、1で1.334でした。

録音WAVに音高の歌唱法を反映するには、対象音符に pitchCurves がない場合に上の要素を techniques 配列に入れます。クリップ先頭からの tick で単一音符内の区間を指定します。数値はこの例の解釈です。強度は省略時0.5、0で無効です。20 ms未満、ビブラートは90 ms以下、同一種類の区間の重複、同じ音符へのピッチカーブ併用は拒否します。制御点は2 ms間隔で、子音は変化しません。母音内に有効な変化点が残らない指定は拒否します。440 Hzの試験音でビブラートの誤差は各強度22点で最大2.27セント以内でした。実歌唱の聴感は未評価です。

録音フレーズでも breathEvents を指定できます。吸気と呼気はSDKで生成して音声に含めます。先行する息で開始位置が早まるため、ホストはパケットの開始位置を使い、息を重ねないでください。強度0と別声部の息は加えません。先行子音から音符終了までの区間や別の息と重なる場合は合成を拒否します。ブレス込みで最大60秒です。スコア編集後は指定表も更新します。

録音素材で連続歌唱するには、ホストで全音符IDに Recording と絶対WAVパスを登録します。指定表は最大1 MiB、1声部1024音符・60秒以内です。各母音は自動伸縮し、子音は拍の直前または拍から開始します。先行子音が前の音符内に入る場合、前の母音イベントはその子音の開始で終了させます。重なる音声を最大144フレームで混ぜ、ブレス指定のない休符は無音にします。出力は絶対開始位置付き OSTFPCM1 で、変速せず1回再生します。--start と --frames は全体合成後の切り出しです。明示的な音素時刻が必要です。

fit_vowel=True で母音だけを0.5～2倍に伸縮します。母音は100ミリ秒以上、子音込みで4秒以内です。子音長の不一致は拒否します。曲線がなければ音符の音高を使います。途中再生は出力側の経過フレームを seekPacket に渡してください。変速なしの単発音声が対象です。範囲外なら false でイベントは変わりません。利用側は再ビルドしてください。以下は曲線あり、伸縮なしの例です。

prepare_score_note は1音符の録音母音に OSTF の linear / step ピッチを事前反映します。音符開始の点、明示した IPA 列と言語、子音と母音の長さの一致が必要です。母音は音符全体を占め、子音は直前に置きます。不一致や約±5半音を超える指定は ValueError です。戻り値は絶対開始位置付き OSTFPCM1 と MIDI キーです。指定キーで1回再生し、ループとベンドの二重適用を避けます。試験信号で各5点を測定しました。途中開始の比較は立ち上がり後です。実録音での品質は未確認です。

録音母音の響きを保つための実験例です。retune_vowel は安定した単声の母音だけを周期ごとに重ね直します。目標は整数のMIDIキーで移調幅は約±5半音です。子音・全長・時刻は変えません。基準音高との不一致や不安定な結果は ValueError です。通常の変速とは別にワーカーでキーごとに準備します。表は合成試験信号の倍音ピークで、実録音でのフォルマントや聴感は未確認です。

ホストが Recording.root または別名辞書の登録キー音高に None を指定した場合だけ、ワーカーで母音内の3区間（各60 ms）を測ります。65～800 Hzの範囲で周期性が弱い場合や推定値の幅が35セントを超える場合は ValueError です。整数指定では推定しません。返された小数のMIDI音高を丸めず prepareTuned に渡し、利用側を再ビルドしてください。再生速度と先行時間に反映します。定常試験信号のみで検証し、フォルマントは維持しません。

先行発声や重なりを使う場合は prepare_timed_alias を選びます。48 kHz素材上で重なり終了（cross）≦拍位置（anchor）≦持続可能な母音開始とし、負値や範囲外は拒否します。先行発声0は従来の母音位置、重なり0は標準の約3 msです。直前の発音が安定している接続時だけ、素材先頭から cross まで前の音と線形に混ぜます。elapsed は0にします。変速で実時間の長さは変化します。以下は従来の prepare_alias の制約です。

oto.ini の一部を読み込む例です。ホストが登録した表（最大2 MiB）とWAVのハッシュをそれぞれ確認します。UTF-8が既定で、CP932は encoding="cp932" を指定します。対応するかな1文字をIPAと照合し、別名が空なら拡張子を除いた名前を使います。数値はミリ秒で順に開始、子音長、末尾からの除外量です。負の第3値は開始からの使用長です。子音長が安定した母音の開始を示すことをホストで確認してください。重複、未登録、非ゼロの先行発声・重なりは ValueError です。自動トリミングは行いません。

録音WAVを使う場合はホストが事前登録した辞書に対して prepare_recording を呼びます。例の辞書は信頼済みの登録時に作ります。歌手、版、言語、IPA列、SHA-256、基準MIDIキー、開始・母音開始・終了位置の完全一致が必要です。位置は元のWAVのフレームで終了は含みません。母音開始から末尾まで持続可能な区間を指定します。モノラルPCM16、44.1／48 kHz、8 MiB以下、区間4秒以内、母音100ミリ秒以上です。44.1 kHzは線形補間します。不一致や無音母音は ValueError です。試験信号のみで確認し、実録音の品質は未検証です。

VocalEnsemble は声部ごとに独立したモノラルPCMを入力順に出力します。最大16声部、最初の発音から最後の終了通知まで60秒です。各声部の発音IDとベンドは独立します。prepare と seek はワーカーで実行し、失敗時は全声部の位置を維持します。render(dst, capacity, stride, n) の容量と声部間隔は float の個数です。間隔が n 未満、または容量不足なら書き込みません。試験は2声部で歌手を交換し、各声部の単独再生と比較しました。無音の長さは素材ごとに確認してください。

VocalPhrase は単声の事前合成音節を並べます。ホストがテンポを反映して母音開始と終了通知を絶対出力フレームに変換します。sourceVowel は素材の48 kHz絶対位置です。準備とシークはワーカーで行い、再生中は音声を保持して render だけを呼びます。最大1024音節、ベンド2048点、最初の発音から最終終了通知またはシーク先まで60秒です。初期位置は先行子音の先頭です。重複ID、重なる音符、前の母音開始以前に入る次の子音は false で拒否し、元の再生を維持します。休符に語尾が残る場合があります。途中再生は先頭からの再計算です。

子音中にベンドが変わる場合は planBentAttack に初期値と同じチャンネルの変更列を渡します。絶対出力フレーム昇順で最大4096点、±24半音です。次の点まで値を保持し、同時刻では最後の値を使います。ホストが再生時にも同じ変化を送ります。順序・範囲が不正なら false で出力は変わりません。

次の母音を拍に合わせるには VocalPlayer::planAttack(attack, event, sourceVowel, target, bend) を使います。sourceVowel は照合済みの48 kHz絶対位置、target と戻り先 attack はホストの絶対フレームです。正の強さの開始に対し、elapsed を除いた先行時間を最も近い出力フレームに丸めます。event.offset は使いません。曲頭の余裕不足や範囲外なら false で attack は変わりません。ベンドは半音単位で母音まで一定とし、同じ値を再生にも設定します。テンポ変更後は target を再計算します。事前に時刻を知るスコア再生用です。

隣接する音節をつなぐには次の発音の VocalEvent::join を true にします。正の強さの開始だけで有効です。先行子音から開始し、約3ミリ秒だけ直前の波形を進めて線形に混ぜます。両方の音声を保持してください。既定の false、切り替え中の再発音、前の音がない場合は通常の減衰処理です。ホストは母音開始より子音分だけ早く配置します。例では等速で3000フレームです。再ビルドが必要です。

スコア再生は origin から吸気を含めます。鍵盤からすぐに歌わせる場合は checked_attack に checked_sustain と同じ引数を渡してください。voiceStartFrame はブレス合成前の声部先頭です。戻り値は先行子音を含む相対位置です。旧結果で項目がない場合は再生成してください。2歌手で吸気中のペダル解放、別キーへの交代と語尾の呼気を検証しました。

同じキーを弾き直す場合、ホストは発音ごとに VocalEvent::noteId（0～2147483647）を割り当て、終了にも同じ値を渡します。古い通知が届く間はIDを再利用しません。1チャンネル1声で後着の発音が優先されます。終了と強さ0の開始はチャンネル・キー・IDが一致した場合だけ有効です。既定の −1 はIDなしのMIDI用で、同じキーの発音を区別できません。CC64・120・123はチャンネル単位です。開始・終了以外にIDを付けた場合や −2 以下はブロック全体を拒否します。ヘッダー利用側は再ビルドしてください。

単音の母音区間を自動で選ぶ場合は render_voice.py に --sustain-plan を追加します。標準出力は JSON、音声は従来通り OSTFPCM1 です。ホストは信頼したワーカーの出力を受信時にハッシュで固定し、checked_sustain で元のスコア・声部・歌手指定・音声を照合します。返された開始と終了は48 kHzの絶対フレームで、origin を引かずに渡します。100ミリ秒以上の単一 IPA 母音と完全なパケットが対象です。準備時に重なりの弱い音声や無音を拒否します。試聴例には周期感が残ります。

VocalSample::sustain(first,end,overlap,search) は母音内の区間をホストが指定して使います。単位は48 kHzの相対フレームです。準備時に左端を最大 search だけ内側に動かし、重なりの二乗誤差を最小化します。overlap は2～4096、search は0～2048、区間長は重なりの2倍と探索幅の合計以上とし、末尾に語尾を残します。不正な場合は pcm が null です。ノートオフまたは CC64 解放で元の語尾に移り、ループ開始前の解放は短い減衰で止まります。安定した母音だけを選び、子音と息は除いてください。試聴例には周期的な揺れが残ります。

ホストは歌手・発音ごとに音声を事前準備し、基準の MIDI キーとブレス込みかどうかを指定します。開始フレーム origin はスコア上の位置です。MIDI 発音はパケット先頭または elapsed で指定した48 kHzの相対フレームから始まります。シークやテンポ変更時はホストが時刻を再計算し、reset 後に必要なイベントと制御値を再送します。16チャンネルで各1声とブレス1音です。再発音時は直前の値から約3ミリ秒で移ります。

process はオフセット順の最大4096件を検査し、成功時にモノラル出力を上書きします。失敗時は状態と出力を維持します。呼び出し元でエラー時の無音処理を行ってください。動的確保、ロック、ファイル操作を処理内で行わない設計です。実時間の締切は未測定です。再生速度で音程を変えるため長さと声質も変化します。通常は音源末尾で終了し、フォルマント維持は行いません。

## en

VowelSpectrum::mode() reports direct, cached or tracking. For tempo-only edits the CLAP example can share a LiveResources reference to compare singer and bank versions, formants, recorded samples, breaths and playback mode before switching. Keep the reference private in memory. Source verification remains with the host.

For short buffers, the CLAP host can precompute outgoing audio at each checkpoint with prepareHandoffs and use handoffPrepared at the cut. VocalRevisionFade::chain keeps a previous fade audible when two edits overlap. The host must prepare both instances before use.

For a tempo change that alters synthesized consonant duration, prepare another instance and switch with LiveTimeline::handoff in the CLAP example. VocalRevisionFade retains about 5 ms of outgoing audio for repeatable seeks. Two instances are needed during preparation.

When tempo changes during a held note, retimeHeldTargets adjusts the remaining vowel targets in output frames. A pickup already playing retains its vowel arrival. The CLAP host example uses LiveTempo::stageHeld for one raw MIDI note with CC22 changes. Rebuild explicitly timed synthesis rows separately.

Use VocalAction::gestureDepth to adjust marked pitch gestures and accents per channel during playback. Keep scaleCurve and scaleAccent false for fixed data. The CLAP example maps CC23 to a 15 ms transition. Rebuild clients.

For recorded vowels with vibrato, select VowelSpectrum::Mode::tracking. The CLAP example uses live-spectrum/3. Keep the mode and phase choice per row in LiveRecall::Slot::delivery and restore them before activation. The default remains ordinary sample playback. Rebuild C++ clients. Processing deadlines are not guaranteed.

Use VowelSpectrum::Mode::cached to reuse cycles while pitch holds. Pitch changes start with direct summation. Direct mode remains available. Two voices using 11 Japanese recordings processed faster with caching, with deadline misses at 96 kHz in 113-frame calls.

Select VowelSpectrum for pitch changes during playback. Analyze a recording and its vowel marker before activation. Bend and pitch curves drive the vowel oscillator while the consonant retains its duration and resonances are sampled at their original frequencies. Singing naturalness has not been evaluated.

Opt in both recordings for phase matching when joining steady vowels. Playback may skip less than one cycle of the incoming vowel without moving the note. Leave it off for consonants, breath or a nonperiodic attack.

To reuse a steady recorded vowel at a different pitch, call transposeRecordedVowel before playback. The prefix and duration are preserved. The host verifies the singer and bank version and supplies measured tuning. Only monophonic material is supported. This operation cannot change pitch during playback.

Layer vibrato, scoop and fall on the same note. Keep all breakpoints, interpolate each lane linearly and sum in cents. Overlap within one kind is rejected. Accent scales gain separately.

Attach the curve to the attack. It continues through vowel changes and adds to bend and glide.

Set a starting pitch offset and duration per program and lyric row. At −200 cents for 960 frames the note rises a whole tone in 20 ms. This replaces automatic glide and adds to bend. live-entry/1 excludes incoming pickups. Select live-entry/2 to preserve the onset and start the curve at the vowel. Recorded pre aligns the beat and vowel starts the curve. The host saves the settings and restores them after lyric preparation.

Overlap a different key on a held channel to slide in semitones from the current pitch. Interruptions start at the current point and bend adds separately. Released and pedal-only notes cannot initiate a slide. The CLAP example skips program changes and incoming pickups. CC22 vowel changes retain the slide. Off by default, restored by the host.

To connect across key-up, set a window per channel. The example allows 3 ms, or 12 ms for incoming notes up to 150 ms. Slides last at most 22 ms and at most a quarter of the known gate. Only pitch is remembered across the gap, with no added sound. Released notes are excluded by default.

dispatch applies a boundary event. articulate continues a held key and note ID without changing the attack generation. Both take offset zero. Keep both packets alive through the join. [CLAP CC22](formant-instrument.md#en)

VocalAction::airStop fades only the chosen channel’s breath over about 3 ms. [CLAP CC20/21](formant-instrument.md#en)

`VocalAction::noteLevel` · Address the sounding note by original key and ID. Mismatches are ignored. Use 0..1, with zero advancing silently. Multiply by CC11 and retarget from the current gain.

The host registers a kana and WAV for the selected singer, version and IPA. Prepare one Japanese CV or vowel per worker call. Track local cycles for shifts up to about five semitones and preserve the 48 kHz onset. If three pitch windows disagree by over 0.35 semitones, remeasure at 48 kHz and reject persistent instability. Mapping or range errors raise ValueError. Bind the result to the intended note, pass anchor and cross as pre and overlap, and keep BankNote alive through playback. Invalid markers or unsafe sustains throw std::invalid_argument. Private recordings are not bundled. Errors use the same pitch estimator on retuned vowels. No DAW or listening test.

RecordedEnsemble selects one trusted recording render or FormantStem per lane. The receiver checks score, voice ID, map and packet. The host binds the synthesized part to the score. bank(i) is null for recordings. Convert absolute 48 kHz endpoints to host frames with ties to even, excluding the end. Unity gain at 48 kHz preserves all samples. Other rates use linear interpolation. No extra pitch or breath processing. Missing or mismatched inputs return invalidRecording and the stem ID without changing playback. Resource limits can throw ostf::ByteError. Tests use calibrated synthetic material. No direct WAV or arbitrary voice bank import.

Receive one phrase per voice in host order (2–16). Verify score, map and PCM on the control thread. prepare throws std::invalid_argument for a mismatch and may throw ostf::ByteError for size or identity errors. Pass successful trusted worker stdout unchanged including field order and spacing, ending with LF or CRLF. No signature or generic JSON validation. matches checks score pins and routing order. Keep both objects alive through playback and transitions because they own the PCM. Tested two voices at 257 frames and 44.1/48/96 kHz on Windows x64. Synthesis still uses the Python worker.

Capture stdout directly from each successful trusted worker. --recording-receipt requires a full recorded phrase. Key maps by voice ID with the exact recording-map bytes and results by the same IDs with RenderResult values. Use the same host voice order for both scores. Check score, map and complete packet SHA-256 including the header, plus origin and length. Any mismatch rejects the entire switch. Use the returned bytes directly. The receipt is unsigned and cannot establish provenance for untrusted files. Tested distinct 440 and 220 Hz signals.

For tempo edits, supply both validated scores and their render SHA-256 pins to the worker. It converts an absolute old tick to the same beat and rounds once after integrating tempo segments, ties to even. Hash mismatches and fractional destination ticks fail. The host checks oldSha256 and newSha256 against the plans and queues one switch on the audio thread. render splits the block. Late positions, revision or rate mismatches and busy queues return false. Cancel before the cut and use a newer revision to reschedule. Pin both plans from queue through fade. Use VocalTransport::seek to cancel a pending switch or active fade and resume the current plan’s initial PCM. Structural edits such as inserted bars are outside scope.

After a tempo edit refresh score and mapping hashes and prepare all voices on another player. Map the same tick to both absolute host frames and split at the old frame. A newer prepared revision must match the requested revision. Wrong position, same player, unequal rates or a busy transition return false. Outgoing edits freeze during the 15 ms fade. Pin both plans through the fade and retain old assets through worker shutdown. Version /3 adds a required boolean fitFricatives to /2. True blends the middle of the fricatives below while preserving edges. False and /1–2 require exact consonant timing. Synthetic signal only, no listening test.

[fitFricatives](../../../../../../../examples/sdk/offline-singing/clap/recorded_voice.py) · IPA s ʃ ɕ f θ x · 48 kHz · target/source ⅔–1.5 · min(source,target) ≥ 960 frames · overlap ≥ 96 frames · [test /s/](../../../../../../../examples/sdk/offline-singing/clap/check_recorded_delivery.py)

Resume with a different recording after a rest. Supply [first,end) in absolute host frames including tempo and pickups. Prepare 2–16 nonempty lanes on distinct channels, up to 1024 cues total, each with its own handoff. Overlaps within a lane, loops, transposition and gates longer than the source are rejected. Reserve the player for automatic attacks, releases and group polling. Use revision zero for initial playback. Send a fresh shared revision to all participating parts for edits and read status for the last poll. Seek restores initial audio without earlier release tails. Reset the player after stopping and keep handoffs and audio alive through worker shutdown. Tested two lanes, adjacent cues, rests and seeks.

For staggered entries, pass score participation in array order. Set rests or finished parts to false. Keep required parts true even while rendering. Excluding a sounding part returns stale, a release fade delays a switch with waiting, and all rests return ended. Separate breaths are independent. Origins and lengths can differ across voices but must match within each replacement pair. Tested four synthetic parts at 44.1/48/96 kHz. Omitting the mask still requires all members.

Use distinct channels on one player. Call pollGroup each block instead of individual polls. Publish every member with its own attack token and the same revision. waiting keeps playback unchanged until all packets and lanes are ready. switched starts all fades together, idle means all accepted and ended indicates an inactive member. Duplicate channels, a different player, old revisions or mixed acceptance return stale. Republish all members under a new revision after regrouping. Supports 2–16 entries. Tested two synthetic voices at 44.1/48/96 kHz with 1/257/512 frames.

For seeks and retriggers use the player-bound constructor. After note-on, poll and send the captured attack and positive revision with the job. Zero means no matching attack. Tokens are local to one player and survive reset without reuse. Revisions may restart at 1 per attack. On the worker use publishFor with the original token. Old results return stale or are discarded before playback. Untagged publish returns invalid. Poll on stop too. The legacy constructor covers one attack. Create a new handoff if the initial PCM or voice changes. Mid-fade seek, same-ID retrigger and stop tested at 44.1/48/96 kHz.

Use one instance per tagged attack. The host verifies score, singer, voice, tuning and air flags. One worker publishes increasing positive revisions. ready means copied, full permits retry, invalid rejects malformed or misaligned packets, stale rejects old revisions. Poll the latest requested revision on the audio thread to discard superseded candidates. switched starts the fade, idle means accepted, waiting requires a later poll, stale rejects a decreasing request and ended closes the run. Never spin on audio. Slots are recycled after all references including joined predecessors expire. Pin initial storage and the object until player reset and worker shutdown. Two threads tested 15 successive updates at 48 kHz.

Pre-render both one-shots for the same score and voice. The host verifies the binding and pins both through reset. Between process calls on the audio thread, pass channel, note ID and the current and next VocalSample. Split the block at the requested offset. The player checks the current PCM pointer, origin, length, tuning and baked breath flag, then crossfades at a shared position. Loops, busy transitions and insufficient remaining time return false without mutation. Retain the latest request and retry after the fade. Different pitches can interfere during overlap. Continuous synthesis and DAW load are untested.

To scale delivery per voice, use a /2 recording map with required numeric deliveryDepth from 0 to 1. Version /1 rejects this field and retains unity. Multiply vibrato, scoop, fall and accent intensity once. Zero still validates the score and preserves explicit pitch, dynamics and separate breaths. Pass the updated map digest to --recordings-sha256 and render again without editing the score. No live automation.

For recorded WAV this example applies dynamics once as linear amplitude (0–1) after accent. One point is constant. Multiple points use step or linear in clip ticks including both endpoints. The note overrides the clip only where defined. Otherwise use the clip or leave audio unchanged. Only clip gain affects pre-note pickups. Separate breaths stay dry. Duplicate scopes, frame collisions and other expression parameters fail. Abrupt jumps can click.

For recorded WAV, set kind to accent in the example. Require at least 30 ms of vowel overlap. Use 5 ms edge fades, a 75 ms decay constant and a gain ceiling of 1 + 0.38 × intensity. Combine with a pitch curve or pitch technique. Overlap restrictions below apply within each control. Limit gain to signed 16-bit headroom and reject silence or no effective gain. Test RMS ratios 5–15 ms into the vowel were 1.167 and 1.334 at strengths 0.5 and 1.

For pitch techniques, add the object to techniques on a performance without pitchCurves for that note. Use clip-relative ticks inside one note. Values above are example interpretations. Intensity defaults to 0.5, zero bypasses. Reject durations below 20 ms, vibrato at or below 90 ms, overlapping ranges of the same kind and pitch curves on the same note. Controls step every 2 ms and leave consonants unchanged. Reject effects with no nonzero control point within the vowel. Vibrato error stayed within 2.27 cents at 22 probes per strength on a 440 Hz tone. No listening test with vocals.

Recorded phrases bake in SDK-generated breathEvents. Respect the returned origin, which can move earlier. Do not layer another breath. Zero intensity and other voices add nothing. Reject collisions with another breath or any span from pickup to note end. Limit 60 s including breaths. Refresh the map after score edits.

Register a Recording and absolute WAV path per note ID in a trusted host map up to 1 MiB. One voice, up to 1024 notes and 60 seconds. Fit vowels automatically. Consonants start before or on the beat. End the preceding vowel event at the next pickup. Blend overlapping audio for up to 144 frames and keep unmarked rests silent. Play absolute-origin OSTFPCM1 once at unity speed. --start and --frames slice a full render. Explicit phones required.

fit_vowel=True scales just the vowel to 0.5–2×, at least 100 ms and up to 4 s including pickup. Reject mismatched pickups. Missing curves use note pitch. For untransposed one-shots call seekPacket with elapsed output frames. Out-of-range returns false without changing the event. Rebuild header consumers. Below is the exact-fit case with a curve.

prepare_score_note bakes one OSTF linear or step curve into a recorded vowel. Require a point at note onset, exact IPA and language, matching pickup and full-note vowel lengths. Mismatch or shifts beyond about five semitones raise ValueError. Play the returned absolute-origin OSTFPCM1 once at the returned key without looping or applying bend again. Five positions measured per synthetic case. Seek compared after attack. No singer listening test.

Experimental worker retune_vowel uses pitch-synchronous overlap-add on a steady mono vowel for an integer MIDI target within about five semitones. Prepare each key separately. Consonant bytes, length and markers stay fixed. Root mismatch or unstable output raises ValueError. The table reports harmonic peaks of synthetic signals only. Recorded formants and listening quality are unverified.

Register None for Recording.root or the alias MIDI root to estimate three 60 ms vowel windows on the worker. Weak periodicity, estimates outside 65–800 Hz or spread above 35 cents raise ValueError. Integer roots bypass detection. Rebuild and pass the fractional MIDI result unchanged to prepareTuned for playback speed and pickup scheduling. Steady test tones only. No formant preservation.

Choose prepare_timed_alias for marker support. Require 0 ≤ overlap end (cross) ≤ beat (anchor) ≤ sustain-safe vowel start in 48 kHz source frames. Zero preutterance keeps the old vowel anchor. Zero overlap uses the default 3 ms. Only a join from a settled predecessor blends linearly up to cross. Set elapsed to zero. Playback speed changes the duration. The following restrictions apply to the original prepare_alias.

Partial oto.ini reader. Pin the table (up to 2 MiB) and WAV separately. Default UTF-8 or specify encoding="cp932". Match one supported kana to IPA, using the filename stem for an empty alias. Milliseconds give offset, consonant length and end trim. Negative trim means length from offset. Review the consonant boundary as a stable vowel onset. Duplicate matches, unregistered names and nonzero preutterance or overlap raise ValueError. No automatic trim.

Call prepare_recording against a trusted registry created before selection. Match singer, version, language, IPA tuple, SHA-256, MIDI root, start, vowel and exclusive end in original WAV frames. Mark a sustain-safe vowel through the end. Mono PCM16 at 44.1/48 kHz, up to 8 MiB, 4 s region, vowel ≥100 ms. Linear interpolation at 44.1 kHz. Mismatch or silent vowel raises ValueError. Technical signals only. No recorded singer quality test.

VocalEnsemble outputs separate mono stems in input order. Up to 16 parts with independent IDs and bends, 60 seconds from first attack to last off. Worker prepare and seek preserve all lanes on failure. In render(dst, capacity, stride, n) count floats. Insufficient capacity or stride below n rejects without writing. Two parts tested with singers swapped against separate playback. Verify padding per packet.

VocalPhrase sequences one channel of prepared sustained syllables. Convert vowel targets and offs through the tempo map to absolute host frames. sourceVowel uses absolute 48 kHz source frames. Prepare and seek by replay on a worker. Keep PCM alive and call render sequentially. Starts at the first pickup. Limit 1024 notes, 2048 bends, 60 seconds from first attack to final off or seek. Duplicate IDs, note overlap or pickup at/before the previous vowel return false without changing playback. Releases may extend into rests.

For varying bends pass the initial value and up to 4096 same-channel points to planBentAttack. Use ordered absolute output frames and ±24 semitones. Hold each value until the next, last wins on ties. Send the same steps during playback. Invalid ordering or range returns false without changing the result.

Call VocalPlayer::planAttack(attack, event, sourceVowel, target, bend) for scheduled positive note-ons. Use the verified absolute 48 kHz vowel frame and absolute host target. It subtracts elapsed from the pickup and rounds to the nearest host frame. It ignores event.offset. Invalid positions or insufficient pre-roll return false without changing attack. Apply the same constant bend in semitones through vowel onset. Recompute target after tempo edits. Requires lookahead.

Set VocalEvent::join on a positive note-on only. Start at the consonant and keep both packets alive for the linear 3 ms overlap with the continuing previous waveform. Default false, no predecessor or another attack during a ramp uses the usual ramp. Schedule the pickup before the vowel (3000 frames at unity speed here). Rebuild header consumers.

Schedule from origin for the full inhale. For immediate keys use checked_attack with the same inputs as checked_sustain. It subtracts origin from voiceStartFrame, the original voice extent start including consonants. Regenerate older results missing this field. Two singers tested with pedal up during inhale, replacement by another key and final exhale.

For repeated keys assign VocalEvent::noteId (0..2147483647) per attack and reuse it only for its release until stale events expire. Latest attack wins, one voice per channel. Off and zero-level on require matching channel, key and ID. Default −1 matches untagged MIDI only and cannot disambiguate repeats. CC64/120/123 remain channel-wide. IDs on other actions or values below −1 reject the batch. Rebuild header consumers.

For a single note add --sustain-plan to render_voice.py. Capture JSON on stdout alongside the unchanged OSTFPCM1 format. Pin the trusted worker reply on receipt. Use checked_sustain with the original score, voice, binding and matching audio. Pass absolute 48 kHz frames directly. Only complete packets with one IPA vowel of at least 100 ms qualify. Reject silent or poorly matched overlaps on the worker. Cyclic modulation remains audible.

VocalSample::sustain(first,end,overlap,search) uses a host-selected vowel in relative 48 kHz frames. On a worker, minimize squared overlap error by moving the start inward up to search frames. Use overlap 2–4096, search 0–2048, span at least twice the overlap plus search and leave an ending. Invalid input returns null pcm. Note off or CC64 release blends into the original ending. Earlier release before the loop fades out. Exclude consonants and breaths. The example retains audible cyclic variation.

Prepare each singer and syllable off-thread and specify root key and baked air. MIDI starts at packet offset elapsed in 48 kHz frames, independent of score origin. Reset and resend events and controls after host seek or tempo remapping. Each of 16 channels holds one voice and one air layer. Retriggers ramp from the last value over about 3 ms. process overwrites mono output for up to 4096 sorted events. On rejection it leaves output and state untouched. Clear failed output in the host. No explicit allocation, locks or I/O in process. Deadlines unmeasured. Rate transposition changes duration and timbre. Ordinary playback ends with the packet. Rate changes do not preserve formants.

## es

VowelSpectrum::mode() indica direct, cached o tracking. Al editar solo el tempo, el ejemplo CLAP permite compartir LiveResources para comparar versiones de voz y banco, formantes, muestras, respiraciones y modo. Mantenga la referencia privada en memoria. El anfitrión verifica el origen.

Para bloques cortos, prepare las continuaciones de cada punto con prepareHandoffs y use handoffPrepared en el ejemplo CLAP. VocalRevisionFade::chain conserva la transición anterior cuando dos cambios se solapan. Prepare ambas instancias antes del uso.

Si el cambio de tempo altera la duración de una consonante sintetizada, prepare otra instancia y use LiveTimeline::handoff en el ejemplo CLAP. VocalRevisionFade conserva unos 5 ms del audio anterior para reproducir la transición al saltar. La preparación requiere dos instancias.

Si cambia el tempo de una nota sostenida, retimeHeldTargets reajusta las vocales restantes en muestras de salida. Una consonante ya iniciada conserva la llegada de su vocal. LiveTempo::stageHeld admite una nota MIDI con CC22 en el ejemplo CLAP. Prepare de nuevo las filas de síntesis con tiempos explícitos.

VocalAction::gestureDepth ajusta por canal los gestos de altura y acentos seleccionados durante la reproducción. Deje scaleCurve y scaleAccent desactivados para datos fijos. El ejemplo CLAP aplica CC23 en unos 15 ms. Recompile el cliente.

Para vocales grabadas con vibrato se puede usar VowelSpectrum::Mode::tracking y live-spectrum/3 en el ejemplo CLAP. Guarde el modo y la alineación de fase por fila en LiveRecall::Slot::delivery y restáurelos antes de activar. Por defecto se reproduce la muestra normal. Recompile el cliente C++. No se garantizan plazos.

VowelSpectrum::Mode::cached reutiliza ciclos al mantener la altura. Al cambiarla se vuelve al cálculo directo, que sigue disponible. En dos voces con 11 grabaciones japonesas bajó el tiempo de proceso. Hubo retrasos a 96 kHz con bloques de 113.

Use VowelSpectrum para cambios de tono durante la reproducción. Analice la grabación con la marca de inicio de vocal antes de activar. Las curvas y la rueda de tono controlan la vocal conservando la duración de la consonante y buscando mantener las resonancias. No se ha evaluado la naturalidad.

Active el ajuste de fase en ambas grabaciones al enlazar vocales periódicas. Se puede omitir menos de un ciclo al inicio de la segunda sin desplazar la nota. Desactívelo para consonantes, respiraciones o ataques no periódicos.

Para reutilizar una vocal estable a otra altura, llame a transposeRecordedVowel antes de reproducir. Se conservan el inicio y la duración. El anfitrión verifica cantante y versión del banco y aporta la afinación medida. Solo admite material monofónico y no cambia la altura durante la reproducción.

Combine vibrato, entrada ascendente y caída en una nota. Se conservan los puntos de cada técnica y se suman los valores en cents tras interpolarlos linealmente. Se rechazan intervalos superpuestos del mismo tipo. El acento regula la ganancia por separado.

Asigne la curva al ataque. Continúa al cambiar de vocal y se suma a la inflexión y al portamento.

El anfitrión define el desvío inicial por programa y fila de letra. Con −200 cents y 960 cuadros la nota sube un tono en 20 ms. Sustituye el portamento automático y se suma a la inflexión. live-entry/1 excluye anticipos. live-entry/2 conserva la consonante e inicia la curva en la vocal. En grabaciones, pre alinea el pulso y vowel inicia la curva. El anfitrión guarda los ajustes y los restaura tras preparar la letra.

Al superponer otra tecla en el mismo canal, el tono se desliza en semitonos desde su valor actual, incluso al interrumpir la curva. La inflexión se suma aparte. Se excluyen teclas liberadas o sostenidas solo por pedal. El ejemplo CLAP omite cambios de programa y anticipos entrantes. CC22 conserva la curva entre vocales. Desactivado por defecto, el anfitrión restaura el ajuste.

El anfitrión puede permitir una pausa por canal. El ejemplo admite 3 ms o 12 ms si la nota entrante dura hasta 150 ms. El deslizamiento dura como máximo 22 ms y un cuarto de la duración conocida. Solo se recuerda la altura al soltar la tecla, sin añadir audio. Por defecto no se enlazan notas tras soltar la tecla.

dispatch aplica el evento en el límite. articulate continúa con la misma tecla e identidad de nota. Ambos requieren offset cero. Conserve ambos paquetes durante el enlace. [CLAP CC22](formant-instrument.md#es)

VocalAction::airStop apaga solo el aire del canal indicado en unos 3 ms. [CLAP CC20/21](formant-instrument.md#es)

`VocalAction::noteLevel` · Use la tecla y el ID originales. Se ignoran otros destinos. El rango es 0..1, con avance silencioso en cero. Se multiplica por CC11 y los cambios parten del nivel actual.

El host registra kana y WAV para cantante, versión e IPA. Prepare una sílaba japonesa por llamada. El seguimiento de ciclos permite unos cinco semitonos y conserva el ataque a 48 kHz. Si tres ventanas difieren más de 0,35 semitonos, repita a 48 kHz y rechace la inestabilidad persistente. Errores de mapa o rango generan ValueError. Vincule el resultado a la nota, pase anchor y cross como pre y overlap y conserve BankNote durante la reproducción. Marcadores o bucles inválidos generan std::invalid_argument. No se incluyen grabaciones privadas. Se midió con el mismo estimador en vocales transportadas. Sin DAW ni escucha.

RecordedEnsemble elige una grabación procesada por un trabajador de confianza o un FormantStem por voz. Se cotejan partitura, ID, mapa y PCM. El host vincula la voz sintetizada. bank(i) es nulo para grabaciones. Los límites absolutos a 48 kHz se redondean al par más próximo en caso de empate y se excluye el final. Ganancia 1 a 48 kHz conserva las muestras. Otras frecuencias usan interpolación lineal. No se repite la afinación ni la respiración. Si faltan datos o no coinciden, devuelve invalidRecording e ID sin cambiar el plan. Los límites pueden lanzar ostf::ByteError. Pruebas con señales sintéticas. Sin importación directa de WAV o bancos arbitrarios.

Reciba una frase por voz en orden (2–16). Verifique canción, mapa y PCM en el hilo de control. prepare lanza std::invalid_argument ante discrepancias y puede lanzar ostf::ByteError por tamaño o identidad. Use la salida exacta del proceso de confianza tras su ejecución correcta, incluido orden, espacios y terminador LF o CRLF. Sin firma ni análisis JSON general. matches verifica huellas y orden de voces. Conserve los objetos propietarios del PCM durante la reproducción y las transiciones. Pruebas en Windows x64 con dos voces, 257 cuadros y 44,1/48/96 kHz. La síntesis sigue usando Python.

Capture la salida estándar de cada proceso de confianza tras su ejecución correcta. --recording-receipt requiere la frase grabada completa. Use el ID de voz como clave de maps con los bytes originales del mapa y de results con RenderResult. Mantenga el orden de voces entre versiones. Se comprueban SHA-256 de canción, mapa y paquete con cabecera, inicio y longitud. Un fallo rechaza el cambio completo. Use los bytes devueltos. El comprobante sin firma no garantiza la procedencia de archivos externos. Prueba con señales de 440 y 220 Hz.

Para cambios de tempo entregue al proceso ambos archivos validados y los SHA-256 de síntesis. Convierte el tick absoluto original al mismo pulso y redondea una vez al final, con empates al par. Rechaza huellas distintas y ticks fraccionarios. El host verifica oldSha256 y newSha256 y programa un cambio en el hilo de audio. render divide el bloque. Posición pasada, revisión o frecuencia incompatible y cola ocupada devuelven false. Cancele antes del cambio y use una revisión superior. Conserve ambos planes hasta el final del fundido. VocalTransport::seek cancela la reserva o el fundido y vuelve al audio inicial del plan activo. No cubre inserciones de compases.

Al editar el tempo actualice las huellas de la canción y del mapa y prepare las voces en otro reproductor. Convierta el mismo tick en dos posiciones absolutas y divida el bloque en la antigua. La nueva revisión preparada debe coincidir con la solicitada. Posición incorrecta, mismo reproductor, frecuencias distintas o transición activa devuelven false. Se congelan las ediciones salientes durante 15 ms. Conserve ambos planes durante el fundido y el material hasta detener el productor. /3 añade a /2 el booleano obligatorio fitFricatives. Con true se mezcla el centro de las fricativas indicadas conservando los extremos. Con false y en /1–2 se exige duración exacta. Señal sintética sin escucha.

[fitFricatives](../../../../../../../examples/sdk/offline-singing/clap/recorded_voice.py) · IPA s ʃ ɕ f θ x · 48 kHz · target/source ⅔–1.5 · min(source,target) ≥ 960 frames · overlap ≥ 96 frames · [test /s/](../../../../../../../examples/sdk/offline-singing/clap/check_recorded_delivery.py)

Reanude con otra grabación tras un silencio. Indique [inicio, fin) en cuadros absolutos del host con tempo y anticipaciones. Prepare de 2 a 16 voces no vacías en canales distintos, hasta 1024 entradas con objetos de transferencia propios. Se rechazan solapamientos en una voz, bucles, transposición y duraciones excesivas. Reserve el reproductor para ataques, finales y consultas automáticas. Use la revisión cero al inicio y una nueva revisión común para actualizar las voces participantes. status indica la última consulta. seek recupera el audio inicial sin colas anteriores. Tras detener, aplique reset y conserve audio y objetos hasta el cierre de los productores. Se probaron dos voces, entradas consecutivas, silencios y saltos.

Para entradas escalonadas indique la participación según la partitura en el orden del grupo. Use false en silencios o al terminar y true incluso si falta el audio requerido. Excluir una voz activa devuelve stale, el fundido final retrasa el cambio con waiting y el silencio de todas devuelve ended. Las respiraciones independientes quedan aparte. Origen y duración pueden variar entre voces y deben coincidir dentro de cada pareja. Prueba con cuatro señales sintéticas a 44,1/48/96 kHz. Sin máscara se requieren todas las voces.

Use canales distintos del mismo reproductor y pollGroup por bloque en lugar de consultas individuales. Publique cada voz con su ataque y la misma revisión. waiting mantiene la reproducción hasta que todas estén listas. switched inicia los fundidos juntos, idle indica aceptación de todas y ended una voz inactiva. Canales duplicados, otro reproductor, revisiones antiguas o aceptación parcial devuelven stale. Tras reagrupar publique todas con una nueva revisión. Admite 2–16 entradas. Pruebas con dos voces sintéticas a 44,1/48/96 kHz y 1/257/512 fotogramas.

Para saltos o nuevos ataques use el constructor ligado al reproductor. Tras el ataque llame a poll y envíe el número de ataque y la revisión positiva con el trabajo. Cero indica ausencia de ataque. Los números son locales al reproductor y no se reutilizan tras reset. La revisión puede volver a 1 por ataque. Use publishFor con el número original. Los resultados antiguos devuelven stale o se descartan antes de reproducir. publish devuelve invalid. Llame a poll también al parar. El constructor anterior sirve para un ataque. Cambie de objeto si cambia la voz o el PCM inicial. Se probaron saltos durante el fundido, repetición del ID y parada a 44,1/48/96 kHz.

Use una instancia por ataque identificado. El host verifica partitura, cantante, voz, afinación y respiración. Un productor publica revisiones positivas crecientes. ready indica copia, full permite reintentar, invalid rechaza datos incompatibles y stale descarta versiones antiguas. Consulte la última revisión solicitada en audio para descartar las anteriores. switched inicia el fundido, idle indica aceptación previa, waiting requiere otra consulta posterior, stale rechaza retrocesos y ended indica fin. No espere en audio. Las tres ranuras se reutilizan tras la última referencia, incluidos enlaces. Conserve audio inicial y objeto hasta reset y fin del productor. Prueba de dos hilos con 15 cambios a 48 kHz.

Prepare dos audios sin bucle para la misma voz y partitura. El host verifica su identidad y los conserva hasta reset. Entre llamadas a process en el hilo de audio, pase canal, ID de emisión y los VocalSample actual y nuevo. Divida el bloque en el punto deseado. Se comprueban puntero PCM, origen, duración, afinación y respiración integrada antes del fundido sincronizado. Bucles, transición activa o tiempo insuficiente devuelven false sin cambios. Reintente la última solicitud tras el fundido. Puede haber interferencias entre tonos. Sin pruebas de síntesis continua ni carga en DAW.

Para ajustar cada voz use un mapa /2 con deliveryDepth numérico obligatorio de 0 a 1. La versión /1 rechaza este campo y conserva el factor 1. Multiplica una vez la intensidad de vibrato, scoop, fall y acento. Con cero se valida la entrada y se conservan tono explícito, dinámica y respiraciones independientes. Pase el nuevo resumen del mapa a --recordings-sha256 y vuelva a sintetizar sin editar la partitura. Sin automatización en vivo.

En WAV grabado este ejemplo aplica dynamics una vez como amplitud lineal (0–1) tras el acento. Un punto es constante. Con varios puntos use step o linear en ticks del clip, incluidos ambos extremos. La nota sustituye al clip en el intervalo definido. Fuera se usa el clip o se conserva la señal. Solo el clip afecta a consonantes anticipadas. Las respiraciones separadas no cambian. Se rechazan ámbitos duplicados, posiciones coincidentes y otros parámetros. Los saltos pueden producir clics.

En WAV grabado use kind igual a accent. Se requieren 30 ms de intersección con la vocal. Fundidos de 5 ms, constante de caída de 75 ms y ganancia máxima de 1 + 0,38 × intensity. Admite curva o técnica de tono. El límite de solapamiento se aplica a cada control por separado. Se limita la ganancia al margen de 16 bits y se rechaza el silencio o la ausencia de cambio. La relación RMS entre 5 y 15 ms fue 1,167 y 1,334 para intensidades de 0,5 y 1.

Para técnicas de tono, añada el objeto a techniques sin pitchCurves para esa nota. Use ticks desde el inicio del clip dentro de una nota. Los valores son propios del ejemplo. Intensidad predeterminada 0,5 y cero desactiva el efecto. Se rechazan duraciones inferiores a 20 ms, vibrato de hasta 90 ms, solapamientos del mismo tipo y curvas de tono en la misma nota. Controles cada 2 ms sin modificar consonantes. Se rechazan efectos sin puntos no nulos en la vocal. Error de vibrato de hasta 2,27 cents en 22 puntos por intensidad con un tono de 440 Hz. Sin escucha de voces reales.

Las frases grabadas incluyen breathEvents generados por el SDK. Use el origen devuelto, que puede adelantarse, y no duplique respiraciones. Se omiten intensidad cero y otras voces. Se rechazan solapamientos con otra respiración o desde el ataque hasta el fin de nota. Máximo 60 s con respiraciones. Actualice la tabla al editar.

Registre un Recording y ruta WAV absoluta por ID de nota en una tabla local de confianza de hasta 1 MiB. Una voz, hasta 1024 notas y 60 s. Ajuste automático de vocales. La consonante empieza antes o sobre el pulso. Termine la vocal previa al comenzar la consonante. Mezcla de hasta 144 cuadros y pausas silenciosas salvo respiración explícita. Reproduzca OSTFPCM1 una vez a velocidad original desde su origen absoluto. --start y --frames recortan la síntesis completa. Requiere tiempos explícitos.

fit_vowel=True ajusta solo la vocal a 0,5–2×, mínimo 100 ms y máximo 4 s con consonante. Se rechazan consonantes de distinta duración. Sin curva se usa la nota. Para audio sin bucle ni transposición, seekPacket recibe cuadros de salida transcurridos y devuelve false fuera de rango sin cambiar el evento. Recompile. A continuación se describe el caso con curva sin ajuste.

prepare_score_note aplica una curva linear o step a una vocal grabada. Requiere punto inicial, AFI e idioma explícitos, consonante previa y vocal ajustada a la nota. Desajustes o más de unos cinco semitonos producen ValueError. Reproduzca OSTFPCM1 desde el origen absoluto una vez en la tecla devuelta sin bucle ni nuevo bend. Cinco puntos por señal sintética y comparación tras el ataque. Sin prueba auditiva real.

retune_vowel superpone ventanas sincronizadas con el periodo de una vocal estable y monofónica. Prepare cada nota MIDI entera por separado, hasta unos cinco semitonos. Conserva consonante, longitud y marcas. Una base incompatible o salida inestable produce ValueError. La tabla muestra picos de armónicos sintéticos. No se comprobaron formantes de grabaciones ni calidad auditiva.

Registre None para Recording.root o la nota base del alias. El proceso mide tres ventanas de vocal de 60 ms. Periodicidad débil, valores fuera de 65–800 Hz o dispersión superior a 35 cents producen ValueError. Las notas enteras evitan la estimación. Recompile y pase el resultado MIDI sin redondear a prepareTuned para velocidad y anticipación. Solo tonos estables de prueba. No conserva formantes.

Con prepare_timed_alias use 0 ≤ fin de mezcla (cross) ≤ pulso (anchor) ≤ inicio estable de vocal en cuadros de origen a 48 kHz. Anticipación cero conserva el inicio de vocal. Mezcla cero usa 3 ms. Solo se mezcla linealmente hasta cross al enlazar con una voz anterior estable. Use elapsed cero. La velocidad cambia la duración. Las restricciones siguientes corresponden al prepare_alias original.

Lectura parcial de oto.ini. Verifique por separado los hashes de la tabla (hasta 2 MiB) y del WAV. UTF-8 o encoding="cp932". Compare un kana compatible con AFI. Si falta el alias use el nombre sin extensión. Los milisegundos indican inicio, duración de consonante y recorte final. Un recorte negativo indica duración desde el inicio. Verifique que la vocal sea estable. Duplicados, nombres sin registrar y anticipación o solapamiento no nulos producen ValueError. Sin recorte automático.

Use prepare_recording con un registro previo de confianza. Deben coincidir cantante, versión, idioma, secuencia AFI, SHA-256, nota MIDI base, inicio, vocal y fin exclusivo en cuadros del WAV. Seleccione una vocal estable hasta el fin. PCM16 mono de 44,1/48 kHz, máximo 8 MiB y 4 s, vocal ≥100 ms. Interpolación lineal a 44,1 kHz. Discrepancia o vocal silenciosa produce ValueError. Solo señales de prueba. Sin prueba con voces reales.

VocalEnsemble entrega pistas mono en orden de entrada. Hasta 16 voces con ID y bend independientes, 60 s del primer ataque al último fin. Prepare y busque fuera del audio. Un fallo conserva todas las posiciones. En render(dst, capacity, stride, n) cuente valores float. Capacidad insuficiente o stride menor que n cancela la escritura. Dos voces con cantantes intercambiados se compararon por separado. Verifique el silencio de cada paquete.

VocalPhrase ordena sílabas sostenidas de un canal. Convierta vocales y finales con el tempo a cuadros absolutos del host. sourceVowel usa cuadros absolutos de origen a 48 kHz. Prepare y reconstruya la posición fuera del audio. Conserve el PCM y llame a render en orden desde el primer ataque. Hasta 1024 notas, 2048 cambios y 60 s desde el primer ataque hasta el último fin o búsqueda. ID repetido, solapamiento o ataque anterior o igual a la vocal previa devuelve false sin alterar la reproducción. La cola puede entrar en la pausa.

Para planBentAttack pase el valor inicial y hasta 4096 cambios del canal en cuadros absolutos de salida ordenados, ±24 semitonos. Se mantiene el último valor, también en empates. Envíe los mismos cambios al reproducir. Orden o rango inválido devuelve false sin modificar la salida.

Use VocalPlayer::planAttack(attack, event, sourceVowel, target, bend) para ataques positivos programados. Pase el inicio absoluto verificado de la vocal a 48 kHz y el destino absoluto del host. Descuenta elapsed y redondea al cuadro más cercano del host. Ignora event.offset. Si falta margen o la posición no es válida devuelve false sin cambiar attack. Mantenga el mismo bend en semitonos hasta la vocal. Recalcule target al editar el tempo. Requiere anticipación.

Active VocalEvent::join solo en ataques positivos. Empiece en la consonante y conserve ambos paquetes durante los 3 ms de mezcla lineal con la onda anterior en movimiento. Sin voz previa, durante otra rampa o con false se usa la rampa normal. Anticipe la consonante a la vocal (3000 cuadros a velocidad normal aquí). Recompile el consumidor.

Reproduzca desde origin para incluir la inhalación. Para tocar inmediatamente use checked_attack con los argumentos de checked_sustain. Devuelve voiceStartFrame menos origin e incluye la consonante inicial. Regenere resultados antiguos sin este campo. Dos cantantes probados con liberación del pedal durante la inhalación, cambio de tecla y exhalación final.

Asigne VocalEvent::noteId (0..2147483647) por ataque y repítalo al soltar. No lo recicle mientras puedan llegar eventos antiguos. Una voz por canal, prevalece el último ataque. El fin y el inicio de nivel cero requieren canal, tecla e ID iguales. −1 solo coincide con MIDI sin ID y no distingue repeticiones. CC64/120/123 afectan al canal. Un ID en otra acción o inferior a −1 invalida el bloque. Recompile el consumidor.

Para una nota añada --sustain-plan a render_voice.py. Guarde el JSON de salida y su hash al recibirlo del proceso de confianza. El audio sigue en OSTFPCM1. Verifique partitura, voz, cantante y audio con checked_sustain. Pase posiciones absolutas a 48 kHz. Se exige el paquete completo y una sola vocal AFI de al menos 100 ms. Se rechazan silencio y solapamientos deficientes. Se oye cierta periodicidad.

VocalSample::sustain(first,end,overlap,search) usa una vocal elegida por el anfitrión en fotogramas relativos a 48 kHz. Fuera del hilo de audio se minimiza el error cuadrático del solapamiento desplazando el inicio. Use overlap 2–4096, search 0–2048, longitud mínima 2 × overlap + search y deje una cola. Un error devuelve pcm nulo. Al soltar la tecla o CC64 vuelve la cola original. Antes del bucle se atenúa. Excluya consonantes y respiraciones. Persiste una variación cíclica.

Prepare fuera del hilo de audio cada cantante y sílaba, tecla base y respiración incluida. elapsed es el desplazamiento relativo a 48 kHz. Tras un salto o cambio de tempo recalcule tiempos, reinicie y reenvíe eventos y controles. Hay una voz y un soplo por cada uno de los 16 canales. Transición de unos 3 ms. process sobrescribe la salida mono con hasta 4096 eventos ordenados. Ante un rechazo conserva estado y salida. El anfitrión debe silenciarla. Sin asignación explícita, bloqueos ni archivos durante el proceso. Plazos no medidos. Transponer cambia duración y timbre. No se conservan los formantes.

## zh

VowelSpectrum::mode() 返回 direct、cached 或 tracking。仅修改速度时，CLAP 示例可共享 LiveResources，在切换前核对歌手和音库版本、共振峰、录音、呼吸及回放模式。参考数据仅在内存中保留，宿主验证来源。

使用短缓冲区时，CLAP 宿主示例可用 prepareHandoffs 预先计算各检查点的延续音，再用 handoffPrepared 切换。两次过渡重叠时，VocalRevisionFade::chain 会保留前一次淡变的效果。须提前准备两个实例。

变速影响合成辅音的长度时，请在另一实例中重新准备，再用 CLAP 示例的 LiveTimeline::handoff 切换。VocalRevisionFade 保留约 5 毫秒的旧音频，跳转到过渡段时可重现相同的声音。准备期间需要两个实例。

长音中变速时，retimeHeldTargets 按输出帧调整后续元音位置。辅音已开始则固定紧随其后的元音时刻。CLAP 宿主示例 LiveTempo::stageHeld 处理一条由 CC22 连接发音的 MIDI 音符。显式定时的合成行须重新准备。

播放时可通过 VocalAction::gestureDepth 逐通道调节指定音高与重音的强度。固定数据保持 scaleCurve 和 scaleAccent 关闭。CLAP 示例用 CC23 在约 15 毫秒内过渡。需重新编译。

带颤音的录音元音可选 VowelSpectrum::Mode::tracking，CLAP 示例使用 live-spectrum/3。宿主用 LiveRecall::Slot::delivery 逐行保存模式和相位对齐选项，在激活前恢复。默认普通采样回放。需重新编译 C++ 客户端，不保证实时期限。

音高稳定时可选 VowelSpectrum::Mode::cached 复用周期波形。变调后先直接计算，仍可选用原直接模式。11 个日语录音的双声部试验中处理时间缩短，但 96 kHz、113 帧时出现超时。

发声中变调可选用 VowelSpectrum。激活前按录音和元音起点分析谐波。播放时弯音和音高曲线控制元音振荡器，保持辅音时长并尽量保留原共鸣频率。尚未评估歌声自然度。

连接稳定的录音元音时，可为前后两音启用相位对齐。后一元音的读取起点可前移不到一个周期，音符时间保持不变。含辅音、呼吸或非周期起音时请保持关闭。

播放前调用 transposeRecordedVowel 可移调平稳的单声部录音元音，保留前导辅音和总时长。宿主核对歌手及音库版本并传入实测音高。此操作不支持在播放中变调。

同一音符可叠加颤音、上滑和下滑。保留各技法的控制点，分别线性插值后按音分相加。同类区间重叠时拒绝处理。重音单独控制增益。

曲线绑定在起音上，切换元音时继续推进，与弯音和滑音叠加。

宿主可按音色程序和歌词行设置起音偏移与时长。−200 音分、960 帧表示从低一个全音处在 20 ms 内回到目标音高。该设置取代自动滑音，弯音另行叠加。live-entry/1 不支持带提前量的行。live-entry/2 保留辅音并从元音开始改变音高。录音的 pre 用于对齐节拍，vowel 用于启动曲线。宿主保存设置并在准备歌词后恢复。

在同一通道按住一个键再按另一个键时，从当前音高按半音平滑过渡。中途转音从当前位置继续，弯音单独叠加。松键或仅靠踏板延音时不触发。CLAP 示例跳过音色程序切换和带提前量的新发音。CC22 切换元音时保留滑音。默认关闭，由宿主恢复设置。

宿主可按通道设置松键后允许的间隔。示例允许 3 ms，下一音符不超过 150 ms 时允许 12 ms。滑音最长 22 ms，且不超过已知音符时长的四分之一。只记住松键时的音高，间隔内不添加声音。默认松键后不连接。

dispatch 在边界应用事件，articulate 保持按键和音符 ID 延续发音。两者的 offset 须为零。衔接时保留新旧素材。 [CLAP CC22](formant-instrument.md#zh)

VocalAction::airStop 仅在约 3 毫秒内淡出指定通道的气息。 [CLAP CC20/21](formant-instrument.md#zh)

`VocalAction::noteLevel` · 使用原始键号和音符 ID。目标不匹配时忽略。范围为 0..1，零值静音但继续播放。与 CC11 相乘，重新指定时从当前值开始。

宿主按歌手、版本和 IPA 注册假名与 WAV，每次在工作线程准备一个日语音节。跟踪局部周期，移调约五个半音以内，保留 48 kHz 起音。三个窗口音高相差超过 0.35 半音时按 48 kHz 重新检测，仍不稳定则拒绝。映射或范围错误抛出 ValueError。宿主核对音符，将 anchor 和 cross 作为 pre 和 overlap，保留 BankNote 到播放结束。标记或持续段无效时抛出 std::invalid_argument。未附带私人录音。误差使用同一估计器测量变调后元音。未验证 DAW 或听感。

RecordedEnsemble 每声部选择可信工作进程处理的录音或 FormantStem。接收端核对谱面、声部 ID、映射和 PCM，宿主核对合成声部与谱面的对应关系。录音的 bank(i) 为空。将 48 kHz 绝对起止帧换算到宿主采样率，取最近整数，正好一半时取偶数，不含终点。48 kHz、增益 1 保留全部样本，其他采样率使用线性插值。不重复添加音高或呼吸。缺失或不匹配时返回 invalidRecording 和声部 ID，保留原计划。资源限制可能抛出 ostf::ByteError。测试使用合成校准信号，不直接导入 WAV 或任意音源。

按宿主顺序接收 2–16 个声部，每个声部一个乐句。在控制线程核对歌曲、映射表和 PCM。prepare 在不匹配时抛出 std::invalid_argument，大小或标识错误可能抛出 ostf::ByteError。可信工作进程成功退出后，按原样传入标准输出，保留字段顺序、空格以及 LF 或 CRLF 结尾。不验证签名或通用 JSON。matches 检查新旧摘要和声部顺序。对象拥有 PCM，须保留到播放及过渡结束。Windows x64 已验证双声部、257 帧及 44.1/48/96 kHz。合成仍使用 Python 工作进程。

按声部分别保留可信合成进程成功退出时的标准输出。--recording-receipt 仅用于完整录音乐句。maps 按声部 ID 保存录音映射表原始字节，results 以相同键保存 RenderResult。新旧声部顺序必须一致。核对歌曲、映射表及含头部的完整音频包 SHA-256、起点与长度。一项不符即拒绝整个切换。直接使用返回的字节。回执未经签名，不能凭外部文件证明来源。实测分别使用 440 Hz 和 220 Hz 信号。

编辑速度时，将两份已验证的歌曲及各自合成时的 SHA-256 交给工作进程。按原绝对 tick 换算相同拍位，累加速度区间后仅舍入一次，中点取偶。摘要不符或目标 tick 非整数时拒绝。宿主核对 oldSha256 和 newSha256 后，在音频线程预约一次切换，由 render 在块内拆分。位置已过、版本或采样率不符、已有预约时返回 false。改动前先在切换点之前调用 cancel，再使用更高版本。保留两份计划至过渡结束。VocalTransport::seek 取消预约或过渡，并恢复当前计划的初始音频。不涵盖插入小节等结构编辑。

编辑速度后更新歌曲和映射表摘要，用另一个播放器准备全部声部。宿主将同一 tick 换算成新旧绝对输出帧，在旧位置拆分音频块。仅接受与请求版本一致的更新版本。位置错误、同一播放器、不同采样率或正在过渡时返回 false。15 ms 过渡期间冻结旧计划的编辑。保留两个计划至过渡结束，旧素材保留至工作线程结束。/3 在 /2 基础上要求布尔字段 fitFricatives。true 时混合下列清擦音中段并保留两端。false 和 /1–2 要求辅音长度完全匹配。仅使用测试信号，未试听。

[fitFricatives](../../../../../../../examples/sdk/offline-singing/clap/recorded_voice.py) · IPA s ʃ ɕ f θ x · 48 kHz · target/source ⅔–1.5 · min(source,target) ≥ 960 frames · overlap ≥ 96 frames · [test /s/](../../../../../../../examples/sdk/offline-singing/clap/check_recorded_delivery.py)

休止后可换用另一段录音。宿主按速度和前置辅音计算绝对输出帧区间 [开始,结束)。准备 2–16 个非空声部，通道各异，总计最多 1024 段，每段独立传递对象。拒绝同声部重叠、循环、移调和超出素材的区间。专用播放器自动处理起止和分组轮询。版本零用于初始播放。编辑时为所有参与声部提交新的共同版本，status 返回最后一次轮询结果。seek 恢复初始音频，不还原先前尾音。停止后 reset 播放器并保留素材及传递对象至工作线程结束。实测双声部连续播放、休止和定位。

声部错开时，宿主按数组顺序和歌曲内容指定参与状态。休止或结束用 false，需要的声部即使尚在合成也用 true。排除发声中的声部返回 stale，尾音淡出期间切换返回 waiting，全部休止返回 ended。单独呼吸不受影响。各声部的起点和长度可不同，同一声部的新旧音频必须一致。四声部测试信号已在 44.1/48/96 kHz 验证。省略参与数组时仍要求全部声部。

同一播放器使用不同通道，每块调用 pollGroup 代替单独轮询。各声部用各自发音编号和共同版本发布。waiting 保持原播放，直到所有音频及通道就绪。switched 同时开始过渡，idle 表示全部已采用，ended 表示有声部已结束。重复通道、不同播放器、旧版本或仅部分已采用返回 stale。重新分组后应按新版本重新发布全部声部。可传入 2–16 个声部，实测两个合成测试声部，44.1/48/96 kHz，1/257/512 帧。

定位或重新发音时使用绑定播放器的构造函数。发音后调用 poll，将当时的发音编号和正编辑版本号随任务发送。零表示无对应发音。编号仅在同一播放器内有效，reset 后不复用。每次发音的版本号可从 1 重新开始。工作线程用原编号调用 publishFor。旧结果返回 stale 或在播放前丢弃，无编号的 publish 返回 invalid。停止时也调用 poll。旧构造函数仅用于单次发音。初始 PCM 或声部变更时重建传递对象。已在 44.1/48/96 kHz 测试过渡中定位、同 ID 重新发音和停止。

每次带编号的发音使用一个实例。宿主检查歌曲、歌手、声部、调音及呼吸标记。单个工作线程按递增正版本号发布。ready 表示已复制，full 可稍后重试，invalid 表示数据或位置不符，stale 表示旧版本。音频线程按最新请求版本调用 poll，丢弃过期待选音频。switched 开始过渡，idle 已采用，waiting 下次再查，stale 表示版本倒退，ended 表示结束。音频线程不可循环等待。包括前音衔接在内的引用结束后才复用槽位。保留初始音频和对象直到播放器 reset 且工作线程退出。48 kHz 双线程测试连续更新了 15 次。

为同一歌曲和声部预先渲染两段单次播放音频。宿主核验绑定并将两者保留至 reset。在音频线程两次 process 之间传入通道、发音 ID 和新旧 VocalSample，可在指定位置拆分音频块。播放器核对当前 PCM 指针、起点、长度、调音和呼吸标记，再按相同位置交叉淡化。循环、切换中或剩余时间不足时返回 false，播放不变。可在过渡后重试最新请求。音高不同可能在过渡期间产生干涉。未测试连续合成和 DAW 负载。

按声部调节技法强度时，使用 /2 录音映射表并填写 0 到 1 的数值 deliveryDepth。/1 拒绝此字段并保持倍率 1。颤音、上滑、下滑及重音强度只乘一次。零值仍会验证输入，并保留显式音高、强弱和独立呼吸。将更新后的映射表摘要传给 --recordings-sha256 并重新合成，无需修改歌曲文件。不支持实时自动化。

录音 WAV 示例在重音后将 dynamics 作为线性振幅倍率（0–1）应用一次。单点为常量，多点按片段相对 tick 使用 step 或 linear，包含两端。音符曲线只在定义区间内覆盖片段曲线，其余使用片段曲线或保持原样。前置辅音仅受片段控制，独立呼吸不变。拒绝重复作用域、帧冲突及其他表情参数。突变可能产生咔嗒声。

录音 WAV 可将上例的 kind 改为 accent。与元音重合至少 30 ms，两端渐变 5 ms，衰减时间常数 75 ms，增益上限为 1 + 0.38 × intensity。可与音高曲线或音高技法同时使用，重叠限制仅适用于同类控制。增益受 16 位余量限制，静音或无变化时拒绝处理。元音开始后 5–15 ms 的测试均方根比值在强度 0.5 和 1 时分别为 1.167 和 1.334。

音高技法可将上例加入 techniques 数组，目标音符不能同时使用 pitchCurves。按片段起点计算 tick，区间限于单个音符。图中数值为示例处理方式。强度默认为 0.5，零表示关闭。拒绝短于 20 ms、颤音不超过 90 ms、同类区间重叠以及同音符上的音高曲线。每 2 ms 设置控制点，辅音保持原样。元音内无非零控制点时拒绝处理。440 Hz 测试音每档强度测量 22 点，颤音误差在 2.27 音分以内。未试听真人歌声。

录音乐句会混入SDK生成的 breathEvents。起点可能提前，请使用返回的起点且勿重复叠加呼吸。强度为零或其他声部的呼吸不加入。呼吸之间或与前置辅音至音符结束区间重叠时拒绝合成。含呼吸最长60秒。编辑后请更新注册表。

宿主按音符ID注册 Recording 和WAV绝对路径，可信表最大1 MiB。单声部最多1024个音符、60秒。自动伸缩元音。辅音在拍前或拍点开始，前一元音事件须在下一辅音开始时结束。重叠音频最多混合144帧，未指定呼吸的休止处静音。按绝对起点原速播放一次 OSTFPCM1。--start 和 --frames 从完整渲染中截取。要求显式音素时刻。

fit_vowel=True 仅将元音伸缩至0.5～2倍，至少100毫秒，含辅音不超过4秒。辅音长度不匹配时拒绝。没有曲线时采用音符音高。未变速单次播放时向 seekPacket 传入已过的输出帧数，越界返回 false 且事件不变。请重新编译。下文为带曲线、不伸缩的情况。

prepare_score_note 将一个音符的 linear 或 step 曲线预先应用到录音元音。要求起音点、明确的IPA和语言，前置辅音及整音符元音时长匹配。不匹配或偏移超过约五个半音时报 ValueError。按返回的键和绝对起点播放一次 OSTFPCM1，不循环或重复弯音。每组测试信号测量五处，定位比较从起音后开始。未验证真人录音听感。

实验性 retune_vowel 在工作线程按周期叠加稳定单声元音。每个目标整数MIDI键单独准备，移调约±5半音。保留辅音字节、总长和时间标记。基准不符或输出不稳定会触发 ValueError。表中为合成信号的谐波峰值，未验证人声录音的共振峰或听感。

仅当 Recording.root 或别名注册音高设为 None 时，工作线程才测量三个60毫秒元音窗口。周期性弱、超出65～800 Hz或跨度超过35音分时返回 ValueError。整数音高跳过估算。重新编译后将小数MIDI值原样传给 prepareTuned，用于变速和提前量计算。仅测试稳态信号，不保持共振峰。

使用 prepare_timed_alias 时，48 kHz素材帧须满足 0 ≤ 混合终点（cross）≤ 拍点（anchor）≤ 稳定元音起点。先行发声为零时沿用元音起点，重叠为零时采用默认3毫秒。仅衔接稳定前音时从开头线性混合至 cross。elapsed 设为0，变速会改变时长。下段限制适用于原 prepare_alias。

部分支持 oto.ini。分别验证表（最多2 MiB）和WAV的哈希。默认UTF-8，可指定 encoding="cp932"。核对单个受支持假名和IPA，别名为空时使用无扩展名的文件名。毫秒参数依次为起点、辅音长度和尾部裁切量，负裁切量表示从起点开始的使用长度。请确认辅音结束后为稳定元音。重复匹配、未注册名称、非零先行发声或重叠会引发 ValueError。不自动裁切。

对可信预注册表调用 prepare_recording。歌手、版本、语言、IPA序列、SHA-256、MIDI基准键、起始帧、元音帧及结束帧必须匹配。使用原始WAV帧，结束帧不包含在内。元音到结尾须适合延音。单声道PCM16，44.1或48 kHz，最多8 MiB和4秒，元音至少100毫秒。44.1 kHz使用线性插值。不匹配或静音元音触发 ValueError。仅用测试信号验证，未验证真人录音音质。

VocalEnsemble 按输入顺序输出独立单声道音频。最多16声部，起音到最后结束事件最长60秒。ID和弯音按声部独立。工作线程调用 prepare 和 seek，失败时所有位置保持不变。render(dst, capacity, stride, n) 以 float 个数计，容量不足或 stride 小于 n 时不写入。实测两个声部互换歌手并对照单独播放。请逐包核对静音长度。

VocalPhrase 按顺序播放单通道预合成延音。宿主按速度图将元音起点和结束事件换算为绝对输出帧。sourceVowel 是48 kHz素材绝对帧。在工作线程准备并从头重放定位，保留音频并顺序调用 render。初始位置是首个起音。上限1024音、2048个弯音点，首个起音到最后结束或定位点最长60秒。ID重复、音符重叠或下一起音不晚于前一元音起点均返回 false，原播放不变。尾音可能延入休止。

向 planBentAttack 传入初值和同通道最多4096个变化点，按输出绝对帧排序，范围为±24半音。保持到下一点，同帧取最后值。播放时发送相同变化。顺序或范围无效时返回 false，输出不变。

预排正力度起音时调用 VocalPlayer::planAttack(attack, event, sourceVowel, target, bend)。输入已核对的48 kHz绝对元音帧和宿主绝对目标帧。扣除 elapsed 后按宿主帧就近取整，忽略 event.offset。位置无效或提前量不足时返回 false，保留 attack。播放时到元音起点为止保持相同的半音弯音值。变速后重新计算 target。需要提前调度。

仅在正力度起音时启用 VocalEvent::join。从辅音开始，在约3毫秒的线性混合期间继续播放前一波形并保留两个音频包。默认 false、无前音或过渡期间再次起音时使用常规渐变。请提前安排辅音，本例原速时比元音早3000帧。需重新编译。

从 origin 播放可保留吸气。键盘即时起音时，给 checked_attack 传入与 checked_sustain 相同的参数。返回值为原声部起点 voiceStartFrame 减去 origin，保留前置辅音。旧结果缺少此字段时请重新生成。已用两位歌手验证吸气中松踏板、换键和尾部呼气。

同键重触时为每次起音分配 VocalEvent::noteId（0～2147483647），结束时使用相同值。旧事件仍可能到达时请勿复用。每通道一声，后发优先。结束和零力度起音必须匹配通道、键和 ID。默认 −1 只匹配无 ID 的 MIDI，无法区分同键重复。CC64/120/123 作用于整个通道。其他动作带 ID 或值小于 −1 会拒绝整个块。请重新编译使用此头文件的程序。

单音时为 render_voice.py 添加 --sustain-plan。标准输出为 JSON，音频仍为 OSTFPCM1。收到可信工作进程的结果时固定哈希，用 checked_sustain 核对原始谱面、声部、歌手绑定和音频。直接传入 48 kHz 绝对帧。仅支持完整数据包和单个至少 100 毫秒的 IPA 元音。静音或重叠匹配不足时拒绝。仍可听到周期性变化。

VocalSample::sustain(first,end,overlap,search) 使用宿主指定的元音区间，单位为 48 kHz 相对帧。准备时向内移动起点以最小化重叠段平方误差。overlap 为 2–4096，search 为 0–2048，长度至少为 2 × overlap + search，并保留尾音。无效输入返回空 pcm。松键或松开 CC64 后过渡至原尾音。在循环前松键会淡出。排除辅音和呼吸。示例仍有周期性变化。

在音频线程外按歌手和音节准备素材，指定基准音高和是否包含呼吸。elapsed 为相对起点的 48 kHz 帧数。跳转或变速后由宿主重算时刻、重置并重发事件与控制值。16 个通道各支持一个声部和一个呼吸层，重触发过渡约 3 毫秒。process 支持最多 4096 个按偏移排序的事件，成功时覆盖单声道输出，失败时保持输出和状态，宿主应清零。处理期间无显式动态分配、锁和文件操作。未测实时期限。变速移调会改变长度和音色。普通播放在素材末尾停止，不保持共振峰。

check_recorded_delivery.py · 440 Hz calibration signal at 48 kHz. Seven zero-crossing pitch estimates with layered scoop, vibrato and fall differed from the target by at most 1.70 cents. The measurement does not cover sung recordings.

### Recorded vowel · C++ worker

[transposeRecordedVowel](../../../../sdk/singing-dsp/README.md#api) → [check_bank_note.cpp](../../../../../../../examples/sdk/offline-singing/clap/check_bank_note.cpp) → [live-recordings/1](../../../../../../../examples/sdk/offline-singing/clap/live_formants.h). Build the C++ bank test and CLAP receiver first. Use the local example folder as the working directory and point the commands at your binaries.

```powershell
python -B -X utf8 check_bank_note.py ./check.exe --spectral --clap ./live.exe ./live.clap
```

With --spectral, the Python worker verifies and decodes the alias, then submits the original packet, fractional tuning and vowel marker to the C++ worker. Keep the singer, bank, key, IPA and marker bindings when returning the packet. Without this option the existing Python overlap-add route is unchanged. The spectral test uses full-rate autocorrelation in three 60 ms windows because decimation can misidentify a subharmonic in all three. Windows x64, 11 local Japanese units at MIDI 65, maximum absolute median error below 0.05 cent. This measures pitch on those samples only. Private recordings are not included.

[VocalEvent::alignVowel](../../../../sdk/singing-dsp/README.md#api) · [CLAP phase test](formant-instrument.md)

[VowelSpectrum and VocalEvent::spectrum](../../../../sdk/singing-dsp/README.md#api) · [Live calibration](formant-instrument.md)

[Cycle interpolation and memory](../../../../sdk/singing-dsp/README.md#api) · [Recorded phrase measurements](formant-instrument.md)
