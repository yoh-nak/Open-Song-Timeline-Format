// SPDX-License-Identifier: MIT
#include <clap/clap.h>
#include <portable_dsp/sample_peak_limiter.hpp>

#include <cmath>
#include <cstdio>
#include <cstring>
#include <new>

#if defined(__x86_64__) || defined(_M_X64)
#include <xmmintrin.h>
#endif

namespace {

constexpr const char* features[]{CLAP_PLUGIN_FEATURE_AUDIO_EFFECT, CLAP_PLUGIN_FEATURE_LIMITER,
                                 CLAP_PLUGIN_FEATURE_STEREO, nullptr};
constexpr clap_plugin_descriptor_t descriptor{
    CLAP_VERSION, "org.ostf.portable-dsp.limiter-preview", "Portable DSP Lookahead Limiter Preview",
    "OSTF contributors", "https://github.com/yoh-nak/Open-Song-Timeline-Format", "", "",
    "0.1.0-dev", "Stereo sample-peak limiter with a 1 ms lookahead", features,
};
constexpr std::size_t history_budget = 64 * 1024;

#if defined(__x86_64__) || defined(_M_X64)
struct ScopedDenormalFlush {
    const unsigned original = _mm_getcsr();

    ScopedDenormalFlush() noexcept {
        constexpr unsigned flush_mask = 0x8040;  // Flush underflows and treat subnormal operands as zero.
        _mm_setcsr(original | flush_mask);
    }
    ~ScopedDenormalFlush() { _mm_setcsr(original); }
};
#endif

struct LimiterPlugin {
    clap_plugin_t api{};
    const clap_host_t* host{};
    const clap_host_latency_t* host_latency{};
    portable_dsp::SamplePeakLimiter limiter;
    uint32_t min_frames{};
    uint32_t last_latency{};
    bool processing{};
};

LimiterPlugin& instance(const clap_plugin_t* plugin) noexcept {
    return *static_cast<LimiterPlugin*>(plugin->plugin_data);
}

bool CLAP_ABI init(const clap_plugin_t* plugin) noexcept {
    auto& self = instance(plugin);
    if (self.host->get_extension) {
        self.host_latency = static_cast<const clap_host_latency_t*>(self.host->get_extension(self.host, CLAP_EXT_LATENCY));
    }
    return true;
}

void CLAP_ABI destroy(const clap_plugin_t* plugin) noexcept { delete &instance(plugin); }

bool CLAP_ABI activate(const clap_plugin_t* plugin, double rate, uint32_t min_frames, uint32_t max_frames) noexcept {
    if (!std::isfinite(rate) || rate < 1 || rate > 768000 || min_frames == 0 || max_frames < min_frames) return false;
    auto& self = instance(plugin);
    const auto lookahead = static_cast<uint32_t>(std::ceil(rate / 1000.0));
    const auto release = static_cast<std::size_t>(std::ceil(rate / 100.0));
    try {
        if (!self.limiter.prepare_lookahead({rate, max_frames, 2}, {0, release}, lookahead, history_budget)) return false;
    } catch (...) {
        return false;
    }
    self.min_frames = min_frames;
    if (self.last_latency != lookahead) {
        self.last_latency = lookahead;
        if (self.host_latency && self.host_latency->changed) self.host_latency->changed(self.host);
    }
    return true;
}

void CLAP_ABI deactivate(const clap_plugin_t* plugin) noexcept {
    auto& self = instance(plugin);
    self.limiter = portable_dsp::SamplePeakLimiter{};
    self.min_frames = 0;
    self.processing = false;
}

bool CLAP_ABI start_processing(const clap_plugin_t* plugin) noexcept {
    auto& self = instance(plugin);
    if (self.min_frames == 0) return false;
    self.processing = true;
    return true;
}

void CLAP_ABI stop_processing(const clap_plugin_t* plugin) noexcept { instance(plugin).processing = false; }
void CLAP_ABI reset(const clap_plugin_t* plugin) noexcept { instance(plugin).limiter.reset(); }

clap_process_status CLAP_ABI process(const clap_plugin_t* plugin, const clap_process_t* block) noexcept {
    auto& self = instance(plugin);
    if (!block || !self.processing || block->frames_count < self.min_frames ||
        block->audio_inputs_count != 1 || block->audio_outputs_count != 1 ||
        !block->audio_inputs || !block->audio_outputs) return CLAP_PROCESS_ERROR;
    const auto& input = block->audio_inputs[0];
    auto& output = block->audio_outputs[0];
    if (input.channel_count != 2 || output.channel_count != 2 || !input.data32 || !output.data32) {
        return CLAP_PROCESS_ERROR;
    }
#if defined(__x86_64__) || defined(_M_X64)
    const ScopedDenormalFlush audio_mode;
#endif
    if (!self.limiter.process_planar(input.data32, output.data32, block->frames_count, 2)) {
        return CLAP_PROCESS_ERROR;
    }
    output.constant_mask = 0;
    return CLAP_PROCESS_CONTINUE;
}

uint32_t CLAP_ABI latency_frames(const clap_plugin_t* plugin) noexcept {
    return static_cast<uint32_t>(instance(plugin).limiter.latency_frames());
}
constexpr clap_plugin_latency_t latency{latency_frames};

uint32_t CLAP_ABI port_count(const clap_plugin_t*, bool) noexcept { return 1; }
bool CLAP_ABI port_info(const clap_plugin_t*, uint32_t index, bool is_input, clap_audio_port_info_t* info) noexcept {
    if (index != 0 || !info) return false;
    *info = {};
    std::snprintf(info->name, sizeof(info->name), "%s", is_input ? "Stereo In" : "Stereo Out");
    info->id = is_input ? 0 : 1;
    info->flags = CLAP_AUDIO_PORT_IS_MAIN;
    info->channel_count = 2;
    info->port_type = CLAP_PORT_STEREO;
    info->in_place_pair = is_input ? 1 : 0;
    return true;
}
constexpr clap_plugin_audio_ports_t ports{port_count, port_info};

const void* CLAP_ABI extension(const clap_plugin_t*, const char* id) noexcept {
    if (!id) return nullptr;
    if (std::strcmp(id, CLAP_EXT_LATENCY) == 0) return &latency;
    if (std::strcmp(id, CLAP_EXT_AUDIO_PORTS) == 0) return &ports;
    return nullptr;
}
void CLAP_ABI on_main_thread(const clap_plugin_t*) noexcept {}

uint32_t CLAP_ABI plugin_count(const clap_plugin_factory_t*) noexcept { return 1; }
const clap_plugin_descriptor_t* CLAP_ABI get_descriptor(const clap_plugin_factory_t*, uint32_t index) noexcept {
    return index == 0 ? &descriptor : nullptr;
}
const clap_plugin_t* CLAP_ABI create(const clap_plugin_factory_t*, const clap_host_t* host, const char* id) noexcept {
    if (!host || !id || !clap_version_is_compatible(host->clap_version) || std::strcmp(id, descriptor.id) != 0) return nullptr;
    auto* self = new (std::nothrow) LimiterPlugin;
    if (!self) return nullptr;
    self->host = host;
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
