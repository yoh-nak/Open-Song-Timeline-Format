// SPDX-License-Identifier: MIT
#include <clap/clap.h>

#include <array>

#ifdef _WIN32
#include <windows.h>
#else
#include <dlfcn.h>
#endif

namespace {

using EventList = std::array<clap_event_param_value_t, 3>;

clap_event_param_value_t event(uint32_t frame, double value) {
    clap_event_param_value_t result{};
    result.header = {sizeof(result), frame, CLAP_CORE_EVENT_SPACE_ID, CLAP_EVENT_PARAM_VALUE, 0};
    result.param_id = 0;
    result.note_id = result.port_index = result.channel = result.key = -1;
    result.value = value;
    return result;
}

uint32_t CLAP_ABI event_count(const clap_input_events_t*) { return 3; }
const clap_event_header_t* CLAP_ABI get_event(const clap_input_events_t* list, uint32_t index) {
    return &(*static_cast<const EventList*>(list->ctx))[index].header;
}

bool check_audio(const clap_plugin_t* plugin, const clap_plugin_params_t& params) {
    const auto* ports = static_cast<const clap_plugin_audio_ports_t*>(plugin->get_extension(plugin, CLAP_EXT_AUDIO_PORTS));
    clap_audio_port_info_t in_port{}, out_port{};
    clap_param_info_t info{};
    if (!ports || ports->count(plugin, true) != 1 || ports->count(plugin, false) != 1 ||
        !ports->get(plugin, 0, true, &in_port) || !ports->get(plugin, 0, false, &out_port) ||
        in_port.channel_count != 2 || out_port.channel_count != 2 || in_port.in_place_pair != out_port.id ||
        params.count(plugin) != 1 || !params.get_info(plugin, 0, &info) || info.default_value != 1.0) {
        return false;
    }

    auto events = EventList{event(1, .25), event(1, .5), event(3, 0)};
    const clap_input_events_t changes{&events, event_count, get_event};
    std::array<float, 4> left{1, 1, 1, 1}, right{-1, -1, -1, -1};
    std::array<float, 4> out_left{}, out_right{};
    float* inputs[]{left.data(), right.data()};
    float* outputs[]{out_left.data(), out_right.data()};
    const clap_audio_buffer_t in{inputs, nullptr, 2, 0, 3};
    clap_audio_buffer_t out{outputs, nullptr, 2, 0, 3};
    clap_process_t block{};
    block.frames_count = 4;
    block.audio_inputs = &in;
    block.audio_outputs = &out;
    block.audio_inputs_count = block.audio_outputs_count = 1;
    block.in_events = &changes;
    double carried = -1;
    if (plugin->process(plugin, &block) != CLAP_PROCESS_CONTINUE || out.constant_mask != 0 ||
        left != std::array<float, 4>{1, 1, 1, 1} || right != std::array<float, 4>{-1, -1, -1, -1} ||
        out_left != std::array<float, 4>{1, .5f, .5f, 0} || out_right != std::array<float, 4>{-1, -.5f, -.5f, 0} ||
        !params.get_value(plugin, info.id, &carried) || carried != 0) {
        return false;
    }

    events = {event(0, .25), event(0, 1), event(4, 1)};
    const auto unchanged = out_left;
    if (plugin->process(plugin, &block) != CLAP_PROCESS_ERROR || out_left != unchanged ||
        !params.get_value(plugin, info.id, &carried) || carried != 0) {
        return false;
    }

    events = {event(0, 0), event(0, 1), event(0, .5)};
    params.flush(plugin, &changes, nullptr);
    block.in_events = nullptr;
    out.data32 = inputs;
    return plugin->process(plugin, &block) == CLAP_PROCESS_CONTINUE &&
        left == std::array<float, 4>{.5f, .5f, .5f, .5f} && right == std::array<float, 4>{-.5f, -.5f, -.5f, -.5f};
}

const void* CLAP_ABI host_extension(const clap_host_t*, const char*) { return nullptr; }
void CLAP_ABI host_request(const clap_host_t*) {}

bool test_plugin(const clap_plugin_entry_t& entry) {
    const auto* factory = static_cast<const clap_plugin_factory_t*>(entry.get_factory(CLAP_PLUGIN_FACTORY_ID));
    if (!factory || factory->get_plugin_count(factory) != 1) return false;
    const auto* descriptor = factory->get_plugin_descriptor(factory, 0);
    const clap_host_t host{CLAP_VERSION, nullptr, "Portable DSP test", "OSTF contributors", "", "0.1",
                           host_extension, host_request, host_request, host_request};
    const auto* plugin = descriptor ? factory->create_plugin(factory, &host, descriptor->id) : nullptr;
    if (!plugin) return false;
    bool passed = false;
    if (plugin->init(plugin) && plugin->activate(plugin, 48000, 1, 4)) {
        if (plugin->start_processing(plugin)) {
            const auto* params = static_cast<const clap_plugin_params_t*>(plugin->get_extension(plugin, CLAP_EXT_PARAMS));
            passed = params && check_audio(plugin, *params);
            plugin->stop_processing(plugin);
        }
        plugin->deactivate(plugin);
    }
    plugin->destroy(plugin);
    return passed;
}

}  // namespace

int main(int argc, char** argv) {
    if (argc != 2) return 1;
#ifdef _WIN32
    const auto library = LoadLibraryA(argv[1]);
    if (!library) return 2;
    const auto* entry = reinterpret_cast<const clap_plugin_entry_t*>(GetProcAddress(library, "clap_entry"));
#else
    const auto library = dlopen(argv[1], RTLD_NOW | RTLD_LOCAL);
    if (!library) return 2;
    const auto* entry = static_cast<const clap_plugin_entry_t*>(dlsym(library, "clap_entry"));
#endif
    bool passed = false;
    if (entry && clap_version_is_compatible(entry->clap_version) && entry->init(argv[1])) {
        passed = test_plugin(*entry);
        entry->deinit();
    }
#ifdef _WIN32
    FreeLibrary(library);
#else
    dlclose(library);
#endif
    return passed ? 0 : 3;
}
