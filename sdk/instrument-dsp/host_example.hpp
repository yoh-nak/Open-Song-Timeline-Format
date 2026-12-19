#pragma once
#include "shared_keys.hpp"
#include <algorithm>

// Host-owned instance. Configure outside the callback, one caller at a time.
class KeysHost {
public:
    using Engine = instrument::SharedKeys;
    using Event = Engine::Event;
    struct Config {
        int rate;
        std::size_t block;
        bool reuse;
    };
    bool prepare(Config c) noexcept {
        constexpr std::size_t routes[]={0,0,1,1};
        if (!c.block || c.block>Engine::maxFrames || !engine.prepare(c.rate,routes,4)) return false;
        config=c;
        return start();
    }
    bool start() noexcept {
        if (!config.block) return false;
        engine.reset();
        for (std::size_t p=0;p<2;++p) {
            if (!engine.setReleaseReuse(p,config.reuse) ||
                !engine.setAdsr(p,{1,100,.75,60}) ||
                !engine.setFilter(p,{instrument::FilterMode::lowPass,3500,.8})) return false;
        }
        running=true;
        return true;
    }
    void stop() noexcept { engine.reset(); running=false; }
    // Host passes separate writable channels. A failed render produces silence.
    bool process(float* left,float* right,std::size_t n,const Event* events,
                 std::size_t count) noexcept {
        if (!left || !right || !n || n>config.block) return false;
        if (running && engine.renderStereo(audio,n,events,count)==Engine::Result::ok) {
            std::copy_n(audio.mix.left.data(),n,left);
            std::copy_n(audio.mix.right.data(),n,right);
            return true;
        }
        std::fill_n(left,n,0.f);
        std::fill_n(right,n,0.f);
        return !running;
    }
private:
    Config config{};
    Engine engine;
    Engine::StereoBlock audio;
    bool running{};
};
