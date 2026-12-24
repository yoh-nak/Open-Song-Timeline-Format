// SPDX-License-Identifier: MIT
#include "duck_display.h"
#include "peak_display.h"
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

int main() { return duck_test() || peak_test(); }
