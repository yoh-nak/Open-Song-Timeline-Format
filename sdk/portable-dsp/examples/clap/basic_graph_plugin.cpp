// SPDX-License-Identifier: MIT
#include <clap/clap.h>
#include <portable_dsp/biquad.hpp>
#include <portable_dsp/delay.hpp>
#include <portable_dsp/gain.hpp>
#if defined(PORTABLE_DSP_CLAP_PLANAR_CHAIN_TRACE)
#include <portable_dsp/one_pole_low_pass.hpp>
#include "../common/prepared_chain_fixture.h"
#endif
#include "scoped_denormal_flush.hpp"
#ifdef PORTABLE_DSP_CLAP_NOTE_TRACE
#include "note_trace.hpp"
#include "prepared_gain_steps.hpp"
#endif

#include <cmath>
#include <cstdio>
#include <cstring>
#include <memory>
#include <new>
#include <utility>
#include <vector>

namespace {

constexpr unsigned channels = 2;
constexpr unsigned delay_frames = 3;
#if defined(PORTABLE_DSP_CLAP_PLANAR_CHAIN_TRACE)
static_assert(channels == chain_channels && delay_frames == chain_delay_frames);
constexpr unsigned tail_frames = INT32_MAX;
constexpr const char* trace_name = "planar-chain";
using GraphFilter = portable_dsp::OnePoleLowPass;

bool prepare_filter(GraphFilter& filter, portable_dsp::ProcessSpec spec) {
    return filter.prepare(spec, spec.sample_rate_hz / 4.0);
}
#else
constexpr unsigned tail_frames = delay_frames + 1;
constexpr const char* trace_name = "basic-graph";
using GraphFilter = portable_dsp::Biquad;

bool prepare_filter(GraphFilter& filter, portable_dsp::ProcessSpec spec) {
    return filter.prepare(spec, {.5, .5, 0, 0, 0});
}
#endif
constexpr unsigned maximum_block_frames = 65536;
constexpr const char* features[]{
    CLAP_PLUGIN_FEATURE_AUDIO_EFFECT, CLAP_PLUGIN_FEATURE_STEREO, nullptr,
};
#if defined(PORTABLE_DSP_CLAP_PLANAR_CHAIN_TRACE)
constexpr clap_plugin_descriptor_t descriptor{
    CLAP_VERSION, "org.ostf.portable-dsp.planar-chain-fixture", "Portable DSP Planar Chain Fixture",
    "OSTF contributors", "https://github.com/yoh-nak/Open-Song-Timeline-Format", "", "",
    "0.1.0-dev", "Traced gain steps, one-pole low-pass and three-frame delay", features,
};
#else
constexpr clap_plugin_descriptor_t descriptor{
    CLAP_VERSION, "org.ostf.portable-dsp.basic-graph-preview", "Portable DSP Basic Graph Preview",
    "OSTF contributors", "https://github.com/yoh-nak/Open-Song-Timeline-Format", "", "",
    "0.1.0-dev", "Fixed gain, two-tap averaging filter and three-frame delay", features,
};

#endif

struct PreparedGraph {
    portable_dsp::GainSmoother gain;
    GraphFilter filter;
    portable_dsp::Delay delay;
    std::vector<float> scratch;
    unsigned max_frames{};
#ifdef PORTABLE_DSP_CLAP_NOTE_TRACE
    portable_dsp_clap::PreparedGainSteps prepared_steps;
#endif
};

struct Plugin {
    clap_plugin_t api{};
    std::unique_ptr<PreparedGraph> graph;
    bool processing{};
#ifdef PORTABLE_DSP_CLAP_NOTE_TRACE
    portable_dsp_clap::NoteTrace trace{trace_name};
#endif
};

Plugin& instance(const clap_plugin_t* plugin) noexcept {
    return *static_cast<Plugin*>(plugin->plugin_data);
}

bool CLAP_ABI init(const clap_plugin_t*) noexcept { return true; }
void CLAP_ABI destroy(const clap_plugin_t* plugin) noexcept { delete &instance(plugin); }

bool CLAP_ABI activate(const clap_plugin_t* plugin, double rate, uint32_t min_frames, uint32_t max_frames) noexcept {
    if (!std::isfinite(rate) || rate <= 0 || min_frames == 0 ||
        min_frames > max_frames || max_frames > maximum_block_frames) return false;
    try {
        auto graph = std::make_unique<PreparedGraph>();
#ifdef PORTABLE_DSP_CLAP_NOTE_TRACE
        if (!graph->prepared_steps.load(rate)) return false;
#endif
        const portable_dsp::ProcessSpec spec{rate, max_frames, channels};
        if (!graph->gain.reset(.5f) || !prepare_filter(graph->filter, spec) ||
            !graph->delay.prepare(spec, delay_frames)) return false;
        graph->scratch.resize(channels * max_frames);
        graph->max_frames = max_frames;
        auto& self = instance(plugin);
        self.graph = std::move(graph);
#ifdef PORTABLE_DSP_CLAP_NOTE_TRACE
        self.trace.begin(rate, min_frames, max_frames);
#endif
        return true;
    } catch (...) {
        return false;
    }
}

void CLAP_ABI deactivate(const clap_plugin_t* plugin) noexcept {
    auto& self = instance(plugin);
    self.processing = false;
    self.graph.reset();
#ifdef PORTABLE_DSP_CLAP_NOTE_TRACE
    self.trace.finish();
#endif
}

bool CLAP_ABI start_processing(const clap_plugin_t* plugin) noexcept {
    auto& self = instance(plugin);
    self.processing = static_cast<bool>(self.graph);
    return self.processing;
}

void CLAP_ABI stop_processing(const clap_plugin_t* plugin) noexcept { instance(plugin).processing = false; }

void CLAP_ABI reset(const clap_plugin_t* plugin) noexcept {
    auto& self = instance(plugin);
    if (auto* graph = self.graph.get()) {
        graph->gain.reset(.5f);
        graph->filter.reset();
        graph->delay.reset();
#ifdef PORTABLE_DSP_CLAP_NOTE_TRACE
        graph->prepared_steps.invalidate();
        self.trace.observe_reset();
#endif
    }
}

clap_process_status process_graph(Plugin& self, const clap_process_t* block) noexcept {
    // Some hosts split a loop into shorter nonempty blocks. The prepared graph
    // can process any positive size within the preallocated maximum.
    if (!block || !self.processing || block->frames_count == 0 ||
        block->frames_count > self.graph->max_frames || block->audio_inputs_count != 1 ||
        block->audio_outputs_count != 1 || !block->audio_inputs || !block->audio_outputs) {
        return CLAP_PROCESS_ERROR;
    }
    const auto& input = block->audio_inputs[0];
    auto& output = block->audio_outputs[0];
    if (input.channel_count != channels || output.channel_count != channels ||
        !input.data32 || !input.data32[0] || !input.data32[1] ||
        !output.data32 || !output.data32[0] || !output.data32[1]) {
        return CLAP_PROCESS_ERROR;
    }
#if defined(__x86_64__) || defined(_M_X64)
    const portable_dsp_clap::ScopedDenormalFlush audio_mode;
#endif
    auto& graph = *self.graph;
    float* scratch[]{graph.scratch.data(), graph.scratch.data() + graph.max_frames};
    const auto render = [&](uint32_t offset, uint32_t frames,
                            const portable_dsp::GainRampEvent* events, std::size_t count) noexcept {
        const float* source[]{input.data32[0] + offset, input.data32[1] + offset};
        float* destination[]{output.data32[0] + offset, output.data32[1] + offset};
        return graph.gain.process_planar(source, scratch, frames, channels, events, count) &&
               graph.filter.process_planar(scratch, frames, channels) &&
               graph.delay.process_planar(scratch, destination, frames, channels);
    };
#ifdef PORTABLE_DSP_CLAP_NOTE_TRACE
    if (graph.prepared_steps.enabled()) {
        portable_dsp_clap::PreparedGainSteps::Segments segments{};
        std::size_t count{};
        if (!graph.prepared_steps.read_segments(*block, segments, count)) return CLAP_PROCESS_ERROR;
        for (std::size_t index = 0; index < count; ++index) {
            const auto& segment = segments[index];
            const auto end = index + 1 < count ? segments[index + 1].offset : block->frames_count;
            const auto frames = end - segment.offset;
            portable_dsp_clap::PreparedGainSteps::Block steps;
            graph.prepared_steps.prepare_segment(segment, frames, steps);
            if (steps.reset) {
                graph.gain.reset(steps.initial_gain);
                graph.filter.reset();
                graph.delay.reset();
            }
            if (!render(segment.offset, frames, steps.events, steps.event_count)) return CLAP_PROCESS_ERROR;
        }
    } else
#endif
    if (!render(0, block->frames_count, nullptr, 0)) return CLAP_PROCESS_ERROR;
    output.constant_mask = 0;
    return CLAP_PROCESS_CONTINUE;
}

clap_process_status CLAP_ABI process(const clap_plugin_t* plugin, const clap_process_t* block) noexcept {
    auto& self = instance(plugin);
#ifdef PORTABLE_DSP_CLAP_NOTE_TRACE
    if (block) {
        return self.trace.measure(block->frames_count, [&]() noexcept {
            const auto status = process_graph(self, block);
            if (status == CLAP_PROCESS_CONTINUE)
                self.trace.observe_stereo_block(*block);
            return status;
        });
    }
#endif
    return process_graph(self, block);
}

uint32_t CLAP_ABI port_count(const clap_plugin_t*, bool) noexcept { return 1; }
bool CLAP_ABI port_info(const clap_plugin_t*, uint32_t index, bool input, clap_audio_port_info_t* info) noexcept {
    if (index != 0 || !info) return false;
    *info = {};
    std::snprintf(info->name, sizeof(info->name), "%s", input ? "Stereo In" : "Stereo Out");
    info->id = input ? 0 : 1;
    info->flags = CLAP_AUDIO_PORT_IS_MAIN;
    info->channel_count = channels;
    info->port_type = CLAP_PORT_STEREO;
    info->in_place_pair = input ? 1 : 0;
    return true;
}
constexpr clap_plugin_audio_ports_t ports{port_count, port_info};
uint32_t CLAP_ABI tail(const clap_plugin_t*) noexcept { return tail_frames; }
constexpr clap_plugin_tail_t tail_extension{tail};

const void* CLAP_ABI extension(const clap_plugin_t*, const char* id) noexcept {
    if (!id) return nullptr;
    if (std::strcmp(id, CLAP_EXT_AUDIO_PORTS) == 0) return &ports;
    if (std::strcmp(id, CLAP_EXT_TAIL) == 0) return &tail_extension;
    return nullptr;
}
void CLAP_ABI on_main_thread(const clap_plugin_t*) noexcept {}

uint32_t CLAP_ABI plugin_count(const clap_plugin_factory_t*) noexcept { return 1; }
const clap_plugin_descriptor_t* CLAP_ABI get_descriptor(const clap_plugin_factory_t*, uint32_t index) noexcept {
    return index == 0 ? &descriptor : nullptr;
}
const clap_plugin_t* CLAP_ABI create(const clap_plugin_factory_t*, const clap_host_t* host, const char* id) noexcept {
    if (!host || !id || !clap_version_is_compatible(host->clap_version) ||
        std::strcmp(id, descriptor.id) != 0) return nullptr;
    auto* self = new (std::nothrow) Plugin;
    if (!self) return nullptr;
    self->api = {&descriptor, self, init, destroy, activate, deactivate, start_processing, stop_processing,
                 reset, process, extension, on_main_thread};
    return &self->api;
}
constexpr clap_plugin_factory_t factory{plugin_count, get_descriptor, create};

bool CLAP_ABI entry_init(const char*) noexcept { return true; }
void CLAP_ABI entry_deinit() noexcept {}
const void* CLAP_ABI get_factory(const char* id) noexcept {
    return id && std::strcmp(id, CLAP_PLUGIN_FACTORY_ID) == 0 ? &factory : nullptr;
}

}  // namespace

extern "C" CLAP_EXPORT const clap_plugin_entry_t clap_entry{CLAP_VERSION, entry_init, entry_deinit, get_factory};
