// SPDX-License-Identifier: MIT
#include <clap/clap.h>

#include <algorithm>
#include <array>
#include <chrono>
#include <cstring>
#include <future>
#include <memory>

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

struct StateStream {
    std::array<unsigned char, 16> bytes{};
    std::size_t size{};
    std::size_t offset{};
    std::size_t fail_at{16};
};

int64_t CLAP_ABI read_state(const clap_istream_t* stream, void* output, uint64_t request) {
    auto& context = *static_cast<StateStream*>(stream->ctx);
    if (context.offset >= context.fail_at) return -1;
    const auto count = std::min<uint64_t>({request, 2, context.size - context.offset});
    std::memcpy(output, context.bytes.data() + context.offset, count);
    context.offset += count;
    return static_cast<int64_t>(count);
}

int64_t CLAP_ABI write_state(const clap_ostream_t* stream, const void* input, uint64_t request) {
    auto& context = *static_cast<StateStream*>(stream->ctx);
    if (context.size >= context.fail_at) return -1;
    const auto count = std::min<uint64_t>({request, 3, context.bytes.size() - context.size});
    std::memcpy(context.bytes.data() + context.size, input, count);
    context.size += count;
    return static_cast<int64_t>(count);
}

void CLAP_ABI rescan(const clap_host_t* host, clap_param_rescan_flags flags) {
    if (flags == CLAP_PARAM_RESCAN_VALUES) ++*static_cast<unsigned*>(host->host_data);
}
void CLAP_ABI clear(const clap_host_t*, clap_id, clap_param_clear_flags) {}
void CLAP_ABI host_request(const clap_host_t*) {}

const void* CLAP_ABI host_extension(const clap_host_t*, const char* id) {
    static constexpr clap_host_params_t host_params{rescan, clear, host_request};
    return std::strcmp(id, CLAP_EXT_PARAMS) == 0 ? &host_params : nullptr;
}

bool check_loaded_audio(const clap_plugin_t* plugin) {
    if (!plugin->activate(plugin, 48000, 1, 4)) return false;
    bool passed = false;
    if (plugin->start_processing(plugin)) {
        float left = 1.0f, right = -1.0f;
        float* channels[]{&left, &right};
        clap_audio_buffer_t stereo{channels, nullptr, 2, 0, 0};
        clap_process_t block{};
        block.frames_count = 1;
        block.audio_inputs = block.audio_outputs = &stereo;
        block.audio_inputs_count = block.audio_outputs_count = 1;
        passed = plugin->process(plugin, &block) == CLAP_PROCESS_CONTINUE && left == .5f && right == -.5f;
        plugin->stop_processing(plugin);
    }
    plugin->deactivate(plugin);
    return passed;
}

struct PausedAutomation {
    clap_event_param_value_t change{event(0, 0)};
    std::promise<void> entered;
    std::future<void> resume;
};

uint32_t CLAP_ABI pause_at_events(const clap_input_events_t* events) {
    auto& context = *static_cast<PausedAutomation*>(events->ctx);
    context.entered.set_value();
    context.resume.wait();
    return 1;
}

const clap_event_header_t* CLAP_ABI pending_event(const clap_input_events_t* events, uint32_t) {
    return &static_cast<const PausedAutomation*>(events->ctx)->change.header;
}

bool check_recall_during_automation(const clap_plugin_t* plugin, const clap_plugin_state_t& state,
                                    const clap_plugin_params_t& params, StateStream saved) {
    if (!plugin->activate(plugin, 48000, 1, 4)) return false;
    std::promise<void> resume;
    PausedAutomation automation;
    automation.resume = resume.get_future();
    auto entered = automation.entered.get_future();
    const clap_input_events_t changes{&automation, pause_at_events, pending_event};
    float left = 1, right = -1;
    float* channels[]{&left, &right};
    clap_audio_buffer_t stereo{channels, nullptr, 2, 0, 0};
    clap_process_t block{};
    block.frames_count = 1;
    block.audio_inputs = block.audio_outputs = &stereo;
    block.audio_inputs_count = block.audio_outputs_count = 1;
    block.in_events = &changes;
    std::promise<bool> started;
    auto processing_started = started.get_future();
    auto audio = std::async(std::launch::async, [&] {
        const bool active = plugin->start_processing(plugin);
        started.set_value(active);
        if (!active) return false;
        const auto result = plugin->process(plugin, &block);
        plugin->stop_processing(plugin);
        return result == CLAP_PROCESS_CONTINUE;
    });
    bool loaded = false;
    if (processing_started.get() && entered.wait_for(std::chrono::seconds(5)) == std::future_status::ready) {
        // Recall the same value to exercise revision checking independently of the gain bits.
        saved.offset = 0;
        const clap_istream_t input{&saved, read_state};
        loaded = state.load(plugin, &input);
    }
    resume.set_value();
    const bool rendered = audio.get();
    plugin->deactivate(plugin);
    double current = -1;
    return loaded && rendered && left == 0 && right == 0 &&
        params.get_value(plugin, 0, &current) && current == .5 && check_loaded_audio(plugin);
}

bool check_state(const clap_plugin_factory_t& factory, const clap_host_t& host, const clap_plugin_t* original) {
    const auto* state = static_cast<const clap_plugin_state_t*>(original->get_extension(original, CLAP_EXT_STATE));
    if (!state) return false;
    StateStream saved;
    const clap_ostream_t output{&saved, write_state};
    constexpr std::array<unsigned char, 12> expected{'P','D','S','G', 1,0,0,0, 0,0,0,0x3f};
    if (!state->save(original, &output) || saved.size != expected.size() ||
        !std::equal(expected.begin(), expected.end(), saved.bytes.begin())) {
        return false;
    }
    StateStream interrupted;
    interrupted.fail_at = 3;
    const clap_ostream_t error_output{&interrupted, write_state};
    if (state->save(original, &error_output) || interrupted.size != 3) return false;

    const auto destroy = [](const clap_plugin_t* p) { p->destroy(p); };
    const std::unique_ptr<const clap_plugin_t, decltype(destroy)> restored(
        factory.create_plugin(&factory, &host, original->desc->id), destroy);
    if (!restored || !restored->init(restored.get())) return false;
    const auto* restored_state = static_cast<const clap_plugin_state_t*>(restored->get_extension(restored.get(), CLAP_EXT_STATE));
    const auto* params = static_cast<const clap_plugin_params_t*>(restored->get_extension(restored.get(), CLAP_EXT_PARAMS));
    const clap_istream_t input{&saved, read_state};
    double gain = 0;
    if (!restored_state || !params || !restored_state->load(restored.get(), &input) ||
        !params->get_value(restored.get(), 0, &gain) || gain != .5 ||
        *static_cast<unsigned*>(host.host_data) != 1) {
        return false;
    }

    auto bad_version = saved, bad_gain = saved, short_record = saved, trailing = saved, broken_read = saved;
    bad_version.bytes[4] = 2;
    bad_gain.bytes[10] = 0x80;
    bad_gain.bytes[11] = 0x7f; // Positive infinity.
    --short_record.size;
    ++trailing.size;
    broken_read.fail_at = 4;
    for (auto bad : {bad_version, bad_gain, short_record, trailing, broken_read}) {
        bad.offset = 0;
        const clap_istream_t malformed{&bad, read_state};
        if (restored_state->load(restored.get(), &malformed) || !params->get_value(restored.get(), 0, &gain) || gain != .5) {
            return false;
        }
    }
    return *static_cast<unsigned*>(host.host_data) == 1 && check_loaded_audio(restored.get()) &&
        check_recall_during_automation(restored.get(), *restored_state, *params, saved) &&
        *static_cast<unsigned*>(host.host_data) == 2;
}

bool test_plugin(const clap_plugin_entry_t& entry) {
    const auto* factory = static_cast<const clap_plugin_factory_t*>(entry.get_factory(CLAP_PLUGIN_FACTORY_ID));
    if (!factory || factory->get_plugin_count(factory) != 1) return false;
    const auto* descriptor = factory->get_plugin_descriptor(factory, 0);
    unsigned notices = 0;
    const clap_host_t host{CLAP_VERSION, &notices, "Portable DSP test", "OSTF contributors", "", "0.1",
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
    if (passed) passed = check_state(*factory, host, plugin);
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
