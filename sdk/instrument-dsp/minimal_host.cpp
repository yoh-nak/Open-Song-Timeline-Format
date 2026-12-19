#include "host_example.hpp"

// The host owns the engine and buffers. Call prepare once off the audio thread.
int main() {
    KeysHost keys;
    constexpr std::size_t frames=480;
    if (!keys.prepare({48000,frames,true})) return 1;
    float left[frames],right[frames];
    using E=KeysHost::Event;
    const E events[]={E::midi(120,0,{0x90,60,90}),E::midi(240,2,{0x91,43,77})};
    if (!keys.process(left,right,frames,events,2)) return 2;
    // Supply the next host buffer without resetting the oscillators.
    if (!keys.process(left,right,frames,nullptr,0)) return 3;
    keys.stop();
    if (!keys.process(left,right,frames,nullptr,0)) return 4;
    return keys.start() ? 0 : 5;
}
