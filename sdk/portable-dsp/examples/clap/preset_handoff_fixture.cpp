// SPDX-License-Identifier: MIT
// Opt-in independent DAW fixture for a preverified preset audition.
#define PORTABLE_DSP_CLAP_SINE_POLY
#define clap_entry inner_clap_entry
#include "sine_plugin.cpp"
#undef clap_entry
#include "../common/loop_boundary_source.hpp"
#include "../common/preset_audition_input.hpp"

#include <algorithm>
#include <chrono>
#include <limits>
#include <thread>

namespace audition {
using namespace portable_dsp_example::preset_audition;
using portable_dsp_example::LoopBoundarySource;
using portable_dsp_example::PreparedLoopPublication;
using portable_dsp_example::TransportStamp;
using namespace std::chrono;
constexpr uint32_t extent = 3 * frames;
constexpr std::array stamps{TransportStamp{7, 1}, TransportStamp{7, 2}, TransportStamp{7, 3}};
constexpr clap_plugin_descriptor_t identity{
    CLAP_VERSION, "org.ostf.test.preset-handoff", "OSTF Test Preset Handoff",
    "OSTF contributors", "", "", "", "0.1.0-dev", "Live checked preset fallback", features
};

struct Bridge {
    Input retained;
    std::optional<RoutedPeer> routed_peer;
    std::array<float, extent * 2> capture{};
    SinePlugin instrument;
    clap_plugin_t inner{};
    clap_plugin_t outer{};
    std::optional<PreparedLoopPublication> late;
    std::optional<PreparedLoopPublication> ready;
    std::atomic<bool> delayed_request{false}, prepare_request{false}, stop{false};
    std::thread worker;
    std::array<LoopBoundarySource, 3> routes{};
    uint32_t next_frame{}, callbacks{}, splits{}, discontinuities{}, over_budget{};
    bool late_seen{}, withhold{};
};

Bridge& bridge(const clap_plugin_t* plugin) noexcept {
    return *static_cast<Bridge*>(plugin->plugin_data);
}

bool load_saved_state(Bridge& self) {
    struct Reader {
        const std::array<unsigned char, 12>& data;
        std::size_t offset{};
    } reader{self.retained.state};
    const clap_istream_t stream{&reader, [](const clap_istream_t* stream, void* output, uint64_t requested) -> int64_t {
        auto& source = *static_cast<Reader*>(stream->ctx);
        const auto count = std::min<uint64_t>(requested, source.data.size() - source.offset);
        std::memcpy(output, source.data.data() + source.offset, count);
        source.offset += count;
        return static_cast<int64_t>(count);
    }};
    return load_state(&self.inner, &stream);
}

bool CLAP_ABI prepare(const clap_plugin_t* plugin, double sample_rate, uint32_t, uint32_t max_frames) noexcept {
    auto& self = bridge(plugin);
    const auto* input = std::getenv("OSTF_PRESET_AUDITION_INPUT");
    if (!input || sample_rate != rate) return false;
    bool activated = false;
    try {
        self.routed_peer.reset();
        if (const auto* path = std::getenv("OSTF_PRESET_AUDITION_ROUTED_PEER")) {
            if (!self.routed_peer.emplace().read(path)) return false;
        }
        if (!self.retained.read(input) || !load_saved_state(self) ||
            !activate(&self.inner, rate, 1, max_frames)) return false;
        activated = true;
        self.late.emplace();
        self.ready.emplace();
        self.delayed_request.store(false, std::memory_order_relaxed);
        self.prepare_request.store(false, std::memory_order_relaxed);
        self.stop.store(false, std::memory_order_relaxed);
        self.routes.fill(LoopBoundarySource::silence);
        self.next_frame = self.callbacks = self.splits = self.discontinuities = self.over_budget = 0;
        self.late_seen = false;
        self.withhold = std::getenv("OSTF_PRESET_AUDITION_WITHHOLD_NATIVE") != nullptr;
        self.worker = std::thread([&self] {
            const auto await = [&](const std::atomic<bool>& request) {
                while (!request.load(std::memory_order_acquire)) {
                    if (self.stop.load(std::memory_order_relaxed)) return false;
                    std::this_thread::sleep_for(microseconds(100));
                }
                return !self.stop.load(std::memory_order_relaxed);
            };
            if (!await(self.delayed_request)) return;
            self.late->publish({stamps[0], 0});
            if (self.withhold || !await(self.prepare_request)) return;
            reset(&self.inner);
            if (start_processing(&self.inner)) self.ready->publish({stamps[2], 0});
        });
    } catch (...) {
        if (activated) deactivate(&self.inner);
        return false;
    }
    return true;
}

const char* route_name(LoopBoundarySource route) noexcept {
    switch (route) {
    case LoopBoundarySource::retained_pcm: return "retained-pcm";
    case LoopBoundarySource::prepared_instrument: return "prepared-instrument";
    case LoopBoundarySource::silence: return "silence";
    }
    return "unknown";
}

void CLAP_ABI release(const clap_plugin_t* plugin) noexcept {
    auto& self = bridge(plugin);
    self.stop.store(true, std::memory_order_relaxed);
    if (self.worker.joinable()) self.worker.join();
    if (self.next_frame) {
        if (const auto* path = std::getenv("OSTF_PRESET_AUDITION_PCM")) {
            if (auto* file = std::fopen(path, "wb")) {
                static_assert(sizeof(float) == sizeof(uint32_t) && std::numeric_limits<float>::is_iec559);
                for (uint32_t i = 0; i < self.next_frame * 2; ++i) {
                    uint32_t bits{};
                    std::memcpy(&bits, &self.capture[i], sizeof(bits));
                    const std::array bytes{static_cast<unsigned char>(bits), static_cast<unsigned char>(bits >> 8),
                        static_cast<unsigned char>(bits >> 16), static_cast<unsigned char>(bits >> 24)};
                    if (std::fwrite(bytes.data(), 1, bytes.size(), file) != bytes.size()) break;
                }
                std::fclose(file);
            }
        }
        if (const auto* path = std::getenv("OSTF_PRESET_AUDITION_REPORT")) {
            if (auto* file = std::fopen(path, "w")) {
                std::fprintf(file, "{\"sampleRateHz\":%u,\"capturedFrames\":%u,\"callbacks\":%u,"
                    "\"boundarySplits\":%u,\"discontinuities\":%u,\"overBlockPeriod\":%u,\"lateSeen\":%s,"
                    "\"routes\":[\"%s\",\"%s\",\"%s\"]}\n",
                    rate, self.next_frame, self.callbacks, self.splits, self.discontinuities, self.over_budget,
                    self.late_seen ? "true" : "false", route_name(self.routes[0]), route_name(self.routes[1]),
                    route_name(self.routes[2]));
                std::fclose(file);
            }
        }
    }
    stop_processing(&self.inner);
    deactivate(&self.inner);
}

bool render_native(Bridge& self, uint32_t offset, uint32_t count, float* left, float* right) noexcept {
    struct Events {
        std::array<clap_event_midi_t, 2> values{};
        uint32_t size{};
    } events;
    const auto add = [&](uint32_t frame, uint8_t status, uint8_t velocity) {
        if (frame < offset || frame >= offset + count) return;
        auto& midi = events.values[events.size++];
        midi.header = {sizeof(midi), frame - offset, CLAP_CORE_EVENT_SPACE_ID, CLAP_EVENT_MIDI, 0};
        midi.data[0] = status;
        midi.data[1] = 69;
        midi.data[2] = velocity;
    };
    add(note_on, 0x90, 80);
    add(note_off, 0x80, 0);
    const clap_input_events_t input{&events,
        [](const clap_input_events_t* q) { return static_cast<const Events*>(q->ctx)->size; },
        [](const clap_input_events_t* q, uint32_t index) -> const clap_event_header_t* {
            return &static_cast<const Events*>(q->ctx)->values[index].header;
        }};
    float* channels[]{left, right};
    clap_audio_buffer_t stereo{channels, nullptr, 2, 0, 0};
    clap_process_t block{};
    block.frames_count = count;
    block.audio_outputs = &stereo;
    block.audio_outputs_count = 1;
    block.in_events = &input;
    return process_audio(self.instrument, &block) == CLAP_PROCESS_CONTINUE;
}

clap_process_status CLAP_ABI output(const clap_plugin_t* plugin, const clap_process_t* block) noexcept {
    const auto began = steady_clock::now();
    auto& self = bridge(plugin);
    if (!block || block->audio_outputs_count != 1 || !block->audio_outputs) return CLAP_PROCESS_ERROR;
    auto& bus = block->audio_outputs[0];
    if (bus.channel_count != 2 || !bus.data32 || !bus.data32[0] || !bus.data32[1]) return CLAP_PROCESS_ERROR;
    bus.constant_mask = 0;
    for (unsigned channel = 0; channel < 2; ++channel)
        std::fill_n(bus.data32[channel], block->frames_count, 0.0f);
    const auto* transport = block->transport;
    constexpr auto required = CLAP_TRANSPORT_IS_PLAYING | CLAP_TRANSPORT_HAS_SECONDS_TIMELINE;
    if (!transport || (transport->flags & required) != required) return CLAP_PROCESS_CONTINUE;
    const auto position = std::llround(transport->song_pos_seconds * (static_cast<double>(rate) / CLAP_SECTIME_FACTOR));
    if (position < 0 || position >= extent) return CLAP_PROCESS_CONTINUE;
    const auto frame = static_cast<uint32_t>(position);
    if (frame != self.next_frame) {
        ++self.discontinuities;
        return CLAP_PROCESS_ERROR;
    }
    const auto total = std::min(block->frames_count, extent - frame);
    for (uint32_t done = 0; done < total;) {
        const uint32_t at = frame + done, cycle = at / frames, offset = at % frames;
        const auto count = std::min(total - done, frames - offset);
        if (offset == 0) {
            if (done != 0) ++self.splits;
            const auto prepared = cycle == 2 ? self.ready->ready() : self.late->ready();
            if (cycle == 1) self.late_seen = prepared && same_transport(prepared->stamp, stamps[0]);
            self.routes[cycle] = select_loop_boundary_source(stamps[cycle],
                prepared ? std::optional{prepared->stamp} : std::nullopt, stamps[0]);
            if (cycle == 0) self.delayed_request.store(true, std::memory_order_release);
            if (cycle == 1) self.prepare_request.store(true, std::memory_order_release);
        }
        auto* left = bus.data32[0] + done;
        auto* right = bus.data32[1] + done;
        if (self.routes[cycle] == LoopBoundarySource::retained_pcm) {
            std::copy_n(self.retained.left.data() + offset, count, left);
            std::copy_n(self.retained.right.data() + offset, count, right);
        } else if (self.routes[cycle] == LoopBoundarySource::prepared_instrument) {
            if (!render_native(self, offset, count, left, right)) return CLAP_PROCESS_ERROR;
        }
        if (self.routed_peer) self.routed_peer->mix(offset, count, left, right);
        for (uint32_t i = 0; i < count; ++i) {
            self.capture[2 * (at + i)] = left[i];
            self.capture[2 * (at + i) + 1] = right[i];
        }
        done += count;
    }
    self.next_frame += total;
    ++self.callbacks;
    if (duration_cast<nanoseconds>(steady_clock::now() - began).count() >
        static_cast<double>(block->frames_count) * 1e9 / rate) ++self.over_budget;
    return CLAP_PROCESS_CONTINUE;
}

const clap_plugin_descriptor_t* CLAP_ABI descriptor_at(const clap_plugin_factory_t*, uint32_t index) noexcept {
    return index == 0 ? &identity : nullptr;
}
const clap_plugin_t* CLAP_ABI create_fixture(const clap_plugin_factory_t*, const clap_host_t* host, const char* id) noexcept {
    if (!host || !id || std::strcmp(id, identity.id) != 0 || !clap_version_is_compatible(host->clap_version))
        return nullptr;
    auto* self = new (std::nothrow) Bridge;
    if (!self) return nullptr;
    self->inner.plugin_data = &self->instrument;
    self->outer = {&identity, self,
        [](const clap_plugin_t*) noexcept { return true; },
        [](const clap_plugin_t* p) noexcept { delete &bridge(p); },
        prepare, release, [](const clap_plugin_t*) noexcept { return true; },
        [](const clap_plugin_t*) noexcept {}, [](const clap_plugin_t*) noexcept {}, output,
        [](const clap_plugin_t*, const char* type) noexcept -> const void* {
            return type && std::strcmp(type, CLAP_EXT_AUDIO_PORTS) == 0 ? &audio_ports : nullptr;
        },
        [](const clap_plugin_t*) noexcept {}};
    return &self->outer;
}
constexpr clap_plugin_factory_t fixture_factory{plugin_count, descriptor_at, create_fixture};
const void* CLAP_ABI factory_for(const char* id) noexcept {
    return id && std::strcmp(id, CLAP_PLUGIN_FACTORY_ID) == 0 ? &fixture_factory : nullptr;
}
} // namespace audition

extern "C" CLAP_EXPORT const clap_plugin_entry_t clap_entry{CLAP_VERSION, entry_init, entry_deinit, audition::factory_for};
