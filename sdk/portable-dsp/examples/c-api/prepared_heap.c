/* SPDX-License-Identifier: MIT */
#include <portable_dsp/c_api.h>

#include "prepared_chain_check.h"

#if !defined(_DEBUG) || !defined(_DLL)
#error Build this test and the installed DLL with the dynamic MSVC debug CRT.
#endif

#include <crtdbg.h>
#include <process.h>
#include <stdio.h>
#include <string.h>
#include <windows.h>
#include <wct.h>

static __declspec(thread) int observing;
static __declspec(thread) size_t allocations;
static __declspec(thread) size_t releases;

static int __cdecl observe(int operation, void* pointer, size_t size, int block,
                           long request, const unsigned char* file, int line) {
    (void)pointer;
    (void)size;
    (void)block;
    (void)request;
    (void)file;
    (void)line;
    if (observing) {
        if (operation == _HOOK_ALLOC || operation == _HOOK_REALLOC) ++allocations;
        if (operation == _HOOK_FREE) ++releases;
    }
    return 1;
}

static void begin_observation(void) {
    allocations = releases = 0;
    observing = 1;
}

static int check_block(const char* label, int32_t status) {
    observing = 0;
    if (status == PORTABLE_DSP_C_OK && allocations == 0 && releases == 0) return 1;
    fprintf(stderr, "%s: status=%d, CRT allocations/reallocations=%zu, CRT frees=%zu\n",
            label, (int)status, allocations, releases);
    return 0;
}

static int read_io_counters(IO_COUNTERS* counters) {
    if (GetProcessIoCounters(GetCurrentProcess(), counters)) return 1;
    fputs("Could not read process I/O counters.\n", stderr);
    return 0;
}

static size_t measured_planar_blocks;

static int observe_prepared_chain_block(portable_dsp_c_gain_smoother* gain, portable_dsp_c_low_pass* filter,
                                        portable_dsp_c_delay* delay, float* const* output, size_t frames,
                                        const portable_dsp_c_gain_event* events, size_t event_count) {
    IO_COUNTERS before, after;
    if (!read_io_counters(&before)) return 0;
    begin_observation();
    const int32_t status = process_prepared_chain(gain, filter, delay, output, frames, events, event_count);
    observing = 0;
    if (!read_io_counters(&after) || !check_block("planar C ABI chain", status)) return 0;
    if (before.ReadOperationCount != after.ReadOperationCount || before.WriteOperationCount != after.WriteOperationCount ||
        before.OtherOperationCount != after.OtherOperationCount) {
        fputs("The planar C ABI chain changed process I/O counters.\n", stderr);
        return 0;
    }
    ++measured_planar_blocks;
    return 1;
}

static int calibrate_io(void) {
    wchar_t path[MAX_PATH];
    const DWORD length = GetModuleFileNameW(NULL, path, MAX_PATH);
    if (length == 0 || length == MAX_PATH) return 0;
    HANDLE executable = CreateFileW(path, GENERIC_READ, FILE_SHARE_READ, NULL, OPEN_EXISTING, 0, NULL);
    if (executable == INVALID_HANDLE_VALUE) return 0;

    IO_COUNTERS before, after;
    unsigned char byte;
    DWORD bytes_read;
    const int observed = read_io_counters(&before) && ReadFile(executable, &byte, 1, &bytes_read, NULL) &&
                         bytes_read == 1 && read_io_counters(&after) &&
                         after.ReadOperationCount > before.ReadOperationCount;
    CloseHandle(executable);
    return observed;
}

enum { serial_frames = 17, serial_channels = 2, serial_delay = 3, ramp_start = 3, ramp_frames = 5 };

typedef struct serial_chain {
    portable_dsp_c_biquad* filter;
    portable_dsp_c_delay* delay;
    portable_dsp_c_gain_smoother* gain;
} serial_chain;

static int prepare_serial(serial_chain* chain, double rate, size_t partition) {
    const portable_dsp_c_biquad_coefficients coefficients = {0.5, 0, 0, -0.5, 0};
    return portable_dsp_c_gain_smoother_create(partition, serial_channels, 1, 1, &chain->gain) == PORTABLE_DSP_C_OK &&
           portable_dsp_c_biquad_create(rate, partition, serial_channels, &coefficients, &chain->filter) == PORTABLE_DSP_C_OK &&
           portable_dsp_c_delay_create(rate, partition, serial_channels, serial_delay, &chain->delay) == PORTABLE_DSP_C_OK;
}

static void destroy_serial(serial_chain* chain) {
    portable_dsp_c_delay_destroy(chain->delay);
    portable_dsp_c_biquad_destroy(chain->filter);
    portable_dsp_c_gain_smoother_destroy(chain->gain);
}

static int32_t process_serial(serial_chain* chain, float* block, size_t frames, const portable_dsp_c_gain_event* event) {
    const size_t samples = frames * serial_channels;
    int32_t status = portable_dsp_c_gain_smoother_process(chain->gain, block, frames, samples, event, event ? 1 : 0);
    if (status == PORTABLE_DSP_C_OK) status = portable_dsp_c_biquad_process(chain->filter, block, frames, samples);
    if (status == PORTABLE_DSP_C_OK) status = portable_dsp_c_delay_process(chain->delay, block, frames, samples);
    return status;
}

static int check_serial_stream(double rate, size_t partition) {
    serial_chain chain = {0};
    float audio[serial_frames * serial_channels];
    float filtered[serial_frames * serial_channels];
    int passed = 0;
    if (!prepare_serial(&chain, rate, partition)) {
        fputs("Could not prepare the serial C ABI processors.\n", stderr);
        goto cleanup;
    }

    for (size_t frame = 0; frame < serial_frames; ++frame) {
        const float input = frame < 11 ? 1.0f : 0.0f;
        const size_t steps = frame < ramp_start ? 0 : frame - ramp_start + 1;
        const float envelope = steps < ramp_frames ? 1.0f - (float)steps * 0.125f : 0.375f;
        for (size_t channel = 0; channel < serial_channels; ++channel) {
            const size_t index = frame * serial_channels + channel;
            const float prior = frame ? filtered[index - serial_channels] : 0.0f;
            audio[index] = channel == 0 ? input : -0.5f * input;
            filtered[index] = 0.5f * (audio[index] * envelope + prior);
        }
    }

    size_t callbacks = 0;
    for (size_t first = 0; first < serial_frames; first += partition) {
        const size_t remaining = serial_frames - first;
        const size_t frames = remaining < partition ? remaining : partition;
        const int starts_ramp = first <= ramp_start && ramp_start - first < frames;
        const portable_dsp_c_gain_event ramp = {starts_ramp ? ramp_start - first : 0, 0.375f, ramp_frames};
        float* const block = audio + first * serial_channels;
        IO_COUNTERS before, after;
        if (!read_io_counters(&before)) goto cleanup;
        begin_observation();
        const int32_t status = process_serial(&chain, block, frames, starts_ramp ? &ramp : NULL);
        observing = 0;
        if (!read_io_counters(&after) || !check_block("serial C ABI callback", status)) goto cleanup;
        if (before.ReadOperationCount != after.ReadOperationCount || before.WriteOperationCount != after.WriteOperationCount ||
            before.OtherOperationCount != after.OtherOperationCount) {
            fprintf(stderr, "Serial C ABI callback at frame %zu changed process I/O counters.\n", first);
            goto cleanup;
        }
        ++callbacks;
    }

    for (size_t index = 0; index < serial_frames * serial_channels; ++index) {
        const size_t delay_samples = serial_delay * serial_channels;
        const float expected = index < delay_samples ? 0.0f : filtered[index - delay_samples];
        if (audio[index] != expected) {
            fprintf(stderr, "Serial C ABI %.0f Hz partition %zu sample %zu: got %.9g, expected %.9g\n",
                    rate, partition, index, audio[index], expected);
            goto cleanup;
        }
    }
    printf("Serial C ABI %.0f Hz partition %zu: %zu callbacks, %d stereo frames, exact PCM, zero CRT heap and process I/O operations\n",
           rate, partition, callbacks, serial_frames);
    passed = 1;

cleanup:
    destroy_serial(&chain);
    return passed;
}

enum { wait_control = 1, wait_processing, wait_finished, wait_frames = 128, wait_callbacks = 32768 };

typedef struct wait_probe {
    serial_chain chain;
    HANDLE mutex;
    volatile LONG phase;
    volatile LONG stop;
} wait_probe;

static LONG current_value(volatile LONG* value) {
    return InterlockedCompareExchange(value, 0, 0);
}

static unsigned __stdcall wait_worker(void* data) {
    wait_probe* probe = data;
    float buffer[wait_frames * serial_channels];
    const portable_dsp_c_gain_event level = {0, 0.5f, 0};
    InterlockedExchange(&probe->phase, wait_control);
    const DWORD wait_result = WaitForSingleObject(probe->mutex, 5000);
    if (wait_result != WAIT_OBJECT_0 || !ReleaseMutex(probe->mutex)) return 1;

    InterlockedExchange(&probe->phase, wait_processing);
    for (size_t block = 0; block < wait_callbacks; ++block) {
        if (current_value(&probe->stop)) return 1;
        for (size_t frame = 0; frame < wait_frames; ++frame) {
            buffer[frame * serial_channels] = 1.0f;
            buffer[frame * serial_channels + 1] = -0.5f;
        }
        if (process_serial(&probe->chain, buffer, wait_frames, block == 0 ? &level : NULL) != PORTABLE_DSP_C_OK) return 1;
    }
    InterlockedExchange(&probe->phase, wait_finished);
    for (size_t frame = 0; frame < wait_frames; ++frame) {
        if (buffer[frame * serial_channels] != 0.5f || buffer[frame * serial_channels + 1] != -0.25f) return 1;
    }
    return 0;
}

static int check_wait_chains(void) {
    wait_probe probe = {0};
    HANDLE worker = NULL;
    unsigned worker_id;
    HWCT session = NULL;
    int owns_mutex = 0, calibrated = 0, passed = 0;
    size_t samples = 0, blocked = 0;
    if (!prepare_serial(&probe.chain, 48000, wait_frames)) goto cleanup;
    probe.mutex = CreateMutexW(NULL, TRUE, NULL);
    if (!probe.mutex) goto cleanup;
    owns_mutex = 1;
    session = OpenThreadWaitChainSession(0, NULL);
    if (!session) goto cleanup;
    worker = (HANDLE)_beginthreadex(NULL, 0, wait_worker, &probe, 0, &worker_id);
    if (!worker) goto cleanup;

    const ULONGLONG deadline = GetTickCount64() + 20000;
    while (WaitForSingleObject(worker, 0) == WAIT_TIMEOUT && GetTickCount64() < deadline) {
        const LONG phase = current_value(&probe.phase);
        if (phase == wait_finished) break;
        if ((phase == wait_control && owns_mutex) || phase == wait_processing) {
            WAITCHAIN_NODE_INFO nodes[WCT_MAX_NODE_COUNT];
            DWORD count = WCT_MAX_NODE_COUNT;
            BOOL cycle = FALSE;
            const BOOL observed = GetThreadWaitChain(session, 0, 0, worker_id, &count, nodes, &cycle);
            if (current_value(&probe.phase) != phase) continue;
            if (!observed || count == 0 || nodes[0].ObjectType != WctThreadType ||
                nodes[0].ThreadObject.ThreadId != worker_id) {
                fputs("Could not sample the DSP worker's wait chain.\n", stderr);
                goto cleanup;
            }
            if (phase == wait_control && count >= 3 && nodes[0].ObjectStatus == WctStatusBlocked &&
                nodes[1].ObjectType == WctMutexType && nodes[2].ObjectType == WctThreadType &&
                nodes[2].ThreadObject.ThreadId == GetCurrentThreadId()) {
                if (!ReleaseMutex(probe.mutex)) goto cleanup;
                owns_mutex = 0;
                calibrated = 1;
            } else if (phase == wait_processing) {
                ++samples;
                if (cycle || count > 1 || nodes[0].ObjectStatus != WctStatusRunning) ++blocked;
            }
        }
        Sleep(1);
    }

    DWORD worker_status;
    if (!calibrated || samples == 0 || blocked != 0 ||
        WaitForSingleObject(worker, 1000) != WAIT_OBJECT_0 || !GetExitCodeThread(worker, &worker_status) ||
        worker_status != 0) {
        fprintf(stderr, "Wait-chain probe did not pass: mutex control=%d, active samples=%zu, waiting or unknown=%zu\n",
                calibrated, samples, blocked);
        goto cleanup;
    }
    printf("Wait-chain mutex control observed. Serial C ABI 48000 Hz partition %d: %d callbacks, "
           "%zu active wait-chain snapshots, %zu waiting or unknown, exact final PCM\n",
           wait_frames, wait_callbacks, samples, blocked);
    passed = 1;

cleanup:
    if (owns_mutex) ReleaseMutex(probe.mutex);
    if (worker) {
        InterlockedExchange(&probe.stop, 1);
        WaitForSingleObject(worker, INFINITE);
        CloseHandle(worker);
    }
    if (session) CloseThreadWaitChainSession(session);
    if (probe.mutex) CloseHandle(probe.mutex);
    destroy_serial(&probe.chain);
    return passed;
}

int main(int argc, char** argv) {
    if (argc == 2 && strcmp(argv[1], "--wait-chain") == 0) return check_wait_chains() ? 0 : 1;
    if (argc != 1) return 2;
    portable_dsp_c_delay* delay = NULL;
    portable_dsp_c_gain_smoother* gain = NULL;
    portable_dsp_c_fir* fir = NULL;
    portable_dsp_c_compressor* compressor = NULL;
    portable_dsp_c_sample_peak_limiter* limiter = NULL;
    portable_dsp_c_sine_voice_pool* pool = NULL;
    const double taps[] = {0.5, 0.25};
    const portable_dsp_c_gain_event ramp = {0, 0.5f, 4};
    const portable_dsp_c_compressor_settings settings = {-12.0, 2.0, 0.0, 1, 1, 0.0};
    const portable_dsp_c_compressor_curve_event curve = {1, -18.0, 3.0};
    const portable_dsp_c_sine_voice_pool_settings pool_settings = {0, 0, 2, 4, 4096};
    const portable_dsp_c_sine_event notes[] = {
        {0, PORTABLE_DSP_C_SINE_NOTE_ON, 10, 12000, 0.5f},
        {0, PORTABLE_DSP_C_SINE_NOTE_ON, 20, 6000, 0.25f},
    };
    const portable_dsp_c_sine_event changes[] = {
        {0, PORTABLE_DSP_C_SINE_NOTE_CHOKE, 10, 0, 0},
        {0, PORTABLE_DSP_C_SINE_NOTE_ON, 30, 12000, 0.5f},
        {1, PORTABLE_DSP_C_SINE_NOTE_GAIN, 20, 0, 0.125f},
        {2, PORTABLE_DSP_C_SINE_NOTE_FREQUENCY, 30, 6000, 0},
    };
    float interleaved[] = {1, -1, 1, -1, 1, -1, 1, -1};
    float left[] = {0.5f, 0.5f, 0.5f, 0.5f};
    float right[] = {-0.5f, -0.5f, -0.5f, -0.5f};
    const float key[] = {1, 1, 1, 1};
    const float* const input[] = {left, right};
    const float* const detector[] = {key};
    float* const output[] = {left, right};
    size_t written = 0;
    int passed = 0;

    const _CRT_ALLOC_HOOK previous = _CrtSetAllocHook(observe);
    if (!calibrate_io()) {
        fputs("The probe did not observe the synchronous control read.\n", stderr);
        _CrtSetAllocHook(previous);
        return 1;
    }
    puts("Calibration observed a synchronous control read.");
    begin_observation();
    const int32_t created = portable_dsp_c_delay_create(48000, 4, 2, 1, &delay);
    observing = 0;
    if (created != PORTABLE_DSP_C_OK || allocations == 0) {
        fputs("The probe did not observe the DLL preparing delay storage.\n", stderr);
        goto cleanup;
    }
    if (portable_dsp_c_gain_smoother_create(4, 2, 1, 1, &gain) != PORTABLE_DSP_C_OK ||
        portable_dsp_c_fir_create(48000, 4, 2, taps, 2, &fir) != PORTABLE_DSP_C_OK ||
        portable_dsp_c_compressor_create_with_curve(48000, 4, 2, 1, &settings, &compressor) != PORTABLE_DSP_C_OK ||
        portable_dsp_c_sample_peak_limiter_create_lookahead(48000, 4, 2, 0, 1, 2, 4096, &limiter) != PORTABLE_DSP_C_OK ||
        portable_dsp_c_sine_voice_pool_create(48000, 4, 2, &pool_settings, &pool) != PORTABLE_DSP_C_OK) {
        fputs("Could not prepare the processor handles.\n", stderr);
        goto cleanup;
    }
    begin_observation();
    if (!check_block("delay interleaved", portable_dsp_c_delay_process(delay, interleaved, 4, 8))) goto cleanup;
    begin_observation();
    if (!check_block("gain ramp", portable_dsp_c_gain_smoother_process(gain, interleaved, 4, 8, &ramp, 1))) goto cleanup;
    begin_observation();
    if (!check_block("FIR planar", portable_dsp_c_fir_process_planar(fir, input, output, 4, 2))) goto cleanup;
    begin_observation();
    if (!check_block("sidechain curve", portable_dsp_c_compressor_process_sidechain_curve_planar(
            compressor, input, output, 4, 2, detector, 1, &curve, 1))) goto cleanup;
    begin_observation();
    if (!check_block("lookahead limiter", portable_dsp_c_sample_peak_limiter_process_planar(
            limiter, input, output, 4, 2))) goto cleanup;
    begin_observation();
    if (!check_block("limiter drain", portable_dsp_c_sample_peak_limiter_drain_planar(limiter, output, 4, 2, &written)) ||
        written != 2) goto cleanup;
    begin_observation();
    if (!check_block("sine voice pool planar", portable_dsp_c_sine_voice_pool_render_planar(
            pool, output, 4, 2, notes, 2))) goto cleanup;
    begin_observation();
    if (!check_block("sine voice pool interleaved", portable_dsp_c_sine_voice_pool_render(
            pool, interleaved, 4, 8, changes, 4))) goto cleanup;
    passed = check_serial_stream(48000, 4) && check_serial_stream(48000, 7) &&
             check_serial_stream(96000, 4) && check_serial_stream(96000, 7) &&
             check_prepared_chain_cases(observe_prepared_chain_block);
    if (passed)
        printf("Planar C ABI: %zu measured blocks with zero CRT heap and process I/O operations.\n", measured_planar_blocks);

cleanup:
    portable_dsp_c_sine_voice_pool_destroy(pool);
    portable_dsp_c_sample_peak_limiter_destroy(limiter);
    portable_dsp_c_compressor_destroy(compressor);
    portable_dsp_c_fir_destroy(fir);
    portable_dsp_c_gain_smoother_destroy(gain);
    begin_observation();
    portable_dsp_c_delay_destroy(delay);
    observing = 0;
    if (releases == 0) {
        fputs("The probe did not observe the DLL releasing delay storage.\n", stderr);
        passed = 0;
    }
    _CrtSetAllocHook(previous);
    return passed ? 0 : 1;
}
