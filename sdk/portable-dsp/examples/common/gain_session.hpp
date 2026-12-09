// SPDX-License-Identifier: MIT
#pragma once

#include <array>
#include <cmath>
#include <cstdint>
#include <functional>
#include <iomanip>
#include <iostream>
#include <limits>
#include <locale>
#include <optional>
#include <sstream>
#include <string>
#include <string_view>

namespace gain_session {
struct Reading {
    double percent;
    std::array<float, 4> left;
    std::array<float, 4> right{};
    unsigned channels{1};
};

using PcmChannels = std::array<std::array<float, 4>, 2>;
using ProcessPcm = std::function<std::optional<Reading>(const PcmChannels&, unsigned)>;

struct BlockPlan {
    struct Point { unsigned frame; double percent; };
    double before{};
    unsigned count{};
    std::array<Point, 4> points{};
};

inline bool read_block_plan(std::istream& commands, BlockPlan& plan) {
    if (!(commands >> plan.before >> plan.count) || !std::isfinite(plan.before) ||
        plan.before < 0 || plan.before > 100 || plan.count > plan.points.size()) return false;
    for (unsigned index = 0; index < plan.count; ++index) {
        auto& point = plan.points[index];
        if (!(commands >> point.frame >> point.percent) || point.frame >= plan.points.size() ||
            (index && point.frame <= plan.points[index - 1].frame) || !std::isfinite(point.percent) ||
            point.percent < 0 || point.percent > 100) return false;
    }
    return true;
}

inline bool read_block_sequence(std::istream& commands, std::array<BlockPlan, 16>& plans, unsigned& count) {
    count = 0;
    while (commands >> std::ws && !commands.eof()) {
        if (count == plans.size() || !read_block_plan(commands, plans[count])) return false;
        ++count;
    }
    return count != 0 && commands.eof() && !commands.bad();
}

// A synchronous test harness. Authorization and identity mapping live in the
// calling reference host. The native side compares and applies on one thread.
inline std::string to_hex(const std::string& bytes) {
    constexpr char digits[] = "0123456789abcdef";
    std::string text;
    for (unsigned char byte : bytes) {
        text += digits[byte >> 4];
        text += digits[byte & 15];
    }
    return text;
}

inline std::string from_hex(const std::string& text) {
    if (text.empty() || text.size() > 96 || text.size() % 2) return {};
    const auto digit = [](char value) { return value >= '0' && value <= '9' ? value - '0' :
                                             value >= 'a' && value <= 'f' ? value - 'a' + 10 : -1; };
    std::string bytes;
    for (std::size_t i = 0; i < text.size(); i += 2) {
        const auto high = digit(text[i]), low = digit(text[i + 1]);
        if (high < 0 || low < 0) return {};
        bytes += static_cast<char>((high << 4) | low);
    }
    return bytes;
}

inline std::string read_seek_state(std::istream& commands, std::int64_t& sample) {
    char line[128]{};
    if (!commands.getline(line, sizeof(line))) return {};
    std::istringstream header(line);
    header.imbue(std::locale::classic());
    std::string hex, extra;
    if (!(header >> sample >> hex) || sample <= 0 ||
        sample > std::numeric_limits<std::int64_t>::max() - 64 || (header >> extra)) return {};
    return from_hex(hex);
}

inline void write_pcm(std::ostream& replies, const Reading& block) {
    replies << "parameter pcm " << block.channels << ' ' << block.left.size()
            << std::setprecision(std::numeric_limits<float>::max_digits10);
    for (const auto sample : block.left) replies << ' ' << sample;
    if (block.channels == 2) {
        for (const auto sample : block.right) replies << ' ' << sample;
    }
    replies << std::endl;
}

inline bool read_pcm(std::istream& command, PcmChannels& input, unsigned& channels) {
    if (!(command >> channels) || channels < 1 || channels > input.size()) return false;
    for (unsigned index = 0; index < channels; ++index) {
        for (auto& sample : input[index]) {
            if (!(command >> sample) || !std::isfinite(sample)) return false;
        }
    }
    std::string extra;
    return !(command >> extra);
}

template <class Read, class CanSet, class Set, class Capture, class Restore>
const char* run(std::istream& commands, std::ostream& replies, unsigned id, std::string_view format,
                std::string_view plugin_id,
                Read read, CanSet can_set, Set set, Capture capture, Restore restore, double maximum = 100,
                const unsigned* value_notices = nullptr, std::function<std::string()> parameter_info = {},
                ProcessPcm process_pcm = {}) {
    replies << "parameter ready " << id << ' ' << format << ' ' << plugin_id << std::endl;
    char line[256]{};
    while (commands.getline(line, sizeof(line))) {
        std::istringstream command(line);
        command.imbue(std::locale::classic());
        std::string verb, extra;
        command >> verb;
        if (verb == "quit" && !(command >> extra)) return nullptr;
        if (verb == "value-notices" && value_notices && !(command >> extra)) {
            replies << "parameter value-notices " << *value_notices << std::endl;
            continue;
        }
        if (verb == "parameter-info" && parameter_info && !(command >> extra)) {
            const auto info = parameter_info();
            if (info.empty()) return "parameter metadata read failed";
            replies << "parameter info " << info << std::endl;
            continue;
        }
        if (verb == "state" && !(command >> extra)) {
            const auto state = capture();
            if (state.empty() || state.size() > 48) return "native state capture failed";
            replies << "parameter state " << to_hex(state) << std::endl;
            continue;
        }
        if (verb == "restore") {
            std::string text;
            const auto state = (command >> text) && !(command >> extra) ? from_hex(text) : std::string{};
            replies << (!state.empty() && restore(state) ? "parameter restored" : "parameter invalid") << std::endl;
            continue;
        }
        if (verb == "process-pcm" && process_pcm) {
            PcmChannels input{};
            unsigned channels{};
            const auto output = read_pcm(command, input, channels) ? process_pcm(input, channels) : std::nullopt;
            if (output) write_pcm(replies, *output);
            else replies << "parameter invalid" << std::endl;
            continue;
        }
        const auto current = read();
        if (!current) return "controller and audio gain differ on read";
        if (verb == "read" && !(command >> extra)) {
            replies << "parameter value " << std::setprecision(std::numeric_limits<double>::max_digits10)
                    << current->percent << ' ' << current->left.front() << std::endl;
            continue;
        }
        if (verb == "render-pcm" && !(command >> extra)) {
            write_pcm(replies, *current);
            continue;
        }
        double before{}, after{};
        if (verb != "set" || !(command >> before >> after) || (command >> extra) ||
            !std::isfinite(before) || !std::isfinite(after) || after < 0 || after > maximum || !can_set(after)) {
            replies << "parameter invalid" << std::endl;
            continue;
        }
        if (current->percent != before) {
            replies << "parameter stale" << std::endl;
            continue;
        }
        const auto updated = set(after);
        if (!updated || updated->percent != after) return "native update or audio readback failed";
        replies << "parameter applied " << std::setprecision(std::numeric_limits<double>::max_digits10)
                << updated->percent << ' ' << updated->left.front() << std::endl;
    }
    return "parameter session ended before quit";
}
}
