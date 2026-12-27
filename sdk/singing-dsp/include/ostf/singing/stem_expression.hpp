// SPDX-License-Identifier: MIT
#pragma once
#include <array>
#include <cstddef>

namespace ostf::singing { class FormantHandoff; class FormantTransport; }
namespace ostf::singing::expression_detail {

// Audio-owned. Loop checkpoints restore musical time, never this controller.
class Controls {
public:
    struct Expression {
        unsigned offset,plane; // zero-based block frame and output plane
        float gain;            // linear 0..1, e.g. MIDI CC11 / 127
    };
private:
    struct Level {
        double value=1, target=1;
        unsigned remaining=0;
        void apply(float* samples,unsigned frames) noexcept {
            unsigned i=0;
            for (;i<frames && remaining;++i) {
                value+=(target-value)/remaining;
                if (!--remaining) value=target;
                samples[i]*=float(value);
            }
            if (value!=1) for (;i<frames;++i) samples[i]*=float(value);
        }
    };
    std::array<Level,16> levels{};
    unsigned ramp=0;

    friend class ostf::singing::FormantHandoff;
    friend class ostf::singing::FormantTransport;
    void reset(unsigned hz,const float* initial=nullptr,std::size_t count=0) noexcept {
        ramp=(hz*3+500)/1000;
        levels={};
        for (std::size_t i=0;i<count;++i) levels[i].value=levels[i].target=initial[i];
    }
    static bool valid(std::size_t count,unsigned frames,const Expression* events,
                      std::size_t size) noexcept {
        if (size>2048 || (size && !events)) return false;
        unsigned seen=0;
        for (std::size_t i=0;i<size;++i) {
            const auto& e=events[i];
            if (e.plane>=count || e.offset>=frames || !(e.gain>=0 && e.gain<=1) ||
                (i && e.offset<events[i-1].offset)) return false;
            if (!i || e.offset!=events[i-1].offset) seen=0;
            const unsigned bit=1u<<e.plane;
            if (seen&bit) return false;
            seen|=bit;
        }
        return true;
    }
    void apply(float* dst,std::size_t stride,std::size_t count,unsigned frames,
               const Expression* events,std::size_t size) noexcept {
        std::array<unsigned,16> cursor{};
        for (std::size_t i=0;i<size;++i) {
            const auto& e=events[i];
            auto& pos=cursor[e.plane];
            auto& level=levels[e.plane];
            level.apply(dst+stride*e.plane+pos,e.offset-pos);
            pos=e.offset;
            level.target=e.gain;
            level.remaining=ramp;
        }
        for (std::size_t i=0;i<count;++i)
            levels[i].apply(dst+stride*i+cursor[i],frames-cursor[i]);
    }
};
} // namespace ostf::singing::expression_detail
