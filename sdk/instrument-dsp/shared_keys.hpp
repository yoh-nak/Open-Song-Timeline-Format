#pragma once
#include "preset_bank.hpp"
#include <initializer_list>
#include <optional>
#include <type_traits>

namespace instrument {
class SharedKeys {
    friend class SharedSetup;
    friend class StateTransfer;
public:
    static constexpr std::size_t maxTracks = 16, maxFrames = 512, maxEvents = 64;
    enum class Action { on, off, pedalDown, pedalUp, select, midi, releaseTrack };
    struct Event {
        std::size_t frame, track;
        Action action;
        std::uint16_t id{};
        int key{};
        double velocity{1}, brightness{1};
        Program program{};
        std::array<std::uint8_t,3> bytes{};
        std::uint8_t length{};
        static Event midi(std::size_t frame, std::size_t track,
                          std::initializer_list<std::uint8_t> message) noexcept {
            Event e{frame,track,Action::midi};
            if (message.size() <= e.bytes.size())
                for (auto byte : message) e.bytes[e.length++] = byte;
            return e;
        }
        static Event releaseTrack(std::size_t frame, std::size_t track) noexcept {
            return {frame,track,Action::releaseTrack};
        }
        static Event select(std::size_t frame, std::size_t track, Program program) noexcept {
            Event e{frame,track,Action::select};
            e.program = program;
            return e;
        }
    };
    struct Block {
        std::array<float,maxFrames> mix{};
        std::array<std::array<float,maxFrames>,2> part{};
    };
    struct StereoBus {
        std::array<float,maxFrames> left{}, right{};
    };
    struct StereoBlock {
        StereoBus mix{};
        std::array<StereoBus,2> part{};
    };
    struct CombinedBlock {
        Block mono{};
        StereoBlock stereo{};
    };
    enum class Result { ok, invalidBlock, invalidEvent, noteRejected, missingProgram, incompatibleProgram,
                        unsupportedMidi, channelMismatch };

    // Route index is the track ID and the tie breaker for simultaneous events.
    bool prepare(double rate, const std::size_t* routes, std::size_t count) noexcept {
        if (!routes || !count || count > maxTracks) return false;
        for (std::size_t t=0; t<count; ++t)
            if (routes[t] >= parts.size()) return false;
        auto next = parts;
        for (auto& part : next) if (!part.prepare(rate)) return false;
        parts = next;
        pending = {};
        held = {};
        levels = {};
        rampFrames = static_cast<std::size_t>(std::round(rate * .005));
        trackCount = count;
        for (std::size_t t=0; t<count; ++t) routing[t] = routes[t];
        return true;
    }
    void reset() noexcept {
        for (auto& part : parts) part.reset();
        pending = {};
        held = {};
        levels = {};
    }
    std::optional<int> midiChannelForTrack(std::size_t track) const noexcept {
        if (track >= trackCount) return std::nullopt;
        return channels[routing[track]];
    }
    // One receive channel per part, zero-based. Rebinding clears bank latches.
    bool setMidiChannels(int first, int second) noexcept {
        if (first < 0 || first > 15 || second < 0 || second > 15 || first == second) return false;
        if ((first != channels[0] && (held[0].count || parts[0].pedal)) ||
            (second != channels[1] && (held[1].count || parts[1].pedal))) return false;
        channels = {first,second};
        pending = {};
        return true;
    }
    bool setPitchBendRange(std::size_t part, int semitones, int fineCents = 0) noexcept {
        return trackCount && part < parts.size() &&
               parts[part].setPitchBendRange(semitones,fineCents);
    }
    bool setReleaseReuse(std::size_t part, bool enabled) noexcept {
        if (!trackCount || part >= parts.size()) return false;
        parts[part].reuseReleased = enabled;
        return true;
    }
    bool setPortamento(std::size_t part, bool enabled, double milliseconds) noexcept {
        return part < parts.size() && parts[part].setPortamento(enabled,milliseconds);
    }
    bool setVibrato(std::size_t part, double hz, double depthCents) noexcept {
        return part < parts.size() && parts[part].setVibrato(hz,depthCents);
    }
    bool setAdsr(std::size_t part, Adsr value) noexcept {
        return part < parts.size() && parts[part].setAdsr(value);
    }
    bool setFilter(std::size_t part, FilterSettings value) noexcept {
        return part < parts.size() && parts[part].setFilter(value);
    }

    Result render(Block& out, std::size_t frames, const Event* events = nullptr,
                  std::size_t count = 0) noexcept {
        return process(out,frames,events,count,nullptr);
    }
    Result renderWithBank(Block& out, std::size_t frames, const PresetBank& bank,
                          const Event* events, std::size_t count) noexcept {
        return process(out,frames,events,count,&bank);
    }
    Result renderStereo(StereoBlock& out, std::size_t frames, const Event* events = nullptr,
                        std::size_t count = 0) noexcept {
        return process(out,frames,events,count,nullptr);
    }
    Result renderStereoWithBank(StereoBlock& out, std::size_t frames, const PresetBank& bank,
                                const Event* events, std::size_t count) noexcept {
        return process(out,frames,events,count,&bank);
    }
    // Capture post-level mono and post-pan stereo on the same sample clock.
    Result renderCombined(CombinedBlock& out, std::size_t frames, const Event* events = nullptr,
                          std::size_t count = 0) noexcept {
        return process(out,frames,events,count,nullptr);
    }
    Result renderCombinedWithBank(CombinedBlock& out, std::size_t frames, const PresetBank& bank,
                                  const Event* events, std::size_t count) noexcept {
        return process(out,frames,events,count,&bank);
    }
    Result selectProgram(std::size_t part, const PresetBank& bank, Program program) noexcept {
        if (!trackCount || part >= parts.size()) return Result::invalidBlock;
        return apply(parts[part],&bank,program);
    }
private:
    // Keep physical presses until their matching off, even after natural decay.
    // Bit 31 separates MIDI IDs from the SDK track/press namespace.
    struct HeldNotes {
        struct Press { std::size_t track; std::uint8_t key; std::uint32_t id; };
        std::array<Press,64> queue{};
        std::size_t count{};
        std::uint32_t serial{};
        bool start(Keys& part, std::size_t track, std::uint8_t key, int velocity) noexcept {
            if (count == queue.size()) return false;
            std::uint32_t id;
            bool collision;
            do {
                id = 0x80000000u | serial++;
                collision = false;
                for (std::size_t i=0; i<count; ++i)
                    if (queue[i].id == id) { collision = true; break; }
            } while (collision);
            if (!part.noteOnTrack(track,id,key,velocity/127.0,1.0)) return false;
            queue[count++] = {track,key,id};
            return true;
        }
        void forgetTrack(std::size_t track) noexcept {
            std::size_t kept = 0;
            for (std::size_t i=0; i<count; ++i)
                if (queue[i].track != track) queue[kept++] = queue[i];
            count = kept;
        }
        void stop(Keys& part, std::size_t track, std::uint8_t key) noexcept {
            for (std::size_t i=0; i<count; ++i) {
                if (queue[i].track != track || queue[i].key != key) continue;
                part.noteOff(queue[i].id);
                for (++i; i<count; ++i) queue[i-1] = queue[i];
                --count;
                return;
            }
        }
    };
    // Interpolate angle, not gains, so L^2 + R^2 stays at unity during motion.
    struct Pan {
        static constexpr double center = 0.7071067811865475244;
        double position{}, target{}, step{};
        double left{center}, right{center};
        std::size_t remaining{};

        void change(int value, std::size_t frames) noexcept {
            const auto goal = (value-64) / (value < 64 ? 64.0 : 63.0);
            if (goal == target) return;
            target = goal;
            remaining = frames;
            step = (target-position)/static_cast<double>(frames);
        }
        void advance() noexcept {
            if (!remaining) return;
            position = --remaining ? position+step : target;
            if (position <= -1) { left=1; right=0; }
            else if (position >= 1) { left=0; right=1; }
            else if (position == 0) { left=right=center; }
            else {
                const double angle = (position+1)*0.7853981633974483096;
                left = std::cos(angle);
                right = std::sin(angle);
            }
        }
    };
    struct Level {
        Pan pan{};
        int volume{127}, expression{127};
        double current{1}, target{1}, delta{};
        std::size_t remaining{};

        // Collect writes until the next nonempty span. Intermediate values
        // at one frame must not extend a ramp whose final target is unchanged.
        int pendingPan{-1};
        bool gainChanged{};

        void change(int controller, int value) noexcept {
            if (controller == 10) {
                pendingPan = value;
                return;
            }
            if (controller == 7) volume = value;
            else expression = value;
            gainChanged = true;
        }
        void apply(float* samples, std::size_t count, std::size_t ramp) noexcept {
            if (pendingPan >= 0) {
                pan.change(pendingPan,ramp);
                pendingPan = -1;
            }
            if (gainChanged) {
                gainChanged = false;
                const double gain = (volume * expression) / (127.0 * 127.0);
                if (gain != target) {
                    target = gain;
                    remaining = ramp;
                    delta = (target-current) / static_cast<double>(ramp);
                }
            }
            if (!remaining && current == 1) return;
            for (std::size_t i=0; i<count; ++i) {
                if (remaining) {
                    --remaining;
                    current = remaining ? current+delta : target;
                }
                samples[i] = static_cast<float>(samples[i]*current);
            }
        }
    };
    struct MidiSelection {
        int msb{}, lsb{};
        int rpnMsb{127}, rpnLsb{127};
        bool nrpn{};
    };
    static Result receive(Keys& part, const PresetBank* bank, const Event& e,
                          int channel, MidiSelection& state, HeldNotes& notes,
                          Level& level) noexcept {
        const auto& data = e.bytes;
        if (e.length < 2 || e.length > 3 || data[0] < 0x80 || data[1] >= 128 ||
            (e.length == 3 && data[2] >= 128)) return Result::invalidEvent;
        const int type = data[0] & 0xf0;
        if (type != 0x80 && type != 0x90 && type != 0xb0 && type != 0xc0 && type != 0xe0) return Result::unsupportedMidi;
        if (e.length != (type == 0xc0 ? 2 : 3)) return Result::invalidEvent;
        if ((data[0] & 15) != channel) return Result::channelMismatch;
        if (type == 0xe0) {
            part.setPitchBend(data[1] | (data[2] << 7));
            return Result::ok;
        }
        if (type == 0x80 || (type == 0x90 && data[2] == 0)) {
            notes.stop(part,e.track,data[1]);
            return Result::ok;
        }
        if (type == 0x90)
            return notes.start(part,e.track,data[1],data[2]) ? Result::ok : Result::noteRejected;
        if (type == 0xc0)
            return apply(part,bank,{state.msb*128 + state.lsb,data[1]});
        if (data[1] == 101 || data[1] == 100) {
            state.nrpn = false;
            if (data[1] == 101) state.rpnMsb = data[2];
            else state.rpnLsb = data[2];
        } else if (data[1] == 99 || data[1] == 98) {
            // Deselect RPN without interpreting vendor-specific parameters.
            state.nrpn = true;
            state.rpnMsb = state.rpnLsb = 127;
        } else if (data[1] == 6 || data[1] == 38) {
            if (state.nrpn) return Result::unsupportedMidi;
            if (state.rpnMsb == 127 && state.rpnLsb == 127) return Result::ok;
            if (state.rpnMsb != 0 || state.rpnLsb != 0) return Result::unsupportedMidi;
            if (!part.setPitchBendRange(data[1] == 6 ? data[2] : part.bendSemitones,
                                        data[1] == 38 ? data[2] : part.bendCents))
                return Result::invalidEvent;
        } else if (data[1] == 0) state.msb = data[2];
        else if (data[1] == 1) part.setModulation(data[2]);
        else if (data[1] == 7 || data[1] == 10 || data[1] == 11)
            level.change(data[1],data[2]);
        else if (data[1] == 32) state.lsb = data[2];
        else if (data[1] == 5) part.setPortamento(part.glideEnabled,10.0*data[2]);
        else if (data[1] == 65) part.setPortamento(data[2] >= 64,part.glideMs);
        else if (data[1] == 64) part.setSustain(data[2] >= 64);
        else return Result::unsupportedMidi;
        return Result::ok;
    }
    static Result apply(Keys& part, const PresetBank* bank, Program address) noexcept {
        if (!address.valid()) return Result::invalidEvent;
        const auto* preset = bank ? bank->find(address) : nullptr;
        if (!preset) return Result::missingProgram;
        // The bank validates the envelope. A rate mismatch leaves the filter intact.
        if (!part.setFilter(preset->filter)) return Result::incompatibleProgram;
        if (preset->envelope) part.setAdsr(*preset->envelope);
        else part.useDefaultEnvelope();
        if (preset->portamento)
            part.setPortamento(preset->portamento->enabled,preset->portamento->milliseconds);
        if (preset->vibrato)
            part.setVibrato(preset->vibrato->hz,preset->vibrato->maxCents);
        return Result::ok;
    }
    template<class Output>
    Result process(Output& out, std::size_t frames, const Event* events,
                   std::size_t count, const PresetBank* bank) noexcept {
        if (!trackCount || !frames || frames > maxFrames || count > maxEvents ||
            (count && !events)) return Result::invalidBlock;
        std::array<std::size_t,maxEvents> order;
        for (std::size_t i=0; i<count; ++i) {
            const auto& e = events[i];
            if (e.track >= trackCount || e.frame >= frames) return Result::invalidEvent;
            std::size_t j = i;
            while (j) {
                const auto& prev = events[order[j-1]];
                if (prev.frame < e.frame || (prev.frame == e.frame && prev.track <= e.track)) break;
                order[j] = order[j-1];
                --j;
            }
            order[j] = i;
        }

        // Stage both state and samples. Even a late capacity failure is atomic.
        auto next = parts;
        auto nextPending = pending;
        auto nextHeld = held;
        auto nextLevels = levels;

        Output staged;
        auto& buses = [&]() -> auto& {
            if constexpr (std::is_same_v<Output,CombinedBlock>) return staged.stereo;
            else return staged;
        }();
        std::size_t cursor = 0;
        auto advance = [&](std::size_t end) {
            if (end == cursor) return;
            for (std::size_t p=0; p<next.size(); ++p) {
                float* samples;
                if constexpr (!std::is_same_v<Output,Block>) samples = buses.part[p].left.data()+cursor;
                else samples = buses.part[p].data()+cursor;
                next[p].render(samples,end-cursor);
                nextLevels[p].apply(samples,end-cursor,rampFrames);
                auto& pan = nextLevels[p].pan;
                for (std::size_t i=cursor; i<end; ++i) {
                    if constexpr (std::is_same_v<Output,Block>) {
                        if (!pan.remaining) break;
                    }
                    pan.advance();
                    if constexpr (!std::is_same_v<Output,Block>) {
                        auto& bus = buses.part[p];
                        const float mono = bus.left[i];
                        if constexpr (std::is_same_v<Output,CombinedBlock>)
                            staged.mono.part[p][i] = mono;
                        bus.left[i] = static_cast<float>(mono*pan.left);
                        bus.right[i] = static_cast<float>(mono*pan.right);
                    }
                }
            }
            cursor = end;
        };
        for (std::size_t i=0; i<count; ++i) {
            const auto& e = events[order[i]];
            advance(e.frame);
            auto& part = next[routing[e.track]];
            const auto id = (static_cast<std::uint32_t>(e.track) << 16) | e.id;
            switch (e.action) {
            case Action::on:
                if (!part.noteOnTrack(e.track,id,e.key,e.velocity,e.brightness)) return Result::noteRejected;
                break;
            case Action::off:
                part.noteOff(id); // May already have decayed to silence.
                break;
            case Action::releaseTrack:
                part.releaseTrack(e.track);
                nextHeld[routing[e.track]].forgetTrack(e.track);
                break;
            case Action::pedalDown: part.setSustain(true); break;
            case Action::pedalUp: part.setSustain(false); break;
            case Action::midi: {
                const auto p = routing[e.track];
                const auto status = receive(part,bank,e,channels[p],nextPending[p],nextHeld[p],
                                            nextLevels[p]);
                if (status != Result::ok) return status;
                break;
            }
            case Action::select: {
                const auto status = apply(part,bank,e.program);
                if (status != Result::ok) return status;
                break;
            }
            default: return Result::invalidEvent;
            }
        }
        advance(frames);
        for (std::size_t i=0; i<frames; ++i) {
            if constexpr (!std::is_same_v<Output,Block>) {
                buses.mix.left[i] = buses.part[0].left[i] + buses.part[1].left[i];
                buses.mix.right[i] = buses.part[0].right[i] + buses.part[1].right[i];
                if constexpr (std::is_same_v<Output,CombinedBlock>)
                    staged.mono.mix[i] = staged.mono.part[0][i] + staged.mono.part[1][i];
            } else buses.mix[i] = buses.part[0][i] + buses.part[1][i];
        }
        parts = next;
        pending = nextPending;
        held = nextHeld;
        levels = nextLevels;
        out = staged;
        return Result::ok;
    }
    std::size_t rampFrames{};
    std::array<Level,2> levels{};
    std::array<int,2> channels{0,1};
    std::array<MidiSelection,2> pending{};
    std::array<HeldNotes,2> held{};
    std::array<Keys,2> parts{};
    std::array<std::size_t,maxTracks> routing{};
    std::size_t trackCount{};
};
} // namespace instrument
