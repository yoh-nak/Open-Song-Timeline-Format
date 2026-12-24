// SPDX-License-Identifier: MIT
#include "duck_display.h"
#include "peak_display.h"
#include "peak_queue.h"
#include <cstring>
#include <atomic>
#include <chrono>
#include <cstdio>
#include <thread>

static int duck_test() {
    duck_display* d=nullptr;
    if (duck_display_create(&d)) return 1;
    constexpr unsigned total=1000000;
    std::atomic<bool> done{false};
    std::atomic<unsigned> consumed{0};
    std::thread producer([&] {
        // Test-only rendezvous, outside the function under test. Force
        // multiple handoffs even when one thread gets the entire timeslice.
        const auto deadline=std::chrono::steady_clock::now()+std::chrono::seconds(15);
        for (unsigned i=1;i<=total;++i) {
            // Increasing and decreasing peaks encode both ends of a window.
            const float a=float(i), b=float(total+1-i);
            const duck_meter r{1,a/1048576,a/1048576,{a,b},{b,a}};
            if (duck_display_publish(d,&r)) break;
            if (i%16384==0) {
                while (consumed.load()<i && std::chrono::steady_clock::now()<deadline)
                    std::this_thread::yield();
                if (consumed.load()!=i) break;
                duck_display_begin_segment(d);
            }
        }
        done.store(true);
    });
    unsigned seen=0, windows=0;
    bool valid=true;
    while (true) {
        const bool stopped=done.load();
        duck_window w{};
        if (!duck_display_take(d,&w)) {
            if (stopped) break;
            std::this_thread::yield();
            continue;
        }
        if (!w.blocks) {
            valid=valid && seen%16384==0 && w.segment==seen/16384 && !w.frames &&
                w.minimum_gain==1 && w.final_gain==1 && !w.input_peak[0] && !w.output_peak[1];
            continue;
        }
        valid=valid && w.segment==seen/16384;
        const float first=float(seen+1), reverse=float(total-seen);
        seen+=unsigned(w.blocks);
        valid=valid && w.blocks && w.blocks==w.frames && seen<=total &&
            w.minimum_gain==first/1048576 && w.final_gain==float(seen)/1048576 &&
            w.input_peak[0]==float(seen) && w.input_peak[1]==reverse &&
            w.output_peak[0]==reverse && w.output_peak[1]==float(seen);
        ++windows;
        consumed.store(seen);
    }
    producer.join();
    duck_display_destroy(d);
    std::printf("%u publications in %u windows\n",seen,windows);
    return valid && windows>=62 && seen==total ? 0 : 1;
}

static int peak_test() {
    peak_display* d=nullptr;
    if (peak_display_create(&d)) return 1;
    constexpr unsigned total=1000000;
    std::atomic<bool> done{false};
    std::atomic<unsigned> consumed{0};
    std::thread producer([&] {
        // Test-only rendezvous, outside the function under test. Force
        // multiple handoffs even when one thread gets the entire timeslice.
        const auto deadline=std::chrono::steady_clock::now()+std::chrono::seconds(15);
        for (unsigned i=1;i<=total;++i) {
            // Increasing and decreasing peaks encode both ends of a window.
            const float a=float(i), b=float(total+1-i);
            const peak_output_meter r{2,1,a+total,b,double(a)/1048576};
            if (peak_display_publish(d,&r)) break;
            if (i%16384==0) {
                while (consumed.load()<i && std::chrono::steady_clock::now()<deadline)
                    std::this_thread::yield();
                if (consumed.load()!=i) break;
                peak_display_begin_segment(d);
            }
        }
        done.store(true);
    });
    unsigned seen=0, windows=0;
    bool valid=true;
    while (true) {
        const bool stopped=done.load();
        peak_window w{};
        if (!peak_display_take(d,&w)) {
            if (stopped) break;
            std::this_thread::yield();
            continue;
        }
        if (!w.blocks) {
            valid=valid && seen%16384==0 && w.segment==seen/16384 && !w.frames &&
                w.min_gain==1 && !w.before_peak && !w.after_peak && !w.limited_frames;
            continue;
        }
        valid=valid && w.segment==seen/16384;
        const float first=float(seen+1), reverse=float(total-seen);
        seen+=unsigned(w.blocks);
        valid=valid && w.blocks*2==w.frames && w.blocks==w.limited_frames && seen<=total &&
            w.min_gain==double(first)/1048576 && w.before_peak==float(seen+total) &&
            w.after_peak==reverse;
        ++windows;
        consumed.store(seen);
    }
    producer.join();
    peak_display_destroy(d);
    std::printf("%u publications in %u windows\n",seen,windows);
    return valid && windows>=62 && seen==total ? 0 : 1;
}

static int queue_test(bool tracked) {
    peak_queue *q=nullptr;
    peak_insert *s=nullptr;
    if ((tracked ? peak_queue_create_tracked : peak_queue_create)(&q) || peak_create(48000,64,0,0,0,0,1,&s)) return 1;
    uint8_t presets[127][PEAK_SETTINGS_BYTES];
    for (unsigned i=0;i<127;++i) {
        if (peak_set_trim(s,i/64.f) || peak_set_output_limit(s,(127-i)/128.f) ||
            peak_save_settings(s,presets[i],PEAK_SETTINGS_BYTES)) return 1;
    }
    constexpr unsigned total=1000000;
    std::atomic<bool> stop{false};
    unsigned received=0;
    uint8_t bad[PEAK_SETTINGS_BYTES]={};
    auto expected=[tracked](uint64_t id) {
        return tracked && id%10==0 ? PORTABLE_DSP_C_INVALID_ARGUMENT : PORTABLE_DSP_C_OK;
    };
    const auto deadline=std::chrono::steady_clock::now()+std::chrono::seconds(30);
    std::thread sender([&] {
        unsigned i=1;
        while (!stop.load() && std::chrono::steady_clock::now()<deadline) {
            if (tracked) {
                peak_queue_result result{};
                if (peak_queue_poll(q,&result)) return;
                if (result.id) {
                    if (result.id!=received+1 || result.status!=expected(result.id)) return;
                    ++received;
                }
            }
            if (i>total) {
                if (!tracked || received==total) return;
                std::this_thread::yield();
                continue;
            }
            const auto rc=peak_queue_submit(q,expected(i) ? bad : presets[i%127],
                                            PEAK_SETTINGS_BYTES,i%128,i);
            if (!rc) ++i;
            else if (rc==PORTABLE_DSP_C_RESOURCE_LIMIT) std::this_thread::yield();
            else return;
        }
    });
    unsigned seen=0;
    while (seen<total && std::chrono::steady_clock::now()<deadline) {
        uint64_t id=0;
        const auto rc=peak_queue_apply_next(q,s,&id);
        if (id && rc!=expected(id)) break;
        if (!id) { std::this_thread::yield(); continue; }
        uint8_t actual[PEAK_SETTINGS_BYTES];
        if (id!=seen+1 || peak_save_settings(s,actual,sizeof actual) ||
            std::memcmp(actual,presets[(rc ? id-1 : id)%127],sizeof actual)) break;
        ++seen;
    }
    if (seen!=total) stop.store(true);
    sender.join();
    peak_destroy(s);
    peak_queue_destroy(q);
    std::printf("%u ordered preset transfers\n",seen);
    return seen!=total || (tracked && received!=total);
}

int main() { return duck_test() || peak_test() || queue_test(false) || queue_test(true); }
