// SPDX-License-Identifier: MIT
// Opt-in independent-host fixture for prepared instrument handoff.
#define PORTABLE_DSP_CLAP_SINE_POLY
#define PORTABLE_DSP_CLAP_MPE
#define clap_entry inner_clap_entry
#include "sine_plugin.cpp"
#undef clap_entry
#include "../common/loop_boundary_source.hpp"
#include "../common/transport_event_admission.hpp"


#include <algorithm>
#include <array>
#include <chrono>
#include <thread>

namespace bridge {

constexpr std::array<std::array<unsigned, 4>, 10> fixture_schedule{{
    {0, 209, 0, 0},
    {0, 145, 69, 64},
    {2048, 210, 0, 0},
    {2048, 146, 69, 96},
    {3072, 209, 32, 0},
    {4096, 129, 69, 0},
    {4096, 209, 0, 0},
    {4096, 145, 69, 70},
    {6144, 130, 69, 0},
    {8192, 129, 69, 0},
}};

using namespace std::chrono;
using portable_dsp_example::PreparedLoopPublication;
using portable_dsp_example::TransportStamp;
constexpr uint32_t source_start = 3120, worker_request = 7168, handoff = 9168, project_end = 12192;
constexpr TransportStamp ticket{1, 3};
using Midi = std::array<uint8_t, 3>;
using Inbox = portable_dsp_example::TransportEventInbox<Midi, 1>;
constexpr Inbox::Entry stale_release{{ticket.route, 1}, {0x81, 69, 0}};
constexpr auto clock_rate = 48000.0;
constexpr float authorized_gain = .5f;
constexpr clap_plugin_descriptor_t identity{
    CLAP_VERSION, "org.ostf.test.mpe-worker-bridge", "OSTF Test Worker Bridge",
    "OSTF contributors", "", "", "", "0.1.0-dev", "One live worker handoff verification", features
};

struct EventBlock {
    std::array<clap_event_midi_t, fixture_schedule.size() + 1> events{};
    uint32_t count{};
    clap_input_events_t input{
        this,
        [](const clap_input_events_t* input) -> uint32_t {
            return static_cast<EventBlock*>(input->ctx)->count;
        },
        [](const clap_input_events_t* input, uint32_t index) -> const clap_event_header_t* {
            const auto& list = *static_cast<EventBlock*>(input->ctx);
            return index < list.count ? &list.events[index].header : nullptr;
        }
    };
};

bool render(SinePlugin& dsp, uint32_t begin, uint32_t frames, std::size_t& next, float* left, float* right,
            const Midi* boundary_release = nullptr) {
    EventBlock list;
    if (boundary_release) {
        auto& midi = list.events[list.count++];
        midi.header = {sizeof(midi), 0, CLAP_CORE_EVENT_SPACE_ID, CLAP_EVENT_MIDI, 0};
        std::copy(boundary_release->begin(), boundary_release->end(), midi.data);
    }
    while (next < fixture_schedule.size() && fixture_schedule[next][0] < begin + frames) {
        const auto& row = fixture_schedule[next++];
        if (row[0] < begin) return false;
        auto& midi = list.events[list.count++];
        midi.header = {sizeof(midi), row[0] - begin, CLAP_CORE_EVENT_SPACE_ID, CLAP_EVENT_MIDI, 0};
        for (unsigned byte = 0; byte < 3; ++byte) midi.data[byte] = static_cast<uint8_t>(row[byte + 1]);
    }
    float* channels[]{left, right};
    clap_audio_buffer_t audio{};
    audio.data32 = channels;
    audio.channel_count = 2;
    clap_process_t process_block{};
    process_block.frames_count = frames;
    process_block.in_events = &list.input;
    process_block.audio_outputs_count = 1;
    process_block.audio_outputs = &audio;
    return process_audio(dsp, &process_block) == CLAP_PROCESS_CONTINUE;
}

struct Bridge {
    SinePlugin instrument;
    clap_plugin_t inner{};
    clap_plugin_t outer{};
    std::optional<PreparedLoopPublication> publication;
    std::atomic<bool> request{false};
    std::atomic<bool> shutdown{false};
    std::thread worker;
    std::size_t next{};
    Inbox event_inbox;
    bool ignore_stamp{};
    bool external_release{};
    uint32_t received_releases{};
    uint32_t received_frame{};
    uint32_t admission_frame{};
    uint64_t event_generation{};
    portable_dsp_example::TransportEventAdmission admission{};
    uint32_t request_at{worker_request};
    uint32_t adopted_frame{};
    uint32_t request_frame{};
    uint32_t readiness_frame{};
    uint32_t next_frame{};
    uint32_t block_count{};
    uint32_t discontinuities{};
    uint32_t over_budget{};
    uint32_t frame_min{};
    uint32_t frame_max{};
    uint64_t worker_ns{};
    uint64_t max_ns{};
    bool prepared{};
};

Bridge& state_for(const clap_plugin_t* plugin) {
    return *static_cast<Bridge*>(plugin->plugin_data);
}

bool CLAP_ABI prepare(const clap_plugin_t* plugin, double rate, uint32_t, uint32_t max_frames) noexcept {
    auto& self = state_for(plugin);
    if (rate != clock_rate || !activate(&self.inner, rate, 1, max_frames) || !start_processing(&self.inner))
        return false;
    self.instrument.output_gain.recall(authorized_gain);
    self.publication.emplace();
    self.request.store(false, std::memory_order_relaxed);
    self.shutdown.store(false, std::memory_order_relaxed);
    self.next = self.block_count = self.over_budget = self.discontinuities = 0;
    self.request_frame = self.adopted_frame = self.readiness_frame = self.next_frame = 0;
    self.frame_min = self.frame_max = 0;
    self.worker_ns = self.max_ns = 0;
    self.prepared = false;
    self.ignore_stamp = std::getenv("OSTF_WORKER_UNFILTERED_RELEASE") != nullptr;
    self.external_release = std::getenv("OSTF_WORKER_EXTERNAL_RELEASE") != nullptr;
    self.received_releases = self.received_frame = 0;
    self.admission_frame = 0;
    self.event_generation = 0;
    Inbox::Entry discarded;
    self.event_inbox.try_pop(discarded);
    if (!self.external_release && !self.event_inbox.try_push(stale_release)) return false;
    self.request_at = std::getenv("OSTF_WORKER_LATE_CONTROL") ? 10240 : worker_request;
    try {
        self.worker = std::thread([&self, max_frames] {
            while (!self.request.load(std::memory_order_acquire)) {
                if (self.shutdown.load(std::memory_order_relaxed)) return;
                std::this_thread::sleep_for(microseconds(100));
            }
            const auto begin = steady_clock::now();
            std::array<float, 257> left{}, right{};
            std::size_t next = 0;
            for (uint32_t frame = 0; frame < source_start;) {
                const auto count = std::min({257u, max_frames, source_start - frame});
                if (!render(self.instrument, frame, count, next, left.data(), right.data())) return;
                frame += count;
            }
            self.worker_ns = duration_cast<nanoseconds>(steady_clock::now() - begin).count();
            self.prepared = true;
            self.publication->publish({ticket, next});
        });
    } catch (...) {
        deactivate(&self.inner);
        return false;
    }
    return true;
}

void CLAP_ABI release(const clap_plugin_t* plugin) noexcept {
    auto& self = state_for(plugin);
    self.shutdown.store(true, std::memory_order_relaxed);
    if (self.worker.joinable()) self.worker.join();
    if (self.block_count) {
        if (const auto* path = std::getenv("OSTF_WORKER_RECEIPT")) {
            if (auto* output = std::fopen(path, "a")) {
                std::fprintf(output,
                    "{\"requestFrame\":%u,\"readinessObservedFrame\":%u,\"adoptedFrame\":%u,"
                    "\"callbacks\":%u,\"minCallbackFrames\":%u,\"maxCallbackFrames\":%u,"
                    "\"overBlockPeriod\":%u,\"timelineDiscontinuities\":%u,"
                    "\"prefixPrepared\":%s,\"prefixFrames\":%u,\"workerNs\":%llu,\"peakCallbackNs\":%llu,"
                    "\"admissionFrame\":%u,\"queuedGeneration\":%llu,\"activeGeneration\":%llu,"
                    "\"admissionCode\":\"%s\",\"externalRelease\":%s,"
                    "\"receivedReleaseCount\":%u,\"receivedReleaseFrame\":%u}\n",
                    self.request_frame, self.readiness_frame, self.adopted_frame,
                    self.block_count, self.frame_min, self.frame_max, self.over_budget, self.discontinuities,
                    self.prepared ? "true" : "false", source_start,
                    static_cast<unsigned long long>(self.worker_ns), static_cast<unsigned long long>(self.max_ns),
                    self.admission_frame, static_cast<unsigned long long>(self.event_generation),
                    static_cast<unsigned long long>(ticket.generation),
                    self.external_release ? "delegated" : portable_dsp_example::transport_admission_code(self.admission),
                    self.external_release ? "true" : "false", self.received_releases, self.received_frame);
                std::fclose(output);
            }
        }
    }
    deactivate(&self.inner);
}

clap_process_status CLAP_ABI audio(const clap_plugin_t* plugin, const clap_process_t* block) noexcept {
    const auto begin = steady_clock::now();
    auto& self = state_for(plugin);
    if (!block || block->audio_outputs_count != 2 || !block->audio_outputs) return CLAP_PROCESS_ERROR;
    for (uint32_t port = 0; port < 2; ++port) {
        auto& buffer = block->audio_outputs[port];
        if (buffer.channel_count != 2 || !buffer.data32 || !buffer.data32[0] || !buffer.data32[1])
            return CLAP_PROCESS_ERROR;
        for (unsigned channel = 0; channel < 2; ++channel)
            std::fill_n(buffer.data32[channel], block->frames_count, 0.0f);
        buffer.constant_mask = 0;
    }
    const auto* transport = block->transport;
    constexpr unsigned required = CLAP_TRANSPORT_IS_PLAYING | CLAP_TRANSPORT_HAS_SECONDS_TIMELINE;
    if (!transport || (transport->flags & required) != required || transport->song_pos_seconds < 0)
        return CLAP_PROCESS_CONTINUE;
    const auto position = std::llround(transport->song_pos_seconds * (clock_rate / CLAP_SECTIME_FACTOR));
    if (position >= project_end) return CLAP_PROCESS_CONTINUE;
    const auto frame = static_cast<uint32_t>(position);
    const auto frames = block->frames_count;
    if (frame != self.next_frame) ++self.discontinuities;
    self.next_frame = frame + frames;
    if (frame >= self.request_at && !self.request_frame) {
        self.request_frame = frame;
        self.request.store(true, std::memory_order_release);
    }
    const auto prepared = self.publication->ready();
    const bool ready = prepared && same_transport(prepared->stamp, ticket);
    if (ready) {
        if (!self.readiness_frame) self.readiness_frame = frame;
        std::fill_n(block->audio_outputs[1].data32[0], frames, 3.0f);
    }
    std::array<Midi, 1> accepted{};
    std::size_t accepted_count = 0;
    if (self.external_release && block->in_events) {
        const auto* events = block->in_events;
        for (uint32_t index = 0; index < events->size(events); ++index) {
            const auto* header = events->get(events, index);
            if (!header || header->space_id != CLAP_CORE_EVENT_SPACE_ID || header->type != CLAP_EVENT_MIDI ||
                header->size < sizeof(clap_event_midi_t) || header->time >= frames) continue;
            const auto* midi = reinterpret_cast<const clap_event_midi_t*>(header);
            if (midi->port_index != 0 || !std::equal(stale_release.event.begin(), stale_release.event.end(),
                                                     midi->data)) continue;
            ++self.received_releases;
            self.received_frame = frame + header->time;
            if (self.received_releases > 1) return CLAP_PROCESS_ERROR;
            if (self.received_frame == handoff) accepted[accepted_count++] = stale_release.event;
        }
    }
    if (frame <= handoff && frame + frames > handoff && ready) {
        if (!self.external_release) {
            Inbox::Entry delivered;
            if (!self.event_inbox.try_pop(delivered)) return CLAP_PROCESS_ERROR;
            self.admission_frame = handoff;
            self.event_generation = delivered.stamp.generation;
            self.admission = append_transport_event(ticket, self.ignore_stamp ? ticket : delivered.stamp,
                                                    delivered.event, accepted, accepted_count);
        }
        self.adopted_frame = handoff;
        self.next = prepared->next_event;
    }
    if (self.adopted_frame && frame + frames > handoff) {
        const auto offset = frame < handoff ? handoff - frame : 0;
        const auto length = std::min(frames - offset, project_end - frame - offset);
        auto** channels = block->audio_outputs[0].data32;
        if (!render(self.instrument, frame + offset - handoff + source_start, length,
                    self.next, channels[0] + offset, channels[1] + offset,
                    accepted_count ? &accepted[0] : nullptr))
            return CLAP_PROCESS_ERROR;
    }
    const auto ns = duration_cast<nanoseconds>(steady_clock::now() - begin).count();
    constexpr double ns_per_second = 1e9;
    if (ns > frames * ns_per_second / clock_rate) ++self.over_budget;
    self.max_ns = std::max<uint64_t>(self.max_ns, ns);
    self.frame_min = self.block_count ? std::min(self.frame_min, frames) : frames;
    self.frame_max = std::max(self.frame_max, frames);
    ++self.block_count;
    return CLAP_PROCESS_CONTINUE;
}

uint32_t CLAP_ABI count(const clap_plugin_t*, bool input) noexcept { return input ? 0 : 2; }
bool CLAP_ABI port(const clap_plugin_t* self, uint32_t index, bool input, clap_audio_port_info_t* info) noexcept {
    if (index == 0) return audio_info(self, index, input, info);
    if (input || index != 1 || !info) return false;
    *info = {};
    std::snprintf(info->name, sizeof(info->name), "Test readiness");
    info->id = 1;
    info->channel_count = 2;
    info->port_type = CLAP_PORT_STEREO;
    info->in_place_pair = CLAP_INVALID_ID;
    return true;
}
constexpr clap_plugin_audio_ports_t output_ports{count, port};

const clap_plugin_t* CLAP_ABI create(const clap_plugin_factory_t*, const clap_host_t* host, const char* id) noexcept {
    if (!host || !id || std::strcmp(id, identity.id) != 0 || !clap_version_is_compatible(host->clap_version))
        return nullptr;
    auto* self = new (std::nothrow) Bridge;
    if (!self) return nullptr;
    self->inner.plugin_data = &self->instrument;
    self->outer = {&identity, self,
        [](const clap_plugin_t*) noexcept { return true; },
        [](const clap_plugin_t* plugin) noexcept { delete &state_for(plugin); },
        prepare, release, [](const clap_plugin_t*) noexcept { return true; },
        [](const clap_plugin_t*) noexcept {}, [](const clap_plugin_t*) noexcept {}, audio,
        [](const clap_plugin_t*, const char* type) noexcept -> const void* {
            if (!type) return nullptr;
            if (std::strcmp(type, CLAP_EXT_AUDIO_PORTS) == 0) return &output_ports;
            if (std::strcmp(type, CLAP_EXT_NOTE_PORTS) == 0) return &note_ports;
            return nullptr;
        },
        [](const clap_plugin_t*) noexcept {}};
    return &self->outer;
}
const clap_plugin_descriptor_t* CLAP_ABI declared(const clap_plugin_factory_t*, uint32_t index) noexcept {
    return index == 0 ? &identity : nullptr;
}
constexpr clap_plugin_factory_t factory{plugin_count, declared, create};
const void* CLAP_ABI get_factory(const char* id) noexcept {
    return id && std::strcmp(id, CLAP_PLUGIN_FACTORY_ID) == 0 ? &factory : nullptr;
}
}

extern "C" CLAP_EXPORT const clap_plugin_entry_t clap_entry{CLAP_VERSION, entry_init, entry_deinit, bridge::get_factory};
