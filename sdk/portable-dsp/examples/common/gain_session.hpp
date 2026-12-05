// SPDX-License-Identifier: MIT
#pragma once

#include <cmath>
#include <iomanip>
#include <iostream>
#include <limits>
#include <locale>
#include <sstream>

namespace gain_session {
struct Reading {
    double percent;
    float first_sample;
};

// A synchronous test harness. Authorization and identity mapping live in the
// calling reference host. The native side compares and applies on one thread.
template <class Read, class CanSet, class Set>
const char* run(std::istream& commands, std::ostream& replies, unsigned id,
                Read read, CanSet can_set, Set set) {
    replies << "parameter ready " << id << std::endl;
    char line[128]{};
    while (commands.getline(line, sizeof(line))) {
        std::istringstream command(line);
        command.imbue(std::locale::classic());
        std::string verb, extra;
        command >> verb;
        if (verb == "quit" && !(command >> extra)) return nullptr;
        const auto current = read();
        if (!current) return "controller and audio gain differ on read";
        if (verb == "read" && !(command >> extra)) {
            replies << "parameter value " << std::setprecision(std::numeric_limits<double>::max_digits10)
                    << current->percent << ' ' << current->first_sample << std::endl;
            continue;
        }
        double before{}, after{};
        if (verb != "set" || !(command >> before >> after) || (command >> extra) ||
            !std::isfinite(before) || !std::isfinite(after) || after < 0 || after > 100 || !can_set(after)) {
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
                << updated->percent << ' ' << updated->first_sample << std::endl;
    }
    return "parameter session ended before quit";
}
}
