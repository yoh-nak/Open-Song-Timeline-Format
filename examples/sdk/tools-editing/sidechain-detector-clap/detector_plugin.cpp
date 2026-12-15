// SPDX-License-Identifier: MIT
#include <clap/clap.h>

#include "../sidechain_detector_tap.hpp"
#ifdef OSTF_SIDECHAIN_SCALAR_REFERENCE
#include "../sidechain_reference.hpp"
#else
#include <portable_dsp/compressor.hpp>
#endif
#ifdef OSTF_SIDECHAIN_WINDOWS_OBSERVATION
#include "../../../../sdk/portable-dsp/examples/common/windows_process_observation.hpp"
#include "windows_callback_wait.hpp"
#include <filesystem>
#include <optional>
#endif

#include <algorithm>
#include <array>
#include <chrono>
#include <charconv>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <new>

namespace {
constexpr uint32_t sample_rate = 48000;
constexpr uint32_t project_origin = 4096;
constexpr uint32_t fixture_frames = 3000;
constexpr uint32_t maximum_repeats = 32;
constexpr std::size_t maximum_trace_rows = 4096;
using Clock = std::chrono::steady_clock;
constexpr std::array<uint32_t, 9> span_ends{257, 258, 738, 1024, 1536, 2048, 2747, 2748, fixture_frames};
struct Point { uint32_t frame; double gain_db; };
constexpr std::array<Point, 6> curve{{{0, 0}, {503, 0}, {1024, -6.0206}, {1463, -6.0206}, {1753, 0}, {2999, 0}}};
constexpr const char* features[]{CLAP_PLUGIN_FEATURE_AUDIO_EFFECT, CLAP_PLUGIN_FEATURE_COMPRESSOR,
                                 CLAP_PLUGIN_FEATURE_STEREO, nullptr};
constexpr clap_plugin_descriptor_t descriptor{
    CLAP_VERSION, "org.ostf.test.live-sidechain-partition", "OSTF Test Sidechain Partition",
    "OSTF contributors", "", "", "", "0.1.0-dev", "Sidechain callback reference fixture", features,
};

struct Span {
    uint32_t project_frame, frames, host_frame, host_frames;
    long long elapsed;
    std::array<unsigned long long, 5> activity{};
};

struct CallbackWindow {
    uint32_t project_frame, frames;
    long long elapsed;
    std::array<unsigned long long, 5> activity{};
#ifdef OSTF_SIDECHAIN_WINDOWS_OBSERVATION
    DWORD thread_id{};
    LARGE_INTEGER start_qpc{}, end_qpc{};
#endif
};

struct Fixture {
    clap_plugin_t plugin{};
#ifdef OSTF_SIDECHAIN_SCALAR_REFERENCE
    ostf_adoption_example::SidechainReference compressor;
#else
    portable_dsp::Compressor compressor;
#endif
    ostf_adoption_example::SidechainDetectorTap<fixture_frames * maximum_repeats> tap;
    ostf_adoption_example::SidechainDetectorTap<fixture_frames * maximum_repeats> output_tap;
    std::array<float, fixture_frames> detector{};
    std::array<Span, maximum_trace_rows> spans{};
    std::size_t span_count{};
    std::array<CallbackWindow, maximum_trace_rows> callbacks{};
    std::size_t callback_count{};
    uint32_t maximum_block{};
    uint32_t repeats{1};
    bool processing{};
    const char* trace_path{};
    const char* tap_path{};
    const char* output_path{};
#ifdef OSTF_SIDECHAIN_WINDOWS_OBSERVATION
    std::optional<portable_dsp_example::HeapObservation> heap;
    portable_dsp_example::IoObservation io;
    bool measure_callback_activity{};
    LARGE_INTEGER qpc_frequency{};
    std::optional<ostf_adoption_example::CallbackWaitSampler> wait_sampler;
#endif
};

Fixture& instance(const clap_plugin_t* plugin) noexcept {
    return *static_cast<Fixture*>(plugin->plugin_data);
}

double gain_at(uint32_t frame) noexcept {
    const auto next = std::upper_bound(curve.begin(), curve.end(), frame,
        [](uint32_t sample, const Point& point) { return sample < point.frame; });
    if (next == curve.end()) return 1.0;
    const auto& prior = *(next - 1);
    const double fraction = static_cast<double>(frame - prior.frame) / (next->frame - prior.frame);
    return std::pow(10.0, (prior.gain_db + fraction * (next->gain_db - prior.gain_db)) / 20.0);
}

bool CLAP_ABI activate(const clap_plugin_t* plugin, double rate, uint32_t minimum, uint32_t maximum) noexcept {
    if (rate != sample_rate || !minimum || maximum < minimum || maximum > 65536) return false;
    auto& self = instance(plugin);
    self.trace_path = std::getenv("OSTF_SIDECHAIN_WITNESS");
    self.tap_path = std::getenv("OSTF_SIDECHAIN_DETECTOR_TAP");
    self.output_path = std::getenv("OSTF_SIDECHAIN_OUTPUT_TAP");
    self.span_count = 0;
    self.callback_count = 0;
    self.maximum_block = maximum;
    self.repeats = 1;
    if (const char* repeat = std::getenv("OSTF_SIDECHAIN_REPEAT_COUNT")) {
        const auto* end = repeat + std::strlen(repeat);
        const auto parsed = std::from_chars(repeat, end, self.repeats);
        if (parsed.ec != std::errc{} || parsed.ptr != end || !self.repeats || self.repeats > maximum_repeats) return false;
    }
    const auto frames = fixture_frames * self.repeats;
    if (!self.tap.begin(project_origin, frames) || !self.output_tap.begin(project_origin, frames)) return false;
#ifdef OSTF_SIDECHAIN_WINDOWS_OBSERVATION
    self.io = {};
    self.heap.reset();
    self.wait_sampler.reset();
    const auto* scope = std::getenv("OSTF_SIDECHAIN_ACTIVITY_SCOPE");
    if (scope && std::strcmp(scope, "callback") != 0) return false;
    self.measure_callback_activity = scope != nullptr;
    if (self.measure_callback_activity && !std::getenv("OSTF_SIDECHAIN_ACTIVITY_MODULE")) return false;
    if (self.measure_callback_activity &&
        (!QueryPerformanceFrequency(&self.qpc_frequency) || self.qpc_frequency.QuadPart < 1)) return false;
    if (const auto* module = std::getenv("OSTF_SIDECHAIN_ACTIVITY_MODULE")) {
        try {
            self.heap.emplace();
            if (!self.io.calibrate(std::filesystem::path(module).c_str()) ||
                !self.heap->install([] {
                    auto sample = new (std::nothrow) unsigned char[1024];
                    if (!sample) return false;
                    static_cast<volatile unsigned char*>(sample)[0] = 1;
                    delete[] sample;
                    return true;
                })) {
                self.heap.reset();
                return false;
            }
        } catch (...) {
            self.heap.reset();
            return false;
        }
    }
    if (std::getenv("OSTF_SIDECHAIN_WAIT_SAMPLES")) {
        if (!self.heap || !self.measure_callback_activity) return false;
        self.wait_sampler.emplace();
        if (!self.wait_sampler->start()) return false;
    }
#endif
#ifdef OSTF_SIDECHAIN_SCALAR_REFERENCE
    self.compressor.reset();
    return true;
#else
    try {
        return self.compressor.prepare({rate, maximum, 2}, {-18, 4, 0, 0, 2400, 0});
    } catch (...) {
        return false;
    }
#endif
}

void write_trace(const Fixture& self) noexcept {
    if (!self.trace_path || !self.span_count) return;
    auto* file = std::fopen(self.trace_path, "w");
    if (!file) return;
    std::fprintf(file, "{\"sampleRateHz\":%u,\"omitted\":0,\"spans\":[", sample_rate);
    for (std::size_t i = 0; i < self.span_count; ++i) {
        const auto& span = self.spans[i];
        std::fprintf(file, "%s[%u,%u,%u,%u,%lld]", i ? "," : "", span.project_frame, span.frames,
                     span.host_frame, span.host_frames, span.elapsed);
    }
    std::fprintf(file, "],\"callbackWindows\":[");
    for (std::size_t i = 0; i < self.callback_count; ++i) {
        const auto& callback = self.callbacks[i];
        std::fprintf(file, "%s[%u,%u,%lld]", i ? "," : "", callback.project_frame, callback.frames, callback.elapsed);
    }
    std::fprintf(file, "]");
    if (self.repeats != 1) std::fprintf(file, ",\"fixtureRepeatCount\":%u", self.repeats);
#ifdef OSTF_SIDECHAIN_WINDOWS_OBSERVATION
    if (self.heap && self.measure_callback_activity) {
        std::fprintf(file, ",\"callbackClock\":{\"clock\":\"windows-qpc\",\"frequencyHz\":%lld,"
                     "\"processId\":%lu,\"windows\":[", self.qpc_frequency.QuadPart, GetCurrentProcessId());
        for (std::size_t i = 0; i < self.callback_count; ++i) {
            const auto& callback = self.callbacks[i];
            std::fprintf(file, "%s[%u,%u,%lu,%lld,%lld]", i ? "," : "", callback.project_frame, callback.frames,
                         callback.thread_id, callback.start_qpc.QuadPart, callback.end_qpc.QuadPart);
        }
        std::fprintf(file, "]}");
        std::fprintf(file, ",\"wholeCallbackActivity\":{\"heapScope\":\"plugin-callback-thread\","
                     "\"heapMethod\":\"msvc-debug-crt-hook\",\"controlAllocations\":%zu,\"controlFrees\":%zu,"
                     "\"ioScope\":\"process-during-plugin-callback\",\"ioMethod\":\"windows-process-io-counters\","
                     "\"controlReadOperations\":%llu,\"spans\":[",
                     self.heap->control.allocations, self.heap->control.frees, self.io.control[0]);
        for (std::size_t i = 0; i < self.callback_count; ++i) {
            const auto& callback = self.callbacks[i];
            const auto& a = callback.activity;
            std::fprintf(file, "%s[%u,%u,%llu,%llu,%llu,%llu,%llu]", i ? "," : "", callback.project_frame,
                         callback.frames, a[0], a[1], a[2], a[3], a[4]);
        }
        std::fprintf(file, "]}");
    } else if (self.heap) {
        std::fprintf(file, ",\"activity\":{\"heapScope\":\"dsp-process-thread\",\"heapMethod\":\"msvc-debug-crt-hook\","
                     "\"controlAllocations\":%zu,\"controlFrees\":%zu,\"ioScope\":\"process-during-dsp-windows\","
                     "\"ioMethod\":\"windows-process-io-counters\",\"controlReadOperations\":%llu,\"spans\":[",
                     self.heap->control.allocations, self.heap->control.frees, self.io.control[0]);
        for (std::size_t i = 0; i < self.span_count; ++i) {
            const auto& span = self.spans[i];
            const auto& a = span.activity;
            std::fprintf(file, "%s[%u,%u,%llu,%llu,%llu,%llu,%llu]", i ? "," : "", span.project_frame,
                         span.frames, a[0], a[1], a[2], a[3], a[4]);
        }
        std::fprintf(file, "]}");
    }
#endif
#ifdef OSTF_SIDECHAIN_WINDOWS_OBSERVATION
    if (self.wait_sampler) self.wait_sampler->write(file);
#endif
    std::fprintf(file, "}\n");
    std::fclose(file);
}

void CLAP_ABI deactivate(const clap_plugin_t* plugin) noexcept {
    auto& self = instance(plugin);
    self.processing = false;
#ifdef OSTF_SIDECHAIN_WINDOWS_OBSERVATION
    if (self.wait_sampler) self.wait_sampler->stop();
#endif
    write_trace(self);
    if (self.tap_path) self.tap.write(self.tap_path);
    if (self.output_path) self.output_tap.write(self.output_path);
#ifdef OSTF_SIDECHAIN_WINDOWS_OBSERVATION
    self.heap.reset();
#endif
}

bool run_dsp(Fixture& self, const float* const* program, float* const* output, uint32_t frames) noexcept {
#ifdef OSTF_SIDECHAIN_SCALAR_REFERENCE
    for (uint32_t frame = 0; frame < frames; ++frame) {
        const auto sample = self.compressor.process(program[0][frame], program[1][frame], self.detector[frame]);
        output[0][frame] = sample[0];
        output[1][frame] = sample[1];
    }
    return true;
#else
    const float* key[]{self.detector.data()};
    return self.compressor.process_sidechain_planar(program, output, frames, 2, key, 1);
#endif
}

bool measure(Fixture& self, Span& span, const float* const* program, float* const* output) noexcept {
#ifdef OSTF_SIDECHAIN_WINDOWS_OBSERVATION
    const bool observe = self.heap && !self.measure_callback_activity;
    const auto before = observe ? self.heap->processing : portable_dsp_example::HeapCounts{};
    portable_dsp_example::IoObservation::Counters counts{};
    if (observe && !self.io.begin()) return false;
    if (observe) self.heap->begin();
#endif
    const auto start = Clock::now();
    const bool passed = run_dsp(self, program, output, span.frames);
    span.elapsed = std::chrono::duration_cast<std::chrono::nanoseconds>(Clock::now() - start).count();
#ifdef OSTF_SIDECHAIN_WINDOWS_OBSERVATION
    if (observe) {
        self.heap->end();
        if (!self.io.end(counts)) return false;
        span.activity = {self.heap->processing.allocations - before.allocations,
                         self.heap->processing.frees - before.frees, counts[0], counts[1], counts[2]};
    }
#endif
    return passed;
}

clap_process_status process_audio(Fixture& self, const clap_process_t* block) noexcept {
    if (!self.processing || !block || !block->frames_count || block->frames_count > self.maximum_block ||
        block->audio_inputs_count != 2 || block->audio_outputs_count != 1 ||
        !block->audio_inputs || !block->audio_outputs) return CLAP_PROCESS_ERROR;
    const auto& program = block->audio_inputs[0];
    const auto& detector = block->audio_inputs[1];
    auto& output = block->audio_outputs[0];
    if (program.channel_count != 2 || detector.channel_count != 1 || output.channel_count != 2 ||
        !program.data32 || !program.data32[0] || !program.data32[1] || !detector.data32 || !detector.data32[0] ||
        !output.data32 || !output.data32[0] || !output.data32[1]) return CLAP_PROCESS_ERROR;
    output.constant_mask = 0;
    const auto* transport = block->transport;
    constexpr auto clock_flags = CLAP_TRANSPORT_IS_PLAYING | CLAP_TRANSPORT_HAS_SECONDS_TIMELINE;
    const auto project = transport && (transport->flags & clock_flags) == clock_flags ?
        std::llround(transport->song_pos_seconds * (static_cast<double>(sample_rate) / CLAP_SECTIME_FACTOR)) : -1;
    const auto end = project + block->frames_count;
    const auto fixture_end = project_origin + fixture_frames * self.repeats;
    if (project < 0 || project >= fixture_end || end <= project_origin) {
        for (unsigned channel = 0; channel < 2; ++channel)
            std::fill_n(output.data32[channel], block->frames_count, 0.0f);
        return CLAP_PROCESS_CONTINUE;
    }
    const auto host_start = static_cast<uint32_t>(project);
    const auto first = std::max(host_start, project_origin) - host_start;
    const auto stop = std::min(static_cast<uint32_t>(end), fixture_end) - host_start;
    for (unsigned channel = 0; channel < 2; ++channel) {
        std::fill_n(output.data32[channel], first, 0.0f);
        std::fill(output.data32[channel] + stop, output.data32[channel] + block->frames_count, 0.0f);
    }
    for (auto offset = first; offset < stop;) {
        if (self.span_count == self.spans.size()) return CLAP_PROCESS_ERROR;
        const auto frame = (host_start + offset - project_origin) % fixture_frames;
        const auto next = *std::upper_bound(span_ends.begin(), span_ends.end(), frame);
        const auto frames = std::min(stop - offset, next - frame);
        const auto first_gain = gain_at(frame);
        const auto last_gain = gain_at(frame + frames - 1);
        const auto width = std::max(1u, frames - 1);
        const auto* raw = detector.data32[0] + offset;
        for (uint32_t i = 0; i < frames; ++i)
            self.detector[i] = static_cast<float>(raw[i] * (first_gain + (last_gain - first_gain) * i / width));
        if (!self.tap.record(host_start + offset, raw, self.detector.data(), frames)) return CLAP_PROCESS_ERROR;
        const float* inputs[]{program.data32[0] + offset, program.data32[1] + offset};
        float* outputs[]{output.data32[0] + offset, output.data32[1] + offset};
        Span span{host_start + offset, frames, host_start, block->frames_count, 0};
        if (!measure(self, span, inputs, outputs)) return CLAP_PROCESS_ERROR;
        if (self.output_path && !self.output_tap.record(span.project_frame, outputs[0], outputs[1], frames))
            return CLAP_PROCESS_ERROR;
        self.spans[self.span_count++] = span;
        offset += frames;
    }
    return CLAP_PROCESS_CONTINUE;
}

clap_process_status CLAP_ABI process(const clap_plugin_t* plugin, const clap_process_t* block) noexcept {
    const auto start = Clock::now();
    auto& self = instance(plugin);
    const auto first = self.span_count;
#ifdef OSTF_SIDECHAIN_WINDOWS_OBSERVATION
    const bool observe = self.heap && self.measure_callback_activity;
    const auto before = observe ? self.heap->processing : portable_dsp_example::HeapCounts{};
    portable_dsp_example::IoObservation::Counters counts{};
    LARGE_INTEGER start_qpc{}, end_qpc{};
    const DWORD thread_id = observe ? GetCurrentThreadId() : 0;
    if (observe && !QueryPerformanceCounter(&start_qpc)) return CLAP_PROCESS_ERROR;
    if (observe && !self.io.begin()) return CLAP_PROCESS_ERROR;
    if (observe) self.heap->begin();
    if (self.wait_sampler) self.wait_sampler->begin_callback(thread_id);
#endif
    const auto status = process_audio(self, block);
#ifdef OSTF_SIDECHAIN_WINDOWS_OBSERVATION
    if (self.wait_sampler) self.wait_sampler->end_callback();
    if (observe) {
        self.heap->end();
        if (!self.io.end(counts) || !QueryPerformanceCounter(&end_qpc)) return CLAP_PROCESS_ERROR;
    }
#endif
    const auto elapsed = std::chrono::duration_cast<std::chrono::nanoseconds>(Clock::now() - start).count();
    if (status == CLAP_PROCESS_CONTINUE && self.span_count != first) {
        if (self.callback_count == self.callbacks.size()) return CLAP_PROCESS_ERROR;
        const auto& span = self.spans[first];
        auto& window = self.callbacks[self.callback_count++];
        window = {span.host_frame, span.host_frames, elapsed};
#ifdef OSTF_SIDECHAIN_WINDOWS_OBSERVATION
        if (observe) {
            window.activity = {self.heap->processing.allocations - before.allocations,
                               self.heap->processing.frees - before.frees, counts[0], counts[1], counts[2]};
            window.thread_id = thread_id;
            window.start_qpc = start_qpc;
            window.end_qpc = end_qpc;
        }
#endif
    }
    return status;
}

uint32_t CLAP_ABI port_count(const clap_plugin_t*, bool input) noexcept { return input ? 2 : 1; }
bool CLAP_ABI port_info(const clap_plugin_t*, uint32_t index, bool input, clap_audio_port_info_t* info) noexcept {
    if (!info || index >= port_count(nullptr, input)) return false;
    *info = {};
    const bool detector = input && index == 1;
    info->id = detector ? 2 : input ? 0 : 1;
    std::snprintf(info->name, sizeof(info->name), "%s", detector ? "Sidechain" : input ? "Stereo In" : "Stereo Out");
    info->flags = detector ? 0 : CLAP_AUDIO_PORT_IS_MAIN;
    info->channel_count = detector ? 1 : 2;
    info->port_type = detector ? CLAP_PORT_MONO : CLAP_PORT_STEREO;
    info->in_place_pair = CLAP_INVALID_ID;
    return true;
}
constexpr clap_plugin_audio_ports_t ports{port_count, port_info};
const clap_plugin_t* CLAP_ABI create(const clap_plugin_factory_t*, const clap_host_t* host, const char* id) noexcept {
    if (!host || !id || !clap_version_is_compatible(host->clap_version) || std::strcmp(id, descriptor.id)) return nullptr;
    auto* fixture = new (std::nothrow) Fixture;
    if (!fixture) return nullptr;
    fixture->plugin = {&descriptor, fixture,
        [](const clap_plugin_t*) { return true; },
        [](const clap_plugin_t* plugin) { delete &instance(plugin); },
        activate, deactivate,
        [](const clap_plugin_t* plugin) { return instance(plugin).processing = true; },
        [](const clap_plugin_t* plugin) { instance(plugin).processing = false; },
        [](const clap_plugin_t* plugin) { instance(plugin).compressor.reset(); },
        process,
        [](const clap_plugin_t*, const char* id) -> const void* {
            return id && !std::strcmp(id, CLAP_EXT_AUDIO_PORTS) ? &ports : nullptr;
        },
        [](const clap_plugin_t*) {}};
    return &fixture->plugin;
}
constexpr clap_plugin_factory_t factory{
    [](const clap_plugin_factory_t*) -> uint32_t { return 1; },
    [](const clap_plugin_factory_t*, uint32_t index) -> const clap_plugin_descriptor_t* {
        return index == 0 ? &descriptor : nullptr;
    },
    create,
};
} // namespace

extern "C" CLAP_EXPORT const clap_plugin_entry_t clap_entry{
    CLAP_VERSION,
    [](const char*) { return true; },
    [] {},
    [](const char* id) -> const void* { return id && !std::strcmp(id, CLAP_PLUGIN_FACTORY_ID) ? &factory : nullptr; },
};
