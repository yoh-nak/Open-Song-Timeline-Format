#pragma once
#include "shared_keys.hpp"
#include <charconv>
#include <string>
#include <string_view>

namespace instrument {
// Non-realtime setup exchange. The host supplies its playback sample rate.
class SharedSetup {
    struct Reader {
        std::string_view rest;
        std::string_view token() noexcept {
            constexpr auto space = " \t\r\n";
            const auto pos = rest.find_first_not_of(space);
            if (pos == rest.npos) return {};
            rest.remove_prefix(pos);
            const auto word = rest.substr(0,rest.find_first_of(space));
            rest.remove_prefix(word.size());
            return word;
        }
        template<class T> bool number(T& value) noexcept {
            const auto word = token();
            if (word.empty()) return false;
            const auto end = word.data()+word.size();
            const auto r = std::from_chars(word.data(),end,value);
            return r.ec == std::errc{} && r.ptr == end;
        }
    };
    static void append(std::string& text, double value) {
        char buf[64];
        const auto result = std::to_chars(buf,buf+sizeof buf,value,std::chars_format::general);
        text += ' ';
        text.append(buf,result.ptr);
    }
public:
    static constexpr std::size_t maxBytes = 2048;
    enum class Status { ok, unprepared, tooLarge, malformed, unsupportedVersion,
                        invalidRoute, invalidRate, invalidEnvelope, invalidFilter,
                        invalidBendRange, invalidVibrato, invalidChannels, invalidPortamento };

    static Status encode(const SharedKeys& rack, std::string& out) {
        if (!rack.trackCount) return Status::unprepared;
        bool extended = false;
        for (const auto& part : rack.parts)
            if (part.bendSemitones != 2 || part.bendCents != 0 ||
                part.vibratoHz != 5 || part.maxCents != 50) extended = true;
        const bool customChannels = rack.channels[0] != 0 || rack.channels[1] != 1;
        int version = customChannels ? 3 : (extended ? 2 : 1);
        for (const auto& part : rack.parts)
            if (part.glideEnabled || part.glideMs != 100) version = 4;
        std::string text = "SharedKeys " + std::to_string(version);
        text += "\nroutes " + std::to_string(rack.trackCount);
        for (std::size_t t=0; t<rack.trackCount; ++t)
            text += rack.routing[t] ? " 1" : " 0";
        for (const auto& part : rack.parts) {
            text += "\npart ";
            if (part.custom) {
                text += "adsr";
                append(text,part.shape.attackMs);
                append(text,part.shape.decayMs);
                append(text,part.shape.sustain);
                append(text,part.shape.releaseMs);
            } else text += "default";
            const auto f = part.filter.configuration();
            switch (f.mode) {
            case FilterMode::bypass: text += " bypass"; continue;
            case FilterMode::lowPass: text += " lowPass"; break;
            case FilterMode::bandPass: text += " bandPass"; break;
            case FilterMode::highPass: text += " highPass"; break;
            }
            append(text,f.frequencyHz);
            append(text,f.q);
        }
        text += '\n';
        if (version >= 2) {
            for (const auto& part : rack.parts) {
                text += "bend " + std::to_string(part.bendSemitones) + " " +
                        std::to_string(part.bendCents) + " vibrato";
                append(text,part.vibratoHz);
                append(text,part.maxCents);
                text += '\n';
            }
        }
        if (version >= 3) {
            text += "channels " + std::to_string(rack.channels[0]) + " " +
                    std::to_string(rack.channels[1]) + "\n";
        }
        if (version >= 4) {
            for (const auto& part : rack.parts) {
                text += part.glideEnabled ? "glide on" : "glide off";
                append(text,part.glideMs);
                text += '\n';
            }
        }
        out.swap(text);
        return Status::ok;
    }

    static Status restore(SharedKeys& rack, double rate, std::string_view text) noexcept {
        if (text.size() > maxBytes) return Status::tooLarge;
        Reader in{text};
        if (in.token() != "SharedKeys") return Status::malformed;
        unsigned version{};
        if (!in.number(version)) return Status::malformed;
        if (version < 1 || version > 4) return Status::unsupportedVersion;
        std::array<std::size_t,SharedKeys::maxTracks> routes{};
        std::size_t count{};
        if (in.token() != "routes" || !in.number(count)) return Status::malformed;
        if (!count || count > routes.size()) return Status::invalidRoute;
        for (std::size_t t=0; t<count; ++t)
            if (!in.number(routes[t]) || routes[t] > 1) return Status::invalidRoute;

        SharedKeys next;
        if (!next.prepare(rate,routes.data(),count)) return Status::invalidRate;
        for (std::size_t p=0; p<next.parts.size(); ++p) {
            if (in.token() != "part") return Status::malformed;
            const auto envelope = in.token();
            if (envelope == "adsr") {
                Adsr a{};
                if (!in.number(a.attackMs) || !in.number(a.decayMs) ||
                    !in.number(a.sustain) || !in.number(a.releaseMs) || !next.setAdsr(p,a))
                    return Status::invalidEnvelope;
            } else if (envelope != "default") return Status::invalidEnvelope;

            const auto mode = in.token();
            if (mode == "bypass") continue;
            FilterSettings f;
            if (mode == "lowPass") f.mode = FilterMode::lowPass;
            else if (mode == "bandPass") f.mode = FilterMode::bandPass;
            else if (mode == "highPass") f.mode = FilterMode::highPass;
            else return Status::invalidFilter;
            if (!in.number(f.frequencyHz) || !in.number(f.q) || !next.setFilter(p,f))
                return Status::invalidFilter;
        }
        if (version >= 2) {
            for (std::size_t p=0; p<next.parts.size(); ++p) {
                int semitones{}, cents{};
                double hz{}, depth{};
                if (in.token() != "bend" || !in.number(semitones) || !in.number(cents) ||
                    !next.setPitchBendRange(p,semitones,cents)) return Status::invalidBendRange;
                if (in.token() != "vibrato" || !in.number(hz) || !in.number(depth) ||
                    !next.setVibrato(p,hz,depth)) return Status::invalidVibrato;
            }
        }
        if (version >= 3) {
            int first{}, second{};
            if (in.token() != "channels" || !in.number(first) || !in.number(second) ||
                !next.setMidiChannels(first,second)) return Status::invalidChannels;
        }
        if (version >= 4) {
            for (std::size_t p=0; p<next.parts.size(); ++p) {
                if (in.token() != "glide") return Status::invalidPortamento;
                const auto mode = in.token();
                double ms{};
                if ((mode != "on" && mode != "off") || !in.number(ms) ||
                    !next.setPortamento(p,mode == "on",ms)) return Status::invalidPortamento;
            }
        }
        if (!in.token().empty()) return Status::malformed;
        rack = next;
        return Status::ok;
    }
};
} // namespace instrument
