// SPDX-License-Identifier: MIT
// Event-driven shared-mode output. Only the optional marker mode emits audio.
#define WIN32_LEAN_AND_MEAN
#define NOMINMAX
#include <windows.h>
#include <audioclient.h>
#include <audioclientactivationparams.h>
#include <audiopolicy.h>
#include <endpointvolume.h>
#include <mmdeviceapi.h>
#include <wrl/client.h>
#include <wrl/implements.h>
#include <portable_dsp/c_api.h>
#if defined(PORTABLE_DSP_WASAPI_CLAP)
#include <clap/clap.h>
#endif

#include <algorithm>
#include <array>
#include <cmath>
#include <cstdio>
#include <cstring>
#include <cstdint>
#include <cwchar>
#include <filesystem>
#include <fstream>
#include <future>
#include <memory>
#include <string>
#include <thread>
#include <type_traits>
#include <vector>

#include "../common/windows_process_observation.hpp"
#include "prepared_chain_check.h"

namespace {
using Microsoft::WRL::ComPtr;
using portable_dsp_example::HeapObservation;
using portable_dsp_example::IoObservation;
constexpr size_t delay_frames = 3;
constexpr unsigned default_blocks = 300;
constexpr unsigned marker_rate = 48000;
constexpr size_t marker_frames = 96000;
constexpr size_t marker_preroll_frames = 4800;
constexpr unsigned marker_control_block = 80;
constexpr DWORD marker_control_sleep_ms = 65;

struct ClockWindow {
    LARGE_INTEGER start{};
    LARGE_INTEGER end{};
};

struct RenderWindow {
    LARGE_INTEGER wake{};
    LARGE_INTEGER padding_start{};
    LARGE_INTEGER released{};
    UINT32 padding{};
};

void print_window(const ClockWindow& window) {
    std::printf("[%lld,%lld]", static_cast<long long>(window.start.QuadPart),
                static_cast<long long>(window.end.QuadPart));
}

HMODULE matched_library(const wchar_t* requested) {
    HMODULE library{};
    if (!GetModuleHandleExW(GET_MODULE_HANDLE_EX_FLAG_FROM_ADDRESS | GET_MODULE_HANDLE_EX_FLAG_UNCHANGED_REFCOUNT,
                           reinterpret_cast<LPCWSTR>(&portable_dsp_c_abi_version), &library)) return nullptr;
    std::array<wchar_t, 32768> loaded{};
    const auto size = GetModuleFileNameW(library, loaded.data(), static_cast<DWORD>(loaded.size()));
    std::error_code error;
    if (size == 0 || size >= loaded.size() ||
        !std::filesystem::equivalent(std::filesystem::path(loaded.data()), std::filesystem::path(requested), error)) {
        return nullptr;
    }
    return library;
}

template<std::size_t Count>
bool has_capabilities(HMODULE library, const std::array<const char*, Count>& required) {
    const auto query = reinterpret_cast<decltype(&portable_dsp_c_capability_id)>(
        GetProcAddress(library, "portable_dsp_c_capability_id"));
    if (!query) return false;
    std::array<bool, Count> present{};
    for (std::size_t index = 0; index < 256; ++index) {
        const char* capability = query(index);
        if (!capability) return std::all_of(present.begin(), present.end(), [](bool value) { return value; });
        for (std::size_t position = 0; position < Count; ++position)
            present[position] = present[position] || std::strcmp(capability, required[position]) == 0;
    }
    return false;
}

struct Apartment {
    HRESULT result = CoInitializeEx(nullptr, COINIT_APARTMENTTHREADED);
    ~Apartment() { if (SUCCEEDED(result)) CoUninitialize(); }
};

struct Event {
    HANDLE handle = CreateEventW(nullptr, FALSE, FALSE, nullptr);
    ~Event() { if (handle) CloseHandle(handle); }
};

struct RunningStream {
    IAudioClient* audio;
    ~RunningStream() { if (audio) audio->Stop(); }
};

struct LoopbackActivation : Microsoft::WRL::RuntimeClass<
    Microsoft::WRL::RuntimeClassFlags<Microsoft::WRL::ClassicCom>,
    IActivateAudioInterfaceCompletionHandler, Microsoft::WRL::FtmBase> {
    Event complete;
    ComPtr<IAudioClient> client;
    HRESULT result = E_UNEXPECTED;

    STDMETHODIMP ActivateCompleted(IActivateAudioInterfaceAsyncOperation* operation) override {
        ComPtr<IUnknown> instance;
        HRESULT activation{};
        result = operation->GetActivateResult(&activation, instance.GetAddressOf());
        if (SUCCEEDED(result)) result = activation;
        if (SUCCEEDED(result)) result = instance.As(&client);
        SetEvent(complete.handle);
        return S_OK;
    }
};

bool float_mix(const WAVEFORMATEX& format);

struct ProcessLoopback {
    struct PacketPosition {
        size_t copied_frame;
        UINT32 count;
        DWORD flags;
        UINT64 device_frame;
        UINT64 qpc_100ns;
        LONGLONG acquired_qpc;
    };
    static constexpr size_t packet_position_limit = 8192;
    ComPtr<IAudioClient> audio;
    ComPtr<IAudioCaptureClient> capture;
    std::unique_ptr<Event> ready;
    std::vector<float> samples;
    std::vector<PacketPosition> packet_positions;
    size_t frames{};
    unsigned discontinuities{}, timestamp_errors{}, packets{};
    bool running{};
    bool observe_packet_clock{};
    LARGE_INTEGER qpc_frequency{};

    ~ProcessLoopback() { if (running) audio->Stop(); }

    HRESULT start(DWORD process_id = GetCurrentProcessId(), unsigned sample_rate = marker_rate, bool event_wait = false) {
        auto activation = Microsoft::WRL::Make<LoopbackActivation>();
        if (!activation || !activation->complete.handle) return E_OUTOFMEMORY;
        AUDIOCLIENT_ACTIVATION_PARAMS params{};
        params.ActivationType = AUDIOCLIENT_ACTIVATION_TYPE_PROCESS_LOOPBACK;
        params.ProcessLoopbackParams = {process_id, PROCESS_LOOPBACK_MODE_INCLUDE_TARGET_PROCESS_TREE};
        PROPVARIANT variant{};
        variant.vt = VT_BLOB;
        variant.blob = {sizeof params, reinterpret_cast<BYTE*>(&params)};
        ComPtr<IActivateAudioInterfaceAsyncOperation> operation;
        HRESULT result = ActivateAudioInterfaceAsync(VIRTUAL_AUDIO_DEVICE_PROCESS_LOOPBACK, __uuidof(IAudioClient),
                                                       &variant, activation.Get(), operation.GetAddressOf());
        if (FAILED(result)) return result;
        if (WaitForSingleObject(activation->complete.handle, 5000) != WAIT_OBJECT_0)
            return HRESULT_FROM_WIN32(ERROR_TIMEOUT);
        if (FAILED(activation->result)) return activation->result;
        audio = activation->client;
        WAVEFORMATEX format{WAVE_FORMAT_IEEE_FLOAT, 2, sample_rate, sample_rate * 8, 8, 32, 0};
        return start_client(format, event_wait);
    }

    HRESULT start_endpoint(IMMDevice& endpoint, unsigned sample_rate) {
        HRESULT result = endpoint.Activate(__uuidof(IAudioClient), CLSCTX_INPROC_SERVER, nullptr,
                                           reinterpret_cast<void**>(audio.GetAddressOf()));
        if (FAILED(result)) return result;
        WAVEFORMATEX* mix{};
        if (FAILED(result = audio->GetMixFormat(&mix))) return result;
        const std::unique_ptr<WAVEFORMATEX, decltype(&CoTaskMemFree)> format(mix, CoTaskMemFree);
        if (!format || !float_mix(*format) || format->nChannels != 2 || format->nSamplesPerSec != sample_rate)
            return AUDCLNT_E_UNSUPPORTED_FORMAT;
        return start_client(*format, true);
    }

    HRESULT start_client(const WAVEFORMATEX& format, bool event_wait) {
        const DWORD flags = AUDCLNT_STREAMFLAGS_LOOPBACK | (event_wait ? AUDCLNT_STREAMFLAGS_EVENTCALLBACK : 0);
        HRESULT result = audio->Initialize(AUDCLNT_SHAREMODE_SHARED, flags, 0, 0, &format, nullptr);
        if (FAILED(result) || FAILED(result = audio->GetService(IID_PPV_ARGS(capture.GetAddressOf())))) return result;
        if (event_wait) {
            ready = std::make_unique<Event>();
            if (!ready->handle) return HRESULT_FROM_WIN32(GetLastError());
            if (FAILED(result = audio->SetEventHandle(ready->handle))) return result;
        }
        samples.resize(format.nSamplesPerSec * 2 * 10);
        if (observe_packet_clock) {
            if (!QueryPerformanceFrequency(&qpc_frequency)) return HRESULT_FROM_WIN32(GetLastError());
            packet_positions.reserve(packet_position_limit);
        }
        result = audio->Start();
        running = SUCCEEDED(result);
        return result;
    }

    HRESULT drain() {
        if (!running) return S_OK;
        UINT32 queued{};
        for (;;) {
            auto result = capture->GetNextPacketSize(&queued);
            if (FAILED(result) || !queued) return result;
            BYTE* data{};
            UINT32 count{};
            DWORD flags{};
            UINT64 device_frame{}, qpc_100ns{};
            result = capture->GetBuffer(&data, &count, &flags, observe_packet_clock ? &device_frame : nullptr,
                                        observe_packet_clock ? &qpc_100ns : nullptr);
            if (FAILED(result)) return result;
            if (!count) return S_OK;
            const bool fits = count <= samples.size() / 2 - frames &&
                              (data || (flags & AUDCLNT_BUFFERFLAGS_SILENT));
            if (fits) {
                LARGE_INTEGER acquired{};
                if (observe_packet_clock) QueryPerformanceCounter(&acquired);
                auto* target = samples.data() + frames * 2;
                if (flags & AUDCLNT_BUFFERFLAGS_SILENT) std::fill_n(target, count * 2, 0.f);
                else std::memcpy(target, data, count * 2 * sizeof(float));
                if (observe_packet_clock && packet_positions.size() < packet_position_limit)
                    packet_positions.push_back({frames, count, flags, device_frame, qpc_100ns, acquired.QuadPart});
                frames += count;
                if (packets) discontinuities += (flags & AUDCLNT_BUFFERFLAGS_DATA_DISCONTINUITY) != 0;
                timestamp_errors += (flags & AUDCLNT_BUFFERFLAGS_TIMESTAMP_ERROR) != 0;
                ++packets;
            }
            if (FAILED(result = capture->ReleaseBuffer(count))) return result;
            if (!fits) return HRESULT_FROM_WIN32(ERROR_INSUFFICIENT_BUFFER);
        }
    }

    HRESULT save(const wchar_t* path) const {
        const HANDLE file = CreateFileW(path, GENERIC_WRITE, 0, nullptr, CREATE_NEW, FILE_ATTRIBUTE_NORMAL, nullptr);
        if (file == INVALID_HANDLE_VALUE) return HRESULT_FROM_WIN32(GetLastError());
        const auto bytes = static_cast<DWORD>(frames * 2 * sizeof(float));
        DWORD written{};
        const bool saved = WriteFile(file, samples.data(), bytes, &written, nullptr) && written == bytes;
        CloseHandle(file);
        return saved ? S_OK : HRESULT_FROM_WIN32(ERROR_WRITE_FAULT);
    }
};

int fail(const char* operation, HRESULT result) {
    std::fprintf(stderr, "%s failed (HRESULT 0x%08lx).\n", operation, static_cast<unsigned long>(result));
    return 1;
}

// The endpoint mode is for an isolated test session with one known producer.
// Audio session enumeration can block in COM. Keep it off the packet reader.
struct EndpointObservation {
    struct LevelSample {
        LONGLONG qpc_begin{}, qpc_end{};
        float endpoint_db{}, session_scalar{};
        BOOL endpoint_mute{}, session_mute{};
    };

    static constexpr DWORD session_poll_ms = 10;
    ProcessLoopback stream;
    Event stop_observer;
    std::thread observer;
    HRESULT observer_result = S_OK;
    bool target_seen{};
    unsigned session_checks{};
    LONGLONG longest_session_check{};
    std::vector<LevelSample> levels;
    unsigned unavailable_levels{};

    ~EndpointObservation() { finish_observation(); }

    HRESULT start(unsigned sample_rate, DWORD target) {
        if (!stop_observer.handle) return HRESULT_FROM_WIN32(GetLastError());
        ComPtr<IMMDeviceEnumerator> devices;
        HRESULT result = CoCreateInstance(__uuidof(MMDeviceEnumerator), nullptr, CLSCTX_INPROC_SERVER,
                                          IID_PPV_ARGS(devices.GetAddressOf()));
        if (FAILED(result)) return result;
        ComPtr<IMMDevice> endpoint;
        result = devices->GetDefaultAudioEndpoint(eRender, eConsole, endpoint.GetAddressOf());
        if (FAILED(result)) return result;
        wchar_t* id{};
        result = endpoint->GetId(&id);
        if (FAILED(result)) return result;
        const std::unique_ptr<wchar_t, decltype(&CoTaskMemFree)> endpoint_id(id, CoTaskMemFree);
        std::promise<HRESULT> initial_check;
        auto ready = initial_check.get_future();
        observer = std::thread([this, endpoint_name = std::wstring(endpoint_id.get()), target,
                                started = std::move(initial_check)]() mutable {
            observe(endpoint_name.c_str(), target, started);
        });
        if (FAILED(result = ready.get())) return result;
        stream.observe_packet_clock = true;
        return stream.start_endpoint(*endpoint.Get(), sample_rate);
    }

    HRESULT finish_observation() {
        if (observer.joinable()) {
            SetEvent(stop_observer.handle);
            observer.join();
        }
        return observer_result;
    }

    void observe(const wchar_t* endpoint_id, DWORD target, std::promise<HRESULT>& started) {
        Apartment apartment;
        ComPtr<IMMDeviceEnumerator> devices;
        ComPtr<IMMDevice> endpoint;
        ComPtr<IAudioSessionManager2> sessions;
        ComPtr<IAudioEndpointVolume> volume;
        HRESULT result = apartment.result;
        if (SUCCEEDED(result))
            result = CoCreateInstance(__uuidof(MMDeviceEnumerator), nullptr, CLSCTX_INPROC_SERVER,
                                      IID_PPV_ARGS(devices.GetAddressOf()));
        if (SUCCEEDED(result)) result = devices->GetDevice(endpoint_id, endpoint.GetAddressOf());
        if (SUCCEEDED(result))
            result = endpoint->Activate(__uuidof(IAudioSessionManager2), CLSCTX_INPROC_SERVER, nullptr,
                                        reinterpret_cast<void**>(sessions.GetAddressOf()));
        if (SUCCEEDED(result)) {
            endpoint->Activate(__uuidof(IAudioEndpointVolume), CLSCTX_INPROC_SERVER, nullptr,
                               reinterpret_cast<void**>(volume.GetAddressOf()));
            result = check_sessions(*sessions.Get(), volume.Get(), target);
        }
        started.set_value(result);
        while (SUCCEEDED(result)) {
            const DWORD waited = WaitForSingleObject(stop_observer.handle, session_poll_ms);
            if (waited == WAIT_OBJECT_0) break;
            if (waited != WAIT_TIMEOUT) {
                result = HRESULT_FROM_WIN32(GetLastError());
                break;
            }
            result = check_sessions(*sessions.Get(), volume.Get(), target);
        }
        observer_result = result;
    }

    HRESULT check_sessions(IAudioSessionManager2& sessions, IAudioEndpointVolume* volume, DWORD target) {
        LARGE_INTEGER begin{}, end{};
        if (!QueryPerformanceCounter(&begin)) return HRESULT_FROM_WIN32(GetLastError());
        ComPtr<IAudioSessionEnumerator> list;
        HRESULT result = sessions.GetSessionEnumerator(list.GetAddressOf());
        if (FAILED(result)) return result;
        int count{};
        if (FAILED(result = list->GetCount(&count))) return result;
        ComPtr<IAudioSessionControl> target_session;
        unsigned target_sessions = 0;
        for (int index = 0; index < count; ++index) {
            ComPtr<IAudioSessionControl> session;
            if (FAILED(result = list->GetSession(index, session.GetAddressOf()))) return result;
            AudioSessionState state{};
            if (FAILED(result = session->GetState(&state))) return result;
            if (state != AudioSessionStateActive) continue;
            ComPtr<IAudioSessionControl2> identity;
            if (FAILED(result = session.As(&identity))) return result;
            DWORD owner{};
            if (identity->GetProcessId(&owner) != S_OK || (owner != target && owner != GetCurrentProcessId()))
                return HRESULT_FROM_WIN32(ERROR_BUSY);
            if (owner == target) {
                target_session = session;
                ++target_sessions;
            }
        }
        if (target_sessions) {
            target_seen = true;
            if (target_sessions == 1 && volume) sample_levels(*target_session.Get(), *volume);
            else ++unavailable_levels;
        }
        if (!QueryPerformanceCounter(&end)) return HRESULT_FROM_WIN32(GetLastError());
        longest_session_check = std::max(longest_session_check, end.QuadPart - begin.QuadPart);
        ++session_checks;
        return S_OK;
    }

    void sample_levels(IAudioSessionControl& session, IAudioEndpointVolume& volume) {
        ComPtr<ISimpleAudioVolume> session_volume;
        LevelSample sample;
        LARGE_INTEGER begin{}, end{};
        if (levels.size() >= 8192 || !QueryPerformanceCounter(&begin) ||
            FAILED(session.QueryInterface(IID_PPV_ARGS(session_volume.GetAddressOf()))) ||
            FAILED(volume.GetMasterVolumeLevel(&sample.endpoint_db)) ||
            FAILED(volume.GetMute(&sample.endpoint_mute)) ||
            FAILED(session_volume->GetMasterVolume(&sample.session_scalar)) ||
            FAILED(session_volume->GetMute(&sample.session_mute)) ||
            !std::isfinite(sample.endpoint_db) || !std::isfinite(sample.session_scalar) ||
            !QueryPerformanceCounter(&end)) {
            ++unavailable_levels;
            return;
        }
        sample.qpc_begin = begin.QuadPart;
        sample.qpc_end = end.QuadPart;
        levels.push_back(sample);
    }

    void print_session_check() const {
        std::printf(",\"sessionChecks\":%u,\"sessionPollIntervalMs\":%lu,\"longestSessionCheckQpcTicks\":%lld",
                    session_checks, session_poll_ms, static_cast<long long>(longest_session_check));
        std::printf(",\"playbackLevels\":{\"version\":1,\"unavailable\":%u,\"rows\":[", unavailable_levels);
        const char* separator = "";
        for (const auto& sample : levels) {
            std::printf("%s[%lld,%lld,%.9g,%s,%.9g,%s]", separator, static_cast<long long>(sample.qpc_begin),
                        static_cast<long long>(sample.qpc_end), sample.endpoint_db,
                        sample.endpoint_mute ? "true" : "false", sample.session_scalar,
                        sample.session_mute ? "true" : "false");
            separator = ",";
        }
        std::fputs("]}", stdout);
    }
};

void print_capture(const ProcessLoopback& loopback, DWORD process_id, unsigned rate,
                   const LARGE_INTEGER& ready, bool clock, bool event_wait, unsigned wakeups,
                   DWORD pause_ms = 0, unsigned pause_frame = 0, size_t paused_after_frames = 0,
                   LARGE_INTEGER pause_started = {}, LARGE_INTEGER pause_ended = {}) {
    std::printf("{\"processId\":%lu,\"sampleRateHz\":%u,\"channels\":2,\"frames\":%zu,"
                "\"packets\":%u,\"discontinuities\":%u,\"timestampErrors\":%u",
                process_id, rate, loopback.frames, loopback.packets, loopback.discontinuities, loopback.timestamp_errors);
    if (clock) {
        std::printf(",\"packetClock\":{\"version\":2,\"omitted\":%zu,\"waitMode\":\"%s\","
                    "\"audioWakeups\":%u,\"qpcFrequencyHz\":%lld,\"captureReadyQpc\":%lld",
                    loopback.packets - loopback.packet_positions.size(), event_wait ? "event" : "poll", wakeups,
                    static_cast<long long>(loopback.qpc_frequency.QuadPart), static_cast<long long>(ready.QuadPart));
        if (pause_ms) {
            std::printf(",\"drainPause\":{\"requestedAfterFrames\":%u,\"requestedMs\":%lu,"
                        "\"copiedFrames\":%zu,\"startQpc\":%lld,\"endQpc\":%lld}",
                        pause_frame, pause_ms, paused_after_frames, static_cast<long long>(pause_started.QuadPart),
                        static_cast<long long>(pause_ended.QuadPart));
        }
        std::fputs(",\"rows\":[", stdout);
        const char* separator = "";
        for (const auto& packet : loopback.packet_positions) {
            std::printf("%s[%zu,%u,%lu,%llu,%llu,%lld]", separator, packet.copied_frame, packet.count, packet.flags,
                        static_cast<unsigned long long>(packet.device_frame),
                        static_cast<unsigned long long>(packet.qpc_100ns), static_cast<long long>(packet.acquired_qpc));
            separator = ",";
        }
        std::fputs("]}", stdout);
    }
}

struct CaptureOptions {
    unsigned sample_rate = marker_rate;
    bool packet_clock{};
    bool event_wait{};
    bool announce_ready{};
    unsigned pause_frame{};
    DWORD pause_ms{};
    const wchar_t* endpoint_path{};
    bool endpoint_only{};
    DWORD duration_ms{};
};

int capture_process(const wchar_t* pid, const wchar_t* destination, const CaptureOptions& options) {
    wchar_t* end{};
    const auto number = std::wcstoull(pid, &end, 10);
    if (!number || number > MAXDWORD || *end || *pid < L'0' || *pid > L'9') return 2;
    const auto process_id = static_cast<DWORD>(number);
    const auto close_process = [](void* handle) { CloseHandle(handle); };
    const std::unique_ptr<void, decltype(close_process)> process(OpenProcess(SYNCHRONIZE, FALSE, process_id), close_process);
    if (!process) return fail("Open observed process", HRESULT_FROM_WIN32(GetLastError()));
    Apartment com;
    if (FAILED(com.result)) return fail("Initialize COM", com.result);
    ProcessLoopback loopback;
    EndpointObservation endpoint;
    const bool use_endpoint = options.endpoint_only || options.endpoint_path;
    HRESULT result{};
    if (!options.endpoint_only) {
        loopback.observe_packet_clock = options.packet_clock;
        result = loopback.start(process_id, options.sample_rate, options.event_wait);
        if (FAILED(result)) return fail("Start external process loopback", result);
    }
    if (use_endpoint && FAILED(result = endpoint.start(options.sample_rate, process_id)))
        return fail("Start isolated default endpoint loopback", result);
    auto& primary = options.endpoint_only ? endpoint.stream : loopback;
    LARGE_INTEGER ready_qpc{}, pause_started{}, pause_ended{};
    size_t paused_after_frames = 0;
    if (options.packet_clock) QueryPerformanceCounter(&ready_qpc);
    if (options.announce_ready) {
        std::fprintf(stderr, "{\"captureReadyQpc\":%lld,\"qpcFrequencyHz\":%lld}\n",
                     static_cast<long long>(ready_qpc.QuadPart), static_cast<long long>(primary.qpc_frequency.QuadPart));
        std::fflush(stderr);
    }
    const HANDLE events[]{process.get(), primary.ready ? primary.ready->handle : nullptr,
                          options.endpoint_path ? endpoint.stream.ready->handle : nullptr};
    unsigned audio_wakeups = 0;
    unsigned endpoint_wakeups = 0;
    const auto started = GetTickCount64();
    const DWORD limit_ms = options.duration_ms ? options.duration_ms : 7500;
    bool process_exited = false;
    for (auto elapsed = GetTickCount64() - started; elapsed < limit_ms; elapsed = GetTickCount64() - started) {
        const auto wait_ms = static_cast<DWORD>(std::min<ULONGLONG>(50, limit_ms - elapsed));
        const DWORD waited = options.event_wait ? WaitForMultipleObjects(options.endpoint_path ? 3 : 2, events, FALSE, wait_ms)
                                                : WaitForSingleObject(process.get(), 5);
        if (waited == WAIT_FAILED) return fail("Wait for observed process", HRESULT_FROM_WIN32(GetLastError()));
        if (options.event_wait && waited == WAIT_TIMEOUT) continue;
        if (waited == WAIT_OBJECT_0 + 1) ++audio_wakeups;
        if (waited == WAIT_OBJECT_0 + 2) ++endpoint_wakeups;
        if (use_endpoint && (options.endpoint_only || waited == WAIT_OBJECT_0 + 2) &&
                FAILED(result = endpoint.stream.drain()))
            return fail("Observe isolated default endpoint", result);
        if (waited != WAIT_OBJECT_0 && options.pause_ms && !paused_after_frames && loopback.frames >= options.pause_frame) {
            // Diagnostic delay between drain calls, with no capture packet acquired.
            paused_after_frames = loopback.frames;
            QueryPerformanceCounter(&pause_started);
            Sleep(options.pause_ms);
            QueryPerformanceCounter(&pause_ended);
        }
        if (!options.endpoint_only && FAILED(result = loopback.drain())) return fail("Read external process loopback", result);
        if (waited == WAIT_OBJECT_0) {
            process_exited = true;
            break;
        }
    }
    if (process_exited && options.duration_ms)
        return fail("Observed process exited before the fixed capture ended", HRESULT_FROM_WIN32(ERROR_OPERATION_ABORTED));
    if (!process_exited && !options.duration_ms)
        return fail("External playback timed out", HRESULT_FROM_WIN32(ERROR_TIMEOUT));
    if (process_exited) Sleep(100);
    if (!options.endpoint_only && FAILED(result = loopback.drain())) return fail("Drain external process loopback", result);
    if (use_endpoint) {
        if (FAILED(result = endpoint.stream.drain())) return fail("Drain isolated endpoint", result);
        if (FAILED(result = endpoint.finish_observation())) return fail("Check isolated endpoint sessions", result);
        if (!endpoint.target_seen || !endpoint.stream.frames)
            return fail("Expected the target render session on the default endpoint", HRESULT_FROM_WIN32(ERROR_NO_DATA));
    }
    if (!primary.frames) return fail("No captured external audio", HRESULT_FROM_WIN32(ERROR_NO_DATA));
    if (FAILED(result = primary.save(destination))) return fail("Save external capture", result);
    if (options.endpoint_path && FAILED(result = endpoint.stream.save(options.endpoint_path)))
        return fail("Save endpoint loopback", result);
    print_capture(primary, process_id, options.sample_rate, ready_qpc, options.packet_clock,
                  options.event_wait, audio_wakeups, options.pause_ms, options.pause_frame,
                  paused_after_frames, pause_started, pause_ended);
    if (options.endpoint_only) endpoint.print_session_check();
    if (options.duration_ms) std::printf(",\"requestedCaptureDurationMs\":%lu", options.duration_ms);
    if (options.endpoint_path) {
        std::fputs(",\"endpoint\":", stdout);
        print_capture(endpoint.stream, process_id, options.sample_rate, ready_qpc, true, true, endpoint_wakeups);
        endpoint.print_session_check();
        std::putchar('}');
    }
    std::puts("}");
    return std::fflush(stdout) == 0 ? 0 : fail("Write capture receipt", HRESULT_FROM_WIN32(ERROR_WRITE_FAULT));
}

float marker_source(size_t frame, size_t channel) {
    if (frame < marker_preroll_frames) return 0;
    frame -= marker_preroll_frames;
    if (frame >= marker_frames || frame % 32 != 0) return 0;
    std::uint32_t word = static_cast<std::uint32_t>(frame / 32) * 0x9e3779b9u + 0x85ebca6bu;
    word ^= word >> 16;
    word *= 0x7feb352du;
    const bool positive = ((word >> 31) ^ (channel & 1)) != 0;
    return positive ? 1.f / 512 : -1.f / 512;
}

struct Dsp {
    static constexpr const char* fixture = "gain-filter-delay";
    static constexpr unsigned detector_channels = 0;
    portable_dsp_c_gain_smoother* gain{};
    portable_dsp_c_biquad* filter{};
    portable_dsp_c_delay* delay{};
    size_t channels{};
    size_t cursor{};
    bool marker{};

    ~Dsp() {
        portable_dsp_c_delay_destroy(delay);
        portable_dsp_c_biquad_destroy(filter);
        portable_dsp_c_gain_smoother_destroy(gain);
    }

    bool prepare(unsigned rate, size_t frames, size_t width) {
        channels = width;
        // Two-tap averaging filter with exact binary coefficients.
        constexpr portable_dsp_c_biquad_coefficients coefficients{.5, .5, 0, 0, 0};
        return portable_dsp_c_gain_smoother_create(frames, width, 0, .5f, &gain) == PORTABLE_DSP_C_OK &&
            portable_dsp_c_biquad_create(rate, frames, width, &coefficients, &filter) == PORTABLE_DSP_C_OK &&
            portable_dsp_c_delay_create(rate, frames, width, delay_frames, &delay) == PORTABLE_DSP_C_OK;
    }

    float source(size_t frame, size_t channel) const {
        if (marker) return marker_source(frame, channel);
        return frame % 32 == 0 ? (channel % 2 == 0 ? .25f : -.25f) : 0;
    }

    bool process(float* samples, size_t frames) {
        for (size_t frame = 0; frame < frames; ++frame)
            for (size_t channel = 0; channel < channels; ++channel)
                samples[frame * channels + channel] = source(cursor + frame, channel);
        return portable_dsp_c_gain_smoother_process(gain, samples, frames, frames * channels, nullptr, 0)
                == PORTABLE_DSP_C_OK &&
            portable_dsp_c_biquad_process(filter, samples, frames, frames * channels) == PORTABLE_DSP_C_OK &&
            portable_dsp_c_delay_process(delay, samples, frames, frames * channels) == PORTABLE_DSP_C_OK;
    }

    bool check(const float* samples, size_t frames) {
        for (size_t frame = 0; frame < frames; ++frame)
            for (size_t channel = 0; channel < channels; ++channel) {
                const auto absolute = cursor + frame;
                const float current = absolute < delay_frames ? 0 : source(absolute - delay_frames, channel);
                const float previous = absolute <= delay_frames ? 0 : source(absolute - delay_frames - 1, channel);
                const float expected = .25f * (current + previous);
                if (samples[frame * channels + channel] != expected) return false;
            }
        cursor += frames;
        return true;
    }
};

struct PlanarChainDsp {
    static constexpr const char* fixture = "planar-gain-filter-delay";
    static constexpr unsigned detector_channels = 0;
    portable_dsp_c_gain_smoother* gain{};
    portable_dsp_c_low_pass* filter{};
    portable_dsp_c_delay* delay{};
    std::array<std::vector<float>, chain_channels> output;
    std::vector<portable_dsp_c_gain_event> events;
    float source[chain_channels][chain_frames]{};
    double history[chain_channels]{};
    double delayed[chain_channels][chain_delay_frames]{};
    size_t cursor{};

    ~PlanarChainDsp() {
        portable_dsp_c_delay_destroy(delay);
        portable_dsp_c_low_pass_destroy(filter);
        portable_dsp_c_gain_smoother_destroy(gain);
    }

    bool prepare(unsigned rate, size_t frames, size_t width) {
        if (width != chain_channels) {
            std::fputs("The planar chain fixture requires a stereo render stream.\n", stderr);
            return false;
        }
        for (auto& plane : output) plane.resize(frames);
        events.resize(frames);
        fill_prepared_chain_input(source);
        return portable_dsp_c_gain_smoother_create(frames, width, frames, 1.0f, &gain) == PORTABLE_DSP_C_OK &&
            portable_dsp_c_low_pass_create(rate, frames, width, rate / 4.0, &filter) == PORTABLE_DSP_C_OK &&
            portable_dsp_c_delay_create(rate, frames, width, chain_delay_frames, &delay) == PORTABLE_DSP_C_OK;
    }

    bool process(float* samples, size_t frames) {
        size_t event_count = 0;
        for (size_t frame = 0; frame < frames; ++frame) {
            const auto phase = (cursor + frame) % chain_frames;
            // Repeat only the input and gain pattern. The filter and delay carry state.
            if (phase == 0) events[event_count++] = {frame, 1.0f, 0};
            for (size_t step = 0; step < chain_step_count; ++step)
                if (phase == chain_step_frames[step]) events[event_count++] = {frame, chain_step_gains[step], 0};
            for (size_t channel = 0; channel < chain_channels; ++channel)
                output[channel][frame] = source[channel][phase];
        }
        float* planes[chain_channels] = {output[0].data(), output[1].data()};
        if (process_prepared_chain(gain, filter, delay, planes, frames, events.data(), event_count) != PORTABLE_DSP_C_OK)
            return false;
        for (size_t frame = 0; frame < frames; ++frame)
            for (size_t channel = 0; channel < chain_channels; ++channel)
                samples[frame * chain_channels + channel] = output[channel][frame];
        return true;
    }

    bool check(const float* samples, size_t frames) {
        const double alpha = std::sqrt(3.0) - 1.0;
        for (size_t frame = 0; frame < frames; ++frame) {
            const auto absolute = cursor + frame;
            const auto phase = absolute % chain_frames;
            const auto slot = absolute % chain_delay_frames;
            const double level = phase < chain_step_frames[0] ? 1.0 :
                phase < chain_step_frames[1] ? chain_step_gains[0] : chain_step_gains[1];
            for (size_t channel = 0; channel < chain_channels; ++channel) {
                if (!(std::fabs(samples[frame * chain_channels + channel] - delayed[channel][slot]) <= chain_tolerance))
                    return false;
                history[channel] += alpha * (level * source[channel][phase] - history[channel]);
                delayed[channel][slot] = history[channel];
            }
        }
        cursor += frames;
        return true;
    }
};

struct SavedGraphPcm {
    const wchar_t* input_path{};
    const wchar_t* expected_path{};
    const wchar_t* start_path{};
    std::vector<float> input, expected;

    bool load(unsigned rate) {
        return read(input_path, input, rate) && read(expected_path, expected, rate) && input.size() == expected.size();
    }

    static bool read(const wchar_t* path, std::vector<float>& samples, unsigned rate) {
        std::ifstream stream(std::filesystem::path(path), std::ios::binary | std::ios::ate);
        const auto size = stream.tellg();
        constexpr auto frame_bytes = 2 * sizeof(float);
        if (size <= 0 || size > static_cast<std::streamoff>(2 * rate * frame_bytes) ||
            static_cast<std::streamoff>(size) % frame_bytes) return false;
        samples.resize(static_cast<size_t>(size) / sizeof(float));
        stream.seekg(0);
        return stream.read(reinterpret_cast<char*>(samples.data()), static_cast<std::streamsize>(size)) &&
            std::all_of(samples.begin(), samples.end(), [](float value) { return std::isfinite(value); });
    }

    bool await_start() const {
        const auto end = GetTickCount64() + 6000;
        std::error_code error;
        while (GetTickCount64() < end) {
            if (std::filesystem::exists(start_path, error)) return true;
            if (error) return false;
            Sleep(10);
        }
        return false;
    }
};

struct SavedReferenceDsp {
    static constexpr const char* fixture = "saved-graph-reference-pcm";
    static constexpr unsigned detector_channels = 0;
    const SavedGraphPcm* saved_pcm{};
    size_t cursor{};
    size_t channels{};

    bool prepare(unsigned, size_t, size_t width) {
        channels = width;
        return width == 2 && saved_pcm && !saved_pcm->expected.empty();
    }

    bool process(float* samples, size_t frames) {
        const auto& expected = saved_pcm->expected;
        const size_t offset = std::min(cursor * channels, expected.size());
        const size_t length = frames * channels;
        const size_t available = std::min(length, expected.size() - offset);
        std::copy_n(expected.data() + offset, available, samples);
        std::fill(samples + available, samples + length, 0.f);
        return true;
    }

    bool check(const float*, size_t frames) {
        cursor += frames;
        return true;
    }
};

#if defined(PORTABLE_DSP_WASAPI_CLAP)
template<bool Sidechain, bool Selector = false>
struct ClapDsp : Dsp {
    static_assert(!Sidechain || !Selector);
    static constexpr bool selects_source = Selector;
    static constexpr const char* fixture = Selector ? "clap-stereo-source-selector"
        : Sidechain ? "clap-mono-sidechain-compressor" : "clap-gain-filter-delay";
    static constexpr const char* plugin_id = Selector ? "org.ostf.portable-dsp.source-selector-fixture"
        : Sidechain ? "org.ostf.portable-dsp.sidechain-preview" : "org.ostf.portable-dsp.basic-graph-preview";
    static constexpr unsigned detector_channels = Sidechain ? 1 : 0;

    explicit ClapDsp(const wchar_t* path) : module_path(path) {}
    ~ClapDsp() {
        portable_dsp_c_compressor_destroy(reference);
        if (plugin) {
            if (processing) plugin->stop_processing(plugin);
            if (activated) plugin->deactivate(plugin);
            plugin->destroy(plugin);
        }
        if (entry_initialized) entry->deinit();
        if (library) FreeLibrary(library);
    }

    bool prepare(unsigned rate, size_t frames, size_t width) {
        if (width != 2 || frames == 0 || frames > 65536 || !load()) return false;
        activated = plugin->activate(plugin, rate, 1, static_cast<uint32_t>(frames));
        if (!activated) return false;
        channels = width;
        sample_rate = rate;
        for (auto& channel : planar) channel.resize(frames);
        pointers = {planar[0].data(), planar[1].data()};
        if constexpr (Selector) {
            for (auto& channel : alternate) channel.resize(frames);
            alternate_pointers = {alternate[0].data(), alternate[1].data()};
        }
        if constexpr (Sidechain) {
            detector.resize(frames);
            expected.resize(frames * channels);
            detector_pointer = detector.data();
            const portable_dsp_c_compressor_settings settings{-18, 4, 0, 0, (rate + 19u) / 20u, 0};
            if (portable_dsp_c_compressor_create(rate, frames, width, &settings, &reference) != PORTABLE_DSP_C_OK)
                return false;
        }
        return true;
    }

    bool load() {
        if (plugin) return true;
        library = LoadLibraryExW(module_path, nullptr, LOAD_LIBRARY_SEARCH_DLL_LOAD_DIR | LOAD_LIBRARY_SEARCH_DEFAULT_DIRS);
        if (!library) return false;
        entry = reinterpret_cast<const clap_plugin_entry_t*>(GetProcAddress(library, "clap_entry"));
        const auto path = std::filesystem::path(module_path).u8string();
        if (!entry || !clap_version_is_compatible(entry->clap_version) || !entry->init(path.c_str())) return false;
        entry_initialized = true;
        const auto* factory = static_cast<const clap_plugin_factory_t*>(entry->get_factory(CLAP_PLUGIN_FACTORY_ID));
        if (!factory) return false;
        plugin = factory->create_plugin(factory, &host, plugin_id);
        if (!plugin || !plugin->init(plugin)) return false;
        const auto* ports = static_cast<const clap_plugin_audio_ports_t*>(
            plugin->get_extension(plugin, CLAP_EXT_AUDIO_PORTS));
        if (!ports || ports->count(plugin, true) != input.size() || ports->count(plugin, false) != 1) return false;
        clap_audio_port_info_t main_in{}, main_out{}, detector_in{};
        if (!ports->get(plugin, 0, true, &main_in) || !ports->get(plugin, 0, false, &main_out) ||
            main_in.channel_count != 2 || main_out.channel_count != 2 ||
            !(main_in.flags & CLAP_AUDIO_PORT_IS_MAIN) || !(main_out.flags & CLAP_AUDIO_PORT_IS_MAIN) ||
            main_in.in_place_pair != main_out.id || main_out.in_place_pair != main_in.id) return false;
        if constexpr (Sidechain || Selector) {
            if (!ports->get(plugin, 1, true, &detector_in) || detector_in.channel_count != (Selector ? 2u : 1u) ||
                (detector_in.flags & CLAP_AUDIO_PORT_IS_MAIN)) return false;
        }
        return true;
    }

    bool calibrate_heap() const {
        if (!plugin->activate(plugin, 48000, 1, 4)) return false;
        plugin->deactivate(plugin);
        return true;
    }

    void stage(size_t frames) {
        if (!processing) processing = plugin->start_processing(plugin);
        for (size_t channel = 0; channel < channels; ++channel)
            for (size_t frame = 0; frame < frames; ++frame)
                planar[channel][frame] = Sidechain ? program(channel) : prepared_sample(cursor + frame, channel);
        input[0] = {pointers.data(), nullptr, 2, 0, 0};
        if constexpr (Sidechain) {
            for (size_t frame = 0; frame < frames; ++frame)
                detector[frame] = detector_sample(cursor + frame);
            input[1] = {&detector_pointer, nullptr, 1, 0, 0};
        }
        if constexpr (Selector) {
            for (size_t channel = 0; channel < channels; ++channel)
                for (size_t frame = 0; frame < frames; ++frame)
                    alternate[channel][frame] = alternate_sample(cursor + frame, channel);
            input[1] = {alternate_pointers.data(), nullptr, 2, 0, 0};
        }
        output = input[0];
        block = {};
        block.frames_count = static_cast<uint32_t>(frames);
        block.steady_time = static_cast<int64_t>(cursor);
        block.audio_inputs = input.data();
        block.audio_outputs = &output;
        block.audio_inputs_count = static_cast<uint32_t>(input.size());
        block.audio_outputs_count = 1;
        if constexpr (Selector) {
            const auto phase = selector_blocks % 4;
            if (phase == 1 || phase == 3) {
                const bool deferred = phase == 1;
                selector_event = {{sizeof(clap_event_param_value_t),
                                   deferred ? static_cast<uint32_t>(frames / 2) : 0,
                                   CLAP_CORE_EVENT_SPACE_ID, CLAP_EVENT_PARAM_VALUE, 0},
                                  0, nullptr, -1, -1, -1, -1, deferred ? 0.0 : 1.0};
                block.in_events = &selector_events;
            }
        }
        if (saved_pcm) {
            transport.flags = CLAP_TRANSPORT_IS_PLAYING | CLAP_TRANSPORT_HAS_SECONDS_TIMELINE;
            transport.song_pos_seconds = static_cast<int64_t>(cursor) * CLAP_SECTIME_FACTOR / sample_rate;
            block.transport = &transport;
        }
    }

    bool callback() {
        if constexpr (Selector) {
            if (block.frames_count < 2) return false;
        }
        return processing && plugin->process(plugin, &block) == CLAP_PROCESS_CONTINUE;
    }

    void copy_output(float* samples, size_t frames) const {
        for (size_t frame = 0; frame < frames; ++frame)
            for (size_t channel = 0; channel < channels; ++channel)
                samples[frame * channels + channel] = planar[channel][frame];
    }

    clap_version_t version() const noexcept { return entry->clap_version; }

    bool check(const float* samples, size_t frames) {
        if constexpr (Selector) {
            const auto phase = selector_blocks % 4;
            const bool use_alternate = phase == 2;
            for (size_t frame = 0; frame < frames; ++frame) {
                for (size_t channel = 0; channel < channels; ++channel) {
                    const float expected_sample = use_alternate ? alternate_sample(cursor + frame, channel)
                                                                : source(cursor + frame, channel);
                    if (samples[frame * channels + channel] != expected_sample) return false;
                }
            }
            ++selector_blocks;
            alternate_blocks += use_alternate;
            deferred_events += phase == 1;
            immediate_events += phase == 3;
            cursor += frames;
            return true;
        } else if constexpr (!Sidechain) {
            if (!saved_pcm) return Dsp::check(samples, frames);
            for (size_t index = 0; index < frames * channels; ++index) {
                const size_t total = cursor * channels + index;
                const float expected_sample = total < saved_pcm->expected.size() ? saved_pcm->expected[total] : 0;
                if (samples[index] != expected_sample) return false;
            }
            cursor += frames;
            return true;
        } else {
            for (size_t frame = 0; frame < frames; ++frame) {
                if (detector[frame] != detector_sample(cursor + frame)) return false;
                for (size_t channel = 0; channel < channels; ++channel)
                    expected[frame * channels + channel] = program(channel);
            }
            if (portable_dsp_c_compressor_process_sidechain(reference, expected.data(), frames,
                    frames * channels, detector.data(), detector_channels, frames) != PORTABLE_DSP_C_OK ||
                !std::equal(expected.data(), expected.data() + frames * channels, samples)) return false;
            for (size_t frame = 0; frame < frames; ++frame) {
                const bool keyed = detector[frame] != 0;
                keyed_frames += keyed;
                if (keyed && (samples[frame * channels] >= program(0) ||
                              samples[frame * channels + 1] <= program(1))) return false;
            }
            cursor += frames;
            return true;
        }
    }

    size_t keyed_frames{};
    size_t selector_blocks{}, alternate_blocks{}, deferred_events{}, immediate_events{};
    const SavedGraphPcm* saved_pcm{};

private:
    float prepared_sample(size_t frame, size_t channel) const {
        if (!saved_pcm) return source(frame, channel);
        const size_t index = frame * channels + channel;
        return index < saved_pcm->input.size() ? saved_pcm->input[index] : 0.f;
    }

    static float program(size_t channel) noexcept { return channel == 0 ? .5f : -.25f; }
    static float alternate_sample(size_t frame, size_t channel) noexcept {
        return channel == 0 ? -.5f - static_cast<float>(frame % 31) / 256.f
                            : .5f + static_cast<float>(frame % 29) / 256.f;
    }
    static float detector_sample(size_t frame) noexcept {
        const auto phase = frame % 8192;
        return phase >= 4096 && phase < 4993 ? .75f : 0.f;
    }
    static const void* CLAP_ABI extension(const clap_host_t*, const char*) { return nullptr; }
    static void CLAP_ABI request(const clap_host_t*) {}

    const wchar_t* module_path;
    HMODULE library{};
    const clap_plugin_entry_t* entry{};
    const clap_plugin_t* plugin{};
    clap_host_t host{CLAP_VERSION, nullptr, "Portable DSP WASAPI reference host", "OSTF contributors",
                     "", "1", extension, request, request, request};
    bool entry_initialized{};
    bool activated{};
    bool processing{};
    unsigned sample_rate{};
    clap_event_transport_t transport{{sizeof(clap_event_transport_t), 0, CLAP_CORE_EVENT_SPACE_ID,
                                      CLAP_EVENT_TRANSPORT, 0}};
    std::array<std::vector<float>, 2> planar;
    std::array<float*, 2> pointers{};
    std::vector<float> detector, expected;
    float* detector_pointer{};
    portable_dsp_c_compressor* reference{};
    std::array<std::vector<float>, 2> alternate;
    std::array<float*, 2> alternate_pointers{};
    clap_event_param_value_t selector_event{};
    clap_input_events_t selector_events{
        &selector_event,
        [](const clap_input_events_t*) -> uint32_t { return 1; },
        [](const clap_input_events_t* list, uint32_t index) -> const clap_event_header_t* {
            return index == 0 ? &static_cast<const clap_event_param_value_t*>(list->ctx)->header : nullptr;
        }
    };
    std::array<clap_audio_buffer_t, 1 + (Sidechain || Selector ? 1 : 0)> input{};
    clap_audio_buffer_t output{};
    clap_process_t block{};
};
#endif

struct SidechainDsp {
    static constexpr const char* fixture = "mono-sidechain-compressor";
    static constexpr unsigned detector_channels = 1;
    portable_dsp_c_compressor* compressor{};
    std::vector<float> detector;
    size_t channels{};
    size_t cursor{};
    bool marker{};

    ~SidechainDsp() { portable_dsp_c_compressor_destroy(compressor); }

    bool prepare(unsigned rate, size_t frames, size_t width) {
        channels = width;
        detector.resize(frames);
        constexpr portable_dsp_c_compressor_settings settings{0, 2, 0, 0, 0, 0};
        return portable_dsp_c_compressor_create(rate, frames, width, &settings, &compressor) == PORTABLE_DSP_C_OK;
    }

    static bool above_threshold(size_t frame) {
        const size_t position = frame % 127;
        return position >= 37 && position < 91;
    }

    static float program(size_t channel) { return channel % 2 == 0 ? .5f : -.25f; }

    float source(size_t frame, size_t channel) const {
        return marker ? .25f * marker_source(frame, channel) : program(channel);
    }

    bool detector_active(size_t frame) const {
        if (marker) return frame >= marker_preroll_frames && above_threshold(frame - marker_preroll_frames);
        return above_threshold(frame);
    }

    bool process(float* samples, size_t frames) {
        if (frames > detector.size()) return false;
        for (size_t frame = 0; frame < frames; ++frame) {
            detector[frame] = detector_active(cursor + frame) ? 4.f : 1.f;
            for (size_t channel = 0; channel < channels; ++channel)
                samples[frame * channels + channel] = source(cursor + frame, channel);
        }
        return portable_dsp_c_compressor_process_sidechain(compressor, samples, frames, frames * channels,
                   detector.data(), detector_channels, frames) == PORTABLE_DSP_C_OK;
    }

    bool check(const float* samples, size_t frames) {
        for (size_t frame = 0; frame < frames; ++frame) {
            const bool active = detector_active(cursor + frame);
            const float gain = active ? .5f : 1.f;
            if (detector[frame] != (active ? 4.f : 1.f)) return false;
            for (size_t channel = 0; channel < channels; ++channel)
                if (samples[frame * channels + channel] != source(cursor + frame, channel) * gain) return false;
        }
        cursor += frames;
        return true;
    }
};

template<class Processor>
bool self_test() {
    Processor dsp;
    std::array<float, 74> samples{};
    if (!dsp.prepare(48000, 37, 2)) return false;
    for (size_t frames : {size_t{2}, size_t{37}, size_t{13}, size_t{37}, size_t{31}, size_t{17}}) {
        if (!dsp.process(samples.data(), frames) || !dsp.check(samples.data(), frames)) return false;
    }
    return true;
}

bool float_mix(const WAVEFORMATEX& format) {
    constexpr GUID float_subtype{WAVE_FORMAT_IEEE_FLOAT, 0, 0x0010, {0x80, 0, 0, 0xAA, 0, 0x38, 0x9B, 0x71}};
    if (format.wBitsPerSample != 32 || format.nChannels == 0 || format.nChannels > 32 ||
        format.nBlockAlign != format.nChannels * sizeof(float)) return false;
    if (format.wFormatTag == WAVE_FORMAT_IEEE_FLOAT) return true;
    return format.wFormatTag == WAVE_FORMAT_EXTENSIBLE &&
        format.cbSize >= sizeof(WAVEFORMATEXTENSIBLE) - sizeof(WAVEFORMATEX) &&
        reinterpret_cast<const WAVEFORMATEXTENSIBLE&>(format).SubFormat == float_subtype;
}

template<class Processor>
constexpr bool is_clap_processor =
#if defined(PORTABLE_DSP_WASAPI_CLAP)
    std::is_same_v<Processor, ClapDsp<false>> || std::is_same_v<Processor, ClapDsp<true>> ||
    std::is_same_v<Processor, ClapDsp<false, true>>;
#else
    false;
#endif

template<class Processor>
Processor make_processor(const wchar_t* clap_module) {
    if constexpr (is_clap_processor<Processor>) return Processor(clap_module);
    else return Processor{};
}

template<class Processor>
int probe(unsigned measured_blocks, bool observe_heap, const wchar_t* io_control, bool trace_windows, bool observe_device_clock,
          DWORD requested_rate, const wchar_t* marker_path = nullptr, bool marker_control = false,
          const wchar_t* clap_module = nullptr, const SavedGraphPcm* saved_pcm = nullptr) {
    auto dsp = make_processor<Processor>(clap_module);
    if constexpr (is_clap_processor<Processor> || std::is_same_v<Processor, SavedReferenceDsp>) dsp.saved_pcm = saved_pcm;
    HeapObservation heap;
    IoObservation io;
    std::vector<ClockWindow> windows(trace_windows ? measured_blocks : 0);
    std::vector<RenderWindow> render_windows(trace_windows ? measured_blocks : 0);
    struct DeviceClockSample { UINT64 frame{}, qpc_100ns{}; HRESULT result{}; };
    std::vector<DeviceClockSample> device_samples(observe_device_clock ? measured_blocks : 0);
    ClockWindow io_window{}, wait_window{};
    const auto calibrate_heap = [&]() {
        if constexpr (is_clap_processor<Processor>) {
            return dsp.load() && heap.install([&]() { return dsp.calibrate_heap(); });
        } else {
            return heap.install([]() {
                portable_dsp_c_delay* delay{};
                const auto status = portable_dsp_c_delay_create(48000, 4, 2, 1, &delay);
                portable_dsp_c_delay_destroy(delay);
                return status == PORTABLE_DSP_C_OK;
            });
        }
    };
    if (observe_heap && !calibrate_heap()) {
        std::fputs("Heap observation requires a shared dynamic debug CRT and an observed DLL allocation and free.\n", stderr);
        return 1;
    }
    if (io_control && ((trace_windows && !QueryPerformanceCounter(&io_window.start))
                       || !io.calibrate(io_control)
                       || (trace_windows && !QueryPerformanceCounter(&io_window.end)))) {
        std::fputs("The I/O observation did not detect the synchronous calibration read.\n", stderr);
        return 1;
    }
    if (trace_windows) {
        if (!QueryPerformanceCounter(&wait_window.start)) return 1;
        Sleep(20);
        if (!QueryPerformanceCounter(&wait_window.end)) return 1;
    }
    Apartment apartment;
    if (FAILED(apartment.result)) return fail("COM initialization", apartment.result);
    Event ready;
    if (!ready.handle) return fail("Create render event", HRESULT_FROM_WIN32(GetLastError()));
    ComPtr<IMMDeviceEnumerator> devices;
    HRESULT result = CoCreateInstance(__uuidof(MMDeviceEnumerator), nullptr, CLSCTX_INPROC_SERVER,
                                      IID_PPV_ARGS(devices.GetAddressOf()));
    if (FAILED(result)) return fail("Endpoint enumeration", result);
    ComPtr<IMMDevice> endpoint;
    result = devices->GetDefaultAudioEndpoint(eRender, eConsole, endpoint.GetAddressOf());
    if (result == HRESULT_FROM_WIN32(ERROR_NOT_FOUND)) {
        std::puts("{\"status\":\"not-run\",\"reason\":\"no-default-render-endpoint\"}");
        return 77;
    }
    if (FAILED(result)) return fail("Find render endpoint", result);
    ComPtr<IAudioClient> audio;
    result = endpoint->Activate(__uuidof(IAudioClient), CLSCTX_INPROC_SERVER, nullptr,
                                reinterpret_cast<void**>(audio.GetAddressOf()));
    if (FAILED(result)) return fail("Activate audio client", result);
    WAVEFORMATEX* mix{};
    result = audio->GetMixFormat(&mix);
    if (FAILED(result)) return fail("Read endpoint mix format", result);
    const std::unique_ptr<WAVEFORMATEX, decltype(&CoTaskMemFree)> format(mix, CoTaskMemFree);
    if (!format || !float_mix(*format)) {
        std::puts("{\"status\":\"not-run\",\"reason\":\"unsupported-endpoint-mix-format\"}");
        return 77;
    }
    const DWORD mix_rate = format->nSamplesPerSec;
    const bool convert_rate = requested_rate != 0 && requested_rate != mix_rate;
    if (convert_rate) {
        format->nSamplesPerSec = requested_rate;
        format->nAvgBytesPerSec = requested_rate * format->nBlockAlign;
    }
    DWORD stream_flags = AUDCLNT_STREAMFLAGS_EVENTCALLBACK;
    if (convert_rate) stream_flags |= AUDCLNT_STREAMFLAGS_AUTOCONVERTPCM;
    result = audio->Initialize(AUDCLNT_SHAREMODE_SHARED, stream_flags, 0, 0, format.get(), nullptr);
    if (FAILED(result)) return fail("Initialize shared render stream", result);
    if (FAILED(result = audio->SetEventHandle(ready.handle))) return fail("Set render event", result);
    UINT32 capacity{};
    if (FAILED(result = audio->GetBufferSize(&capacity))) return fail("Read endpoint buffer size", result);
    REFERENCE_TIME latency{}, period{};
    if (FAILED(result = audio->GetStreamLatency(&latency)) ||
        FAILED(result = audio->GetDevicePeriod(&period, nullptr))) return fail("Read endpoint timing", result);
    ComPtr<IAudioRenderClient> render;
    ComPtr<IAudioClock> clock;
    if (FAILED(result = audio->GetService(IID_PPV_ARGS(render.GetAddressOf()))) ||
        FAILED(result = audio->GetService(IID_PPV_ARGS(clock.GetAddressOf())))) return fail("Get WASAPI service", result);
    ComPtr<IAudioClock2> device_clock;
    if (observe_device_clock && FAILED(result = clock.As(&device_clock)))
        return fail("Get WASAPI hardware position interface", result);
    UINT64 clock_origin{}, clock_end{}, clock_frequency{};
    if (FAILED(result = clock->GetFrequency(&clock_frequency)) ||
        FAILED(result = clock->GetPosition(&clock_origin, nullptr))) return fail("Read audio clock before start", result);
    ProcessLoopback loopback;
    if (marker_path) {
        const auto marker_client_rate = format->nSamplesPerSec;
        if ((marker_client_rate != 44100 && marker_client_rate != marker_rate) || format->nChannels != 2 ||
            (marker_control && (marker_client_rate != marker_rate || mix_rate != marker_rate)) ||
            std::filesystem::exists(marker_path)) {
            std::fputs("Use a stereo 44.1 or 48 kHz marker stream and a new file. The stall control requires a 48 kHz mix and client.\n", stderr);
            return 2;
        }
        if constexpr (std::is_same_v<Processor, Dsp> || std::is_same_v<Processor, SidechainDsp>) dsp.marker = true;
        loopback.observe_packet_clock = observe_device_clock;
        if (FAILED(result = loopback.start(GetCurrentProcessId(), marker_client_rate)))
            return fail("Start dedicated process loopback", result);
    }
    LARGE_INTEGER frequency{};
    if (capacity == 0 || !QueryPerformanceFrequency(&frequency) ||
        !dsp.prepare(format->nSamplesPerSec, capacity, format->nChannels)) return 1;
    if (saved_pcm && !saved_pcm->await_start())
        return fail("Wait for saved graph playback start", HRESULT_FROM_WIN32(ERROR_TIMEOUT));
    BYTE* buffer{};
    if (FAILED(result = render->GetBuffer(capacity, &buffer)) ||
        FAILED(result = render->ReleaseBuffer(capacity, AUDCLNT_BUFFERFLAGS_SILENT)) ||
        FAILED(result = audio->Start())) return fail("Prime and start endpoint", result);
    RunningStream stream{audio.Get()};

    unsigned blocks = 0, empty_padding = 0, over_period = 0;
    UINT32 min_frames = capacity, max_frames = 0;
    double maximum_us = 0, max_event_gap_us = 0;
    LARGE_INTEGER previous_wake{};
    ClockWindow control_window{};
    size_t control_source_frame{};
    for (unsigned wakes = 0; blocks < measured_blocks && wakes < measured_blocks * 2; ++wakes) {
        if (WaitForSingleObject(ready.handle, 2000) != WAIT_OBJECT_0) {
            std::fputs("No render event within the wait interval.\n", stderr);
            return 1;
        }
        LARGE_INTEGER wake{};
        if (!QueryPerformanceCounter(&wake)) return 1;
        if (previous_wake.QuadPart != 0)
            max_event_gap_us = std::max(max_event_gap_us, (wake.QuadPart - previous_wake.QuadPart) * 1e6 / frequency.QuadPart);
        previous_wake = wake;
        if (device_clock) {
            auto& sample = device_samples[blocks];
            sample.result = device_clock->GetDevicePosition(&sample.frame, &sample.qpc_100ns);
            if (sample.result != S_OK) sample.frame = sample.qpc_100ns = 0;
        }
        LARGE_INTEGER padding_start{};
        if (trace_windows && !QueryPerformanceCounter(&padding_start)) return 1;
        UINT32 padding{};
        if (FAILED(result = audio->GetCurrentPadding(&padding))) return fail("Read render padding", result);
        if (marker_control && blocks + 1 == marker_control_block && padding < capacity && !control_window.start.QuadPart) {
            control_source_frame = dsp.cursor;
            if (!QueryPerformanceCounter(&control_window.start)) return 1;
            const auto until = GetTickCount64() + marker_control_sleep_ms;
            do {
                Sleep(1);
                if (FAILED(result = loopback.drain())) return fail("Read loopback during the marker control", result);
            } while (GetTickCount64() < until);
            if (!QueryPerformanceCounter(&control_window.end)) return 1;
            if (FAILED(result = audio->GetCurrentPadding(&padding))) return fail("Read padding after the marker control", result);
        }
        if (padding > capacity) return 1;
        const UINT32 frames = capacity - padding;
        if (!frames) continue;
        min_frames = std::min(min_frames, frames);
        max_frames = std::max(max_frames, frames);
        if (FAILED(result = render->GetBuffer(frames, &buffer))) return fail("Acquire render buffer", result);
        auto* samples = reinterpret_cast<float*>(buffer);
        if constexpr (is_clap_processor<Processor>) dsp.stage(frames);
        LARGE_INTEGER begin{}, end{};
        const bool have_start = io.begin() && QueryPerformanceCounter(&begin);
        heap.begin();
        const bool processed = have_start && [&]() {
            if constexpr (is_clap_processor<Processor>) return dsp.callback();
            else return dsp.process(samples, frames);
        }();
        heap.end();
        const bool valid = processed && QueryPerformanceCounter(&end) && io.end(io.processing);
        if constexpr (is_clap_processor<Processor>) dsp.copy_output(samples, frames);
        const bool matches = valid && dsp.check(samples, frames);
        const DWORD flags = marker_path || saved_pcm ? 0 : AUDCLNT_BUFFERFLAGS_SILENT;
        if (FAILED(result = render->ReleaseBuffer(frames, flags)))
            return fail("Submit render buffer", result);
        LARGE_INTEGER released{};
        if (trace_windows && !QueryPerformanceCounter(&released)) return 1;
        if (!matches) {
            std::fputs("Prepared PCM differs from the reference sequence, or processing failed.\n", stderr);
            return 1;
        }
        if (trace_windows) {
            windows[blocks] = {begin, end};
            render_windows[blocks] = {wake, padding_start, released, padding};
        }
        const double elapsed = (end.QuadPart - begin.QuadPart) * 1e6 / frequency.QuadPart;
        maximum_us = std::max(maximum_us, elapsed);
        over_period += elapsed > frames * 1e6 / format->nSamplesPerSec;
        empty_padding += padding == 0;
        ++blocks;
        if (FAILED(result = loopback.drain())) return fail("Read process loopback", result);
    }
    if (FAILED(result = clock->GetPosition(&clock_end, nullptr))) return fail("Read audio clock after rendering", result);
    if (FAILED(result = audio->Stop())) return fail("Stop render stream", result);
    stream.audio = nullptr;
    if (blocks != measured_blocks || clock_end <= clock_origin || clock_frequency == 0) return 1;
    if (saved_pcm && dsp.cursor < saved_pcm->expected.size() / format->nChannels)
        return fail("Render full saved graph reference", HRESULT_FROM_WIN32(ERROR_NO_DATA));
    if (marker_path) {
        if (FAILED(result = loopback.drain())) return fail("Drain process loopback", result);
        if (dsp.cursor < marker_preroll_frames + marker_frames + 2 || loopback.frames < marker_frames ||
            (marker_control && !control_window.end.QuadPart)) return 1;
        if (FAILED(result = loopback.save(marker_path))) return fail("Save marker sample file", result);
    }
    std::printf("{\"status\":\"observed\",\"fixture\":\"%s\",\"detectorChannels\":%u,"
                "\"abiVersion\":%u,\"sampleRateHz\":%lu,\"channels\":%u,"
                "\"endpointMixRateHz\":%lu,\"sharedModeRateConversion\":%s,"
                "\"minBlockFrames\":%u,\"maxBlockFrames\":%u,"
                "\"endpointBufferFrames\":%u,\"devicePeriod100ns\":%lld,\"streamLatency100ns\":%lld,"
                "\"renderBlocks\":%u,\"submittedFrames\":%zu,"
                "\"audioClockAdvance\":%llu,\"audioClockFrequency\":%llu,"
                "\"zeroPaddingObservations\":%u,\"processingOverBlockDuration\":%u,"
                "\"maxProcessingUs\":%.3f,\"maxEventGapUs\":%.3f,"
                "\"silentSubmission\":%s,\"preparedPcmMatched\":true",
                Processor::fixture, Processor::detector_channels, portable_dsp_c_abi_version(),
                format->nSamplesPerSec, static_cast<unsigned>(format->nChannels),
                mix_rate, convert_rate ? "true" : "false", min_frames, max_frames,
                capacity, static_cast<long long>(period), static_cast<long long>(latency),
                blocks, dsp.cursor, static_cast<unsigned long long>(clock_end - clock_origin),
                static_cast<unsigned long long>(clock_frequency), empty_padding, over_period, maximum_us, max_event_gap_us,
                marker_path || saved_pcm ? "false" : "true");
    if (saved_pcm) std::printf(",\"savedGraphFrames\":%zu", saved_pcm->expected.size() / format->nChannels);
#if defined(PORTABLE_DSP_WASAPI_CLAP)
    if constexpr (is_clap_processor<Processor>) {
        const auto version = dsp.version();
        std::printf(",\"callbackScope\":\"clap-process\",\"pluginId\":\"%s\",\"clapVersion\":[%u,%u,%u]",
                    Processor::plugin_id, version.major, version.minor, version.revision);
        if constexpr (Processor::detector_channels)
            std::printf(",\"keyedFrames\":%zu", dsp.keyed_frames);
        if constexpr (Processor::selects_source)
            std::printf(",\"selectorBlocks\":{\"main\":%zu,\"alternate\":%zu,\"deferredEvents\":%zu,\"immediateEvents\":%zu}",
                        dsp.selector_blocks - dsp.alternate_blocks, dsp.alternate_blocks,
                        dsp.deferred_events, dsp.immediate_events);
    }
#endif
    if (marker_path) {
        std::printf(",\"processLoopback\":{\"sampleRateHz\":%lu,\"frames\":%zu,\"packets\":%u,\"discontinuitiesAfterFirst\":%u,"
                    "\"timestampErrors\":%u,\"markerFrames\":%zu,\"prerollFrames\":%zu",
                    format->nSamplesPerSec, loopback.frames, loopback.packets, loopback.discontinuities, loopback.timestamp_errors,
                    marker_frames, marker_preroll_frames);
        if (observe_device_clock) {
            std::fputs(",\"packetPositions\":[", stdout);
            const char* separator = "";
            for (const auto& packet : loopback.packet_positions) {
                std::printf("%s[%zu,%u,%lu,%llu]", separator, packet.copied_frame, packet.count, packet.flags,
                            static_cast<unsigned long long>(packet.qpc_100ns));
                separator = ",";
            }
            std::putchar(']');
        }
        std::putchar('}');
    }
    if (marker_control) {
        std::printf(",\"markerControl\":{\"block\":%u,\"sourceFrameBeforeBlock\":%zu,\"sleepMs\":%lu,\"qpc\":",
                    marker_control_block, control_source_frame, marker_control_sleep_ms);
        print_window(control_window);
        std::putchar('}');
    }
    if (heap.enabled) {
        std::printf(",\"heapObservation\":{\"scope\":\"dsp-process-thread\",\"method\":\"msvc-debug-crt-hook\","
                    "\"blocks\":%u,\"allocations\":%zu,\"frees\":%zu,"
                    "\"controlAllocations\":%zu,\"controlFrees\":%zu}",
                    blocks, heap.processing.allocations, heap.processing.frees, heap.control.allocations, heap.control.frees);
    }
    if (io.enabled) {
        std::printf(",\"ioObservation\":{\"scope\":\"process-during-dsp-windows\","
                    "\"method\":\"windows-process-io-counters\",\"blocks\":%u,"
                    "\"readOperations\":%llu,\"writeOperations\":%llu,\"otherOperations\":%llu,"
                    "\"controlReadOperations\":%llu}",
                    blocks, io.processing[0], io.processing[1], io.processing[2], io.control[0]);
    }
    if (trace_windows) {
        std::printf(",\"traceWindows\":{\"clock\":\"windows-qpc\",\"frequencyHz\":%lld,"
                    "\"processId\":%lu,\"threadId\":%lu,\"waitControl\":",
                    static_cast<long long>(frequency.QuadPart), GetCurrentProcessId(), GetCurrentThreadId());
        print_window(wait_window);
        if (io_control) {
            std::fputs(",\"ioControl\":", stdout);
            print_window(io_window);
        }
        std::fputs(",\"dsp\":[", stdout);
        bool first = true;
        for (const auto& window : windows) {
            if (!first) std::putchar(',');
            print_window(window);
            first = false;
        }
        std::fputs("],\"render\":[", stdout);
        first = true;
        for (const auto& window : render_windows) {
            if (!first) std::putchar(',');
            std::printf("[%lld,%lld,%lld,%u]", static_cast<long long>(window.wake.QuadPart),
                        static_cast<long long>(window.padding_start.QuadPart),
                        static_cast<long long>(window.released.QuadPart), window.padding);
            first = false;
        }
        std::putchar(']');
        if (observe_device_clock) {
            std::fputs(",\"deviceClock\":[", stdout);
            first = true;
            for (const auto& sample : device_samples) {
                if (!first) std::putchar(',');
                std::printf("[%llu,%llu,%ld]", static_cast<unsigned long long>(sample.frame),
                            static_cast<unsigned long long>(sample.qpc_100ns), static_cast<long>(sample.result));
                first = false;
            }
            std::putchar(']');
        }
        std::putchar('}');
    }
    std::puts("}");
    return 0;
}
} // namespace

int wmain(int argc, wchar_t** argv) {
    if (portable_dsp_c_abi_version() != PORTABLE_DSP_C_ABI_VERSION) return 1;
    if (argc > 1 && std::wcscmp(argv[1], L"--capture-isolated-endpoint") == 0) {
        CaptureOptions options;
        options.endpoint_only = options.packet_clock = options.event_wait = options.announce_ready = true;
        int option = 4;
        if (option < argc && std::wcscmp(argv[option], L"44100") == 0) { options.sample_rate = 44100; ++option; }
        else if (option < argc && std::wcscmp(argv[option], L"48000") == 0) ++option;
        if (option + 2 == argc && std::wcscmp(argv[option], L"--duration-ms") == 0) {
            wchar_t* end{};
            const auto value = std::wcstoul(argv[option + 1], &end, 10);
            if (!*end && *argv[option + 1] >= L'0' && *argv[option + 1] <= L'9' && value >= 100 && value <= 7500) {
                options.duration_ms = value;
                option += 2;
            }
        }
        if (argc < 4 || option != argc) {
            std::fputs("Use --capture-isolated-endpoint PID DESTINATION [44100|48000] [--duration-ms 100..7500]\n", stderr);
            return 2;
        }
        return capture_process(argv[2], argv[3], options);
    }
    if (argc > 1 && std::wcscmp(argv[1], L"--capture-process") == 0) {
        CaptureOptions options;
        int option = 4;
        if (option < argc && std::wcscmp(argv[option], L"44100") == 0) { options.sample_rate = 44100; ++option; }
        else if (option < argc && std::wcscmp(argv[option], L"48000") == 0) { ++option; }
        else if (option < argc && std::wcscmp(argv[option], L"96000") == 0) { options.sample_rate = 96000; ++option; }
        for (; option < argc; ++option) {
            if (!options.packet_clock && std::wcscmp(argv[option], L"--packet-clock") == 0) options.packet_clock = true;
            else if (!options.event_wait && std::wcscmp(argv[option], L"--event-wait") == 0) options.event_wait = true;
            else if (!options.announce_ready && std::wcscmp(argv[option], L"--announce-ready") == 0) options.announce_ready = true;
            else if (!options.duration_ms && option + 1 < argc &&
                     std::wcscmp(argv[option], L"--duration-ms") == 0) {
                wchar_t* end{};
                const auto* argument = argv[++option];
                const auto value = std::wcstoul(argument, &end, 10);
                if (*argument < L'0' || *argument > L'9' || *end || value < 100 || value > 7500) break;
                options.duration_ms = value;
            }
            else if (!options.endpoint_path && option + 1 < argc &&
                     std::wcscmp(argv[option], L"--isolated-endpoint-output") == 0) options.endpoint_path = argv[++option];
            else if (!options.pause_ms && option + 2 < argc && std::wcscmp(argv[option], L"--pause-drain") == 0) {
                wchar_t* frame_end{};
                wchar_t* ms_end{};
                const auto frame = std::wcstoull(argv[option + 1], &frame_end, 10);
                const auto ms = std::wcstoull(argv[option + 2], &ms_end, 10);
                if (!frame || frame >= options.sample_rate * 10 || *frame_end || !ms || ms > 500 || *ms_end) break;
                options.pause_frame = static_cast<unsigned>(frame);
                options.pause_ms = static_cast<DWORD>(ms);
                option += 2;
            }
            else break;
        }
        if (argc < 4 || option != argc || (!options.packet_clock && (options.announce_ready || options.pause_ms)) ||
                (options.endpoint_path && (!options.packet_clock || !options.event_wait || options.pause_ms))) {
            std::fputs("Use --capture-process PID DESTINATION [44100|48000|96000] [--packet-clock] [--event-wait] [--duration-ms 100..7500]\n"
                       "With --packet-clock: [--announce-ready] [--pause-drain FRAME MILLISECONDS] [--isolated-endpoint-output PATH].\n", stderr);
            return 2;
        }
        return capture_process(argv[2], argv[3], options);
    }
    const bool sidechain = argc > 1 && std::wcscmp(argv[1], L"--sidechain") == 0;
    const bool planar_chain = argc > 1 && std::wcscmp(argv[1], L"--planar-chain") == 0;
    int option = sidechain || planar_chain ? 2 : 1;
    std::filesystem::path clap_module;
#if defined(PORTABLE_DSP_WASAPI_CLAP)
    const bool clap_sidechain = argc > 2 && std::wcscmp(argv[1], L"--clap-sidechain") == 0;
    const bool clap_selector = argc > 2 && std::wcscmp(argv[1], L"--clap-source-selector") == 0;
    if (argc > 2 && (std::wcscmp(argv[1], L"--clap-graph") == 0 || clap_sidechain || clap_selector)) {
        std::error_code error;
        clap_module = std::filesystem::absolute(argv[2], error);
        if (error || !std::filesystem::is_regular_file(clap_module, error) || error) return 2;
        option = 3;
    }
#else
    constexpr bool clap_sidechain = false;
    constexpr bool clap_selector = false;
#endif
    const wchar_t* checked_library = nullptr;
    if (argc > option + 1 && std::wcscmp(argv[option], L"--expect-library") == 0) {
        const auto library = matched_library(argv[option + 1]);
        if (!library) {
            std::fputs("The loaded Portable DSP library differs from the requested file.\n", stderr);
            return 1;
        }
        const bool uses_compressor = sidechain || clap_sidechain;
        const bool supported = uses_compressor ? has_capabilities(library, std::array{"compressor-sidechain"})
            : planar_chain ? has_capabilities(library, std::array{"gain-ramp-planar", "low-pass-planar", "delay-planar"})
                           : has_capabilities(library, std::array{"gain-ramp", "biquad", "delay"});
        if (!supported) {
            std::fputs("The loaded Portable DSP library lacks the required processor capabilities.\n", stderr);
            return 1;
        }
        checked_library = argv[option + 1];
        option += 2;
    }
    const bool observe_heap = argc > option && std::wcscmp(argv[option], L"--observe-heap") == 0;
    if (observe_heap) {
        if (!checked_library && clap_module.empty()) {
            std::fputs("--observe-heap requires --expect-library or a CLAP fixture.\n", stderr);
            return 2;
        }
        ++option;
    }
    const bool observe_io = argc > option && std::wcscmp(argv[option], L"--observe-io") == 0;
    if (observe_io) {
        if (!checked_library && clap_module.empty()) {
            std::fputs("--observe-io requires --expect-library or a CLAP fixture.\n", stderr);
            return 2;
        }
        ++option;
    }
    const auto* io_control = observe_io ? (clap_module.empty() ? checked_library : clap_module.c_str()) : nullptr;
    const bool trace_windows = argc > option && std::wcscmp(argv[option], L"--trace-windows") == 0;
    if (trace_windows) {
        if (!checked_library && clap_module.empty()) {
            std::fputs("--trace-windows requires --expect-library or a CLAP fixture.\n", stderr);
            return 2;
        }
        ++option;
    }
    const bool observe_device_clock = argc > option && std::wcscmp(argv[option], L"--observe-device-clock") == 0;
    if (observe_device_clock) {
        if (!trace_windows) {
            std::fputs("--observe-device-clock requires --trace-windows.\n", stderr);
            return 2;
        }
        ++option;
    }
    DWORD requested_rate = 0;
    SavedGraphPcm saved_pcm;
    bool play_saved_reference = false;
    const wchar_t* marker_path = nullptr;
    bool marker_control = false;
    if (argc > option + 1 && std::wcscmp(argv[option], L"--loopback-marker") == 0) {
        if (planar_chain || !clap_module.empty() || !checked_library || observe_heap || observe_io) return 2;
        marker_path = argv[option + 1];
        option += 2;
        if (argc > option && std::wcscmp(argv[option], L"--marker-stall-control") == 0) {
            if (!trace_windows) return 2;
            marker_control = true;
            ++option;
        }
    }
    if (argc > option + 1 && std::wcscmp(argv[option], L"--sample-rate") == 0) {
        constexpr std::array rates{44100UL, 48000UL, 96000UL};
        for (const auto rate : rates)
            if (std::to_wstring(rate) == argv[option + 1]) requested_rate = rate;
        if (!requested_rate) {
            std::fputs("Use --sample-rate 44100, 48000 or 96000.\n", stderr);
            return 2;
        }
        option += 2;
    }
    if (argc > option + 3 && std::wcscmp(argv[option], L"--saved-graph-pcm") == 0) {
        if (clap_module.empty() || clap_sidechain || clap_selector || !requested_rate || observe_heap || observe_io) return 2;
        saved_pcm.input_path = argv[option + 1];
        saved_pcm.expected_path = argv[option + 2];
        saved_pcm.start_path = argv[option + 3];
        if (!saved_pcm.load(requested_rate)) {
            std::fputs("Expected bounded stereo Float32 input and reference PCM of equal length.\n", stderr);
            return 2;
        }
        option += 4;
    }
    if (argc > option + 2 && std::wcscmp(argv[option], L"--play-reference-pcm") == 0) {
        if (!clap_module.empty() || sidechain || planar_chain || !requested_rate || marker_path || observe_heap || observe_io) return 2;
        play_saved_reference = true;
        saved_pcm.start_path = argv[option + 2];
        if (!SavedGraphPcm::read(argv[option + 1], saved_pcm.expected, requested_rate)) {
            std::fputs("Expected bounded stereo Float32 reference PCM.\n", stderr);
            return 2;
        }
        option += 3;
    }
    const auto run = [&](unsigned blocks) {
        if (play_saved_reference)
            return probe<SavedReferenceDsp>(blocks, false, nullptr, trace_windows, observe_device_clock, requested_rate,
                                           nullptr, false, nullptr, &saved_pcm);
#if defined(PORTABLE_DSP_WASAPI_CLAP)
        if (clap_selector)
            return probe<ClapDsp<false, true>>(blocks, observe_heap, io_control, trace_windows, observe_device_clock,
                                              requested_rate, nullptr, false, clap_module.c_str());
        if (clap_sidechain)
            return probe<ClapDsp<true>>(blocks, observe_heap, io_control, trace_windows, observe_device_clock, requested_rate,
                                       nullptr, false, clap_module.c_str());
        if (!clap_module.empty())
            return probe<ClapDsp<false>>(blocks, observe_heap, io_control, trace_windows, observe_device_clock, requested_rate,
                                       nullptr, false, clap_module.c_str(), saved_pcm.input_path ? &saved_pcm : nullptr);
#endif
        if (planar_chain)
            return probe<PlanarChainDsp>(blocks, observe_heap, io_control, trace_windows, observe_device_clock, requested_rate);
        return sidechain ? probe<SidechainDsp>(blocks, observe_heap, io_control, trace_windows, observe_device_clock,
                                              requested_rate, marker_path, marker_control)
                         : probe<Dsp>(blocks, observe_heap, io_control, trace_windows, observe_device_clock,
                                      requested_rate, marker_path, marker_control);
    };
    if (argc == option) return run(default_blocks);
    if (argc == option + 2 && std::wcscmp(argv[option], L"--blocks") == 0) {
        unsigned blocks = 0;
        const auto* digits = argv[option + 1];
        for (; *digits >= L'0' && *digits <= L'9' && blocks <= 6000; ++digits)
            blocks = blocks * 10 + static_cast<unsigned>(*digits - L'0');
        if (*digits == L'\0' && blocks > (marker_control ? marker_control_block : 0) &&
            blocks <= (marker_path ? 600u : 6000u))
            return run(blocks);
    }
    if (observe_heap || observe_io || trace_windows || requested_rate || marker_path || argc != option + 1 ||
        std::wcscmp(argv[option], L"--self-test") != 0) {
        std::fputs("Use [--sidechain | --planar-chain] [--expect-library DLL] [--observe-heap] [--observe-io] "
                   "[--trace-windows [--observe-device-clock]] [--self-test | [--loopback-marker FILE [--marker-stall-control]] "
                   "[--sample-rate HZ] [--play-reference-pcm PCM START_FILE] [--blocks COUNT]].\n", stderr);
#if defined(PORTABLE_DSP_WASAPI_CLAP)
        std::fputs("Use --clap-graph MODULE, --clap-sidechain MODULE or --clap-source-selector MODULE "
                   "[--observe-heap] [--observe-io] [--trace-windows [--observe-device-clock]] "
                   "[--self-test | [--sample-rate HZ] [--saved-graph-pcm INPUT EXPECTED START_FILE] [--blocks COUNT]].\n", stderr);
#endif
        return 2;
    }
#if defined(PORTABLE_DSP_WASAPI_CLAP)
    if (!clap_module.empty()) {
        const auto check = [](auto& dsp) {
            std::array<float, 514> samples{};
            if (!dsp.prepare(48000, 257, 2)) return false;
            for (unsigned i = 0; i < 128; ++i) {
                const size_t frames = i % 2 ? 13 : 257;
                dsp.stage(frames);
                if (!dsp.callback()) return false;
                dsp.copy_output(samples.data(), frames);
                if (!dsp.check(samples.data(), frames)) return false;
            }
            return dsp.detector_channels == 0 || dsp.keyed_frames > 0;
        };
        if (clap_sidechain) {
            ClapDsp<true> dsp(clap_module.c_str());
            return check(dsp) ? 0 : 1;
        }
        if (clap_selector) {
            ClapDsp<false, true> dsp(clap_module.c_str());
            return check(dsp) && dsp.alternate_blocks == 32 && dsp.deferred_events == 32
                && dsp.immediate_events == 32 ? 0 : 1;
        }
        ClapDsp<false> dsp(clap_module.c_str());
        return check(dsp) ? 0 : 1;
    }
#endif
    if (planar_chain) return self_test<PlanarChainDsp>() ? 0 : 1;
    return (sidechain ? self_test<SidechainDsp>() : self_test<Dsp>()) ? 0 : 1;
}
