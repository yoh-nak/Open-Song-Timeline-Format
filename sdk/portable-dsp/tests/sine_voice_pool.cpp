// SPDX-License-Identifier: MIT
#include <portable_dsp/sine_voice_pool.hpp>

#include <array>
#include <iterator>

namespace {

using namespace portable_dsp;
constexpr ProcessSpec spec{48000, 8, 2};

constexpr SineVoiceEvent on(std::size_t frame, std::uint32_t id, double hz = 12000) {
    return {frame, SineVoiceEventKind::note_on, id, hz, .5f};
}
constexpr SineVoiceEvent off(std::size_t frame, std::uint32_t id) {
    return {frame, SineVoiceEventKind::note_off, id};
}

bool matches_independent_voices() {
    constexpr SineVoicePoolSettings settings{{0, 4}, 2, 5, 4096};
    SineVoicePool pool;
    if (!pool.prepare(spec, settings)) return false;
    constexpr SineVoiceEvent events[]{on(0, 10), on(0, 20, 6000), off(1, 20), off(2, 99), on(5, 30)};
    std::array<float, 16> mixed{}, left_voice{}, right_voice{};
    if (!pool.process(mixed.data(), 8, events, 5)) return false;

    SineVoice a, b;
    constexpr SineVoiceEvent voice_a[]{on(0, 10)};
    constexpr SineVoiceEvent voice_b[]{on(0, 20, 6000), off(1, 20), on(5, 30)};
    if (!a.prepare(spec, settings.envelope) || !b.prepare(spec, settings.envelope) ||
        !a.process(left_voice.data(), 8, voice_a, 1) || !b.process(right_voice.data(), 8, voice_b, 3)) return false;
    for (std::size_t i = 0; i < mixed.size(); ++i) {
        if (mixed[i] != left_voice[i] + right_voice[i]) return false;
    }

    pool.reset();
    std::array<float, 8> left{}, right{};
    float* head[]{left.data(), right.data()};
    float* tail[]{left.data() + 4, right.data() + 4};
    constexpr SineVoiceEvent third[]{on(1, 30)};
    if (pool.process_planar(nullptr, 4, 2, events, 4) ||
        !pool.process_planar(head, 4, 2, events, 4) ||
        !pool.process_planar(tail, 4, 2, third, 1)) return false;
    for (std::size_t i = 0; i < left.size(); ++i) {
        if (left[i] != mixed[2 * i] || right[i] != left[i]) return false;
    }
    return true;
}

bool overflow_preserves_state() {
    SineVoicePool pool, reference;
    constexpr SineVoicePoolSettings settings{{0, 3}, 1, 2, 4096};
    if (!pool.prepare(spec, settings) || !reference.prepare(spec, settings)) return false;
    const auto first = on(0, 1);
    std::array<float, 4> output{}, expected{};
    if (!pool.process(output.data(), 2, &first, 1) || !reference.process(expected.data(), 2, &first, 1)) return false;
    constexpr SineVoiceEvent exhausted[]{off(0, 1), on(1, 2)};
    constexpr SineVoiceEvent invalid[]{off(0, 1), on(1, 2, 24000)};
    constexpr SineVoiceEvent too_many[]{off(0, 1), off(0, 3), off(0, 4)};
    const auto previous = output;
    if (pool.process(output.data(), 2, exhausted, 2) || pool.process(output.data(), 2, invalid, 2) ||
        pool.process(output.data(), 2, too_many, 3) || output != previous ||
        pool.prepare(spec, {{0, 3}, 2, 8, 0})) return false;
    if (!pool.process(output.data(), 2) || !reference.process(expected.data(), 2) || output != expected) return false;

    const auto release = off(0, 1);
    if (!pool.process(output.data(), 2, &release, 1)) return false;
    const auto earliest = on(1, 2);
    return pool.process(output.data(), 2, &earliest, 1) && output[2] == 0;
}

bool immediate_reuse_and_retrigger() {
    SineVoicePool pool;
    if (!pool.prepare(spec, {{0, 0}, 1, 4, 4096})) return false;
    constexpr SineVoiceEvent events[]{on(0, 0), on(1, 0), off(2, 0), on(2, 3)};
    std::array<float, 8> stereo{};
    return pool.process(stereo.data(), 4, events, 4) &&
        stereo == std::array<float, 8>{0, 0, .5f, .5f, 0, 0, .5f, .5f};
}

bool choke_reuses_a_releasing_slot_at_the_same_frame() {
    SineVoicePool pool;
    if (!pool.prepare(spec, {{0, 8}, 1, 4, 4096})) return false;
    constexpr auto choke = SineVoiceEventKind::note_choke;
    const SineVoiceEvent initial[]{on(0, 10), off(2, 10)};
    std::array<float, 6> first{};
    if (!pool.process(first.data(), 3, initial, std::size(initial)) || first[2] != .5f) return false;
    std::array<float, 4> left{99, 99, 99, 99}, right = left;
    float* channels[]{left.data(), right.data()};
    constexpr SineVoiceEvent wrong_id[]{{0, choke, 20}, on(0, 20)};
    constexpr SineVoiceEvent replace[]{{0, choke, 10}, on(0, 20)};
    if (pool.process_planar(channels, 4, 2, wrong_id, std::size(wrong_id)) || left[0] != 99 || right[0] != 99 ||
        !pool.process_planar(channels, 4, 2, replace, std::size(replace))) return false;
    return left == right && left[0] == 0 && left[1] == .5f && left[3] == -.5f;
}

bool drops_only_new_note_ons_when_requested() {
    SineVoicePool pool;
    SineVoice reference;
    constexpr SineVoiceSettings envelope{0, 2};
    if (!pool.prepare(spec, {envelope, 1, 5, 4096, SineVoiceLimitBehavior::drop_note_on}) ||
        !reference.prepare(spec, envelope)) return false;
    constexpr SineVoiceEvent full[]{on(0, 10), on(1, 20), off(2, 10), on(3, 30), on(4, 40)};
    constexpr SineVoiceEvent admitted[]{on(0, 10), off(2, 10), on(4, 40)};
    std::array<float, 16> actual{}, expected{};
    if (!pool.process(actual.data(), 8, full, 5) || pool.dropped_note_ons() != 2 ||
        !reference.process(expected.data(), 8, admitted, 3) || actual != expected) return false;

    constexpr auto invalid = on(0, 50, 24000);
    if (pool.process(actual.data(), 8, &invalid, 1) || pool.dropped_note_ons() != 2 || actual != expected ||
        !pool.process(actual.data(), 8) || pool.dropped_note_ons() != 0 ||
        !reference.process(expected.data(), 8) || actual != expected) return false;
    pool.reset();
    return pool.dropped_note_ons() == 0;
}

bool note_gain_updates_only_the_matched_voice_and_keeps_its_slot() {
    SineVoicePool pool;
    if (!pool.prepare(spec, {{0, 4}, 2, 8, 4096})) return false;
    constexpr auto gain = SineVoiceEventKind::note_gain;
    constexpr SineVoiceEvent attack[]{on(0, 10), on(0, 20), {1, gain, 10, 0, .125f}, {3, gain, 99, 0, 0}};
    std::array<float, 8> first{}, second{};
    constexpr auto extra = on(2, 30);
    constexpr SineVoiceEvent release[]{off(0, 10), {1, gain, 10, 0, 1}};
    if (!pool.process(first.data(), 4, attack, std::size(attack)) || first[2] != .625f || first[6] != -.625f ||
        pool.process(second.data(), 4, &extra, 1) || second[4] != 0 ||
        !pool.process(second.data(), 4, release, std::size(release))) return false;
    return second[2] == .5625f && second[3] == .5625f && second[6] == -.5f && second[7] == -.5f;
}

bool frequency_change_updates_only_the_matched_slot() {
    SineVoicePool pool;
    SineVoice tuned, untouched;
    if (!pool.prepare(spec, {{0, 4}, 2, 8, 4096}) || !tuned.prepare(spec) || !untouched.prepare(spec)) return false;
    constexpr SineVoiceEvent update{1, SineVoiceEventKind::note_frequency, 10, 6000, 0};
    constexpr SineVoiceEvent events[]{on(0, 10), on(0, 20), update};
    constexpr SineVoiceEvent tuned_events[]{events[0], update};
    std::array<float, 16> mixed{}, a{}, b{};
    if (!pool.process(mixed.data(), 8, events, std::size(events)) ||
        !tuned.process(a.data(), 8, tuned_events, std::size(tuned_events)) ||
        !untouched.process(b.data(), 8, events + 1, 1)) return false;
    for (std::size_t i = 0; i < mixed.size(); ++i) {
        if (mixed[i] != a[i] + b[i]) return false;
    }
    return true;
}

}  // namespace

int main() {
    return matches_independent_voices() && overflow_preserves_state() && immediate_reuse_and_retrigger() &&
        choke_reuses_a_releasing_slot_at_the_same_frame() && drops_only_new_note_ons_when_requested() &&
        note_gain_updates_only_the_matched_voice_and_keeps_its_slot() &&
        frequency_change_updates_only_the_matched_slot() ? 0 : 1;
}
