# Audio triad evidence · Theory 0.24.0-rc.1

[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [API](#api) · [Example](#example)

Machine-assisted text · 機械支援 · Traducción asistida · 机器辅助编写

<a id="en"></a>
## Audio triad evidence

Inspect a decoded audio block or twelve pitch-class powers. Report a major or minor triad only with sufficient evidence. Preserve silence and ambiguous windows as gaps.

<a id="ja"></a>
## 音声からの三和音推定

デコード済みの音声または12音の強さから、根拠が十分なときだけ長三和音・短三和音を推定します。無音や候補が拮抗した区間は空白のまま残します。

<a id="es"></a>
## Estimación de tríadas en audio

Analiza audio decodificado o doce energías de clase tonal. Propón una tríada mayor o menor solo con evidencia suficiente. Conserva los silencios y empates sin asignar.

<a id="zh"></a>
## 音频三和弦估计

分析已解码音频或十二个音级的能量。仅在证据充分时给出大三和弦或小三和弦候选。静音或结果接近的区间保留为空。

<a id="api"></a>
## C++17 API

At fixed tempo join adjacent equal triads. Silence splits them even if it rounds to zero ticks.

一定テンポで同じ三和音が連続したら結合します。無音が丸めで 0 tick になっても区間を分けます。

Con tempo fijo se unen tríadas iguales contiguas. El silencio las separa incluso si se redondea a cero pulsos.

固定速度下合并相邻的相同三和弦。即使静音舍入为零 tick，也会分段。

`TriadTimeline(double sampleRate, int ppq, double bpm)` takes 8000–384000 Hz, positive ticks per quarter and positive quarter notes per minute. `void append(std::int64_t start, std::int64_t end, const TriadEstimate& estimate)` accepts ordered nonoverlapping nonempty sample ranges [start,end) from zero. Round each absolute endpoint to nearest tick, ties up. Skip zero-length results and all non-detections. A gap breaks continuity. `const std::vector<TriadSpan>& spans() const` returns borrowed results with start and duration in ticks, root 0–11 and third 3 or 4. Copy before further appends. Invalid clocks, ranges or detected triads throw std::invalid_argument. Tick overflow throws std::overflow_error. For tempo changes supply a separate host mapping.

```cpp
#include "audio.hpp"
int main() {
    using namespace ostf::theory;
    ChromaEnergy power{};
    power[0]=power[4]=power[7]=8;
    auto chord=classifyTriad(power,512);
    TriadTimeline line(44100,961,120);
    line.append(0,22050,chord);
    line.append(22050,44100,chord);
    return line.spans().size()==1 && line.spans()[0].duration==1922 ? 0 : 1;
}
// samples 0       22050       44100
// ticks   0---------961--------1922
```

Include [audio.hpp](audio.hpp) in a control or offline analysis worker. All names are in ostf::theory. No audio framework, file access, rendering or editing is required. Existing JavaScript and Python callers need no migration. Test with [check_audio.cpp](check_audio.cpp).

- `TriadAnalyzer(double sampleRate)` prepares 48 Goertzel bins for MIDI 36–83, A4 at 440 Hz. Rates are 8000–384000 Hz inclusive. Construct once per rate. `int minimumSamples() const noexcept` returns the minimum number of input samples per channel.
- `TriadEstimate analyze(const float* const* planes, int channels, int count, TriadGate gate = {}) const` reads channels positive planar float buffers with at least count samples each. Count is nonnegative. Use normalized PCM. A stride of floor(sampleRate/8000) averages consecutive samples. Use the central 2048 reduced frames or all available complete frames if fewer. Below 512 frames return shortBlock with zero frames. Otherwise apply a Hann window and sum per-channel powers by pitch class. The host chooses block starts and hop. Use TriadTimeline for fixed tempo.
- `TriadEstimate classifyTriad(const ChromaEnergy& energy, int frames, TriadGate gate = {})` reads twelve finite nonnegative linear powers starting at C and a positive window length. Adjust energyFloor for the input normalization. Default gate fields minimumTone, coverage, separation and energyFloor are 0.045, 0.65, 0.045 and 0.000001. The first three are fractions in [0,1]. The floor is nonnegative. Quiet means zero total or power below frames squared times the floor. Each tone must reach minimumTone of total. Winning power must reach coverage and beat the runner by at least separation of total. With separation zero, equal candidates follow ascending root and then minor before major.
- Results contain energy, frames, total, best, runner, root, third and status. Only TriadStatus::detected supplies a root (0–11) and third (3 or 4 semitones). The fifth is 7. Other statuses shortBlock, quiet, incomplete and ambiguous have root −1 and third 0. Scores are powers, not probabilities. Invalid rates, pointers, counts, analyzed samples, powers and thresholds throw std::invalid_argument. Short blocks skip threshold evaluation.
- Only stationary major and minor triads are tested. An estimate cannot establish a key, bass inversion or track isolation. Downsampling can alias high frequencies. Evaluate on the intended material before using suggestions.

<a id="example"></a>
## Example · 実行例 · Ejemplo · 示例

```cpp
#include "audio.hpp"
#include <iostream>
int main() {
    ostf::theory::ChromaEnergy power{};
    power[0] = power[4] = power[7] = 8;
    const auto result = ostf::theory::classifyTriad(power, 2048);
    std::cout << result.root << " " << result.third << " " << result.best;
}
```

```text
pitch class     0     4     7
power           8     8     8
result        root 0   third 4   best 24
```
