// SPDX-License-Identifier: MIT
#include <clap/clap.h>
#include <portable_dsp/compressor.hpp>

#include <cmath>
#include <cstdio>
#include <cstring>
#include <memory>
#include <new>
#include <utility>

namespace {

constexpr const char* features[]{CLAP_PLUGIN_FEATURE_AUDIO_EFFECT, CLAP_PLUGIN_FEATURE_COMPRESSOR,
                                 CLAP_PLUGIN_FEATURE_STEREO, nullptr};
constexpr clap_plugin_descriptor_t descriptor{
    CLAP_VERSION, "org.ostf.portable-dsp.sidechain-preview", "Portable DSP Sidechain Compressor Preview",
    "OSTF contributors", "https://github.com/yoh-nak/Open-Song-Timeline-Format", "", "",
    "0.1.0-dev", "Stereo program compression driven by a mono detector port", features,
};

struct SidechainPlugin {
    clap_plugin_t api{};
    std::unique_ptr<portable_dsp::Compressor> compressor;
    uint32_t min_frames{};
    bool processing{};
};

SidechainPlugin& instance(const clap_plugin_t* plugin) noexcept {
    return *static_cast<SidechainPlugin*>(plugin->plugin_data);
}

bool CLAP_ABI init(const clap_plugin_t*) noexcept { return true; }
void CLAP_ABI destroy(const clap_plugin_t* plugin) noexcept { delete &instance(plugin); }

bool CLAP_ABI activate(const clap_plugin_t* plugin, double rate, uint32_t min_frames, uint32_t max_frames) noexcept {
    if (!std::isfinite(rate) || rate < 1 || rate > 768000 || min_frames == 0 || max_frames < min_frames) return false;
    auto& self = instance(plugin);
    const auto release_frames = static_cast<std::size_t>(std::ceil(rate / 20.0));
    try {
        auto compressor = std::make_unique<portable_dsp::Compressor>();
        if (!compressor->prepare({rate, max_frames, 2}, {-18, 4, 0, 0, release_frames, 0})) return false;
        self.compressor = std::move(compressor);
    } catch (...) {
        return false;
    }
    self.min_frames = min_frames;
    return true;
}

void CLAP_ABI deactivate(const clap_plugin_t* plugin) noexcept {
    auto& self = instance(plugin);
    self.compressor.reset();
    self.processing = false;
}

bool CLAP_ABI start_processing(const clap_plugin_t* plugin) noexcept {
    auto& self = instance(plugin);
    if (!self.compressor) return false;
    self.processing = true;
    return true;
}

void CLAP_ABI stop_processing(const clap_plugin_t* plugin) noexcept { instance(plugin).processing = false; }
void CLAP_ABI reset(const clap_plugin_t* plugin) noexcept {
    if (auto& compressor = instance(plugin).compressor) compressor->reset();
}

clap_process_status CLAP_ABI process(const clap_plugin_t* plugin, const clap_process_t* block) noexcept {
    auto& self = instance(plugin);
    if (!block || !self.processing || block->frames_count < self.min_frames ||
        block->audio_inputs_count != 2 || block->audio_outputs_count != 1 ||
        !block->audio_inputs || !block->audio_outputs) return CLAP_PROCESS_ERROR;
    const auto& program = block->audio_inputs[0];
    const auto& detector = block->audio_inputs[1];
    auto& output = block->audio_outputs[0];
    if (program.channel_count != 2 || detector.channel_count != 1 || output.channel_count != 2 ||
        !program.data32 || !detector.data32 || !output.data32) return CLAP_PROCESS_ERROR;
    if (!self.compressor->process_sidechain_planar(program.data32, output.data32, block->frames_count, 2,
                                                 detector.data32, 1)) return CLAP_PROCESS_ERROR;
    output.constant_mask = 0;
    return CLAP_PROCESS_CONTINUE;
}

uint32_t CLAP_ABI port_count(const clap_plugin_t*, bool is_input) noexcept { return is_input ? 2 : 1; }
bool CLAP_ABI port_info(const clap_plugin_t*, uint32_t index, bool is_input, clap_audio_port_info_t* info) noexcept {
    if (index >= port_count(nullptr, is_input) || !info) return false;
    *info = {};
    if (is_input && index == 1) {
        std::snprintf(info->name, sizeof(info->name), "%s", "Sidechain");
        info->id = 2;
        info->channel_count = 1;
        info->port_type = CLAP_PORT_MONO;
        info->in_place_pair = CLAP_INVALID_ID;
        return true;
    }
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
    return id && std::strcmp(id, CLAP_EXT_AUDIO_PORTS) == 0 ? &ports : nullptr;
}
void CLAP_ABI on_main_thread(const clap_plugin_t*) noexcept {}

uint32_t CLAP_ABI plugin_count(const clap_plugin_factory_t*) noexcept { return 1; }
const clap_plugin_descriptor_t* CLAP_ABI get_descriptor(const clap_plugin_factory_t*, uint32_t index) noexcept {
    return index == 0 ? &descriptor : nullptr;
}
const clap_plugin_t* CLAP_ABI create(const clap_plugin_factory_t*, const clap_host_t* host, const char* id) noexcept {
    if (!host || !id || !clap_version_is_compatible(host->clap_version) || std::strcmp(id, descriptor.id) != 0) return nullptr;
    auto* self = new (std::nothrow) SidechainPlugin;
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
